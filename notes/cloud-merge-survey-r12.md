# Merge survey at ring size 12 (2026-12-15/16)

Brief 3 of `notes/cloud-briefs.md`. Branch `brief-3`.

**Result in one paragraph.** `zero` was run for all 175 ring-12
configurations. For 148 the solver gave an answer; for 27 it gave
none (the first attempt ended with HiGHS status "Unknown"; on the one
configuration looked at with the solver's log on, 413, the interior-point
method had stopped with "no progress"; that is a failure on record, not a
verdict). Of the 148: 73 have a safe merge with
a real certificate, 10 of them needing no reducer at all; 75
have none. The cross-check `other` was run for 13 of the 148 and
agrees for all 13; for 11 more it ended without an answer (9
stopped at a time limit of 2,400 s, 2 stopped by hand after about 30 minutes),
and for the other 124 it was not run. Ring 13 was not started.
**Everything about Z is a floating-point solver verdict; nothing here is
exact, and nothing is proved.**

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
   (`NO_CROSSOVER`). Reason and justification are in the timing section. The
   old sequence of solver attempts follows unchanged if that attempt fails.
3. `zero RING [sizes] [workers] [configurations ...]` and
   `other RING [workers] [configurations ...]`: a worker count and a list of
   configurations. Finished programmes are kept per configuration in
   `.cache/forced_zero_r{RING}/` and `.cache/outside_zero_r{RING}/`, so a run
   can be stopped and resumed and the csv rebuilt from the cache.
4. Scipy's warning about the option it does not know (`run_crossover`, which it
   passes on to HiGHS) is silenced in a small wrapper `_linprog`.

Added on 16 December after a review of the code (two reviewers, each finding
checked by a second reader; all the points below were confirmed defects):

5. **A solver failure no longer stops the run and is kept on record.**
   Before, `forced_zero` ended in an `assert`; one configuration without an
   answer aborted the whole pool, the result files were not written, and the
   failure was recorded nowhere. Now `forced_zero` returns "no answer" with
   what the solver said at each attempt; `zero` writes a row with empty
   columns and `solver_slack` = "no answer: …", lists the configurations in
   its summary, and keeps the failure in
   `.cache/forced_zero_r{RING}/N.failed.json` (delete the file to try again).
6. **An answer further than 1e-6 from 0/1 is not accepted** (`MAX_SLACK`), in
   both programmes and at every ring size, also when it is read back from
   `.cache`; the next attempt is tried instead. (No stored answer on record
   is that far off.)
7. **With a list of configurations, the rows of the other configurations stay
   in the csv/json** (before, the files were overwritten with only the
   configurations asked for). Result files are written under another name and
   moved into place, under a lock, so that two runs cannot damage them.
8. **`other` reuses a stored answer only if it was compared with the same Z**
   (a mark of Z is stored with it, column `z_mark`; the nine rows stored
   before the mark existed are accepted on the size of Z alone and have the
   column empty), never stores a failure, records which solver attempt
   answered (column `attempt`; empty for those nine rows, for which the
   attempt was not recorded), and calls a shortfall after a boxed attempt
   "incomplete (box)" instead of a disagreement. Configurations without a
   stored Z are skipped and listed, and lose their row.
9. From ring size 12 on `zero` never computes `best_real_size` (`lp_size` is
   dense and has no time limit), whatever `sizes` says.
10. An unknown configuration number stops with a message. So does a
    configuration number of the ring size where `sizes` or the worker count
    belongs, if it stands alone after the ring size (`zero`) or is larger
    than the number of cores. Not caught: a configuration number not above
    the core count in the worker position.

Not changed, known: the equation residual of the interior-point answer is not
computed or stored (see "How far to trust the verdicts"); the time limit per
attempt is fixed at 1,800 s in the code.

**Smaller rings unchanged — checked twice.** Before the first ring-12 run and
again after the changes 5–10: ring 9, `zero` (with `sizes` large enough to
size every merge, as the committed json evidently was) and `other`, rerun in a
scratch folder (scratch cache and results, so no committed file was
rewritten). `stage3_merge_survey_r9_zero.csv` is identical to the committed
one apart from the time and slack columns, `_zero.json` is identical, and the
first eight columns of `_other.csv` are identical (it now has two more
columns, `attempt` and `z_mark`). The failure path was tested at ring 9 by
making `forced_zero` return "no answer" for one configuration: the row, the
summary line, the stored failure, the skip in `other` and the retry after
deleting the file all behaved as described. Ring 11 was **not** rerun.
`python -m src.test_reducibility` prints `ok`.

## Step 1: timing one configuration (392, the one with the fewest non-extending colourings)

Machine: 4 cores (Intel Xeon 2.1 GHz), 15 GB, shared; load average between about 2 and 6 in the logged samples, from other jobs, so every time below is inflated by an unknown
factor (my process got roughly 60–95 % of one core). scipy 1.18.1 with its
bundled HiGHS 1.12.0, Python 3.13, one thread.

