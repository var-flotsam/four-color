# Why the witness fallback failed on 460 at ring size 13, and the fix (2026-12-23)

Branch `brief-10`. One file of code changed: `src/stage3_exact_z.py`
(new `steady_columns`; `kernel_lp_witness` on its interior path; the place
in `exact_z` that rounds the fallback's x; three docstrings). Two reviews
followed; what they found and what was changed after them is in "After
the review" near the end, and the places above it that they touched are
corrected in place and say so. Two more reviews were made from the merged
code; they are in "After the merge", the last section but one, and the
places they touched are marked "(corrected after the merge)", except two
rows of the test tables, which now say "from the cached dense answers".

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
  *Two of these numbers have no file behind them any more:* 4.95 and -1.39
  (the predicted margins in the order "large y") were read from the record
  `460.json` of that run, which the later run overwrote; the log does not
  print predicted margins. The others are in the log, 4.42 is also in the
  new record, -0.81 (-0.8101) in `exp13_460_module.log`.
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
predicted margin -0.8101, 5,312 negative entries, first at 10). So 0.2387
was not the margin of any kernel vector. The 0.106 of the right column is
the margin reached by *another* programme (there Q is in the kernel to
1e-12): the box |w| <= 1 is on the coordinates in Q, Q is made from the K
of the chosen columns, and the optimum moves with the columns. It is not
"the true value" of the left programme, and an earlier wording of this
note that called it so was wrong (found in review; on 11 / 334 the
reviewer measured margins from 0.1907 to 0.1977 for four choices of
columns that all gave an exact witness).

"Singular to working precision" is a statement about floats. A is
invertible exactly (python-flint solved with it, and the 457 witness
above was made with such an A); its exact inverse is large.

The cause of the first failure, the cached x (D 1e10, predicted margin
4.42, 62 negative entries), was **not measured** (corrected after the
merge; this paragraph said it "is explained by the same thing"). The same
cause is possible: `witness_margins` predicts with a floating-point solve
with the same A, and the exact solve rebuilds the pivot entries from the
free ones through the same K. But bad pivot columns alone do not make a
cached x fail: on 11 / 334 with columns made ill-conditioned on purpose (K
up to 8e12) a reviewer saw it pass, at D 1e11. Whether the cached x of 460
or 457 would round with other pivot columns was not tried.

Why 457 passed and 460 did not, on the same code: 457's K is 25 times
smaller (4.4e11), which D = 1e12 just covers in one of the two row orders.
That it passed was luck of that size, not a property of the old code.

Why rings 11 and 12 never showed it: the largest K seen there was 4.6e7
(12 / 410; singular values of its A from 167.8 down to 2.3e-9, ratio
7.4e10; largest entry of M K 1.7e-6), which a D of 1e7 and 16 digits cover.
"Seen" is: among the configurations of rings 11 and 12 whose K was looked
at (the forced runs of the Tests table and of `notes/cloud-lpmem.md`),
not all configurations of those ring sizes.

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
of negative entries, and none of the D tried mends it. With the pivoted-QR
columns and no noise the same configuration gives K at most 1.99, M K at
most 2.8e-13, D 100, exact check passed.

