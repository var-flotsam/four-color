# Exact checks of the forced-zero sets (2026-12-18)

Brief 7 of `notes/cloud-briefs.md`. Branch `brief-7`. Follows
`notes/cloud-merge-survey-r12-followup.md` (brief 6); the set Z and the two
programmes are explained in `notes/cloud-merge-survey-r12.md`.

**Result in one paragraph.** No contradiction was found. Every set that was
tried passed the exact checker: 8 of 8 at ring size 9, 2 at ring size 10, 2 at
ring size 11, and all 175 at ring size 12. Where the survey had stored a set Z
(171 configurations at ring 12), the exact Z is the same set, and the merge
counts recomputed from the exact Z equal the survey csv in every row that has
a verdict (8 + 2 + 2 + 171). For 244, 428, 429 and 452 the survey has no
verdict; the exact check gives them one. For 175, 176 and 390 the cached
floating-point answer had no witness; a witness was found another way and
passes. No rounding failed in the end. One configuration (347) failed with
the first row order and passed with the second. Rings 10 and 11 were tried on
two configurations each; the other 29 and 79 were **not tried**, so their Z
is **floating point only**.

| Ring size | Configurations | Exactly checked | Rounding failed | Not tried | Floating point only |
|---|---|---|---|---|---|
| 9 | 8 | 8 | 0 | 0 | 0 |
| 10 | 31 | 2 (9, 35) | 0 | 29 | 29 |
| 11 | 81 | 2 (41, 49) | 0 | 79 | 79 |
| 12 | 175 | 175 | 0 | 0 | 0 |

The last two columns are two different statements about the same
configurations. "Not tried": no rounding was attempted here. "Floating point
only": all that exists for them is the survey's floating-point answer. At
rings 10 and 11 the 29 and the 79 are both, so they are counted in both
columns; a row adds up without the last column. No configuration is
floating point only after a try: nothing that was tried failed.

Sources: `results/stage3_exact_z_r{9,10,11,12}.csv` (columns `exact`,
`certificate`, `witness`, `failed`; `failed` is empty in all 187 rows);
the number of configurations is the number of rows of
`results/stage3_merge_survey_r{RING}_zero.csv`. "Exactly checked" means
`exact` = yes, which the module writes only after `src.check_exact_z` has
judged the stored file. Ring sizes 13 and 14 are not part of this brief.

Counts, ranges and sums below were computed from the named csv columns, log
files or record files with throw-away snippets. What no file holds is marked
"(from the session)". The scratch notes of the work (`attempts.md`) and some
logs are in the session's scratch folder, which is not in the repository.

## Contradictions: none

This was tested in three ways.

- The module's own columns. `stored_z` compares Z_0 with the set the survey
  stored in `.cache/forced_zero_r12/`: "equal" in 171 rows of the ring-12
  csv, "no stored Z" in 4 (244, 428, 429, 452). At rings 9, 10 and 11 it is
  "no stored Z" in all 12 rows: the survey stored no sets there, so only
  counts can be compared. `survey_csv` is "equal" in 171 + 12 rows and "no
  verdict in the row for forced_zero, alone, safe_merges, outright,
  with_certificate, maximal_with_certificate; the other columns equal" in the
  same 4.
