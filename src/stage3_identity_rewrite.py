"""Write stored certificates as combinations of chord lifts of four-term identities.

Usage:  python -m src.stage3_identity_rewrite KEY [KEY ...]      e.g.  1:merge 5:merge 8:merge 77:merge

An experiment (see notes/log.md, 2026-12-14 and 2026-12-15), not a lemma.

Generators at ring size r:
  * every four-term identity of ring size r (`four_term` in stage3_identity_generators);
  * every chord lift (S, D) to ring size r of every four-term identity of a ring size m < r.
Each generator is checked to be an identity (B^T g = 0, exact integers).

For a certificate y (keys of results/stage3_small_identities.json) a linear
programme looks for coefficients c with  sum_i c_i g_i = y  and sum |c_i| small.
An integer programme does this with integer coefficients (y is scaled by 2 or 6
if needed); the answer is then verified exactly, and only an exactly verified
combination is written out. The sum of |c_i| is minimised, within a time limit,
so the number of generators used is not known to be the smallest possible.

Writes results/stage3_identity_rewrite.json and .md.
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy.optimize import Bounds, LinearConstraint, milp

from .stage3_identity_generators import FACT, canon, chord_sets, colourings, four_term, relations, show

RES = Path(__file__).resolve().parent.parent / "results"


def generators(r: int, cols, B, sizes=None):
    """returns (sparse matrix, one generator per column; list of descriptions)"""
    data, rows_i, cols_i, desc = [], [], [], []
    seen = set()

    def add(y, d):
        nz = np.flatnonzero(y)
        if len(nz) == 0:
            return
        vals = y[nz]
        if vals[0] < 0:
            vals = -vals
            d = dict(d, sign=-1)
        key = (tuple(nz.tolist()), tuple(vals.tolist()))
        if key in seen:
            return
        seen.add(key)
        j = len(desc)
        rows_i.extend(nz.tolist())
        cols_i.extend([j] * len(nz))
        data.extend(vals.tolist())
        desc.append(d)

    def words(cm, z):
        return {show(cm[i]): int(z[i]) for i in np.flatnonzero(z)}

    for z in four_term(r, cols, B):
        add(z, dict(m=r, identity=words(cols, z), S=None, D=[], sign=1))
    for m in range(r - 1, 3, -1):
        if sizes is not None and m not in sizes:
            continue
        cm = colourings(m)
        Bm = relations(m, cm)
        idx = {k: i for i, k in enumerate(cm)}
        T = four_term(m, cm, Bm)
        for S in itertools.combinations(range(r), m):
            sub_i = np.full(len(cols), -1)
            w = np.zeros(len(cols), dtype=np.int64)
            for i, k in enumerate(cols):
                sub = tuple(k[v] for v in S)
                if all(sub[j] != sub[j - 1] for j in range(m)):
                    sub_i[i] = idx[canon(sub)]
                    w[i] = FACT[4 - len(set(sub))] // FACT[4 - len(set(k))]
            ok = sub_i >= 0
            masks = [(D, np.array([all(k[u] != k[v] for u, v in D) for k in cols])) for D in chord_sets(r, S)]
            for z in T:
                base = np.zeros(len(cols), dtype=np.int64)
                base[ok] = z[sub_i[ok]] * w[ok]
                if not base.any():
                    continue
                for D, mask in masks:
                    add(base * mask, dict(m=m, identity=words(cm, z), S=[v + 1 for v in S],
                                          D=[[u + 1, v + 1] for u, v in D], sign=1))
    G = sp.csc_matrix((data, (rows_i, cols_i)), shape=(len(cols), len(desc)), dtype=np.int64)
    assert (G.T @ B).nnz == 0 if sp.issparse(G.T @ B) else not (G.T @ B).any(), "a generator is not an identity"
    return G, desc


def rewrite(G, y, seconds: float = 600, largest: int = 6):
    """integer coefficients (after scaling y by 1, 2 or 6) with the smallest sum of absolute values"""
    n = G.shape[1]
    A = sp.hstack([G, -G]).astype(float).tocsc()
    why = ""
    for scale in (1, 2, 6):
        b = np.asarray(y, dtype=float) * scale
        res = milp(np.ones(2 * n), constraints=LinearConstraint(A, b, b), integrality=np.ones(2 * n),
                   bounds=Bounds(0, largest * scale), options=dict(time_limit=seconds))
        if res.x is not None:
            break
        why = res.message
    else:
        return None, why
    c = np.rint(res.x[:n] - res.x[n:]).astype(int)
    out = {int(j): Fraction(int(c[j]), scale) for j in np.flatnonzero(c)}
    # exact check
    den = 1
    for f in out.values():
        den = den * f.denominator // np.gcd(den, f.denominator)
    total = np.zeros(G.shape[0], dtype=object)
    Gc = G.tocsc()
    for j, f in out.items():
        col = Gc.getcol(j)
        for i, v in zip(col.indices, col.data):
            total[i] += int(v) * int(f * den)
    if any(int(total[i]) != int(y[i]) * den for i in range(len(y))):
        return None, "rounded combination fails the exact check"
    return out, ""


def describe(d) -> str:
    ident = " ".join(f"{'+' if v * d['sign'] > 0 else '-'}{k}" for k, v in d["identity"].items())
    if d["S"] is None:
        return f"[{ident}]"
    chords = (" with chords " + ", ".join(f"{u}-{v}" for u, v in d["D"])) if d["D"] else ""
    return f"[{ident}] on ring vertices {','.join(map(str, d['S']))}{chords}"


def main(keys) -> None:
    vec = json.loads((RES / "stage3_small_identities.json").read_text())
    path = RES / "stage3_identity_rewrite.json"
    store = json.loads(path.read_text()) if path.exists() else {}
    cache = {}
    for key in keys:
        y = np.array(vec[key]["y"], dtype=np.int64)
        r = next(rr for rr in range(6, 12) if len(colourings(rr)) == len(y))
        if r not in cache:
            t = time.time()
            cols = colourings(r)
            B = relations(r, cols)
            G, desc = generators(r, cols, B)
            print(f"ring {r}: {G.shape[1]} generators ({time.time() - t:.0f}s)", flush=True)
            cache[r] = (cols, B, G, desc)
        cols, B, G, desc = cache[r]
        t = time.time()
        out, why = rewrite(G, y)
        if out is None:
            print(f"{key}: no rewriting ({why})", flush=True)
            store[key] = dict(ring=r, found=False, reason=str(why))
            continue
        sums = int((B[y != 0].sum(axis=0) > 0).sum())
        by_size = {}
        for j in out:
            by_size[desc[j]["m"]] = by_size.get(desc[j]["m"], 0) + 1
        print(f"{key}: ring {r}, {int((y != 0).sum())} entries, {sums} sums -> {len(out)} generators "
              f"(by ring size of the four-term identity: {dict(sorted(by_size.items()))}), "
              f"coefficients {sorted({str(f) for f in out.values()})} ({time.time() - t:.0f}s)", flush=True)
        store[key] = dict(ring=r, found=True, entries=int((y != 0).sum()), sums=sums, generators=len(out),
                          terms=[dict(coefficient=str(f), **desc[j]) for j, f in sorted(out.items())])
    path.write_text(json.dumps(store, indent=1))
    lines = ["# Certificates rewritten as combinations of chord lifts of four-term identities", "",
             "Written by `python -m src.stage3_identity_rewrite`; every combination below was verified exactly.",
             "An experiment; see `notes/log.md`. A generator `[+w1 -w2 -w3 +w4] on ring vertices S with chords D`",
             "is the four-term identity n(w1) - n(w2) - n(w3) + n(w4) = 0 of the cycle through S, lifted.", ""]
    for key in sorted(store, key=lambda s: (int(s.split(":")[0]), s)):
        d = store[key]
        if not d["found"]:
            lines += [f"## {key} (ring size {d['ring']}): none found ({d['reason']})", ""]
            continue
        lines += [f"## {key} (ring size {d['ring']}): {d['entries']} entries, {d['sums']} sums; {d['generators']} generators", ""]
        lines += [f"- {t['coefficient']} × {describe(t)}" for t in d["terms"]] + [""]
    (RES / "stage3_identity_rewrite.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
