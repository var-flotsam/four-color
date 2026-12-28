# Kempe closure started from Ext and the exact forced-zero set Z (ring sizes 6 to 11)

Run 2026-12-22 on branch `brief-10-shybrid` (cut from `brief-9`). Code:
`src/stage3_hybrid_closure.py`. Table: `results/stage3_hybrid_closure.csv`
(127 rows; the columns are explained in the docstring of the module).
The work was reviewed the same day by a second pass with its own code; what
that found and what was changed is in "Review" near the end.

## The question

Counting identities (L004) and the Kempe-chain closure (`src/reducibility.py`)
have so far been used separately. This note measures what happens when the
closure is started from a smaller set: the non-extending colourings *minus*
the colourings that the identities force to zero.

Notation, for a configuration K with ring size r: Ext = ring colourings that
extend into K; N = the others; C′ = the largest consistent subset of N; Z =
the colourings κ of N for which some y with Bᵀy = 0, y ≥ 0 on N has y(κ) > 0
(known exactly for all 127 configurations: `results/stage3_exact_z_r{6..11}.csv`,
all rows `exact = yes`). New here:

    M_Z = the largest consistent subset of N minus Z.

## The argument (NOT a lemma of the repository)

This is written out so that the numbers can be read. It has not been through
`lemmas/`, nobody has checked the proof, and nothing below is a claim that
any configuration is disposed of.

Let T be a minimal counterexample in which K appears, H the outside graph,
n(κ) the number of 4-colourings of H that give the ring the colouring κ, and
S = {κ : n(κ) > 0}.

1. S is not empty (H is smaller than T).
2. S contains no colouring of Ext (it would combine with a colouring of K).
3. S contains no colouring of Z: for κ in Z take y as above; by Theorem A of
   L004, 0 = y · n = Σ over N of y n, every term is ≥ 0, so y(κ) n(κ) = 0 and
   n(κ) = 0. (This is the step inside the proof of Theorem B of L004.)
4. S is consistent. This is the fact from Robertson, Sanders, Seymour and
   Thomas, *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997),
   (3.1), p. 8, with (3.4), p. 10 and 11 of the authors' copy, which allow
   repeated ring positions, in the vertex language of L001. It is **taken from
   the literature**, not proved in this repository; the repository's Setting
   for L004 lets two ring positions be the same vertex of H, and that the
   statement is used correctly in that case would have to be written out before
   this became a lemma.
5. So S lies in M_Z, and M_Z is not empty.
6. If τ is a safe merge (L004, Theorem B(c) and Lemma C), H with the blocks
   of τ merged has a 4-colouring, so S contains a colouring constant on τ.
   Hence: **if no colouring of M_Z is constant on some safe merge τ, K cannot
   appear in T.** With M_Z replaced by C′ the same sentence uses chains and a
   merge and no identity; with "all colourings of N constant on τ lie in Z"
   it is Theorem B(c) and uses no chains.

So M_Z empty would be an argument with identities and chains and no contract;
"no colouring of M_Z constant on τ" is one with identities, chains and a
merge.

## What was computed, and what is trusted

Everything is exact: sets of integers and the closure iteration; no solver,
no floating point.

- **Trusted inputs, shared with the rest of the repository:** B
  (`relation_matrix`); Ext and the standard rounds (`.cache/rounds_r{r}.npz`,
  compared against `extendable_ids` by `src.check_exact_z` when Z was
  checked); the list of safe merges (`safe_partitions` of
  `src.stage3_merge_survey`, the function `src.check_exact_z` uses); the
  Kempe orbits (`.cache/kempe_r{r}.npz`); the sets Z (the vector files in
  `results/exact_z_r{r}/`; this run did not re-check certificate and witness,
  it required `exact = yes` and the recorded SHA-256 of each file).
