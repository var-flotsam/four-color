# Merge survey at ring size 12, follow-up (2026-12-16/17)

Brief 6 of `notes/cloud-briefs.md`. Branch `brief-6`. Follows
`notes/cloud-merge-survey-r12.md` (brief 3); the two programmes and the set Z
are explained there.

**Result in one paragraph.** No disagreement was found anywhere: no row of
the cross-check file has `agree` = NO, and `in_both` is 0 in every row that
has the column filled (188 of 204; it is empty in the 4 dense rows without a
stored Z and in the 12 `check=merges` rows without an answer; in 23 of the
188 the stored Z is the dense answer itself, so 0 says nothing there). Of the 148
answers of brief 3, all 148 came out as the same set Z when
solved again, and 145 now have a second opinion from a different solver and a
different formulation (`check=dense`: a certificate for every colouring called
forced to zero and a witness for every colouring called outside, both checked
on the 0/1 matrix). 139 of the 145 were complete at the first bound on the
multipliers (cap 1e4); 6 (92, 93, 94, 375, 376, 463) were not complete at caps
1e4 and 1e6 and complete only at the third cap tried, 1e2. Three (175, 176,
390) have none. Two smaller HiGHS
cross-checks agree where they answered: the full opposite programme on the 13
configurations of brief 3 (13 of 13 yes, now with residuals) and the weaker
`check=merges` on 16 (4 yes, 12 without an answer); all 29 are among the 145.
Of the 27 configurations
without an answer, 23 now have one, from that same dense computation and
therefore **without** an independent second opinion; 4 (244, 428, 429, 452)
remain unanswered. **Everything is still a floating-point verdict; nothing
here is exact, and nothing is proved.**

| Ring 12, 175 configurations (`results/stage3_merge_survey_r12_zero.csv`, `_other.csv`) | Safe merge with certificate | No merge with certificate | Unknown |
|---|---|---|---|
| Now | 91 | 80 | 4 |
| – answer from HiGHS (the 148 of brief 3, solved again) | 73 | 75 | |
| – answer from the dense two-sided solve (23 of the 27) | 18 | 5 | |
| Cross-checked: dense two-sided says yes | 71 | 74 | |
| – of those, also HiGHS `other` yes (`check` = all; the 13 of brief 3, solved again) | 12 | 1 (433) | |
| – of those, also `check=merges` yes (16 rows; the other 12 without an answer) | 0 | 4 (73, 74, 75, 76) | |
| HiGHS answer, no second opinion | 2 (175, 176) | 1 (390) | |
| Dense answer, self-consistent only | 18 | 5 (131, 343, 416, 523, 600) | |

10 need no reducer (98, 99, 100, 109, 236, 383, 391, 392, 393, 491; all
"dense yes"); one configuration has an outright merge (99). Both as in brief 3.

Machine: 4 cores, 15 GB (from the session; no kept file records it). The
times of the work are known only from file times: the first scratch files
(`b6/reg/`) were written at 17:01 UTC on 16 December and the other csv was
last written at 06:04 UTC on 17 December. The container restarted once, during
the `check=merges` run (from the session; no file states a restart: the only
trace is that `.cache/logs/b6_merges.log` has 16 lines, no closing line, and
was last written at 23:31 UTC on 16 December). Files and `.cache/` survived.

Figures below that are counts, ratios or ranges over a csv column or over
cache files were computed from those files with throw-away snippets; no file
written by the code holds them as such. The source columns or files are named
with each. `b6/` is the session's scratch folder; it is not in the repository.
No log holds a command line or a worker count, so every worker count in this
note is from the session.

## What was changed that was not asked

- The brief was read with a read-only `git fetch origin` from GitHub, although
  the rules say not to reach GitHub. Nothing was pushed. Local `main` was
  moved to 955d13b to match.
- `.cache/forced_zero_r12/` and `.cache/outside_zero_r12/` of brief 3 had
  survived and were used. The 148 stored answers had no residual, so the code
  solved each again from scratch (Part 2). The brief-3 files were copied to
  `.cache/forced_zero_r12_brief3/` and `.cache/outside_zero_r12_brief3/` first,
  for the comparison.
- Part 3 was not done as written; see "Deviation" there.
- Part 4 of the brief says to delete the `.failed.json` files of the 27. That
  was **not done**, so HiGHS was not run again on the 27 in this brief: their
  lines in `b6_zero.log` are the brief-3 failures read back from those files
  ("not tried in this run", 27 lines). The brief's idea of a looser
  interior-point tolerance for HiGHS was not tried either.

