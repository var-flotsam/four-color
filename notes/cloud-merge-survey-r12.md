# Merge survey at ring size 12 — partial run (2026-12-15)

Brief 3 of `notes/cloud-briefs.md`. Branch `cloud/brief3-merge-survey-r12`.
**Ring 12 was not completed**: 17 of the 175 ring-12 configurations have a
forced-zero set, 9 of those 17 have the cross-check. Ring 13 was not
started. Everything below about Z is a floating-point solver verdict; nothing
here is exact, and nothing is proved.

## What the two programmes are

For a configuration K with ring size r, B is the 0/1 matrix "ring colouring
is constant on the blocks of the partition" (`relation_matrix` in
`src/counting.py`), and Z is the set of non-extending ring colourings whose
count is forced to be zero by the counting relations (L004, Theorem B).

- `zero` (`forced_zero`): one linear programme finds Z. A safe merge has a real
  certificate exactly if its target colourings lie in Z.
- `other` (`outside_zero`): a different programme finds the non-extending
  colourings provably outside Z. The two answers must split the non-extending
  colourings exactly ("agree").

## Sizes (measured)

| Ring | Colourings | Partitions in NCP(r) | Non-zeros of B | B as int8 | B as float64 |
|---|---|---|---|---|---|
| 11 | 7,381 | 1,585 | 495,088 | 12 MB | 94 MB |
| 12 | 22,144 | 4,213 | 2,696,240 (2.9 %) | 93 MB | 746 MB |
| 13 | 66,430 | 11,298 | not built | (750 MB) | (6 GB) |
| 14 | 199,291 | 30,537 | not built | (6 GB) | (49 GB) |

The bracketed figures are rows × columns, not measured. Building
`relation_matrix(12)` takes 0.9 s. The dense int8 matrix fits; what does not
fit comfortably is the dense float constraint matrix of `forced_zero`,
4,213 × 44,288 numbers = 1.5 GB before the solver copies it. The 175 ring-12
configurations have between 17,458 and 19,475 non-extending colourings.

## Inputs built first

`.cache/` had nothing for ring 12. A scratch script (a copy of the one used
for rings up to 11, restricted to ring 12, one worker; not in the repository)
built `.cache/sets_r12.npz` (extendable colourings, `extendable_ids`),
`.cache/kempe_r12.npz` and `.cache/rounds_r12.npz` in 19 s, peak memory 82 MB.
Only `rounds_r12.npz` is read by the survey (entry 0 = colouring extends).

## Changes to `src/stage3_merge_survey.py`

`src/counting.py` was not changed. The `search` function and its command-line
branch were not touched.

1. **Sparse programme** (`SPARSE_FROM = 10000` colourings, so ring 12 and up).
   `forced_zero` builds the same constraint matrix as a sparse matrix. Rings up
   to 11 take the old dense path. `outside_zero` was already sparse; it now
   converts to sparse before converting to float (same matrix, no 0.7 GB dense
   copy).
2. **Interior point without crossover, tried first, for the same sizes**
   (`NO_CROSSOVER`). Reason and justification are in the next section. The old
   sequence of solver attempts follows unchanged if that attempt fails.
3. `zero RING [sizes] [workers] [configurations ...]` and
   `other RING [workers] [configurations ...]`: a worker count and a list of
   configurations (run in the order given). The per-configuration cache
   `.cache/forced_zero_r{RING}/{index}.npz` now also stores the solve time, and
   `other` reads Z from it, so a run can be stopped and resumed and the csv
   rebuilt from the cache.
4. Scipy's warning about the option it does not know (`run_crossover`, which it
   passes on to HiGHS) is silenced in a small wrapper `_linprog`.

**Smaller rings unchanged — checked.** Ring 9, `zero` (with `sizes` = 1000, as
the committed json evidently was) and `other`, rerun in a scratch folder
(scratch cache and results, so no committed file was rewritten), once on the
default path and once with `SPARSE_FROM = 0` (sparse matrix and no crossover
forced): in both cases `stage3_merge_survey_r9_zero.csv` and `_other.csv` are
identical to the committed ones apart from the time and slack columns, and
`_zero.json` is identical. (With the default `sizes` = 24 the json differs
from the committed one in which merges are sized, not in the verdicts.)
Ring 11 was **not** rerun. `python -m src.test_reducibility` prints `ok`.