- **Colouring ids.** Positions in `canonical_colorings(r)` everywhere: rows of
  B, the `z0` line of the vector files (docstring of `src/check_exact_z.py`),
  keys `3·id + split` of the orbits, entries of the rounds file. Tested on all
  127: Z inside N as the rounds file gives N; |N|, |Z|, and the numbers of
  safe merges, outright merges and merges with all targets in Z equal the
  stored rows of `stage3_exact_z_r{r}.csv`.
- **What the closure code treats as the start.** `closure_profile`
  (`src/stage2_closure.py`) and `maximal_consistent` (`src/reducibility.py`)
  use their argument `extendable` only to set the starting set to "all
  colourings except these"; so passing Ext ∪ Z computes M_Z. Both were run on
  every configuration and agree with each other and with the module's own
  per-colouring version (`closure_detail`).
- **Regression.** `python -m src.stage3_hybrid_closure regress`: the plain
  closure of all 127 configurations equals `results/stage2_closure.csv` (a,
  b, rounds, kempe_lines, sizes) and the rounds file: 1/1, 1/1, 5/5, 8/8,
  31/31, 81/81.
- **Second computation of the orbits.** `verify` builds every orbit from the
  definition in L001 with its own code (`orbit_table`; 221, 861, 3,739,
  15,828, 69,640, 305,767 orbits for r = 6..11) and tests for the plain and
  for the hybrid closure of every configuration that (1) each removed
  colouring has a split all of whose orbits contain a colouring of the start
  or one removed in an earlier round, and (2) the set left is consistent.
  127 of 127 hold for both. A test with three kinds of wrong input (scratch
  script, log `b10_hybrid_negtest.log`) was rejected each time. This part of
  `verify` shares with the main computation only the list of colourings, Ext
  and Z.
- **Second computation of the lines** (added after the review).
  `lines_by_definition` counts the certificate lines of every colouring from
  the orbits of `orbit_table` and the rounds alone: the least number of
  orbits of a split, over the splits no orbit of which lies in the set at
  the start of the round of removal. It uses neither `closure_profile` nor
  `pattern_counts` (the Catalan table). For all 127 configurations it equals
  `closure_detail` colouring by colouring, for the plain and for the hybrid
  closure, and the four line columns of the csv equal its sums.
- **Second computation of the merge columns** (added after the review).
  `merges_by_definition` lists the safe merges with the reference rule
  `partition_is_safe` (`src.stage3_small_identities`; the survey uses pair
  tables in `safe_partitions`) and tests "constant on the merge" on the
  colourings themselves instead of reading a column of B. All twelve merge
  columns of the csv (counts, the two merges named, the three minima) are
  the same for 127 of 127. The rule for "safe" itself (`merge_is_safe`,
  `surely_distinct`) is shared and trusted.
- **Third computation of the sets, by the reviewer** (scratch code, not in
  the repository): orbits built from noncrossing partitions of the runs of a
  colour pair, Ext from `extendable_ids` instead of the rounds file, own
  closure loop. |N|, |Z|, |C′|, |M_Z|, |C′ minus Z|, |Z in C′|, both round
  counts and the D/C verdict equal the csv for 127 of 127.

## Results

### 1. M_Z is empty for no C-reducible configuration

For all 49 C-reducible configurations of ring size 6 to 11, M_Z is not
empty. Identities and chains together, without a contract or a merge, settle
none of them. (For the 78 D-reducible ones C′ is empty already, so M_Z is.)

M_Z is smaller than C′ minus Z exactly for the 10 configurations in which Z
meets C′ (if Z misses C′, then C′ itself is a consistent subset of N minus Z
and M_Z = C′):

| Configuration | Ring | \|C′\| | Z in C′ | \|C′ minus Z\| | \|M_Z\| |
|---|---|---|---|---|---|
| 4 | 8 | 154 | 8 | 146 | 110 |
| 15 | 11 | 3,707 | 223 | 3,484 | 3,067 |
| 39 | 11 | 3,830 | 124 | 3,706 | 2,674 |
| 40 | 11 | 3,680 | 177 | 3,503 | 3,085 |
| 49 | 11 | 1,188 | 16 | 1,172 | 1,107 |
| 58 | 11 | 1,377 | 98 | 1,279 | 1,242 |
| 60 | 11 | 2,097 | 94 | 2,003 | 1,978 |
| 123 | 11 | 1,188 | 27 | 1,161 | 1,107 |
| 126 | 11 | 1,377 | 88 | 1,289 | 1,242 |
| 339 | 11 | 2,340 | 14 | 2,326 | 2,296 |