| Programme | Solver steps | Seconds | Peak memory | Answer |
|---|---|---|---|---|
| `forced_zero`, sparse, IPM + crossover | as at ring 11 | 546 | 1.58 GB | Z = all 17,458, slack 0 |
| `forced_zero`, sparse, IPM only | 6 iterations, 82 s | 91 | 1.20 GB | Z = all 17,458, slack 1.4e-11 |
| `outside_zero`, IPM + crossover | IPM 608 s, crossover 230 s ending "imprecise", then 1 simplex iteration; 33 s of the total is outside the interior-point solver (presolve, set-up, clean-up) | 874 | 1.44 GB | outside = 0, slack 0 |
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

Machine throughout: 4 cores (Intel Xeon 2.1 GHz), 15 GB, scipy 1.18.1 with its
bundled HiGHS 1.12.0, Python 3.13, one thread per process. Each process holds
about 1.2 GB (`zero`) or 1.5 GB (`other`). `sizes` = 0 everywhere, so
`best_real_size` is empty and `best_merge` is the maximal merge with the
fewest colourings to cover. Order: by number of non-extending colourings,
smallest first. Logs are in `.cache/logs/` (not in the repository).

The run was done in five stretches, which matters for the timings and for the
failures:

| Stretch (UTC) | How | Result |
|---|---|---|
| 15 Dec 16:01–17:35 | 1 worker, machine shared with other jobs | 16 answered; with 392, answered just before by the timing run, 17 stored |
| 16 Dec 00:59–05:00 | 3 workers in batches of 12, plus 1 helper process working from the other end of the list | 60 more answered (77); two batches were aborted by the `assert` described in change 5 (configurations 573 and 523 or 131); each aborted batch ran for about 105 minutes, the last 75–80 of them with idle workers (two in the first, one in the second, where both 523 and 131 were unanswered); the helper's configuration 127 was stopped by hand after about 75 minutes (the stop is not in the log, only the start at 03:45) |
| 16 Dec 05:00–09:18 | one process per configuration, 4 at a time, each stopped from outside after 2,700 s | 53 more answered (130); 12 stopped at 2,700 s without an answer (65, 451, 413, 452, 345, 346, 417, 154, 419, 429, 428, 129); the stretch was ended by hand at about 09:18 before its list was finished, which cut off 343, 578 and 423 after about 19, 7 and 5 minutes (423 was answered in the next stretch) |
| 16 Dec 09:18–11:59 | one process per configuration, 3 at a time, **first solver attempt only** (see below) | 18 more answered (148); 27 recorded as no answer, the 16 that had failed or been stopped before among them |
| 16 Dec 11:59 | `python -m src.stage3_merge_survey zero 12 0 4` | rebuilt csv/json from the cache in 24 s |

Before the second stretch the work had been interrupted twice (a usage limit
on the session, and a restart of the machine; the system gives its start time
as 23:45 on 15 December). The cache folder kept every answer it had stored.

"First solver attempt only": in the fourth stretch a scratch wrapper (not in
the repository) answered every attempt after the first with "not tried in this
run", so that a configuration on which the interior-point method fails is
recorded after about 10 minutes instead of occupying a worker for up to two
hours. The csv says so in each of the 27 rows.

### `zero`: 148 of 175 answered, 27 without an answer

Solve times of the 148: 94–1133 s, median 429 s,
19.0 hours of solving in all (under varying load: 1 to 5 processes on
4 cores). Largest slack 3.8e-07. Which attempt answered is not recorded for
`zero`. The 18 answered in the fourth stretch were answered by the first
attempt (interior point, no crossover), since no other was run; for the other
130 that is likely (no solve took longer than 1133 s, less than one
time limit) but not recorded.

Of the 148 (all floating-point verdicts):

- **10 need no reducer** (Z is every non-extending colouring:
  reducible by identity alone): 98, 99, 100, 109, 236, 383, 391, 392, 393, 491.
- **73 have a safe merge with a real certificate** (the 10
  included).
- **75 have none** (no safe merge has all its target colourings in Z,
  and no safe merge is outright).
- Configurations with an "outright" merge (a safe merge with no non-extending
  colouring to cover): 1 (99).

**No answer (27):** 63, 65, 127, 129, 131, 154, 243, 244, 343, 345, 346, 413, 416, 417, 418, 419, 420, 428, 429, 430, 451, 452, 523, 573, 578, 598, 600. They have 18,282–19,100
non-extending colourings; configurations both smaller and larger were
answered, so it is not a matter of size. For each the csv row reads

    no answer: highs-ipm without crossover: The HiGHS status code was not recognized. (HiGHS Status 15: model_status is Unknown; primal_status is Infeasible); highs-ipm: not tried in this run; highs: not tried in this run; highs-ds: not tried in this run

What is known about these 27, by what was actually observed:

- For all 27 the first attempt stopped by itself after 5–15 minutes with the
  status above. With the solver's log switched on (configuration 413 only)
  the reason is "IPM no progress" after 35 iterations, with residuals of
  about 2e-3. It did not run out of time.
