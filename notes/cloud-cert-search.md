# Longer searches for small certificates, ring sizes 10 and 11 (2026-12-15)

Brief 1 of `notes/cloud-briefs.md`.

**Outcome in one paragraph.** Of the 22 target configurations, one got a
certificate: configuration 19 (ring size 10), merge `1~3~5 6~10 7~9`, with
66 non-zero entries, largest entry 3, 60 extension
witnesses, 362 non-empty sums with 3032 terms. The other 21 got nothing
in 30 minutes with entries up to 12, and nothing in another 30 minutes with
entries up to 100. Of the 41 ring-11 configurations never tried before,
all 41 were searched for 10 minutes each (entries up to 12) and all 41 were
tried by the cheaper "vertex" route described below; certificates found: none.
"Nothing found" always means *not found within the limits stated*, never
"does not exist", except where the table says the solver stopped by itself.

## What is exact and what is a solver verdict

- **Exact (integer arithmetic, re-checked from scratch by
  `python -m src.check_small_identities`):** every certificate in
  `results/stage3_small_identities.json`, the new one for configuration 19
  included. All 24 stored certificates passed on 2026-12-15 after the last
  change to the file.
- **Exact:** every "vertex certificate" counted in the tables below is an
  integer vector that passed `check_certificate` (integer arithmetic) inside
  `find_certificate` and again in `_vertex_job`. So for each of these
  configurations and the merge named, an integer certificate *exists*; before
  this run that was only a floating-point verdict of the survey. These
  vectors are not stored (their entries have up to 97 digits) and
  `check_small_identities` therefore does not see them; they are recomputed
  by the `vertex` command.
- **Floating-point solver verdicts (HiGHS through scipy):** "lower bound",
  "fewest possible on that support", and every case where the solver stopped
  by itself before the time limit. For configuration 111 I asked the solver
  directly (scratch script, same model as `fewest_nonzero`): it reports the
  problem **infeasible** with entries up to 12 and with entries up to 100, in
  1–2 s. So by the solver's verdict the merge `2~7 3~5 8~10` of configuration
  111 has no certificate with entries up to 100, although it has an exact
  integer certificate (596 non-zero entries, largest of 10 digits).
  The same question for configuration 325, merge `1~6 2~5 7~10`, entries up
  to 100: **infeasible** after 166 s. (With entries up to 12, a special case
  of that problem, the 30-minute search had ended without any verdict.)
  `fewest_nonzero` does not return the solver's status, and the brief allows
  parameter changes only in `src/stage3_small_identities.py`, so the other
  early stops in the tables are reported as "solver stopped after N s" and
  were not asked about individually.

## Machine

4 cores (Intel Xeon 2.1 GHz), 15 GB memory, shared with the brief-3 run
(ring-12 linear programmes, 1–2 processes) for most of the time: load average
4–7 on 4 cores. Every time limit below is wall-clock time under that load, so
a "30 minute" search got less than 30 minutes of a free core. Python 3.13,
scipy 1.18.1 (bundled HiGHS). Three search workers, plus one worker for the
vertex route; memory was never short (about 11 GB available throughout).

## What was run

Commands, in the order of the final replay (see "Failures" for why a replay):

    python -m src.stage3_merge_survey search 10 1800 1 zero 3 48 344 14 28 329 19 9 10 13 33 35 37 111 113 117 325 567
    python -m src.stage3_merge_survey search 11 1800 1 zero 3 21 349 350 51 202
    python -m src.stage3_merge_survey vertex 10 300 1 zero 1 <the same 17>
    python -m src.stage3_merge_survey vertex 10 300 1 zero 1 <the same 17> bound=100
    python -m src.stage3_merge_survey search 10 1800 1 zero 3 <the same 17> bound=100
    python -m src.stage3_merge_survey search 11 1800 1 zero 3 21 349 350 51 202 bound=100
    python -m src.stage3_merge_survey vertex 11 300 1 zero 1 21 349 350 51 202
    python -m src.stage3_merge_survey vertex 11 300 1 zero 1 21 349 350 51 202 bound=100
    python -m src.stage3_merge_survey search 11 600 1 zero 3 <the other 41 ring-11 configurations>
    python -m src.stage3_merge_survey vertex 11 300 1 zero 1 <the other 41 ring-11 configurations>
    python -m src.check_small_identities
    python -m src.test_reducibility          (prints ok)