The first runs of this experiment left no log (a reviewer found none; the
sentence at the end of this note that logs are kept was not true of them).
Every run was repeated after the review, one thread, the noise from the
same fixed seed, and gave every number above again; the logs are
`fix/logs/exp12_410_*.log` in the scratch folder (`module`, `qr`,
`noise1e-9` with D 1e7, 1e13 and 1e19 in one run, `noise1e-9_D1e13`,
`noise1e-9_D1e19`, `noise1e-6_D1e6`, `noise1e-6_D1e12`, `noise1e-6`). Two
things the table left out: with noise 1e-6 the D that the ladder itself
picks is 1 (predicted margin 0.96 there, negative from 10 to 1e7), and at
D 1 the exact x is the zero vector, which fails "Bx > 0 outside Z_0" on all
19,374 rows (log `noise1e-6`); and the margin that the programme reports
with the old columns and no noise is 0.276089 (bound 0.278798), with the
QR columns 0.290709 (0.293313).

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
  the D 1e12 above. (Corrected after the merge: this said that no D can help
  because M x is 3.3. That is no reason by itself, since `exact_witness`
  throws the pivot entries of x away and solves for them. With the free
  entries rounded exactly, the exact x would tend for large D to the kernel
  vector that has the free entries of the float x; the code multiplies them by
  D in floating point, so an error of about 1e-16 times the entries of K
  stays. If that vector is no witness, a larger D cannot be expected to
  help. For
  460 that was not tested; in the ring-12 table it failed at 1e13 and
  1e19.)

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
the exact solve raises and the attempt is recorded as failed; that the
QR's choice is invertible is not assumed anywhere. (As first committed the
record of that case had the text of the other pivot matrix, "pivots are
chosen modulo a prime": wrong here, mended after the review, see there.)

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
| Rounding redone from the cached dense answers, rings 6, 7, 8, 9, 10 (1, 1, 5, 8, 31) | 46 of 46 files byte for byte the tracked ones; rows equal in every compared column |
| Rounding redone, ring 11 (all 81; 71 by name) | 81 of 81, likewise (71 is the HiGHS fallback); 133 s, peak 234 MB |
| Rounding redone, ring 12: 175, 176, 390, 347 | exact; 175, 176, 390 have the file SHA-256 that the integration note gives for this branch (2f2ed9ff1665, ff07de1a9256, eb3326dd17dc), 347 the tracked one (row differs in `attempts` only, as before); peak 1,043 MB |
| Fallback forced, cached x negated, 11 / 334 | exact, Z_0 44 as tracked; interior, 15 steps, margin 0.197659, bound 0.198646; K at most 2.24; D 100 (before the fix 1e3); witness digits 198 (27); peak 177 MB |
| the same, 11 / 124 | exact, Z_0 162; 16 steps, 0.087991 / 0.088647; K at most 1.93; D 100 (1e5); digits 181 (18) |
| the same, 11 / 330 | exact, Z_0 10; 19 steps, 0.028000 / 0.028271; K at most 1.98; D 10 (1e3); digits 191 (47) |
| the same, 11 / 330, solver forced to HiGHS | exact, Z_0 10; optimum 0.094668, K at most 4,132 (exact K, columns C), D 1e3, digits 48: this path is unchanged; 34 s, peak 642 MB |
| 12 / 175, solver forced to interior | exact, Z_0 9,854; 13 steps, 0.015336 / 0.015354; K at most 1.19; D 1; digits 10; `smallest_pivot` 2.3e-8 (see "Open") |
| cached x negated, 12 / 410 | exact, Z_0 43; 19 steps, 0.290709 / 0.293313; K at most 1.99; D 100 (1e7); digits 637 (88); peak 683 MB |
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
forced runs). Times and peaks are those of the committed code (two cells,
31 s / 646 MB and 682 MB, were first copied from the earlier logs; the
results in both sets of logs are the same).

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
(`python -m src.check_exact_z 13 460`; "24 s" was read off the screen and
is in no file, the log `logsC/checker_13_460.log` has no time; timed again
after the review, see there): every condition `ok`,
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
- The 12 / 410 experiment was first run without keeping its output, and
  the note said the logs were kept; two numbers of the first 460 run were
  quoted from a record that the next run overwrote; a time was quoted from
  the screen. All found in review, see "After the review".
- The first commit recorded a singular matrix on the QR's columns with the
  text of the other pivot matrix (found in review, mended).

## After the review (same day)

Two reviews of the commit efc1ab8, one of the code and one of the evidence.
What they confirmed by their own runs is listed first, then what they
found and what was done. Their runs are theirs, not repeated here unless
said; their logs are in `b10/wit/review-code/logs/` and
`b10/wit/review-evidence/` of the scratch folder.

Confirmed by the reviewers (floating point unless "exact" is said):

