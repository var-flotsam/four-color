# Exact forced-zero sets for every ring size up to 12, and a ring-13 probe (2026-12-21)

**This milestone was chosen by the session. No brief set it.** There is no
"brief 8" text in `notes/cloud-briefs.md`. The request was to keep going and
to decide where to make progress. Two open items of
`notes/cloud-exact-z.md` (brief 7) were taken up:

- "Rings 10 and 11: two configurations each. The other 29 and 79 ... were
  not tried. Their Z is floating point only." Rings 6, 7 and 8 had no exact
  check at all. So the exact check was extended from rings 9 and 12 to every
  ring size up to 12.
- "Ring sizes 13 and 14 are not part of this." No estimate existed for
  ring 13. One was measured here, on two configurations.

Branch `brief-8`, cut from the tip of `brief-7` (commit `4533847`). The patch
applies on top of brief 7's patch, not on `main` alone.

**Result in one paragraph.** No contradiction was found. Every configuration
of ring size 6 to 12 now has a set Z that passes the exact checker
`src.check_exact_z`: 302 of 302. At rings 6, 7, 8, 10 and 11 that is 119
configurations, of which 115 are new here; no rounding failed. The merge
counts recomputed from the exact Z equal the survey csv in every row of
rings 6 to 11. A second verifier, written separately, accepts all 127 vector
files of rings 6 to 11. Ring 13 was probed on 2 of its 194 configurations:
both came out exact, but the floating-point solve does not run as written
(it is killed for lack of memory), and with a changed solve the measured
times extrapolate to several days for the whole ring. Ring 13 was **not**
done.

| Ring size | Configurations | Exactly checked | Floating point only | Rounding failed | Not tried | Checked in |
|---|---|---|---|---|---|---|
| 6 | 1 | 1 | 0 | 0 | 0 | this milestone |
| 7 | 1 | 1 | 0 | 0 | 0 | this milestone |
| 8 | 5 | 5 | 0 | 0 | 0 | this milestone |
| 9 | 8 | 8 | 0 | 0 | 0 | brief 7 |
| 10 | 31 | 31 | 0 | 0 | 0 | 2 in brief 7 (9, 35), 29 here |
| 11 | 81 | 81 | 0 | 0 | 0 | 2 in brief 7 (41, 49), 79 here |
| 12 | 175 | 175 | 0 | 0 | 0 | brief 7 |
| 6 to 12 | 302 | 302 | 0 | 0 | 0 | |
| 13 | 194 | 0 in the repository (2 in a probe, see below) | 0 | 0 | 192 | |

Sources: `results/stage3_exact_z_r{6,...,12}.csv` (columns `exact`,
`failed`; `exact` is "yes" in all 302 rows and `failed` is empty in all
302); the number of configurations is the number of rows of
`results/stage3_merge_survey_r{RING}_zero.csv`. The rows for ring 9 and
ring 12 are those of brief 7; their csv files were not touched here. The
count 194 for ring 13 is from `.cache/logs/b8_r13_sizes.log`. Ring 13 has no
survey answer at all, so its 192 are not "floating point only": nothing
exists for them. The two probe results are not in a csv and not in the
patch.

"Exactly checked" has the meaning and the conditions of
`notes/cloud-exact-z.md`, section "What 'exactly checked' means, and what is
trusted". Nothing in that list changed.

Numbers below were computed from the named csv columns, log files and record
files with throw-away snippets. `attempts.md` is the running record in the
session's scratch folder, which is not in the repository. What no file holds
is marked "(from the session)".

## Contradictions: none

Tested in four ways.

- The module's column `survey_csv` is "equal" in all 119 rows of rings 6, 7,
  8, 10 and 11 (and in the 8 rows of ring 9).
- The column `stored_z` is "no stored Z" in all 127 rows of rings 6 to 11.
  The survey stored no sets below ring 12 (`.cache/` has `forced_zero_r12`
  only). So at these rings the exact Z was compared with the survey **by
  counts only**, never set against set. At ring 12 the sets themselves were
  compared (brief 7: 171 "equal", 4 "no stored Z").
- The summary line of each batch log says "contradictions with stored
  answers: 0" (`.cache/logs/b8_exact_r6.log`, `_r7`, `_r8`, `_r10`, `_r11`,
  `b8_exact_r11_70_71.log`).
- For this note, a separate snippet compared, over **all 302 rows**,
  `nonextending`, `z0_size` (against `forced_zero`), `alone`, `safe_merges`,
  `outright`, `with_certificate` and `maximal_with_certificate` of the exact
  csv with the row of `results/stage3_merge_survey_r{RING}_zero.csv`. Rings 6
  to 11: 7, 7, 35, 56, 217 and 567 cells compared, no difference. Ring 12:
  1,201 cells compared, no difference; 24 cells are empty in the survey (the
  six verdict columns of 244, 428, 429, 452, as in brief 7). The index sets
  of the two csv files are the same at every ring. The snippet also hashed
  all 302 vector files: bytes, SHA-256 of the file and SHA-256 of the text
  are as the rows say.