- 573: all four attempts were tried in the second stretch and none answered
  (the `assert` reported "Time limit reached" from the last one, after about
  100 minutes).
- 65, 451, 413, 452, 345, 346, 417, 154, 419, 429, 428, 129: stopped from
  outside after 2,700 s. Their logs are empty, so which attempt was running is
  not recorded; from the first-attempt failure times recorded later and the
  limit of 1,800 s per attempt, the first attempt had presumably failed and
  the second or third was running. 127: stopped by hand after about 75
  minutes, likewise unrecorded.
- 523 and 131: one of them failed every attempt in the second stretch (the log
  does not say which); the other was lost with the batch. Both then failed the
  first attempt in the fourth stretch.
- The other 11 (63, 243, 244, 343, 416, 418, 420, 430, 578, 598, 600) have
  only a failed first attempt on record; 343 and 578 had also been started in
  the third stretch and were cut off when it was ended, with nothing logged
  about how far they had got.

So "no answer" means: this solver, with these settings, did not produce one.
Nothing is known about Z for these configurations.

| Configuration | Non-extending | In Z | Needs no reducer | Safe merges | Outright | With certificate | Maximal with certificate | Slack | Solve s |
|---|---|---|---|---|---|---|---|---|---|
| 20 | 18,792 | 5,327 | no | 1,252 | 0 | 0 | 0 | 3.3e-08 | 547 |
| 22 | 18,702 | 18,432 | no | 2,044 | 0 | 958 | 328 | 1.3e-10 | 180 |
| 62 | 18,982 | 4,301 | no | 1,252 | 0 | 0 | 0 | 3.9e-08 | 725 |
| 64 | 18,781 | 3,248 | no | 1,300 | 0 | 0 | 0 | 1.9e-08 | 900 |
| 66 | 18,858 | 3,829 | no | 1,765 | 0 | 0 | 0 | 2.8e-08 | 732 |
| 67 | 18,667 | 3,427 | no | 1,121 | 0 | 0 | 0 | 2.9e-09 | 284 |
| 68 | 18,487 | 3,492 | no | 1,167 | 0 | 0 | 0 | 4.7e-09 | 269 |
| 69 | 18,496 | 2,676 | no | 1,311 | 0 | 0 | 0 | 1.2e-07 | 667 |
| 73 | 19,302 | 629 | no | 3,097 | 0 | 0 | 0 | 7.9e-13 | 419 |
| 74 | 19,300 | 665 | no | 2,695 | 0 | 0 | 0 | 2.3e-10 | 368 |
| 75 | 19,303 | 566 | no | 3,591 | 0 | 0 | 0 | 4.1e-10 | 428 |
| 76 | 19,281 | 626 | no | 3,609 | 0 | 0 | 0 | 3.3e-16 | 472 |
| 79 | 18,701 | 14,879 | no | 1,733 | 0 | 40 | 29 | 5.9e-10 | 327 |
| 80 | 18,727 | 7,068 | no | 2,341 | 0 | 0 | 0 | 1.7e-09 | 243 |
| 81 | 18,831 | 12,629 | no | 2,356 | 0 | 0 | 0 | 3.7e-10 | 486 |
| 84 | 18,698 | 14,624 | no | 1,635 | 0 | 154 | 81 | 5.0e-13 | 357 |
| 85 | 18,714 | 10,786 | no | 1,643 | 0 | 3 | 3 | 1.1e-08 | 352 |
| 86 | 18,730 | 8,726 | no | 1,671 | 0 | 6 | 5 | 3.6e-09 | 261 |
| 89 | 18,563 | 5,593 | no | 1,252 | 0 | 0 | 0 | 5.0e-09 | 392 |
| 90 | 18,475 | 5,303 | no | 1,783 | 0 | 0 | 0 | 1.0e-09 | 410 |
| 92 | 17,704 | 6,562 | no | 1,261 | 0 | 0 | 0 | 7.9e-12 | 1133 |
| 93 | 17,709 | 6,938 | no | 1,121 | 0 | 0 | 0 | 2.9e-11 | 541 |
| 94 | 17,820 | 11,442 | no | 468 | 0 | 6 | 4 | 1.0e-08 | 276 |
| 97 | 18,663 | 16,188 | no | 3,543 | 0 | 281 | 137 | 4.6e-09 | 284 |
| 98 | 18,644 | 18,644 | yes | 3,591 | 0 | 3,591 | 928 | 1.5e-10 | 225 |
| 99 | 18,844 | 18,844 | yes | 3,097 | 1 | 3,096 | 791 | 4.4e-10 | 435 |
| 100 | 18,834 | 18,834 | yes | 4,212 | 0 | 4,212 | 1177 | 6.0e-10 | 441 |
| 109 | 17,929 | 17,929 | yes | 3,327 | 0 | 3,327 | 859 | 5.2e-11 | 147 |
| 128 | 18,946 | 640 | no | 1,917 | 0 | 0 | 0 | 3.3e-16 | 834 |
| 132 | 18,649 | 3,311 | no | 1,345 | 0 | 0 | 0 | 7.3e-09 | 404 |
| 133 | 18,625 | 3,085 | no | 1,484 | 0 | 0 | 0 | 5.8e-12 | 544 |
| 137 | 19,369 | 168 | no | 3,429 | 0 | 0 | 0 | 2.0e-10 | 291 |
| 138 | 19,419 | 480 | no | 2,812 | 0 | 0 | 0 | 8.5e-12 | 391 |
| 139 | 19,418 | 454 | no | 3,771 | 0 | 0 | 0 | 1.1e-10 | 366 |
| 140 | 19,359 | 557 | no | 2,767 | 0 | 0 | 0 | 3.6e-08 | 487 |
| 141 | 19,362 | 60 | no | 2,335 | 0 | 0 | 0 | 3.6e-10 | 351 |
| 142 | 19,355 | 124 | no | 3,987 | 0 | 0 | 0 | 2.6e-16 | 258 |
| 143 | 19,346 | 159 | no | 3,996 | 0 | 0 | 0 | 1.4e-11 | 253 |
| 144 | 19,424 | 524 | no | 3,543 | 0 | 0 | 0 | 3.4e-11 | 280 |
| 145 | 19,342 | 80 | no | 3,591 | 0 | 0 | 0 | 3.6e-10 | 312 |
| 146 | 18,860 | 4,938 | no | 2,629 | 0 | 0 | 0 | 2.0e-10 | 714 |
| 147 | 18,891 | 8,923 | no | 2,353 | 0 | 51 | 20 | 2.6e-09 | 616 |
| 148 | 18,766 | 9,827 | no | 2,170 | 0 | 0 | 0 | 6.5e-14 | 363 |
| 149 | 18,811 | 7,550 | no | 2,359 | 0 | 1 | 1 | 4.8e-10 | 487 |
| 150 | 18,805 | 15,597 | no | 2,675 | 0 | 180 | 107 | 1.1e-09 | 523 |
| 151 | 18,776 | 14,871 | no | 2,790 | 0 | 215 | 107 | 3.7e-09 | 262 |
| 153 | 18,822 | 12,400 | no | 2,464 | 0 | 45 | 31 | 7.2e-09 | 567 |
| 155 | 18,834 | 10,894 | no | 2,348 | 0 | 1 | 1 | 6.4e-12 | 652 |
| 156 | 18,800 | 10,038 | no | 2,515 | 0 | 2 | 2 | 1.1e-08 | 464 |
| 157 | 18,846 | 10,246 | no | 1,793 | 0 | 0 | 0 | 3.7e-09 | 642 |
| 158 | 18,882 | 15,293 | no | 1,708 | 0 | 59 | 35 | 2.4e-09 | 702 |
| 159 | 19,090 | 680 | no | 1,688 | 0 | 0 | 0 | 6.4e-16 | 756 |
| 173 | 18,032 | 14,966 | no | 735 | 0 | 118 | 55 | 1.4e-12 | 320 |
| 174 | 18,032 | 14,966 | no | 735 | 0 | 124 | 56 | 1.2e-09 | 272 |
| 175 | 17,720 | 9,854 | no | 1,074 | 0 | 170 | 47 | 2.0e-09 | 247 |
| 176 | 17,720 | 9,854 | no | 1,074 | 0 | 174 | 46 | 8.6e-09 | 312 |
| 177 | 17,906 | 14,810 | no | 1,252 | 0 | 217 | 80 | 2.9e-08 | 264 |
| 179 | 18,717 | 13,105 | no | 3,771 | 0 | 172 | 105 | 2.9e-10 | 396 |
| 236 | 17,780 | 17,780 | yes | 1,477 | 0 | 1,477 | 312 | 2.7e-10 | 177 |
| 245 | 18,936 | 9,764 | no | 2,614 | 0 | 0 | 0 | 2.4e-09 | 631 |
| 246 | 19,228 | 524 | no | 1,877 | 0 | 0 | 0 | 1.8e-10 | 406 |
| 247 | 19,000 | 13,940 | no | 1,729 | 0 | 76 | 40 | 2.0e-09 | 667 |
| 248 | 18,914 | 8,091 | no | 2,515 | 0 | 0 | 0 | 6.6e-10 | 579 |
| 250 | 18,870 | 15,850 | no | 2,812 | 0 | 630 | 246 | 6.5e-09 | 607 |
| 251 | 18,903 | 15,883 | no | 2,687 | 0 | 575 | 218 | 3.2e-08 | 654 |
| 258 | 18,793 | 12,367 | no | 3,996 | 0 | 232 | 96 | 4.2e-12 | 492 |
| 347 | 18,908 | 2,753 | no | 2,416 | 0 | 0 | 0 | 2.5e-07 | 982 |
| 348 | 18,207 | 8,833 | no | 1,300 | 0 | 2 | 2 | 6.7e-09 | 324 |
| 351 | 18,142 | 7,986 | no | 1,502 | 0 | 40 | 23 | 2.4e-09 | 309 |
| 352 | 18,142 | 7,986 | no | 1,502 | 0 | 42 | 25 | 7.4e-09 | 341 |
| 353 | 18,517 | 3,074 | no | 1,502 | 0 | 0 | 0 | 8.6e-10 | 433 |
| 354 | 18,491 | 2,652 | no | 1,674 | 0 | 0 | 0 | 2.2e-09 | 283 |
| 356 | 19,356 | 203 | no | 4,212 | 0 | 0 | 0 | 2.6e-12 | 267 |
| 357 | 19,366 | 752 | no | 3,591 | 0 | 0 | 0 | 3.1e-08 | 483 |
| 358 | 19,381 | 776 | no | 3,097 | 0 | 0 | 0 | 2.9e-08 | 473 |
| 359 | 19,364 | 255 | no | 3,996 | 0 | 0 | 0 | 7.5e-11 | 290 |
| 360 | 18,768 | 15,849 | no | 2,620 | 0 | 288 | 146 | 6.0e-13 | 388 |
| 361 | 18,770 | 14,580 | no | 2,359 | 0 | 166 | 89 | 2.2e-09 | 278 |
| 362 | 18,813 | 6,825 | no | 2,917 | 0 | 0 | 0 | 3.5e-09 | 537 |
| 364 | 18,778 | 14,878 | no | 3,021 | 0 | 177 | 97 | 1.7e-09 | 437 |
| 365 | 18,794 | 8,177 | no | 2,387 | 0 | 0 | 0 | 9.0e-10 | 549 |
| 366 | 18,784 | 12,632 | no | 3,381 | 0 | 78 | 47 | 3.5e-10 | 465 |
| 367 | 18,771 | 16,159 | no | 3,609 | 0 | 523 | 261 | 3.9e-09 | 425 |
| 369 | 18,819 | 12,077 | no | 2,499 | 0 | 19 | 15 | 4.8e-09 | 647 |
| 370 | 18,833 | 14,885 | no | 2,590 | 0 | 83 | 50 | 1.7e-09 | 433 |
| 371 | 18,606 | 4,232 | no | 2,450 | 0 | 0 | 0 | 1.6e-09 | 399 |
| 372 | 18,564 | 4,234 | no | 1,917 | 0 | 0 | 0 | 1.2e-08 | 402 |
| 375 | 17,756 | 10,106 | no | 1,099 | 0 | 173 | 46 | 4.2e-09 | 279 |
| 376 | 17,756 | 10,106 | no | 1,099 | 0 | 179 | 48 | 2.3e-08 | 300 |
| 383 | 18,064 | 18,064 | yes | 2,439 | 0 | 2,439 | 583 | 3.5e-12 | 168 |
| 387 | 18,503 | 12,795 | no | 2,353 | 0 | 270 | 115 | 2.7e-09 | 333 |
| 388 | 18,546 | 10,142 | no | 2,659 | 0 | 0 | 0 | 6.6e-09 | 325 |
| 389 | 18,535 | 16,855 | no | 1,915 | 0 | 834 | 225 | 5.8e-10 | 272 |
| 390 | 17,596 | 7,529 | no | 923 | 0 | 0 | 0 | 9.4e-09 | 583 |
| 391 | 17,548 | 17,548 | yes | 735 | 0 | 735 | 179 | 9.2e-12 | 335 |
| 392 | 17,458 | 17,458 | yes | 1,252 | 0 | 1,252 | 265 | 1.4e-11 | 94 |
| 393 | 17,548 | 17,548 | yes | 735 | 0 | 735 | 187 | 3.0e-11 | 219 |
| 406 | 18,408 | 12,738 | no | 1,917 | 0 | 132 | 67 | 1.2e-08 | 301 |
| 407 | 18,496 | 8,568 | no | 1,703 | 0 | 47 | 32 | 5.4e-10 | 390 |
| 408 | 18,711 | 3,064 | no | 1,674 | 0 | 0 | 0 | 1.2e-09 | 431 |
| 409 | 18,093 | 3,438 | no | 1,046 | 0 | 0 | 0 | 1.2e-09 | 250 |
| 410 | 19,417 | 43 | no | 3,771 | 0 | 0 | 0 | 2.2e-13 | 285 |
| 411 | 19,468 | 239 | no | 3,591 | 0 | 0 | 0 | 1.5e-10 | 402 |
| 412 | 19,475 | 329 | no | 3,427 | 0 | 0 | 0 | 1.1e-16 | 467 |
| 414 | 18,856 | 10,031 | no | 2,509 | 0 | 4 | 4 | 6.3e-08 | 934 |
| 415 | 18,904 | 15,884 | no | 2,051 | 0 | 563 | 211 | 3.6e-09 | 605 |
| 421 | 18,974 | 13,058 | no | 2,187 | 0 | 28 | 19 | 7.9e-09 | 675 |
| 422 | 18,901 | 15,985 | no | 3,516 | 0 | 567 | 271 | 5.2e-09 | 587 |
| 423 | 18,911 | 9,083 | no | 3,069 | 0 | 9 | 7 | 1.0e-09 | 776 |
| 426 | 18,905 | 237 | no | 2,893 | 0 | 0 | 0 | 1.5e-16 | 773 |
| 431 | 18,906 | 10,351 | no | 3,381 | 0 | 0 | 0 | 5.9e-09 | 501 |
| 432 | 19,134 | 126 | no | 2,779 | 0 | 0 | 0 | 1.0e-17 | 267 |
| 433 | 18,909 | 11,398 | no | 2,191 | 0 | 0 | 0 | 1.1e-08 | 907 |
| 434 | 19,158 | 270 | no | 2,608 | 0 | 0 | 0 | 3.0e-20 | 329 |
| 435 | 19,252 | 702 | no | 2,501 | 0 | 0 | 0 | 3.0e-10 | 391 |
| 442 | 18,213 | 3,989 | no | 1,774 | 0 | 0 | 0 | 1.7e-09 | 301 |
| 443 | 18,256 | 3,838 | no | 1,425 | 0 | 0 | 0 | 4.5e-09 | 266 |
| 453 | 18,757 | 11,319 | no | 3,771 | 0 | 84 | 55 | 5.7e-12 | 754 |
| 462 | 19,163 | 1,266 | no | 3,987 | 0 | 0 | 0 | 1.4e-09 | 460 |
| 463 | 19,091 | 724 | no | 3,771 | 0 | 0 | 0 | 6.8e-12 | 927 |
| 465 | 18,845 | 15,825 | no | 3,939 | 0 | 770 | 336 | 1.5e-08 | 616 |
| 482 | 18,432 | 12,790 | no | 2,509 | 0 | 137 | 72 | 3.8e-07 | 600 |
| 484 | 18,651 | 14,409 | no | 2,043 | 0 | 264 | 114 | 5.7e-09 | 367 |
| 485 | 18,506 | 13,999 | no | 2,767 | 0 | 173 | 93 | 3.9e-09 | 466 |
| 491 | 17,986 | 17,986 | yes | 870 | 0 | 870 | 222 | 7.0e-10 | 234 |
| 508 | 18,553 | 15,533 | no | 2,915 | 0 | 616 | 248 | 2.4e-08 | 434 |
| 528 | 18,495 | 12,069 | no | 3,051 | 0 | 232 | 96 | 4.3e-10 | 321 |
| 556 | 18,930 | 121 | no | 3,366 | 0 | 0 | 0 | 5.0e-16 | 543 |
| 557 | 18,993 | 187 | no | 3,035 | 0 | 0 | 0 | 1.3e-09 | 496 |
| 560 | 18,507 | 7,764 | no | 2,990 | 0 | 0 | 0 | 7.8e-08 | 619 |
| 561 | 18,637 | 9,380 | no | 3,591 | 0 | 0 | 0 | 7.5e-09 | 463 |
| 574 | 18,300 | 3,036 | no | 1,424 | 0 | 0 | 0 | 7.8e-09 | 362 |
| 575 | 19,475 | 260 | no | 4,212 | 0 | 0 | 0 | 4.4e-11 | 384 |
| 576 | 19,467 | 204 | no | 4,212 | 0 | 0 | 0 | 3.4e-13 | 356 |
| 577 | 18,911 | 11,993 | no | 3,543 | 0 | 47 | 40 | 1.1e-08 | 705 |
| 579 | 18,949 | 5,916 | no | 3,381 | 0 | 0 | 0 | 3.7e-09 | 698 |
| 580 | 18,916 | 8,900 | no | 2,916 | 0 | 1 | 1 | 1.2e-10 | 1010 |
| 581 | 18,876 | 7,810 | no | 4,212 | 0 | 3 | 3 | 2.7e-08 | 659 |
| 582 | 18,915 | 11,394 | no | 2,916 | 0 | 0 | 0 | 3.7e-12 | 643 |
| 591 | 18,658 | 8,622 | no | 3,771 | 0 | 0 | 0 | 5.5e-09 | 467 |
| 592 | 18,542 | 15,522 | no | 2,439 | 0 | 559 | 220 | 7.2e-09 | 308 |
| 599 | 19,005 | 10,619 | no | 3,195 | 0 | 3 | 3 | 7.8e-09 | 773 |
| 606 | 18,536 | 9,044 | no | 3,366 | 0 | 91 | 42 | 4.4e-09 | 462 |
| 610 | 18,653 | 12,305 | no | 3,996 | 0 | 46 | 35 | 1.3e-09 | 446 |
| 611 | 18,512 | 7,389 | no | 3,035 | 0 | 0 | 0 | 1.2e-08 | 475 |
| 623 | 18,997 | 11,263 | no | 4,212 | 0 | 27 | 24 | 2.4e-10 | 576 |
| 624 | 19,014 | 11,488 | no | 4,212 | 0 | 67 | 51 | 5.8e-09 | 780 |
| 633 | 18,478 | 17,614 | no | 4,212 | 0 | 1,406 | 589 | 2.7e-09 | 261 |