## Step 1: timing one configuration (392, the one with the fewest non-extending colourings)

Machine: 4 cores (Intel Xeon 2.1 GHz), 15 GB, shared; load average 4–7
throughout from other jobs, so every time below is inflated by an unknown
factor (my process got roughly 60–95 % of one core). scipy 1.18.1 with its
bundled HiGHS 1.12.0, Python 3.13, one thread.

| Programme | Solver steps | Seconds | Peak memory | Answer |
|---|---|---|---|---|
| `forced_zero`, sparse, IPM + crossover | as at ring 11 | 546 | 1.58 GB | Z = all 17,458, slack 0 |
| `forced_zero`, sparse, IPM only | 6 iterations, 82 s | 91 | 1.20 GB | Z = all 17,458, slack 1.4e-11 |
| `outside_zero`, IPM + crossover | IPM 608 s, crossover 230 s ending "imprecise", simplex clean-up 33 s | 874 | 1.44 GB | outside = 0, slack 0 |
| `outside_zero`, IPM only | 452 s | 458 | 1.47 GB | outside = 0, slack 1.1e-16 |

The dense `forced_zero` was not run at ring 12 (its matrix alone is 1.5 GB).

**Why dropping crossover is sound here.** Crossover turns the interior-point
answer into a vertex. In `forced_zero` the optimal value of t(κ) is the same
in every optimal solution: 1 if κ is in Z, and 0 otherwise (if no y has
y(κ) ≥ 1 then, the conditions being closed under scaling, every admissible y
has y(κ) = 0). The same holds for u in `outside_zero`. So any optimal
solution, vertex or not, gives the same 0/1 vector, and the interior-point
answer approaches it; the functions return the largest distance from 0/1
("slack") and it is in the csv. This is an argument about the exact
programme; the solver's answer is still floating point either way. Evidence
that the verdicts do not change: the four runs above, and ring 9 (8
configurations, both programmes, identical results).

**In `outside_zero` most of the time goes into IPX's starting basis** (about
300 of the 608 s for configuration 392: "Constructing starting basis"), not
into iterations.

## Step 2: what was run

Order: by number of non-extending colourings, smallest first
(392, 391, 393, 390, 92, 93, 175, 176, 375, 376, 236, 94, 177, 109, 491, 173,
174, …). One worker throughout for `zero` (load average was 4–7, above the
limit of 3 set for this shared machine); a second worker for `other` only
during about 20 minutes when the load average was below 3 (configurations
174 and 491).

    python -m src.stage3_merge_survey zero 12 0 1 <four configurations>     (repeated; 16:01–17:35)
    python -m src.stage3_merge_survey zero 12 0 1 <all 17>                  (rebuilds csv/json from the cache, 9 s)
    python -m src.stage3_merge_survey other 12 1 <one or two configurations> (repeated; 17:36–19:36)

`sizes` = 0: the smallest sum of |y| per merge (`lp_size`) was not computed,
so `best_real_size` is empty and `best_merge` is the maximal merge with the
fewest colourings to cover. Logs: `.cache/logs/b3_*.log` (not in the
repository).

### `zero`: 17 of 175 configurations

Solve times 94–1,133 s (median about 275 s; total about 95 minutes for 17),
peak memory about 1.2 GB per process. Largest slack 2.9e-08. No solver
failure: every programme was solved by the first attempt (IPM, no crossover).