## Counts that follow from the exact Z

"At least one": the configuration has at least one safe merge with all its
target colourings in the exact Z (`with_certificate` > 0). "Alone": Z is all
of N (`alone` = yes). Every "alone" configuration is also in "at least
one". The floating-point line is the same count from
`results/stage3_merge_survey_r{RING}_zero.csv`.

| Ring size | Configurations | At least one, exact | None, exact | Alone, exact | At least one / none / alone, floating point (survey) |
|---|---|---|---|---|---|
| 6 | 1 | 1 | 0 | 0 | 1 / 0 / 0 |
| 7 | 1 | 1 | 0 | 0 | 1 / 0 / 0 |
| 8 | 5 | 3 | 2 | 1 (8) | 3 / 2 / 1 |
| 9 (brief 7) | 8 | 6 | 2 | 3 (12, 38, 324) | 6 / 2 / 3 |
| 10 | 31 | 18 | 13 | 5 (19, 48, 77, 329, 344) | 18 / 13 / 5 |
| 11 | 81 | 48 | 33 | 9 (21, 78, 82, 105, 130, 202, 363, 405, 583) | 48 / 33 / 9 |
| 12 (brief 7) | 175 | 93 | 82 | 10 | 91 / 80 / 10, and 4 without a verdict |
| 6 to 12 | 302 | 170 | 132 | 28 | |

Source: `results/stage3_exact_z_r{RING}.csv`, columns `with_certificate`,
`alone`; the survey csv for the last column.

- At rings 10 and 11 the exact counts and the floating-point counts are the
  same, in every row and in total.
- Outright merges (`outright` > 0): 19 and 77 at ring 10, one merge each;
  none at rings 6, 7, 8, 9 and 11; 99 at ring 12. The survey csv says the
  same.
- These are statements about the set Z and about target colourings. Whether
  a configuration is settled by a lemma is decided in `lemmas/`, not here.

## How the 119 were obtained

Nothing new was written. The steps are those of brief 7.

1. The floating-point answers: `python -m src.stage3_merge_survey other RING
   [workers] check=dense`, the dense two-sided solve of brief 6, at cap 1e4.
   Summary lines of the logs `.cache/logs/b8_dense_r{6,7,8,10,11}.log`:

   | Ring | Configurations | Complete answers | Total time |
   |---|---|---|---|
   | 6 | 1 | 1 | 2 s |
   | 7 | 1 | 1 | 0 s |
   | 8 | 5 | 5 | 0 s |
   | 10 | 31 | 31 | 2 s |
   | 11 | 81 | 79 (not 70, not 71) | 61 s |

   All of these are floating-point verdicts. Every row of those logs says
   "stored Z: none; agree: no stored answer". At ring 10 the answers of 9 and
   35 were read from brief 7's cache: 4 files in `.cache/outside_zero_r10/`
   are dated 18 December, the other 58 are dated 21 December.
2. The rounding and the check: `python -m src.stage3_exact_z RING 3
   store=results`. The worker count 3 is from the session; the log of ring 11
   shows 21 min 48 s of user time in 7 min 8 s. Summary lines of
   `.cache/logs/b8_exact_r*.log`:

   | Log | Configurations | Exactly checked | Not exact | Contradictions | Total time |
   |---|---|---|---|---|---|
   | `b8_exact_r6.log` | 1 | 1 | 0 | 0 | 1 s |
   | `b8_exact_r7.log` | 1 | 1 | 0 | 0 | 0 s |
   | `b8_exact_r8.log` | 5 | 5 | 0 | 0 | 1 s |
   | `b8_exact_r10.log` | 31 (9, 35 read back) | 31 | 0 | 0 | 37 s |
   | `b8_exact_r11.log` | 79 (41, 49 read back) | 79 | 0 | 0 | 428 s |
   | `b8_exact_r11_70_71.log` | 2 | 2 | 0 | 0 | 19 s |

3. `python -m src.stage3_exact_z keep 10 9 35` and `keep 11 41 49` copied
   brief 7's four vector files from `.cache/` to `results/`: "kept 2 of 2 in
   results/exact_z_r10/, 14387 bytes" and "kept 2 of 2 in
   results/exact_z_r11/, 46849 bytes" (`.cache/logs/b8_keep_r10.log`,
   `b8_keep_r11.log`), each with the SHA-256 "as in the row" and "the checker
   on the copy: EXACT". Compared with the committed csv, the rows of 9, 35,
   41 and 49 differ in the column `file` only.