### `other`: cross-check for 13 of the 148

**All 13 agree** (the two answers split the non-extending colourings
exactly: nothing in both, nothing in neither); 323–1120 s each,
largest slack 1.9e-08; four of them are recorded as answered by the
first attempt, and for the nine of 15 December the attempt was not recorded.

| Configuration | Non-extending | In Z (`zero`) | Outside Z (`other`) | In both | In neither | Agree | Slack | Seconds |
|---|---|---|---|---|---|---|---|---|
| 22 | 18,702 | 18,432 | 270 | 0 | 0 | yes | 2.7e-15 | 862 |
| 109 | 17,929 | 17,929 | 0 | 0 | 0 | yes | 2.9e-17 | 388 |
| 151 | 18,776 | 14,871 | 3,905 | 0 | 0 | yes | 2.7e-09 | 972 |
| 173 | 18,032 | 14,966 | 3,066 | 0 | 0 | yes | 3.2e-10 | 696 |
| 174 | 18,032 | 14,966 | 3,066 | 0 | 0 | yes | 2.3e-10 | 700 |
| 177 | 17,906 | 14,810 | 3,096 | 0 | 0 | yes | 6.6e-10 | 646 |
| 236 | 17,780 | 17,780 | 0 | 0 | 0 | yes | 1.1e-15 | 393 |
| 369 | 18,819 | 12,077 | 6,742 | 0 | 0 | yes | 3.9e-09 | 864 |
| 391 | 17,548 | 17,548 | 0 | 0 | 0 | yes | 4.6e-16 | 428 |
| 392 | 17,458 | 17,458 | 0 | 0 | 0 | yes | 1.1e-16 | 323 |
| 393 | 17,548 | 17,548 | 0 | 0 | 0 | yes | 8.2e-17 | 604 |
| 433 | 18,909 | 11,398 | 7,511 | 0 | 0 | yes | 1.9e-08 | 1120 |
| 491 | 17,986 | 17,986 | 0 | 0 | 0 | yes | 2.0e-14 | 476 |

