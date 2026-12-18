"""Exact forced-zero sets: the floating-point answers of the dense two-sided
solve turned into rational vectors that pass `src.check_exact_z` (brief 7).

Usage:  python -m src.stage3_exact_z RING [workers] [configurations ...]
                                          [store=results|cache] [redo=failed|all]
        python -m src.stage3_exact_z check RING

Nothing in this module is trusted. It produces a file per configuration in
the format of `src/check_exact_z.py`; whether the file proves anything is
decided by that checker alone, which is called on every file written here.
A rounding that fails is recorded with the condition that failed. It is not
evidence against the set: only "no exact vectors were found this way".

Input. For a configuration with ring size RING the floating-point answer of
`two_sided` (src/stage3_merge_survey.py), as stored by the survey's
`other RING ... check=dense` in .cache/outside_zero_r{RING}/N.dense.npz:
the claimed set Z_0 (`in_z`), a certificate y and a witness x. This module
does not run that solve. Without configurations on the command line all
configurations of the ring with a complete stored answer are taken; an
incomplete answer is taken only if the configuration is named.

Method. B is the 0/1 matrix of `relation_matrix`, Ext the extending
colourings (computed exactly, as in the checker), N the others, O = N minus
Z_0. Let M be the rows of B on Ext and on Z_0. An exact certificate that is 0
on O is a vector y with M^T y = 0; an exact witness that is 0 on Z_0 is a
vector x with M x = 0. Both are found with the same square matrix:

  1. Order the rows of M by their number of ones, fewest first (`sparse`),
     and take the first independent rows P (elimination modulo the prime
     2^61 - 1, with python-flint; see `first_independent_rows`). Then take the first
     independent columns C of M[P]. A = M[P, C] is square and, unless the
     prime misled, invertible. Measured (rings 9 to 12): with this order
     the exact solutions below come out with denominator 1 or a few digits;
     with the rows of Ext first the denominators had 12 digits at ring 10,
     about 70 at ring 11 and 254 at ring 12.
  2. Certificate: on the rows F outside P put y = the floating-point y
     rounded to a multiple of 1/D; on P solve A^T y_P = -(M[F, C])^T y_F
     exactly (`fmpz_mat.solve`). If P really spans the rows of M this y has
     M^T y = 0. It proves Z_0 if it is positive on Z_0; the rows of Z_0
     inside P are the ones at risk, and they stay near the floating-point
     values (which are at least 1) if D is large enough.
  3. Witness: on the columns outside C put x = the floating-point x rounded
     to a multiple of 1/D; on C solve A x_C = -(M[P, rest]) x_rest exactly.
     It proves the complement if Bx > 0 on O (the floating-point x has
     Bx >= 1 there).
  4. D is the smallest power of ten up to 10^12 (`LADDER`) for which a
     floating-point prediction of the exact solution keeps a margin of
     `MARGIN`. If the exact vector
     fails the checker's conditions, larger D are tried (10^6 and 10^12
     times as large), and then the other row order (`large y`: Ext first, then Z_0 by decreasing y). Every
     attempt is recorded.

The vectors are tested with the checker's own `check_certificate` and
`check_witness`, the passing ones are written to one file, and the file is
read back and judged by the checker's `check`. The record keeps that verdict.

Results. One json per configuration in .cache/exact_z_r{RING}/N.json (a
configuration with such a file is not computed again, provided its vector
file is still the one the record names, by the SHA-256 of its text;
`redo=failed` repeats those not exact, `redo=all` all the configurations
named) and one row per
configuration tried in results/stage3_exact_z_r{RING}.csv (rows of other
configurations stay). The vector files go to results/exact_z_r{RING}/ for
ring size 9 and to .cache/exact_z_r{RING}/ otherwise, unless `store=` says
where. The column `stored_z` compares Z_0 with the set Z the survey stored
(.cache/forced_zero_r{RING}/); an exact Z that differs from it is printed
as a CONTRADICTION and kept in the row.

The row describes the vector file as it is stored when the run ends. A run
that finds no passing vector writes no file and removes none: if a file of
an earlier run is there, the checker judges it again and the row gives that
verdict, with a remark in `failed` that the file is not from this run.

Every configuration runs in a process of its own. If such a process ends
without an answer (killed, for instance for lack of memory), that is printed
and counted, nothing is recorded for the configuration, and the batch goes
on; the same command run again takes it up.

`check RING` runs only the checker on the stored files of every row of the
csv and compares hashes and verdicts with the row; it needs neither the
floating-point answers nor python-flint.

The module imports on Windows: python-flint is imported where it is used,
and the peak memory (Unix `resource`) is left empty where it cannot be read.
"""
from __future__ import annotations

import csv
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

from .check_exact_z import (CACHE, COUNTED, RES, check, check_certificate, check_witness, default_files,
                            default_path, extending, file_hashes, read_file, write_file)
from .counting import relation_matrix
from .rsst_format import parse