- The summary line of each batch log says "contradictions with stored
  answers: 0" (`.cache/logs/b7_exact_r12_first.log`, `b7_exact_r12.log`,
  `b7_exact_r12_incomplete.log`, `b7_exact_r12_lp175.log`,
  `b7_exact_r12_lp176_390.log`). It is the last line in four of them; in
  `b7_exact_r12_incomplete.log` it is the line before the last ("ALLDONE").
  That summary also says "exactly checked: 4; not exact: 3 [175, 176, 390]":
  it is the first run of the seven, before the witness fallback (see "175,
  176, 390" below). The two `lp` logs are the later runs of those three.
- For this note, a separate snippet compared `z0_size`, `nonextending`,
  `alone`, `safe_merges`, `outright`, `with_certificate` and
  `maximal_with_certificate` of every exact row with the row of
  `results/stage3_merge_survey_r{RING}_zero.csv`: 171 rows compared at ring
  12, 8, 2 and 2 at rings 9, 10 and 11; no difference. It also hashed all
  187 vector files: bytes, SHA-256 of the file and SHA-256 of the text are as
  the rows say.

## What "exactly checked" means, and what is trusted

B is the 0/1 matrix of `relation_matrix` (rows: ring colourings, columns:
partitions in NCP(r)). Ext is the set of colourings that extend into the
configuration, N the others. A file states a set Z_0 inside N and gives
integer vectors with a positive denominator each.

- *Certificate*: B^T Y = 0 in every column, Y >= 0 on N, Y > 0 on Z_0. Then
  Z_0 is inside Z.
- *Witness*: (BX) = 0 on Ext, (BX) >= 0 on N, (BX) > 0 on N outside Z_0. Then
  nothing outside Z_0 is in Z.

Both together give Z = Z_0. If Z_0 is all of N, no witness is needed.
`src/check_exact_z.py` tests these conditions with Python integers. No
floating-point number and no solver is involved.

"Exactly checked" is therefore a statement with conditions. The checker does
**not** establish the following; they are taken as given. (The docstring of
the checker says what it checks and where its inputs come from. It has no
list under the heading "not established"; the list here is this note's
reading of it.)

| Taken as given | Where it comes from |
|---|---|
| B is the right matrix | `relation_matrix`, `canonical_colorings`, `proper_noncrossing` in `src/counting.py` |
| The configurations are the right ones | the data file `data/rsst/unavoidable.conf` as read by `parse` in `src/rsst_format.py`. Ext and the list of safe merges are computed from the configuration that `parse` returns |
| Ext is the right set | `extendable_ids` in `src/reducibility.py`, an exact search with integers only. Where `.cache/rounds_r{RING}.npz` is present the checker compares the two and a difference fails. Without the cache it prints that the comparison was not made |
| The certificate conditions imply "Z_0 inside Z" | L004, Theorem B |
| The witness conditions imply "nothing else is in Z" | the argument in the docstring of `outside_zero_attempt` in `src/stage3_merge_survey.py` |
| Integer arithmetic is right | Python integers; numpy is used only for B and for positions |
| The checker code has no defect | reviewed, see "The review" below; not proved |
| The list of safe merges (for the merge counts only) | `safe_partitions` in `src/stage3_merge_survey.py` |
| The order "coarser" between partitions (for `maximal_with_certificate` only) | the partitions of `proper_noncrossing`; the comparison itself is in the checker |

Where the vectors came from does not matter. A floating-point solve, a
rounding, a linear programme: none of it is trusted. A wrong vector fails a
condition.

## The method that worked

All of it is in `src/stage3_exact_z.py`; its docstring has the details.

1. Input: the cached answer of brief 6's dense two-sided solve, with the
   claimed Z_0, a floating-point y and a floating-point x.
2. M is B restricted to the rows of Ext and Z_0. The rows are ordered by
   their number of ones, fewest first ("sparse"). The first independent rows
   are found by elimination modulo the prime 2^61 - 1 with python-flint, in
   blocks. Then the first independent columns of those rows. That gives a
   square matrix A.
3. Certificate: y on the other rows is the floating-point y rounded to a
   multiple of 1/D. The entries on the pivot rows are solved exactly
   (`fmpz_mat.solve`).
4. Witness: x on the other columns is the floating-point x rounded to 1/D.
   The entries on the pivot columns are solved exactly with the same A.
5. D is predicted: the smallest power of ten, from 1 to 10^12, for which a
   floating-point estimate of the exact solution keeps a margin of 0.5.
6. The checker judges the file. The row records that verdict.

D that passed at ring 12 (column `attempts`, 175 certificates and 162
witnesses from the cached x):

| D = 10^k, k = | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| certificates | 15 | 19 | 25 | 19 | 29 | 44 | 15 | 6 | 3 |
| witnesses | 105 | 16 | 5 | 10 | 12 | 9 | 4 | 1 | 0 |

171 of the 175 rows have exactly one attempt per side, so the predicted D
passed at once. The other four are 347 (below) and 175, 176, 390 (their
first recorded attempt is "the floating-point answer has no witness").

**The witness fallback (175, 176, 390).** Their cached answer has x = 0. A
new floating-point x was computed from a small linear programme in the kernel
of M (scipy `linprog`, HiGHS), then rounded and solved exactly as in step 4.

| Configuration | LP variables / constraints | LP optimum | D | Witness denominator | Witness digits |
|---|---|---|---|---|---|
| 175 | 12 / 7,866 | 0.1 | 1 | 1 | 3 |
| 176 | 12 / 7,866 | 0.347826 | 10 | 10 | 3 |
| 390 | 17 / 10,067 | 0.0714284 | 1 | 1 | 3 |

Source: columns `attempts`, `witness_denominator`, `witness_digits`; the
records `.cache/exact_z_r12/{175,176,390}.json` (entry `kernel_lp`). The LP
optimum is a floating-point number and proves nothing. The three witnesses
pass the checker, and that is what counts.

## What did not work, or was worse

From `attempts.md` in the session's scratch folder, unless a csv is named.

| Tried | Outcome |
|---|---|
| Rows of Ext first, then Z_0 by decreasing y ("large y"), configuration 99 at ring 12 | Passed, but the common denominator had 254 digits and the numerators 265. The file would have been about 2.7 MB |
| Row orders compared, certificate denominator in digits (D = 10^6): Ext first then large y / Ext sparse then Z sparse / dense first / random / all rows sparse | Ring 10, configuration 35: 12 / 16 / 15 / 17 / 1. Ring 11, configuration 49: 71 / 69 / 63 / 94 / 1 |
| Column order (first, sparse, dense) | No difference |
| Peeling rows with a single one | Finds nothing: every row of B at ring 12 has at least 35 ones |
| Other primes for the rank (about 2^31, 20 bits, 16 bits) | Same time within 30 % |
| Plain elimination on all rows, configuration 99 | 345 s, peak 2.8 GB. In blocks: 149 s, peak 1.1 GB, same file hash |
| A shortcut "the first 2 x columns rows" | Did not reach full rank in sparse order; 90 s lost |
| D chosen without a usable prediction, configuration 20 | D = 10^12 taken blindly: denominator of 27 digits, 151 KB. With the corrected prediction: D = 10^8, 134 KB |
| Witness of 600 with eight other column orders (five in a first trial, three later) | Denominators of 138 to 438 digits (138, 347, 408, 397, 203; then 202, 438, 312); the first order (152) was kept, although one order gave 138 |
| Witness of 600 from a square system of pivot rows and rows of O | Denominator of 189 digits. Not better. Why was not examined |
| Witness from x = 0 (175, first run) | Six exact solves wasted, 519 s; now skipped |
| **Sparse order for the certificate of 347** (column `attempts` of the ring-12 csv) | Failed at D = 10^9, 10^15 and 10^21: "y >= 0 on N" fails on 376 colourings each time. The order "large y" then passed at D = 1, with a denominator of 139 digits. 347 is the only row that used the second order |

Not tried: an LLL-reduced basis or a Hermite normal form of the integer
kernel, to make the large witness denominators small; the linear programme
of the fallback in exact arithmetic.

## Ring 12 by the groups of the brief

| Group | Configurations | Exactly checked | Rounding failed | Not tried | Witness | Seconds each: least / median / most | File bytes: least / median / most |
|---|---|---|---|---|---|---|---|
| Need no reducer (98, 99, 100, 109, 236, 383, 391, 392, 393, 491) | 10 | 10 | 0 | 0 | not needed | 147.4 / 179.1 / 188.3 | 82,781 / 102,988.5 / 110,723 |
| HiGHS residual above 1e-6 (20, 64, 140, 347, 357, 414, 581) | 7 | 7 | 0 | 0 | passed | 117.1 / 201.0 / 465.3 | 81,766 / 113,499 / 332,894 |
| Answered by the dense solve only | 23 | 23 | 0 | 0 | passed | 112.8 / 220.6 / 254.3 | 62,873 / 84,627 / 318,758 |
| The other complete ones | 128 | 128 | 0 | 0 | passed | 93.5 / 198.6 / 244.1 | 68,604 / 98,231.5 / 336,497 |
| Not complete, with a stored Z (175, 176, 390) | 3 | 3 | 0 | 0 | passed, x from the fallback | 212.6 / 228.5 / 231.6 | 100,343 / 103,604 / 112,914 |
| Not complete, no stored Z (244, 428, 429, 452) | 4 | 4 | 0 | 0 | passed | 202.5 / 216.2 / 223.8 | 89,191 / 98,385.5 / 163,099 |

Source: `results/stage3_exact_z_r12.csv`. The seven are the rows of
`results/stage3_merge_survey_r12_zero.csv` with a HiGHS `attempt` and
`eq_residual` above 1e-6; the 23 are its rows whose `attempt` starts with
"dense". Six of the 128 (92, 93, 94, 375, 376, 463) have the source "cap
100", as in brief 6. A median of an even number of values is the mean of
the two middle ones. The seconds are those of the run that wrote the row,
and those runs differ: most rows are from the batches with several
processes at once; the rows of 99 (147.4 s) and 600 (112.8 s) are from runs
alone, and the row of 175 (212.6 s) is from a run of that one configuration.
These three are the "least" cells of their groups. So the seconds are not
comparable across rows, and the sums below mix runs with one, two and four
processes.

For the 23 this is the first check that does not rest on the dense solve
itself: the note of brief 6 says of them "For these 23 there is no
independent second opinion".

### 244, 428, 429, 452

Brief 6 had a dense answer for each, with every non-extending colouring
placed on one side, and rejected it by its floating-point tolerances
("not complete, lower bounds only" in column `solver_slack` of the survey
csv). The exact check does not use those tolerances. It settles the four:
Z is exactly the set the rejected answer named.

| Configuration | Non-extending | Z (exact) | alone | safe_merges | with_certificate | maximal_with_certificate | outright |
|---|---|---|---|---|---|---|---|
| 244 | 19,017 | 7,241 | no | 2,647 | 9 | 7 | 0 |
| 428 | 18,884 | 3,860 | no | 2,525 | 0 | 0 | 0 |
| 429 | 18,878 | 9,478 | no | 2,345 | 2 | 2 | 0 |
| 452 | 18,854 | 9,385 | no | 3,366 | 0 | 0 | 0 |

Source: `results/stage3_exact_z_r12.csv`. The sizes of Z equal the "in Z"
numbers in the `solver_slack` text of the survey rows. The survey csv still
has no verdict for these four. It was not changed.

### 175, 176, 390

Brief 6 had a HiGHS answer for them and no second opinion. In the first run
here (`.cache/logs/b7_exact_r12_incomplete.log`) the certificate passed and
the witness was missing. At that point only "the 9,854 (175, 176) and 7,529
(390) colourings are in Z" was proved, and nothing about the rest. After the
fallback the witness passes as well. So now, for each of the three, Z = Z_0
is proved under the conditions of the table above: 9,854 of 17,720 for 175
and 176, 7,529 of 17,596 for 390. These are the stored sets (`stored_z` =
equal), and the merge counts equal the survey csv.

What is not proved: nothing about the linear programme. No programme came
out empty, so the branch "floating-point verdict that Z is larger than Z_0"
was exercised only on tampered ring-9 and ring-10 input (from
`attempts.md`). Its threshold of 1e-9 is a choice.

## Consequences for the ring-12 counts, as facts about the exact Z

Computed from `results/stage3_exact_z_r12.csv`, columns `with_certificate`,
`alone`, `outright`.

| Ring 12, 175 configurations | At least one safe merge with all its target colourings in the exact Z | None | No exact Z |
|---|---|---|---|
| Exact (this brief) | 93 | 82 | 0 |
| Floating point (brief 6, survey csv) | 91 | 80 | 4 without a verdict |

- The difference is the four above: 244 and 429 have such merges (9 and 2),
  428 and 452 have none.
- 10 need no reducer in the exact sense too: Z = N for 98, 99, 100, 109, 236,
  383, 391, 392, 393, 491, and for no other configuration.
- One configuration has an outright merge (99, one merge), as before.
- By group: all 10 of the first; 2 of the 7 (414, 581); 18 of the 23; 59 of
  the 128; 2 of 175, 176, 390; 2 of the last four.

These are statements about the set Z and about target colourings. Whether a
configuration is settled by a lemma is decided in `lemmas/`, not here.

## Sizes of the exact vectors

File bytes (gzip), column `file_bytes`; the files were hashed again for this
note.

| Ring size | Files | Least | Median | Most | Total |
|---|---|---|---|---|---|
| 9 | 8 | 1,461 | 2,488.5 | 2,941 | 18,862 |
| 10 | 2 | 7,025 | 7,193.5 | 7,362 | 14,387 |
| 11 | 2 | 22,330 | 23,424.5 | 24,519 | 46,849 |
| 12 | 175 | 62,873 | 97,671 | 336,497 | 21,276,728 |

Rings 9 to 11 (columns `certificate_denominator`, `certificate_digits`,
`witness_denominator`, `witness_digits`): certificate denominators 1 (ring 9,
seven times), 10 (38), 200 and 1 (ring 10), 40 and 10 (ring 11); largest
numerators 4 to 6 digits at ring 9, 9 and 6 at ring 10, 8 and 7 at ring 11.
All witness denominators are 1; witness numerators have 2 to 4 digits.

Ring 12, digits of the denominator and of the largest numerator:

| | 1 to 15 digits | 22 to 39 | more |
|---|---|---|---|
| Certificate denominator (175) | 164 (13 are 1) | 9 | 69 (371), 139 (347) |

| | 4 to 21 digits | 27 to 45 | more |
|---|---|---|---|
| Certificate, largest numerator (175) | 164 | 9 | 74 (371), 144 (347) |

| | 1 to 3 digits | 8 to 22 | 48 to 165 |
|---|---|---|---|
| Witness denominator (165) | 120 (95 are 1) | 10 | 35 |

| | 3 to 7 digits | 11 to 27 | 53 to 169 |
|---|---|---|---|
| Witness, largest numerator (165) | 120 | 10 | 35 |

The largest:

| Configuration | Certificate denominator / numerator, digits | Witness denominator / numerator, digits | Free columns | File bytes |
|---|---|---|---|---|
| 557 | 2 / 6 | 162 / 166 | 1,038 | 336,497 |
| 426 | 2 / 6 | 161 / 165 | 909 | 334,962 |
| 556 | 2 / 6 | 165 / 169 | 986 | 334,640 |
| 347 | 139 / 144 | 1 / 5 | 128 | 332,894 |
| 600 | 2 / 6 | 152 / 157 | 819 | 318,758 |
| 128 | 2 / 6 | 139 / 143 | 647 | 293,680 |
| 371 | 69 / 74 | 1 / 5 | 71 | 289,449 |
| 343 | 3 / 8 | 134 / 138 | 663 | 286,229 |

39 of the 175 files are larger than 150,000 bytes. The sparse row order
makes the certificate small. It does not make the witness small where the
kernel is large (`free_columns` runs from 0 to 1,486, median 39).

## Run times, memory, machine

Per configuration, from the csv columns (`seconds_pivots`: the search for
independent rows and columns modulo the prime; `seconds_fit`: the choice of
D; `seconds_solve`: the exact solves; `seconds_check`: the checker and the
merge counts).

| Ring 12, 175 rows | Least | Median | Most | Sum |
|---|---|---|---|---|
| `seconds_pivots` | 47.3 | 80.5 | 135.0 | 13,804 |
| `seconds_fit` | 1.4 | 3.0 | 5.0 | 491 |
| `seconds_solve` | 36.9 | 114.1 | 319.1 | 18,164 |
| `seconds_check` | 2.2 | 3.0 | 10.5 | 552 |
| `seconds` | 93.5 | 200.2 | 465.3 | 33,199 |
| `peak_mb` | 753 | 1,056 | 1,113 | |

So the exact kernel work (pivots and solves) is about 96 % of the time, and
one configuration needs about 1.1 GB. The most expensive is 347 (465 s,
because of its failed attempts). The largest peak is 1,113 MB.

| Ring | `seconds` per configuration | `peak_mb` |
|---|---|---|
| 9 | 0.2 | 50 to 51 |
| 10 | 1.1 | 64 to 66 |
| 11 | 12.5 and 13.6 | 191 and 196 |

Wall-clock time of the ring-12 runs, from the last line of each log:

| Log in `.cache/logs/` | Configurations | New in this run | Total time |
|---|---|---|---|
| `b7_exact_r12_first.log` (the 40 priority ones) | 40 | 35 (5 read back: 20, 99, 109, 413, 600) | 1,919 s |
| `b7_exact_r12.log` (all 168 complete ones) | 168 | 128 (40 read back) | 5,954 s |
| `b7_exact_r12_incomplete.log` (the 7) | 7 | 6 (175 read back) | 389 s |
| `b7_exact_r12_lp175.log` | 1 | 1 | 213 s |
| `b7_exact_r12_lp176_390.log` | 2 | 2 | 232 s |

Together about 8,700 s, under two and a half hours. The 128 new
configurations of the second run add up to 23,351 s of process time in 5,954 s,
which fits four processes at once; the worker counts themselves are from the
session (four for the batches, one for 175, two for 176 and 390), no log holds
them.

Single-process figures (logs in the session's scratch folder): 99 took 147 s
with a peak of 1,112 MB; 600 took 113 s with 789 MB (an earlier figure of
92 s and 575 MB was not reproduced). Two at once: 193 s and 210 s for 20 and
413 (alone 166 s and 182 s). Four at once: 173 s for 99.

Rechecks of the stored files with the checker only
(`.cache/logs/b7_recheck12_final.log`): 175 rows, 175 "EXACT, as in the
row", 5 min 37 s. Ring 9: under 1 s for all 8 (from the session, no log
kept; `attempts.md` has 0.65 s to 0.8 s for it).

Machine: 4 cores, 15 GB of memory, no swap (`nproc` and `free -g`, read in
the session; no kept file records it). Python 3.13, python-flint 0.9.0,
numpy 2.5.3, scipy 1.18.1 (from the session).

## What is in the patch

- `src/check_exact_z.py`, `src/stage3_exact_z.py`.
- `results/stage3_exact_z_r9.csv`, `_r10.csv`, `_r11.csv`, `_r12.csv`.
- `results/exact_z_r9/`: all 8 vector files, 18,862 bytes.
- `results/exact_z_r12/`: only the ten that need no reducer, 1,020,297
  bytes. All 175 ring-12 files together are 21,276,728 bytes (21.28 MB,
  20.29 MiB; `python -m src.stage3_exact_z sizes 12`), over the 20 MB of the
  brief by either reading. The other 165 files stay in `.cache/exact_z_r12/`.
  Their SHA-256 (file and text) are in the csv. A reader of the patch has
  only those hashes for them.
- The ring-10 and ring-11 vector files (4 files) are in `.cache/` as well;
  the csv has their hashes.
- This note.

`src/stage3_merge_survey.py` and the survey csv files are not changed:
`git diff main --stat -- src/stage3_merge_survey.py
"results/stage3_merge_survey_*"` prints nothing, and `git status --short`
names neither. When this was written, part of the list above was not
committed yet: this note and `results/exact_z_r12/` were untracked, and
`src/stage3_exact_z.py` (the witness fallback) and
`results/stage3_exact_z_r12.csv` had changes that were not committed.
`git diff main --stat` then listed 14 files: the two modules, the four csv
files and the 8 ring-9 files. A patch has to be cut after those are
committed. `.cache/` is not tracked: the tracked `.gitignore` has the line
`.cache/`. In this worktree `.cache` is a link to the shared folder, which
that line (directories only) does not cover; there the line `.cache` in
`.git/info/exclude` of the main checkout keeps it out.

## Repeating the checks from the stored files

Ring 9, all 8, without any solver and without `.cache/`:

    python -m src.stage3_exact_z check 9

It prints eight lines "EXACT, as in the row" and "ring size 9: 8 rows;
checked 8; all checked rows as stored". It needs numpy only. One
configuration with every condition on its own line:

    python -m src.check_exact_z 9 7

The ten ring-12 files:

    python -m src.stage3_exact_z check 12

In a tree without `.cache/` this checks the 10 files of
`results/exact_z_r12/` and names the 165 it has no files for (42 s there,
from `attempts.md`). With the cache present it checks all 175. One at a time:

    python -m src.check_exact_z 12 99

For this note the last command was run for each of the ten: ten times
"EXACT", each with the hash of its row and "survey csv: equal"; 48 s
together (from the session, no log kept; a single one took 6 s to 7 s by
`attempts.md`). Without `.cache/rounds_r12.npz` the checker says that Ext was not
compared with the survey's.

## The review: attempts to make the checker accept false input

From `attempts.md` and the logs named.

- An independent verifier was written in pure Python with `Fraction`s, with
  its own enumeration of colourings, partitions, B and Ext. It agrees with
  the checker on all 8 ring-9 files, on ring 10 (9, 35), ring 11 (41) and
  ring 12 (20, 600; and 175 while it was certificate only: both said "not
  proved").
- Mutation runs with two seeds, 2,811 and about 11,000 trials: no false
  accept. The only disagreement: denominator and all entries negated, which
  is the same rational vector. The checker rejects it by its stated rule
  "denominator > 0"; the verifier accepts it.
- Tried without finding anything: values that wrap around in 64, 32 or 8
  bits; empty blocks; exchanged blocks; files swapped between
  configurations; tokens that are not integers; split files with different
  Z_0.
- The checker's own `selftest` on real ring-12 files: 99 (24 broken
  versions) and 131 (33 broken versions), every one rejected
  (`.cache/logs/b7_selftest12_99_final.log`, `b7_selftest12_131_final.log`;
  35 s and 37 s). Also on 413 and on ring 9 (7, 38).

A vector for another configuration is always rejected, but at "Z_0 lies
inside N", which is a weak reason. With Z_0 cut down to the other N it
failed at "y >= 0 on N" in every case tried. No theorem says it must.

## Defects found and fixed

From `attempts.md`. All were in the code of this brief.

1. "Witness not needed" was printed when no file was read. Fixed.
2. A survey row without a verdict (244, 428, 429, 452) would have given exit
   status 2, "contradicts the stored verdict". Empty columns are now named,
   not compared; a filled column that differs still gives 2.
3. `selftest` raised an error when Z_0 is empty. Fixed; shown with made-up
   input. No configuration on record has an empty Z_0.
4. The comparison of Ext with the cache was skipped silently when the cache
   was missing. A line now says so.
5. A batch could hang after a worker was killed. Each configuration now runs
   in its own process; a killed one is counted as "no answer" and the same
   command takes it up again. Tried with `kill -9` at ring 11.
6. A failed second run left the old file with a row that did not describe
   it. The file that is there is now judged again and the row says so.
7. An exception after the checker's verdict could hide a good file. Fixed.
8. Denominators were cut short in the csv. They are written in full, and
   `check RING` compares them.
9. A resumed run trusted the stored record. A record now counts only if the
   text hash of its file is the recorded one.
10. A single-process timing in the first report (600: 92 s, 575 MB) could
    not be reproduced (113 s, 789 MB).

Two mistakes of handling: the first start of the final reruns used a shell
without `time` and wrote only an error; they were started again. The
ring-9, 10 and 11 dense solves rewrote the tracked files
`results/stage3_merge_survey_r{9,10,11}_other.csv`; those were restored with
`git checkout`, and `git status` shows no survey file as changed.

## The cache of brief 6

It survived. `.cache/outside_zero_r12/` holds 175 `.dense.npz` files written
between 01:38 and 03:56 UTC on 17 December, before this brief. No dense
solve was repeated at ring 12. Dense solves were run for ring 9 (all 8),
ring 10 (9, 35) and ring 11 (41, 49), at 15:26 UTC on 18 December (file
times); all complete.

## Not done

- No run on a real Windows machine. The imports and `check 9` were tested
  with `fcntl`, `resource`, python-flint and scipy blocked, and the process
  code under the `spawn` start method (ring 9, two workers).
- The pivots are chosen modulo a single prime. If the prime misled, the
  exact solve or the checker would fail; none did. This affects only the
  search for vectors, not the check.
- There is no lock against two batches running on the same ring size at the
  same time.
- Rings 10 and 11: two configurations each. The other 29 and 79 have no
  dense answer in the cache and were not tried. Their Z is floating point
  only.
- Ring sizes 13 and 14 are not part of this.
- After `keep`, a later `redo=all` of a kept configuration writes to
  `.cache/` and leaves the copy in `results/` as it is; `keep` has to be run
  again. The checker looks in `results/` first.
- The large witness denominators were left as they are.
- `src/stage3_merge_survey.py` was not changed, and the four survey rows
  without a verdict were not filled in.