How the 13 were chosen, because it limits what they show:

- Nine (109, 173, 174, 177, 236, 391, 392, 393, 491) on 15 December, from the
  17 smallest configurations, and after two programmes had been killed (390
  after 31.5 minutes, 175 after 30.5 minutes) the remaining time went to the
  ones expected to be quick.
- On 16 December a sample of 13 spread over the whole list (every 11th
  configuration with an answer and no cross-check, in the run order), one
  process each, 3 at a time, stopped from outside after 2,400 s.
  9 of the 13 were stopped at that limit without an answer:

| Stopped at 2,400 s | Non-extending | In Z (`zero`) | Outside Z according to `zero` | Safe merges with certificate |
|---|---|---|---|---|
| 406 | 18,408 | 12,738 | 5,670 | 132 |
| 375 | 17,756 | 10,106 | 7,650 | 173 |
| 560 | 18,507 | 7,764 | 10,743 | 0 |
| 133 | 18,625 | 3,085 | 15,540 | 0 |
| 146 | 18,860 | 4,938 | 13,922 | 0 |
| 62 | 18,982 | 4,301 | 14,681 | 0 |
| 246 | 19,228 | 524 | 18,704 | 0 |
| 141 | 19,362 | 60 | 19,302 | 0 |
| 412 | 19,475 | 329 | 19,146 | 0 |

  These are not verdicts; the cross-check for them is simply missing.