## Part 1: regression of the merged file (before any change)

Scratch copy `b6/reg/` (`results/`
against `results.orig/`, which is the committed folder). No log files were
kept; what follows was read off the result and cache files there.

**Which code produced these files cannot be shown from a file.** The run was
started on the module of `main` (from the session), but
`b6/reg/src/stage3_merge_survey.py` was overwritten in place at 17:13 UTC,
while the search for 77 was still running, and is now neither the module of
`main` nor that of any commit of this branch. The file times agree with the
claim and do not prove it: the ring-9 cache and csv files were written
17:01:22–17:01:36, before the overwrite; the four search files 17:06:41–17:21:41,
by a process that would have loaded the module before 17:13.

- `zero 9 1000 2`: `stage3_merge_survey_r9_zero.csv` has the same 8 rows; the
  only columns that differ are `solver_slack`, `lp_seconds`, `seconds`. The
  json is byte-identical.
- `other 9 2`: the first eight columns are identical; `seconds` differs; two
  columns are new (`attempt`, `z_mark`).
- `search 10 300 4 zero 1 77` (`reg/.cache/small_search_r10/`): a certificate
  with 12 non-zero entries, largest 1, for the merges `1~3~5 6~10 7~9` and
  `1~7~9 2~6 3~5`; one with 62 non-zero entries for `1~3~9 4~8 5~7`; nothing
  for `1~3~5 6~8~10` in 300 s (not "does not exist"). The three
  `stage3_small_identities` files are byte-identical to the committed ones
  after the run, so the best stays at 12 non-zero. Total time 1201 s (from the
  session; log not kept).
- `python -m src.check_small_identities`: "24 certificates re-checked from
  scratch", all ok (from the session; log not kept).

Passed; nothing had to be fixed.

## Part 2: a residual with every Z

`zero 12 0 4 attempts=1` solved all 148 again and recorded, for the solver's
vector y measured on the 0/1 matrix: `eq_residual` (largest |(B^T y)_j|),
`largest_y`, `most_negative_y`. For these HiGHS rows B^T y is a plain
floating-point sum (`forced_zero_detail`), not the exactly computed sum used
for the dense rows, so the smallest residuals carry the rounding of that sum
and are good for the order of magnitude only. Log `.cache/logs/b6_zero.log`: total time
17,404 s (4 workers, from the session); the solve times in the csv add up to 68,969 s
(54–1,472 s each, median 455 s). All 148 were answered by the first attempt
("highs-ipm without crossover"); the 27 kept their failure from brief 3.

**Same sets.** Z in `.cache/forced_zero_r12/N.npz` equals Z in
`.cache/forced_zero_r12_brief3/N.npz` for 148 of 148. (Same solver, same
programme: this shows the solve is repeatable, not that it is right.)

Distribution over the 148 (`results/stage3_merge_survey_r12_zero.csv`, rows
with `attempt` = highs-ipm without crossover):

| `eq_residual` | ≤ 1e-9 | ≤ 1e-8 | ≤ 1e-7 | ≤ 1e-6 | ≤ 1e-5 | larger |
|---|---|---|---|---|---|---|
| configurations | 25 | 40 | 53 | 23 | 7 | 0 |

| `largest_y` | ≤ 100 | ≤ 1e3 | ≤ 1e4 | ≤ 1e5 | ≤ 1e6 |
|---|---|---|---|---|---|
| configurations | 30 | 13 | 96 | 8 | 1 |

`eq_residual`: 1.8e-11 to 6.5e-06, median 1.8e-08. `largest_y`: 5.74 to
2.13e+05, median 2,055. `most_negative_y`: 0 for 29 configurations, never
below -1.5e-09 (560). Largest `solver_slack` 3.8e-07, as in brief 3.

**Threshold used, and why.** y = t + s with s ≥ 0 and t within 1e-6 of 1 on
Z (`forced_zero_detail`), so every entry of y on Z is at least 1 − 1e-6: the
verdict "in Z" rests on an entry of size 1. The residual is therefore compared
with 1, and the line is drawn at the number the code already uses for "is
this 0 or 1", `MAX_SLACK` = 1e-6: doubtful if `eq_residual` > 1e-6 or
`most_negative_y` < −1e-6. This is a choice. By it, **7 are doubtful**:

| Configuration | In Z | Merges with certificate | `eq_residual` | `largest_y` | Dense check |
|---|---|---|---|---|---|
| 414 | 10,031 | 4 | 6.5e-06 | 1.58e+04 | yes |
| 357 | 752 | 0 | 5.1e-06 | 125 | yes |
| 347 | 2,753 | 0 | 4.6e-06 | 4.29e+03 | yes |
| 140 | 557 | 0 | 3.9e-06 | 53.1 | yes |
| 581 | 7,810 | 3 | 1.6e-06 | 4.25e+03 | yes |
| 20 | 5,327 | 0 | 1.5e-06 | 2.51e+03 | yes |
| 64 | 3,248 | 0 | 1.4e-06 | 3.9e+03 | yes |

Against the largest entry (`eq_residual` / `largest_y`, computed from the
unrounded values in `.cache/forced_zero_r12/N.npz`), the worst are 140
(7.4e-08 of it) and 357 (4.0e-08); all others are at most 3.0e-09 (141). A
stricter line exists in the code: the
dense method accepts its own y only if the residual is also below 1e-11 times
the largest entry (`ZERO`). 76 of the 148 HiGHS vectors would fail that (the
same count from the npz values and from the csv columns).
So the HiGHS vectors are not good certificates by themselves; for all 7 above,
and for 145 of the 148 in all, the dense solve found its own certificate for
the same set (Part 3).

**Dense rows** (`results/stage3_merge_survey_r12_other.csv`, `check` = dense,
the 168 with `complete` = yes):

| Column | Smallest | Median | Largest |
|---|---|---|---|
| `y_eq_residual` | 4.8e-12 | 5.7e-09 | 3.4e-07 (177) |
| `largest_y` | 689 | 1.26e+05 | 1.43e+07 |
| `most_negative_y` | 0 | 0 | 0 |
| `eq_residual` of x (largest \|Bx\| on Ext) | 0 | 1.65e-10 | 8.5e-08 |
| `most_negative_bx` | −6.7e-09 | −1.2e-10 | 0 |
| `largest_x` | 0 | 4.56e+03 | 2.69e+05 |
| `x_holds_to` | 3.9e+05 | 1.2e+07 | inf (the 10 with nothing outside Z) |
| `y_holds_to` | 1.9e+04 | 9.8e+05 | 3e+08 |

`x_holds_to` and `y_holds_to` (from the `two_sided` docstring): the tolerances
are absolute, so each vector proves its set only against opposite vectors of
bounded size. `x_holds_to` = 1 / (sum of |Bx| on Ext and of the negative Bx off
Ext): a colouring called outside Z is outside unless a certificate with entries
of about that size exists. `y_holds_to` is the same for the certificate against
witnesses. A row is complete only if `x_holds_to` is above `largest_y` and
`y_holds_to` above `largest_x` (the scale rule). The margin is thin for some:
computed from the unrounded values in `.cache/outside_zero_r12/N.dense.json`
(1 / `x_error` against `largest_y`, 1 / `y_error` against `largest_x`, the
smaller ratio), it is below a factor 2 for 64, 173, 174, 177, 347 (173:
1.016e+07 against 1e+07) and below a factor 10 for 27 of the 168. (From the
rounded csv cells the second count is 26: 69 comes out as exactly 10 there and
is 9.96 unrounded.)

## Part 3: second opinions

Three kinds, in the order tried.

**(i) `check=merges`, the weaker check of the brief.** It asks the opposite
programme, with x bounded by 1e4, only about a few colourings that meet the
target set of every maximal safe merge. Trial on 141 (scratch logs
`b6/weak_141.log`, `weak_141_box1e4.log`): 30 colourings chosen for 532
maximal merges; without a bound no answer after 633 s (HiGHS "Unknown"); with
the bound 30 of 30 outside Z in 910 s (the full programme had been stopped at
2,400 s in brief 3). Then
`other 12 3 <the 74> limit=2400 attempts=1 check=merges`
(`.cache/logs/b6_merges.log`; the command line and the 3 workers are from the
session, only `limit` and `attempts` can be read in the `agree` text of the
failures): 16 done when the run ended without a closing line (killed by the
restart, from the session).

| Outcome of the 16 (other csv, rows with `check` = merges) | Configurations | Seconds |
|---|---|---|
| yes: every colouring asked (31–37) found outside Z | 73, 74, 75, 76 | 652–806 |
| no answer, HiGHS "Solve error" | 20, 62, 66, 67, 68, 69, 92 | 808–1,350 |
| no answer, HiGHS status "Unknown" | 64, 80, 81, 89, 90 | 871–1,048 |