PRIME = 2 ** 61 - 1                                           # a prime; pivots are chosen modulo it
LADDER = tuple(10 ** k for k in range(13))
MARGIN = 0.5                                                  # the float answers have y >= 1 on Z_0 and Bx >= 1 on O
ORDERS = ("sparse", "large y")
COLUMNS = ("index", "ring", "nonextending", "z0_size", "source", "exact", "certificate", "witness",
           "certificate_denominator", "certificate_digits", "witness_denominator", "witness_digits",
           "file", "file_bytes", "file_sha256", "text_sha256") + COUNTED[2:] + (
           "survey_csv", "stored_z", "rank", "free_rows", "free_columns", "attempts", "failed",
           "seconds_pivots", "seconds_fit", "seconds_solve", "seconds_check", "seconds", "peak_mb")


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------

def _peak_mb():
    """The largest memory this process has held so far, in MB, or None where
    the system does not say (Windows)."""
    try:
        import resource
    except ImportError:
        return None
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return round(peak / (1024 * 1024 if sys.platform == "darwin" else 1024))


def _replace(path: Path, text: str) -> None:
    """Write a text file under another name and move it into place (LF line ends)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    with tmp.open("w", newline="\n") as f:
        f.write(text)
    os.replace(tmp, path)


def float_answer(ring: int, config: int):
    """The stored answer of the dense two-sided solve: a dict with y, x, in_z,
    complete and `source` (what the csv will say), or None if there is none."""
    folder = CACHE / f"outside_zero_r{ring}"
    try:
        with np.load(folder / f"{config}.dense.npz") as saved:
            ans = {name: saved[name] for name in ("y", "x", "in_z")}
            ans["complete"] = bool(saved["complete"])
    except Exception:                                         # no file or a broken one
        return None
    cap = ""
    for name in (f"{config}.dense.json", f"{config}.dense.failed.json"):
        try:
            cap = f" cap {json.loads((folder / name).read_text())['cap']:g}"
            break
        except Exception:
            pass
    ans["source"] = f"dense two-sided{cap}, " + ("complete" if ans["complete"] else "NOT complete (lower bounds)")
    return ans


def stored_z(ring: int, config: int):
    """The set Z the survey's `zero` stored, as a boolean vector, or None."""
    try:
        one = CACHE / f"forced_zero_r{ring}" / f"{config}.npz"
        if one.exists():
            with np.load(one) as saved:
                return saved["Z"].astype(bool)
        with np.load(CACHE / f"forced_zero_r{ring}.npz") as saved:
            return saved[str(config)].astype(bool)
    except Exception:
        return None


def _times(M, V):
    """M V in floating point, for a 0/1 matrix M stored as int8 (in pieces: a
    float copy of the whole matrix would be large)."""
    out = np.zeros((M.shape[0],) + V.shape[1:])
    for s in range(0, M.shape[0], 2048):
        out[s:s + 2048] = M[s:s + 2048].astype(float) @ V
    return out


def _transposed_times(M, V):
    """M^T V in floating point, in pieces."""
    out = np.zeros((M.shape[1],) + V.shape[1:])
    for s in range(0, M.shape[0], 2048):
        out += M[s:s + 2048].T.astype(float) @ V[s:s + 2048]
    return out


# --------------------------------------------------------------------------
# pivots (modulo a prime) and exact solves
# --------------------------------------------------------------------------

def _modular(M, prime: int):
    """A 0/1 numpy matrix as a python-flint matrix modulo the prime."""
    from flint import nmod_mat
    return nmod_mat(M.shape[0], M.shape[1], np.ascontiguousarray(M).ravel().tolist(), prime)


def _leading_columns(R, rank: int) -> list:
    """The column of the leading entry of each of the first `rank` rows of a
    matrix in reduced row echelon form."""
    found, j = [], 0
    for i in range(rank):
        while int(R[i, j]) == 0:
            j += 1
        found.append(j)
        j += 1
    return found


def first_independent_columns(M, prime: int = PRIME):
    """The positions of the columns of M that are not combinations of earlier
    columns, computed modulo `prime` (so: of M modulo the prime)."""
    R, rank = _modular(M, prime).rref()
    return np.array(_leading_columns(R, rank), dtype=int)


def first_independent_rows(M, prime: int = PRIME, block: int = 0):
    """The positions of the rows of M that are not combinations of earlier
    rows (modulo the prime). The same set as `first_independent_columns` of
    the transposed matrix, found faster when M has many more rows than
    columns: the rows are taken in blocks (of as many rows as M has columns,
    or `block`), each block is multiplied by a basis K of {v : (pivot rows so
    far) v = 0}, and a row is new exactly if its row of the product is not a
    combination of the earlier rows of the product. K loses a column for
    every pivot row, so the later blocks are cheap."""
    from flint import nmod_mat
    n, m = M.shape
    block = block or max(m, 1)
    found, K, k = [], None, m                                 # K = None stands for the identity
    for s in range(0, n, block):
        if k == 0:
            break
        rows = M[s:s + block]
        T = _modular(rows, prime) if K is None else _modular(rows, prime) * K
        R, rank = T.transpose().rref()
        new = _leading_columns(R, rank)
        if not new:
            continue
        found += [s + i for i in new]
        if rank == k:
            break
        chosen = _modular(rows[new], prime)
        X, left = (chosen if K is None else chosen * K).nullspace()
        first = [0] * (k * left)                              # X has k columns; its first `left` are the basis
        for i in range(left):
            first[i * left + i] = 1
        X = X * nmod_mat(k, left, first, prime)
        K, k = (X if K is None else K * X), left
    return np.array(found, dtype=int)