| Configuration | Non-extending | In Z | Needs no reducer | Safe merges | With certificate | Maximal with certificate | Slack | Solve s |
|---|---|---|---|---|---|---|---|---|
| 92 | 17,704 | 6,562 | no | 1,261 | 0 | 0 | 7.9e-12 | 1133 |
| 93 | 17,709 | 6,938 | no | 1,121 | 0 | 0 | 2.9e-11 | 541 |
| 94 | 17,820 | 11,442 | no | 468 | 6 | 4 | 1.0e-08 | 276 |
| 109 | 17,929 | 17,929 | yes | 3,327 | 3,327 | 859 | 5.2e-11 | 147 |
| 173 | 18,032 | 14,966 | no | 735 | 118 | 55 | 1.4e-12 | 320 |
| 174 | 18,032 | 14,966 | no | 735 | 124 | 56 | 1.2e-09 | 272 |
| 175 | 17,720 | 9,854 | no | 1,074 | 170 | 47 | 2.0e-09 | 247 |
| 176 | 17,720 | 9,854 | no | 1,074 | 174 | 46 | 8.6e-09 | 312 |
| 177 | 17,906 | 14,810 | no | 1,252 | 217 | 80 | 2.9e-08 | 264 |
| 236 | 17,780 | 17,780 | yes | 1,477 | 1,477 | 312 | 2.7e-10 | 177 |
| 375 | 17,756 | 10,106 | no | 1,099 | 173 | 46 | 4.2e-09 | 279 |
| 376 | 17,756 | 10,106 | no | 1,099 | 179 | 48 | 2.3e-08 | 300 |
| 390 | 17,596 | 7,529 | no | 923 | 0 | 0 | 9.4e-09 | 583 |
| 391 | 17,548 | 17,548 | yes | 735 | 735 | 179 | 9.2e-12 | 335 |
| 392 | 17,458 | 17,458 | yes | 1,252 | 1,252 | 265 | 1.4e-11 | 94 |
| 393 | 17,548 | 17,548 | yes | 735 | 735 | 187 | 3.0e-11 | 219 |
| 491 | 17,986 | 17,986 | yes | 870 | 870 | 222 | 7.0e-10 | 234 |

Of the 17 (all floating-point verdicts):

- **6 need no reducer** (Z is every non-extending colouring: reducible by
  identity alone): 109, 236, 391, 392, 393, 491.
- **8 more have a safe merge with a real certificate** (14 in all): 94, 173,
  174, 175, 176, 177, 375, 376.
- **3 have none** (no safe merge has all its target colourings in Z, and no
  safe merge is outright): 92, 93, 390.
- No configuration has an "outright" merge (a safe merge with no
  non-extending colouring to cover).

These 17 are the configurations with the fewest non-extending colourings, not
a random sample; nothing follows for the other 158.

### `other`: cross-check

**9 of the 17 were cross-checked; all 9 agree** (the two answers split the
non-extending colourings exactly: nothing in both, nothing in neither). Every
one of the 9 was solved by the first attempt (IPM, no crossover), 323–700 s
each, about 1.5 GB per process; largest slack 6.6e-10.

| Configuration | Non-extending | In Z (`zero`) | Outside Z (`other`) | In both | In neither | Agree | Slack | Seconds |
|---|---|---|---|---|---|---|---|---|
| 109 | 17,929 | 17,929 | 0 | 0 | 0 | yes | 2.9e-17 | 388 |
| 173 | 18,032 | 14,966 | 3,066 | 0 | 0 | yes | 3.2e-10 | 696 |
| 174 | 18,032 | 14,966 | 3,066 | 0 | 0 | yes | 2.3e-10 | 700 |
| 177 | 17,906 | 14,810 | 3,096 | 0 | 0 | yes | 6.6e-10 | 646 |
| 236 | 17,780 | 17,780 | 0 | 0 | 0 | yes | 1.1e-15 | 393 |
| 391 | 17,548 | 17,548 | 0 | 0 | 0 | yes | 4.6e-16 | 428 |
| 392 | 17,458 | 17,458 | 0 | 0 | 0 | yes | 1.1e-16 | 323 |
| 393 | 17,548 | 17,548 | 0 | 0 | 0 | yes | 8.2e-17 | 604 |
| 491 | 17,986 | 17,986 | 0 | 0 | 0 | yes | 2.0e-14 | 476 |

Six of the nine are the configurations that need no reducer (the cross-check
finds nothing outside Z); three (173, 174, 177) have a partial Z.

**Two programmes did not finish and were killed by hand: 390 after 31.5
minutes and 175 after 30.5 minutes** (29 minutes of processor time), both
still without an answer. These are not solver verdicts of any kind; the
cross-check for 390 and 175 is simply missing. Both have many colourings
outside Z according to `zero` (10,067 and 7,866), against about 3,070 for the
three partial ones that finished in 11–12 minutes. After the second kill the
remaining time was given to the configurations expected to be quick, so the
nine are **not** the nine smallest: 92, 93, 94, 176, 375, 376 were never
started in `other`, and the ones never started are mostly those with a small Z.
The cross-check therefore covers none of the three configurations for which
`zero` says "no merge has a certificate".