Arguments: ring size, time limit per search in seconds, merges tried per
configuration (1: the first merge the `zero` survey lists), which survey,
workers, configurations, and the bound on the absolute value of the entries
(default `MAX_ENTRY` = 12, unchanged). The 41 "other" ring-11 configurations
are those with a real-valued merge certificate in
`results/stage3_merge_survey_r11_zero.json` other than 21, 51, 82, 105, 202,
349, 350:
17, 18, 41, 49, 50, 53, 55, 56, 57, 59, 61, 70, 71, 72, 78, 118, 119, 121,
122, 125, 130, 135, 136, 242, 331, 335, 337, 338, 340, 341, 363, 368, 402,
405, 424, 568, 570, 571, 572, 583, 622.

Only **one merge per configuration** was tried, always the first one listed
by the survey. Other merges of the same configurations were not tried.

## Changes to `src/stage3_merge_survey.py`

`src/stage3_small_identities.py` was not changed (`MAX_ENTRY` is still 12).

- `search … bound=N`: the bound on the entries is a parameter of the run. The
  csv has a new last column `max_entry` (empty for rows written by other
  commands).
- Every finished search is kept in `.cache/small_search_r{RING}/` under
  (configuration, merge, time limit, bound), written atomically, so a run that
  dies can be repeated and only repeats what did not finish. A search that
  ran into its time limit is therefore *not* repeated by the same command;
  change the limit to try again.
- Searches start in the order the configurations are given; results are
  printed as they come; unknown configuration numbers stop the run.
- The results files are read after the searches, not before, and the csv is
  written with LF line ends.
- A row without a certificate lists every attempt in `note`; its `seconds`
  and `max_entry` stay empty. (The earlier text "none with entries up to 12
  was found", which stood for the 5- and 10-minute attempts of 2026-12-14, is
  replaced by that list.)
- New command `vertex`, same arguments. For each merge it (1) computes an
  exact integer certificate with `find_certificate` (a vertex of the linear
  programme, recovered over the rationals, denominators cleared) and (2) runs
  `fewest_nonzero` only on the colourings where that vector is non-zero. Step
  2 is a much smaller problem (about 600 unknown entries instead of 2,461 at
  ring 10; about 1,600 instead of 7,381 at ring 11). A certificate found this
  way is checked on the whole problem and stored like any other; the csv row
  says `optimal` False and no lower bound, because "fewest" would only refer
  to that one support.

## Results for the 22 targets

"Solver stopped after N s" = the solver ended well before the time limit
without a certificate, which normally means it reports infeasibility (a
floating-point verdict; confirmed only for 111 and for 325 with entries up to 100, see above). "Nothing in the
time limit" = the search was cut off; the solver reported no lower bound in
any of these cases.

