"""Exact forced-zero sets: the floating-point answers of the dense two-sided
solve turned into rational vectors that pass `src.check_exact_z` (brief 7).

Usage:  python -m src.stage3_exact_z RING [workers] [configurations ...]
                                          [store=results|cache] [redo=failed|all]
        python -m src.stage3_exact_z run RING [configurations ...] [memory=GIB] [seconds=N]
                                              [cap=N] [limit=SECONDS] [maxit=N] [redo=failed|all]
        python -m src.stage3_exact_z check RING
        python -m src.stage3_exact_z keep RING CONFIG [CONFIG ...]
        python -m src.stage3_exact_z sizes RING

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
     attempt is recorded. An exact solve that finds its matrix singular
     is recorded once and no larger D is tried in that row order (the
     matrix does not depend on D); the record names whose columns they
     were (`PRIME_SINGULAR`, `QR_SINGULAR`). One kind of failure goes to the other row order
     at once (`NOT_FROM_ROUNDING`): a negative entry ("y >= 0 on N", or
     "Bx >= 0 on N" for a witness) in a vector whose D was predicted to
     keep the margin. The prediction covers what the rounding does, so the
     negative entry has another cause (the floating-point vector is not
     near an exact one for these pivots), and a larger D moves the vector
     by less than the rounding at this D did. On record: configuration 347
     at ring size 12 and 596 at ring size 13 failed that way at three D
     each (on 376, 376, 376 and on 972, 973, 973 colourings) before the
     other order passed; at ring size 13 each such solve took 15 minutes.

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

`run RING` is the whole chain for a ring size whose dense answers do not
exist yet (written for ring size 13), one configuration after the other and
never two heavy processes at once: see `run`. It can be stopped and started
again with the same command.

`check RING` runs only the checker on the stored files of every row of the
csv and compares hashes and verdicts with the row; it needs neither the
floating-point answers nor python-flint.

`keep RING CONFIG ...` copies the vector files of the named configurations
from .cache/ to results/exact_z_r{RING}/ (byte for byte, the SHA-256 compared
with the row, the checker run on the copy) and names the copy in the row;
`sizes RING` adds up the bytes of the vector files. The checker looks in
results/ first, so after `keep` it is the copy that `check RING` judges. A
later rounding of a kept configuration (`redo=all`) would write to .cache/
again and leave the copy in results/ as it is: run `keep` again then.

The witness fallback. If the cached x gives no witness (it is 0 where the
dense answer was not complete, or its rounding failed), a floating-point x
is computed afresh from a small linear programme in the kernel of M
(`kernel_lp_witness`; the programme is solved in floating point, and where
it goes to HiGHS its matrix is computed exactly) and rounded and solved
exactly as in step 3. The
attempt says that its x is from that programme. If the programme has
optimum 0 the attempt says so: that is a floating-point verdict that Z is
larger than Z_0, to be reported, and no proof of it. A small programme goes
to HiGHS; one whose matrix has more than `LP_DIRECT_ENTRIES` entries (none
up to ring size 12 so far; at ring size 13 every one that got this far) is solved by
`interior_point_margin`, in the memory of that matrix, which is then made
in floating point: the attempt then
names the margin reached and the bound instead of an optimum; there only a
bound of at most 1e-9 is the floating-point verdict, any other end without
a positive margin says that no witness was found and no more. On that path
the pivot columns of M[P] are chosen anew by a QR factorisation with column
pivoting (`steady_columns`), for the programme and for the exact solve of
its x: with the first independent columns the kernel basis of 460 has
entries of 1e13, and the exact x built from the rounded free entries was
far from the floating-point one (notes/cloud-witness-ring13.md). The exact
solve and the checker are the same; only which entries are rounded and
which are solved for differs.

The linear algebra (brief 10). The pivots of step 1 and the exact solves of
steps 2 and 3 are done by src/float_modular.py: the pivots by elimination
modulo two primes of about 21 bits in float64 arrays (exact arithmetic on
whole numbers; the numpy matrix product does the work), accepted only if
both primes give the same rows and columns, else found with python-flint
modulo 2^61 - 1 as before (`pivots`); the solves by p-adic lifting with one
inverse of A modulo a small prime that all solves of a row order share,
each solution confirmed in whole numbers before it is used (`Lifting`).
The pivots are the same sets and the solutions the same fractions as
before, unless one of the primes misled; the vector files written are the
same byte for byte (checked on every configuration of ring sizes 6 to 11
and on 29 of ring size 12: notes/cloud-roundspeed.md). The record of a
configuration says under `linear_algebra` which way its pivots were found
and whether the float path gave up anywhere. Which path is taken
(`fast_for`): up to ring size 12 (`FAST_UP_TO`) the float path; above it,
where the float path has never been run, the old path (python-flint for the
pivots, `fmpz_mat.solve` for every solve). EXACT_Z_LINEAR=flint in the
environment gives the old path for every ring size, EXACT_Z_LINEAR=float
the float path for every ring size. An error or a MemoryError in the float
path is not the end of the configuration: the step is done again the old
way and the record says so. (A hang inside the BLAS library cannot be
caught here; `run` stops a step that uses no processor time.)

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
# Failures of an attempt after which larger D are not tried in the same row order (see step 4 of the
# module docstring): the checker's condition, as its text starts.
NOT_FROM_ROUNDING = ("certificate: y >= 0 on N", "witness: Bx >= 0 on N")
# The linear algebra: "float" (src/float_modular.py) or "flint" (as it was up to brief 9: pivots with python-flint
# modulo `PRIME`, every exact solve by `fmpz_mat.solve`). Without EXACT_Z_LINEAR in the environment: float up to
# ring size `FAST_UP_TO`, the largest at which the float path has been run and compared, flint above it.
# EXACT_Z_LINEAR=flint or =float chooses one for every ring size.
FAST_UP_TO = 12
LP_DIRECT_ENTRIES = 500_000                                   # the witness fallback: a programme with more entries does not go to HiGHS
LP_GAP = 0.01                                                 # ... and is solved until the margin is within this of the bound
LP_MAXIT = 200                                                # ... in at most so many steps
# the record of the witness fallback where the exact kernel basis ("highs") finds the pivot matrix singular
EXACTLY_SINGULAR = "the pivot matrix is singular (exactly: the python-flint solve of the kernel basis says so)"
# the records of an exact solve that finds its matrix singular: with the pivot columns of the row order (`pivots`),
# and with those that the interior path of the fallback chose for itself (`steady_columns`)
PRIME_SINGULAR = "the pivot matrix is singular (pivots are chosen modulo a prime)"
QR_SINGULAR = ("the matrix on the pivot columns of the pivoted QR is singular (exactly: the python-flint solve says "
               "so; those columns are a floating-point choice, the pivots of the row order are not in it)")
# the record of the fallback where the pivoted QR itself ends at a pivot of exactly 0: no columns from it
QR_NO_RANK = "the pivoted QR of M[P] ends at a pivot of 0 (floating point): no pivot columns from it"
STALLED = 300                                                 # `run`: a step without processor time for so long is stopped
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
            layered = "layered" in saved.files                # src/stage3_layered.py put Z_0 and the undecided together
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
    if layered:
        ans["source"] += ", finished by src.stage3_layered"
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


def _largest_product(M, V) -> float:
    """The largest entry of M V in absolute value, in floating point, for a
    0/1 matrix M stored as int8. M V itself is never held (about
    0.25 GB for the configurations of ring size 13 seen so far)."""
    return max((float(np.abs(M[s:s + 2048].astype(float) @ V).max()) for s in range(0, M.shape[0], 2048)), default=0.0)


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


def fast_for(ring: int) -> bool:
    """Whether the linear algebra of ring size `ring` is done by
    src/float_modular.py: what EXACT_Z_LINEAR in the environment says
    ("float" or "flint"; anything else is an error), and without it: up to
    ring size `FAST_UP_TO` yes, above it no."""
    asked = os.environ.get("EXACT_Z_LINEAR", "")
    if asked not in ("", "float", "flint"):
        raise ValueError(f"EXACT_Z_LINEAR={asked}: float or flint")
    return asked == "float" or (asked == "" and ring <= FAST_UP_TO)


def _gave_up(e: BaseException) -> str:
    return f"{type(e).__name__}: {e}"[:300]


def pivots(M, fast: bool = True):
    """(P, C, how): the first independent rows of M and the first independent
    columns of M[P], and how they were found. With `fast` by floating-point
    elimination modulo two small primes (`agreed_profile` in
    src/float_modular.py): both primes must give the same answer. Without
    it, if the two primes differ, and if the float elimination ends in an
    error (MemoryError included), by `first_independent_rows` and
    `first_independent_columns` modulo `PRIME`."""
    how = ""
    if fast:
        try:
            from .float_modular import agreed_profile
            P, C, primes = agreed_profile(M)
            if P is not None:
                return P, C, f"float64, modulo {primes[0]} and modulo {primes[1]}: the same"
            how = f"float64 modulo {primes[0]} and modulo {primes[1]} differ, so: "
        except Exception as e:                                # nothing of it is kept; the old way starts from M
            P = C = None
            how = f"float64 elimination gave up ({_gave_up(e)}), so: "
    P = first_independent_rows(M)
    return P, first_independent_columns(M[P]), how + "python-flint modulo 2^61 - 1"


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


def exact_solve(A, rhs, lifting=None, transposed: bool = False):
    """The solution of A v = rhs for a square 0/1 matrix A and a list of
    integers, as a list of (numerator, denominator) in lowest terms with
    Python integers. Raises ZeroDivisionError if A is singular.

    With `lifting` (a `Lifting` of src/float_modular.py, made for the matrix
    A or, if `transposed`, for the matrix whose transpose A is) the solve is
    done by it, unless that matrix is singular modulo its prime or the
    lifting ends in an error (MemoryError included): then the error is put
    on `lifting.gave_up` and python-flint solves. The solution of an
    invertible system is unique, so both ways give the same fractions."""
    if lifting is not None and lifting.ready:
        try:
            return lifting.solve(rhs, transposed)
        except Exception as e:
            lifting.gave_up.append(_gave_up(e))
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


def exact_certificate(M, A, P, C, rows, y_rows, D: int, size: int, lifting=None):
    """The certificate of step 2 of the module docstring for one D, as
    (integers over all `size` colourings, denominator). Zero outside `rows`.
    `lifting`: see `exact_solve` (made for A)."""
    F = np.setdiff1d(np.arange(M.shape[0]), P)
    free = [int(round(float(v) * D)) for v in y_rows[F]]
    solved = exact_solve(A.T, [-s for s in _column_sums(M[F][:, C], free)], lifting, True)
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


def exact_witness(M, A, P, C, x, D: int, lifting=None):
    """The witness of step 3 of the module docstring for one D, as (integers
    over all partitions, denominator). `lifting`: see `exact_solve` (made for A)."""
    rest = np.setdiff1d(np.arange(M.shape[1]), C)
    free = [int(round(float(v) * D)) for v in x[rest]]
    solved = exact_solve(A, [-s for s in _column_sums(M[P][:, rest].T, free)], lifting)
    pairs = [(0, 1)] * M.shape[1]
    for j, k in zip(rest.tolist(), free):
        pairs[j] = (k, D)
    for j, (p, q) in zip(C.tolist(), solved):
        pairs[j] = (p, q * D)
    return _over_common_denominator(pairs)


def kernel_basis(M, A, P, C):
    """The basis K of {x : M x = 0} that belongs to the pivots (P, C), exact:
    (N, den) with K = N / den, N a list of rows of Python integers (one row
    per partition, one column per free column of M) and den a positive
    integer. On a free column j the row of K is the unit vector; on the pivot
    columns K is -A^{-1} M[P, j], solved exactly (python-flint, all free
    columns as right-hand sides of one solve). Raises ZeroDivisionError if A
    is singular."""
    from math import lcm
    from flint import fmpz_mat
    cols = M.shape[1]
    rest = np.setdiff1d(np.arange(cols), C)
    n = len(rest)
    den = 1
    solved = []
    if len(C) and n:
        S = fmpz_mat(A.tolist()).solve(fmpz_mat((-M[P][:, rest].astype(np.int64)).tolist()))
        solved = [[(int(S[i, k].p), int(S[i, k].q)) for k in range(n)] for i in range(len(C))]
        den = lcm(1, *{q for row in solved for _, q in row})
    N = [[0] * n for _ in range(cols)]
    for k, j in enumerate(rest.tolist()):
        N[j][k] = den
    for j, row in zip(C.tolist(), solved):
        N[j] = [p * (den // q) for p, q in row]
    return N, den


def _exact_times(B_o, N):
    """B_o N for a 0/1 matrix B_o and a list of rows of Python integers N,
    exact, as a list of rows of Python integers. In 64-bit integers where
    every sum fits, else with Python integers."""
    n = len(N[0]) if N else 0
    largest = max((abs(v) for row in N for v in row), default=0)
    if largest * max(B_o.shape[1], 1) < 2 ** 62:
        V = np.array(N, dtype=np.int64).reshape(B_o.shape[1], n)
        out = np.zeros((B_o.shape[0], n), dtype=np.int64)
        for s in range(0, B_o.shape[0], 2048):
            out[s:s + 2048] = B_o[s:s + 2048].astype(np.int64) @ V   # integer product: no BLAS, no rounding
        return out.tolist()
    columns = [_column_sums(B_o.T, [row[k] for row in N]) for k in range(n)]
    return [list(row) for row in zip(*columns)]


def _as_floats(rows, den: int):
    """Integers over a common denominator as a float matrix, every entry the
    correctly rounded quotient (Python's division of integers)."""
    return np.array([[v / den for v in row] for row in rows], dtype=float).reshape(len(rows), len(rows[0]) if rows else 0)


def _near_fractions(values, largest: int = 2000, near: float = 1e-9):
    """The floats `values`, each one replaced by the float of the fraction
    with denominator at most `largest` that is nearest to it, if that
    fraction is within `near` of it; else left as it is. (Two such fractions
    are at least 1 / largest^2 apart, so there is at most one.) The points
    where the rounding to D is a tie, odd / (2 D), are such fractions for
    D <= largest / 2 (D = 1, 10, 100, 1000 of the ladder): a value that is
    such a tie up to the last bits of the solver's output becomes the tie
    itself, and is then rounded the same way whatever those bits were. For a
    larger D nothing is gained: there the ties are closer together than
    `near`."""
    from fractions import Fraction
    out = np.array(values, dtype=float)
    for i, v in enumerate(out.tolist()):
        f = Fraction(v).limit_denominator(largest)
        if abs(Fraction(v) - f) <= Fraction(near):
            out[i] = f.numerator / f.denominator
    return out


def _largest_step(v, dv, keep: float) -> float:
    """The largest step a <= 1 with v + a dv >= (1 - keep) v for the positive vector v."""
    down = dv < 0
    return min(1.0, keep * float((v[down] / -dv[down]).min())) if down.any() else 1.0


def interior_point_margin(G, box: float = 1.0, gap: float = LP_GAP, maxit: int = LP_MAXIT, say=None):
    """The programme of `kernel_lp_witness`,

        maximise t   subject to   G w >= t,   -box <= w <= box,   -1 <= t <= 1

    (the lower bound on t changes nothing: w = 0, t = 0 is allowed), by a
    primal-dual interior-point method with predictor and corrector, written
    for a dense G with many more rows than columns: the only large objects
    are G itself and the square matrix G^T D G of the Newton step (as many
    rows as G has columns), built from G in pieces. Floating point.

    It starts from w = 0, t = -1/2 and keeps G w > t all the way. After every
    step it knows two numbers: the margin min(1, min(G w)) of its w (the
    value of the programme at w, so never above the bound), and an upper
    bound for the optimum of the programme from its multipliers lam >= 0
    (t sum(lam) <= lam . G w <= box |G^T lam|_1 for everything allowed; also
    t <= 1). It stops when margin >= (1 - gap) bound and margin > 1e-9; when
    the bound is at most 1e-9 (then no w has a margin above that: a
    floating-point verdict); when the margin has grown by less than gap/100
    of itself over five steps and the complementarity gap is below gap times
    the margin (measured on ring size 11, configuration 124: the margin was
    at the optimum HiGHS gives to 5 digits while the bound stayed 2 to 10
    per cent above it, the multipliers being limited by the conditioning of
    the Newton matrix); after `maxit` steps; or when no step is left, which
    includes a Newton matrix that is not finite or cannot be factored (a G
    with an entry that is not finite ends there at step 1). The status says
    which. The w with the largest margin seen is returned.

    Returns (w, info): info has margin, bound, iterations and status."""
    from scipy.linalg import cho_factor, cho_solve, LinAlgError
    m, n = G.shape
    low = np.full(n + 1, -box)
    low[n] = -1.0
    high = np.full(n + 1, box)
    high[n] = 1.0
    z = np.zeros(n + 1)
    z[n] = -0.5
    total = m + 2 * (n + 1)
    mu = 1.0 / total
    s = np.full(m, 0.5)                                       # G w - t
    a, b = high - z, z - low
    lam, p, q = mu / s, mu / a, mu / b
    best = dict(w=None, margin=-np.inf, bound=1.0, iterations=0, status="")
    seen = []                                                 # the best margin after each step

    def to_columns(v):                                        # [G, -1]^T v
        return np.append(G.T @ v, -v.sum())

    def from_columns(dz):                                     # [G, -1] dz
        return G @ dz[:n] - dz[n]

    for it in range(1, maxit + 1):
        d = lam / s
        H = np.zeros((n + 1, n + 1))
        for c in range(0, m, 1024):                           # G^T D G in pieces
            T = G[c:c + 1024] * np.sqrt(d[c:c + 1024])[:, None]
            H[:n, :n] += T.T @ T
        del T
        H[:n, n] = H[n, :n] = -(G.T @ d)
        H[n, n] = d.sum()
        extra = p / a + q / b
        H[np.diag_indices(n + 1)] += extra
        if not np.isfinite(H).all():                          # no ridge mends that (and max() would hide a NaN from it)
            best["status"] = f"interior point: the Newton matrix is not finite at step {it}"
            return best.pop("w"), best
        factor, ridge, largest = None, 0.0, float(np.abs(np.diag(H)).max())
        for _ in range(20):                                   # the ridge grows tenfold: 20 rounds pass 1e6 times `largest`
            try:
                factor = cho_factor(H, lower=True, overwrite_a=False, check_finite=True)
                break
            except (LinAlgError, ValueError):
                ridge = max(10 * ridge, 1e-12 * largest)
                if not (np.isfinite(ridge) and 0 < ridge <= 1e6 * largest):
                    break
                H[np.diag_indices(n + 1)] += ridge
        if factor is None:
            best["status"] = f"interior point: the Newton matrix could not be factored at step {it}"
            return best.pop("w"), best
        del H

        def direction(sigma_mu, cs, ca, cb):
            rhs = to_columns((sigma_mu - cs) / s) - (sigma_mu - ca) / a + (sigma_mu - cb) / b
            rhs[n] += 1.0
            dz = cho_solve(factor, rhs)
            for _ in range(2):                                # refined against the matrix as G gives it
                dz += cho_solve(factor, rhs - (to_columns(d * from_columns(dz)) + extra * dz))
            ds = from_columns(dz)
            return (dz, ds, (sigma_mu - cs) / s - lam - d * ds, (sigma_mu - ca) / a - p + (p / a) * dz,
                    (sigma_mu - cb) / b - q - (q / b) * dz)

        dz, ds, dl, dp, dq = direction(0.0, 0.0, 0.0, 0.0)    # predictor
        sp_ = min(_largest_step(s, ds, 1.0), _largest_step(a, -dz, 1.0), _largest_step(b, dz, 1.0))
        sd_ = min(_largest_step(lam, dl, 1.0), _largest_step(p, dp, 1.0), _largest_step(q, dq, 1.0))
        after = ((s + sp_ * ds) @ (lam + sd_ * dl) + (a - sp_ * dz) @ (p + sd_ * dp) + (b + sp_ * dz) @ (q + sd_ * dq)) / total
        sigma = min(1.0, max(after / mu, 0.0) ** 3)
        dz, ds, dl, dp, dq = direction(sigma * mu, dl * ds, -dp * dz, dq * dz)   # corrector
        step_p = min(_largest_step(s, ds, 0.99), _largest_step(a, -dz, 0.99), _largest_step(b, dz, 0.99))
        step_d = min(_largest_step(lam, dl, 0.99), _largest_step(p, dp, 0.99), _largest_step(q, dq, 0.99))
        del factor
        if not (np.isfinite(step_p) and np.isfinite(step_d) and np.isfinite(dz).all()) or max(step_p, step_d) < 1e-12:
            best["status"] = f"interior point: no further step at step {it} (not finite, or shorter than 1e-12)"
            break
        z = z + step_p * dz
        lam, p, q = lam + step_d * dl, p + step_d * dp, q + step_d * dq
        Gw = G @ z[:n]
        s, a, b = Gw - z[n], high - z, z - low
        if not (s > 0).all():                                 # rounding only: G w > t was kept by the step length
            z[n] = float(Gw.min()) - 1e-12 * max(1.0, float(np.abs(Gw).max()))
            s, a, b = Gw - z[n], high - z, z - low
        mu = (s @ lam + a @ p + b @ q) / total
        margin = min(1.0, float(Gw.min()))                    # the value of the programme at w (t <= 1)
        bound = min(1.0, box * float(np.abs(G.T @ lam).sum()) / float(lam.sum()))
        best["iterations"] = it
        best["bound"] = min(best["bound"], bound)
        if margin > best["margin"]:
            best.update(w=z[:n].copy(), margin=margin)
        seen.append(best["margin"])
        stalled = it > 5 and seen[-1] - seen[-6] <= 0.01 * gap * abs(seen[-1])
        if say:
            res = to_columns(lam) - p + q
            res[n] += 1.0
            say(f"interior point step {it}: margin {margin:.6g}, bound {bound:.6g}, steps {step_p:.3g} {step_d:.3g}, "
                f"mu {mu:.3g}, dual residual {np.abs(res).max():.3g}")
        if best["margin"] > 1e-9 and best["margin"] >= (1.0 - gap) * best["bound"]:
            best["status"] = f"interior point: margin within {gap:g} of the bound after {it} steps"
            break
        if best["bound"] <= 1e-9:
            best["status"] = f"interior point: the bound on the optimum is at most 1e-9 after {it} steps"
            break
        if best["margin"] > 1e-9 and stalled and total * mu <= gap * best["margin"]:
            best["status"] = (f"interior point: stopped after {it} steps, the margin no longer grows and the "
                              f"complementarity gap is below {gap:g} of it; the bound was not brought within {gap:g}")
            break
        if best["margin"] <= 1e-9 and stalled and total * mu <= 1e-9:
            best["status"] = (f"interior point: stopped after {it} steps without a positive margin (complementarity "
                              "gap below 1e-9); the bound is the verdict, not the margin")
            break
        if not (min(float(s.min()), float(a.min()), float(b.min())) > 0 and np.isfinite(mu)):
            best["status"] = f"interior point: no further step after step {it} (a bound was reached in floating point)"
            break
    else:
        best["status"] = f"interior point: stopped after {maxit} steps, margin not within {gap:g} of the bound"
    return best.pop("w"), best


def steady_columns(MP):
    """(columns, smallest): as many columns of MP (rows independent) as it
    has rows, chosen by a QR factorisation with column pivoting in floating
    point (the next column is always the one with the largest part outside
    the span of those chosen), sorted; and the smallest pivot of that
    factorisation relative to the largest. A proposal: that the square
    matrix on these columns is invertible is for the exact solve to say.

    Why: the pivot columns of `pivots` are the first independent ones,
    whatever their condition. For configuration 460 of ring size 13 the
    matrix A on them was measured (floating point) with singular values in
    a ratio of 6.8e16 and the kernel basis that belongs to them with entries
    of 1.1e13: `np.linalg.solve` with A gave a K that is not in the kernel,
    and a change of 1e-12 on the free columns (the rounding at the largest D
    of the ladder) changes the pivot columns of the exact x by more than the
    margin. (For 457 only the largest entry of that basis is on record,
    4.4e11; its A was not measured.) On the columns
    chosen here the largest entry of the basis was at most 3.25 on the 13
    configurations of ring size 13 that took this path (455 has the 3.25)
    and at most 3.44 on rings 6 to 11 with the path forced (measured by a
    reviewer), so neither happened. That is a measurement: column pivoting
    gives no small bound in general. notes/cloud-witness-ring13.md."""
    from scipy.linalg import qr
    R, order = qr(MP.astype(float), mode="r", pivoting=True, overwrite_a=True)
    d = np.abs(np.diag(R))
    return np.sort(order[:MP.shape[0]]), float(d[-1] / d[0])


def kernel_lp_witness(B_o, M, A, P, C, box: float = 1.0, method: str = "", gap: float = LP_GAP,
                      maxit: int = LP_MAXIT, say=None):
    """A floating-point witness that does not come from the cached dense
    answer. Every witness is 0 on Z_0 (if a certificate y exists, (Bx).y = 0
    with y > 0 on Z_0 and Bx >= 0 on N forces it), so it lies in
    {x : M x = 0}, M the rows of B on Ext and Z_0. With the pivots (P, C) of M
    that space has the basis K: the unit vector on a free column j, and on the
    pivot columns -A^{-1} M[P, j]; its dimension is the number of free
    columns, and the coordinates w of x = K w are the entries of x on the free
    columns. A witness exists exactly if {w : (B_o K) w > 0} is not empty,
    which is the linear programme

        maximise t   subject to   (B_o K) w >= t,   -box <= w <= box,   t <= 1

    (optimum > 0: a witness; optimum 0: none). The programme is solved in
    floating point, so the answer is a proposal for the exact rounding and,
    where the optimum is 0, a floating-point verdict and nothing more.

    Two solvers (`method`; "" chooses by size).

    "highs": HiGHS through scipy, all constraints at once, to its optimum;
    taken when G = B_o K has at most `LP_DIRECT_ENTRIES` entries. Measured,
    HiGHS needs 20 to 30 times the bytes of G, which stopped ring size 13 (G
    of 1.6 GB): notes/cloud-lpmem.md. On this path K and B_o K are computed
    exactly (`kernel_basis`, `_exact_times`) and turned into floats entry by
    entry, so the programme that the solver gets does not depend on the
    linear-algebra library, its version or its number of threads. (Until
    2026-12-22 K came from a floating-point solve with A, which at ring 12
    was good to 6 or 7 digits only and differed with the number of threads;
    where the optimum is not unique the solver then returned another optimal
    point: notes/cloud-repro.md.) Which optimal point is returned, where
    there are several, is the solver's choice and may change with its
    version. The free entries of the point are passed through
    `_near_fractions`, so that a last-bit difference in the solver's output
    cannot change how an entry at a rounding tie is rounded (for D up to
    1000; not for a larger D). The exact K is a list of Python integers, one
    per partition and free column, and the exact B_o K one per row of O and
    free column: the reason why they are not used on the other path. The
    size limit bounds the second list only. The first is small where O is
    large, which is every programme of this size in the tracked rows (rings
    6 to 12: at most 94 free columns; of the 17 rows of ring 13 at 81c1a4f
    none is of this size, and with their 57,142 rows of O or more one would
    have at most 7). A configuration with a
    few dozen rows of O and thousands of free columns would also come here,
    with a K of several GB at ring 13 by arithmetic and a python-flint solve
    with as many right-hand sides. None has been seen and nothing here
    guards against it; under `run` the address-space limit would end such a
    step with a MemoryError, not with a wrong result.

    "interior": `interior_point_margin`, which needs G and a square matrix
    with as many rows as there are free columns; it stops at a w whose margin
    is within `gap` of an upper bound for the optimum, not at the optimum.
    Any w with a positive margin gives a witness to round. Here the pivot
    columns are not the C that is passed in but those of `steady_columns`
    (pivoted QR of M[P], floating point), and K is the basis that belongs to
    them, from a floating-point solve with the matrix on them (so its last
    digits, and with them the witness that is found, can differ with the
    linear-algebra library and its number of threads: what is said above for
    "highs" does NOT hold on this path; notes/cloud-brief-10-integration.md).
    With C itself the solve was useless at ring size 13 (entries of K of
    1e13: notes/cloud-witness-ring13.md). The columns are returned in
    info["pivot_columns"], and the x that comes back must be rounded on the
    other columns and solved exactly on these (`exact_witness` with them),
    not with C. K is then replaced by an orthonormal basis Q of the same
    space (QR of K), so its programme has B_o Q in place of B_o K and the
    box on the coordinates in Q: the same question (is there a witness),
    another optimum. With K itself, whose entries reach 1e5 and more, the method
    ended at a negative margin on configuration 410 of ring size 12 (dual
    residual stuck at 0.3). `_near_fractions` is not applied (the
    coordinates in Q are not entries of x).

    Returns (x, info): x = K w / t (Q w / t for "interior") over all
    partitions, scaled so that the smallest (Bx) on O is 1, or None if the
    margin of w is not above 1e-9;
    info: variables, constraints, method, optimum (for "highs" the smallest
    entry of G w for the w that was found, which is the optimum; for
    "interior" that entry or 1 if it is larger, the value of the programme
    at w: NOT the optimum, only at least (1 - gap) times `bound` if the
    status says so), bound (an upper
    bound for the optimum; "interior" only), iterations ("interior" only),
    status (the solver's message), seconds, largest_k (the largest entry of K
    in absolute value), k_denominator (the common denominator of the exact
    K, as text; "highs" only), pivot_columns (the columns of
    `steady_columns`, an array: the caller takes it out before the record
    is written) and smallest_pivot (of that factorisation, relative;
    both "interior" only, and only if M has a pivot) and kernel_residual
    (the largest entry of M Q in absolute value; "interior" only). The bound
    says something about Z only if the columns of Q are in the kernel of M;
    for 460 this number was 0.052 with the pivot columns C, where the margin
    reported was that of no witness, and 6.8e-13 with those of
    `steady_columns`. It is recorded, and named in the attempt where no x was found;
    no threshold is set on it. Raises numpy's LinAlgError if A is singular
    ("highs": exactly singular; "interior": as the floating-point solve sees
    it, or with the text `QR_NO_RANK` if the pivoted QR ends at a pivot of
    exactly 0) and ValueError for another `method`."""
    t0 = time.time()
    cols = M.shape[1]
    rest = np.setdiff1d(np.arange(cols), C)
    info = dict(variables=len(rest), constraints=int(B_o.shape[0]), optimum=None, status="", seconds=0.0, largest_k=None)
    if len(rest) == 0 or B_o.shape[0] == 0:
        info["status"] = "nothing to solve (no free column, or O is empty)"
        return None, info
    n = len(rest)
    method = method or ("highs" if B_o.shape[0] * (n + 1) <= LP_DIRECT_ENTRIES else "interior")
    if method not in ("highs", "interior"):
        raise ValueError(method)
    info["method"] = method
    if method == "interior":                                  # floating-point K, then Q: see the docstring
        from scipy.linalg import qr
        if len(C):                                            # pivot columns for this path: see `steady_columns`
            C, smallest = steady_columns(M[P])
            if not smallest > 0:                              # no rank in floating point: nothing to solve with
                raise np.linalg.LinAlgError(QR_NO_RANK)
            rest, A = np.setdiff1d(np.arange(cols), C), M[P][:, C]
            info.update(pivot_columns=C, smallest_pivot=smallest)
        K = np.zeros((cols, n))
        K[rest, np.arange(n)] = 1.0
        if len(C):
            K[C] = np.linalg.solve(A.astype(float), -M[P][:, rest].astype(float))
        info["largest_k"] = float(np.abs(K).max())
        K = qr(K, mode="economic", overwrite_a=True)[0]       # an orthonormal basis of the same space
        info["kernel_residual"] = _largest_product(M, K)      # 0 if that space is in the kernel of M
        G = _times(B_o, K)
        w, found = interior_point_margin(G, box, gap, maxit, say)
        info.update(status=found["status"], bound=found["bound"], iterations=found["iterations"],
                    seconds=round(time.time() - t0, 1))
        if w is None:
            return None, info
        t = float((G @ w).min())                              # the margin as the solution has it, not as the solver says
        info["optimum"] = min(t, 1.0)
        if not t > 1e-9:
            return None, info
        return K @ (w / t), info
    from math import fsum
    from scipy.optimize import linprog
    try:                                                      # "highs": exact K and exact B_o K
        N, den = kernel_basis(M, A, P, C)
    except ZeroDivisionError:
        raise np.linalg.LinAlgError(EXACTLY_SINGULAR)
    K = _as_floats(N, den)
    info.update(largest_k=float(np.abs(K).max()), k_denominator=str(den))
    G = _as_floats(_exact_times(B_o, N), den)
    del N
    cost = np.zeros(n + 1)
    cost[n] = -1.0                                            # maximise t
    res = linprog(cost, A_ub=np.hstack([-G, np.ones((G.shape[0], 1))]), b_ub=np.zeros(G.shape[0]),
                  bounds=[(-box, box)] * n + [(None, 1.0)], method="highs")
    info.update(status=str(res.message).strip(), seconds=round(time.time() - t0, 1))
    if res.x is None:
        return None, info
    w = res.x[:n]
    # the optimum as the solution has it, not as the solver says; each product rounded by itself and the sum
    # taken by fsum, so that it does not depend on the order in which a library adds
    weights = w.tolist()
    t = min(fsum(g * v for g, v in zip(row, weights)) for row in G.tolist())
    info["optimum"] = t
    if not t > 1e-9:
        return None, info
    free = _near_fractions(w / t)
    x = K @ free
    x[rest] = free                                            # as K has unit rows there; said so that it is exact
    return x, info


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

    def attempt(side, order, D, margin, make, test, singular=PRIME_SINGULAR):
        """One exact rounding; True if it passes the checker's conditions.
        `singular`: the record if the exact solve finds its matrix singular."""
        t = time.time()
        try:
            numbers, den = make(D)
            spent["solve"] += time.time() - t
            t = time.time()
            how = _first_failure(test(numbers, den))
            spent["check"] += time.time() - t
        except ZeroDivisionError:
            spent["solve"] += time.time() - t
            numbers, how = None, singular
        rec["attempts"].append(dict(side=side, order=order, D=D,
                                    predicted_margin=round(float(margin), 4) if np.isfinite(margin) else None,
                                    result="passed" if not how else "failed: " + how))
        say(f"{side}, rows {order}, D {D:g}, predicted margin {margin:.3g}: " + ("passed" if not how else how))
        if not how:
            good[side] = (numbers, den)
        return not how

    def rounding(side, order, margins, make, test, singular=PRIME_SINGULAR):
        """The attempts of one side in one row order: the D of `_tries` in
        turn, until one passes or one fails in a way that a larger D does
        not mend (`NOT_FROM_ROUNDING`, or a singular matrix: the solve is
        the same for every D)."""
        tries = _tries(margins)
        for n, D in enumerate(tries):
            if attempt(side, order, D, margins.get(D, np.nan), make, test, singular):
                return
            last = rec["attempts"][-1]
            if last["result"] == "failed: " + singular:
                if n + 1 < len(tries):
                    last["result"] += " (larger D not tried in this row order: the same matrix)"
                    say("larger D not tried in this row order")
                return
            if last["result"].startswith(tuple("failed: " + text for text in NOT_FROM_ROUNDING)) and n + 1 < len(tries):
                last["result"] += " (a negative entry is not from the rounding: larger D not tried in this row order)"
                say("larger D not tried in this row order")
                return

    no_x = need_witness and not np.any(x)
    if no_x:
        rec["attempts"].append(dict(side="witness", order="", D="", predicted_margin="",
                                    result="failed: the floating-point answer has no witness (x = 0)"))
    fast, made = fast_for(ring), {}                           # made: the `Lifting` of the row order at hand
    for order in ORDERS:
        if good["certificate"] and (good["witness"] or not need_witness):
            break
        t = time.time()
        rows = row_order(B, fr, z, y, order)
        M = B[rows]
        made.clear()                                          # the inverse of the row order before is given back here
        P, C, how = pivots(M, fast)
        A = M[P][:, C]
        spent["pivots"] += time.time() - t
        linear = dict(order=order, pivots=how, seconds_pivots=round(time.time() - t, 1))
        rec.setdefault("linear_algebra", []).append(linear)
        if "gave up" in how:
            say(how + "python-flint")

        def lifting(A=A, linear=linear, order=order):
            """The `Lifting` of this A, made when the first exact solve asks for it (None with the old linear
            algebra, and if making it ends in an error: python-flint solves then). Its time counts as time of
            the solves."""
            if fast and "it" not in made:
                t = time.time()
                try:
                    from .float_modular import Lifting
                    made["it"] = Lifting(A)
                    linear.update(lifting_prime=made["it"].q, lifting_ready=made["it"].ready,
                                  lifting_digits=made["it"].steps, lifting_gave_up=made["it"].gave_up)
                except Exception as e:
                    made["it"] = None
                    linear.update(lifting_ready=False, lifting_gave_up=[_gave_up(e)])
                    say(f"no lifting ({_gave_up(e)}): python-flint solves")
                linear.update(seconds_inverse=round(time.time() - t, 1))
                rec["peak_at"][f"inverse ({order})"] = _peak_mb()
            return made.get("it")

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
            rounding("certificate", order, margins,
                     lambda D: exact_certificate(M, A, P, C, rows, y[rows], D, len(ext), lifting()),
                     lambda numbers, den: check_certificate(B, ext_list, z0, numbers, den))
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
            rounding("witness", order, margins,
                     lambda D: exact_witness(M, A, P, C, x, D, lifting()),
                     lambda numbers, den: check_witness(B, ext_list, z0, numbers, den)[0])
            rec["peak_at"][f"witness ({order})"] = _peak_mb()
        if need_witness and not good["witness"] and len(C) < M.shape[1]:
            # the fallback: a witness from a linear programme in the kernel of M (see `kernel_lp_witness`)
            t = time.time()
            source = f"{order}; x from a linear programme in the kernel of M, not from the cached dense answer"
            try:
                x_lp, lp = kernel_lp_witness(B[out], M, A, P, C, say=say if show else None)
            except np.linalg.LinAlgError as error:            # "highs": from the exact solve; "interior": from numpy's
                x_lp, lp = None, dict(status=str(error) if str(error) in (EXACTLY_SINGULAR, QR_NO_RANK) else
                                      "the pivot matrix is singular in floating point", optimum=None)
            C_lp = lp.pop("pivot_columns", None)              # "interior": its own pivot columns (`steady_columns`)
            if C_lp is not None:
                lp["pivot_columns_kept"] = int(np.isin(C_lp, C).sum())
            rec.setdefault("kernel_lp", []).append(dict(order=order, **lp))
            say(f"kernel LP, rows {order}: {lp}")
            if x_lp is None:
                if "method" not in lp:                        # an error or nothing to solve, before any programme
                    why = f"failed: no linear programme was run ({lp['status']}); this says nothing about Z"
                elif lp["method"] == "interior":              # its number is the best margin found, not the optimum
                    why = (f"failed: the interior-point method gave no x with Bx > 0 on O (floating point; best margin "
                           f"found {lp.get('optimum')}, upper bound for the optimum {lp['bound']:.6g}, solver: "
                           f"{lp.get('status')}; largest entry of M Q {lp['kernel_residual']:.3g}). Only a bound of at "
                           "most 1e-9, with M Q = 0 up to rounding, is a floating-point verdict that Z is "
                           "larger than Z_0, and not a proof; with a larger bound no witness was found, which does "
                           "not say that there is none")
                else:
                    why = (f"failed: the linear programme gave no x with Bx > 0 on O (floating point; optimum "
                           f"{lp.get('optimum')}, solver: {lp.get('status')}). If the optimum is 0 this is a "
                           "floating-point verdict that Z is larger than Z_0, not a proof")
                rec["attempts"].append(dict(side="witness", order=source, D="", predicted_margin="", result=why))
                spent["fit"] += time.time() - t
            else:
                # the columns that are solved for exactly: those of this row order, or the fallback's own (then
                # python-flint solves: the `Lifting` at hand is of A)
                A_w, C_w, lift = (A, C, lifting) if C_lp is None else (M[P][:, C_lp], C_lp, lambda: None)
                try:
                    margins = witness_margins(B[out], M, A_w, P, C_w, x_lp)
                except np.linalg.LinAlgError:
                    margins = {D: -np.inf for D in LADDER}
                spent["fit"] += time.time() - t
                found = (f"optimum {lp['optimum']:.6g}" if lp.get("method", "highs") == "highs" else
                         f"margin {lp['optimum']:.6g}, at most {lp['bound']:.6g} possible, interior point,")
                if C_lp is not None:
                    found += (f" pivot columns by pivoted QR ({lp['pivot_columns_kept']} of {len(C)} as in this row "
                              f"order, largest entry of the kernel basis {lp['largest_k']:.3g}),")
                rounding("witness", source + f" ({found} with |w| <= 1, {lp['variables']} "
                         f"variables, {lp['constraints']} constraints)", margins,
                         lambda D: exact_witness(M, A_w, P, C_w, x_lp, D, lift()),
                         lambda numbers, den: check_witness(B, ext_list, z0, numbers, den)[0],
                         PRIME_SINGULAR if C_lp is None else QR_SINGULAR)
            rec["peak_at"][f"witness by kernel LP ({order})"] = _peak_mb()
    made.clear()                                              # the checker in `finish` runs without the last inverse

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


# --------------------------------------------------------------------------
# the whole chain for one ring size, one heavy process at a time
# --------------------------------------------------------------------------

def _limit_memory(gib: float) -> str:
    """Put a hard limit on the address space of this process (Unix
    `resource`, RLIMIT_AS), so that an allocation beyond it fails inside the
    process instead of the system killing whatever it picks. The limit is on
    address space, which is somewhat more than the memory in use. Returns
    what was done, in words; where `resource` is missing (Windows) nothing is
    limited and the text says so."""
    try:
        import resource
    except ImportError:
        return "no memory limit (the module `resource` is missing here)"
    want = int(gib * 2 ** 30)
    try:
        hard = resource.getrlimit(resource.RLIMIT_AS)[1]
        if hard != resource.RLIM_INFINITY:
            want = min(want, hard)
        resource.setrlimit(resource.RLIMIT_AS, (want, want))
    except (ValueError, OSError) as e:
        return f"no memory limit ({type(e).__name__}: {e})"
    return f"address space limited to {want / 2 ** 30:.2f} GiB"


def _address_space_mb():
    """The largest address space this process has had, in MB (Linux), or None."""
    try:
        with open("/proc/self/status") as f:
            return next((int(line.split()[1]) // 1024 for line in f if line.startswith("VmPeak:")), None)
    except OSError:
        return None


def _dense_step(ring: int, config: int, cap: float, limit, maxit, retry_error: bool = False) -> dict:
    """The dense two-sided answer of one configuration, through the survey's
    own `_dense_answer` (so with its cache in .cache/outside_zero_r{ring}/ and
    its rules for what is solved again; with `retry_error` an error on record
    is solved again too), without the survey's csv. Returns a
    summary without the vectors."""
    from .stage3_merge_survey import _dense_answer, _dense_attempt
    B = relation_matrix(ring)
    with np.load(CACHE / f"rounds_r{ring}.npz") as saved:      # as the survey's `other ... check=dense` takes Ext
        ext = saved[str(config)] == 0
    ans = _dense_answer(ring, config, B, ext, cap, limit, maxit, retry_error)
    out = dict(seconds=round(float(ans.get("seconds", 0)), 1), cached=bool(ans.get("cached")),
               complete=bool(ans.get("complete")), error=ans.get("error", ""), attempt=_dense_attempt(ans))
    if "in_z" in ans:
        out.update(nonextending=int((~ext).sum()), zero_here=int(ans["in_z"].sum()), outside=int(ans["in_o"].sum()),
                   ended=str(ans.get("text", "")).split("; ")[-1])
    return out


def _end_with_parent(parent: int) -> None:
    """Have the system end this process when the process that started it ends
    (Linux `prctl`, PR_SET_PDEATHSIG; elsewhere nothing is done). Without
    this a step would go on alone after its `run` was stopped, with no time
    limit and holding the lock."""
    try:
        import ctypes, signal
        if ctypes.CDLL(None, use_errno=True).prctl(1, int(signal.SIGKILL), 0, 0, 0) != 0:
            return
    except Exception:                                         # no such call here
        return
    if os.getppid() != parent:                                # it ended before the call took effect
        os._exit(1)


def _guarded_work(what: str, args, memory, pipe, parent=None) -> None:
    """What a guarded process does: tie itself to the process that started
    it (`_end_with_parent`), limit its memory, do one step, send back
    (answer, error text, largest memory in MB, largest address space in MB,
    what the limit is)."""
    if parent is not None:
        _end_with_parent(parent)
    said = _limit_memory(memory) if memory else "no memory limit asked for"
    answer, error = None, ""
    try:
        if what == "prepare":
            from .stage3_merge_survey import prepare
            prepare(*args)
        elif what == "dense":
            answer = _dense_step(*args)
        else:
            answer = _one(args)
    except MemoryError as e:
        error = f"MemoryError: {e}"
    pipe.send((answer, error, _peak_mb(), _address_space_mb(), said))
    pipe.close()


def _cpu_seconds(pid: int):
    """The processor time a process has used so far (Linux, /proc), or None."""
    try:
        with open(f"/proc/{pid}/stat") as f:
            fields = f.read().rsplit(")", 1)[1].split()
        return (int(fields[11]) + int(fields[12])) / os.sysconf("SC_CLK_TCK")
    except (OSError, ValueError, IndexError, AttributeError):
        return None


def _watched(proc, here, memory, seconds, t0):
    """The waiting part of `_guarded`: (what the process sent or None, why it
    was stopped or "")."""
    got, failed = None, ""
    used, since = None, time.time()
    while True:
        if here.poll(1.0):
            try:
                got = here.recv()
            except EOFError:
                pass
            break
        if not proc.is_alive():
            break
        if time.time() - t0 > seconds:
            failed = f"stopped at the time limit ({seconds:.0f} s left for this step)"
            proc.kill()
            break
        now = _cpu_seconds(proc.pid)
        if now is None or now != used:
            used, since = now, time.time()
        elif time.time() - since > STALLED:
            failed = (f"stopped: the process used no processor time for {STALLED} s (memory limit "
                      f"{f'{memory:g} GiB' if memory else 'none'}; a linear-algebra library that is refused memory "
                      "can hang like this)")
            proc.kill()
            break
    return got, failed


def _guarded(what: str, args, memory, seconds) -> dict:
    """Run one step ("prepare", "dense" or "exact") in a process of its own
    with a hard memory limit (`_limit_memory`; `memory` in GiB, None for
    none) and stop it after `seconds`, or when it has used no processor time
    for `STALLED` seconds (seen under the memory limit: the linear-algebra
    library, refused memory, ends the process itself and then waits for
    ever on a lock of its own; where the processor time cannot be read this
    is not watched). Returns a dict: answer (None if there is none), failed
    ("" or why there is no answer), seconds, peak_mb, address_space_mb, limit
    (the limit in words). The process does not outlive this one: it is
    stopped if this function is left by an error or an interrupt, and on
    Linux the system ends it when this process ends (`_end_with_parent`)."""
    from multiprocessing import Pipe, Process
    t0 = time.time()
    here, there = Pipe(duplex=False)
    proc = Process(target=_guarded_work, args=(what, args, memory, there, os.getpid()))
    proc.start()
    there.close()
    got = None
    try:
        got, failed = _watched(proc, here, memory, seconds, t0)
    finally:
        if got is not None:                                   # it has answered: let it end by itself
            proc.join(60)
        if proc.is_alive():
            proc.kill()
        proc.join()
        here.close()
    out = dict(answer=None, failed=failed, seconds=round(time.time() - t0, 1), peak_mb=None, address_space_mb=None,
               limit=f"{memory:g} GiB" if memory else "none")
    if got is not None:
        answer, error, peak, space, said = got
        out.update(answer=answer, failed=error and f"{error} ({said})", peak_mb=peak, address_space_mb=space, limit=said)
    elif not failed:
        out["failed"] = (f"the process ended without an answer (exit code {proc.exitcode}; a negative code is the signal "
                         f"that ended it; memory limit {out['limit']}: a library that cannot get memory may end the "
                         "process this way)")
    return out


def _run_path(ring: int, config: int) -> Path:
    return CACHE / f"exact_z_r{ring}" / f"{config}.run.json"


def _run_record(ring: int, config: int):
    try:
        rec = json.loads(_run_path(ring, config).read_text())
        return rec if rec.get("index") == config else None
    except Exception:
        return None


def _only_one_run(ring: int):
    """An open lock file that keeps a second `run` out (Unix; without
    `fcntl` there is no lock). Exits if another run holds it."""
    CACHE.mkdir(exist_ok=True)
    lock = (CACHE / ".exact_z_run.lock").open("a+")              # not emptied before the lock is held
    try:
        import fcntl
    except ImportError:
        return lock
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        raise SystemExit("another `run` of this module holds .cache/.exact_z_run.lock: one at a time")
    lock.truncate(0)
    lock.write(f"{os.getpid()} ring {ring}\n")
    lock.flush()
    return lock


def run(ring: int, only=(), memory=12.5, seconds: float = 18000, cap: float = 1e4, limit=None, maxit=None,
        redo: str = "") -> list:
    """Dense solve, exact rounding and check for the configurations of one
    ring size, in increasing order of their number of extending colourings
    (the cheapest first), one after the other. Written for ring size 13,
    where one dense solve or one rounding fills most of a 16 GB machine.

    For each configuration, in a process of its own each (`_guarded`):
      1. the dense two-sided answer (`_dense_step`: the survey's
         `_dense_answer` with `cap`, `limit` and `maxit`, one worker on all
         cores; an answer in .cache/outside_zero_r{RING}/ is reused by the
         survey's rules);
      2. the rounding and the check (`exact_z` through `_one`; vector file
         and record in .cache/exact_z_r{RING}/). An answer that is not
         complete is rounded as well; the column `source` of the row then
         says "NOT complete (lower bounds)", and the exact check decides.
    Step 2 starts only after the process of step 1 has ended; a second `run`
    is refused by a lock file (Unix).

    Guards. `memory` (GiB, default 12.5): a hard limit on the address space
    of each of these processes, set by the process on itself before it
    starts work (`_limit_memory`), so no polling is involved; beyond it an
    allocation fails, the step has no answer, and the next configuration is
    taken. Not available on Windows (said in the output). `seconds`
    (default 18000): the time for one configuration, both steps together; a
    step still running then is stopped.

    One row per configuration in results/stage3_exact_z_r{RING}.csv, written
    after each one (`write_csv`). A configuration without an answer gets a
    row with exact = no and the reason in `failed`; but if a record of an
    earlier run is there with its vector file, a run that ends without an
    answer leaves record and row as they were (and says so). A configuration
    read back from its record has its row written again, so a missing or
    older row is put right. What the two steps took
    (times, largest memory, the limits) is kept in
    .cache/exact_z_r{RING}/N.run.json.

    Stopping. On Linux the step's process ends with this one, however this
    one is ended (`_end_with_parent`), so nothing goes on alone and the lock
    is free at once. Elsewhere stop the whole process group.

    Running again. A configuration is skipped if its rounding is on record
    and its vector file is the recorded one, and also if an earlier run
    recorded a step without an answer (N.run.json); a run that was stopped
    from outside records nothing for the configuration it was at, which is
    then taken up again. `redo=failed` repeats those not exact (with or
    without an answer), `redo=all` every one named or of the ring. With
    either, a dense solve that is on record as an error is solved again; a
    dense answer that is not complete is solved again only by the survey's
    rules (another cap, limit or maxit, or its file deleted).
    The prerequisites of the ring size are built first if they are missing
    (`prepare` of src.stage3_merge_survey). Returns the rows' records."""
    t0 = time.time()
    lock = _only_one_run(ring)
    try:                                                      # a `kill` of this process ends its step as well
        import signal

        def stopped(number, frame):
            raise SystemExit(f"stopped by signal {number}")
        signal.signal(signal.SIGTERM, stopped)
    except (ImportError, ValueError, OSError, AttributeError):
        pass
    of_ring = [c.index for c in parse() if c.r == ring]
    wrong = sorted(set(only) - set(of_ring))
    if wrong:
        raise SystemExit(f"not configurations of ring size {ring}: {wrong}")
    if not (CACHE / f"rounds_r{ring}.npz").exists():
        print(f"ring size {ring}: building the prerequisites", flush=True)
        made = _guarded("prepare", (ring,), memory, seconds)
        if made["failed"] or not (CACHE / f"rounds_r{ring}.npz").exists():
            raise SystemExit(f"the prerequisites could not be built: {made['failed']}")
    with np.load(CACHE / f"rounds_r{ring}.npz") as saved:
        extends = {i: int((saved[str(i)] == 0).sum()) for i in of_ring}
    chosen = sorted(set(only) or of_ring, key=lambda i: (extends[i], i))
    print(f"ring size {ring}: {len(chosen)} configurations, fewest extending colourings first; memory limit per step "
          f"{f'{memory:g} GiB' if memory else 'none'}, {seconds:.0f} s per configuration, dense cap {cap:g}, limit "
          f"{limit or 3000} s and at most {maxit or 200} iterations per interior-point solve", flush=True)
    records, unanswered, skipped = [], [], []
    for n, i in enumerate(chosen, 1):
        head = f"configuration {i:>3} ({n} of {len(chosen)}, {extends[i]} extending)"
        rec, earlier = _stored_record(ring, i), _run_record(ring, i)
        if rec is not None and not (redo == "all" or (redo == "failed" and rec.get("exact") != "yes")):
            if _file_as_recorded(rec, ring, i, "cache"):
                records.append(rec)
                write_csv(ring, [rec])                        # the row may be missing, or of a run without an answer
                print(_line(rec, cached=True), flush=True)
                continue
            print(f"{head}: the vector file is not the one the stored record describes: done again", flush=True)
        elif rec is None and earlier is not None and earlier.get("failed") and not redo:
            skipped.append(i)
            print(f"{head}: skipped, an earlier run has it without an answer ({earlier['failed']}); redo=failed tries "
                  "again", flush=True)
            continue
        start = time.time()
        log = dict(index=i, ring=ring, extending=extends[i], memory_gib=memory, seconds_limit=seconds, failed="")
        print(f"{head}: dense solve starts", flush=True)
        dense = _guarded("dense", (ring, i, cap, limit, maxit, bool(redo)), memory, seconds)
        ans = dense.pop("answer") or {}
        log["dense"] = dict(dense, answer=ans)                # `seconds` is the process; the solve's are in `answer`
        failed = dense["failed"] or ans.get("error", "")
        if failed:
            failed = "no dense answer: " + failed
        print(f"{head}: " + (failed or (
            f"dense {'complete' if ans['complete'] else 'NOT complete (lower bounds only; rounded all the same)'}, Z_lo "
            f"{ans.get('zero_here')}, O_lo {ans.get('outside')} of {ans.get('nonextending')}"
            + (", from the cache" if ans["cached"] else f", solved in {ans['seconds']:.0f}s")))
              + f"; process {dense['seconds']:.0f}s, peak {dense['peak_mb']} MB, address space "
              f"{dense['address_space_mb']} MB", flush=True)
        if not failed and float_answer(ring, i) is None:
            failed = "no dense answer: the solve stored no vectors"
        no_dense = bool(failed)
        if not failed:
            left = seconds - (time.time() - start)
            exact = _guarded("exact", (ring, i, "cache"), memory, max(left, 1.0))
            rec = exact.pop("answer")
            log["exact"] = dict(exact)
            if rec is None or rec.get("not_kept"):
                failed = "no rounding: " + (exact["failed"] or (rec or {}).get("failed", ""))
                rec = None
        else:
            rec = None
        if rec is None:                                       # a row all the same: what there is, and why no more
            unanswered.append(i)
            log["failed"] = failed
            print(f"configuration {i:>3}: NO ANSWER; {failed}", flush=True)
            old = _stored_record(ring, i)
            if old is not None and _file_as_recorded(old, ring, i, "cache"):
                rec = old                                     # this run changed nothing: the row stays that of the record
                log["kept"] = "the record of an earlier run and its row stand"
                print(_line(rec, cached=True), flush=True)
            else:                                             # vectors of an answer that is not on record are not named
                source = None if no_dense else float_answer(ring, i)
                rec = dict(index=i, ring=ring, exact="no", certificate="missing", witness="missing", failed=failed,
                           nonextending=ans.get("nonextending", ""), z0_size=ans.get("zero_here", ""),
                           source=source["source"] if source else "", seconds=round(time.time() - start, 1))
        else:
            print(_line(rec), flush=True)
        log["seconds"] = round(time.time() - start, 1)
        _replace(_run_path(ring, i), json.dumps(log) + "\n")
        records.append(rec)
        write_csv(ring, [rec])
    exact = sorted(r["index"] for r in records if r.get("exact") == "yes")
    rest = sorted(r["index"] for r in records if r.get("exact") != "yes")
    bad = sorted(r["index"] for r in records if str(r.get("stored_z", "")).startswith("CONTRA")
                 or str(r.get("survey_csv", "")).startswith("differs"))
    print(f"ring size {ring}: {len(records)} configurations with a row; exactly checked: {len(exact)}; not exact: "
          f"{len(rest)} {rest if rest else ''}; without an answer in this run: {len(unanswered)} "
          f"{unanswered if unanswered else ''}; skipped (without an answer in an earlier run): {len(skipped)} "
          f"{skipped if skipped else ''}; contradictions with stored answers: {len(bad)} {bad if bad else ''}; "
          f"total time {time.time() - t0:.0f}s; rows in {RES.name}/stage3_exact_z_r{ring}.csv", flush=True)
    lock.close()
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


def keep(ring: int, configs) -> bool:
    """Copy the vector files of the named configurations from
    .cache/exact_z_r{ring}/ to results/exact_z_r{ring}/, so that they can go
    into the repository. For each: the row of the csv must say exact = yes and
    name the file in .cache/ (or already the one in results/); the bytes of
    the source must have the row's file_sha256; the copy is made byte for
    byte and hashed again; the checker judges the copy and must say that
    Z = Z_0 is proved, with the text hash of the row. Only then the row's
    `file` column (and the stored record, if there is one) is changed to the
    path in results/. Nothing is removed from .cache/. A configuration that
    fails one of these is left as it was and reported. True if all passed."""
    path = RES / f"stage3_exact_z_r{ring}.csv"
    if not path.exists():
        raise SystemExit(f"{path} does not exist")
    with path.open(newline="") as f:
        rows = {int(row["index"]): {name: row.get(name, "") for name in COLUMNS} for row in csv.DictReader(f)}
    bad, total = [], 0
    for config in configs:
        source, target = default_path(ring, config, "", "cache", gz=True), default_path(ring, config, "", "results", gz=True)
        shown = target.relative_to(RES.parent).as_posix()
        row = rows.get(config)
        if row is None or row["exact"] != "yes":
            why = "no row in the csv" if row is None else f"the row says exact: {row['exact']}"
        elif row["file"] not in (source.relative_to(RES.parent).as_posix(), shown):
            why = f"the row names another file: {row['file']}"
        elif not (source.exists() or target.exists()):
            why = f"no file {source}"
        else:
            data = (source if source.exists() else target).read_bytes()
            if file_hashes(source if source.exists() else target)["file_sha256"] != row["file_sha256"]:
                why = "the file does not have the SHA-256 of the row"
            else:
                if not target.exists() or target.read_bytes() != data:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    tmp = target.with_name(f"{target.name}.{os.getpid()}.tmp")
                    tmp.write_bytes(data)
                    os.replace(tmp, target)
                hashes = file_hashes(target)
                verdict = check(ring, config, [target], show=False)
                if hashes["file_sha256"] != row["file_sha256"] or hashes["text_sha256"] != row["text_sha256"]:
                    why = "the copy does not have the hashes of the row"
                elif not verdict["ok"]:
                    why = "the checker rejects the copy: " + "; ".join(verdict["failed"])
                else:
                    why = ""
        if why:
            bad.append(config)
            print(f"configuration {config:>3}: NOT KEPT, {why}", flush=True)
            continue
        total += target.stat().st_size
        row["file"] = shown
        rec = _stored_record(ring, config)
        if rec is not None and rec.get("text_sha256") == row["text_sha256"]:
            rec["file"] = shown
            _replace(_record_path(ring, config), json.dumps(rec) + "\n")
        print(f"configuration {config:>3}: {shown}, {target.stat().st_size} bytes, SHA-256 {hashes['file_sha256']} as in "
              f"the row, the checker on the copy: EXACT (certificate {verdict['certificate']}, witness "
              f"{verdict['witness']})", flush=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows[i] for i in sorted(rows))
    os.replace(tmp, path)
    print(f"ring size {ring}: kept {len(configs) - len(bad)} of {len(configs)} in {RES.name}/exact_z_r{ring}/, "
          f"{total} bytes" + (f"; NOT kept: {bad}" if bad else ""), flush=True)
    return not bad


def sizes(ring: int) -> int:
    """Print how many bytes the vector files named in the rows of the csv
    have together (as the rows say, and as the files here are), and return
    the sum over the files here."""
    path = RES / f"stage3_exact_z_r{ring}.csv"
    if not path.exists():
        raise SystemExit(f"{path} does not exist")
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    said = sum(int(row["file_bytes"]) for row in rows if row["file_bytes"])
    here = [RES.parent / row["file"] for row in rows if row["file"] and (RES.parent / row["file"]).exists()]
    there = sum(p.stat().st_size for p in here)
    in_results = [p for p in here if RES in p.parents]
    print(f"ring size {ring}: {len(rows)} rows, {sum(1 for row in rows if row['file'])} name a vector file; "
          f"{said} bytes by the rows; {len(here)} files here with {there} bytes together "
          f"({there / 1e6:.2f} MB, {there / 2 ** 20:.2f} MiB), of them {len(in_results)} in {RES.name}/ with "
          f"{sum(p.stat().st_size for p in in_results)} bytes")
    return there


def main(argv) -> int:
    if len(argv) >= 2 and argv[0] == "check":
        return 0 if recheck(int(argv[1])) else 1
    if len(argv) >= 3 and argv[0] == "keep":
        return 0 if keep(int(argv[1]), [int(a) for a in argv[2:]]) else 1
    if len(argv) == 2 and argv[0] == "sizes":
        sizes(int(argv[1]))
        return 0
    if len(argv) >= 2 and argv[0] == "run":
        options = dict(a.split("=", 1) for a in argv[2:] if "=" in a)
        try:
            numbers = [int(a) for a in argv[1:] if "=" not in a]
            kinds = dict(memory=float, seconds=float, cap=float, limit=int, maxit=int, redo=str)
            given = {name: kinds[name](v) for name, v in options.items()}
        except (KeyError, ValueError):
            print(__doc__.split("\n\n")[1])
            return 1
        if given.get("redo", "all") not in ("failed", "all") or any(
                not v > 0 for name, v in given.items() if name != "redo"):
            print(__doc__.split("\n\n")[1])
            return 1
        run(numbers[0], numbers[1:], **given)
        return 0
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