So 6 of the 13 cross-checked configurations are ones that need no
reducer, 7 have a partial Z, and the configurations for which `zero`
says "no merge has a certificate" are covered by 1 of them
(433). **135 of the 148 answers have no second
opinion.**

## How far to trust the verdicts

- Z is read off an interior-point answer as "t > 0.5", accepted only if every
  t is within 1e-6 of 0 or 1. For the exact programme t is 0 or 1 in every
  optimal solution (see the timing section), so a clean 0/1 answer is what a
  correct solve looks like. But the slack measures only the distance from 0/1.
  It does not measure how well the answer satisfies the equations B^T y = 0,
  and that residual is neither computed nor stored. A colouring outside Z that
  can only be separated by a vector with very large entries could in principle
  come out as t ≈ 1. The reviewer who raised this could not produce such a
  case; the code has no guard against it.
- The only guard is the cross-check, and it covers 13 of 148
  configurations.
- The 27 configurations without an answer are evidence that such numerically
  hard cases exist at ring 12: on 413 the capped programme (below) converged
  with a cap of 10,000 with multipliers at the cap, and reached a higher
  objective, without converging, with a cap of 1,000,000, which suggests that
  some colourings need very large multipliers.

## What was not done

- 27 of the 175 ring-12 configurations have no Z.
- 135 of the 148 that have one have no cross-check.
- Ring sizes 13 and 14 (331 configurations): nothing. Step 3 of the brief (an
  estimate from one ring-13 configuration) was not attempted because ring 12
  did not complete comfortably.