Attempts (column `attempts`). 118 of the 119 rows (114 of the 115 new ones)
needed one attempt per
side in the row order "sparse", or one attempt in all where no witness is
needed (recomputed from the column of the five csv files). The witness is "not needed" in 1, 5 and 9 rows at rings 8, 10 and
11. The exception is 71 (below). No row used the second row order.

D that passed (column `attempts`):

| D | 1 | 10 | 100 | 1,000 | 10,000 | 100,000 |
|---|---|---|---|---|---|---|
| Certificates, ring 10 (31) | 10 | 10 | 6 | 5 | 0 | 0 |
| Certificates, ring 11 (81) | 7 | 28 | 18 | 19 | 8 | 1 |
| Witnesses, ring 10 (26) | 24 | 0 | 1 | 0 | 1 | 0 |
| Witnesses, ring 11 (72) | 62 | 4 | 3 | 2 | 1 | 0 |

At rings 6, 7 and 8 every D is 1, but for one certificate at ring 8 (D 10).

### The two ring-11 exceptions: 70 and 71

Both have 5,665 non-extending colourings. The floating-point statements are
from the record files of the dense solve; copies of the earlier ones are in
the session's scratch folder (`dense11/`), the current ones are
`.cache/outside_zero_r11/70.dense.json` and `71.dense.failed.json`.

- **70.** At cap 1e4 the dense answer placed every colouring (Z_lo 3,280,
  O_lo 2,385) and was rejected by its scale rule only: "O_lo holds against
  certificates with entries up to 1.4e+07 (largest y here 5.5e+07) ... too
  little, the scale rule fails". At cap 1e2 it is complete
  (`.cache/logs/b8_dense_r11_cap1e2.log`). Rounded from that answer: exact,
  Z has 3,280 colourings, one attempt per side.
- **71.** Not complete at any cap tried.
  - Cap 1e4 and cap 1e2: Z_lo 3,280, O_lo 0. The record says of the x made
    zero on Z_lo: "156 of those it named lost: not used". The stored x is 0.
  - Cap 1e6 (`b8_dense_r11_cap1e6.log`): Z_lo 0 and O_lo 0. That run
    overwrote the cached answer with an empty one. Cap 1e2 was then run
    again (`b8_dense_r11_71_cap1e2_again.log`), so the cached answer is the
    one with Z_lo 3,280 again.
  - Rounded with 71 named on the command line (an incomplete answer is
    taken only then). Column `attempts`: "the floating-point answer has no
    witness (x = 0)"; certificate, rows sparse, D 100: passed; witness with
    "x from a linear programme in the kernel of M ... (optimum 0.5 with
    |w| <= 1, 5 variables, 2385 constraints), D 1: passed". This is the
    witness fallback of brief 7 (175, 176, 390). The optimum 0.5 is a
    floating-point number and proves nothing; the witness passes the
    checker, and that is what counts.
  - Result: exact, Z has 3,280 of 5,665 colourings; `with_certificate` 79,
    `maximal_with_certificate` 26, equal to the survey csv. The row's
    `source` reads "dense two-sided cap 100, NOT complete (lower bounds)".
    That describes the input, not the result.

70 and 71 have the same Z size but different merge counts
(`with_certificate` 85 and 79). Whether their sets Z are the same set was
not examined.

Repeating 70 and 71 from nothing needs these extra steps (`cap=1e2`, and
naming 71). The plain batch command skips both. The stored vector files
check without any of it.

## Sizes of the exact vectors

File bytes (gzip), column `file_bytes`; the totals equal the output of
`python -m src.stage3_exact_z sizes RING`.

| Ring size | Files | Least | Median | Most | Total | In `results/` |
|---|---|---|---|---|---|---|
| 6 | 1 | 149 | 149 | 149 | 149 | all |
| 7 | 1 | 293 | 293 | 293 | 293 | all |
| 8 | 5 | 558 | 712 | 910 | 3,760 | all |
| 9 (brief 7) | 8 | 1,461 | 2,488.5 | 2,941 | 18,862 | all |
| 10 | 31 | 3,811 | 7,501 | 10,907 | 222,589 | all |
| 11 | 81 | 14,094 | 25,138 | 39,967 | 2,025,631 | all |
| 12 (brief 7) | 175 | 62,873 | 97,671 | 336,497 | 21,276,728 | 10 files, 1,020,297 bytes |

New vector files in the patch (rings 6, 7, 8, 10, 11): 119 files, 2,252,422
bytes. With ring 9 and the ten ring-12 files, `results/` then holds 137
vector files with 3,291,581 bytes.

Denominators and digits (columns `certificate_denominator`,
`certificate_digits`, `witness_denominator`, `witness_digits`; "digits" of a
vector is the number of digits of its largest numerator):