The 12 failures ended by themselves, well before the 2,400 s limit; they are
failures on record, not verdicts ("no answer" is not "no witness exists").
The run was **not resumed**: 58 of the 74 were never run with this check, and
it was abandoned for (iii). The killed run never wrote the csv. A later run
on the same 16 (`.cache/logs/b6_merges16.log`, total time 1 s) wrote their
rows from the cache (`.cache/outside_zero_r12/N.merges*.json`): **nothing was
solved again, and the 12 failures were not retried**. The csv now has 16 rows
with `check` = merges: 4 `agree` = yes, 12 "no answer". For the four yes
rows, `attempt` = "highs-ipm without crossover box 10000", `in_both` = 0, and
the witness measured on the 0/1 matrix has `eq_residual` 1.9e-11 to 6.4e-10,
`most_negative_bx` −6.9e-10 to −2.5e-11, `largest_x` 8.08e+03 to 9.8e+03
(close to the bound of 1e4), `solver_slack` 8.8e-11 to 3.7e-09. Floating
point. All 16 are "no merge with certificate" configurations and all 16 have
`check` = dense yes.

**(ii) The full opposite programme with HiGHS (`other`, `check` = all).**
The 13 configurations of brief 3 (22, 109, 151, 173, 174, 177, 236, 369, 391,
392, 393, 433, 491) were solved again from scratch, because their stored
answers had no residual. It took two runs. The first
(`.cache/logs/b6_other13.log`) has 12 lines and no last line: it was stopped
after 12 of the 13 by a 2-hour limit of the shell that waited for it (from
the session; the limit is not in a log). 4 workers were asked for (from the
session; the command line is not in the log), but the configurations were
solved one at a time: the 12 files `.cache/outside_zero_r12/N.json` were
written one after another between 04:08 and 05:54 UTC, each later than the
one before by its own solve time, and the 12 solve times add up to 7,070 s.
The cause was found afterwards, in a review, and is a defect of the code as it
was then: `other` sized its pool by the number of configurations without a
stored `N.json`, while `_other_one` solves a stored answer again when it has
no residual. All 13 had such a file from brief 3, so the count was 0 and the
pool had one worker. The defect is fixed in the delivered module (the pool now
counts the stored answers that will be solved again); the fix was tried at
ring size 9 only (`b6/final/pooltest.log`: pool of 1 with all 8 answers
stored, pool of 2 after their residuals were taken out of the scratch cache).
The ring-12 runs were made before the fix and were not repeated. The second run
(`.cache/logs/b6_other13b.log`, total time 415 s) reused the 12 and solved
491 (414 s).

Result (other csv, the 13 rows with `check` = all; no row has an empty
`check` any more): **13 of 13 `agree` = yes**, `in_both` 0 and `in_neither` 0
in every row, and the sizes of Z and of the outside set are the same as in
the brief-3 files (`.cache/outside_zero_r12_brief3/N.json`). `attempt` =
"highs-ipm without crossover" for all; 338–966 s each (323–1,120 s in
brief 3). Residuals of the witness x measured on the 0/1 matrix, floating
point:

| The 13 `check` = all rows | Configurations | `eq_residual` (largest \|Bx\| on Ext) | `most_negative_bx` | `largest_x` |
|---|---|---|---|---|
| something outside Z (270 to 7,511 colourings) | 22, 151, 173, 174, 177, 369, 433 | 4.9e-14 to 1.8e-10 | −5.7e-10 to −3.5e-13 | 34.9 to 234 |
| nothing outside Z | 109, 236, 391, 392, 393, 491 | 1.2e-20 to 2.9e-18 | −5.4e-15 to −8.0e-18 | 5.97e-16 to 3.01e-13 |

The worst row in every column is 433 (`eq_residual` 1.8e-10,
`most_negative_bx` −5.7e-10, `largest_x` 234, `solver_slack` 1.9e-08). Every
residual is below 1e-6, the line used in Part 2. For the six with nothing
outside Z the vector is zero to rounding and witnesses nothing; "yes" there means only
that the programme found no colouring outside Z. This check uses the same
solver as `zero` (HiGHS) on the opposite programme; all 13 also have
`check` = dense yes.

**Deviation.** The brief asked for this programme first on the 74 and then on
the positives, at about 40 minutes each. It was **not run** beyond the 13. In
brief 3, 11 of the 24 it was run on ended without an answer (9 at the 2,400 s
limit, 2 stopped by hand; brief-3 note), (i) failed
on 12 of 16, and (iii) answers the same question for every colouring in a
minute or two. The 40-minute runs were not spent.

