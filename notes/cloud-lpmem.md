# The witness fallback and its memory at ring size 13 (2026-12-22)

Branch `brief-10-lpmem`, cut from `brief-9`. One file of code changed:
`src/stage3_exact_z.py` (`kernel_lp_witness`, new `interior_point_margin`
and `_largest_step`, three constants, two message texts in `exact_z`).

**Nothing was run at ring size 13.** Everything said about ring size 13
below is either arithmetic on numbers the ring-13 batch recorded, or an
extrapolation from ring sizes 11 and 12, and is labelled so. Whether 460 and
457 come out exact is not known.

"Exact" below is the verdict of `src.check_exact_z` on the vector file.
Everything about the linear programme (optimum, margin, bound, "within
0.01") is floating point.

## What was asked

At ring size 13 the exact rounding of configurations 460 and 457 ended with
`MemoryError: Unable to allocate 772. MiB for an array with shape
(202413354,) and data type int32` (457: 838 MiB, 219628344) at a process
peak of 12.0 GB. Suspected, not confirmed: the linear programme of
`kernel_lp_witness`. Asked: find where the memory goes; make the fallback
fit in about 5 GB at ring-13 sizes; keep the exactness path; show ring 11 /
71 and ring 12 / 175, 176, 390 still exact with the same Z_0.

## Where the memory went

The suspicion is right. Three pieces of evidence, the first exact
arithmetic, the others measured.

1. The array that could not be allocated. 202413354 = 57882 x 3497 and
   219628344 = 58474 x 3756. 57882 and 58474 are the sizes of O for 460 and
   457 in their `.run.json` (`outside`). So the array has one int32 for
   every entry of a matrix with |O| rows and 3497 (3756) columns: the
   fallback's constraint matrix `[-G, 1]` (G = B_o K, one column per free
   column of M, plus the column of t), as the index array of the sparse copy
   that scipy's `linprog` makes of it. The kernel has dimension 3496 (460)
   and 3755 (457). No other array of the module has that shape.
2. The old programme, one fresh process each, first on parts of O and then
   on all of it (ring 11: 334; ring 12: 410, 343; `tracemalloc` counts what
   numpy allocates, the process peak counts everything):

   | Configuration | Rows x free columns | G | numpy side, peak | Process, added | Time |
   |---|---|---|---|---|---|
   | 11 / 334, first 1500 rows | 1500 x 484 | 5.6 MB | 50 MB | 149 MB | 8 s |
   | 11 / 334, first 3000 rows | 3000 x 484 | 11.1 MB | 95 MB | 279 MB | 25 s |
   | 11 / 334, all | 6259 x 484 | 23.2 MB | 191 MB | 531 MB | 85 s |
   | 11 / 330, all | 6084 x 314 | 14.6 MB | not traced | 429 MB | 15 s |
   | 11 / 124, all | 6024 x 365 | 16.8 MB | not traced | 499 MB | 28 s |
   | 12 / 343, first 3000 rows | 3000 x 663 | 15.2 MB | 268 MB (of it the solve for K) | 364 MB | 52 s |
   | 12 / 343, first 6000 rows | 6000 x 663 | 30.4 MB | 268 MB | 711 MB | 166 s |
   | 12 / 410, first 1500 rows | 1500 x 1486 | 17.0 MB | 254 MB (of it the solve for K) | 470 MB | 171 s |
   | 12 / 410, first 3000 rows | 3000 x 1486 | 34 MB | no result: stopped by a 280 s limit | | |

   The process needs 22 to 30 times the bytes of G, in proportion to the
   number of entries; about 8 of the 22 are numpy copies made on the way
   into the solver (G, -G, the stacked matrix, scipy's copies), the rest is
   inside scipy's HiGHS call. The times were taken on a machine loaded by
   other jobs and are rough.
3. At ring size 13 G alone is 57882 x 3496 x 8 bytes = 1.6 GB. Twenty
   times that is far above the machine; the process got to 12.0 GB while
   still copying and never reached the solver.

Not found: why the rounding of the cached x failed on 460 and 457 in the
first place, which is what sent them to the fallback. The process died
before it wrote a record and the batch log has no line about it.

The fallbacks seen before (71; 175, 176, 390) had 5, 12, 12 and 17 free
columns, so their programmes were tiny (at most 181,000 entries). Ring 13
is the first time the fallback met a kernel of dimension in the thousands.
For the measurements here the fallback was therefore forced on
configurations with a large kernel (334, 124, 330 at ring 11; 410, 357, 343
at ring 12) by replacing the cached x with 0.

That is not the sequence 460 and 457 go through. Their stored x is not 0
(`.cache/outside_zero_r13/460.dense.npz`, `457.dense.npz`: all 11298
entries nonzero, complete), so at ring 13 the witness rounding of the
cached x is tried first, fails, and only then the fallback starts. With
x = 0 that rounding is skipped. The sequence with a failing rounding was
run afterwards with the cached x negated (nonzero, cannot round to a
witness): see "After the review" below.

## What was tried and did not help

- Other ways of handing the programme to HiGHS (11 / 334, all rows): a
  sparse matrix as input 496 MB; without presolve 376 MB; dual simplex
  461 MB; HiGHS's interior point 378 MB; the dual programme (basis of the
  size of the kernel) 448 MB, without presolve 245 MB. Against 461 MB for
  the call as it was. None is below 10 times G.
