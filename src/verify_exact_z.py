"""Second, independent check of the exact forced-zero files (format "exact-z 1").

Usage:  python -m src.verify_exact_z RING CONFIG [FILE] [csv=PATH] [merges=no]
        python -m src.verify_exact_z all RING [csv=PATH] [merges=no]
        python -m src.verify_exact_z matrix RING
        python -m src.verify_exact_z rows RING [csv=PATH]

RING CONFIG   judge the vector file of one configuration and compare what
              was found with the configuration's row of the csv. FILE: the
              file to judge; without it the row's `file`, else
              results/exact_z_r{RING}/{CONFIG}.txt.gz, else the same name in
              .cache/exact_z_r{RING}/. csv=PATH: the csv with the rows
              (default results/stage3_exact_z_r{RING}.csv); a relative
              `file` of a row is looked for from the repository root.
              merges=no leaves the merge counts out. One line of JSON.
all RING      the same for every row of the csv, one line each, then a
              summary line, which also names the rows that have no file
              (they are not judged and do not change the exit status) and
              the vector files (*.txt.gz) that no row names, in
              results/exact_z_r{RING}/ and in every folder a row names
              (status 2).
matrix RING   compare this module's sparse B with `relation_matrix` of
              src/counting.py (dense; refused above ring size 11) and with
              the definition tested pair by pair (every pair; minutes at
              ring size 11).
rows RING     judge nothing and build no matrix: name the rows of the csv
              without a vector file (not exact, or the file is missing) and
              the vector files no row names. For use after a loop over
              files, which never sees a row that has no file.

Exit status: 0 every file judged passes and nothing differs from its row;
1 a file is rejected or missing, or the command is not understood; 2 the
vectors pass but a column of the row (or of the survey's row) differs, or
there is no row to compare with. `rows`: 0 every row is exact with its file
there and every vector file has a row; 2 otherwise.

Why a second checker. `src.check_exact_z` is the checker the results rest
on. This module imports neither it nor `src.stage3_exact_z`: it has its own
reader of the file format, builds B itself and tests the conditions with
Python integers. How far that independence goes, stated plainly:
  - the reader and the tests of the conditions are written separately and
    work differently (stream and column sums here);
  - `columns` below builds B by the SAME method as `relation_matrix` of
    src/counting.py (the table of colourings, compared column against
    column for each block), only kept sparse. That the two agree is
    therefore a comparison of two copies of one method. The separate tests
    of B are the ones against the definition: `matrix RING` (every pair,
    rings up to 11) and the sample taken in every judgement
    (`sample_definition`; a sample, so it can miss a wrong entry);
  - `merge_counts` selects the safe merges by the same steps as
    `safe_partitions` of src/stage3_merge_survey.py (not imported, but
    written after it) and with the survey's two safety functions: the four
    merge counts are a recount, not an independent derivation.
What the two checkers share as code is named here, because an error in a
shared part would not be seen by comparing them:
  - `canonical_colorings`, `extendable_ids` (src/reducibility.py): the order
    of the colourings and the set Ext;
  - `proper_noncrossing` (src/counting.py): the order of the partitions;
  - `parse` (src/rsst_format.py): the configurations;
  - for the merge counts only: `merge_is_safe`, `surely_distinct`
    (src/stage3_small_identities.py); importing that module also loads
    src/stage3_grouping.py and src/certificate.py (and multiprocessing).
    With merges=no none of the three is loaded.
The statement checked is the one in the docstring of src/check_exact_z.py:

  certificate   d_y > 0,  B^T Y = 0 in every column,  Y >= 0 on N,
                Y > 0 on Z_0   (Z_0 must lie inside N)
  witness       d_x > 0,  BX = 0 on Ext,  BX >= 0 on N,
                BX > 0 on every colouring of N outside Z_0
                (not needed, and not asked for, when Z_0 = N)

Everything is exact: sums of Python integers, no floating point, no solver.
numpy holds only positions (which entries of B are 1); no sum of entries of
Y or X is formed in a numpy type.

Made for ring size 13 (66,430 colourings, 11,298 partitions, 14,766,388
ones in B by notes/cloud-exact-z-small-rings.md; this module had not been
run at that ring size when this was written): B is never built as a table. It
is kept by columns as one array of row positions (4 bytes for each one), and
the file is read as a stream, line by line. One process, one file at a time.

One file only: the split forms of the format (certificate and witness in
different files) are not read here.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
import time
import zlib
from pathlib import Path

import numpy as np

from .counting import proper_noncrossing
from .reducibility import canonical_colorings, extendable_ids
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
CACHE = ROOT / ".cache"
CHUNK = 1 << 16
# the columns of results/stage3_exact_z_r{RING}.csv that this module recomputes
SURVEY = (("nonextending", "nonextending"), ("z0_size", "forced_zero"), ("alone", "alone"),
          ("safe_merges", "safe_merges"), ("outright", "outright"), ("with_certificate", "with_certificate"),
          ("maximal_with_certificate", "maximal_with_certificate"))

if hasattr(sys, "set_int_max_str_digits"):        # integers of more than 4300 digits are refused otherwise
    sys.set_int_max_str_digits(0)


class Reject(Exception):
    """The file is not accepted: unreadable, or a condition fails."""


# --------------------------------------------------------------------------
# the file, as a stream
# --------------------------------------------------------------------------

class Text:
    """The lines of a vector file, one at a time; counts the stored bytes and
    forms both hashes on the way (file as stored; text without carriage
    returns). A name ending in .gz is one gzip stream."""

    def __init__(self, path: Path):
        self.path = Path(path)
        self.bytes = 0
        self.file_hash = hashlib.sha256()
        self.text_hash = hashlib.sha256()
        self.done = False

    def _pieces(self):
        unzip = zlib.decompressobj(16 + zlib.MAX_WBITS) if self.path.name.endswith(".gz") else None
        with self.path.open("rb") as f:
            while True:
                raw = f.read(CHUNK)
                if not raw:
                    break
                self.bytes += len(raw)
                self.file_hash.update(raw)
                if unzip is None:
                    yield raw
                    continue
                if unzip.eof:
                    raise Reject("bytes after the end of the gzip stream")
                try:
                    piece = unzip.decompress(raw)
                except zlib.error as e:
                    raise Reject(f"gzip: {e}")
                if unzip.unused_data:
                    raise Reject("bytes after the end of the gzip stream")
                yield piece
        if unzip is not None and not unzip.eof:
            raise Reject("gzip stream cut off")

    def lines(self):
        rest = b""
        for piece in self._pieces():
            self.text_hash.update(piece.replace(b"\r", b""))
            parts = (rest + piece).split(b"\n")
            rest = parts.pop()
            for p in parts:
                if p.endswith(b"\r"):
                    p = p[:-1]
                try:
                    yield p.decode("ascii")
                except UnicodeDecodeError:
                    raise Reject("not ASCII")
        if rest:
            raise Reject("no line feed at the end")
        self.done = True


def _integer(s: str) -> int:
    t = s[1:] if s.startswith("-") else s
    if not t or not t.isascii() or not t.isdigit() or (len(t) > 1 and t[0] == "0") or s == "-0":
        raise Reject(f"not an integer in the format: {s[:30]!r}")
    return int(s)


def read_file(path: Path) -> dict:
    """ring, config, M, P, z0 (list), Y, dY, X, dX (None where the block is
    missing), bytes and both hashes. Raises Reject."""
    text = Text(path)
    it = text.lines()

    def take() -> str:
        try:
            return next(it)
        except StopIteration:
            raise Reject("the file ends before the line 'end'")

    def head(word: str) -> int:
        parts = take().split(" ")
        if len(parts) != 2 or parts[0] != word:
            raise Reject(f"expected '{word} N', found {' '.join(parts)[:40]!r}")
        return _integer(parts[1])

    if take() != "exact-z 1":
        raise Reject("the first line is not 'exact-z 1'")
    d = {"ring": head("ring"), "config": head("config"), "M": head("colourings"), "P": head("partitions"),
         "Y": None, "X": None, "dY": None, "dX": None}
    k = head("z0")
    line = take()
    z0 = [_integer(t) for t in line.split(" ")] if line else []
    if len(z0) != k:
        raise Reject(f"{len(z0)} positions on the Z_0 line, {k} stated")
    if any(b <= a for a, b in zip(z0, z0[1:])):
        raise Reject("the positions of Z_0 are not increasing")
    d["z0"] = z0
    while True:
        parts = take().split(" ")
        if parts == ["end"]:
            break
        if len(parts) != 4 or parts[0] not in ("certificate", "witness") or parts[2] != "denominator":
            raise Reject(f"not the first line of a block: {' '.join(parts)[:40]!r}")
        key = "Y" if parts[0] == "certificate" else "X"
        if d[key] is not None:
            raise Reject(f"the {parts[0]} block comes twice")
        n, den = _integer(parts[1]), _integer(parts[3])
        if n != (d["M"] if key == "Y" else d["P"]):
            raise Reject(f"the {parts[0]} block states {n} entries")
        d[key] = [_integer(take()) for _ in range(n)]
        d["d" + key] = den
    for _ in it:
        raise Reject("text after the line 'end'")
    if not text.done:
        raise Reject("the file was not read to its end")
    d.update(bytes=text.bytes, file_sha256=text.file_hash.hexdigest(), text_sha256=text.text_hash.hexdigest())
    return d


# --------------------------------------------------------------------------
# B, by columns
# --------------------------------------------------------------------------

_COLUMNS: dict[int, tuple] = {}


def columns(ring: int):
    """(M, P, rows, start): the colourings on which partition j is constant
    on every block are rows[start[j]:start[j+1]], increasing. Colourings in
    the order of `canonical_colorings`, partitions in that of
    `proper_noncrossing`."""
    if ring not in _COLUMNS:
        colours = np.array(canonical_colorings(ring), dtype=np.int8)
        parts = proper_noncrossing(ring)
        M, P = len(colours), len(parts)
        found, start = [], np.zeros(P + 1, dtype=np.int64)
        for j, tau in enumerate(parts):
            if sorted(v for block in tau for v in block) != list(range(ring)):
                raise SystemExit(f"partition {j} of ring size {ring} is not a partition of the ring positions")
            same = np.ones(M, dtype=bool)
            for block in tau:
                first = colours[:, block[0]]
                for v in block[1:]:
                    same &= colours[:, v] == first
            here = np.flatnonzero(same).astype(np.int32)
            found.append(here)
            start[j + 1] = start[j] + len(here)
        rows = np.concatenate(found) if found else np.zeros(0, dtype=np.int32)
        _COLUMNS[ring] = (M, P, rows, start)
    return _COLUMNS[ring]


def _constant(colouring, tau) -> bool:
    """The definition of an entry of B, on Python tuples: the colouring is
    constant on every block of the partition."""
    return all(len({colouring[v] for v in block}) == 1 for block in tau)


_SAMPLES: dict[int, dict] = {}
SAMPLE = 50000


def sample_definition(ring: int, n: int = SAMPLE, seed: int = 20261222) -> dict:
    """A test of `columns` by another route, cheap at every ring size: n
    pairs (colouring, partition) drawn at random, and n of the stored ones
    drawn at random, each tested with `_constant`. Also: the rows of every
    column increase and lie in range. A sample: it does not show that every
    entry is right (`matrix RING` does, up to ring size 11)."""
    key = (ring, n, seed)
    if key not in _SAMPLES:
        import random
        M, P, rows, start = columns(ring)
        cols, parts = canonical_colorings(ring), proper_noncrossing(ring)
        rng = random.Random(seed)
        ones = len(rows)
        order = bool(ones == 0 or (int(rows.min()) >= 0 and int(rows.max()) < M))
        if ones > 1:
            step = np.diff(rows) > 0
            step[start[1:-1][(start[1:-1] > 0) & (start[1:-1] < ones)] - 1] = True
            order = order and bool(step.all())
        bad_pairs = hits = 0
        for _ in range(n):
            i, j = rng.randrange(M), rng.randrange(P)
            a, b = int(start[j]), int(start[j + 1])
            k = a + int(np.searchsorted(rows[a:b], i))
            stored = k < b and int(rows[k]) == i
            hits += stored
            bad_pairs += _constant(cols[i], parts[j]) != stored
        bad_ones = 0
        for _ in range(n if ones else 0):
            k = rng.randrange(ones)
            j = int(np.searchsorted(start, k, side="right")) - 1
            bad_ones += not _constant(cols[int(rows[k])], parts[j])
        _SAMPLES[key] = {"pairs": n, "pairs_that_are_ones": hits, "pairs_differing": bad_pairs,
                         "ones": n if ones else 0, "ones_differing": bad_ones, "columns_increasing_in_range": order}
    return _SAMPLES[key]


def compare_matrix(ring: int) -> dict:
    """The columns above against `relation_matrix` (the same method, dense)
    and against the definition, every pair."""
    if ring > 11:
        raise SystemExit("matrix: refused above ring size 11 (the dense matrix is too large to hold beside other work)")
    from .counting import relation_matrix
    M, P, rows, start = columns(ring)
    B = relation_matrix(ring)
    out = {"ring": ring, "colourings": M, "partitions": P, "ones": int(len(rows)),
           "shape_equal": B.shape == (M, P), "entries_0_or_1": bool(((B == 0) | (B == 1)).all())}
    mine = np.zeros((M, P), dtype=np.int8)
    for j in range(P):
        mine[rows[start[j]:start[j + 1]], j] = 1
    out["equal_relation_matrix"] = bool(B.shape == mine.shape and (B == mine).all())
    del B, mine
    cols, parts = canonical_colorings(ring), proper_noncrossing(ring)
    bad = tested = 0
    for j, tau in enumerate(parts):                    # from the sparse columns, not from the dense table
        stored = set(rows[start[j]:start[j + 1]].tolist())
        if len(stored) != start[j + 1] - start[j]:
            bad += 1
        for i, col in enumerate(cols):
            bad += _constant(col, tau) != (i in stored)
        tested += M
    out["pairs_tested_against_definition"] = tested
    out["pairs_differing_from_definition"] = bad
    out["sample"] = sample_definition(ring)
    return out


# --------------------------------------------------------------------------
# the conditions
# --------------------------------------------------------------------------

_CONFIGS = None


def configuration(ring: int, config: int):
    global _CONFIGS
    if _CONFIGS is None:
        _CONFIGS = parse()
    if not 1 <= config <= len(_CONFIGS):
        raise Reject(f"there is no configuration {config}")
    c = _CONFIGS[config - 1]
    if c.index != config or c.r != ring:
        raise Reject(f"configuration {config} has ring size {c.r}, not {ring}")
    return c


def extending(c) -> set:
    return set(extendable_ids(c.n, c.r, c.adj))


def judge(ring: int, config: int, d: dict, ext: set) -> dict:
    """d from `read_file`, ext the positions of the extending colourings.
    Returns what was established; raises Reject where a condition fails."""
    M, P, rows, start = columns(ring)
    if d["ring"] != ring or d["config"] != config:
        raise Reject(f"the file is for ring size {d['ring']}, configuration {d['config']}")
    if d["M"] != M or d["P"] != P:
        raise Reject(f"the file states {d['M']} colourings and {d['P']} partitions; B has {M} and {P}")
    if any(not 0 <= i < M for i in ext):
        raise Reject("an extending colouring outside the range")
    z0 = d["z0"]
    inside = set(z0)
    if any(not 0 <= i < M or i in ext for i in z0):
        raise Reject("Z_0 is not inside N")
    nonext = [i for i in range(M) if i not in ext]
    Y, X = d["Y"], d["X"]
    if Y is None:
        raise Reject("no certificate block")
    if type(d["dY"]) is not int or d["dY"] <= 0:
        raise Reject("the certificate's denominator is not positive")
    if len(Y) != M or any(type(v) is not int for v in Y):
        raise Reject("the certificate is not M integers")
    entry = Y.__getitem__
    for j in range(P):
        total = sum(map(entry, rows[start[j]:start[j + 1]].tolist()))
        if total != 0:
            raise Reject(f"B^T Y is not zero in column {j}")
    for i in nonext:
        if Y[i] < 0:
            raise Reject(f"Y is negative on N at {i}")
    for i in z0:
        if Y[i] <= 0:
            raise Reject(f"Y is not positive on Z_0 at {i}")
    out = {"nonextending": len(nonext), "z0_size": len(z0), "alone": len(z0) == len(nonext),
           "witness": "not needed", "certificate_denominator": d["dY"],
           "certificate_digits": max(len(str(abs(v))) for v in Y),
           # by the two conditions together this is none; counted, not assumed
           "certificate_positive_outside_z0": sum(1 for i in nonext if Y[i] > 0 and i not in inside)}
    if len(z0) != len(nonext) or X is not None:
        if X is None:
            raise Reject("no witness block, and Z_0 is not all of N")
        if type(d["dX"]) is not int or d["dX"] <= 0:
            raise Reject("the witness's denominator is not positive")
        if len(X) != P or any(type(v) is not int for v in X):
            raise Reject("the witness is not P integers")
        BX = [0] * M
        for j in range(P):
            x = X[j]
            if x:
                for i in rows[start[j]:start[j + 1]].tolist():
                    BX[i] += x
        on_z0 = 0
        for i in range(M):
            t = BX[i]
            if i in ext:
                if t != 0:
                    raise Reject(f"BX is not zero on Ext at {i}")
            elif t < 0:
                raise Reject(f"BX is negative on N at {i}")
            elif i in inside:
                on_z0 += t > 0
            elif t == 0:
                raise Reject(f"BX is zero on N outside Z_0 at {i}")
        # Y . (BX) = (B^T Y) . X = 0: a test of this module's own arithmetic
        if sum(y * t for y, t in zip(Y, BX) if y and t) != 0:
            raise SystemExit("Y . BX is not zero although B^T Y = 0: an error in this module")
        out.update(witness="passed", witness_denominator=d["dX"],
                   witness_digits=max(len(str(abs(v))) for v in X), witness_positive_on_z0=int(on_z0))
    return out


def merge_counts(c, ext: set, z0) -> dict:
    """The survey's counts from the exact Z_0, by set comparison. The rule
    which merges are safe is the survey's (`merge_is_safe`, `surely_distinct`),
    applied here to each partition."""
    from itertools import combinations
    from .stage3_small_identities import merge_is_safe, surely_distinct
    ring = c.r
    M, P, rows, start = columns(ring)
    parts = proper_noncrossing(ring)
    pairs = list(combinations(range(1, ring + 1), 2))
    safe = {p: merge_is_safe(c, *p) for p in pairs}
    apart = {p: surely_distinct(c, *p) for p in pairs}
    inside = set(z0)
    n_safe = outright = 0
    cert = []
    for j, tau in enumerate(parts):
        big = [[v + 1 for v in b] for b in tau if len(b) > 1]
        if not big:
            continue
        if not all(safe[p] for b in big for p in combinations(sorted(b), 2)):
            continue
        if not all(apart[(min(u, w), max(u, w))] for b1, b2 in combinations(big, 2) for u in b1 for w in b2):
            continue
        n_safe += 1
        in_n = [i for i in rows[start[j]:start[j + 1]].tolist() if i not in ext]
        if not in_n:
            outright += 1
        elif all(i in inside for i in in_n):
            cert.append(j)

    def label(tau):
        lab = [0] * ring
        for b, block in enumerate(tau):
            for v in block:
                lab[v] = b
        return lab

    labels = {j: label(parts[j]) for j in cert}

    def coarser(a, b):                 # a != b and every block of b lies in a block of a
        return a != b and all(len({labels[a][v] for v in block}) == 1 for block in parts[b])

    maximal = sum(1 for j in cert if not any(coarser(k, j) for k in cert))
    return {"safe_merges": n_safe, "outright": outright, "with_certificate": len(cert),
            "maximal_with_certificate": maximal}


# --------------------------------------------------------------------------
# one configuration, one ring
# --------------------------------------------------------------------------

def _peak_mb():
    try:
        import resource                # Unix only
    except ImportError:
        return None
    return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)


def _rows(path: Path) -> dict:
    if not path.is_file():
        return {}
    with path.open(newline="") as f:
        return {int(r["index"]): r for r in csv.DictReader(f)}


def _row_path(row) -> Path | None:
    if not row or not row.get("file"):
        return None
    p = Path(row["file"].replace("\\", "/"))
    return p if p.is_absolute() else ROOT / p


def _same_file(a: Path, b: Path) -> bool:
    try:
        return a.resolve() == b.resolve()
    except OSError:
        return False


def census(ring: int, rows: dict) -> dict:
    """Rows without a vector file, and vector files (*.txt.gz) that no row
    names, in results/exact_z_r{RING}/ and in every folder a row names
    (both folders if no row names a file). Reads names only."""
    without, named = [], []
    for config, row in sorted(rows.items()):
        p = _row_path(row)
        if row.get("exact") != "yes" or p is None or not p.is_file():
            without.append({"config": config, "exact": row.get("exact", ""), "file": row.get("file", ""),
                            "failed": row.get("failed", "")[:200]})
        if p is not None:
            named.append(p)
    folders = [RES / f"exact_z_r{ring}"] + ([] if named else [CACHE / f"exact_z_r{ring}"])
    for p in named:
        if not any(_same_file(p.parent, d) for d in folders):
            folders.append(p.parent)
    real = set()
    for p in named:
        try:
            real.add(p.resolve())
        except OSError:
            pass
    unnamed = []
    for d in folders:
        if d.is_dir():
            unnamed += [str(q) for q in sorted(d.iterdir()) if q.name.endswith(".txt.gz") and q.resolve() not in real]
    return {"rows_without_file": without, "files_no_row_names": unnamed}


def _find(ring: int, config: int, row) -> Path | None:
    if _row_path(row) is not None:
        return _row_path(row)
    for folder in (RES, CACHE):
        p = folder / f"exact_z_r{ring}" / f"{config}.txt.gz"
        if p.is_file():
            return p
    return None


def verify(ring: int, config: int, file=None, row=None, survey=None, merges=True) -> dict:
    """Judge one file and compare with the row (a dict of the csv, or None)
    and the survey's row. The result has `verdict`: "passed" or "REJECTED",
    and `differs`: the columns that are not as this module finds them."""
    t0 = time.time()
    out = {"ring": ring, "config": config, "verdict": "REJECTED", "differs": []}
    path = Path(file) if file else _find(ring, config, row)
    if path is None or not path.is_file():
        out["reason"] = f"no file ({path})"
        return out
    out["file"] = str(path)
    try:
        d = read_file(path)
        t1 = time.time()
        c = configuration(ring, config)
        ext = extending(c)
        t2 = time.time()
        columns(ring)
        sample = sample_definition(ring)
        if sample["pairs_differing"] or sample["ones_differing"] or not sample["columns_increasing_in_range"]:
            raise SystemExit(f"this module's B differs from the definition in a sample: {sample}")
        t3 = time.time()
        found = judge(ring, config, d, ext)
        t4 = time.time()
    except Reject as e:
        out["reason"] = str(e)
        return out
    except (OSError, EOFError) as e:
        out["reason"] = f"{type(e).__name__}: {e}"
        return out
    out.update(found, verdict="passed", file_bytes=d["bytes"], file_sha256=d["file_sha256"],
               text_sha256=d["text_sha256"])
    if merges:
        out.update(merge_counts(c, ext, d["z0"]))
    out["seconds"] = {"read": round(t1 - t0, 1), "ext": round(t2 - t1, 1), "matrix": round(t3 - t2, 1),
                      "conditions": round(t4 - t3, 1), "merges": round(time.time() - t4, 1),
                      "all": round(time.time() - t0, 1)}
    out["peak_mb"] = _peak_mb()
    out["matrix_sample"] = f"{sample['pairs']} pairs and {sample['ones']} ones as the definition"
    mine = {"ring": ring, "exact": "yes", "certificate": "passed", "witness": found["witness"],
            "alone": "yes" if found["alone"] else "no", "failed": ""}
    for k in ("nonextending", "z0_size", "certificate_denominator", "certificate_digits", "witness_denominator",
              "witness_digits", "safe_merges", "outright", "with_certificate", "maximal_with_certificate",
              "file_bytes", "file_sha256", "text_sha256"):
        if k in out:
            mine[k] = out[k]
        elif k.startswith("witness_"):
            mine[k] = ""
    out["alone"] = mine["alone"]
    if row is None:
        out["row"] = "no row"
        out["differs"].append("no row in the csv")
    else:
        out["row"] = "compared"
        # told, not judged: the two hashes and the byte count decide whether it is the row's file
        named = _row_path(row)
        out["row_file"] = "no file named" if named is None else \
            "the file judged" if _same_file(named, path) else f"another path ({row.get('file')}); hashes compared"
        out["differs"] += [f"csv {k} = {row.get(k)!r}, found {str(v)!r}" for k, v in mine.items()
                           if row.get(k) != str(v)]
    if survey is None:
        out["survey"] = "no row"
    else:
        out["survey"] = "compared"
        for mine_k, their_k in SURVEY:
            if mine_k in mine and survey.get(their_k) not in ("", None, str(mine[mine_k])):
                out["differs"].append(f"survey {their_k} = {survey.get(their_k)!r}, found {str(mine[mine_k])!r}")
    for k in ("certificate_positive_outside_z0", "witness_positive_on_z0"):
        if out.get(k):
            out["differs"].append(f"{k} = {out[k]}: impossible if certificate and witness both hold")
    return out


def _status(results) -> int:
    if any(r["verdict"] != "passed" for r in results):
        return 1
    return 2 if any(r["differs"] for r in results) else 0


def _usage() -> int:
    print(__doc__.split("\n\nExit status")[0])
    return 1


def main(argv) -> int:
    opts = dict(a.split("=", 1) for a in argv if "=" in a)
    args = [a for a in argv if "=" not in a]
    unknown = set(opts) - {"csv", "merges"}
    if unknown or not args or opts.get("merges", "yes") not in ("yes", "no"):
        return _usage()
    merges = opts.get("merges", "yes") == "yes"
    word = args[0] if args[0] in ("matrix", "all", "rows") else None
    if len(args) not in ((2,) if word else (2, 3)):
        return _usage()
    if not all(a.isascii() and a.isdigit() for a in (args[1:] if word else args[:2])):
        if word:
            return _usage()
        # one line for a log, as for a file that is rejected
        print(json.dumps({"verdict": "REJECTED", "differs": [], "arguments": args,
                          "reason": "RING and CONFIG must be whole numbers (the split forms N.certificate, "
                                    "N.witness of the format are not read by this module)"}), flush=True)
        return 1
    if word == "matrix":
        out = compare_matrix(int(args[1]))
        print(json.dumps(out))
        ok = out["shape_equal"] and out["entries_0_or_1"] and out["equal_relation_matrix"] \
            and out["pairs_differing_from_definition"] == 0 and out["sample"]["pairs_differing"] == 0 \
            and out["sample"]["ones_differing"] == 0 and out["sample"]["columns_increasing_in_range"]
        return 0 if ok else 1
    ring = int(args[1] if word else args[0])
    csv_path = Path(opts["csv"]) if "csv" in opts else RES / f"stage3_exact_z_r{ring}.csv"
    rows = _rows(csv_path)
    if word == "rows":
        found = census(ring, rows)
        print(json.dumps({"ring": ring, "csv": str(csv_path), "rows": len(rows), **found}), flush=True)
        return 2 if not rows or found["rows_without_file"] or found["files_no_row_names"] else 0
    survey = _rows(RES / f"stage3_merge_survey_r{ring}_zero.csv")
    if not word:
        config = int(args[1])
        out = verify(ring, config, args[2] if len(args) > 2 else None, rows.get(config), survey.get(config), merges)
        print(json.dumps(out), flush=True)
        return _status([out])
    t0 = time.time()
    results = []
    for config, row in sorted(rows.items()):
        if row.get("exact") != "yes" and not row.get("file"):
            print(json.dumps({"ring": ring, "config": config, "verdict": "no file in the row",
                              "failed": row.get("failed", "")}), flush=True)
            continue
        out = verify(ring, config, None, row, survey.get(config), merges)
        results.append(out)
        print(json.dumps(out), flush=True)
    found = census(ring, rows)
    print(json.dumps({"ring": ring, "rows": len(rows), "judged": len(results),
                      "passed": sum(r["verdict"] == "passed" for r in results),
                      "rejected": sum(r["verdict"] != "passed" for r in results),
                      "with_differences": sum(bool(r["differs"]) for r in results),
                      "survey_rows": len(survey), **found,
                      "seconds": round(time.time() - t0, 1), "peak_mb": _peak_mb()}), flush=True)
    return max(_status(results), 2 if found["files_no_row_names"] else 0) if results else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