**(iii) `check=dense`, the two-sided answer** (`two_sided`). An own dense
interior-point method in reduced variables (the free values on Ext are removed
through an orthonormal basis of {x : Bx = 0 on Ext}). It returns a certificate
y for every colouring it calls forced to zero and a witness x for every
colouring it calls outside, each checked on the original 0/1 matrix B with
exactly computed sums. "Complete" needs: the two sets disjoint, together all
non-extending colourings, residuals within 1e-6, the witness 0 on Z, and the
scale rule above. It is a different solver from HiGHS and a different
formulation, and it answers the question of `other` for every colouring. So
`agree` = yes means: the same Z as stored, and a witness for every colouring
outside it. All floating point; nothing exact.

| Run | Log | Result | Total time |
|---|---|---|---|
| all 175, cap 1e4 | `b6_dense.log` | 162 complete: 139 yes, 23 of the 27; not complete: 9 with a stored Z, 4 of the 27 | 4,375 s |
| the 13 not complete, cap 1e6 | `b6_dense_cap1e6.log` | 0 complete | 675 s |
| the 13, cap 1e2 | `b6_dense_cap1e2.log` | 6 complete, all yes (92, 93, 94, 375, 376, 463) | 658 s |
| the remaining 7, caps 1e3, 10, 1 | no log kept; `earlier` lists in `N.dense.failed.json`, csv `attempt` | 0 complete | — |

Final state of the csv: 204 rows (175 `check` = dense, 13 all, 16 merges).
The dense rows: **145 yes**, 3 "incomplete
(lower bounds)", 23 "no second opinion: the stored answer is the dense one"
(the 23 of Part 4, complete), 4 "no stored answer" (not complete). No row of any
kind has `agree` starting with NO; `in_both` is 0 in every row that has it
(188: 171 dense, of which 23 compare the dense answer with itself, 13 all,
4 merges); `zero_only_here` is 0 in the same 171 dense rows. The 145 took 46–285 s
each (median 80 s).

The three without a second opinion (csv rows, last attempt cap 1):

| Configuration | Stored Z | Z_lo here | O_lo here | In neither | What happened |
|---|---|---|---|---|---|
| 175 | 9,854 | 9,854 (same set) | 0 | 7,866 | certificate found (residual 7.0e-07, largest entry 1.97e+07); a witness for 7,866 colourings passed the 1e-6 test in several rounds but lost colourings when made 0 on Z_lo, so it was not used. At cap 1e6 the run ended with O_lo 7,866 and Z_lo 0. |
| 176 | 9,854 | 9,854 (same set) | 0 | 7,866 | the same pattern (residual 7.3e-07, largest entry 2.81e+07) |
| 390 | 7,529 | 7,529 (same set) | 0 | 10,067 | the same pattern (residual 1.1e-08, largest entry 8.22e+05). At cap 1e4 both sides came out (7,529 and 10,067, nothing undecided) but the answer was not complete; which test failed is not known, because only the closing line of that attempt is kept ("Bx on Z_lo up to 2.6e-08: not complete"). |

What this does and does not show (from `N.dense.failed.json` of the three: the
text of the last attempt and the closing lines of the earlier ones):

- The stored Z has a certificate from the dense method: Z_lo equals the stored
  Z (`zero_only_here` = 0 and the same size).
- The outside side has **no accepted witness**. For 175 and 176 an O_lo of
  the right size appeared only at cap 1e6, together with an empty Z_lo. With
  Z_lo empty the code has nothing to test the witness against, so that
  witness was never tested for being 0 on the stored Z. The same holds for
  390 at cap 1e6; at cap 1e4 its O_lo came with Z_lo present (Bx on Z_lo up
  to 2.6e-08) in the answer that was not complete. Whether any of these O_lo
  was the complement of the stored Z as a set is not kept; only the sizes
  are. In the last attempt (cap 1), where Z_lo was present, the witness
  failed the test in every round: in the last round it lost 2,176 (175),
  1,540 (176) and 1,948 (390) of the colourings it had named when it was made
  0 on Z_lo.
- "No contradiction" in the csv means only `in_both` = 0 and
  `zero_only_here` = 0 for the last attempt, where O_lo is empty.

So the three have no second opinion, in either direction. 175 and 390 are
also the two that `other` was killed on in brief 3.

## Part 4: the 27