- **The cause, by another route** (no noise on K): on 11 / 334 the reviewer
  wrapped `pivots` so that it returns exactly invertible but
  ill-conditioned pivot columns (three exact column exchanges; singular
  values of A 97.04 to 1.6e-11, largest entry of K 1.31e9). The code before
  the fix (ac2d13f) then failed in the sparse order with the signature of
  460 (margin 0.195628, D 1e10, predicted margin 0.97, exact check fails
  with 360 negative entries); the code of efc1ab8 on the same columns
  took the QR's columns (K at most 2.24), D 100, and was exact, Z_0 44.
  On the old code the D needed grew with K (K 2.2: D 1e3; 1e5: 1e5 or 1e6;
  3.9e6: 1e7; 1.3e9: fails). The reviewer's limits: K reached 1.3e9, not
  1e13, and the wrong prediction was positive, where 460's was negative.
- **Rings 9, 10 and six configurations of ring 11** redone in the
  reviewer's own tree: 45 of 45 files byte for byte the tracked ones.
- **Threads:** see "Open".
- **The second checker** (`src/verify_exact_z.py`, exact; its matrix test
  is a sample of 50,000 pairs and 50,000 ones, as `notes/cloud-verify13.md`
  says) on both ring-13 files against the rows of the worktree's csv:
  460 and 457 both status 0, verdict passed, no column differs. This also
  covers 457, which the driver "did not check again". Repeated after the
  changes below, see the last table.

Findings and what was done:

| Finding | Stands? | Done |
|---|---|---|
| An exactly singular matrix on the QR's columns was recorded as "the pivot matrix is singular (pivots are chosen modulo a prime)": wrong for columns chosen by a floating-point QR. Nothing looked at `smallest_pivot` (0.0 in the reviewer's test) before solving; with a positive prediction the same singular matrix would have been solved up to three times | yes | code, below |
| The docstring of `steady_columns` gave "condition number 1e16 and more, K of 1e13" for 460 and 457; only 460 was measured (457: only the largest K, 4.4e11, from its record) | yes | docstring now says what was measured for which |
| "The true margin is about 0.107": the 0.106 is the optimum of another programme | yes | the paragraph under the 460 table is rewritten |
| The 12 / 410 experiment (noise table, "why rings 11 and 12 never showed it") had no log | yes | every run repeated with logs, all numbers came out again; two things added under that table |
| 4.95 and -1.39 of the first 460 run are in no surviving file | yes | said where they stand ("What was observed"); not recomputed (it would take the pivots of the second row order and the programme at ring 13, about 20 minutes, for two numbers that no conclusion rests on) |
| The import test with `fcntl` and `resource` blocked was in the report only, with no log and not in this note | yes | run again, logged: 39 of 41 modules import, the two that do not are `stage3_identity_rewrite_r10` and `stage3_shared_identities`, the two the integration note names |
| `.cache/.exact_z_run.lock` still holds "12073 ring 13" with no such process | yes, and harmless | the lock is an `flock` on the open file, not a test for the file: with no `run` alive, a `flock` (exclusive, non-blocking) on it was taken and released at once. The file was left as it is; the next `run` overwrites its text |
| Two peaks and a time in the Tests table were of the earlier logs | yes | corrected in the table |
| "24 s" for the checker on 460 is in no file | yes | timed again: 23 s (below) |

The change to the code (`src/stage3_exact_z.py`, the commit after efc1ab8):