| Configuration | Merge | search, entries ≤ 12, 1800 s | search, entries ≤ 100, 1800 s | vertex certificate: non-zero | digits of largest entry | witnesses | seconds | on its support, ≤ 12, 300 s | on its support, ≤ 100, 300 s |
|---|---|---|---|---|---|---|---|---|---|
| 48 (ring 10) | 2~4~6~8~10 | nothing in the time limit | nothing in the time limit | 608 | 21 | 292 | 2 | nothing; solver stopped after 1s | nothing; solver stopped after 1s |
| 344 (ring 10) | 1~3~7~9 4~6 | nothing in the time limit | nothing in the time limit | 607 | 25 | 303 | 3 | nothing; solver stopped after 1s | nothing; solver stopped after 1s |
| 14 (ring 10) | 1~3~9 4~8 5~7 | nothing in the time limit | nothing in the time limit | 602 | 18 | 287 | 2 | nothing; solver stopped after 2s | nothing; solver stopped after 96s |
| 28 (ring 10) | 1~5~9 2~4 6~8 | nothing in the time limit | nothing in the time limit | 589 | 18 | 284 | 2 | nothing; solver stopped after 33s | nothing; solver stopped after 280s |
| 329 (ring 10) | 1~9 2~7 3~5 | nothing in the time limit | nothing in the time limit | 608 | 24 | 300 | 2 | nothing; solver stopped after 36s | nothing in the time limit |
| 19 (ring 10) | 1~3~5 6~10 7~9 | nothing in the time limit | **66 non-zero, largest 3** (lower bound 10) | 92 | 1 | 70 | 2 | **86 non-zero, largest 2** (0s) | **86 non-zero, largest 2** (0s) |
| 9 (ring 10) | 1~3 4~6~8~10 | nothing in the time limit | nothing in the time limit | 605 | 20 | 285 | 2 | nothing; solver stopped after 45s | nothing in the time limit |
| 10 (ring 10) | 1~7~9 2~4~6 | nothing in the time limit | nothing in the time limit | 614 | 19 | 288 | 2 | nothing in the time limit | nothing in the time limit |
| 13 (ring 10) | 1~5 2~4 6~10 7~9 | nothing in the time limit | nothing in the time limit | 620 | 21 | 265 | 2 | nothing; solver stopped after 37s | nothing in the time limit |
| 33 (ring 10) | 2~4 5~7~10 | nothing in the time limit | nothing in the time limit | 616 | 20 | 284 | 2 | nothing; solver stopped after 2s | nothing in the time limit |
| 35 (ring 10) | 1~3~6~9 | nothing in the time limit | nothing in the time limit | 624 | 20 | 287 | 2 | nothing; solver stopped after 44s | nothing in the time limit |
| 37 (ring 10) | 1~9 2~4~8 5~7 | nothing in the time limit | nothing in the time limit | 630 | 22 | 283 | 2 | nothing; solver stopped after 0s | nothing in the time limit |
| 111 (ring 10) | 2~7 3~5 8~10 | nothing; solver stopped after 2s | nothing; solver stopped after 2s | 596 | 10 | 281 | 2 | nothing; solver stopped after 0s | nothing; solver stopped after 0s |
| 113 (ring 10) | 2~7~9 3~5 | nothing in the time limit | nothing in the time limit | 637 | 23 | 279 | 2 | nothing; solver stopped after 29s | nothing in the time limit |
| 117 (ring 10) | 1~4~9 6~8 | nothing in the time limit | nothing in the time limit | 614 | 17 | 300 | 2 | nothing; solver stopped after 38s | nothing in the time limit |
| 325 (ring 10) | 1~6 2~5 7~10 | nothing in the time limit | nothing; solver stopped after 158s | 606 | 18 | 292 | 2 | nothing in the time limit | nothing in the time limit |
| 567 (ring 10) | 1~3~7 4~6 8~10 | nothing in the time limit | nothing in the time limit | 612 | 17 | 285 | 2 | nothing; solver stopped after 25s | nothing in the time limit |
| 21 (ring 11) | 3~11 4~6~8~10 | nothing in the time limit | nothing in the time limit | 1,588 | 85 | 711 | 135 | nothing; solver stopped after 16s | nothing; solver stopped after 39s |
| 349 (ring 11) | 1~6~8~10 3~5 | nothing in the time limit | nothing in the time limit | 1,553 | 92 | 761 | 121 | nothing; solver stopped after 17s | nothing; solver stopped after 24s |
| 350 (ring 11) | 1~6~8~10 3~5 | nothing in the time limit | nothing in the time limit | 1,551 | 89 | 770 | 131 | nothing; solver stopped after 47s | nothing in the time limit |
| 51 (ring 11) | 3~5~7~9~11 | nothing in the time limit | nothing in the time limit | 1,580 | 79 | 717 | 184 | nothing; solver stopped after 24s | nothing; solver stopped after 31s |
| 202 (ring 11) | 1~8~10 2~4~6 | nothing in the time limit | nothing in the time limit | 1,596 | 88 | 744 | 86 | nothing; solver stopped after 30s | nothing in the time limit |

**Configuration 19.** Three certificates were found, all for merge
`1~3~5 6~10 7~9`:

| Route | Non-zero | Largest entry | Kept |
|---|---|---|---|
| vertex certificate itself | 92 | 4 | no |
| on its support, entries ≤ 12 or ≤ 100 (under 1 s; the solver reports 86 as the fewest possible on that support) | 86 | 2 | no (superseded) |
| full search, entries ≤ 100, 1800 s (solver lower bound 10, not optimal) | 66 | 3 | **yes** |

The full search with entries up to 12 found nothing for 19 in 1800 s, while
with entries up to 100 it found a certificate whose largest entry is 3. So
the bound of 12 was not what stood in the way; the looser bound merely led
the solver elsewhere. This is one observation, not a rule.

**The vertex certificates are not small.** Apart from 19 they have 589–637
non-zero entries with a largest entry of 10–25 digits at ring 10, and
1,551–1,596 non-zero entries with 79–92 digits at ring 11.

## The other ring-11 configurations (step 2 of the brief)

All 41 had the 10-minute search and all 41 had the vertex route
(entries up to 12 in both), so all 41 were tried both ways. Nothing was
found for any of them.