def row_order(B, fr, z, y, order: str):
    """The rows of Ext (`fr`) and Z_0 (`z`) in the order in which pivots are
    looked for. "sparse": all of them by number of ones, fewest first.
    "large y": Ext first, then Z_0 by decreasing floating-point y."""
    if order == "sparse":
        rows = np.concatenate([fr, z])
        return rows[np.argsort(B[rows].sum(axis=1, dtype=np.int64), kind="stable")]
    if order == "large y":
        return np.concatenate([fr, z[np.argsort(-y[z], kind="stable")]])
    raise ValueError(order)


def exact_solve(A, rhs):
    """The solution of A v = rhs for a square 0/1 matrix A and a list of
    integers, as a list of (numerator, denominator) with Python integers.
    Raises ZeroDivisionError if A is singular."""
    from flint import fmpz_mat
    S = fmpz_mat(A.tolist()).solve(fmpz_mat(len(rhs), 1, [int(v) for v in rhs]))
    return [(int(S[i, 0].p), int(S[i, 0].q)) for i in range(len(rhs))]


def _column_sums(M, values):
    """For every column j of the 0/1 matrix M: the sum of the Python integers
    values[i] over the rows i with M[i, j] = 1. Exact."""
    values = np.array(values + [0], dtype=object)[:-1]        # an object array, also when it is empty
    return [sum(values[np.flatnonzero(M[:, j])].tolist()) for j in range(M.shape[1])]