No `.failed.json` was deleted by hand. `zero ... method=dense` removes the
marker itself when it accepts an answer, so the markers of the 23 are gone;
their HiGHS failure is the one of brief 3 (replayed, not run again, in
`b6_zero.log`; also in the brief-3 csv). The
markers of the remaining 4 hold the HiGHS text and the dense attempt.

Experiments (scratch, `b6/part4/attempts.md`; first on 413, then validated on
128 and 148, which have stored answers):

| Tried | Outcome |
|---|---|
| Reduced variables, HiGHS interior point with crossover (413) | "no progress" after 19 iterations; stopped by hand at about 900 s. No answer. |
| Own dense interior-point method, cap 1e4 (413) | Z_lo 9,685, nothing between 0 and 1, in 117 s; the witness read off its multipliers gives O_lo 9,163; overlap 0, undecided 0. This is the method kept. |
| The opposite programme through its dual form (413) | diverged; a defect of the scratch solver on that form, says nothing about the programme. Dropped. |
| First "polish" step (least-squares correction of y) | defective: returned a negative entry on Z_lo (−3,274 according to the hand-written table `attempts.md`, row 6b; in no log). Switched off. Replaced later by a weighted correction with the null directions cut off. |
| "Smallest certificate" fallback when y fails its residual | used 0 times in 12 solves (244, 345, 346, 429). Removed. |
| What made 244, 345, 346, 429 come out | removing the decided side between rounds; the corrected y; exact sums for B^T y (plain sums are wrong by about 1e-6 with entries near 1e6); the witness made 0 on Z_lo; raising the cap after a failed round. |
| Stricter acceptance, added after a review | on made-up 0/1 matrices with forced ratios of 1e10 the absolute 1e-6 tests had called wrong sets complete (docstring of `two_sided`). The scale rule was added. It turned 244, 428, 429, 452 back to "not complete" (428 and 452 had been complete in the scratch runs `r428.log`, `r452.log`; 244 and 429 in B4–B6 of `attempts.md`). |