For the other 39 C-reducible configurations every colouring of Z is removed
by the plain closure anyway, and M_Z = C′. Totals over the 49: |C′| 64,798;
|C′ minus Z| 63,929; |M_Z| 61,768.

### 2. Merges with no constant colouring in M_Z

Counts of safe merges per configuration are in the csv (`merge_outright`,
`merge_in_z`, `merge_off_c_prime`, `merge_off_m_z`, `merge_new`).

- **Four C-reducible configurations have safe merges that work only with Z
  and chains together** (`merge_new`: not outright, not all targets in Z, and
  some constant colouring in C′): 4 (2 merges), 15 (4), 39 (24), 40 (1).
  For **4 and 40** there is no merge of any of the other three kinds, so for
  these two the combination gives something none of the separate tools
  gives; 15 and 39 already have merges with no constant colouring in C′ (5
  and 7), found here too (next point).
  - Configuration 4 (ring 8), merges 2~5~7 and 1~3~6: 18 colourings constant
    on the merge; 2 extend, 5 are in Z, the other 11 are removed by the
    closure started from Ext ∪ Z in rounds 1 to 5 (2 of the 11 are in C′).
  - Configuration 40 (ring 11), merge 1~4~7~10: 108 constant; 4 extend, 18
    in Z, 86 removed in rounds 1 to 6 (26 of them in C′).
  - The full list with these numbers for 4, 40, 15, 39:
    `.cache/logs/b10_hybrid_newmerges.log` (scratch script `newmerges.py`).
  - How many chain lines such an argument needs for one merge (only the
    removals the constant colourings depend on) was **not** computed.
- **Seen on the way, with chains only (no identity):** 34 of the 49
  C-reducible configurations have a safe merge with no constant colouring in
  C′. Of these, 18 are among the 33 C-reducible configurations with no merge
  certificate. By step 6 of the argument with C′ in place of M_Z this is a
  chain argument with a merge in place of RSST's contract. As far as a search
  of `notes/` and `lemmas/` shows it has not been looked at before; it is a
  by-product here and deserves its own check (in particular of step 4).
- With M_Z: 36 of the 49 C-reducible configurations have a safe merge with no
  constant colouring in M_Z (the 34 and configurations 4 and 40). **13 have
  none:** 29, 34, 36, 328 (ring 10) and 52, 60, 124, 330, 334, 336, 339, 342,
  404 (ring 11). For these the least number of colourings of M_Z constant on a
  safe merge is 2, 4, 2, 2, 2, 2, 2, 2, 8, 3, 4, 4, 2 (in the order 29, 34,
  36, 52, 60, 124, 328, 330, 334, 336, 339, 342, 404), the same as for C′.

### 3. The 50 configurations with no merge certificate

The module finds 50 configurations with no safe merge that is outright or
has all its targets in Z, as the log entry of 2026-12-14 (0, 0, 2, 2, 13, 33
by ring size); here they are 17 D-reducible and 33 C-reducible. Column
`least_outside_z`: the least number of colourings of N minus Z constant on a
safe merge. Over the 50 it ranges from 1 (configuration 54, merge
1~8~10 2~4 5~7) to 33 (116 and 334); it is 2 for 4, 6, 32, 58, 123, 403,
427. Per configuration (with the merge, and the same minimum for C′ and for
M_Z) in the csv. Of the 33 C-reducible ones, 20 have a merge with no constant
colouring in M_Z (18 already with C′; 4 and 40 only with M_Z) and 13 have
none (the list above). For the 17 D-reducible ones C′ is empty and the
question is empty too.

### 4. Certificate lines