def _over_common_denominator(pairs):
    """Fractions given as (numerator, denominator) -> (integers, denominator)."""
    from math import lcm
    den = lcm(1, *{q for _, q in pairs})
    return [p * (den // q) for p, q in pairs], den


def _pick(margins: dict):
    """The smallest D of the ladder whose predicted margin is enough, or the largest D."""
    for D in LADDER:
        if margins[D] >= MARGIN:
            return D
    return LADDER[-1]


def _tries(margins: dict) -> list:
    """The values of D tried in turn: the predicted one, then 10^6 and 10^12
    times it. If no D of the ladder is predicted to work, only the largest is
    tried: the prediction can be wrong, but then a still larger D does not help."""
    D = _pick(margins)
    return [D, D * 10 ** 6, D * 10 ** 12] if margins[D] >= MARGIN else [D]


# --------------------------------------------------------------------------
# the two roundings
# --------------------------------------------------------------------------

def certificate_margins(M, A, P, C, y_rows, on_z) -> dict:
    """For every D of the ladder: the smallest value on Z_0 that the
    certificate is predicted to have. Floating point: the floating-point y,
    plus the rounding on the free rows, plus what that rounding changes on
    the pivot rows (a floating-point solve of the change alone, which is
    small, so the error of that solve is small too)."""
    F = np.setdiff1d(np.arange(M.shape[0]), P)
    rounded = np.stack([np.rint(y_rows[F] * D) / D for D in LADDER], axis=1)
    lowest = np.full(len(LADDER), np.inf)
    if len(P) and on_z[P].any():
        change = np.linalg.solve(A.T.astype(float), -_transposed_times(M[F][:, C], rounded - y_rows[F][:, None]))
        lowest = np.minimum(lowest, (y_rows[P][:, None] + change)[on_z[P]].min(axis=0))
    if on_z[F].any():
        lowest = np.minimum(lowest, rounded[on_z[F]].min(axis=0))
    return {D: float(v) for D, v in zip(LADDER, lowest)}


def exact_certificate(M, A, P, C, rows, y_rows, D: int, size: int):
    """The certificate of step 2 of the module docstring for one D, as
    (integers over all `size` colourings, denominator). Zero outside `rows`."""
    F = np.setdiff1d(np.arange(M.shape[0]), P)
    free = [int(round(float(v) * D)) for v in y_rows[F]]
    solved = exact_solve(A.T, [-s for s in _column_sums(M[F][:, C], free)])
    pairs = [(0, 1)] * size
    for i, k in zip(rows[F].tolist(), free):
        pairs[i] = (k, D)
    for i, (p, q) in zip(rows[P].tolist(), solved):
        pairs[i] = (p, q * D)
    return _over_common_denominator(pairs)


def witness_margins(B_o, M, A, P, C, x) -> dict:
    """For every D of the ladder: the smallest (Bx) on O that the witness is
    predicted to have (floating point, as in `certificate_margins`: the
    floating-point x plus the change that the rounding makes)."""
    rest = np.setdiff1d(np.arange(M.shape[1]), C)
    if len(rest) == 0 or B_o.shape[0] == 0:
        return {D: (0.0 if B_o.shape[0] else np.inf) for D in LADDER}
    change = np.zeros((M.shape[1], len(LADDER)))
    change[rest] = np.stack([np.rint(x[rest] * D) / D for D in LADDER], axis=1) - x[rest][:, None]
    if len(C):
        change[C] = np.linalg.solve(A.astype(float), -_times(M[P][:, rest], change[rest]))
    return {D: float(v) for D, v in zip(LADDER, (_times(B_o, x[:, None]) + _times(B_o, change)).min(axis=0))}


def exact_witness(M, A, P, C, x, D: int):
    """The witness of step 3 of the module docstring for one D, as (integers
    over all partitions, denominator)."""
    rest = np.setdiff1d(np.arange(M.shape[1]), C)
    free = [int(round(float(v) * D)) for v in x[rest]]
    solved = exact_solve(A, [-s for s in _column_sums(M[P][:, rest].T, free)])
    pairs = [(0, 1)] * M.shape[1]
    for j, k in zip(rest.tolist(), free):
        pairs[j] = (k, D)
    for j, (p, q) in zip(C.tolist(), solved):
        pairs[j] = (p, q * D)
    return _over_common_denominator(pairs)


def _first_failure(conditions) -> str:
    """'' if every condition of the checker holds, or else the first that fails."""
    return next((f"{what}: {how}" for what, how in conditions if how), "")


# --------------------------------------------------------------------------
# one configuration
# --------------------------------------------------------------------------

def vector_path(ring: int, config: int, store: str = "") -> Path:
    """The one file this module writes for a configuration. `store`:
    "results" or "cache" (default: results for ring size 9, cache otherwise)."""
    return default_path(ring, config, "", store or ("results" if ring == 9 else "cache"), gz=True)


def judge_file(rec: dict, path: Path, written: bool, failed: str = "") -> str:
    """Have the checker judge the vector file at `path` and put its verdict,
    the file's size and hashes, the merge counts and the comparison with the
    stored Z into the record. `written`: the file was written in this run.
    Returns `failed` with what the checker has to add."""
    ring, config = rec["ring"], rec["index"]
    verdict = check(ring, config, [path], show=False)
    try:
        shown = path.relative_to(RES.parent).as_posix()
    except ValueError:
        shown = str(path)
    rec.update(exact="yes" if verdict["ok"] else "no", certificate=verdict["certificate"], witness=verdict["witness"],
               file=shown, file_bytes=path.stat().st_size)
    if verdict["files"]:                                      # none if the file cannot be read (cut off, say)
        rec.update(file_sha256=verdict["files"][0]["file_sha256"], text_sha256=verdict["files"][0]["text_sha256"])
    for name in ("nonextending", "z0_size"):                  # of the file, which may be older than the float answer
        if name in verdict:
            rec[name] = verdict[name]
    for side in ("certificate", "witness"):
        if verdict[f"{side}_denominator"] is not None:
            rec[f"{side}_denominator"] = str(verdict[f"{side}_denominator"])
            rec[f"{side}_digits"] = verdict[f"{side}_digits"]
    notes = [failed] if failed else []
    if not written:
        notes.append("this run wrote no vector file: the file named in the row is from an earlier run, judged again")
    if not verdict["ok"] and verdict["failed"]:
        notes.append("the checker rejects the file: " + "; ".join(verdict["failed"]))
    if verdict["ok"]:
        rec["counts"], rec["survey_csv"] = verdict["counts"], verdict["csv"]
    Z = stored_z(ring, config)
    if verdict["certificate"] == "passed":                    # then the file's Z_0 lies inside Z, exactly
        in_file = np.zeros(verdict["extending"] + verdict["nonextending"], dtype=bool)
        in_file[read_file(path)["z0"]] = True
        if Z is None:
            rec["stored_z"] = "no stored Z" if verdict["ok"] else ""
        elif Z.shape != in_file.shape:
            rec["stored_z"] = f"not comparable: the stored Z has {Z.size} entries for {in_file.size} colourings"
        elif verdict["ok"]:
            rec["stored_z"] = "equal" if (Z == in_file).all() else (
                f"CONTRADICTION: the exact Z has {int(in_file.sum())} colourings, the stored Z "
                f"{int(Z.sum())}; {int((Z & ~in_file).sum())} only in the stored Z, "
                f"{int((in_file & ~Z).sum())} only in the exact Z")
        else:
            beyond = int((in_file & ~Z).sum())
            rec["stored_z"] = (f"certificate only: the {int(in_file.sum())} colourings proved to be in Z are all in the "
                               f"stored Z ({int(Z.sum())})" if not beyond else
                               f"CONTRADICTION: {beyond} colourings proved to be in Z are not in the stored Z")
    return "; ".join(notes)


def exact_z(ring: int, config: int, store: str = "", show: bool = False) -> dict:
    """Round the stored floating-point answer of one configuration, write the
    vectors that pass, and have the checker judge the file. Nothing is raised
    for a rounding that fails. `store`: "results" or "cache" (default:
    results for ring size 9, cache otherwise). If no vector passes, no file
    is written; a file of an earlier run that is there is judged again and
    the record describes it (see `judge_file`).

    Returns a record (a dict that goes into json unchanged):
      index, ring, nonextending, z0_size, source   (z0_size: of the set in
                     the vector file if there is one, else of the float answer)
      exact          "yes" if the checker says Z = Z_0 is proved by the file,
                     else "no"
      certificate, witness    the checker's verdict on the file: "passed",
                     "failed", "missing" (no passing vector was found, so none
                     was written) or "not needed"
      certificate_denominator, certificate_digits, witness_denominator,
      witness_digits          as counted by the checker (digits: of the
                     largest numerator); the denominators as text
      file, file_bytes, file_sha256, text_sha256   the vector file ("" if none)
      counts         the merge counts recomputed by the checker from the exact
                     Z, and `survey_csv`: "equal", "differs: ..." or "no row"
      stored_z       how Z_0 compares with the set stored by the survey (if
                     only the certificate passed: whether the colourings it
                     proves to be in Z are in the stored set)
      rank, free_rows, free_columns   of M with the pivots that were used last
      attempts       every rounding tried: side, row order, D, the predicted
                     margin, and "passed" or the condition that failed
      failed         what is missing for "exact", in words ("" if nothing)
      seconds_pivots, seconds_fit, seconds_solve, seconds_check, seconds,
      peak_mb        times per stage, and the largest memory of the process
                     (None where it cannot be read); peak_at: the same after
                     each stage"""
    t0 = time.time()
    say = (lambda *a: print(f"  [{config}] {time.time() - t0:6.0f}s", *a, flush=True)) if show else (lambda *a: None)
    spent = dict(pivots=0.0, fit=0.0, solve=0.0, check=0.0)
    rec = dict(index=config, ring=ring, nonextending="", z0_size="", source="", exact="no", certificate="missing",
               witness="missing", certificate_denominator="", certificate_digits="", witness_denominator="",
               witness_digits="", file="", file_bytes="", file_sha256="", text_sha256="", counts={}, survey_csv="",
               stored_z="", rank="", free_rows="", free_columns="", attempts=[], failed="", peak_at={})

    path = vector_path(ring, config, store)

    def finish(failed: str = "", written: bool = False):
        if path.exists():                                     # the row describes the file as stored
            t = time.time()
            failed = judge_file(rec, path, written, failed)
            spent["check"] += time.time() - t
            rec["peak_at"]["checker"] = _peak_mb()
        rec["failed"] = failed
        for name, v in spent.items():
            rec[f"seconds_{name}"] = round(v, 1)
        rec["seconds"] = round(time.time() - t0, 1)
        rec["peak_mb"] = _peak_mb()
        return rec

    ans = float_answer(ring, config)
    if ans is None:
        return finish(f"no floating-point answer in .cache/outside_zero_r{ring}/{config}.dense.npz: nothing to round")
    B = relation_matrix(ring)
    ext_list = extending(ring, config)                        # exact, the checker's own
    ext = np.array(ext_list, dtype=bool)
    y, x, in_z = ans["y"], ans["x"], ans["in_z"].astype(bool)
    rec.update(nonextending=int((~ext).sum()), z0_size=int(in_z.sum()), source=ans["source"])
    if in_z.shape != ext.shape or (in_z & ext).any():
        return finish("the floating-point answer names extending colourings as forced to zero: not used")
    fr, z, out = np.flatnonzero(ext), np.flatnonzero(in_z), np.flatnonzero(~ext & ~in_z)
    z0 = set(z.tolist())
    need_witness = len(out) > 0
    good = dict(certificate=None, witness=None)               # the vectors that passed

    def attempt(side, order, D, margin, make, test):
        """One exact rounding; True if it passes the checker's conditions."""
        t = time.time()
        try:
            numbers, den = make(D)
            spent["solve"] += time.time() - t
            t = time.time()
            how = _first_failure(test(numbers, den))
            spent["check"] += time.time() - t
        except ZeroDivisionError:
            spent["solve"] += time.time() - t
            numbers, how = None, "the pivot matrix is singular (pivots are chosen modulo a prime)"
        rec["attempts"].append(dict(side=side, order=order, D=D,
                                    predicted_margin=round(float(margin), 4) if np.isfinite(margin) else None,
                                    result="passed" if not how else "failed: " + how))
        say(f"{side}, rows {order}, D {D:g}, predicted margin {margin:.3g}: " + ("passed" if not how else how))
        if not how:
            good[side] = (numbers, den)
        return not how

    no_x = need_witness and not np.any(x)
    if no_x:
        rec["attempts"].append(dict(side="witness", order="", D="", predicted_margin="",
                                    result="failed: the floating-point answer has no witness (x = 0)"))
    for order in ORDERS:
        if good["certificate"] and (good["witness"] or not need_witness or no_x):
            break
        t = time.time()
        rows = row_order(B, fr, z, y, order)
        M = B[rows]
        P = first_independent_rows(M)
        C = first_independent_columns(M[P])
        A = M[P][:, C]
        spent["pivots"] += time.time() - t
        rec["peak_at"][f"pivots ({order})"] = _peak_mb()
        rec.update(rank=len(P), free_rows=M.shape[0] - len(P), free_columns=M.shape[1] - len(C))
        say(f"rows {order}: M {M.shape[0]} x {M.shape[1]}, rank {len(P)} modulo the prime, "
            f"{int(ext[rows[P]].sum())} of the pivot rows in Ext, {M.shape[1] - len(C)} free columns")
        if len(C) != len(P):                                  # cannot happen for a true rank
            rec["attempts"].append(dict(side="both", order=order, D="", predicted_margin="",
                                        result=f"failed: {len(P)} pivot rows but {len(C)} pivot columns"))
            continue
        if not good["certificate"]:
            t = time.time()
            try:
                margins = certificate_margins(M, A, P, C, y[rows], in_z[rows])
            except np.linalg.LinAlgError:                     # singular in floating point: let the exact solve say
                margins = {D: -np.inf for D in LADDER}
            spent["fit"] += time.time() - t
            for D in _tries(margins):
                if attempt("certificate", order, D, margins.get(D, np.nan),
                           lambda D: exact_certificate(M, A, P, C, rows, y[rows], D, len(ext)),
                           lambda numbers, den: check_certificate(B, ext_list, z0, numbers, den)):
                    break
            rec["peak_at"][f"certificate ({order})"] = _peak_mb()
        if need_witness and not good["witness"] and not no_x:
            if len(C) == M.shape[1]:
                rec["attempts"].append(dict(side="witness", order=order, D="", predicted_margin="",
                                            result="failed: Bx = 0 on Ext and Z_0 only for x = 0 (rank modulo the "
                                                   "prime = number of partitions), so no witness is 0 on Z_0"))
                continue
            t = time.time()
            try:
                margins = witness_margins(B[out], M, A, P, C, x)
            except np.linalg.LinAlgError:
                margins = {D: -np.inf for D in LADDER}
            spent["fit"] += time.time() - t
            for D in _tries(margins):
                if attempt("witness", order, D, margins.get(D, np.nan),
                           lambda D: exact_witness(M, A, P, C, x, D),
                           lambda numbers, den: check_witness(B, ext_list, z0, numbers, den)[0]):
                    break
            rec["peak_at"][f"witness ({order})"] = _peak_mb()

    missing = [side for side in ("certificate", "witness")
               if not good[side] and (side == "certificate" or need_witness)]
    failed = "; ".join(f"no {side} found: " + "; ".join(
        f"{a['order']}, D {a['D']}: {a['result']}" for a in rec["attempts"] if a["side"] in (side, "both"))
        for side in missing)
    if not (good["certificate"] or good["witness"]):
        return finish(failed)

    # the passing vectors go into one file, and the checker judges the file (in `finish`)
    for old in default_files(ring, config):                   # files of an earlier attempt would be read too
        if old != path and old.parent == path.parent:
            old.unlink()
    write_file(path, ring, config, sorted(z0), good["certificate"], good["witness"])
    return finish(failed, written=True)


# --------------------------------------------------------------------------
# the batch
# --------------------------------------------------------------------------

def csv_row(rec: dict) -> dict:
    """A record as one row of the csv (columns: `COLUMNS`). The denominators
    are written in full, however long."""
    row = {name: rec.get(name, "") for name in COLUMNS}
    row.update({name: rec.get("counts", {}).get(name, "") for name in COUNTED[2:]})
    row["attempts"] = "; ".join(f"{a['side']}, rows {a['order']}, D {a['D']}: {a['result']}"
                                for a in rec.get("attempts", []))
    return {name: "" if v is None else str(v) for name, v in row.items()}


def write_csv(ring: int, records) -> Path:
    """Put the rows of `records` into results/stage3_exact_z_r{ring}.csv. Rows
    of other configurations already there stay; rows are sorted by index."""
    path = RES / f"stage3_exact_z_r{ring}.csv"
    rows = {}
    if path.exists():
        with path.open(newline="") as f:
            rows = {int(row["index"]): {name: row.get(name, "") for name in COLUMNS} for row in csv.DictReader(f)}
    for rec in records:
        rows[int(rec["index"])] = csv_row(rec)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    path.parent.mkdir(parents=True, exist_ok=True)
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows[i] for i in sorted(rows))
    os.replace(tmp, path)
    return path


def _record_path(ring: int, config: int) -> Path:
    return CACHE / f"exact_z_r{ring}" / f"{config}.json"


def _stored_record(ring: int, config: int):
    """The record of a configuration that is finished, or None."""
    try:
        rec = json.loads(_record_path(ring, config).read_text())
        return rec if rec.get("index") == config and "seconds" in rec else None
    except Exception:
        return None


def _one(job):
    """One configuration of the batch: the record, kept as json. An error in
    the code is recorded as a failure of this configuration, not raised."""
    ring, config, store = job
    try:
        rec = exact_z(ring, config, store)
    except MemoryError as e:                                  # says nothing about the configuration: not kept
        return dict(index=config, ring=ring, exact="no", failed=f"MemoryError: {e}", not_kept=True)
    except Exception as e:
        rec = dict(index=config, ring=ring, exact="no", seconds=0)
        failed = f"error in the rounding code, {type(e).__name__}: {e}"
        try:                                                  # a file that is there is still described
            path = vector_path(ring, config, store)
            rec["failed"] = judge_file(rec, path, False, failed) if path.exists() else failed
        except Exception as e2:
            rec["failed"] = f"{failed}; and judging the stored file, {type(e2).__name__}: {e2}"
    _replace(_record_path(ring, config), json.dumps(rec) + "\n")
    return rec


def _work(job, pipe) -> None:
    """What a worker process does: one configuration, the record sent back."""
    pipe.send(_one(job))
    pipe.close()


def _in_processes(jobs, workers: int):
    """Run `_one` on every job, each in a process of its own (so the memory of
    one is given back before the next), at most `workers` at a time. Yields
    the records as they come. A process that ends without sending one (it was
    killed, for instance by the system for lack of memory) yields a record
    marked `died` and `not_kept`; the others go on."""
    from multiprocessing import Pipe, Process
    waiting, running = list(jobs), []
    while waiting or running:
        while waiting and len(running) < workers:
            job = waiting.pop(0)
            here, there = Pipe(duplex=False)
            proc = Process(target=_work, args=(job, there))
            proc.start()
            there.close()
            running.append((job, proc, here))
        time.sleep(0.2)
        for item in list(running):
            job, proc, here = item
            if here.poll():
                try:
                    rec = here.recv()
                except EOFError:                              # the pipe was closed and nothing had been sent
                    rec = None
                proc.join()
            elif not proc.is_alive():
                rec = None
            else:
                continue
            if rec is None:
                rec = dict(index=job[1], ring=job[0], exact="no", not_kept=True, died=True,
                           failed=f"the worker process ended without an answer (exit code {proc.exitcode}; "
                                  "a negative code is the signal that killed it): nothing recorded, run again")
            here.close()
            running.remove(item)
            yield rec


def _file_as_recorded(rec: dict, ring: int, config: int, store: str) -> bool:
    """True if the vector file is still the one the stored record describes:
    the text has the recorded SHA-256, or the record names no file and there
    is none. (The file is hashed, not checked again: `check RING` does that.)"""
    try:
        if rec.get("file"):
            return file_hashes(RES.parent / rec["file"])["text_sha256"] == rec.get("text_sha256")
        return not vector_path(ring, config, store).exists()
    except Exception:                                         # no such file, or one that cannot be read
        return False


def _line(rec: dict, cached: bool = False) -> str:
    """One line of the batch's output for a configuration."""
    if rec.get("not_kept"):
        return f"configuration {rec['index']:>3}: NO ANSWER; {rec.get('failed', '')}"
    text = (f"configuration {rec['index']:>3}: " + ("EXACT" if rec.get("exact") == "yes" else "not exact")
            + f", Z_0 {rec.get('z0_size', '')} of {rec.get('nonextending', '')}, certificate "
            f"{rec.get('certificate', 'missing')}, witness {rec.get('witness', 'missing')}")
    if rec.get("certificate_digits") != "" and rec.get("certificate_digits") is not None:
        text += f", digits {rec['certificate_digits']}/{rec.get('witness_digits') or '-'}"
    if rec.get("file_bytes"):
        text += f", file {rec['file_bytes']} bytes"
    if rec.get("survey_csv"):
        text += f", merge counts: {rec['survey_csv']}" + (
            "   <-- CONTRADICTS THE SURVEY CSV" if rec["survey_csv"].startswith("differs") else "")
    if rec.get("stored_z"):
        text += f", stored Z: {rec['stored_z']}" + (
            "   <-- !!!" if rec["stored_z"].startswith(("CONTRA", "not comparable")) else "")
    if rec.get("failed"):
        text += f"; {rec['failed']}"
    text += f"; {rec.get('seconds', 0):.0f}s"
    if rec.get("peak_mb"):
        text += f", peak {rec['peak_mb']} MB"
    return text + (" (from an earlier run; the file has the recorded hash, it was not checked again)" if cached else "")


def batch(ring: int, workers: int = 1, only=(), store: str = "", redo: str = "") -> list:
    """Round and check the configurations of one ring size (see the module
    docstring), one process per configuration, at most `workers` at a time.
    Returns the records."""
    t0 = time.time()
    of_ring = [c.index for c in parse() if c.r == ring]
    wrong = sorted(set(only) - set(of_ring))
    if wrong:
        raise SystemExit(f"not configurations of ring size {ring}: {wrong}")
    if only:
        chosen = sorted(set(only))
    else:
        chosen = [i for i in of_ring if (a := float_answer(ring, i)) is not None and a["complete"]]
        left = sorted(set(of_ring) - set(chosen))
        print(f"ring size {ring}: {len(chosen)} configurations with a complete dense answer"
              + (f"; not taken (none, or not complete): {left}" if left else ""), flush=True)
    records, jobs = [], []
    for i in chosen:
        rec = _stored_record(ring, i)
        again = redo == "all" or (redo == "failed" and rec is not None and rec.get("exact") != "yes")
        if rec is not None and not again and not _file_as_recorded(rec, ring, i, store):
            print(f"configuration {i:>3}: the vector file is not the one the stored record describes: done again",
                  flush=True)
            again = True
        if rec is None or again:
            jobs.append((ring, i, store))
        else:
            records.append(rec)
            print(_line(rec, cached=True), flush=True)
    if records:
        write_csv(ring, records)
    lost = []
    for rec in _in_processes(jobs, max(1, workers)):
        print(_line(rec), flush=True)
        if rec.get("not_kept"):
            lost.append(rec["index"])
        else:
            records.append(rec)
            write_csv(ring, [rec])
    exact = sorted(r["index"] for r in records if r.get("exact") == "yes")
    rest = sorted(r["index"] for r in records if r.get("exact") != "yes")
    bad = sorted(r["index"] for r in records if str(r.get("stored_z", "")).startswith("CONTRA")
                 or str(r.get("survey_csv", "")).startswith("differs"))
    print(f"ring size {ring}: {len(records)} configurations; exactly checked: {len(exact)}; not exact: {len(rest)} "
          f"{rest if rest else ''}; contradictions with stored answers: {len(bad)} {bad if bad else ''}; "
          + (f"NO ANSWER (worker process died or out of memory; run again): {len(lost)} {sorted(lost)}; " if lost else "")
          +          f"total time {time.time() - t0:.0f}s; rows in {RES.name}/stage3_exact_z_r{ring}.csv", flush=True)
    return records


def recheck(ring: int) -> bool:
    """Run the checker on the stored vector files of every row of the csv and
    compare its verdict and the hashes with the row. Rows whose files are not
    here (they are kept in .cache/ for ring sizes other than 9) are listed
    and not counted. True if every row that could be checked agrees."""
    path = RES / f"stage3_exact_z_r{ring}.csv"
    if not path.exists():
        raise SystemExit(f"{path} does not exist")
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    checked, wrong, absent = 0, [], []
    for row in rows:
        config = int(row["index"])
        files = default_files(ring, config)
        if not files:
            absent.append(config)
            print(f"configuration {config:>3}: no vector files here; the row says exact: {row['exact']} (not checked)")
            continue
        verdict = check(ring, config, files, show=False)
        hashes = verdict["files"][0] if verdict["files"] else dict(file_sha256="", text_sha256="")
        now = dict(exact="yes" if verdict["ok"] else "no", certificate=verdict["certificate"],
                   witness=verdict["witness"], text_sha256=hashes["text_sha256"])
        for side in ("certificate", "witness"):
            for what in ("denominator", "digits"):
                v = verdict[f"{side}_{what}"]
                now[f"{side}_{what}"] = "" if v is None else str(v)
        if verdict["ok"]:
            now.update({name: verdict["counts"][name] for name in COUNTED[2:]})
        differ = [f"{name}: {v} now, {row[name]} in the row" for name, v in now.items() if v != row[name]]
        if len(files) != 1:
            differ.append(f"{len(files)} files instead of one")
        note = "" if hashes["file_sha256"] == row["file_sha256"] else \
            " (same text; the compressed bytes differ from the row's file_sha256)"
        checked += 1
        if differ:
            wrong.append(config)
        print(f"configuration {config:>3}: " + ("EXACT" if verdict["ok"] else "REJECTED") + ", "
              + ("as in the row" + note if not differ else "DIFFERS FROM THE ROW: " + "; ".join(differ)))
    print(f"ring size {ring}: {len(rows)} rows; checked {checked}; "
          + (f"differing from their row: {wrong}" if wrong else "all checked rows as stored")
          + (f"; no files here for {len(absent)}: {absent}" if absent else ""))
    return not wrong


def main(argv) -> int:
    if len(argv) >= 2 and argv[0] == "check":
        return 0 if recheck(int(argv[1])) else 1
    words = [a for a in argv if "=" not in a]
    options = dict(a.split("=", 1) for a in argv if "=" in a)
    if not words or set(options) - {"store", "redo"} or options.get("store", "cache") not in ("results", "cache") \
            or options.get("redo", "all") not in ("failed", "all"):
        print(__doc__.split("\n\n")[1])
        return 1
    numbers = [int(a) for a in words]
    batch(numbers[0], numbers[1] if len(numbers) > 1 else 1, numbers[2:], options.get("store", ""),
          options.get("redo", ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