| Configuration | Merge | search, entries ≤ 12, 600 s | vertex certificate: non-zero | digits of largest entry | witnesses | seconds | on its support, ≤ 12, 300 s |
|---|---|---|---|---|---|---|---|
| 17 | 2~4~6 7~9~11 | nothing in the time limit | 1,601 | 89 | 695 | 77 | nothing in the time limit |
| 18 | 3~5~7~11 8~10 | nothing in the time limit | 1,611 | 90 | 717 | 81 | nothing in the time limit |
| 41 | 1~4~6~10 7~9 | nothing in the time limit | 1,599 | 79 | 716 | 90 | nothing in the time limit |
| 49 | 1~4 5~10 6~8 | nothing in the time limit | 1,658 | 89 | 711 | 80 | nothing; solver stopped after 9s |
| 50 | 1~3~5 6~8~10 | nothing in the time limit | 1,610 | 88 | 737 | 76 | nothing in the time limit |
| 53 | 2~11 3~7~9 4~6 | nothing in the time limit | 1,623 | 80 | 683 | 75 | nothing in the time limit |
| 55 | 1~3~8~10 5~7 | nothing in the time limit | 1,592 | 75 | 709 | 85 | nothing in the time limit |
| 56 | 1~3 5~7~11 8~10 | nothing in the time limit | 1,587 | 77 | 716 | 83 | nothing in the time limit |
| 57 | 2~11 4~6~8~10 | nothing in the time limit | 1,597 | 82 | 716 | 83 | nothing in the time limit |
| 59 | 1~3 4~6~8~10 | nothing in the time limit | 1,600 | 89 | 766 | 110 | nothing; solver stopped after 155s |
| 61 | 1~10 2~9 3~5~8 | nothing in the time limit | 1,597 | 84 | 719 | 80 | nothing; solver stopped after 23s |
| 70 | 1~10 2~5~7~9 | nothing in the time limit | 1,600 | 86 | 739 | 117 | nothing in the time limit |
| 71 | 1~10 2~8 3~5~7 | nothing in the time limit | 1,600 | 85 | 738 | 108 | nothing in the time limit |
| 72 | 1~3 4~6 7~11 8~10 | nothing in the time limit | 1,589 | 87 | 743 | 134 | nothing; solver stopped after 18s |
| 78 | 3~5~7~9~11 | nothing in the time limit | 1,603 | 92 | 734 | 90 | nothing in the time limit |
| 118 | 1~3~7 4~6 8~10 | nothing in the time limit | 1,597 | 69 | 722 | 82 | nothing in the time limit |
| 119 | 1~3~5 6~8 9~11 | nothing in the time limit | 1,588 | 80 | 718 | 93 | nothing in the time limit |
| 121 | 1~10 2~7~9 3~5 | nothing; solver stopped after 46s | 1,608 | 62 | 709 | 75 | nothing; solver stopped after 7s |
| 122 | 1~10 2~6~8 3~5 | nothing in the time limit | 1,578 | 64 | 753 | 75 | nothing; solver stopped after 7s |
| 125 | 1~5 2~4 6~8~10 | nothing in the time limit | 1,619 | 83 | 711 | 95 | nothing in the time limit |
| 130 | 1~8~10 2~7 3~5 | nothing in the time limit | 1,599 | 91 | 732 | 82 | nothing; solver stopped after 27s |
| 135 | 2~4~11 5~7 8~10 | nothing in the time limit | 1,611 | 77 | 720 | 79 | nothing in the time limit |
| 136 | 1~10 2~4~6 7~9 | nothing in the time limit | 1,593 | 68 | 713 | 80 | nothing; solver stopped after 23s |
| 242 | 1~8~10 2~4 5~7 | nothing in the time limit | 1,591 | 81 | 715 | 89 | nothing in the time limit |
| 331 | 1~10 2~4~6 7~9 | nothing in the time limit | 1,569 | 71 | 769 | 100 | nothing; solver stopped after 28s |
| 335 | 1~3~5~8~10 | nothing in the time limit | 1,593 | 78 | 712 | 74 | nothing; solver stopped after 125s |
| 337 | 1~3~7~10 4~6 | nothing in the time limit | 1,592 | 67 | 717 | 74 | nothing in the time limit |
| 338 | 1~3~5~8~10 | nothing in the time limit | 1,606 | 88 | 719 | 67 | nothing; solver stopped after 68s |
| 340 | 1~3~8~10 5~7 | nothing in the time limit | 1,592 | 74 | 718 | 80 | nothing in the time limit |
| 341 | 2~4~11 6~8~10 | nothing in the time limit | 1,608 | 90 | 695 | 65 | nothing in the time limit |
| 363 | 1~3~5~8~10 | nothing in the time limit | 1,599 | 97 | 698 | 97 | nothing; solver stopped after 46s |
| 368 | 1~3~8~10 5~7 | nothing in the time limit | 1,588 | 84 | 730 | 91 | nothing; solver stopped after 19s |
| 402 | 1~10 2~9 4~6~8 | nothing; solver stopped after 0s | 1,603 | 57 | 711 | 106 | nothing; solver stopped after 0s |
| 405 | 1~8~10 2~7 3~5 | nothing in the time limit | 1,597 | 96 | 740 | 86 | nothing; solver stopped after 30s |
| 424 | 1~3~8~10 5~7 | nothing in the time limit | 1,600 | 66 | 733 | 95 | nothing in the time limit |
| 568 | 1~5~10 2~4 6~8 | nothing in the time limit | 1,540 | 73 | 704 | 75 | nothing in the time limit |
| 570 | 1~3~5 6~8~10 | nothing; solver stopped after 64s | 1,579 | 74 | 742 | 71 | nothing; solver stopped after 7s |
| 571 | 1~3~7 4~6 9~11 | nothing; solver stopped after 48s | 1,585 | 55 | 712 | 63 | nothing; solver stopped after 5s |
| 572 | 1~10 2~9 3~5~8 | nothing in the time limit | 1,594 | 90 | 724 | 86 | nothing in the time limit |
| 583 | 1~3~8~10 4~7 | nothing in the time limit | 1,604 | 101 | 709 | 95 | nothing; solver stopped after 83s |
| 622 | 1~3 5~7~9~11 | nothing; solver stopped after 0s | 1,601 | 97 | 719 | 90 | nothing; solver stopped after 0s |