## What was not done

- **158 of the 175 ring-12 configurations have no `zero` run**, and
  8 of the 17 that have one have no cross-check
  (390 and 175 killed after 30 minutes; 92, 93, 94, 176, 375, 376 never started).
- Ring sizes 13 and 14 (331 configurations): nothing. Step 3 (an estimate
  from one ring-13 configuration) was not attempted because ring 12 did not
  complete comfortably.
- `sizes` (smallest real certificate per merge) at ring 12; the `search` for
  integer certificates at ring 12.
- Ring 11 was not rerun with the new no-crossover path (it still takes the old
  path; the threshold is 10,000 colourings).
- No push and no pull request (no push access in this session); the work is
  committed locally on the branch.

## Estimates (not measurements of a full run)

- Ring 12, `zero`: 17 programmes took about 95 minutes on one contended core,
  5.6 minutes each on average. If the remaining 158 behave alike (unknown: they
  have more non-extending colourings), that is about 15 hours on one core, or
  about 4 hours with 4 uncontended workers at 1.2 GB each.
- Ring 12, `other`: the 9 that finished took 323–700 s (mean 8.6 minutes), but
  the two that were killed show that programmes with a large set outside Z
  take more than 30 minutes here, and that is probably the majority of the
  configurations not yet run. No honest total can be given; at least 25 hours
  on one core for 175, likely several times that.
- Ring 13: B has 66,430 × 11,298 entries, three times as many rows and 2.7
  times as many columns as at ring 12; B alone is 750 MB as int8, and the
  sparse programme will hold roughly 8–9 times as many non-zeros if the
  density behaves as from 11 to 12 (4.2 % → 2.9 %); not measured. From ring 11
  to ring 12 the `forced_zero` time went from about 12 s on average (committed
  csv, crossover included) to 5.6 minutes without crossover. Nothing here
  supports a ring-13 time better than "hours per programme with this solver";
  194 configurations would be a multi-day run. Not started.

## Failures and dead ends

- **The run stopped early.** The session was interrupted at about 19:25 and
  resumed at 21:19, after the time allowed; the `other` script had ended by
  itself at 19:36 (its deadline) and nothing was running in between. No
  further programmes were started after the resume; the csv files were
  rebuilt from the per-configuration cache (seconds).

- **Crossover at ring 12**: multiplied the time by 1.9 (`outside_zero`) and 6
  (`forced_zero`) and ended
  "imprecise" in `outside_zero` (table above). Dropped for large rings.
- **`outside_zero` did not finish within 30 minutes for configurations 390
  and 175** (see above). Killed by hand, so it is not known whether the first
  attempt would have reached its 1,800 s limit and what the later attempts
  would have done. With the limits as coded, a programme that fails every
  attempt could occupy a worker for several hours; for a full ring-12 run the
  attempt list should be shortened or the failures skipped and listed.
- **HiGHS's other interior-point solver ("hipo")**: its name appears in the
  library bundled with scipy, and a normal-equations method ought to suit
  this matrix (4,213 rows). A test that forced `solver="hipo"` through a
  patched private scipy function, on ring-11 configuration 16, produced no
  output in 10 minutes (the committed ring-11 time for that programme is 79 s)
  and was killed. The output was being filtered, so it is **not known** whether
  the solver ran, hung or was rejected. Not pursued.
- `/usr/bin/time` does not exist on this machine; peak memory was read with
  `resource.getrusage` instead.
- The first version of the second-worker script skipped a configuration each
  time the load was too high (fixed; no result was affected).
- An attempt of mine to `git stash` while the run was going was refused by the
  session's safety check — rightly: the running batches import the source file.

## Suggestions for whoever continues

- Run on a machine that is not shared; 4 workers × 1.5 GB fits in 8 GB.
- `python -m src.stage3_merge_survey zero 12 0 W` (no list) resumes from
  `.cache/forced_zero_r12/` if that folder is kept; it is not in the
  repository, so on a fresh machine the 17 programmes are recomputed.
- The `other` programme is the bottleneck. Things not tried: a looser
  `ipm_optimality_tolerance`; a solver with a direct (Cholesky) interior-point
  method; giving the programme to the solver in dual form.
