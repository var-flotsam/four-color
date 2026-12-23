"""Mutation test of src.verify_exact_z: a stored vector file must pass, and
every damaged copy of it (and every damaged input) must be rejected.

Usage:  python -m src.test_verify_exact_z RING/CONFIG [RING/CONFIG ...]
        (default: 8/8 8/5 9/26 10/35 11/15 11/82)

The stored file is results/exact_z_r{RING}/{CONFIG}.txt.gz. The damaged
copies are written to a temporary folder and removed again. Prints one line
for each case and at the end "ok" or the number of cases that went wrong
(exit status 1). Meant for ring sizes up to 11; nothing here is special to a
ring size, but each case reads the file again.

For each ring size named, the sample test of the matrix
(`sample_definition`) is also given damaged matrices, which it must notice:
gross damage only (two columns exchanged, a twentieth of the ones dropped
or moved by one row). It is a sample and is not expected to notice one
wrong entry; that case is run and its outcome printed, not judged.
"""
from __future__ import annotations

import gzip
import sys
import tempfile
import zlib
from pathlib import Path

from . import verify_exact_z as V

DEFAULT = ("8/8", "8/5", "9/26", "10/35", "11/15", "11/82")


def cases(ring: int, config: int, folder: Path):
    """Pairs (name, verdict, expected): verdict "ACCEPTED" or "rejected: why"."""
    stored = V.RES / f"exact_z_r{ring}" / f"{config}.txt.gz"
    raw = stored.read_bytes()
    text = zlib.decompress(raw, 31).decode("ascii")
    L = text.split("\n")
    d = V.read_file(stored)
    c = V.configuration(ring, config)
    ext = V.extending(c)
    M, P, z0 = d["M"], d["P"], d["z0"]
    inside = set(z0)
    outside = [i for i in range(M) if i not in ext and i not in inside]
    ci = next(i for i, l in enumerate(L) if l.startswith("certificate "))
    wi = next((i for i, l in enumerate(L) if l.startswith("witness ")), None)
    count = [0]

    def run(data: bytes, ext_now=None, as_config=None, name=".txt.gz") -> str:
        count[0] += 1
        p = folder / f"{ring}_{config}_{count[0]}{name}"
        p.write_bytes(data)
        try:
            dd = V.read_file(p)
            cfg = config if as_config is None else as_config
            V.configuration(ring, cfg)
            V.judge(ring, cfg, dd, ext if ext_now is None else ext_now)
            return "ACCEPTED"
        except V.Reject as e:
            return f"rejected: {e}"
        finally:
            p.unlink()

    def pack(lines) -> bytes:
        return gzip.compress("\n".join(lines).encode("ascii"), mtime=0)

    out = [("0a stored file", run(raw), True),
           ("0b the same text, compressed again", run(pack(L)), True),
           ("0c the same text, not compressed", run(text.encode("ascii"), name=".txt"), True),
           ("0d the same text with carriage returns", run(pack([l + "\r" for l in L[:-1]] + [""])), True)]

    def mut(name, change):
        K = list(L)
        change(K)
        out.append((name, run(pack(K)), False))

    def z0_line(K, new):
        K[5], K[6] = f"z0 {len(new)}", " ".join(map(str, new))

    def plus_one(K, at):
        K[at] = str(int(K[at]) + 1)

    def negate(K, a, n):
        for i in range(a, a + n):
            K[i] = str(-int(K[i]))

    if z0:
        mut("1 one certificate entry +1 (on Z_0)", lambda K: plus_one(K, ci + 1 + z0[0]))
        if len(z0) > 1:                # column 0 holds every colouring: its sum is kept, another column must fail

            def m1b(K):
                K[ci + 1 + z0[0]] = str(int(K[ci + 1 + z0[0]]) + 1)
                K[ci + 1 + z0[-1]] = str(int(K[ci + 1 + z0[-1]]) - 1)
            mut("1b two certificate entries changed, +1 and -1 (the sum over all colourings kept)", m1b)
        mut("2 sign of one certificate entry changed (on Z_0)",
            lambda K: K.__setitem__(ci + 1 + z0[-1], str(-int(K[ci + 1 + z0[-1]]))))
        mut("2b all certificate entries negated, denominator kept", lambda K: negate(K, ci + 1, M))
        mut("5 a colouring moved out of Z_0" + ("" if wi is not None else " (file without witness)"),
            lambda K: z0_line(K, z0[1:]))
    mut("3a certificate denominator 0", lambda K: K.__setitem__(ci, f"certificate {M} denominator 0"))
    mut("3b certificate denominator negative",
        lambda K: K.__setitem__(ci, f"certificate {M} denominator -{d['dY']}"))

    def m3c(K):
        K[ci] = f"certificate {M} denominator -{d['dY']}"
        negate(K, ci + 1, M)
    mut("3c certificate: denominator and all entries negated (the same rational vector)", m3c)
    if outside:
        mut("4 a colouring of N outside Z_0 moved into Z_0", lambda K: z0_line(K, sorted(z0 + [outside[0]])))
    mut("6 an extending colouring put into Z_0", lambda K: z0_line(K, sorted(z0 + [min(ext)])))
    mut("6b Z_0 not increasing", lambda K: z0_line(K, z0[::-1]) if len(z0) > 1 else K.__setitem__(5, "z0 x"))
    mut("6c Z_0 count wrong", lambda K: K.__setitem__(5, f"z0 {len(z0) + 1}"))
    if wi is not None:
        nz = next(i for i in range(P) if d["X"][i] != 0)
        mut("7 one witness entry +1", lambda K: plus_one(K, wi + 1 + nz))
        mut("8 witness negated", lambda K: negate(K, wi + 1, P))

        def m9(K):
            del K[wi:wi + 1 + P]
        mut("9 witness block removed", m9)

        def m9b(K):
            K[wi + 1:wi + 1 + P] = ["0"] * P
        mut("9b witness set to zero", m9b)
        mut("9c witness denominator 0", lambda K: K.__setitem__(wi, f"witness {P} denominator 0"))

        def m9d(K):
            K[len(K) - 2:len(K) - 2] = K[wi:wi + 1 + P]
        mut("9d witness block twice", m9d)
    out.append(("10 text cut off (last 40 bytes dropped)", run(gzip.compress(text[:-40].encode(), mtime=0)), False))
    out.append(("11 line 'end' removed", run(gzip.compress(text[:-4].encode(), mtime=0)), False))
    out.append(("11b no line feed after 'end'", run(gzip.compress(text[:-1].encode(), mtime=0)), False))
    out.append(("11c text after 'end'", run(gzip.compress((text + "0\n").encode(), mtime=0)), False))
    out.append(("12 gzip stream cut off (20 bytes)", run(raw[:-20]), False))
    out.append(("12b bytes after the gzip stream", run(raw + b"\n"), False))
    out.append(("12c a second gzip stream appended", run(raw + raw), False))
    out.append(("12d one byte of the gzip stream changed",
                run(raw[:len(raw) // 2] + bytes([raw[len(raw) // 2] ^ 1]) + raw[len(raw) // 2 + 1:]), False))
    mut("13 file states another configuration", lambda K: K.__setitem__(2, f"config {config + 1}"))
    mut("13b file states another ring size", lambda K: K.__setitem__(1, f"ring {ring + 1}"))
    mut("13c first line changed", lambda K: K.__setitem__(0, "exact-z 2"))

    def m14(K):
        K[ci + 5] = "00" if K[ci + 5] == "0" else "+" + K[ci + 5].lstrip("-")
    mut("14 malformed integer", m14)
    mut("14b integer with a space", lambda K: K.__setitem__(ci + 5, K[ci + 5] + " "))
    mut("15 one line more in the certificate block", lambda K: K.insert(ci + 1, "0"))

    def m15b(K):
        del K[ci + 1]
    mut("15b one line fewer in the certificate block", m15b)
    moved = outside[0] if outside else (z0[0] if z0 else None)
    if moved is not None:
        out.append(("16 Ext larger by one colouring (the input, not the file)", run(raw, ext | {moved}), False))
    out.append(("17 Ext smaller by one colouring (the input, not the file)", run(raw, ext - {min(ext)}), False))
    other = [k.index for k in V.parse() if k.r == ring and k.index != config]
    if other:
        out.append((f"18 the file judged as configuration {other[0]}", run(raw, as_config=other[0]), False))
    return out


def matrix_cases(ring: int):
    """Triples (name, noticed, expected): expected None where not judged."""
    import numpy as np
    M, P, rows, start = V.columns(ring)
    kept = V._COLUMNS[ring]

    def noticed(new_rows, new_start, seed) -> bool:
        V._COLUMNS[ring] = (M, P, new_rows, new_start)
        try:
            s = V.sample_definition(ring, seed=seed)
            return bool(s["pairs_differing"] or s["ones_differing"] or not s["columns_increasing_in_range"])
        finally:
            V._COLUMNS[ring] = kept

    out = [("M0 the matrix as built", noticed(rows, start, 1), False)]
    size = np.diff(start)
    a = int(np.argmax(size))                           # the largest column and the last one exchanged
    b = P - 1
    if a != b:
        cols = [rows[start[j]:start[j + 1]] for j in range(P)]
        cols[a], cols[b] = cols[b], cols[a]
        st = np.zeros(P + 1, dtype=np.int64)
        st[1:] = np.cumsum([len(c) for c in cols])
        out.append(("M1 two columns exchanged (the largest and the last)", noticed(np.concatenate(cols), st, 2), None))
    keep = np.ones(len(rows), dtype=bool)
    keep[::20] = False
    st = np.zeros(P + 1, dtype=np.int64)
    st[1:] = np.cumsum([int(keep[start[j]:start[j + 1]].sum()) for j in range(P)])
    out.append(("M2 every twentieth one dropped", noticed(rows[keep], st, 3), True))
    moved = rows.copy()
    moved[::20] = (moved[::20] + 1) % M
    out.append(("M3 every twentieth one moved by one row", noticed(moved, start, 4), True))
    one = rows.copy()
    one[len(one) // 2] = (one[len(one) // 2] + 1) % M
    out.append(("M4 one entry moved by one row (a sample need not notice)", noticed(one, start, 5), None))
    return out


def main(argv) -> int:
    wrong = total = 0
    for ring in sorted({int(a.split("/")[0]) for a in argv or DEFAULT}):
        print(f"== ring size {ring}, the sample test of the matrix")
        for name, noticed, expected in matrix_cases(ring):
            good = expected is None or noticed == expected
            total += 1
            wrong += not good
            print(f"  {name:<76} {'noticed' if noticed else 'not noticed'}"
                  f"{'' if expected is not None else '    (not judged)'}{'' if good else '    <-- WRONG'}")
    with tempfile.TemporaryDirectory() as tmp:
        for a in argv or DEFAULT:
            ring, config = (int(v) for v in a.split("/"))
            print(f"== ring size {ring}, configuration {config}")
            for name, verdict, accept in cases(ring, config, Path(tmp)):
                good = (verdict == "ACCEPTED") == accept
                total += 1
                wrong += not good
                print(f"  {name:<76} {verdict}{'' if good else '    <-- WRONG'}")
    print("ok" if not wrong else f"FAILED: {wrong} of {total} cases", f"({total} cases)" if not wrong else "")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