- The record of an exact solve that finds its matrix singular now depends
  on whose columns they were: `PRIME_SINGULAR` (the old text, for the
  pivot columns of the row order) or `QR_SINGULAR` ("the matrix on the
  pivot columns of the pivoted QR is singular (exactly: the python-flint
  solve says so; ...)") for the fallback's own.
- After such a record no larger D is tried in that row order: the matrix
  is the same for every D. This holds for both kinds; no tracked row and
  no record of rings 10 to 13 in the cache has either text.
- If the pivoted QR ends at a pivot of exactly 0, `kernel_lp_witness`
  raises with the text `QR_NO_RANK` and no programme is run; the fallback's
  record has that text as its status. A pivot that is tiny but not 0 is
  not treated: no threshold was measured (12 / 175 is exact with 2.3e-8).
- The docstring of `steady_columns`, and the module docstring on singular
  solves.

For 460 these lines are a comparison that is false (its smallest pivot is
5.5e-5) and an `except` branch that is not entered, so ring 13 was **not**
run again with this commit; the 460 file is the one of the run above, made
by efc1ab8. What stands for "the path is unchanged" is the list below:
the forced runs give the same text hashes as before the change.

Tests after the change (one process at a time, one thread; logs
`b10/wit/fix/logs/`, times in `chain1.status` and `chain2.status`):

| Test | Outcome |
|---|---|
| `python -m src.test_reducibility` | `ok` |
| `check 8` | 5 rows; checked 5; all checked rows as stored |
| `steady_columns` replaced by "the first columns of M[P]", smallest pivot reported as 0, 11 / 334, cached x negated (`sing.py ... first0`) | both row orders: fallback's record "the pivoted QR of M[P] ends at a pivot of 0 (floating point): no pivot columns from it"; exact "no", witness "missing" |
| the same with smallest pivot reported as 1 (`first1`; the matrix has floating-point rank 1,069 of 1,101) | both row orders: one attempt at D 1e12 (predicted margin -5.4e4, -1.0e5), recorded with the `QR_SINGULAR` text; exact "no", witness "missing" |
| the same with every predicted margin of the witness set to 1 (`first1pos`, so three D would be tried) | both row orders: one attempt at D 1, `QR_SINGULAR` text and "(larger D not tried in this row order: the same matrix)"; exact "no" |
| Fallback forced, cached x negated: 11 / 334, 11 / 124, 11 / 330, 12 / 410, 12 / 343, 12 / 357; 12 / 175 forced to interior; 11 / 330 forced to HiGHS | all exact with the Z_0, margins, K, D and digits of the Tests table; text hashes as in the logs before this change (4d0aadf411c2, 411ae93eb472, edbe6fff0b76, 826e2d5378ae, a5c96307a22b, 69993676c4f2, 43fb702f4844, a9b308c55636) |
| Rounding redone from the cached dense answers, rings 6 to 11 in full (127 configurations; 71 by name) | 127 of 127 files byte for byte the tracked ones, rows equal in every compared column; ring 11 in 133 s, peak 234 MB |
| Rounding redone, ring 12: 175, 176, 390, 347 | exact; file hashes 2f2ed9ff1665, ff07de1a9256, eb3326dd17dc, 347 differs in `attempts` only: as before; peak 1,043 MB |
| Every module of `src` imported with `fcntl` and `resource` blocked (`imports.py`) | 39 of 41, see above |
| 12 / 410 step by step, old columns / QR columns / noise 1e-9 / noise 1e-6 (`exp.py`, eight runs) | the numbers of the section "The failure at ring size 12, made on purpose" |
| `python -m src.check_exact_z 13 460`, and `13 457` (exact; own processes) | status 0, "certificate passed, witness passed", "EXACT ... 1839 of 59721" in 23 s; "EXACT ... 1202 of 59676" in 16 s |
| `python -m src.verify_exact_z 13 N .cache/exact_z_r13/N.txt.gz csv=results/stage3_exact_z_r13.csv` for 460 and 457 (exact; the second checker) | 460: status 0, verdict passed, no column differs, Z_0 1839 of 59721, 11 s, peak 240 MB. 457: status 0, verdict passed, no column differs, Z_0 1202 of 59676, 6 s, peak 232 MB. SHA-256 of both files the same before and after (2e001c9aa94b..., 5a9caed76fa4...) |

Not done after the review: ring 13 with the new commit (see above); the
condition number of 457's A; the two lost numbers; ring 12 beyond the
four configurations and the forced ones.

## Open

- **Witnesses made with the QR's columns are mostly large** (corrected after the
  merge: this was written as if 460 were the exception). Of the 14 ring-13
  configurations exact by this path, 13 (185, 186, 252, 253, 254, 260, 261,
  266, 445, 455, 458, 460, 586) have 1,863 to 2,098 digits, files of 9.9 to
  11.0 MB and 2,915 to 4,094 free columns; 172 has 437 digits, 2.9 MB and 647
  free columns. Whether the size follows the number of free columns was not
  tested. The 179 exact without this path have at most 561 digits and
  files of at most 8.4 MB. For 460 the entries have about 1,880 digits:
  a possible reason, not measured, is that the pivoted QR prefers columns whose
  matrix has a large determinant, and the denominator follows it. The file is 9,977,916 bytes (the forced runs at rings 11 and 12 show the same
  growth: 181 to 637 digits against 18 to 137 before). A smaller
  witness could be had by a second exact step (round the exact x at a D of
  1e20 or so on the old free columns and solve on C: the vector that is
  rounded is then exactly in the kernel, and 1e-20 times 1e13 is small).
  Not written, not tried.