- `sizes` (smallest real certificate per merge) at ring 12; the `search` for
  integer certificates at ring 12.
- Ring 11 was not rerun with the new no-crossover path (it still takes the old
  path; the threshold is 10,000 colourings).
- No push and no pull request, as agreed; the work is delivered as a patch.

## Failures and dead ends

- **The `assert` in `forced_zero`** cost several hours of worker time in
  the second stretch (aborted batches, idle workers) before it was noticed.
  Fixed (change 5).
- **Subset runs overwrote the result files** (change 7). During the run the
  committed 17-row csv was reduced to one row more than once; the final files
  were rebuilt from the cache by the run without a list.
- **Five experiments on configuration 413** (one of the 27), each one process
  with the solver's log on, none giving an accepted answer:

  | Programme | Outcome |
  |---|---|
  | `forced_zero`, interior point, no crossover (as in the run) | "no progress" after 35 iterations, 485 s; objective −7,359, primal residual 2e-3 |
  | the same with presolve off | "no progress" after 33 iterations, 1,579 s |
  | `outside_zero`, interior point, no crossover | "no progress" after 27 iterations, 997 s |
  | `forced_zero` with the unbounded variables capped at 10,000 | **"optimal"** after 34 iterations, 492 s; 9,305 of 18,848 colourings have t > 0.5, but the largest distance from 0/1 is 0.019, so it is not a 0/1 answer and is not accepted |
  | the same capped at 1,000,000 | "no progress" after 34 iterations, 518 s; objective −9,685 when it stopped |

  A cap can only make Z smaller (every certificate found under a cap is a
  certificate). The objective is 9,305.0 at the optimum with cap 10,000 and
  had reached about 9,684.8 (primal residual 5e-8, not converged) with cap
  1,000,000, and the largest multiplier under the first cap equals the cap.
  As a floating-point observation on this one configuration, that says some
  colourings of 413 need multipliers above 10,000.
