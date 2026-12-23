# Why the witness fallback failed on 460 at ring size 13, and the fix (2026-12-23)

Branch `brief-10`. One file of code changed: `src/stage3_exact_z.py`
(new `steady_columns`; `kernel_lp_witness` on its interior path; the place
in `exact_z` that rounds the fallback's x; three docstrings).

"Exact" below is the verdict of `src/check_exact_z.py` (integers only) on a
vector file, or of its `check_witness` on a vector where that is said.
Everything about a linear programme (margin, bound), about a QR
factorisation, a condition number, a singular value, a "largest entry of
K" or a "predicted margin" is floating point. Where an exact vector is
compared with a floating-point one, the exact one was turned into floats
entry by entry for the comparison; such a number is a measurement, not a
proof of anything.

## What was observed

With the code of `brief-10` at 8fb317b, the first run at ring size 13
(`run 13 460 457 redo=failed memory=12.2`, four OpenBLAS threads, log
`.cache/logs/b10_retry_460_457.log`):

- **460: not exact.** The certificate passed (D 10). The witness failed
  four times: the cached x in both row orders (D 1e10, predicted margin
  4.42 and 4.95, yet 62 negative entries of Bx in the exact check), and the
  x of the fallback in both row orders (interior point, margin 0.238744
  with bound 0.240431 in the sparse order, 0.161791 / 0.162812 in the other;
  predicted margin -0.81 and -1.39 at D 1e12, the largest D of the ladder;
  5,312 and 3,275 negative entries). No MemoryError: 2,926 s, peak 5,461 MB,
  so the memory change of `notes/cloud-lpmem.md` did what it was made for.
- **457: exact**, in the same run, with the same code: cached x failed in
  both orders (7 negative entries), the fallback failed in the sparse order
  (D 1e11, predicted margin 0.81, 2 negative entries) and **passed in the
  order "large y"** (D 1e12, predicted margin 0.93). Z_0 1,202 of 59,676,
  witness digits 309, file 1,661,725 bytes, 3,003 s, peak 5,406 MB. Its
  record has `largest_k` 4.36e11 and 4.40e11.

So the programme reported a clearly positive margin for 460 and the exact x
made from its answer was nowhere near a witness.

## The cause

**The pivot columns.** `pivots` takes the first independent columns of M[P]
as pivot columns C, whatever their condition, and every later step (the
kernel basis K, the predicted margins, the exact solve) is in terms of
them: x is rounded on the other ("free") columns and the entries on C are
solved for exactly with A = M[P][:, C]. For 460 that A is singular to
working precision, and the kernel basis that belongs to C has entries of
1e13. Two consequences, both measured:

1. The floating-point K (`np.linalg.solve` with A) is not in the kernel of
   M, so neither is Q (the orthonormal basis made from K), and the
   programme on B_o Q answers a question about another space. Its "margin
   0.2387" is not the margin of any witness.
2. Even for a perfect x, a change of size e on the free columns changes
   the pivot columns of the exact x by up to about 1e13 e. The ladder ends
   at D = 1e12 (e = 5e-13), and a float carries 16 digits (e = 1e-16 for
   entries of size 1): neither is small enough against 1e13.

Measurements on 460, sparse row order (scratch `exp.py`, four threads,
pivots computed once by `prep.py`; logs `exp13_460_module.log`,
`exp13_460_qr.log` in the scratch folder named at the end):

| | pivot columns of `pivots` (C) | pivot columns by pivoted QR |
|---|---|---|
| singular values of A: largest, smallest, ratio | 337.1, 5.0e-15, 6.8e16 | 346.9, 2.3e-4, 1.5e6 |
| largest entry of K (floating point) | 1.09e13 | 2.31 |
| largest entry of M K | 0.70 | 1.0e-12 |
| largest entry of M Q | 0.052 | 6.8e-13 |
| interior point: steps, margin, bound | 23, 0.238744, 0.240431 | 23, 0.106085, 0.106924 |
| x = Q w / t: largest entry of M x | 3.34 | 1.1e-10 |
| predicted margin at D = 100 / 1e10 / 1e12 | -4.2e10 / -14.4 / -0.81 | 0.754 / 1.000 / 1.000 |
| D of the exact rounding | 1e12 | 100 |
| largest difference exact x minus float x: on the rounded columns, anywhere | 5.0e-13, 283.9 | 0.0050, 0.205 |
| largest difference of B_o x | 114.3 | 0.455 |
| smallest B_o x of the exact x (as floats) | -66.9 | 0.7539 |
| negative entries of Bx | 5,312 | 0 |
| `check_witness` (exact) | fails, the 5,312 of the run above | **passes** |
| digits: denominator, largest numerator | 224, 227 | 1,880, 1,881 |

The left column reproduces the failed run to the digit (margin, bound,
predicted margin -0.8101, 5,312 negative entries, first at 10). The true
margin of the programme is about 0.107 (right column: there Q is in the
kernel to 1e-12), not 0.24.

"Singular to working precision" is a statement about floats. A is
invertible exactly (python-flint solved with it, and the 457 witness
above was made with such an A); its exact inverse is large.

The first failure, the cached x (D 1e10, predicted margin 4.42, 62
negative entries), is explained by the same thing and was **not measured
separately**: `witness_margins` predicts with a floating-point solve with
the same A, and the exact solve rebuilds the pivot entries from the free
ones through the same K. Whether the cached x of 460 or 457 would round
with other pivot columns was not tried.

Why 457 passed and 460 did not, on the same code: 457's K is 25 times
smaller (4.4e11), which D = 1e12 just covers in one of the two row orders.
That it passed was luck of that size, not a property of the old code.

Why rings 11 and 12 never showed it: the largest K seen there was 4.6e7
(12 / 410; singular values of its A from 167.8 down to 2.3e-9, ratio
7.4e10; largest entry of M K 1.7e-6), which a D of 1e7 and 16 digits cover.

### The failure at ring size 12, made on purpose

12 / 410 (1,486 free columns, 19,374 rows of O), sparse order, the old
columns, with relative noise put on the pivot rows of the floating-point K
before Q is made (`exp.py ... noise=EPS`, one thread):

| Noise | Largest entry of M x | Predicted margin at the D tried | Exact check |
|---|---|---|---|
| none | 6.3e-6 | 0.6005 at 1e7 | passes (smallest B_o x 0.6005, as predicted) |
| 1e-9 | 1.78 | 0.81 at 1e7 | fails: 350 negative entries; 340 at D 1e13 and at 1e19 |
| 1e-6 | 1.09 | 0.999 at 1e8 (0.96 at 1) | fails: 9,871 negative at 1e6, 10,318 at 1e12 |

The same signature as 460: a programme that reports a positive margin, an
x that is not in the kernel, an exact x far from it, hundreds to thousands
of negative entries, and no D that mends it. With the pivoted-QR columns
and no noise the same configuration gives K at most 1.99, M K at most
2.8e-13, D 100, exact check passed.

### The suspects of the brief

- (a) the float kernel basis too inaccurate at ring 13: **yes**, measured
  above (M K up to 0.70).
- (b) the ending of `kernel_lp_witness` on the interior path after the
  merge: **not the cause.** x = Q w / t over all partitions; `exact_witness`
  takes its entries on the columns outside C in increasing order, the same
  `rest` as in `kernel_lp_witness`; the order of rows and columns agrees.
  The forced tests at rings 11 and 12 passed with that ending, and the
  left column above reproduces the failure outside the module.
- (c) the pivot matrix ill-conditioned: **yes, and this is the root**: (a)
  follows from it. The 224-digit values are not a sign of it by themselves:
  the witnesses of the 25 exact ring-13 records in the cache (457 among them) have 226 to 386 digits.
- Rounding at a larger D with the old columns was not tried on 460 beyond
  the D 1e12 above: with M x of 3.3 the x is not a kernel vector, so no D
  can help (the ring-12 table shows it at 1e13 and 1e19).

## The fix

`steady_columns(MP)`: as many columns of M[P] as it has rows, chosen by a
QR factorisation with column pivoting (scipy's `qr(..., pivoting=True)`,
LAPACK `geqp3`): the next column is always the one with the largest part
outside the span of those already chosen. Floating point, a proposal only.

On the interior path `kernel_lp_witness` now uses these columns in place
of C: K is the basis that belongs to them (the same floating-point solve,
now with a matrix of ratio 1.5e6 instead of 6.8e16), then Q, the programme
and x as before. The columns come back in `info["pivot_columns"]`.
`exact_z` takes them out of the record (which gets `pivot_columns_kept`,
how many of them are also in C, `smallest_pivot` and the `largest_k` of the
new basis) and passes them, with the matrix on them, to `witness_margins`
and `exact_witness` for this x. So the exact x is: the float x rounded at D
on the columns that the QR did not choose, and solved exactly (python-flint)
on those it chose. The attempt's text names it ("pivot columns by pivoted
QR (N of R as in this row order, largest entry of the kernel basis ...)").

What is unchanged: `pivots`, the certificate, the rounding of the cached
x, the HiGHS path of the fallback (exact K with the columns C), the
checker, the file format. If the matrix on the new columns were singular,
the exact solve raises and the attempt is recorded as failed, as for any
pivot matrix; that the QR's choice is invertible is not assumed anywhere.

What is exact and what is not, after the fix: the choice of columns, K, Q,
the programme and its x are floating point and decide only *which*
rational vector is proposed. That vector is in the kernel of M exactly (by
the exact solve), and whether it is a witness is decided by
`check_witness` and then by the checker on the file, in integers.

On ring sizes up to 12 the fast linear algebra keeps a `Lifting` for A;
it is not used for the fallback's own columns (python-flint solves there).

## Tests

One process at a time; one BLAS thread except where four are named. Python
3.13.18, numpy 2.5.3, scipy 1.18.1, python-flint 0.9.0. Scratch trees as in
`notes/cloud-brief-10-integration.md` (`batch(..., redo="all")`, links to
the cached dense answers and the merge-survey tables).

| Test | Outcome |
|---|---|
| `python -m src.test_reducibility` | `ok` |
| `python -m src.stage3_exact_z check 8` | 5 rows; checked 5; all checked rows as stored |
| Rounding redone, rings 6, 7, 8, 9, 10 (1, 1, 5, 8, 31) | 46 of 46 files byte for byte the tracked ones; rows equal in every compared column |
| Rounding redone, ring 11 (all 81; 71 by name) | 81 of 81, likewise (71 is the HiGHS fallback); 133 s, peak 234 MB |
| Rounding redone, ring 12: 175, 176, 390, 347 | exact; 175, 176, 390 have the file SHA-256 that the integration note gives for this branch (2f2ed9ff1665, ff07de1a9256, eb3326dd17dc), 347 the tracked one (row differs in `attempts` only, as before); peak 1,043 MB |
| Fallback forced, cached x negated, 11 / 334 | exact, Z_0 44 as tracked; interior, 15 steps, margin 0.197659, bound 0.198646; K at most 2.24; D 100 (before the fix 1e3); witness digits 198 (27); peak 177 MB |
| the same, 11 / 124 | exact, Z_0 162; 16 steps, 0.087991 / 0.088647; K at most 1.93; D 100 (1e5); digits 181 (18) |
| the same, 11 / 330 | exact, Z_0 10; 19 steps, 0.028000 / 0.028271; K at most 1.98; D 10 (1e3); digits 191 (47) |
| the same, 11 / 330, solver forced to HiGHS | exact, Z_0 10; optimum 0.094668, K at most 4,132 (exact K, columns C), D 1e3, digits 48: this path is unchanged; 31 s, peak 646 MB |
| 12 / 175, solver forced to interior | exact, Z_0 9,854; 13 steps, 0.015336 / 0.015354; K at most 1.19; D 1; digits 10; `smallest_pivot` 2.3e-8 (see "Open") |
| cached x negated, 12 / 410 | exact, Z_0 43; 19 steps, 0.290709 / 0.293313; K at most 1.99; D 100 (1e7); digits 637 (88); peak 682 MB |
| the same, 12 / 343 | exact, Z_0 820; 37 steps, 0.0010928 / 0.0011005; K at most 1.84; D 10 (1e5); digits 498 (137) |
| the same, 12 / 357 | exact, Z_0 752; 21 steps, 0.072860 / 0.073459; K at most 1.89; D 100 (1e5); digits 559 (107) |

The margins of the forced runs differ from those in `notes/cloud-lpmem.md`
(334: 0.196238 there): Q is now made from another K, and the box of the
programme is on the coordinates in Q, so the programme is another one for
the same question. The forced runs give other files than the tracked ones,
as before; they went to a scratch tree only.

The table is of the code as committed, except three rows that ran only on
the code before its docstrings got their last wording (no statement
differs): 11 / 330 on the interior path, 12 / 343 and 12 / 357. Every
other row ran on both and gave the same files (same text hashes for the
forced runs).

## Ring 13: the run

From the worktree of this branch (its `.cache` a link to the shared cache),
after the earlier retry had ended, four OpenBLAS threads, one process:

    OMP_NUM_THREADS=4 python -m src.stage3_exact_z run 13 460 457 redo=failed memory=11

The lines it printed for the two configurations and its last line (log
`.cache/logs/b10_wit_460_457.log`), verbatim:

    configuration 460: EXACT, Z_0 1839 of 59721, certificate passed, witness passed, digits 6/1881, file 9977916 bytes, merge counts: no row, stored Z: no stored Z; 1851s, peak 5322 MB
    configuration 457: EXACT, Z_0 1202 of 59676, certificate passed, witness passed, digits 5/309, file 1661725 bytes, merge counts: no row, stored Z: no stored Z; 3003s, peak 5406 MB (from an earlier run; the file has the recorded hash, it was not checked again)
    ring size 13: 2 configurations with a row; exactly checked: 2; not exact: 0 ; without an answer in this run: 0 ; skipped (without an answer in an earlier run): 0 ; contradictions with stored answers: 0 ; total time 1858s; rows in results/stage3_exact_z_r13.csv

**460 is exact.** Its attempts, from the record `.cache/exact_z_r13/460.json`:
certificate, sparse order, D 10: passed; witness from the cached x, D 1e10
(predicted margin 4.42): failed as before, 62 negative entries; witness
from the fallback, sparse order: interior point, 23 steps, margin 0.106085,
bound 0.106924, pivot columns by pivoted QR (5,704 of the 7,802 also in C;
smallest pivot 5.5e-5 of the largest; largest entry of the kernel basis
2.31), D 100, predicted margin 0.7539: **passed**. The second row order
was not needed. Witness: denominator of 1,880 digits, largest numerator
1,881 digits; file 9,977,916 bytes, SHA-256 2e001c9aa94b..., text SHA-256
9bd1c81cc0b9.... Times: pivots 588 s, fallback and predictions 332 s (of
it the programme with its pivoted QR 319 s), exact solves 894 s (three:
certificate, the failed witness, the witness), checks 28 s; 1,851 s in
all. Peak 5,322 MB (reached in the pivot stage; the fallback did not raise
it), address space 5,742 MB under the limit of 11 GiB.

**457 was not computed again**: `redo=failed` repeats only what is not
exact, and 457 had come out exact in the earlier retry with the code
before the fix (see "What was observed"); the line above says so itself
("from an earlier run"). Its file is the one of that run.

The checker by itself on the stored file, a process of its own
(`python -m src.check_exact_z 13 460`, 24 s): every condition `ok`,
"certificate passed, witness passed", "EXACT: ring 13 configuration 460:
Z = Z_0, 1839 of 59721 non-extending colourings", exit status 0; merge
counts from the exact Z: safe_merges 5490, outright 0; no row in the
survey table to compare with.

## What failed, and mistakes

- The first measurement script was started while the earlier retry of 457
  was still running: only ring-11 and ring-12 processes (at most 1.0 GB,
  one at a time), no ring-13 one. The ring-13 steps waited for it.
- Two shell commands that waited in the foreground ran past the tool's
  two-minute limit and were moved to the background; nothing was lost.
- The docstring of `steady_columns` first gave a bound for the entries of
  K ("at most 3.4") that no run had produced; it now gives the largest
  value measured (2.31, on 460).
- This note first said that the tests had not been repeated on the final
  text of the module; they were, see under the table.

## Open

- **The witness of 460 is large.** With the QR's columns the entries have
  about 1,880 digits where the other ring-13 witnesses have 226 to 386:
  the pivoted QR prefers columns whose matrix has a large determinant, and
  the denominator follows it. The file is 9,977,916 bytes against 1.2 to
  2.1 MB for the others (the forced runs at rings 11 and 12 show the same
  growth: 181 to 637 digits against 18 to 137 before). A smaller
  witness could be had by a second exact step (round the exact x at a D of
  1e20 or so on the old free columns and solve on C: the vector that is
  rounded is then exactly in the kernel, and 1e-20 times 1e13 is small).
  Not written, not tried.
- **Only the interior path of the fallback has the new columns.** The
  rounding of the cached x still uses C. For 460 and 457 that rounding
  failed in both row orders before the fallback started, at the cost of one
  exact solve each (about 5 minutes at ring 13). Using the new columns
  there too would change which entries are rounded for every
  configuration, and so every tracked file; not done.
- The HiGHS path computes K exactly, so an ill-conditioned A cannot spoil
  its programme; but its x is still rounded on the old free columns, so a
  K with entries beyond 1e12 would defeat it in the second way of "The
  cause". Not seen (largest K on that path so far 4,132, forced).
- `steady_columns` at ring 13 was run on 460 only (457 was exact before
  the fix and is not redone by `redo=failed`).
- For 12 / 175 the QR's smallest pivot is 2.3e-8 of the largest: M[P] has
  rows that are nearly dependent in floating point there whichever columns
  are taken. K was still small (1.19) and the witness exact. A
  configuration where the floating-point QR cannot tell the rank would get
  columns that the exact solve may refuse (recorded as a failed attempt,
  then the second row order); none seen.
- The interior path depends on the BLAS library and its thread count
  (pivoted QR, solve, QR, the method): another thread count may give
  another witness. 460 was run with four threads; one thread was not
  tried at ring 13. Every such witness is judged by the same exact check.
- Thread counts other than 1 (tests) and 4 (ring 13) were not tried.
- `results/stage3_exact_z_r13.csv` is rewritten by `run` in the worktree it
  runs in; it is **not committed here** (the integration note says that a
  later merge must keep `brief-9`'s file). The two result lines are above,
  the records in `.cache/exact_z_r13/460.json` and `457.json`.

## How to repeat

    python -m src.test_reducibility
    OMP_NUM_THREADS=4 python -m src.stage3_exact_z run 13 460 457 redo=failed memory=11

The scratch scripts (not in the repository; in the session's scratch
folder under `b10/wit/`, logs in `b10/wit/logs/`): `prep.py RING CONFIG
FOLDER` (pivots of the sparse order, saved), `exp.py PIVOTS RING CONFIG
[cols=qr] [noise=EPS] [D=...] [cond]` (the interior fallback step by step
with the measurements of the table), `diag.py` (the two kernel bases side
by side), `rz.py`, `regress_exact.py`, `compare.py` (the forced runs and
the reruns of whole ring sizes, as in the integration note).