- Constraint generation (solve on some rows, add violated rows) was **not
  tried**. Reason: with a kernel of dimension n the optimum has up to n + 1
  active rows, so at ring 13 the working set needs several thousand dense
  rows of 3500 entries, and each solve of that size would go through the
  same HiGHS call at 20 times its matrix; on 12 / 410 HiGHS took 171 s for
  1500 rows.

## What was changed

`kernel_lp_witness(B_o, M, A, P, C, box=1.0, method="", gap=LP_GAP,
maxit=LP_MAXIT, say=None)` now has two solvers.

- `"highs"`: the code as it was, unchanged. Taken when the programme has at
  most `LP_DIRECT_ENTRIES` = 500,000 matrix entries (rows of O times free
  columns + 1). Every fallback on record up to ring 12 is below that.
- `"interior"`: `interior_point_margin`, a primal-dual interior-point method
  (predictor and corrector) written for this programme: G dense, many more
  rows than columns. Its only large objects are G and the square matrix
  G^T D G of the Newton step (kernel dimension squared), built from G in
  pieces of 1024 rows. It starts at w = 0, t = -1/2 and keeps G w > t. It
  does not go to the optimum: after each step it has the margin min(G w) of
  its w and an upper bound for the optimum from its multipliers, and it
  stops when the margin is within `LP_GAP` = 0.01 of the bound. Any w with
  a positive margin is a witness to round, so nothing is lost by that. Other
  ends (bound at most 1e-9; margin no longer growing; no positive margin;
  `LP_MAXIT` = 200 steps; no step left) are named in the status.
- For `"interior"` the kernel basis K is first replaced by an orthonormal
  basis Q of the same space (QR of K). The programme is then about B_o Q
  with the box on the coordinates in Q: the same question (is there an x in
  the kernel with Bx > 0 on O), another optimum. So the "margin" of the
  interior path is not comparable with the "optimum" of the HiGHS path.