- **Crossover at ring 12**: multiplied the time by 1.9 (`outside_zero`) and 6
  (`forced_zero`) and ended "imprecise" in `outside_zero` (timing table).
  Dropped for large rings.
- **`outside_zero` is slow or fails where the set outside Z is large**: 390
  and 175 killed by hand after 30 minutes on 15 December, 9 of 13
  stopped at 2,400 s on 16 December (table above). The four that finished in
  the sample took 14–19 minutes.
- **HiGHS's other interior-point solver ("hipo")**: its name appears in the
  library bundled with scipy. A test that forced `solver="hipo"` through a
  patched private scipy function, on ring-11 configuration 16, produced no
  output in 10 minutes (the committed ring-11 time for that programme is 79 s)
  and was killed. The output was being filtered, so it is **not known** whether
  the solver ran, hung or was rejected. Not pursued.
- `/usr/bin/time` does not exist on this machine; peak memory was read with
  `resource.getrusage` instead.

## Estimates (not measurements of a full run)

- Ring 12, `zero`, on a machine like this one with 4 workers: about 5 hours
  for the configurations that answer (measured: 19.0 hours of solving
  for 148), plus about 10 minutes for each that does not if only the
  first attempt is made.
- Ring 12, `other`: 5–19 minutes where it answers; in the spread-out sample it
  answered for 4 of 13 within 40 minutes. No honest total can be given.
- Ring 13: B has 66,430 × 11,298 entries, three times as many rows and 2.7
  times as many columns as at ring 12; B alone is 750 MB as int8. Not built,
  not timed. From ring 11 to ring 12 the `forced_zero` time went from about
  12 s on average (committed csv, crossover included) to about 7 minutes
  without crossover, and 27 of 175 programmes stopped answering. Nothing here
  supports a ring-13 time better than "hours per programme with this solver".
  Not started.

## Suggestions for whoever continues

- `python -m src.stage3_merge_survey zero 12 0 W` (no list) resumes from
  `.cache/forced_zero_r12/` if that folder is kept; it is not in the
  repository, so on a fresh machine everything is recomputed (and the 27
  failures are attempted in full, up to four attempts of 1,800 s each: give
  those a separate run).
- For the 27: on 413 the programme capped at 10,000 converged (capped at
  1,000,000 it did not), so a pair of capped programmes
  (Z from below by `forced_zero` with a cap, the outside from below by
  `outside_zero` with a box, which the code already has as a fallback) could
  settle a configuration whenever the two sets together cover every
  non-extending colouring. On 413 with a cap of 10,000 the answer was not 0/1,
  so this needs at least a rule for the colourings in between. Untested.
- Things not tried: a looser `ipm_optimality_tolerance`; a solver with a
  direct (Cholesky) interior-point method; exact rational checking of a
  certificate for single colourings.
- Compute and store the equation residual with each Z, and run `other` on
  more of the 135 unchecked answers, before building on the "no
  merge has a certificate" verdicts.