| Ring size | Certificate denominator, digits | Certificate numerators, digits | Witnesses | Witness denominator, digits | Witness numerators, digits |
|---|---|---|---|---|---|
| 6 | 1 (it is 1) | 2 | 1 | 1 (it is 1) | 2 |
| 7 | 1 (it is 1) | 3 | 1 | 1 (it is 1) | 2 |
| 8 | 1 or 2 (four are 1) | 3 to 5 | 4 | 1 (all are 1) | 2 to 4 |
| 9 (brief 7) | 1 or 2 (seven are 1) | 4 to 6 | 5 | 1 (all are 1) | 2 to 4 |
| 10 | 1 to 6 (eight are 1) | 5 to 10 | 26 | 1 in 24 rows (20 are 1); 9 and 12 in two | 3 to 16 |
| 11 | 1 to 8 (seven are 1) | 5 to 13 | 72 | 1 to 4 in 65 rows (53 are 1); 16 to 44 in seven | 2 to 48 |

The witnesses with a denominator of more than three digits:

| Ring | Configuration | Witness denominator, digits | Witness numerators, digits | Free columns | File bytes |
|---|---|---|---|---|---|
| 10 | 328 | 9 | 12 | 94 | 4,779 |
| 10 | 327 | 12 | 16 | 90 | 5,596 |
| 11 | 40 | 4 | 8 | 93 | 15,220 |
| 11 | 124 | 16 | 20 | 365 | 18,809 |
| 11 | 47 | 18 | 23 | 427 | 19,815 |
| 11 | 116 | 26 | 30 | 480 | 24,468 |
| 11 | 334 | 27 | 31 | 484 | 24,541 |
| 11 | 342 | 27 | 31 | 349 | 28,288 |
| 11 | 330 | 44 | 48 | 314 | 37,211 |
| 11 | 404 | 44 | 48 | 314 | 39,967 |

They are valid, only not small. As at ring 12, the large denominators are on
the witness side, where the kernel is large (`free_columns`).

## Times and memory

Per configuration, from the csv columns. The rows of 9, 35, 41 and 49 are
from brief 7's runs.

| Ring size | `seconds`: least / median / most | Sum of `seconds` | `peak_mb`: least / most |
|---|---|---|---|
| 6 | 1.4 | 1.4 | 47 |
| 7 | 0.2 | 0.2 | 48 |
| 8 | 0.2 / 0.3 / 0.4 | 1.6 | 48 |
| 10 | 1.1 / 3.6 / 4.7 | 107.7 | 64 / 73 |
| 11 | 8.4 / 16.7 / 21.5 | 1,317.4 | 156 / 215 |

Ring 11 by stage (sums): pivots 526.2 s, choice of D 109.2 s, exact solves
620.8 s, checker and merge counts 45.1 s.

The ring-10 batch ran while the ring-11 dense solve was using four
processes (from the session; the two logs were last written in the same
minute). Its seconds are inflated: brief 7 measured 1.1 s for 9 and 35
alone, the median here is 3.6 s. Wall-clock times are in the tables of the
section before. All the runs of rings 6 to 11 together took about ten
minutes (the logs are dated 16:02 to 16:13 UTC).

Rechecks of the stored files with the checker only (`.cache/logs/
b8_check_r{6,...,11}.log`, the `real` line): 0.2 s, 0.2 s, 0.3 s, 0.6 s,
3.4 s and 26.4 s for rings 6 to 11.

Machine: 4 cores (`nproc`), 15 GB by `free -g`, read when this note was
written. Python 3.13.18, numpy 2.5.3, scipy 1.18.1, python-flint 0.9.0,
printed by the interpreter when this note was written. The shell commands of
the session together have a lower memory limit, 14,338,207,744 bytes
(13.35 GiB); `attempts.md` has it from the cgroup file and from the kernel's
message at the kill described below.

## Checks of the result

**`check RING`.** Each log `.cache/logs/b8_check_r{RING}.log` ends with
"ring size RING: N rows; checked N; all checked rows as stored", with N = 1,
1, 5, 8, 31, 81 for rings 6 to 11, and has N lines "EXACT, as in the row".
Ring 12 was **not** run again here.

**The checker's selftest**, one file per ring and two at ring 11
(`.cache/logs/b8_selftest_{6_1,7_2,8_24,9_12,10_327,11_71,11_330}.log`):
each ends with "selftest: every broken version was rejected". Times 0.8 s to
6.3 s. The other 120 files of these rings had no selftest.

**The independent verification.** A second verifier was written for this
milestone, in the session's scratch folder (`v/verify.py`; it is not in the
patch). By `attempts.md`: it has its own parser (zlib, strict decimal
integers, the `end` line required) and its own checks with Python integers.
It imports nothing from `src.check_exact_z` or `src.stage3_exact_z`. It
shares these inputs with the checker: `relation_matrix`, `extendable_ids`,
`parse`, and for the merge counts `safe_partitions` and
`proper_noncrossing`.