- `info` (and so the record's `kernel_lp`) has `method`, and for
  `"interior"` also `bound` and `iterations`. The attempt's text says
  "margin ..., at most ... possible, interior point" in place of
  "optimum ...". The margin named there is the value of the programme at
  the w found, min(1, min(G w)): the programme has t <= 1, the bound is a
  bound on t, and so the margin is never printed above the bound (changed
  after the review; before, min(G w) itself was printed and could exceed
  the bound of 1).
- A failed fallback has its own text on the interior path: "best margin
  found ..., upper bound for the optimum ...", and that only a bound of at
  most 1e-9 is a floating-point verdict. The text of the HiGHS path ("If
  the optimum is 0 this is a floating-point verdict ...") is as it was;
  before the review it was used for both paths, where on the interior path
  the number is not the optimum.

The exactness path is as before: the x that comes back is rounded on the
free columns, solved exactly on the pivot columns (`exact_witness`), tested
with the checker's `check_witness`, written, and the file judged by
`check`. `src/check_exact_z.py` is not touched.

## Two failures on the way (both mended, both on record)

- With the basis K and the first version of the method, 11 / 124 (largest
  entry of K 6.5e5): the margin was right after about 21 steps (0.302523;
  HiGHS 0.302532) but the bound stayed at 0.333, and the loop ran on until
  a division by zero at step 48. Two steps of iterative refinement per
  solve brought the bound to 0.308, still not within 1 per cent; a stop
  rule for "margin no longer growing" was added.
- With the basis K, 12 / 410 (largest entry of K 4.6e7): the method ran its
  complementarity down to 1e-15 at a margin of -0.0094 with the dual
  residual stuck at 0.3. That end point is wrong (w = 0 has margin 0, and
  410 has a witness). No witness came out; the status did not claim a
  verdict. This is why the interior path uses Q. With Q, 410 ends within 1
  per cent after 19 steps, and 124 after 18.

## Results: the linear programme alone

One fresh process each, pivots computed beforehand, `method="interior"`.
"Added" is the growth of the process peak over what was resident at entry
(it includes the solve for K, which is old code).

| Configuration | Rows x free columns | G | Steps | Margin / bound | Added | Time | Old path: added, time |
|---|---|---|---|---|---|---|---|
| 11 / 71 | 2385 x 5 | 0.1 MB | 6 | 0.023341 / 0.023365 | 51 MB | 0.5 s | 87 MB, 0.7 s |
| 11 / 330 | 6084 x 314 | 14.6 MB | 24 | 0.027438 / 0.027619 | 80 MB | 2.1 s | 429 MB, 15 s |
| 11 / 124 | 6024 x 365 | 16.8 MB | 18 | 0.088479 / 0.088793 | 84 MB | 2.3 s | 499 MB, 28 s |
| 11 / 334 | 6259 x 484 | 23.2 MB | 15 | 0.196238 / 0.197936 | 93 MB | 2.8 s | 573 MB, 29 s |
| 12 / 131 | 16162 x 331 | 40.9 MB | 25 | 0.117526 / 0.118622 | 283 MB | 9.7 s | not run |
| 12 / 343 | 18089 x 663 | 91.6 MB | 40 | 0.0010801 / 0.0010889 | 286 MB | 34.5 s | not run (would pass 1.5 GB) |
| 12 / 357 | 18614 x 1003 | 142.6 MB | 19 | 0.067656 / 0.068231 | 275 MB | 34.7 s | not run |
| 12 / 410 | 19374 x 1486 | 219.8 MB | 19 | 0.276089 / 0.278798 | 368 MB | 56.9 s | not run |
| 12 / 175 | 7866 x 12 | 0.8 MB | 12 | 0.013430 / 0.013458 | 302 MB | 1.7 s | |
| 12 / 176 | 7866 x 12 | 0.8 MB | 13 | 0.013870 / 0.013874 | 302 MB | 1.7 s | |
| 12 / 390 | 10067 x 17 | 1.4 MB | 16 | 0.0034269 / 0.0034396 | 302 MB | 1.9 s | |

All eleven stopped with "margin within 0.01 of the bound". For each x
returned the smallest Bx on O was 1 to 12 digits and |Mx| at most 6.3e-6
(floating point). On 175, 176 and 390 the 302 MB are the solve for K with
a pivot matrix of 4200 rows, not the programme.

## Results: `exact_z` from end to end

In a scratch tree (the modules' cache and results folders pointed there,
links to the real inputs), one process per run, one BLAS thread. "Forced
interior": `LP_DIRECT_ENTRIES` set to 0. "x = 0": the cached x replaced by
0 so that the fallback is taken; the solver is then chosen by size, which
gives the interior path for these.

| Ring / configuration | Run | Exact | Z_0 (tracked row) | Free columns | Witness: D, digits | Vector file | Process peak | Resident at entry of the fallback |
|---|---|---|---|---|---|---|---|---|
| 11 / 71 | as the module chooses (HiGHS) | yes | 3280 (3280) | 5 | 1, 2 | same text hash as tracked (d3905aace218) | 214 MB | 117 MB |
| 11 / 71 | forced interior | yes | 3280 | 5 | 1, 2 | another vector | 198 MB | 117 MB |
| 12 / 175 | as the module chooses (HiGHS) | yes | 9854 (9854) | 12 | 1, 2 | hash c6863ec70eed; see below | 1079 MB | 295 MB |
| 12 / 175 | forced interior | yes | 9854 | 12 | 10, 3 | another vector | 1079 MB | 295 MB |
| 12 / 176 | as the module chooses (HiGHS) | yes | 9854 (9854) | 12 | 10, 3 | hash 1e237514b5e1; see below | 1077 MB | 295 MB |
| 12 / 176 | forced interior | yes | 9854 | 12 | 10, 3 | another vector | 1077 MB | 295 MB |
| 12 / 390 | as the module chooses (HiGHS) | yes | 7529 (7529) | 17 | 1, 3 | same text hash as tracked (e23482d797ad) | 1070 MB | 299 MB |
| 12 / 390 | forced interior | yes | 7529 | 17 | 1, 3 | another vector | 1070 MB | 299 MB |
| 11 / 334 | x = 0 (interior) | yes | 44 (44) | 484 | 1e3, 27 | another vector | 170 MB | 115 MB |
| 11 / 124 | x = 0 (interior) | yes | 162 (162) | 365 | 1e5, 18 | another vector | 174 MB | 85 MB |
| 11 / 330 | x = 0 (interior) | yes | 10 (10) | 314 | 1e3, 47 | another vector | 174 MB | 85 MB |
| 12 / 343 | x = 0 (interior) | yes | 820 (820) | 663 | 1e5, 137 | another vector | 825 MB | 307 MB |
| 12 / 357 | x = 0 (interior) | yes | 752 (752) | 1003 | 1e5, 107 | another vector | 774 MB | 291 MB |
| 12 / 410 | x = 0 (interior) | yes | 43 (43) | 1486 | 1e7, 88 | another vector | 760 MB | 309 MB |

Fourteen runs, fourteen exact, each with the Z_0 of its tracked row. In the
six runs with a large kernel the process peak is the peak of the pivot
stage: the fallback did not raise it.

175 and 176 on the HiGHS path: the vector files differ from the tracked
ones (tracked text hashes 117ff4b39731 and 7535ec19683c). That was already
so in brief 9 (`notes/cloud-ring13-runnable.md`: 4138b77b938d and
1e237514b5e1 from the code before and after that change). Here 176 gives
1e237514b5e1 again, 175 gives a third vector, c6863ec70eed. The code of
brief 9 (`git archive brief-9`), run here on 175 in the same way (one BLAS
thread), gives c6863ec70eed as well, so the third vector does not come
from this change; the suspicion that it follows the number of threads of
the floating-point solve was not tested. For 176 the old code was not run
again here.
The tracked rows and files were left as they are.

## After the review (same day)

A review of the above found six points, none of them a wrong result. What
was done:

1. **A loop without end** (stands, mended). In `interior_point_margin` the
   ridge added before a second factorisation was `max(10 * ridge, 1e-12 *
   largest diagonal entry)`; with a NaN on the diagonal of the Newton
   matrix Python's `max` gives 0.0, no exit test fired, and the same
   factorisation was tried for ever, using the processor, so that only the
   `seconds` limit of `run` would have ended it. Seen only with an
   artificial G (a NaN put into it), on no configuration. Now the Newton
   matrix is tested for finiteness before it is factored (status "the
   Newton matrix is not finite at step N") and the ridge loop has at most
   20 rounds. Checked: G of 30 x 4 with a NaN, with +inf, with -inf, and G
   times 1e200 each return at step 1 with that status in under 0.2 s; the
   zero matrix and G times 1e-200 end with "bound at most 1e-9".
2. **Two texts of the record** (stands, mended): see the last two points
   of "What was changed". Checked on the reviewer's 300 x 12 matrix with
   columns scaled 1e-6 to 1e6: margin 1.0, bound 1.0 (min(G w) of the w is
   1.0112); the reviewer's six other synthetic matrices end as before
   (four with optimum 0: "bound at most 1e-9" after 1 to 6 steps).
3. **Two figures** (stands, corrected above): G of 457 is 1.64 GiB, not
   1.68; and the remark that `memory=6` would do is withdrawn.
4. **The forced runs skipped the witness rounding** (stands; said above,
   and run): see the table below.
5. **Two processes at once, twice** (stands; it is a slip of the
   measurements, not of the code). During the first round of measurements
   a ring-12 preparation ran beside ring-11 programmes, and a left-over
   trace of 410 ran beside the next run until it was killed by its owner.
   That the two together stayed under about 1.4 GB is an estimate from the
   sizes of the single runs; no log shows it. Everything after the review
   ran one process at a time.
6. **Two small points** (stand). The module's text said the programmes
   above `LP_DIRECT_ENTRIES` are "all at ring size 13"; it now says: the
   two that failed there, 460 and 457, not yet solved. And `git diff
   brief-9 --stat` lists `results/stage3_exact_z_r13.csv`: that is the
   batch's own later commit on brief-9, not a change of this branch (the
   branch was cut at 81c1a4f; against that commit only
   `src/stage3_exact_z.py` differs, and this note is new).

Runs with the code as it is after these changes, scratch tree, one process
at a time, one BLAS thread (logs `.cache/logs/b10_lpmemfix_*.log`).
"Negated x": the cached x times -1, so that the witness rounding is tried
and fails first, as on 460 and 457.

| Ring / configuration | Run | Exact | Z_0 (tracked row) | Free columns | Solver, steps, margin / bound | Witness: D, digits | Process peak | Resident at entry of the fallback |
|---|---|---|---|---|---|---|---|---|
| 11 / 71 | as the module chooses | yes | 3280 (3280) | 5 | HiGHS, optimum 0.5 | 1, 2; same text hash as tracked (d3905aace218) | 214 MB | 116 MB |
| 11 / 334 | negated x | yes | 44 (44) | 484 | interior, 15, 0.196238 / 0.197936 | 1e3, 27 | 172 MB | 115 MB |
| 11 / 124 | negated x | yes | 162 (162) | 365 | interior, 18, 0.088479 / 0.088793 | 1e5, 18 | 174 MB | 126 MB |
| 12 / 390 | as the module chooses | yes | 7529 (7529) | 17 | HiGHS, optimum 0.0714284 | 1, 3; same text hash as tracked (e23482d797ad) | 1070 MB | 299 MB |
| 12 / 175 | forced interior | yes | 9854 (9854) | 12 | interior, 12, 0.013430 / 0.013458 | 10, 3 | 1079 MB | 295 MB |
| 12 / 410 | negated x | yes | 43 (43) | 1486 | interior, 19, 0.276089 / 0.278798 | 1e7, 88 | 760 MB | 312 MB |
| 12 / 343 | negated x | yes | 820 (820) | 663 | interior, 40, 0.0010801 / 0.0010889 | 1e5, 137 | 826 MB | 312 MB |

Seven runs, seven exact by the checker, each with the Z_0 of its tracked
row. In the four runs with negated x the rounding of the cached x was
tried at D = 1e12 and failed in the exact check, then the fallback gave
the witness; the margins, bounds and step counts are those of the runs
with x = 0, the resident memory at entry is 0 to 41 MB higher (312 MB
against 307 and 309 at ring 12), and the process peak is again the peak of
the pivot stage. The reviewer's own runs of this sequence (11 / 116, 11 /
47, 12 / 576 with 1431 free columns; logs `b10_lpmemreview_*.log`) were
exact with the tracked Z_0 as well. This does not change the ring-13
estimate below by more than its own width.

Also after the changes: `python -m src.test_reducibility` prints `ok`;
`python -m src.stage3_exact_z check 8` ends "5 rows; checked 5; all
checked rows as stored"; the module imports with fcntl, resource, flint
and scipy blocked. The new failure text was seen once, on 11 / 71 with
the interior solver replaced by a stub that finds nothing (a test of the
text, not a result): the attempt reads "failed: the interior-point method
gave no x with Bx > 0 on O (... upper bound for the optimum 0.5 ...). Only
a bound of at most 1e-9 is a floating-point verdict ...". No real
configuration has failed in the fallback so far.

Still open after the review: nothing was run at ring size 13; a NaN or an
infinity appearing in G at ring 13 would now end the fallback with a named
status (and the second row order is then tried), not hang it, but why one
would appear has not been looked at because none was seen.

## Memory at ring size 13: an estimate, not a measurement

For 457, the larger of the two (58474 rows of O, kernel dimension 3755,
11298 partitions, rank 7543); 460 is about 10 per cent smaller.

| Item | How obtained | Size |
|---|---|---|
| G = B_o Q, float64 | arithmetic: 58474 x 3755 x 8 | 1.64 GiB |
| Q | 11298 x 3755 x 8 | 0.32 GiB |
| Newton matrix and its factor | 2 x 3756^2 x 8 | 0.21 GiB |
| one piece of B_o as floats while G is built | 2048 x 11298 x 8 | 0.17 GiB |
| the interior path while it runs (sum of the above, vectors) | arithmetic | about 2.3 to 2.4 GiB |
| the solve for K before it (old code: pivot matrix twice as floats, right-hand side three times, K) | arithmetic: 2 x 0.43 + 3 x 0.21 + 0.32 | about 1.8 GiB, gone before G is built |
| resident when the fallback starts (B, its rows on O, M, the pivot matrix) | extrapolated: B is 0.70 GiB, B_o 0.62 GiB; at ring 12 the measured 295 to 309 MB were 1.6 to 2 times B + B_o | 1.7 to 2.6 GiB |
| **the fallback at its largest** | sum | **about 4.1 to 5.0 GiB** |

The same arithmetic gives 262 to 390 MB added for 357 and 410 at ring 12,
where 275 and 368 MB were measured. What the estimate cannot see is memory
that the pivot stage leaves behind in the process at ring 13; at ring 12
almost nothing stayed (peak 760 to 1079 MB, resident at entry about 300
MB). The sixteen ring-13 configurations done so far peak at 5.22 to 5.34 GB
in the pivot stage, without the fallback. So the expectation is that 460
and 457 peak at about that figure, the fallback staying at or below it.
The old path would have needed more than 20 x 1.6 GB.

Time, extrapolated from 410 (57 s for 19 steps, cost per step in proportion
to rows x columns^2, a factor 19 for 457): 20 to 40 minutes for the
programme on one thread, if the number of steps stays in the range seen
(15 to 40). Not measured.

## In doubt

- Ring 13 was not run. The interior method has been run on eleven
  programmes, the largest 19374 x 1486; ring 13 is 58474 x 3755. The basis
  K failed on one of them before Q was introduced; that Q is enough at ring
  13 is an expectation.
- If the method ends without a positive margin, the status says so and the
  attempt is recorded as failed. Only "the bound on the optimum is at most
  1e-9" is a (floating-point) verdict that there is no witness; the other
  ends are "not found".
- Why the cached x of 460 and 457 did not round is unknown. In `exact_z`
  the fallback comes before the second row order ("large y") is tried; 347
  (ring 12) and 596 (ring 13) passed only in that second order. The order
  of these attempts was not changed. If the fallback fails, the second
  order is still tried, and the fallback again in it.
- The step count (15 to 40 here) is not a bound. `LP_MAXIT` is 200.
- The HiGHS path still needs 20 to 30 times its matrix: at the limit of
  500,000 entries (4 MB) that is about 100 MB. A programme between the
  sizes seen so far (181,000 entries) and the limit has not occurred.

## How to repeat

Checks of this branch:

    python -m src.test_reducibility          # ok
    python -m src.stage3_exact_z check 8     # all rows as stored

Ring 13, 460 and 457, **only when the batch `stage3_exact_z run 13` has
ended** (a second `run` is refused by its lock), from the tree the batch
ran in, with this change merged there. Their dense answers are stored, so
only the rounding is done again:

    python -m src.stage3_exact_z run 13 460 457 redo=failed memory=9.8 seconds=36000

`memory=9.8` is the batch's own limit. Do not lower it on the strength of
the estimate above: the limit is on address space (RLIMIT_AS), not on
memory in use, and the finished ring-13 configurations already reach 5450
to 6023 MB of address space in the exact stage without the fallback (589:
6023, peak 5338 MB), so 6 GiB (6442 MB) would leave almost no room. How
much address space the fallback adds was not measured.
The record `.cache/exact_z_r13/N.json` then has `kernel_lp` (method, margin
as `optimum`, bound, iterations, seconds) and `peak_at` for each stage.

The measurements of this note (scratch scripts, not in the repository; the
running record `attempts.md` is beside them; logs in
`.cache/logs/b10_lpmem_*.log`):

- `prep.py RING CONFIG SCRATCH`: pivots of M in the sparse row order.
- `lpbench.py SCRATCH RING CONFIG old|new [method=interior]`: one programme
  in a fresh process, memory and time (`old`: the function of brief 9).
- `memtrace.py`, `variants.py`: the old programme on parts of O with
  `tracemalloc`; other forms of the HiGHS call.
- `ez_run.py TREE RING default|interior|highs|nox CONFIG`: `exact_z` in a
  scratch tree; `nox` replaces the cached x by 0.