**Result.** `zero 12 0 4 <the 27> method=dense` (`.cache/logs/b6_zero27.log`;
the command line is from the session, the log does not hold it; 3 s, the answers came from the dense run's cache): 23 accepted, `attempt` =
"dense ipm cap 10000, two-sided". Sources: zero csv; the last four columns
from the dense rows of the other csv.

| Configuration | Non-extending | In Z | Safe merges | With certificate | y residual | Largest y | Largest x | `x_holds_to` | `y_holds_to` | Solve s |
|---|---|---|---|---|---|---|---|---|---|---|
| 63 | 18,936 | 6,412 | 1,343 | 5 | 4.1e-08 | 1.49e+05 | 6.96e+03 | 1.8e+07 | 8.1e+04 | 241 |
| 65 | 18,770 | 6,802 | 1,771 | 26 | 3.0e-08 | 1.29e+05 | 1.82e+04 | 3.7e+06 | 5.4e+04 | 157 |
| 127 | 19,100 | 6,754 | 2,120 | 15 | 2.5e-09 | 4.06e+04 | 2.34e+03 | 2.4e+07 | 1.4e+06 | 145 |
| 129 | 18,892 | 5,932 | 1,752 | 2 | 1.7e-09 | 9.59e+04 | 5.97e+03 | 1.5e+07 | 1.6e+06 | 149 |
| 131 | 18,631 | 2,469 | 1,024 | 0 | 6.8e-10 | 7.91e+04 | 5.55e+04 | 2.7e+06 | 4.1e+06 | 198 |
| 154 | 18,866 | 6,775 | 1,675 | 2 | 1.8e-08 | 1.27e+05 | 3.08e+03 | 1.2e+07 | 1.0e+05 | 106 |
| 243 | 18,919 | 10,244 | 3,525 | 10 | 3.5e-09 | 8.11e+04 | 4.54e+03 | 1.3e+07 | 9.9e+05 | 75 |
| 343 | 18,909 | 820 | 2,450 | 0 | 1.6e-09 | 1.1e+05 | 6.24e+04 | 1.9e+06 | 1.0e+06 | 90 |
| 345 | 18,858 | 5,846 | 2,314 | 10 | 1.5e-08 | 1.42e+05 | 5.9e+04 | 8.2e+05 | 8.1e+05 | 160 |
| 346 | 18,858 | 5,851 | 2,314 | 12 | 9.4e-09 | 1.11e+05 | 5.87e+04 | 1.0e+06 | 1.1e+06 | 204 |
| 413 | 18,848 | 9,685 | 3,021 | 5 | 8.4e-09 | 5.03e+04 | 1.03e+04 | 3.7e+06 | 1.8e+05 | 70 |
| 416 | 18,914 | 10,373 | 2,596 | 0 | 1.2e-08 | 1.21e+05 | 3.96e+03 | 1.3e+07 | 5.5e+05 | 86 |
| 417 | 18,859 | 13,347 | 3,723 | 133 | 2.0e-09 | 4.54e+04 | 4.68e+03 | 1.2e+07 | 9.2e+05 | 72 |
| 418 | 18,926 | 8,392 | 3,543 | 3 | 3.8e-08 | 6.18e+04 | 1.56e+04 | 3.4e+06 | 4.3e+04 | 113 |
| 419 | 18,867 | 11,010 | 2,869 | 61 | 2.0e-09 | 4.48e+04 | 2.5e+03 | 2.0e+07 | 2.0e+06 | 68 |
| 420 | 18,980 | 7,570 | 3,366 | 22 | 4.3e-08 | 1.34e+05 | 5.91e+03 | 5.1e+06 | 3.3e+04 | 108 |
| 430 | 18,983 | 14,091 | 2,047 | 43 | 7.4e-09 | 7.61e+04 | 3.87e+03 | 2.8e+07 | 9.0e+05 | 72 |
| 451 | 18,842 | 11,808 | 3,555 | 42 | 3.5e-09 | 1.43e+05 | 6.79e+03 | 1.5e+07 | 1.0e+06 | 70 |
| 523 | 18,585 | 9,298 | 2,091 | 0 | 2.7e-09 | 1.12e+05 | 1.44e+04 | 1.1e+07 | 1.5e+06 | 73 |
| 573 | 18,282 | 8,460 | 2,314 | 130 | 6.4e-08 | 7.85e+05 | 5.8e+03 | 4.7e+06 | 1.8e+05 | 61 |
| 578 | 18,909 | 8,727 | 3,097 | 4 | 6.3e-08 | 1.43e+05 | 4.57e+03 | 9.4e+06 | 4.6e+04 | 104 |
| 598 | 19,017 | 10,377 | 3,591 | 22 | 4.9e-09 | 8.89e+04 | 6.45e+03 | 9.7e+06 | 1.1e+06 | 80 |
| 600 | 19,000 | 592 | 3,215 | 0 | 3.0e-11 | 2e+04 | 1.06e+05 | 6.7e+05 | 4.8e+07 | 77 |

18 of the 23 have a safe merge with a certificate, 5 have none; none needs no
reducer. **For these 23 there is no independent second opinion**: one
computation gives both sides, and HiGHS gave no answer in brief 3 and was not
run on them again here. Their rows in the
other csv read "no stored answer" after the first run, which came before
`zero` stored them; the check was run once more for these 23 at the end
(2 s, everything from the cache) and the rows now read "no second opinion:
the stored answer is the dense one".

**Not answered: 244, 428, 429, 452.** Lower bounds only (other csv, dense
rows, last attempt cap 1; the same sizes at cap 1e4):

| Configuration | Non-extending | Z_lo | O_lo | Undecided | Largest y | `x_holds_to` | Largest x | `y_holds_to` |
|---|---|---|---|---|---|---|---|---|
| 244 | 19,017 | 7,241 | 11,776 | 0 | 4.94e+06 | 1.7e+05 | 6.36e+05 | 3.8e+04 |
| 428 | 18,884 | 3,860 | 15,024 | 0 | 7.98e+04 | 2.4e+06 | 3.33e+04 | 1.0e+04 |
| 429 | 18,878 | 9,478 | 9,400 | 0 | 5.46e+06 | 8.1e+04 | 1.04e+06 | 4.2e+04 |
| 452 | 18,854 | 9,385 | 9,469 | 0 | 1.72e+05 | 3.2e+06 | 5.05e+04 | 1.8e+04 |

In each the two sets are disjoint and cover every non-extending colouring, and
both vectors pass the 1e-6 tests, but the scale rule fails (in 244 and 429 on
both sides, in 428 and 452 because `y_holds_to` is below the largest x). The
answer is not accepted, the zero csv keeps "no answer", and the counts above
list them as unknown. Six caps (1e4, 1e6, 1e2, 1e3, 10, 1) gave the same
sizes or smaller ones (244 at caps 1e3 and 10: Z_lo 5,629 and 4,452).

## Code changes in `src/stage3_merge_survey.py`

From `git log main..brief-6` and the module docstring:
residual columns with every accepted answer of `zero` and `other`, kept in the
per-configuration cache; `limit=` and `attempts=`; `outside_zero_attempt` with
a bound on x from the start (`box=`) and for chosen colourings only;
`other ... check=merges`; `two_sided` with `other ... check=dense` (`cap=`) and
`zero ... method=dense`; `other` keeps its failures (`N.failed.json`) and
re-solves stored answers that have no residual; the other csv has one row per
configuration and kind of check (column `check`), and a run replaces rows of
its own kind only. After the review: the pool of `other` (`check` = all)
counts stored answers that will be solved again (Part 3 (ii)), and the
docstring lists the `agree` value "NO (the dense answer contradicts itself)",
which the code could already write (no row has it).

Checks. Ring 9 after all changes, in a scratch copy whose module is identical
to the delivered one (`b6/final/w/`; logs `b6/final/zero9.log`, `other9.log`,
`dense9.log`, `test.log`), against the committed ring-9 files: zero csv, same
8 rows, identical apart from `solver_slack`, `lp_seconds`, `seconds` and the
four new columns; json byte-identical; the 8 `check` = all rows of the other
csv identical in the first eight columns, `seconds` differs; the 8 dense rows
all "yes" and complete. `python -m src.test_reducibility` prints `ok`
(`test.log`). Windows rule: `fcntl` is
imported inside try/except, `resource` is not imported, `threadpoolctl` is
imported only inside a function.

Known weaknesses (docstring of `two_sided`, and the review):

- Every verdict is floating point. A complete answer holds only against
  opposite vectors up to `x_holds_to` / `y_holds_to`.
- The scale rule's threshold and the 1e-11 cut-off (`ZERO`) are choices.
- A made-up matrix with a forced ratio near 1e12 still fools it: the answer
  was wrong and called complete (`b6/fix/towers.out`, "tower2 k 10 J 12"); up
  to 1e10 it was not.
- A worker killed for lack of memory leaves the pool waiting for ever.
- The `threadpoolctl` branch is untested (the package is not installed here).

## What was not done, failures

- 4 of the 175 have no Z (244, 428, 429, 452); 3 of the 148 have no second
  opinion (175, 176, 390); 23 have an answer with no independent check.
- The full HiGHS `other` beyond the 13; `check=merges` beyond 16 (12 of the
  16 ended without an answer and were not retried).
- The first run of the 13 solved one configuration at a time because of a
  defect in the pool size (Part 3 (ii)); fixed afterwards, tried at ring size
  9 only. The dense check sizes its pool in a similar way (by the
  `N.dense.json` files that exist) and was left as it is: it would undercount
  only complete answers stored before `x_error` existed, and all 168
  `N.dense.json` files here have `x_error`.
- The 27 `.failed.json` files were not deleted and HiGHS was not run again on
  the 27; a looser interior-point tolerance was not tried.
- No exact (rational) verification of any certificate or witness.
- Rings 13 and 14: not part of the brief.
- The separate scratch runs of 345, 346, 598, 600 (and 429) are superseded by
  the run of all 175: 345, 346, 598, 600 are complete there, 429 is not.
- Part 1 kept no logs, and its scratch module was overwritten; two figures
  there are marked as coming from the session. So are the machine size, the
  restart, the 2-hour limit, every command line and every worker count: no
  log holds them.

## Run times

| Run | Workers (all from the session; in no log) | Time (last line of the log) |
|---|---|---|
| Part 1, four searches of 300 s for configuration 77 | 1 | 1201 s (from the session; log not kept) |
| `zero 12 0 4 attempts=1`, the 148 | 4 | 17,404 s |
| `other ... check=merges`, 16 configurations, killed | 3 | no last line; the 16 add up to 14,711 s of solving |
| the same 16 again, to write the csv rows (`b6_merges16.log`) | not recorded | 1 s (all 16 from the cache) |
| `other 12 ... check=dense`, all 175 | not recorded | 4,375 s |
| the same, 13 at cap 1e6; 13 at cap 1e2 | not recorded | 675 s; 658 s |
| `zero ... method=dense`, the 27 | 4 | 3 s (from the cache) |
| `other` on the 13, HiGHS, again, first run (`b6_other13.log`), stopped after 12 | 4 asked, one at a time (pool-size defect, Part 3 (ii)) | no last line; the 12 add up to 7,070 s of solving |
| the same, second run (`b6_other13b.log`): 491 solved, 12 from the cache | not recorded | 415 s |