"Lines" as in `src.stage2_closure`: a removed colouring costs Cat(k) lines for
the cheapest split that is valid in the round in which it is removed. In the
hybrid closure the colourings of Z cost nothing in this count; **the identity
certificate that puts them in Z is not counted** (one vector with |N| relevant
entries and one sum per column of B, per configuration), so the two totals
are not prices of complete proofs.

| | Configurations | Plain lines | Hybrid lines | Drop | Rounds, plain / hybrid (sums) |
|---|---|---|---|---|---|
| D-reducible | 78 | 4,376,332 | 1,534,224 | 2,842,108 (65 %) | 628 / 339 |
| C-reducible | 49 | 2,775,334 | 1,487,425 | 1,287,909 (46 %) | 558 / 386 |

By ring size, D-reducible: 45 → 40 (r = 6), 191 → 92 (7), 3,604 → 1,277 (8,
four configurations), 29,090 → 8,718 (9), 419,184 → 158,133 (10),
3,924,218 → 1,365,964 (11).

- **D-reducible:** the line count drops for all 78. For 18 of them Z = N and
  no chain line is left (these are the configurations with an identity
  alone). The smallest relative drops: configuration 25 (9 %), 1 (11 %; Z
  has one colouring), 326 (13 %); the median drop is 63 %.
- **C-reducible:** drops for 47 of 49. It rises for 4 (201 → 405) and 39
  (36,943 → 40,583), because there the hybrid closure removes more
  colourings than the plain one (it goes on to M_Z, which is smaller).
- **The drop comes from leaving Z out of the count, not from cheaper chains.**
  Restricted to the colourings outside Z that the plain closure removes, the
  plain lines are 2,876,870 and the hybrid lines 2,986,917 (D: 1,501,012 and
  1,534,224; C: 1,375,858 and 1,452,693): slightly *more* with Z, in 71
  configurations more, in 35 fewer. Reason: with Z in the start set a
  colouring is removed in an earlier round, and it is priced with the splits
  valid in that round, of which there are fewer. This is a property of the
  greedy count (cheapest split at the first possible round), not a lower
  bound: a count that lets a colouring wait for a cheaper split was not
  made.
- Rounds: the hybrid closure needs fewer rounds in 105 configurations and the
  same number in 22, never more.

### 5. Where Z sits in the plain closure

Z holds 64 % of N for the D-reducible configurations (193,648 of 302,533
colourings, summed over the 78) and 38 % for the C-reducible ones (92,057 of
244,973). The
colourings of Z leave the plain closure early: the median standard round
inside Z is below the median outside Z in 53 of the 60 D-reducible
configurations that have both kinds (equal in 5, above in 2) and in 35 of the
49 C-reducible ones (equal in 7, above in 7). Median of the medians: 3
against 5 (D), 4 against 6 (C). Columns `z_rounds`, `rest_rounds`
(min median max), `z_surviving`, `rest_surviving`.

## Run times and memory

One process, one thread, the ring-13 batch running beside it.

| Command | Wall time | Peak resident memory |
|---|---|---|
| `regress` (127 plain closures) | 0.9 s | 45 MiB |
| survey, all 127 (first run / second run) | 8 s / 22 s | 62 MiB |
| `verify` rings 6 to 10, sets only (before the review) | 5 s | 65 MiB |
| `verify` ring 11, sets only (before the review) | 57 s | 158 MiB |
| survey, all 127, third run (csv without `seconds`) | 30 s | 62 MiB |
| `verify` rings 6 to 10, with lines and merge columns | 78 s | 65 MiB |
| `verify` ring 11, with lines and merge columns | 559 s | 157 MiB |

The reviewer's own ring-11 orbit build peaked at 256 MiB (reviewer's
figure, scratch code).

Logs: `.cache/logs/b10_hybrid_*.log`. The csv of the first two survey runs
was the same in every column except `seconds`; that column has since been
taken out (see "Review"), and the csv of the third run equals the earlier
ones in all remaining columns.

## Failures and things not done