| Ring | Rows in the exact csv | Rows in `_zero.csv` | Files in the folder | Verified exact | Rejected | Missing | Discrepancies |
|---|---|---|---|---|---|---|---|
| 6 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| 7 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| 8 | 5 | 5 | 5 | 5 | 0 | 0 | 0 |
| 9 | 8 | 8 | 8 | 8 | 0 | 0 | 0 |
| 10 | 31 | 31 | 31 | 31 | 0 | 0 | 0 |
| 11 | 81 | 81 | 81 | 81 | 0 | 0 | 0 |

Sources: rings 10 and 11 from `.cache/logs/b8_verify_r10.log` and
`b8_verify_r11.log` (1.7 s and 13.0 s). Rings 6 to 9 were run in the
foreground and no log was kept; their line is from `attempts.md` ("1, 1, 5,
8, 31, 81 files exact; 0 rejected; 0 missing; 0 discrepancies"). The row
counts and file counts of rings 6 to 9 were counted again for this note.

"Discrepancies" compares the verifier's own values with the exact csv row
(verdict, `z0_size`, `nonextending`, `alone`, bytes, both SHA-256,
denominators, digits, the four merge counts) and with the `_zero.csv` row
(from `attempts.md`).

Broken input: the verifier's mutation script ran on 9 files (6/1, 7/2, 8/24,
9/12, 10/19, 10/327, 11/70, 11/71, 11/330). Its two output files in the
session's scratch folder (`v/mutations_small.txt`, `v/mutations_large.txt`)
have 177 lines "rejected" and 9 lines "ACCEPTED", the nine unchanged files.
No broken version was accepted.

What the verification does not establish: that B, Ext, the configuration
data and the list of safe merges are right (they are shared inputs); the
exact Z against a stored survey set (none exists below ring 12); ring 12;
the csv columns `source`, `rank`, `free_rows`, `free_columns`, `attempts`,
the time columns and `peak_mb`; mutations of the other 118 files.

## The ring-13 probe

**Verdict.** On the two configurations tried, ring 13 looks within reach of
the exact method, but not of the code as it stands, and not quickly; for the
ring as a whole that is an extrapolation from 2 of 194, not a measurement.
Measured: the dense floating-point solve
as written is killed for lack of memory on this machine; with two lines
changed it runs; the rounding module and the checker run unchanged; both
configurations tried came out exact. Extrapolated from those two: the 194
configurations would take roughly 4 to 19 days of serial run time on this
machine. Two configurations are a thin basis; the extrapolation could be
wrong in either direction. Nothing of ring 13 is in the patch.

The two configurations were chosen before any run (`attempts.md`): 603 has
the fewest extending colourings of the ring (6,581), 596 the median number
(7,452).

### Measured

Sizes (`.cache/logs/b8_r13_sizes.log`, `b8_r14_sizes.log`, `b8_r13_ext.log`,
`b8_r14_ext.log`):

| | Ring 13 | Ring 14 |
|---|---|---|
| Ring colourings | 66,430 | 199,291 |
| Partitions | 11,298 | 30,537 |
| B as int8 | 751 MB, built in 6.5 s, peak 764 MB | 6,086 MB, built in 55.1 s, peak 5,887 MB |
| Ones in B | 14,766,388 (1.97 %) | 81,657,656 (1.34 %) |
| Ones per row: least / median / most | 80 / 197 / 1,428 | 136 / 362 / 7,752 |
| Configurations | 194 | 137 |
| Vertices of the free completion | 21: 93, 22: 85, 23: 13, 24: 2, 25: 1 | 22: 5, 23: 85, 24: 34, 25: 12, 26: 1 |
| Extending colourings, examples | 6,581 (603), 7,452 (596) | 13,902 (613), 17,971 (502), 29,464 (317) |

For all 194 ring-13 configurations the number of extending colourings
computed here equals the number stated in the data file
(`b8_r14_ext.log`, last line). `attempts.md` gives 11,561 (518) as the
largest at ring 13.

Prerequisites (`.cache/logs/b8_r13_prereq.log`), one process:

| Step | Time | Peak |
|---|---|---|
| Ext of all 194 configurations | 24.4 s | 60 MiB |
| `kempe_orbits(13)` | 0.4 s | 132 MiB |
| the rounds file for ring 13 | 41.1 s | 157 MiB |

Ext of one configuration takes 0.1 s to 0.2 s (`b8_r13_ext.log`). The three
files were written to `.cache/b8_probe_r13/`, not under the names the
modules read. No module builds `rounds_r13.npz` for one ring alone (from the
session); a scratch script did it.