- **Only the interior path of the fallback has the new columns.** The
  rounding of the cached x still uses C. For 460 and 457 that rounding
  failed in each row order tried, before the fallback of that order, at the cost of one
  exact solve each (about 5 minutes at ring 13). Using the new columns
  there too would change which entries are rounded for every
  configuration, and so every tracked file; not done.
- The HiGHS path computes K exactly, so an ill-conditioned A cannot spoil
  its programme; but its x is still rounded on the old free columns, so a
  K with entries beyond 1e12 would defeat it in the second way of "The
  cause". Not seen (largest K on that path so far 4,132, forced).
- (Corrected after the merge.) `steady_columns` at ring 13 was run on 460 only when this was written;
  the 14 configurations named above have it now, largest entry of K 1.97 to
  3.25 (457 was exact before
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
- Thread counts other than 1 (tests) and 4 (ring 13) were not tried by the
  author. A reviewer ran the forced 11 / 334 and 11 / 124 at 1, 2 and 4
  threads: the floats differ in the last digits, the witness file was the
  same each time (text hashes 4d0aadf411c2 and 411ae93eb472). Two cases
  at ring 11; nothing follows for ring 13.
- (Corrected after the merge.) `results/stage3_exact_z_r13.csv` was not part
  of the first patch; it is committed now, see "Ring 13 as a whole".

## After the merge (2026-12-23): two more reviews

Two sessions, each alone, with the same task (refute this note, find defects
in the code), a fresh clone of `main` at b05c212 and dense answers computed
anew on their own machines. What follows is their account; their scripts and
logs are not in the repository. Neither ran ring size 13. Neither refuted a
claim about the fix or found a defect that could give a false "exact".

- **Old code against new, rings 6 to 11:** the same vector text for 127 of
  127 configurations, in both reviews.
- **"Byte for byte the tracked ones" holds only from the cached dense
  answers.** With dense answers computed anew, 116 of 127 files were the
  tracked ones, in both reviews; 6, 7, 25, 26, 27 (ring 9), 9, 35 (ring 10),
  41, 49, 70, 71 (ring 11) came out as other files, all of them exact. The
  old code gave the same other files, so the fix is not the reason.
- **Interior path forced on rings 6 to 11:** every configuration that needs
  a witness exact in the first row order, largest entry of K 3.44 (11 / 569).
- **The failure made on purpose at ring 11:** with K up to 8e12 on 11 / 334
  the old code failed in the sparse order (predicted margin 0.96, negative
  entries of Bx; their number is not in the report) and passed in the other; the new code passed at D 100.
  The other review reached K 3.3e11, where the old code still passed. So the
  full failure of 460, in both orders with K of 1.1e13, has not been
  reproduced at a small ring size.
- **The columns of the QR for the cached x:** on columns made bad on purpose
  the cached x needed D 1e4 to 1e11, on the QR's columns D 1 (ring 11). A
  try with them before any programme is run might save the programme at ring
  13. Not written, not tried there.

Changed in `src/stage3_exact_z.py` after these reviews (records and
docstrings; no vector is computed differently):

- Where no programme was run (`QR_NO_RANK`, a matrix singular in floating
  point) the record said "the linear programme gave no x" and spoke of an
  optimum. It now says that no programme was run and that this says nothing
  about Z.
- The interior path records `kernel_residual`, the largest entry of M Q. The
  bound of the programme means something for Z only if Q is in the kernel of
  M, and nothing looked at that. Where the programme gave no x, the number is
  also in the text of the attempt; if an x was found and its rounding failed,
  it is in the record (`kernel_lp`) only. No threshold is set on it.
- Docstrings: 460 and 457 are solved; the bound "at most 2.4" for K was
  exceeded (3.25 on 455, 3.44 on 11 / 569) and is replaced by what was
  measured.

A trap one reviewer met: `python -m src.stage3_merge_survey other R ...
check=dense` rewrites the tracked `results/stage3_merge_survey_r*_other.csv`.
Restore them with `git checkout` after a rerun that is only a test.

Tests after this change (one BLAS thread each, four processes side by side,
from the cached dense answers):

| Test | Outcome |
|---|---|
| `python -m src.test_reducibility` | `ok` |
| `check 8`, `check 9` | all checked rows as stored |
| Rounding redone, rings 6 to 11 (1, 1, 5, 8, 31, 81) | 127 of 127 files byte for byte the tracked ones, rows equal in every compared column |
| Smallest pivot reported as 0 (`sing.py ... first0`, 11 / 334) | both row orders: "no linear programme was run (the pivoted QR of M[P] ends at a pivot of 0 ...); this says nothing about Z" |
| Singular columns with a pivot reported as 1 (`first1`, `first1pos`) | outcome as before; `kernel_residual` 0.62 and 0.65, so the number shows that the programme was about another space although it reported a margin of 1 |
| Fallback forced, cached x negated, 11 / 334, 124, 330 | exact, text hashes as before (4d0aadf411c2, 411ae93eb472, edbe6fff0b76); `kernel_residual` 5.2e-14 to 6.2e-14 |
| Modules imported with `fcntl` and `resource` blocked | 39 of 41, the same two not |

Ring 13 was not run again with this change. By a synthetic piece of ring-13
size, `kernel_residual` should add about 10 s there (scaled, not measured).

This section and the change were reviewed before delivery, the text by one
session and the code by another. Mended: a count of negative entries that was
the number of colourings checked, the sentence on large D, the sentence on
where `kernel_residual` is named, a memory figure four times too large, and
the list of configurations. No defect was found in the code paths they ran.

## Ring 13 as a whole (2026-12-23)

`results/stage3_exact_z_r13.csv` has a row for each of the 194
configurations of ring size 13, all exact. The last one, 218, needed a further
step: see "Configuration 218" below.

How the rows came here. 38 were computed on the machine of this session, 156
by worker sessions with the code of `main` at the time, each on a machine of its own. A
worker sent each csv line with the first 16 hex digits of its SHA-256; each
of the 156 lines was compared with its hash.

What was checked, and what was not:

- `src.check_exact_z` accepted every file where it was made (the driver calls
  it; a row says `yes` only then).
- `src.verify_exact_z`, the second checker, has accepted all 194 files too:
  the 38 local ones here, each in agreement with its row; the 156 others on
  the workers' machines, with the code of `main` at b05c212. For these the
  workers sent the verdict, the hash of the file (16 hex digits), the size of
  Z and the four merge counts and "alone" as the second checker found them;
  a script compared them here with the rows: 156 of 156 equal.
- **The 156 files themselves were not seen by this session.** They are in the
  archives the workers sent to the owner; the rows have their hashes. Of the 49
  configurations with a merge in the table below all but 218, and both "alone"
  ones, are among these 156.
- No ring-13 vector file is in the repository, the 38 local ones included
  (they are in this session's `.cache`). From a clone the rows cannot be
  checked again without the files.
- For all 194 rows, `nonextending` plus the number of extending colourings in
  the RSST data is 66,430, the number of colourings of the 13-cycle up to
  renaming.
- There was no survey row and no stored Z at ring size 13, so nothing older
  could be compared.

The counts, in the terms of `notes/cloud-exact-z-small-rings.md`:

| Ring size | Exact | At least one merge that passes the safety test, all targets in Z | Alone (Z is all of N) | Outright |
|---|---|---|---|---|
| 11 | 81 of 81 | 48 | 9 | 0 |
| 12 | 175 of 175 | 93 | 10 | 1 |
| 13 | 194 of 194 | 49 | 2 (395, 396) | 0 |

So the share with such a merge falls from 59% and 53% to 25%: for 145 of the
194, no merge that passes the safety test of Lemma C (in
`lemmas/L004-counting-relations.md`) has all its target colourings in Z. The
test is only sufficient, so a safe merge may be missing from the count, and
the 145 are not evidence that a configuration is not reducible or that no
other contract works. These are statements about Z and target colourings.
Whether a configuration is settled by a lemma is decided in `lemmas/`;
nothing here is added to a tally.

- Z_0 has 171 to 57,781 colourings, median 2,383.
- The dense floating-point answer was complete for 134 and incomplete for 60.
  All 60 are exact all the same: the verdict comes from the exact check, not
  from the solver.
- For 32 configurations the certificate failed in the first row order (rows
  sparse) and passed in the second. In 9 of them the
  dense answer was complete, so an incomplete one is not the only reason.
- The rounding stage of the runs behind the rows took 113 hours (sum of the
  `seconds` column; dense solves and replaced runs not included), with a peak
  of 7.5 GiB in that stage.

### Configuration 218

An earlier run on a worker's machine ended without a dense answer under a
limit of 12.2 GiB. The run here (same limit) had a dense answer after 11,305 s, but
not a complete one: 38,976 colourings in Z_0, 17,109 outside, 3,051 undecided.
The exact step proved the certificate for the 38,976 and found no witness, and
the kernel programme gave an upper bound below 1e-9 for the margin of any
witness: a floating-point verdict that Z is larger. The solver's log shows
why it stopped. In its later rounds y was positive on 42,027 = 38,976 + 3,051
colourings and x on the 17,109 others, a split of all 59,136, but this y had
entries of 7e6 and more and a residual on the equations of 1.7e-6 or more, and
was not used.

`src/stage3_layered.py` (new) looks for the missing part alone: y = c y1 + y2
with the known certificate y1 on Z_0 and a y2 that is at least 1 on the 3,051
and free on Ext and Z_0. In general that is a linear programme with one
variable per undecided colouring (the reduction is in the module's docstring).
Here nothing was left to solve: in floating point the rows of B at all 3,051
undecided colourings are linear combinations of the rows at Ext and Z_0
(singular values of what is left over: at most 1.5e-9), so the weights on the
3,051 can be chosen freely, 1 each, with c = 5.9. The result is a proposal like
every floating-point answer here; the exact step then found certificate
and witness, and both checkers accept the file: Z has exactly 42,027 of the
59,136 non-extending colourings, and 132 of the 9,761 merges that pass the
safety test have all targets in Z.

Tests of the module: at rings 8 to 10, on the 44 configurations with a
complete cached answer and at least 4 colourings in Z, half of Z (chosen at random) was
declared undecided and was given back in 44 of 44; in the 35 of them with a
colouring outside Z, one such colouring was declared undecided and the
programme had no solution in 35 of 35. A first version failed one of
the 44 (ring 8, configuration 4): its cut for "zero" was relative to the
largest singular value, and where all of them are rounding noise it kept
noise as equations. The cut is now absolute.
A second version counted eigenvalues up to 0.07 as zero, which added 814
equations that are not there; its answer for 218 was exact as well, by the
same check. The cut is now at 1e-13 of the largest eigenvalue, with a test
that a gap follows.

    python -m src.stage3_layered 13 218
    python -m src.stage3_exact_z 13 1 218 redo=failed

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
After the review, in `b10/wit/fix/`: `chain1.sh` (every test of the last
table but the two checkers), `sing.py TREE RING CONFIG first0|first1|first1pos`,
`imports.py`, logs in `fix/logs/`.