- `/usr/bin/time` is not installed on the machine; the first command failed
  at once. Memory was measured with `resource.getrusage` in a scratch runner.
- Ring size 12 was not run (not part of this task's memory grant); ring 13
  never.
- Not measured: the chain lines needed for one merge argument alone; a line
  count that is not greedy; the cost of the identity certificates in the
  same unit as chain lines.
- Not checked: step 4 of the argument in the repository's Setting (ring
  positions that coincide in H). No code and no lemma of the repository
  checks it, and the RSST statement it rests on is cited by section only,
  without its number (no network in this session; the paper is not in
  `data/`). Until that is written and checked, the merges of section 2 (for
  4, 40, 15, 39) and the chains-and-merge by-product for 34 configurations
  are candidates, nothing more.
- "Not looked at before" for the by-product rests on a text search of
  `notes/`, `lemmas/` and `README.md` only (by the first pass and again by
  the reviewer); a statement in other words could have been missed.
- Z itself was not re-checked here (certificate and witness); the csv rows
  `exact = yes` and the file hashes were required, nothing more.

## Review (2026-12-22, same day) and what was done about it

A second pass with its own code found nothing that contradicts a number
above (its third computation of the sets is described under "What was
computed"). Its points, and the answer to each:

1. *The hybrid line counts had no second computation* (`closure_detail`
   repeats `closure_profile`, so their agreement proved nothing). Stands.
   Added `lines_by_definition` to `verify`; 127 of 127 agree colouring by
   colouring, plain and hybrid, and with the four line columns of the csv.
2. *Merge columns confirmed by the reviewer for 19 configurations only.*
   Stands. Added `merges_by_definition` to `verify`; all twelve merge
   columns agree for 127 of 127.
3. *A fourth new file, `notes/cloud-shybrid.md`, where three were asked
   for.* Stands. It repeated this note in short and has been removed; a copy
   is in the session's scratch folder.
4. *Three reported checks had no log.* Stands. Run again with logs:
   `b10_hybrid_negtest.log` (true data accepted, three wrong inputs
   rejected), `b10_hybrid_test_reducibility.log` (`ok`),
   `b10_hybrid_exact_z_check8.log` (`5 rows; checked 5; all checked rows as
   stored`). The scratch scripts now find the worktree from any folder.
5. *The `seconds` column made the csv differ on every run.* Stands. The
   column is gone (the time is printed per configuration); the other 33
   columns of all 127 rows are unchanged from the earlier csv.
6. *The candidates rest on the unproved step 4, cited without a statement
   number; "not examined before" rests on a text search.* Stands as a
   statement of what is open; it cannot be mended by computation. The
   wording under "Failures and things not done" now says so in full.

After these changes: `regress` 127 of 127 as stored; survey rerun, csv as
before apart from the removed column; `verify` 127 of 127 (rings 6 to 10
and ring 11 run separately); import of the module with `fcntl` and
`resource` blocked succeeds. Logs `b10_hybrid_run3.log`,
`b10_hybrid_regress2.log`, `b10_hybrid_verify2_r6to10.log`,
`b10_hybrid_verify2_r11.log`.

Still resting on one computation only: the columns `z_rounds` and
`rest_rounds` (min, median, max of the standard rounds inside and outside
Z; the rounds themselves are confirmed by `verify`, the three statistics
were computed once). Still trusted and shared: Z, the rule deciding which
merges are safe, the list of configurations and the D/C verdicts. No
negative test was made of the two new functions; they are compared for
equality with the first computation.

## How to repeat

    python -m src.stage3_hybrid_closure regress    # 1-3 s
    python -m src.stage3_hybrid_closure            # 10-30 s; writes results/stage3_hybrid_closure.csv
    python -m src.stage3_hybrid_closure verify     # about 11 min, of which ring 11 takes 9; 157 MiB

`cache=DIR` reads `kempe_r{r}.npz` and `rounds_r{r}.npz` from another folder
(used here: a scratch folder with links to the shared cache). The module
writes only the csv (`out=FILE` to put it elsewhere).