The dense floating-point solve (`two_sided`), one process:

| Run | Outcome (floating point) | Total | SVD of B on Ext | Interior point | Peak |
|---|---|---|---|---|---|
| 603, function as written | **killed by the kernel for lack of memory**; the last line of the log is at 158 s with 9,936 MiB | none | 129.5 s | not reached | above the limit of 13.35 GiB |
| 603, sparse variant | complete; one round at cap 1e4; Z_lo 939, O_lo 58,910 | 656 s | 162.6 s | 28 iterations, 444 s | 8,883 MiB |
| 596, sparse variant | **not complete** ("lower bounds only"); Z_lo 24,696, O_lo 34,282, undecided 0; "the scale rule fails" | 2,115 s | 131.6 s | 199 iterations, "ipm iteration limit", 1,849 s | 11,466 MiB |

Sources: `.cache/logs/b8_r13_dense_603_as_written.log`,
`b8_r13_dense_603_sparse.log`, `b8_r13_dense_596_sparse.log`. That the first
run was killed by the kernel, and not by the session's own guard, is from
`attempts.md`; the log simply stops. Per iteration: median 16.6 s (603) and
8.8 s (596).

- The "sparse variant" is the source of `two_sided` with two lines replaced
  in a scratch driver, so that the part of B on N is a scipy sparse matrix.
  As written, that part is a dense float matrix of 59,849 x 11,298 x 8
  bytes = 5.41 GB, and its transpose is made a second time.
- The variant was compared with the function as written on 23
  configurations of rings 6 to 12 (`.cache/logs/b8_variant_test.log`): the
  same Z_lo, the same O_lo and the same complete / not complete in 23 of 23
  (22 complete, and 244 at ring 12 not complete in both). The floating-point
  vectors y differ, by up to 1.01e6 where the largest y is 5.10e6 (244). The
  two largest took 26.6 s against 27.7 s (370) and 219.4 s against 226.4 s
  (244).
- For 596 the first y failed its residual test (3.1e-04, "not used"); the y
  "moved onto G^T y = 0" passed (2.7e-08, "used"). The answer is of the kind
  of 244, 428, 429 and 452 at ring 12: everything placed, rejected by the
  tolerances.
- The peak of 596 by the process's own counter (11,466 MiB) is above what
  the outside watcher saw (11,114 MiB, polling every second). The watcher
  would have killed above 11,444 MiB. So the peak was about 22 MiB above the
  guard's limit: the run exceeded the limit this session had set and was not
  stopped only because the one-second poll missed the peak. The guard failed
  here; it did not protect the run.

The exact rounding and check (`exact_z` unchanged, cache paths redirected),
one process each:

| | 603 | 596 |
|---|---|---|
| Outcome | **exact** | **exact** |
| Input | complete dense answer | the dense answer that was not complete |
| M, rows x columns | 7,520 x 11,298 | 32,148 x 11,298 |
| Rank / free columns | 7,155 / 4,143 | 11,153 / 145 |
| Row pivots | 538.2 s | 741.2 s (sparse), 653.1 s (large y) |
| Column pivots | 185.3 s | 244.6 s, 239.2 s |
| One exact solve | 262.5 s, 261.8 s | 885.1 s, 871.8 s, 886.2 s, 863.3 s, 925.9 s |
| Exact solves run | 2 | 5 |
| The checker on the file | 12.0 s | 12.4 s |
| Seconds: pivots / choice of D / solves / checks / total | 723.7 / 5.7 / 524.6 / 19.9 / 1,281.0 | 1,879.0 / 19.5 / 4,436.8 / 36.4 / 6,379.1 |
| Peak | 5,267 MiB | 7,276 MiB |
| Certificate | sparse, D 10; denominator 10; numerators 6 digits | large y, D 10^4; denominator 312 digits; numerators 317 digits |
| Witness | sparse, D 10^8; denominator 316 digits; numerators 320 digits | sparse, D 1; denominator 2; numerators 6 digits |
| File bytes (gzip) | 1,714,437 | 3,578,333 |
| Exact Z | 939 of 59,849 | 24,696 of 58,978 |
| `safe_merges` / `with_certificate` / `outright` | 9,341 / 0 / 0 | 6,540 / 0 / 0 |

Sources: `.cache/logs/b8_r13_exact_603.log`, `b8_r13_exact_596.log`, the
records `.cache/b8_probe_r13/exact_z_r13/{603,596}.json`. `attempts.md`
gives other digit counts for the long denominators in two places (322, then
316 for 603; 318 for 596); the numbers in the table were counted from the
record files for this note.

- **596 needed the second row order.** In sparse order the certificate
  failed at D = 10^10, 10^16 and 10^22, each time at "y >= 0 on N", on 972,
  973 and 973 colourings. In the order "large y" it passed at the first D.
  This is the pattern of 347 at ring 12.