## Not found — summary

- Ring 10, nothing with entries up to 12 or up to 100 (30 minutes each, one
  merge): 9, 10, 13, 14, 28, 33, 35, 37, 48, 111, 113, 117, 325, 329, 344,
  567.
- Ring 11, the same: 21, 51, 202, 349, 350.
- For all of these an exact integer certificate exists for the merge named
  in the table (the vertex certificate), but it is far too large to be read.

## Failures and things that went wrong

- **The search never reported a lower bound** except for configuration 19
  (10). In every other 30-minute search HiGHS ended with no feasible point
  and no finite bound, so these runs say nothing about how small a
  certificate could be.
- **Runs overwrote each other's results.** `search` used to read the csv/json
  at its start and rewrite both at its end. I ran a `vertex` run alongside a
  long `search` run; the `search` run finished later and wrote back its old
  copy, which erased the row for configuration 19. Nothing was lost, because
  every search is cached; I changed the code to read the files after the
  searches, and at the end restored both results files to the committed
  state and replayed all commands in the order above (all answers from the
  cache, a few seconds). The results files in this patch are the product of
  that replay.
- **The container was restarted at about 23:20–23:45 UTC**, which killed the
  10-minute searches of step 2 and the vertex run alongside it. Finished
  searches were in the cache; the commands were started again and only the
  unfinished ones ran.
- The first ring-10 pass was started with the code of commit 1 of this
  branch, before the later commits; its cache files have the same format and
  were read by the final code.
- HiGHS printed `HighsMipSolverData::transformNewIntegerFeasibleSolution
  tmpSolver.run();` once during the ring-10 pass with entries up to 100. The
  certificate of that pass (19) passed the exact check; I do not know what
  the message means for the other searches of that pass.
- Review (two independent reviewers, each finding checked by a third) of the
  `vertex` code found, and I fixed: the overwrite problem above; a note that
  claimed a search on a vertex support even when no vertex certificate had
  been recovered; no distinction between "solver stopped by itself" and "time
  limit" in the printed lines; the `seconds` column holding the time taken
  instead of the limit for vertex rows; notes growing with repeated text;
  unknown configuration numbers being ignored silently. Left as it is:
  `adopt`, `deep` and `main` in `src/stage3_small_identities.py` still write
  the csv with CRLF line ends and do not fill `max_entry` (that file was not
  to be changed); two runs finishing in the same second can still overwrite
  each other.
- Scratch experiments not reproduced by a command in the repository: the
  vertex route for 82 and 105 (ring 11) gave 74 and 78 non-zero entries on
  the support; the stored certificates (58 and 78) were kept.

## Suggestions

- Other merges of the same configurations were not tried (`top` = 1). The
  vertex route costs seconds at ring 10 and about two minutes at ring 11, so
  running it over many merges per configuration is affordable and is how 19
  was first found.
- `fewest_nonzero` should return the solver's status, so that "infeasible
  with entries up to N" (as for 111) is recorded as such.