- 603 was judged a second time by the checker alone, every condition on its
  own line, all "ok" (`.cache/logs/b8_r13_check_603.log`), including "Ext
  computed here = Ext in .cache/rounds" against the probe's rounds file. 596
  was judged once, inside its run.
- Both lines say "survey csv: no row" and "no stored Z". There is nothing at
  ring 13 to compare with. The exact Z of 596 settles an answer that the
  floating-point tolerances had rejected.
- The run of 596 took 106 minutes, past a 90-minute mark the session had
  set itself, by choice (`attempts.md`).

### Extrapolated

Everything in this part is arithmetic on the two measured configurations.
Nothing in it was run.

| | Per configuration | 194 configurations |
|---|---|---|
| Dense, all like 603 | 656 s | 35.4 h |
| Dense, all like 596 | 2,115 s | 114.0 h |
| Exact, all like 603 | 1,281 s | 69.0 h |
| Exact, all like 596 without the three failed certificate attempts and the second pivots | 2,734 s | 147.3 h |
| Exact, all like 596 as it ran | 6,379 s | 343.8 h |

- The 2,734 s is the sum of four measured stages of 596 (741.2 + 244.6 +
  885.1 + 863.3: one pass of pivots and two solves). No run took that time.
  For 596 itself the cheapest path that passes was not measured: its
  certificate needs the "large y" pivots, its witness was solved with the
  sparse ones.
- Dense plus exact, one after the other: 104 h at the least (35.4 + 69.0),
  458 h at the most (114.0 + 343.8). That is about 4 to 19 days. A middle
  figure, the mean of the two dense times and the 2,734 s, is 74.7 h + 147.3 h
  = 222 h, about 9 days.
- Workers. Measured peaks: 8.7 and 11.2 GiB (8,883 and 11,466 MiB) for the dense solve, 5.1 and
  7.1 GiB for the rounding, under a limit of 13.35 GiB. So one dense process
  at a time, and one rounding process at a time unless both are small ones;
  dense and rounding cannot overlap. The table assumes that. The dense solve
  used 4 threads of the linear-algebra library (from the session).
- Scaling of the exact solve between the two: 885.1 s at rank 11,153 against
  262.5 s at rank 7,155 is an exponent of 2.74 in the rank.
- Vector files: 1.7 MB and 3.6 MB each, against a median of 0.1 MB at ring
  12. For 194 files that is 0.33 GB to 0.69 GB.
- Risk that cannot be put in numbers: one of the two dense answers was not
  complete. It did round to an exact Z. Two samples say nothing reliable
  about how many of the 194 will.

Ring 14, by size ratios only: 3.0 times the colourings and 2.7 times the
partitions of ring 13. B alone took 5,887 MB at its peak (measured). The
part of B on N as a dense float matrix would be about 181,320 x 30,537 x 8
bytes = 44 GB for configuration 502. At the measured exponent a
solve would cost about 2.7^3 = 20 times ring 13. Nothing was run at ring 14
beyond the sizes. On this machine it is out of reach with this method; that
is an extrapolation, not a measurement.

### Defects found at ring 13

None of these was fixed. No module was edited.

1. **`two_sided` runs out of memory at ring 13.** There is no Python error:
   the kernel kills the process. The cause is the line
   `Bn, Bf = B[non].astype(float), B[fr].astype(float)` and the dense
   transpose made after it (5.41 GB each at ring 13). Building both as scipy
   sparse matrices is enough; the probe did that in a copy of the function.
2. **`_dense_workers` assumes 2.5 GB per worker from ring 12 on.** By its
   code it would start 4 workers on this machine. One ring-13 worker needs
   8.7 to 11.2 GiB. (Read from the code; the batch was not started.)
3. **The iteration limit of the interior-point solve was reached on 596**
   (`maxit=200` in `_dense_ipm`; it is not an argument of `two_sided`). Such
   an answer is "not complete", and the batch of `stage3_exact_z` takes it
   only when the configuration is named.
4. **Peak memory with the change is still 11.2 GiB** (11,466 MiB) for 596. `attempts.md`
   places it in the step that moves y (SVD with copies). A configuration
   with a larger Z_lo may go over the limit. Not tested.
5. **`exact_z` repeats a failure that does not depend on D.** After "y >= 0
   on N" failed at D = 10^10, it tried 10^16 and 10^22 in the same row
   order: two exact solves, 871.8 s + 886.2 s = 1,758 s, for the same
   failure. Going to the other row order at once would save that.
6. **The session's first memory guard did not work.** It polled from a
   thread inside the process and printed nothing during the SVD
   (`attempts.md`). Later runs used a watcher outside the process.

No fixed size and no integer overflow was met. With two configurations,
that is "not met", not "there is none".

### Where the probe's files are

`.cache/b8_probe_r13/` (`sets_r13.npz`, `kempe_r13.npz`, `rounds_r13.npz`),
`.cache/b8_probe_r13/outside_zero_r13/` (the two dense answers; their json
files carry an entry "probe") and `.cache/b8_probe_r13/exact_z_r13/` (the
two vector files and records). They are not in the patch. The scratch
scripts (`sizes.py`, `ext13.py`, `prereq13.py`, `dense13.py`, `exact13.py`,
`variant_test.py`, `watch.sh`) are in the session's scratch folder. Nothing
was written to the names the survey and the rounding module read, so a later
run at ring 13 starts clean.

## Failures and handling mistakes, on record

- The ring-13 dense solve as written was killed by the kernel (above).
- The memory guard failed once (above).
- 71 at cap 1e6 overwrote a usable cached answer with an empty one; cap 1e2
  was run again.
- The dense runs rewrote the tracked files
  `results/stage3_merge_survey_r{6,7,8,10,11}_other.csv`. They were restored
  with `git checkout --` after each run, ring 11 three times (from the
  session). When this note was written, `git diff --stat --
  "results/stage3_merge_survey_*"` printed nothing.
- **The running record of the first stage is missing.** `attempts.md` in the
  session's scratch folder begins with the ring-13 probe and says of itself
  that its first write may have overwritten an earlier file. It has no
  entries for the dense and exact runs of rings 6 to 11. For those, this
  note rests on the csv files, the logs and the cache records only.
- The module replaced `.cache/outside_zero_r11/70.dense.failed.json` by
  `70.dense.json` when cap 1e2 succeeded, and overwrote the cached files of
  71 at each cap (from the session). Nothing in `.cache/` was deleted by
  hand. The earlier files of 70 and 71 are copied in the session's scratch
  folder (`dense11/`).

## What is in the patch

- `results/stage3_exact_z_r6.csv`, `_r7.csv`, `_r8.csv` (new).
- `results/stage3_exact_z_r10.csv`, `_r11.csv` (29 and 79 new rows; the rows
  of 9, 35, 41, 49 changed in the column `file` only).
- `results/exact_z_r{6,7,8,10,11}/`: 119 vector files, 2,252,422 bytes.
- This note.

No code changed: `git diff --stat HEAD -- src` prints nothing.
`src/check_exact_z.py` and `src/stage3_exact_z.py` are as in brief 7.
`notes/log.md`, `README.md` and `lemmas/` are untouched, and so are the
survey csv files and the csv files of rings 9 and 12. `python -m
src.test_reducibility` printed `ok` (`attempts.md`).

## Not done

- Ring 13: 192 of 194 not tried; the two tried are in `.cache/` only.
- Ring 14: sizes only.
- Ring 12 was not checked again. Its 165 vector files outside `results/`
  are still in `.cache/exact_z_r12/` only, as in brief 7.
- The exact Z of rings 6 to 11 was compared with the survey by counts, not
  set against set: the survey stored no sets there.
- The dense answers of rings 6 to 11 are in `.cache/` and in the logs only.
  The `_other.csv` rows that the dense runs wrote were not kept.
- Why 71's dense answer has no witness at any cap was not examined.
- No run on a real Windows machine. No code changed, so brief 7's statement
  on this stands as it was.
- The large witness denominators were left as they are.
- The defects listed for ring 13 were not fixed.
- `src/stage3_merge_survey.py` and the survey csv files were not changed.

## Repeating the checks from the stored files

All vector files of rings 6 to 11 are in `results/`. The checks need numpy
only: no solver, no `.cache/`, no python-flint.

    python -m src.stage3_exact_z check 6
    python -m src.stage3_exact_z check 7
    python -m src.stage3_exact_z check 8
    python -m src.stage3_exact_z check 9
    python -m src.stage3_exact_z check 10
    python -m src.stage3_exact_z check 11

Each prints one line "EXACT, as in the row" per configuration and ends with
"ring size RING: N rows; checked N; all checked rows as stored" (N = 1, 1,
5, 8, 31, 81). Ring 11 took 26 s here, the others under 4 s. These runs had
`.cache/` present; without `.cache/rounds_r{RING}.npz` the checker says that
Ext was not compared with the survey's.

One configuration with every condition on its own line, for example the
exception at ring 11:

    python -m src.check_exact_z 11 71

Exit status 0 means that everything holds. This command printed "EXACT" and
"survey csv: equal" in the session (from the session; no log kept).

Ring 12 as in `notes/cloud-exact-z.md`:

    python -m src.stage3_exact_z check 12

In a tree without `.cache/` it checks the ten files of
`results/exact_z_r12/` and names the 165 it has no files for.
