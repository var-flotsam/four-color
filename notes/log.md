# Research log

Newest entries at the top. Record what was tried, what was learned, and which
approaches turned out to be dead ends, so no one repeats them.

## 2026-12-28 (late night) — Cloud bundle "cloud-39-shorter": L003 and L005 counted, second proofs for 2, 5 and 8, draft L028; held

**What came back.** `cloud-39-shorter.bundle`, two commits on top of bundle 38. It builds on
L027, so it is on the local branch `adopt-L027` and not merged. No configuration is new:
with that branch coverage would still be 57 of 633 and the machine-checked tally 48.

**What was learned.**
1. *L003 and L005 are above the limit of 60 by List:* 97 things to check for 2, 81 for 5, 95 for
   8. For the identities of L005 the count needed an interpretation.
2. *2, 5 and 8 have short lists* in L027: 14, 21 and 14 by List, 18, 33 and 35 word by word.
3. *For the 26 configurations with only long tables for whole families* the search found no list
   within 60 as lists are counted now; the nearest is 491 with 62.
4. *Draft L028, not adopted:* two shorter ways to write a list. If a row "centre" counts as one
   thing, 11, 26, 78, 98, 333, 491 and 572 are within 60; if each leg counts, only 78, 98, 491.
5. A proof in words for a whole family was hardly looked for (the cloud session says so).

**Checked here, on that branch:** `count_older_lemmas`, `check_lemma_L027`, `test_lemma_L027`,
`write_lemma_L027 check`, `lemma_identities check`, `check_third_search`, `test_third_search`,
`check_nets`, `test_nets`, `check_ring12`, `make_overview check` and `test_overview` pass.
Read by the assistant, not by a person: L028, sections 1 to 3 with the proofs of Lemmas 17 to
19, and the page of 5; no false step found.

**Coverage.** Unchanged, 7 of 633.

**Open.** (1) Does the limit of 60 hold, and for L003 and L005 too? With L027 no coverage would
depend on those two. (2) Does a row "centre" of L028 count as one thing, or one for each leg?
(3) Do long tables for whole families count as readable (26 configurations)?

## 2026-12-28 (night) — Cloud bundle "cloud-38-L027": a lemma with 27 short lists, held for the collaborator

**What came back.** `cloud-38-L027.bundle`, four new commits on top of bundles 35 to 37:
the lemma L027 (short lists), one page for each of 27 configurations, a page of 45 lemmas on
parts, a checker, a damage test, and the program that writes the pages.

**Held, not merged.** It is on the local branch `adopt-L027`, which contains the adoption of
L025 and L026 too, for L027 rests on L025. With all three, coverage would be 57 of 633 and
the machine-checked tally 48. The cloud's text says 6 there: it counts by the older rule,
corrected in the first entry of 2026-12-28.

**The limit.** The 27 count as readable only by the rule "at most 60 things to check by the
count List", which the cloud session reports as decided by the collaborator; not confirmed
here. By the stricter count Word by word they have 35 to 238, and only 3, 4 and 25 are
within 60.

**Checked here, on that branch:** `check_lemma_L027`, `test_lemma_L027` (21475 changes to the
pages, 401 accepted, all of them true texts by its second way), `write_lemma_L027 check`,
`check_lemma_L025`, `test_lemma_L025`, `check_lemma_L026`, `test_lemma_L026`,
`check_foundation`, `check_ring12`, the `check` of L005 and L006, `make_overview check` and
`test_overview` pass.
Read by the assistant, not by a person: sections 1 to 10 of L027 with the proofs of Lemmas
11 to 16; no false step found. Of the 27 pages only that of configuration 3 was looked at.

**Coverage.** Unchanged, 7 of 633.

**Open.** (1) A person has to read L025, L026 and L027. (2) Does the limit of 60 hold, and
does it apply to L003 and L005, which have tables that were never counted this way?

## 2026-12-28 (evening) — Cloud bundles 35 to 37: four lemmas corrected, L026 prepared, a zip with the second search

**What came back.** `cloud-35-lemma-fixes` (2 commits), `cloud-36-L026` (3 commits),
`cloud-37-log` (a log entry drafted by the cloud session), and `second-search-lists.zip`
(26 files, SHA-256 `2d519326…fa7`).

**Merged: the two commits of cloud-35.** L001, L004, L005 and L006 now say correctly what
they take from RSST. L004 had used without a reference that the ring vertices lie in order
round the hole; it names RSST's (3.4) now and shows the step from there. RSST omit the
proofs of (3.3) and (3.4). No theorem, certificate or coverage changed.

**Held for the collaborator: the adoption of L026** (odd fans and HexTail; new are 324 and
622). It is on the branch `adopt-L026`, which contains the adoption of L025 too. With both,
coverage would be 30 of 633 and the machine-checked tally 64. The cloud's draft says 15
there: it counts by the older rule, corrected in the entry of 2026-12-28.

**Checked here.** On the corrections: the `check` of L003 (`lemma_certificates`), L005 and
L006, `check_lemma_L004`, `check_small_identities`, `make_overview check`,
`test_reducibility` and `test_overview` pass. Read by the assistant, not by a person: the
new argument in L004, and Part II of L026 (Theorem B); no false step found.

**The zip.** It is the record of the second search of L023, section 11. Its derivations of
326, 368 and 567 are the ones stored in `results/case_steps_second/`. It also has the full
texts of 17 shorter candidates, all above 60 by List (the nearest is 78 with 64), and of 26
and 33 with their known counts. All three checkers in it accept all three texts here, and
the short damage test ran without an error. No configuration is new within 60, so nothing
is counted. The zip is not in the repository and has to be kept.

**Reported by the cloud session, not confirmed here.**
- The collaborator let the cloud session choose which proposal is adopted first, and set the
  limit for a readable list at 60 by the count "List" of L012. By "Word by word" only 9 of
  the 47 lists found are within 60.
- Dead ends: merges inherited from a smaller configuration (0 of 39 at ring size 11, 0 of 83
  at 12, where one was needed); by the strict count no proof with one merge and added edges
  can be within 60 at ring size 11 or above.
- A lemma with the 27 other lists within the limit is being written in the cloud.

**Coverage.** Unchanged, 7 of 633.

**Open.** (1) A person has to read L025 and L026. (2) The two certificate zips of L007 have
not been delivered. (3) The count in L021b.

## 2026-12-28 (later) — Cloud bundle "cloud-34-L025": proposals mended against the RSST paper; the adoption of L025 held for the collaborator

**What came back.** `cloud-34-L025.bundle`, four commits. The first mends the two
proposals and several drafts after a comparison with page images of RSST's paper. The
other three make the proposal on short walks the lemma L025 (coverage 7 to 28).

**Merged: the first commit only.** Coverage stays 7 of 633. The adoption is on the branch
`adopt-L025`, checked and ready. The bundle's notes say that adoption is the
collaborator's decision, and nobody has recorded one.

**Checked here.** With the mends: `check_proposed_walks`, `check_proposed_lemmas`,
`check_foundation`, `check_ring12`, `check_merge_chains`, `check_wheels`,
`check_merge_walk`, `check_odd_fans`, `make_overview check`, `test_reducibility`,
`test_foundation`, `test_proposed_walks`, `test_proposed_lemmas` and `test_overview` pass.
`check_foundation_lists` still refuses one count in L021b (242 here, 233 in the text).
Read here (by the assistant, not by a person): sections 1 to 6 of the text on short walks,
that is, the foundation with Lemmas 1 to 9; no false step found.

**Reported, not checked here.** That (2.1), (3.3) and the definitions agree with the
paper: automated readers of the cloud session compared them; no person has. They also ask
for corrections to adopted lemmas, which are not in the bundle.

## 2026-12-28 — Cloud bundle "cloud-11-to-33": ring 13 complete, drafts L007 to L024, two lemmas proposed for adoption

**What came back.** `cloud-11-to-33.bundle`, 59 commits on b05c212: 377 files, about
123,000 lines, no written brief. Exact ring-13 rows, a rewritten `notes/cloud-briefs.md`,
drafts L007 to L024 with checkers, two proposals in the form of a lemma, and an overview.

**Checked here.**
- `results/stage3_exact_z_r13.csv`: 194 rows, 194 different configurations, all exact; 49
  with a merge identity, two of them (395, 396) alone. No vector file came with it.
- Every new checker (`check_*`) accepts its draft, but for one item below.
- All new damage tests (`test_*`) pass, but for `test_foundation_lists` (below); so do
  `test_reducibility` and `make_overview check`.
- Read by hand: `notes/proposed-lemma-odd-fans.md`, sections 1 to 9 (Theorem A). No false
  step found. Part II was not read, nor was any other draft in full.
- Added lines scanned: no private details; no network calls. `merge_chain_search.py`
  compiles and runs a C++ search program; it was not run here.

**Not in order.**
- `check_foundation_lists`, and `test_foundation_lists` with it, refuse the text of L021b:
  it says that 233 of 480 random triangulations have ring vertices that share an image;
  here it is 242, for each of five runs with different hash seeds. The checks on the lists
  and on the triangulations themselves pass. Cause not found. The damage tests of that
  file therefore did not run here.
- `check_odd_fans` needs `PYTHONUTF8=1` on Windows when its output goes to a file.
- `merge-chains-rings-12-14.zip` (484 certificates of L007) and
  `merge-chains-ring-14-before.zip` are named in the notes but were not in the bundle.
- The bundle changed `CLAUDE.md`: cloud sessions may read the public `main`, and write
  their account in a note of their own. Not taken over; the collaborator decides.
- The repository is public on GitHub; earlier notes and sessions took it to be private.

**Correction: the machine-checked tally is 80, not 24.** The entry of 2026-12-21 (later)
said that configurations with a merge identity are settled only with a further reducer
argument. That is wrong: in Theorem B(c) of L004 the safe merge is the reducer. Counted
now: a safe merge with all targets in the exact Z, or none needed; vector file here; not
covered. Rings 8 to 12: 1, 6, 16, 48, 9.

**The ring-13 remark of 2026-12-23** (none of the first 35 has a merge identity) did not
carry over to the ring: 49 of 194 have one.

**Coverage.** Unchanged, 7 of 633. The drafts are not adopted.

**Related work.** The public repository `github.com/jepatti/four-color` reports proofs,
checked by Lean, of the fan and wheel families that several drafts treat. Its statements
came first and are credited in the drafts. It was not built or checked here.

**Open.** (1) Adoption of the two proposals: the text has to be read by the collaborator,
and (2.1), (3.3) and the definitions compared with the RSST paper, which no session has
opened for them. (2) Vector files of rings 12 (165) and 13 (194). (3) The count in L021b.

## 2026-12-23 — Cloud patch "brief-10" (no brief written): 35 ring-13 rows, a second checker, nine side tasks

**What came back.** First a `brief-10.patch` cut off at exactly 1,000,000 bytes (in
commit 11 of 23); nothing was merged from it and the partial branch was deleted at the
user's word. Then `brief-10.patch.gz`: 32 commits, 29 new files, changes to
`src/stage3_exact_z.py` and `src/stage3_merge_survey.py`, twelve notes. No brief was
written; the cloud session set the tasks. `notes/cloud-brief-10-integration.md` says how
the pieces were joined.

**Checked here (all with the merged code).**
- Applies on `main`; scan of the added code: no network or shell calls, no top-level
  `resource`/`fcntl`; the one file removal is a test's own temporary file.
- All new and changed modules import on Windows. `test_reducibility`: ok.
  `test_verify_exact_z`: ok (246 cases). `float_modular` self-test: 40 matrices as
  python-flint. `stage3_z_sets selftest`: ok.
- `stage3_exact_z check R`, R = 6 to 11: 127 files, all "EXACT, as in the row".
- The new second checker, `verify_exact_z all R` for R = 8, 9, 10, 11: 125 files
  judged, 125 passed, no difference from the csv rows (ring 11 in 12 s).
- `stage2_degrees_four verify`: both four-edge contracts hold (side conditions, and
  none of the 11,442 / 11,498 surviving colourings extends).
- `stage3_vertex_merges check 8` and `check 10`: 64 and 7 certificates re-checked.
- `results/stage3_exact_z_r13.csv`: 35 rows, all `exact` = yes, none with a merge
  certificate, none "alone"; 6 come from dense answers that were not complete.

**Reported by the cloud session, not checked here.**
- Ring 13: the batch runs from the brief-9 tree. 460 and 457 first failed for lack of
  memory in the witness fallback, then (460) through a badly conditioned kernel basis;
  after a new interior-point fallback with pivot columns by pivoted QR both are exact
  (`notes/cloud-witness-ring13.md`, `cloud-lpmem.md`). No ring-13 vector file is in
  the repository, so none of the 35 rows can be re-checked here.
- Rounding made faster for rings up to 12 (float64 modular pivots, p-adic lifting):
  ring 11 in 125 s against 1,317 s, all 127 files of rings 6 to 11 byte for byte as
  stored (`cloud-roundspeed.md`). Dense solve with lower peak memory, same numbers
  (`cloud-densemem.md`).
- The non-reproducible witness of 175, 176 (ring 12) is explained and fixed by an
  exact kernel basis (`cloud-repro.md`); the new code gives other (exact) files for
  175, 176 and 390 than the tracked rows, which were left as they are.
- Symmetry checks on the 302 exact sets: 0 failures; 69 pairs with equal or nested
  sets (`cloud-z-sets.md`).
- Closure started from Ext and Z, rings 6 to 11 (`cloud-hybrid-closure.md`): M_Z is
  non-empty for all 49 C-reducible configurations, so identities plus chains alone
  settle none; Z meets C' in 10 of them; configurations 4 and 40 get a safe merge that
  works only with both tools together. The argument is written out there but is NOT a
  lemma; step 4 rests on the literature and on a case not yet written out.
- Degree-lowered configurations: the two open ring-12 cases (from 23 and 83) have
  4-edge contracts; four ring-13 cases are still open (`cloud-degrees-four.md`).
- Small certificates over all maximal merges (`cloud-cert-search-merges.md`): at ring
  10, 821 merges of the 16 configurations without a small certificate each have an
  integer vertex certificate of 589 to 655 entries with 10 to 30 digits; no small one
  found, but the solver search ran for 43 of the 821 only. Ring 9: configuration 27
  has a certificate of 92 entries (stored: 114).

**Tallies.** Unchanged: coverage 7 of 633, machine-checked only 24. Nothing in this
patch is a lemma.

**Open.**
1. Ring 13: 159 of 194 still to come; vector files must come back to be checkable.
2. Ring-12 vector files: still only 10 of 175 here.
3. Configurations 4 and 40 are candidates for a lemma that combines identities and
   chains; the argument needs writing and checking in `lemmas/`.
4. `test_reducibility` needs two `.cache` files in a fresh clone (older fault).
5. Two older modules still fail to import on Windows
   (`stage3_identity_rewrite_r10.py`, `stage3_shared_identities.py`).

## 2026-12-22 — Cloud patch "brief-9" (no brief written): ring 13 made runnable; one configuration (603) exact in the cloud

**What came back.** `brief-9.patch`, one commit: changes to
`src/stage3_merge_survey.py`, `src/stage3_exact_z.py`, `src/stage3_grouping.py`, the
note `notes/cloud-ring13-runnable.md`, and `results/stage3_exact_z_r13.csv` with one row
(603). No brief was written for it; it follows the defects listed by the ring-13 probe.

**What changed (by the note).** `two_sided` uses sparse copies when a dense one would
exceed 2 GB (so only from ring 13; rings up to 12 take the old path); worker memory by
ring size; `maxit=` on the command line; `exact_z` no longer repeats a failure that
does not depend on D; `prepare RING` builds the inputs; `run RING` does one dense solve
and one rounding at a time, each under a memory limit of its own, and can be resumed.

**Checked here.**
- The patch applies on `main`; `src/check_exact_z.py` (the checker) is untouched.
- Scan of the added code: no network or shell calls; `resource`, `fcntl`, `signal` are
  imported inside functions; the only processes it stops are the steps it started.
- All four modules import on Windows; `python -m src.test_reducibility` prints `ok`.
- `python -m src.stage3_exact_z check R` for R = 8, 9, 10, 11 with the new code: 5, 8,
  31, 81 files, all "EXACT, as in the row". `check 13`: "no vector files here" for 603.

**Reported by the cloud session, not checked here.**
- 603 from end to end with the repository's commands: exact, Z has 939 of 59,849
  colourings, no merge with certificate; 2,249 s, peak 8.9 GiB. Its vector file
  (1.7 MB) is only in the cloud session's `.cache/`, so the row cannot be re-checked
  here.
- Regression: 31 dense solves on rings 6 to 12 give bit-for-bit the same answers as
  before on the default path; rounding redone for rings 8, 9, 10 and 14 configurations
  of ring 12 gives the same Z everywhere.
- Found on the way: at ring 12, recomputing 175 and 176 gives other vector files than
  the tracked ones (still exact, same Z); the fallback witness is not reproducible.
  347's floating-point verdict flips with the solver path; its sets do not.
- The `run` command's guards were tested with tiny limits only; no ring-13 process has
  hit a limit.

**Unclear in the note.** It says in bold that the ring-13 batch was not started, and
later that "the whole ring was started with `memory=12.2`". One of the two is wrong, or
the batch was started after the first sentence was written. Asked the user.

**Tallies.** Unchanged: coverage 7 of 633, machine-checked only 24.

**Open.** As on 2026-12-21, and: the ring-13 batch (several days); 596 was not run
again with the new code; the 603 vector file is not in the repository.

## 2026-12-21 (later) — Cloud patch "brief-8" (no brief written): forced-zero sets exact for every ring size 6 to 11, all re-checked here; ring-13 probe

**What came back.** `brief-8.patch`, one commit, no code: 119 vector files
(`results/exact_z_r{6,7,8,10,11}/`), csv rows for rings 6, 7, 8, 10, 11, and the note
`notes/cloud-exact-z-small-rings.md`. No brief 8 exists in `notes/cloud-briefs.md`: the
cloud session was told to keep going and chose two open items of brief 7 itself.

**Checked here (exact, repeatable from the repository).**
- The patch touches only `notes/` and `results/`; applied cleanly on `main`.
- `python -m src.stage3_exact_z check RING` for RING = 6, 7, 8, 10, 11: 1, 1, 5, 31 and
  81 files, every one "EXACT, as in the row" (ring 11 took 24 s). With ring 9 (brief 7)
  that is all 127 configurations of ring size at most 11.
- csv tallies recomputed: 302 rows over rings 6 to 12, `exact` = yes in all, `failed`
  empty in all; merge identity for 1, 1, 3, 6, 18, 48, 93 (170 in all); no reducer
  needed ("alone") for 0, 0, 1, 3, 5, 9, 10 (28 in all). These equal the note.

**Reported by the cloud session, not checked here.**
- The exact counts at rings 10 and 11 equal the floating-point survey in every row.
  Below ring 12 the comparison was by counts only (the survey stored no sets).
- A second verifier written in the session (not in the patch) accepts all 127 files.
- Configurations 70 and 71 (ring 11) needed special handling (cap 1e2; for 71 a witness
  from a linear programme in the kernel). Their stored files pass the checker here.
- Ring-13 probe on 603 and 596: both exact, but `two_sided` as written is killed for
  lack of memory (a dense 5.4 GB matrix, made twice); with a sparse variant it runs.
  Extrapolation from two configurations: 4 to 19 days for all 194, one process at a
  time. Six defects are listed in the note; none is fixed. Ring 14: sizes only; B alone
  is 6 GB, judged out of reach with this method on that machine.
- The session's running record for the rings 6 to 11 stage was lost (overwritten).

**Tallies.** Coverage unchanged: 7 of 633. Machine-checked only goes from 9 to 24: the
rule of this morning (exact certificate in the repository, no reducer needed, not
covered by a lemma) now also applies to 12, 38, 324 (ring 9; their files have been here
since brief 7 and were missed in the first count), 48, 329, 344 (ring 10) and 21, 78,
82, 105, 130, 202, 363, 405, 583 (ring 11).

**Open.**
1. The 165 ring-12 vector files are still only in the cloud session's `.cache/`.
2. Ring 13 needs the memory fix in `two_sided`, the worker rule and the iteration limit
   before a batch can run; then days of machine time. No brief written yet.
3. Configurations with a merge identity (170) are settled only together with a reducer
   argument (L004 Theorem B(c)); they are in neither tally.
4. `lemmas/L004-counting-relations.md` still does not mention rings 10 to 12.

## 2026-12-21 — Cloud result for brief 7: the forced-zero sets at ring size 12 are exact (175 of 175 in the cloud; 10 re-checked here)

Patch `brief-7` from the cloud session (3 commits), applied cleanly on a
review branch, checked, merged. Full account: `notes/cloud-exact-z.md`.
Code: `src/check_exact_z.py` (the checker), `src/stage3_exact_z.py` (the
rounding). Results: `results/stage3_exact_z_r{9,10,11,12}.csv`,
`results/exact_z_r9/` (8 vector files), `results/exact_z_r12/` (10 vector
files). No new coverage (7 of 633): coverage is decided in `lemmas/`.

**What "exact" means here.** For a configuration and a set Z_0 of
non-extending ring colourings, a file gives an integer vector Y with a
denominator (the certificate: B^T Y = 0, Y >= 0 on the non-extending
colourings, Y > 0 on Z_0) and an integer vector X (the witness: BX = 0 on
the extending colourings, BX >= 0 on the others, BX > 0 outside Z_0). The
checker tests these with Python integers on the 0/1 matrix B; no solver and
no floating point. Both together give Z = Z_0. Taken as given: B
(`relation_matrix`), the configuration data, the set of extending colourings
(`extendable_ids`, an exact search), L004 Theorem B, and the Farkas argument
in the docstring of `outside_zero_attempt`.

**What the cloud run reports.**
- Ring 9: 8 of 8 exact. Ring 10: 2 tried (9, 35), both exact. Ring 11: 2
  tried (41, 49), both exact. Ring 12: **175 of 175 exact.** No rounding
  failed in the end; no contradiction with any stored floating-point answer.
- Where the survey had stored a Z (171 at ring 12), the exact Z is the same
  set, and the merge counts recomputed from it equal the survey csv.
- The four without a verdict are settled: 244 (|Z| = 7,241; 9 safe merges
  with all targets in Z) and 429 (9,478; 2) have a merge identity; 428
  (3,860) and 452 (9,385) have none.
- 175, 176, 390 (no second opinion in brief 6): the certificate came from
  the cached answer, the witness from a small linear programme in a kernel,
  then rounded; both pass.
- Ring 12 as facts about the exact Z: **93 configurations have a safe merge
  with all its target colourings in Z, 82 have none.** 10 need no reducer
  (Z is every non-extending colouring): 98, 99, 100, 109, 236, 383, 391,
  392, 393, 491.
- Method: pivot rows and columns found modulo the prime 2^61 - 1 with
  python-flint, rows ordered sparsest first; the other entries are the
  floating-point vector rounded to 1/D; the pivot entries solved exactly.
  About 3 minutes and 1.1 GB per ring-12 configuration; under two and a
  half hours for all 175 on 4 cores.
- Sizes: certificates mostly have denominators of 1 to 15 digits; 35
  witnesses have denominators of 48 to 165 digits. Files 63 to 336 KB each,
  21.3 MB for ring 12 in all. That is over the 20 MB of the brief, so only
  the ten no-reducer files are in the repository; for the other 165 the csv
  has SHA-256 hashes and the files stayed in the cloud session's cache.
- Review in the cloud: a second verifier written separately in pure Python
  agrees on the files it was run on; about 14,000 mutated files, none
  falsely accepted.
- Dead ends on record in the note: other row orders (denominators of
  hundreds of digits), the sparse order for 347 (failed three times, passed
  with the other order), eight column orders for the witness of 600.

**Checked locally.**
- `python -m src.stage3_exact_z check 9`: 8 of 8 "EXACT, as in the row",
  1 s. `python -m src.check_exact_z 9 7` prints every condition as ok.
- `python -m src.stage3_exact_z check 12`: the 10 stored files, 10 of 10
  "EXACT, as in the row", 39 s; the checker also found the set of extending
  colourings equal to the one in the local `.cache/rounds_r12.npz`.
- The core of the checker (`check_certificate`, `check_witness`,
  `merge_counts`) read: the conditions are the ones stated above, summed
  with Python integers.
- The csv files match the note: 187 rows, all `exact` = yes, `failed`
  empty; ring 12 has 93 / 82 and the ten no-reducer configurations.
- The modules import on Windows; `python -m src.test_reducibility` prints
  `ok`.

**Not checked locally, so resting on the cloud run.** The 165 ring-12
vector files that are not in the repository (hashes only), the 4 files of
rings 10 and 11, and the rounding module itself (which does not need to be
trusted: the checker decides).

**Status, three classes kept apart.**
- *Exact and repeatable from the repository:* Z for the 8 configurations of
  ring size 9 and for the 10 no-reducer configurations of ring size 12.
- *Exact according to the cloud run, files not here:* Z for the other 165
  of ring size 12, and 9, 35, 41, 49.
- *Floating point only:* Z for the other 29 of ring size 10 and 79 of ring
  size 11; rings 6 to 8 were never put through this check. Rings 13 and 14:
  nothing at all.

**What this does and does not give.** For the ten no-reducer configurations
there is now a machine-checked proof that every non-extending colouring has
count zero, hence reducibility with no reducer (L004, Theorem B(a)). It is
not a human-readable proof: each certificate has about 17,000 to 19,000
non-zero entries. Whether such a configuration counts as covered is a
decision for `lemmas/` that has not been taken; 99 is covered already
(L006).

**Open.** (1) Get the 165 vector files out of the cloud (as a second patch
or an archive) so that everything claimed exact can be repeated here.
(2) The same exact check for rings 6 to 8 and the rest of rings 10 and 11
(minutes each). (3) Decided the same day: such certificates do **not** count for
coverage; they go in a separate "machine-checked only" tally in
`README.md` (9 configurations now; rule added to `CLAUDE.md`). (4) Rings 13
and 14.

## 2026-12-18 — Cloud result for brief 6: ring-12 survey now answered for 171 of 175, 145 with a second opinion

Patch `brief-6` from the cloud session (10 commits), applied cleanly on a
review branch, checked, merged. Full account:
`notes/cloud-merge-survey-r12-followup.md`. Code:
`src/stage3_merge_survey.py` (now 1,840 lines). Results:
`results/stage3_merge_survey_r12_zero.csv/.json`, `_other.csv`. No new
coverage (7 of 633). **Everything below is floating point; nothing is exact
and nothing is proved.**

**What the cloud run reports.**
- Regression of the merged file passed: ring 9 `zero` and `other` reproduce
  the committed files, the search re-finds the 12-entry certificate of 77,
  `check_small_identities` passes for all 24. The cloud note says its logs
  for this part were not kept.
- The 148 answers of brief 3 were solved again with HiGHS: the same set Z
  for all 148, now with residuals. Largest equation residual 6.5e-06; 7
  configurations are above 1e-6 (20, 64, 140, 347, 357, 414, 581).
- New second opinion, `other ... check=dense` (function `two_sided`): an
  interior-point method written in the module, not HiGHS, which returns a
  certificate for every colouring it calls forced to zero and a witness for
  every colouring it calls outside, both checked on the 0/1 matrix. It
  agrees with the stored Z for **145 of the 148**, the 7 above included. No
  disagreement in any row. Six of the 145 were complete only at the third
  cap tried.
- No second opinion for 175, 176 (both "has a merge certificate") and 390
  ("none"): the dense method confirms the Z side but found no accepted
  witness for the outside.
- Of the 27 without an answer, 23 now have one from the dense method alone
  (18 with a merge certificate, 5 without). These have no independent check:
  HiGHS never answered for them. 244, 428, 429, 452 remain unanswered.
- The HiGHS cross-check of the 13 from brief 3 was repeated with residuals:
  13 agree. The weaker check suggested in the brief (`check=merges`) was run
  on 16: 4 yes, 12 without an answer; abandoned.

**Ring 12 now (175 configurations).** 91 have a safe merge with a real-valued
certificate (71 cross-checked, 2 not, 18 dense only); 80 have none (74
cross-checked, 1 not, 5 dense only); 4 unknown. 10 need no reducer, as
before.

**Departures from the brief, as the cloud note states them.**
- The session read the brief with `git fetch origin` from GitHub, although
  the rules say not to reach GitHub. So that session did have read access.
  Nothing was pushed.
- The HiGHS `other` was not run on the 135 as asked; the dense check
  replaced it. The `.failed.json` files of the 27 were not deleted and HiGHS
  was not retried on them.
- A defect in the pool size of `other` was found and fixed after the ring-12
  runs; the fix was tried at ring 9 only.

**Weaknesses the cloud note names.** The dense method's tolerances are
choices; a complete answer holds only against opposite vectors up to a
stated size (`x_holds_to`, `y_holds_to`), and for 27 of the 168 complete
answers the margin is below a factor 10; a made-up matrix with forced ratios
near 1e12 fools it. The dense solver is about 900 lines of new numerical
code that nobody outside the cloud session has reviewed.

**Checked locally (light).** Patch scanned (no network or file-deleting code
beyond its own cache markers). The module imports on Windows;
`python -m src.test_reducibility` prints `ok`. The csv files match the
note's counts: 171 answered (148 HiGHS, 23 dense), 91 / 80 / 4, 10 without
reducer; 204 cross-check rows: dense 145 yes, 23 "stored answer is the dense
one", 4 "no stored answer", 3 incomplete; 13 `all` yes; `merges` 4 yes and
12 no answer; `in_both` never non-zero. `other 9 2 check=dense` run here:
8 of 8 complete and equal to the stored Z, 1 s (the rewritten ring-9 csv was
restored, not committed).

**Not checked locally.** Any ring-12 programme; the dense solver's code.

**Open.** (1) An exact (rational) check of at least some certificates and
witnesses: the vectors exist now, with entries up to about 1e7, so this is
the natural way to turn verdicts into facts. (2) 244, 428, 429, 452; 175,
176, 390. (3) Whether the read access to GitHub in the cloud is intended.
(4) Rings 13 and 14: the dense method took one to five minutes per
configuration at ring 12; no estimate exists for 13.
Item 1 is written up as brief 7 in `notes/cloud-briefs.md` (same day).

## 2026-12-16 (later) — Cloud result for brief 3: merge survey at ring size 12, partial and floating point only

Patch `brief-3` from the cloud session. Full account:
`notes/cloud-merge-survey-r12.md`. Code: `src/stage3_merge_survey.py`.
Results: `results/stage3_merge_survey_r12_zero.csv/.json`,
`results/stage3_merge_survey_r12_other.csv`. No new coverage (7 of 633).

**What the cloud run reports (solver verdicts in floating point; nothing exact,
nothing proved).**
- `zero` (the forced-zero set Z) was run for all 175 configurations of ring
  size 12. 148 got an answer, 27 got none: the interior-point solver stopped
  with "no progress". "No answer" is a solver failure, not a verdict.
- Of the 148: 73 have a safe merge with a real-valued certificate, 75 have
  none. 10 of the 73 need no reducer at all (Z is every non-extending
  colouring): 98, 99, 100, 109, 236, 383, 391, 392, 393, 491.
- The cross-check `other` was run for 13 of the 148 and agrees for all 13.
  For 11 more it was stopped without an answer; for 124 it was not run. So
  135 of the 148 answers have no second opinion, and only one of the
  cross-checked configurations (433) is of the kind "no merge has a
  certificate".
- Ring size 13 was not started. The note gives no time estimate better than
  "hours per programme with this solver".
- Code changes: sparse constraint matrix and interior point without crossover
  from ring size 12 on; worker count and configuration list for `zero` and
  `other`; a solver failure is recorded instead of stopping the run; answers
  further than 1e-6 from 0/1 are rejected; subset runs no longer overwrite the
  other rows.

**Known weakness, from the cloud note.** Z is read off as "t > 0.5" from an
interior-point answer. How well that answer satisfies the equations is not
computed or stored, so the cross-check is the only guard, and it covers 13 of
148. On configuration 413 (one of the 27) experiments suggest some colourings
need multipliers above 10,000.

**Applying the patch.** It did not apply on `main`: briefs 1 and 3 both
changed `src/stage3_merge_survey.py` from the same commit (af52d7c). Applied
on af52d7c (clean), then merged with `main`. Two conflicts, both in the usage
text and the command-line block; resolved by keeping brief 3's `zero`/`other`
lines and brief 1's `search`/`vertex` lines. One local fix: the module
imported `fcntl` (Unix only) at the top, which broke `import` on Windows and
with it `stage3_merge_only` and the unit tests; the lock is now skipped where
`fcntl` does not exist.

**Checked locally (light).** The module imports; `python -m
src.test_reducibility` prints `ok`; the csv has 175 rows, 148 answered and 27
"no answer", 73 with a certificate, largest slack 3.8e-07; the cross-check
csv has 13 rows, all "yes". These match the note.

**Not checked locally, and not checked anywhere after the merge.** The linear
programmes themselves. The merged file (brief 1 plus brief 3) has not been
run on any ring size: the cloud's ring-9 regression was done on brief 3's
version alone. A rerun at ring 9 belongs in the next brief.

**Status.** Ring 12: 73 yes, 75 no, 27 unknown, all provisional. Rings 13 and
14 (331 configurations): nothing.

**Open, each needing a brief.** (1) Ring-9 regression of the merged file.
(2) The 27 without an answer (ideas in the cloud note: capped programmes,
looser tolerance, another solver). (3) Cross-check for the other 135, and
store the equation residual with each Z. (4) Ring 13 only after that.
Items 1 to 3 are written up as brief 6 in `notes/cloud-briefs.md` (same day).

## 2026-12-16 — Cloud result for brief 1: longer certificate searches find one more (19); short identities are rare at rings 10 and 11

Patch `brief-1` from the cloud session, applied on a review branch,
re-checked, merged. Full account: `notes/cloud-cert-search.md`. Code:
`src/stage3_merge_survey.py` (entry bound as a parameter, per-search cache,
new `vertex` command). Results: `results/stage3_small_identities.*`. No new
coverage (7 of 633). Brief 3 is still out.

**What the cloud ran.** For the 22 configurations where the short searches of
2026-12-14 had found nothing: 30 minutes each with entries up to 12, then 30
minutes with entries up to 100, one merge per configuration. For the 41
ring-11 configurations never tried: 10 minutes each. Also a new "vertex"
route: compute an exact integer certificate (a corner of the linear
programme, with entries of up to 97 digits) and search for a small one only on
the colourings where that vector is non-zero.

**Results.**
- One new certificate: configuration 19 (ring size 10), merge
  `1~3~5 6~10 7~9`, 66 non-zero entries, largest 3, 60 witnesses, 362 sums.
  It adds nothing to coverage: L006 already covers 19 with 41 extensions and
  no identity.
- Nothing for the other 21 targets, and nothing for any of the 41 further
  ring-11 configurations. So of the 66 configurations at ring sizes 10 and 11
  that have a real-valued merge identity, four have a known small integer
  certificate (19, 77, 82, 105) and 62 have none found.
- New and exact: for all 22 + 41 configurations an integer certificate now
  exists as a checked integer vector, where before there was only a
  floating-point verdict. These vectors are huge (about 600 non-zero entries
  of 10 to 25 digits at ring 10; about 1,600 of 55 to 101 digits at ring 11)
  and are not stored; `vertex` recomputes them.
- Solver verdicts (floating point): for configuration 111 and its merge,
  no certificate with entries up to 100 exists; likewise 325 with entries up
  to 100.

**Local re-check (light).** The new certificate for 19 passes `check_one` of
`src/check_small_identities.py` (1 s; includes the safety of the merge). The
23 earlier certificates in the json are byte-for-byte unchanged, so they were
not re-run here. `test_reducibility` prints ok. Not re-run locally: the
searches, the vertex certificates, and the full `check_small_identities` run
that the cloud note reports (24 of 24 passed there).

**Failures on the cloud side** (details in its note): two runs overwrote each
other's results file once (fixed, replayed from cache); the container was
restarted mid-run (resumed from cache); the solver gave no lower bound in any
failed search, so nothing is known about how small a certificate could be.

**Conclusion.** With one merge per configuration and up to an hour of search,
small integer identity certificates exist for 4 of 66 configurations at ring
sizes 10 and 11, and three of the four are too long to read. Together with
the lift result of 2026-12-15 this closes the "short identity per
configuration" line for these ring sizes as far as these tools go. Still
untried: other merges of the same configurations (only the first listed was
used), which the cloud note says is affordable with the vertex route.

## 2026-12-15 (later) — Cloud results for briefs 2, 4, 5: identity generators to ring 11; rewriting as lifts does not shorten proofs

Patches `brief-2`, `brief-4`, `brief-5` from the cloud session, applied on a
review branch, re-checked, merged. Notes by the cloud session:
`notes/cloud-identity-generators.md`, `notes/cloud-rewrite-77.md`,
`notes/cloud-rewrite-158.md`. Code: `src/stage3_identity_generators.py`
(reworked), `src/stage3_identity_rewrite.py` (rewritten),
`src/stage3_identity_rewrite_r10.py` (new), `src/check_identity_rewrite.py`
(new, written locally). Results: `results/stage3_identity_generators.csv`,
`results/stage3_identity_rewrite*.json/.md`. Experiments; no lemma, no new
coverage (still 7 of 633). Briefs 1 and 3 are still out.

**Brief 2 — where identities come from, ring sizes 4 to 11 (now exact).**

| Ring size | Identities (dimension) | Rank of chord lifts from smaller sizes | New dimensions |
|---|---|---|---|
| 4 | 1 | 0 | 1 |
| 5 | 4 | 4 | 0 |
| 6 | 16 | 15 | 1 |
| 7 | 55 | 55 | 0 |
| 8 | 183 | 182 | 1 |
| 9 | 588 | 587 | 1 |
| 10 | 1,858 | 1,857 | 1 |
| 11 | 5,796 | 5,796 | 0 |

- For every ring size from 4 to 11, every identity is a rational combination
  of chord lifts of five four-term identities (one each of sizes 4, 6, 8, 9,
  10) and those identities themselves. Wherever a dimension is missing, any
  four-term identity of that size fills it.
- Exactness: ranks are computed modulo a prime; the cloud note explains why
  the table is nevertheless exact (matching upper and lower bounds, and for
  "miss exactly one dimension" an explicit integer vector that vanishes on
  every lift). The floating-point table of 2026-12-14 is confirmed.
- No rule for the "new" column (1, 0, 1, 0, 1, 1, 1, 0) is claimed.

**Brief 5 — certificates of 1, 5, 8 as combinations of lifts.**
- Configuration 1 (Birkhoff diamond): 6 lifts with coefficients ±1, 1/2, or 7
  with integer coefficients, against 12 sums. Both numbers are proved
  smallest by exhaustive exact search.
- Configurations 5 and 8: 110 and 123 lifts, against 65 and 83 sums. Found by
  a weak local search; not proved smallest (proved: at least 4).
- Exact (Smith normal form): at ring sizes 6 and 8 every integer identity is
  an integer combination of the generators.

**Brief 4 — certificate of 77 (ring size 10) as a combination of lifts.**
- 85,040 generators; they span all 1,858 identities (exact, modulo a prime
  with matching bounds).
- Best found: 58 lifts with coefficients ±1/8, ±1/4, ±1/2, touching 3,244
  positions, against 176 sums over 12 entries. Not proved smallest. No
  integer combination found.

**Local re-check (light, a few seconds).**
`python -m src.check_identity_rewrite` rebuilds every term of every stored
combination from its written description, without the cloud modules' own
generator code, checks each is an identity, and checks the sum against the
stored certificate in exact fractions: 7 combinations, all ok (1: 6 and 7
terms, twice; 5: 110; 8: 123; 77: 58). Also run: the cloud module's own
`--verify` (ok), `stage3_identity_generators 8` (reproduces the rows for ring
sizes 4 to 8), `test_reducibility` (ok). **Not re-checked locally**: the ranks
at ring sizes 9 to 11, the Smith normal forms, the exhaustive minimality
search for configuration 1, and every solver verdict; those rest on the cloud
runs alone.

**Conclusion, and a dead end.** The idea of 2026-12-14, "replace the list of
sums by a few lifts of four-term identities", works only for the Birkhoff
diamond. At ring sizes 8 and 10 the combinations found are longer than the
sums they would replace and need fractions. The searches were weak, so short
combinations are not excluded, but nothing points to them: the cloud note
reports that the rewriting is not local (generators near a certificate's own
entries do not span it). Treat this line as closed unless a structural reason
for short combinations turns up.

**Housekeeping.**
- `src/stage3_identity_rewrite_r10.py` imports `resource`, which exists only
  on Unix; it cannot be imported on the Windows machine. It is only meant to
  run in the cloud.
- The cloud note for brief 5 says the claims "lifts of the one ring-4
  identity have rank 15 at size 6" and "rank 182 at size 8" were not
  re-verified in that form by brief 5; brief 2 does verify them (rows 6 and 8
  of the table).

**Next steps.**
- Wait for briefs 1 (longer certificate searches) and 3 (merge survey at ring
  size 12).
- Prove the chord-lift statement and the four-term identities by hand, and
  look for the ring-4 identity in Birkhoff–Lewis (1946): the generation
  result is the one finding of this line that might be worth a lemma of its
  own, independent of proof length.

## 2026-12-15 — Work moves to the cloud; rewriting certificates as lifts not finished

Code: `src/stage3_identity_rewrite.py` (new, unfinished). Notes:
`notes/cloud-briefs.md` (new). No results.

- *Rewriting certificates as combinations of chord lifts.* The module builds
  the generators (69 at ring size 6, 2,534 at ring size 8) and checks each
  exactly. A linear programme for the certificates of 1, 5 and 8 returned
  coefficients that are not small fractions (17/90 for configuration 1), so
  nothing was accepted. An integer-programme version was started twice and
  interrupted both times (a restart, then the decision below) before it
  printed anything. **No certificate has been rewritten.**
- *Decision.* The local machine is too small for this project's runs. From
  now on computations go to a cloud session. It has no access to GitHub, so
  it gets the repository as a git bundle and returns patch files. Five briefs
  are in `notes/cloud-briefs.md`: longer certificate searches (rings 10–11),
  identity generators at rings 10–11, the merge survey at ring 12, and the
  rewriting of the certificates of 77 and of 1, 5, 8.
- *Failure on record.* An attempt to start the cloud sessions from the local
  session was refused by the app (the conversation was opened on the parent
  folder, which has no GitHub remote).

## 2026-12-14 (later) — Is there a common pattern in the short certificates? Not in the certificates; one in the space of identities

Code: `src/stage3_identity_generators.py` (new). Results:
`results/stage3_identity_generators.csv` (new). No lemma, no new coverage.
Everything here is experiment; nothing is proved.

**Question.** The three certificates found at ring sizes 10 and 11
(configurations 77, 82, 105) have entries 0 and ±1 only and all merge alternate
ring vertices. Do they follow one pattern that could be stated as a lemma?

**What was tried.**
- *Looking at the certificates themselves* (scratch script, not in the
  repository). The Birkhoff diamond's certificate (configuration 1) is a
  hexagon: its six colourings form a cycle in which neighbours differ at one
  ring vertex (vertices 4, 5, 6, 1, 2, 3 in turn) and signs alternate. The
  certificate of 77 has no such shape: two chains of four colourings and four
  isolated ones. Those of 82 and 105 are irregular as well. Restricted to its
  own non-zero positions, the certificate of 77 is the only identity (so it
  cannot be shortened by dropping entries); for 82 there is a 4-dimensional
  space of identities on its support and for 105 a 2-dimensional one, so those
  two might be shortened. **No common pattern between the three was found.**
- *Looking at where identities come from.* An identity at ring size m can be
  lifted to any larger ring: pick m of the ring vertices, join them by chords
  outside the ring, and apply the small identity to the cycle they form
  ("chord lift"; the argument is in the docstring of the new module, and the
  code checks every lift exactly instead of relying on it).

**Results** (`python -m src.stage3_identity_generators 9`, 40 s).

| Ring size | Identities (dimension) | Rank of chord lifts from smaller rings | New |
|---|---|---|---|
| 4 | 1 | 0 | 1 |
| 5 | 4 | 4 | 0 |
| 6 | 16 | 15 | 1 |
| 7 | 55 | 55 | 0 |
| 8 | 183 | 182 | 1 |
| 9 | 588 | 587 | 1 |

- At ring size 4 there is exactly one identity:
  n(abab) + n(abcd) = n(abac) + n(abcb). (This is probably classical, in the
  line of Birkhoff and Lewis; **not checked against the literature**.)
- The lifts used are those of three four-term identities only, one each at
  ring sizes 4, 6 and 8 (listed in `PRIM` in the module). They span every
  identity at ring sizes 5 and 7 and all but one dimension at 6, 8 and 9.
- The missing dimension is always filled by a four-term identity of the same
  kind: k − k′ − k″ + k‴, where k′ and k″ each change the colour of one ring
  vertex and k‴ makes both changes. There are 1, 5, 12, 21, 32, 45 of these
  at ring sizes 4 to 9. At sizes 4, 6, 8 and 9 every one of them lies outside
  the lifts; at 5 and 7 every one lies inside.
- So, up to ring size 9: **every identity is a combination of chord lifts of
  four four-term identities** (one new one at each of the sizes 4, 6, 8, 9).
- Caveats. Ranks are floating point (the gap between the last non-zero and
  first zero singular value is at least 12 orders of magnitude; printed in
  the csv). "Each lift is an identity" is checked in exact integers. Ring
  sizes 10 and 11 were not run. Other ways of inheriting identities (a new
  outer vertex joined to several ring vertices) were tried in a scratch
  script up to ring size 8 and did not remove the new dimension at sizes 6
  and 8.

**Dead ends.**
- "All identities are spanned by lifts of the ring-4 identity alone": false
  (15 of 16 at ring size 6, 35 of 55 at ring size 7 without extra chords).
- "All identities are spanned by four-term identities of the same ring
  size": false (12 of 16 at ring size 6, 45 of 588 at ring size 9), also when
  whole colour classes are switched instead of single vertices.
- A first version of the lift forgot the factor w for unused colours and
  produced vectors that are not identities; the exact check caught it.
- The pattern "one new identity at each even ring size, none at odd sizes"
  held up to 8 and broke at 9.

**What this is good for, and what not.** It does not shorten any certificate
yet: a certificate with 12 entries may need many lifts to write down. What it
offers is a possible replacement for the 232 (ring 9) to several thousand
(ring 11) sums that have to be checked to see that a vector is an identity:
if a certificate is given as an explicit combination of a few lifts of
four-term identities, each of which has a three-line proof, the check
B^T y = 0 becomes unnecessary.

**Next steps.**
- Express the certificates of configurations 1, 5, 8 and 77 as combinations
  of chord lifts with as few terms as possible, and see whether that is
  shorter than the list of sums.
- Run ring sizes 10 and 11 (one process; the rank computation at ring 11
  needs care with memory).
- Prove the chord-lift statement and the four four-term identities by hand,
  and look the ring-4 identity up in Birkhoff–Lewis (1946).

## 2026-12-14 — Ring 10 and 11: cross-check complete; small integer certificates are rare

Lemma: `lemmas/L004-counting-relations.md` (Covers extended). Code:
`src/stage3_merge_survey.py` (`search`, `other`, `outside_zero` changed).
Results: `results/stage3_merge_survey_r11_other.csv` (new),
`results/stage3_small_identities.*` (25 rows added). No new configuration is
covered; coverage stays at 7 of 633.

**What was done.**
- *Cross-check at ring size 11 finished.* The second programme
  (`outside_zero`) now agrees with the forced-zero set Z for all 81
  configurations, so for all 127 with ring size at most 11.
- *Small integer certificates, ring size 10.* 67 searches of up to 5 minutes
  (18 configurations, up to four merges each, entries bounded by 12).
- *Small integer certificates, ring size 11.* Seven configurations with the
  fewest colourings to dispose of (21, 51, 82, 105, 202, 349, 350), one merge
  each, up to 10 minutes.

**Results.**
- Found: configuration 77 (ring 10), 12 non-zero entries, 44 witnesses, 176
  sums; configuration 82 (ring 11), 58 entries, 96 witnesses, 662 sums;
  configuration 105 (ring 11), 78 entries, 110 witnesses, 908 sums. All
  entries are 0 or ±1. All three pass `src/check_small_identities.py` (23
  certificates re-checked from scratch). None is proved smallest (lower
  bounds 5, 19, 18).
- Not found within the time limit: the other 17 at ring size 10 (9, 10, 13,
  14, 19, 28, 33, 35, 37, 48, 111, 113, 117, 325, 329, 344, 567) and 21, 51,
  202, 349, 350 at ring size 11. This is not a proof that none exists.
- Configuration 77's certificate is no better than L006, which covers 77
  with 41 extensions and no identity.

**Failures and dead ends.**
- *Too many processes.* Running the search (14 workers) and the cross-check
  (10 workers) together needed about 22 GB on a machine with 15.5 GB; the
  machine paged heavily and had to be restarted, twice interrupting the
  ring-10 search. Runs now use 2 to 4 workers (the ring-10 search then took
  80 minutes, the ring-11 one 40).
- *Solver failures in the second programme.* Configuration 350 gave "Solve
  error" with every method and bound until presolve was switched off (then
  32 s by interior point). `outside_zero` now retries with presolve off and
  with bounds, caches each answer, and reports "no answer" rather than
  "disagree" when everything fails.
- *The trend is against hand-checkable identities at ring size 11.* Even the
  two best cases need 662 and 908 sums. Merge identities shorten proofs up to
  ring size 9 or so; beyond that they look no shorter than chain proofs.

**Next steps.**
- Longer searches with a larger entry bound for the ring-10 configurations
  with tiny targets (48, 344, 14, 28), one at a time.
- Look for structure instead of size: do the 0/±1 certificates of 77, 82 and
  105 (all merging alternate ring vertices) follow one pattern that could be
  stated as a lemma?

## 2026-12-09 — Merges at ring sizes 10 and 11: 77 of 127 have an identity; three need none (L006)

Lemmas: `lemmas/L006-merge-alone.md` (new; covers 19, 77, 99),
`lemmas/L004-counting-relations.md` (Covers extended). Code:
`src/stage3_merge_survey.py` (new), `src/stage3_merge_only.py` (new),
`src/lemma_merge_only.py` (new). Results:
`results/stage3_merge_survey_r{6..11}_zero.csv/.json`, `..._other.csv`,
`results/stage3_merge_only.csv`, `results/stage3_small_identities.*` (extended).

**Question.** On 2026-12-07 merging ring vertices gave the shortest identity
proofs, but only ring sizes up to 9 had been tried. What happens at ring
sizes 10 and 11 (112 of the 633 configurations)?

**What was done.**
- *One linear programme per configuration instead of one per merge.* For a
  configuration, let Z be the set of non-extending ring colourings whose count
  some identity forces to zero. Certificates can be added, so a merge has a
  certificate exactly if its non-extending constant colourings all lie in Z.
  Finding Z is one programme; after that each of the up to 1,584 safe merges
  is a set comparison. (The first attempt, one programme per merge with
  pruning, would have taken many hours at ring size 10 and was abandoned
  after 15 of 31 configurations; all 15 agree with the new method.)
- *A second opinion.* A different programme finds vectors x over the
  non-crossing partitions with Bx = 0 on the extending colourings and Bx ≥ 0
  elsewhere; where Bx > 0, no identity can force a zero. Its answer must be
  exactly the complement of Z among the non-extending colourings.
  It is, for all 46 configurations up to ring size 10 and for 76 of the 81
  at ring size 11; the last five (349, 350, 568, 570, 571) are unfinished.
- *Merges that need no identity.* If every ring colouring constant on a safe
  merge extends into the configuration, Theorem B(c) applies with y = 0 and
  the proof is a table of extensions. All 633 configurations and all their
  safe merges were scanned (202 s).
- *Small integer certificates at ring size 10: started, not finished.* The
  search (72 runs of up to 5 minutes) was stopped after a few minutes because
  the machine had to be restarted. Nothing was written; the file of small
  certificates is unchanged.

**Results.**

| Ring size | Configurations | Some safe merge has a certificate | No reducer needed | No merge has one |
|---|---|---|---|---|
| 6 | 1 | 1 | 0 | 0 |
| 7 | 1 | 1 | 0 | 0 |
| 8 | 5 | 3 | 1 | 2 |
| 9 | 8 | 6 | 3 | 2 |
| 10 | 31 | 18 | 5 | 13 |
| 11 | 81 | 48 | 9 | 33 |
| all | 127 | 77 | 18 | 50 |

- Before merges were allowed the count was 30 of 127. By RSST's own
  classification: 61 of the 78 D-reducible configurations in this range have a
  merge certificate, and 16 of the 49 C-reducible ones.
- These are real-valued certificates and solver verdicts. Whether a short
  integer certificate exists is a separate question:

  not yet searched at ring sizes 10 and 11. The most promising cases are the
  merges with the fewest non-extending colourings to dispose of. Ring size
  10: configuration 77 (1 of 41 constant colourings, with merge
  1~3~5 6~10 7~9; smallest real certificate has total size 12), 19 (5 of
  41), 48 (6 of 41), 344 (7 of 41). Ring size 11: 21 and 105 (3 of 81), 82
  (5 of 81), 349 and 350 (9 of 81).

- **Three configurations are reducible by a merge alone**: 19 and 77 (ring
  size 10, merge 1~3~5~7~9, 41 colourings to extend) and 99 (ring size 12,
  merge 1~3~5~7~9~11, 122 colourings). No other configuration of the 633 has
  such a merge. Written out as L006 with certificates the checker reads
  (`python -m src.lemma_merge_only check`). For configuration 19 there is
  also a proof with no table: the hub takes the merged colour, and the six
  vertices around it form an even circuit in which each vertex has two
  colours left, which can always be coloured. **Coverage is now 7 of 633**
  (1, 2, 5, 8, 19, 77, 99).

**Review.** L006 and its checker were read by an independent reviewer (a
second AI session without my reasoning), asked to find errors. No
mathematical error; it re-derived all extensions and safety evidence with its
own code. It did find a real bug in the checker shared with L005: evidence
for "two ring vertices on this side of a short circuit" was accepted if it
named the *same* ring vertex twice. No stored certificate used that, but a
forged one would have passed. Fixed (`verify_evidence` now requires two
different vertices; a test forges such evidence and checks it is rejected).
Also fixed: `check()` now ties the certificate files to the list of covered
configurations; the lemma states how many colourings the table must contain
and why; wording.

**Failures and dead ends.**
- Per-merge linear programmes do not scale to ring size 10 (see above).
- At ring size 11 the default (simplex) solver stalled for over two hours on
  13 of the 81 programmes, and once returned "solve error". The
  interior-point method solves each in about a minute. Two runs were lost
  to this before results were cached per configuration.
- The same solver called the second programme "unbounded" for one ring-11
  configuration, which it cannot be (the objective is at most the number of
  colourings). The code now retries with a box on x
  (which can only lose witnesses, never invent them) and records a failure
  instead of stopping; that retry was interrupted by the restart.
- Sizing the smallest real certificate per merge at ring size 11 was too slow
  (minutes per merge) and was skipped.
- I could not confirm in a source that "merge alone" is what Heesch called
  A-reducibility; L006 says so rather than citing it.
- The random-triangulation test of Lemma C is uninformative for
  configuration 19: in 15 appearances it never saw two non-neighbouring ring
  vertices adjacent at all. Safety of its merge rests on the proof of Lemma C
  and the checked evidence only.

**Reading.** Merging ring vertices is the right reducer far more often than
contracting edges, and it reaches well into ring size 11. But "a certificate
exists" is cheap to learn and "a certificate a person can read exists" is
not: the search for small integer certificates at these sizes has
not been done yet, and at ring sizes 8 and 9 they already ran to 22 to 206
entries. The count 77 of 127 is an upper bound on what this method can cover
in this range, not coverage.

**Next.** (1) Finish the cross-check: `python -m src.stage3_merge_survey
other 11` (cached, only five programmes left). (2) `python -m
src.stage3_merge_survey search 10 300 4 zero`, then `python -m
src.check_small_identities`. (3) The same search at ring size 11 for the few
merges with tiny targets. (4) Write out whatever comes out short, in the
style of L005.

## 2026-12-07 — Smallest identities: short where they exist, once ring vertices may be merged

Lemma: `lemmas/L004-counting-relations.md` (new part (c) of Theorem B and
Lemma C). Code: `src/stage3_small_identities.py` (search),
`src/check_small_identities.py` (independent re-check). Results:
`results/stage3_small_identities.csv`, `.json` (the vectors) and `.md`
(readable form).

**Question.** The identity certificates found earlier today were whatever the
solver returned, and huge. How small can they be, and how much does the choice
of the smaller graph ("reducer") matter?

**What was done.**
- A search for the certificate with the fewest non-zero entries (a
  mixed-integer programme, entries bounded by 12 in absolute value, time
  limits of 1 to 5 minutes per reducer), for all 15 configurations with ring
  size at most 9.
- Three kinds of reducer: none; an RSST contract (all admissible ones up to 4
  edges at ring sizes 6 and 7, 3 at ring size 8, 2 at ring size 9); and a new
  kind, *merging ring vertices* after deleting the configuration, which is
  what the classical proof for the Birkhoff diamond does.
- The new kind needed a proof that it is legitimate: merged vertices must not
  be adjacent outside the configuration. Theorem B(c) and Lemma C in L004 do
  this with short circuits. The first version of the test assumed that the
  ring of the free completion sits one-to-one in the triangulation, which is
  not true in general; the final version (C1 to C4) does not assume it. The
  two facts it takes from RSST, the definition of a short circuit with (2.1)
  and the definition of a projection with (3.3), were re-read in the paper
  today rather than quoted from memory.
- Every certificate is re-checked from scratch by a second program that
  shares only the vector with the search: it recounts which colourings extend,
  rebuilds the reducer's set of colourings, re-tests safety, and checks the
  three conditions straight from the definitions. 20 certificates pass.

**Result** (entries = non-zero entries of the certificate; witnesses =
colourings for which an extension into the configuration must be exhibited;
"chain lines" = grouped swap lines of the Kempe-chain proof, from
`results/stage3_grouping.csv`):

| Config. | Ring | Chain lines | Merge: entries / witnesses | Contract: entries / witnesses | No reducer |
|---|---|---|---|---|---|
| 1 | 6 | 35 | 6 / 6 | none exists | none exists |
| 2 | 7 | 137 | 19 / 14 | 21 / 16 | none exists |
| 3 | 8 | 476 | none exists | none exists | none exists |
| 4 | 8 | 110 | none exists | none exists | none exists |
| 5 | 8 | 518 | 22 / 22 | 109 / 44 | none exists |
| 8 | 8 | 503 | 28 / 25 | 56 / 52 | 231 / 104 |
| 24 | 8 | 548 | 47 / 27 | 80 / 40 | none exists |
| 6 | 9 | 1,858 | none exists | none exists | none exists |
| 7 | 9 | 2,028 | 206 / 103 | exists, not found with small entries | none exists |
| 12 | 9 | 1,911 | 39 / 42 | 234 / 181 | exists, not found with small entries |
| 25 | 9 | 1,838 | none exists | none exists | none exists |
| 26 | 9 | 1,833 | 200 / 99 | none exists | none exists |
| 27 | 9 | 1,960 | 114 / 52 | 313 / 136 | none exists |
| 38 | 9 | 1,817 | 31 / 36 | 226 / 157 | exists, not found with small entries |
| 324 | 9 | 1,942 | 178 / 89 | 254 / 161 | exists, not found with small entries |

"None exists" is the linear-programming solver's verdict over the reducers
tried (floating point, not a proof), and for contracts only up to the sizes
listed above.

- **The reducer decides the size.** Configuration 8: 231 entries with no
  reducer, 56 with the best contract found, 28 with a merge. Merging ring
  vertices beats contracts in every case where both exist.
- **Where a small identity exists it is far shorter than the chain proof.**
  Configuration 5: 22 entries, all ±1, and 22 extension checks, against 518
  grouped chain lines. Configuration 38 (ring size 9): 31 entries and 36
  extension checks against 1,817.
- **It does not always exist, and sizes are uneven.** 4 of the 15 have no
  certificate with any reducer tried (3, 4, 6, 25). At ring size 9 the best
  found range from 31 to 206 entries.
- **How sure are the minima.** Ring sizes 6 and 7: the solver proved them
  smallest (6 for the diamond; 19 for configuration 2 over all safe merges).
  Configuration 5: 22 is proved smallest for its reducer. Elsewhere the
  searches hit their time limits, so the numbers are upper bounds; the
  solver's lower bounds for the reported reducers are 15 (configuration 8),
  28 (configuration 24), 10 (configuration 38). Two runs do not find the same
  certificates: the 39 for configuration 12 came from the first run and was
  carried over (`adopt` mode).
- **Checking cost has a second part.** Verifying an identity means one sum
  for each proper non-crossing partition of the ring: 15, 36, 91, 232 sums at
  ring sizes 6 to 9 (and 30,537 at ring size 14), though most are short. The
  certificates above need 36 to 6,526 terms in total; 274 for configuration 5.
- **The diamond is written out in full in L004**: one six-term identity, six
  extension checks, four short circuits for the reducer.

**Coverage: 4 / 633.** Configurations 5 and 8 are written out as lemma L005
(`src/lemma_identities.py build` and `check`): the merge with explicit
evidence that it is safe, the identity with its table of sums (65 and 83
lines), and 22 and 25 extensions. No Kempe chains. Their size is that of
L003. Configurations 12, 24 and 38 have certificates of 31 to 47 entries and
could follow.

**How Lemma C was checked**, since L005 rests on it.
- An independent reviewer (a second AI session, given the lemma and the code
  and asked to find errors) found no error in the proof or the code and three
  gaps in the wording, now fixed.
- Its test on real triangulations is now `src/check_lemma_C.py`: 4,142
  internally 6-connected triangulations, 357,193 appearances of
  configurations with ring size at most 11, 91,163 adjacent pairs of
  non-neighbouring ring vertices and 134 coinciding pairs among them; no pair
  the program calls safe was adjacent and none it calls distinct coincided.
  The reviewer reported that the test catches wrong thresholds but not wrong
  rules for counting ring vertices, so those rest on the written proof.
- The definitions of short circuit and projection were read in the RSST paper
  (pages 4 and 10 of the copy at `https://thomas.math.gatech.edu/PAP/fc.pdf`).

**Dead end: one identity for two configurations.** If one vector y and one
merge worked for several configurations, that identity would be a general
lemma. Tested for all pairs among the ring-size-8 configurations that have a
certificate (5, 8, 24), allowing every rotation and reflection of the ring:
no pair shares an identity with any safe merge. Same answer for all 15 pairs
among the six ring-size-9 configurations that have one (7, 12, 26, 27, 38,
324). Control: a configuration paired with itself is reported as sharing, and
the probe finds its mirror symmetry. So each identity found so far is
specific to one configuration. (`python -m src.stage3_shared_identities 8`,
and `9`; linear-programming verdicts.) Not tested: identities shared between
configurations of different ring sizes, or only on part of the ring.

**Mistakes made and fixed during the session.**
- First safety test for merges assumed the ring embeds one-to-one. Replaced
  by C1 to C4. All certificates found under the first test also pass the
  final one.
- Second version of the test did not ask that vertices in *different* merged
  blocks be distinct. Without that, merging two blocks could chain them into
  one and create a loop. Now required (second condition of "safe").
- A unit test asserted that merging ring vertices 1 and 4 of the diamond is
  unsafe. It is safe (the path 1, 7, 9, 4 gives a 4-circuit with vertices on
  both sides); the test was wrong, not the code.

**Open.**
- Lemmas for configurations 12, 24 and 38 from their certificates.
- Whether the four configurations without a certificate get one from richer
  reducers (merging ring vertices *and* keeping part of the configuration, or
  replacing it by a smaller configuration).
- Ring sizes 10 and 11 (46 and 81 more configurations): the search is
  feasible there but slow; ring size 12 and up needs a different method than
  one linear programme over all colourings.
- A structural reason for the small identities. They are found by search; a
  rule that predicts them from the shape of the configuration would be the
  real prize, because it would not need the search at all.

## 2026-12-07 — Counting identities tested: a second kind of proof, working for a quarter of the small cases

Lemma and results: `lemmas/L004-counting-relations.md`. Code: `src/counting.py`,
`src/stage3_identities.py`, `src/check_lemma_L004.py`.

**Idea.** Let H be the graph outside a configuration and n(κ) the number of
4-colourings of H that show ring colouring κ. The vector n satisfies linear
relations that hold for every planar H (the Birkhoff–Lewis equations, 1946).
With n ≥ 0 and n = 0 on colourings that extend into the configuration, these
can force n = 0, which is impossible. The proof is then one integer vector y
(one identity). No Kempe chains, no rounds.

**Done.**
- Theorem A (the relations, in the form n = B c with B indexed by proper
  non-crossing partitions of the ring) stated and proved by deletion and
  contraction. The count vector of a ring of size r has 31, 91, 274, 820, 2461
  entries for r = 6..10 but only 15, 36, 91, 232, 603 degrees of freedom.
- Checked on 46 free completions and 12 contracted ones: exact. Control graphs
  with crossing chords violate the relations.
- Theorem B: the criterion, alone or with an RSST contract.
- Survey of the 127 configurations with ring size at most 11.

**Result.** Exact certificates for 30 of 127: 18 alone, 5 with RSST's own
contract, 7 with a contract found by a (shallow) search. By kind: 25 of 78
D-reducible, 5 of 49 C-reducible. For the other 97 the solver reports no
certificate of the kinds tried (floating point, not a proof).

**But the certificates are huge.** Non-zero on almost every colouring, with
entries of up to 3 digits at ring size 8, 8 digits at ring size 9, 27 digits at
ring size 10 and 100 digits at ring size 11. Not hand-checkable, so coverage is
unchanged. Whether small certificates exist is open: these are just the ones
the solver returned.

**The Birkhoff diamond is the interesting case.** No certificate alone, none
with any RSST-admissible contract up to 4 edges. With the classical reducer
(delete the diamond, identify ring vertices 2~6 and 3~5) there is a certificate
with six entries ±1. This reproduces Proposition 4 of Marcotte's essay *On the
Birkhoff-Lewis Equations*, found the same day. A six-term identity is shorter
than our 22-line chain proof (L002). The catch: that reducer is not an RSST
contract and needs its own justification, which we have not checked.

**Mistakes made and fixed during the session.**
- First version of the contracted counts treated every collapsed edge as a
  loop and returned nothing, so an early "works with RSST's contract for
  configurations 4 and 26" was vacuous. Fixed; the corrected answer for those
  two is no.
- First survey rounded floating-point solutions and missed every certificate
  with large entries (it found 0 at ring sizes 10 and 11). Replaced by an exact
  rational solve at the solver's corner (python-flint); the survey above is the
  second run.

**Open.**
- Reducers beyond RSST contracts (identifying ring vertices), and looking for
  the *smallest* certificate instead of whatever the solver returns. The
  diamond suggests the size depends heavily on the reducer.
- Adding Kempe-chain information to the linear programme (counts are constant
  along chain swaps). That would be at least as strong as D-reducibility.
- Ring sizes 12 to 14: the matrices get large (4,213 by 22,144 at ring size 12).

**New dependencies.** scipy (linear programming) and python-flint (exact
rational arithmetic), both in `requirements.txt`.

## 2026-12-07 — Families measured: reorganising Kempe certificates is a dead end

Full note: `notes/stage3-certificate-limits.md`. Scripts:
`src/stage3_families.py`, `src/stage3_shared_steps.py`.

**Question.** After grouping, the cost is one step per removed colouring (30
million). Can one statement settle many colourings?

**Three kinds of sharing, all 633 configurations.**

| Kind | Result |
|---|---|
| The same step reused for other colourings with the same change edges | A step settles 2.0 colourings of its round on average; 52% settle only their own. Lines drop from 161.6 to about 116.5 million (1.4×). Estimate from samples. |
| Stretch families: all colourings agreeing on a stretch of the ring | 10.7 to 14.2 million statements for the removed colourings: a gain of 2.1×, at most 2.8×, at every ring size. |
| Swap families: all colourings with the same change edges, one statement for the whole family | 133,000 to 279,000 statements. A thought experiment only: nobody knows how to settle a swap family in one statement. |

**Conclusion.** No way of grouping, sharing or indexing Kempe-chain steps that
we could define comes within a factor of a hundred of something a person could
check, and the two realistic ones stay above 100 million lines. Together with
the literature check (a different list cannot have rings below 12), this closes
the plan of Stage 3 as first written: **the reducibility half cannot be made
human-checkable by reorganising the known proof.**

**Dead ends recorded here so nobody repeats them.**
- Stretch families. Knowing part of the ring does not decide when a colouring
  becomes good.
- Choosing swaps to maximise sharing: reach goes from 2.0 to 2.2, lines double.
- Hoping that the first rounds are special: no, half the steps are one-offs at
  every ring size.

**Left open.**
- A step is typically valid for about 22 colourings if earlier rounds are
  counted. A different order of removal might exploit this (ceiling about 20×).
- Arguments of another kind, such as counting identities for the outside graph
  (Birkhoff–Lewis, Tutte). Not looked at yet.
- Lemmas across configurations of one shape (at most 633 / 140 = 4.5×).

**Checks.** Covers and reaches re-derived from the definitions on small
configurations (1, 2, 3, 4, 6); now part of the tests for configurations 1 and
2. Large rings use the same code and were not checked separately.

## 2026-12-07 — Literature check: smaller rings are not a way out

Full note with sources: `notes/literature-ring-size.md`.

**Question.** Is there an unavoidable set of reducible configurations with
largest ring size below 14? (Stage 2 named this the largest possible saving.)

**Found.**
- None is published. Appel–Haken and RSST stop at 14; Steinberger (2010, 2,822
  D-reducible configurations) goes to 16 and says he could not find a
  D-reducible set within 14; Inoue, Kawarabayashi, Miyashita, Mohar, Thomassen
  and Thorup (2026, 8,202 D-reducible configurations) go to 18. The literature
  has moved to larger rings, not smaller.
- A lower bound exists: a map of E. F. Moore has no reducible configuration of
  ring size 11 or less, so every unavoidable set reaches ring size 12. One
  secondary source only (Wilson's history); primary source not traced.
- Whether 12 or 13 can be reached appears to be open.

**Consequence.** At ring size 12 the cheapest RSST configuration needs about
28,000 grouped certificate lines, and at least 12,000 however lines are grouped.
So even the best case for this lever leaves certificates that nobody can check
by hand. **Dead end for our purpose: do not spend time looking for an
unavoidable set with smaller rings.** What remains is to change the kind of
reducibility argument, so that one statement settles many colourings.

**Also noted** (details in the note): block-count reducibility and RSST's
alternative list of 591; Baldridge–McCarty's reducibility proof for the Birkhoff
diamond without Kempe chains (still by computer); a 2025 computer-free proof of
a weaker 5-colouring statement with 10 families and 5 rules; RSST's 2014 note on
their reducibility lemma.

**Own data point.** Every unavoidable set must contain a configuration with at
most one vertex of degree 5 and the rest of degree 6 (think of a triangulation
with twelve far-apart 5s in a sea of 6s). The RSST list has exactly one:
configuration 21, ring size 11.

**Not done.** Appel and Haken's papers were not read directly; Moore's map was
not seen; the second half of Wilson's article was not read word for word.

## 2026-12-07 — Grouped lines measured: 8 times shorter, still far too long

`src/stage3_grouping.py` → `results/stage3_grouping.csv`

**Question.** In a plain certificate, a colouring whose chosen split has 2k
change edges costs Cat(k) lines, one per chain pattern. A *grouped line* is one
swap set U (a union of arcs whose swap gives a good colouring) together with
every pattern for which U is a union of blocks. How many grouped lines are
needed in place of the Cat(k) plain ones?

**Method.** Keep the order of the Stage 2 certificate (a colouring removed in
round t may use anything removed earlier). For each removed colouring and each
split, list the swap sets that give a good colouring, and cover all Cat(k)
patterns with as few of them as a greedy choice finds. Take the best split.
Configurations with at most 3,000 removed colourings (51 of them: all of ring
size up to 10 and five of size 11) are computed in full. For the other 582, 400
removed colourings are drawn at random and the total is scaled up.

**Result.**

| Ring size | Configurations | Plain lines | Grouped lines | Shorter by | Grouped lines per colouring |
|---|---|---|---|---|---|
| 6 | 1 | 45 | 35 | 1.3× | 2.33 |
| 7 | 1 | 191 | 137 | 1.4× | 2.63 |
| 8 | 5 | 3,805 | 2,155 | 1.8× | 2.97 |
| 9 | 8 | 33,072 | 15,187 | 2.2× | 3.35 |
| 10 | 31 | 570,620 | 197,888 | 2.9× | 3.76 |
| 11 | 81 | 6,543,933 | 1,774,960 | 3.7× | 4.18 |
| 12 | 175 | 63,008,775 | 12,801,001 | 4.9× | 4.64 |
| 13 | 194 | 288,976,664 | 43,627,431 | 6.6× | 5.13 |
| 14 | 137 | 916,127,910 | 103,134,085 | 8.9× | 5.65 |
| **all** | **633** | **1,275,265,015** | **about 161.6 million** | **7.9×** | |

Plain lines are the exact Stage 2 figures. Grouped lines are exact for ring
sizes 6 to 10 and estimates for 11 to 14; the standard error of the grouped
total is about 0.17 million (0.1%).

**Reading.**
- Grouping works, and works better as rings grow. Each extra ring vertex adds
  about half a grouped line per colouring, where the plain count per colouring
  multiplies by about 1.5. At ring size 14 a colouring needs 5.65 grouped lines
  on average in place of about 50.
- It does not make the proof human-checkable. 162 million lines is still
  hopeless, and grouping cannot go much further, because every colouring needs
  at least 2 grouped lines. Reason: compare the pattern joining change edges
  1-2, 3-4, ... with the pattern joining 2-3, 4-5, ..., 2k-1. The only swap set
  that is a union of blocks for both is "every arc of one colour pair", and
  that swap only renames two colours, so it leads back to the same colouring.
  (In the tabulated cases, ring sizes 6 to 11, the best was indeed always 2.)
- **The bottleneck has moved.** 29,991,189 colourings have to be removed across
  the 633 configurations, 18.2 million of them at ring size 14. At the minimum
  of two lines each that is 60 million lines. The cost is now the number of
  colourings, not the number of chain patterns. The next gain has to come from settling many
  colourings with one statement, or from smaller rings.
- The guess in the previous entry (single-arc swaps would give at most about 2k
  lines) was in the right range: the mean k at ring size 14 is 4.7 and the mean
  line count 5.65. The worst single colouring in the sample needed 31 lines.

**Checks.**
- For the 51 configurations computed in full, the plain line count equals the
  Stage 2 count, configuration by configuration.
- For the sampled ones, the plain count estimated from the same sample is within
  0.6% of the exact Stage 2 total for every ring size (0.04% overall), so the
  sampling is not visibly biased.
- The table "swap set U settles pattern m" was compared with the direct
  definition (U is constant on any two arcs that no chord separates) for k ≤ 5:
  no disagreement. Now part of `src/test_reducibility.py` for k ≤ 4.
- Every removed colouring had a split that works under the grouped rule, as it
  must.
- Greedy against the true minimum cover, ring sizes 6 to 9, computed in full:
  35 / 35, 137 / 133, 2,155 / 2,096, 15,187 / 14,575. Greedy is at most about 4%
  above the best possible there. Not checked for larger rings.

**Limits.** The figures are upper bounds for this order of removal; another
order might do better (for plain lines the best order gains at most a factor
of 4, see Stage 2). Symmetry is not used. No grouped certificate has been
written out or passed through `verify` yet: this was a count only, so coverage
and the official certificate-line figure are unchanged.

## 2026-12-07 — Stage 3 started: first two hand proofs

**Coverage is now 2 / 633.** Configurations 1 (Birkhoff diamond) and 2 (a
6-vertex with three consecutive 5-neighbours) have complete written
certificates: lemmas L002 and L003.

| Lemma | Configuration | Ring | Extension lines | Kempe steps | Swap lines |
|---|---|---|---|---|---|
| L002 | 1 | 6 | 16 | 8 | 22 |
| L003 | 2 | 7 | 39 | 28 | 89 |

Both results are classical. What is new is the pipeline:
- `src/certificate.py` generates a certificate (`generate`), checks one from
  scratch (`verify`), and prints it for people (`render`). It uses three rules,
  E (extension), K (Kempe step) and S (symmetry), whose soundness is proved in
  L002 on top of L001.
- `src/lemma_certificates.py` builds the lemma files and checks that the printed
  tables are exactly the verified certificate.
- Tests confirm that six kinds of corrupted certificate are rejected.

**What symmetry and ordering buy.** For the diamond: 45 lines by rounds, 36 with
a better order, 22 with its four symmetries. For the four D-reducible
configurations of ring size 8 (numbers 3, 5, 8, 24) the same method gives 215 to
398 swap lines plus about 100 extension lines each. Those certificates verify,
but they are not written up as lemmas and not counted: at that length "checkable
by hand" starts to be a stretch.

**Stage 2 follow-up finished.** `results/stage2_degrees_followup.csv`: of the 15
hard degree-lowering cases, 9 have a contract of 2 or 3 edges and 6 remain open
(configurations 23, 83, 203, 207, 216, 297).

**Idea to test next: grouped lines.** In the tables, several patterns are often
handled by the same swap. For example, every pattern containing the chord e1-e2
makes {v2} a block. A line could be stated as "whenever U is a union of blocks,
swap U", covering many patterns at once. Every non-crossing pattern has at least
two chords joining adjacent change edges, so single-arc swaps alone may cover
all Cat(k) patterns with at most about 2k lines. For ring size 14 that could
replace up to 429 lines per colouring by around a dozen. This needs measuring.

## 2026-12-07 — Stage 2: structure

Full write-up: `notes/stage2-structure.md`. Summary:

- **Distance to a human proof, measured.** A line-by-line Kempe certificate for
  all 633 configurations has 1,275,265,015 lines; no reordering can bring it
  below 314,639,184. Ring sizes 13 and 14 account for 94.5% of it, and each
  extra ring vertex multiplies the work by about 4.5. The Birkhoff diamond
  (configuration 1) needs only 45 lines.
- **No redundancy.** No configuration appears in another. None of the 1,718
  sub-configurations with ring size at most 12 is D-reducible or C-reducible
  with one edge.
- **140 shapes**; within a shape the members differ by degrees.
- **Lowering one degree** of a list member gives a covered configuration in
  2,267 of 2,273 cases; 6 are open.
- **Contracts** fall into a few types (single interior edge: 264; star at one
  vertex: 62; ...).
- Kempe closures are deep: 4 to 20 rounds for D-reducible configurations.

**Dead ends recorded.** (1) Replacing configurations by smaller pieces of
themselves: nothing reducible found. (2) Shortening Kempe certificates by a
better choice of splits: at most a factor of 4.

**Not done.** Sub-configurations with ring size 13 and above; 2-to-4-edge
contracts for sub-configurations; 4-edge contracts for the 6 open
degree-lowering cases; a literature check on unavoidable sets with smaller rings.

**Next.** Stage 3, starting with L002: a written, checked hand proof for the
Birkhoff diamond generated from its certificate.

## 2026-12-07 — Stage 1 open items closed

**1. Contract side conditions: all 384 contracts pass.**
The exact definitions are in RSST's paper (JCTB 70, 1997; authors' copy at
`https://thomas.math.gatech.edu/PAP/fc.pdf`, not stored in this repository):
- p. 9: a contract X is a nonempty subset of E(S) − E(R), sparse in S, such that no
  colouring in C′ is the restriction of a tri-colouring of S modulo X;
- p. 6: sparse means every region has at most one edge of X, and the infinite
  region has none;
- theorem (3.2): 1 ≤ |X| ≤ 4;
- (3.6), p. 11: if |X| = 4 there is a *triad* (an interior vertex with at least
  three neighbours touching X; if its degree is 5, not every edge of X faces it).

`contract_problems` in `src/reducibility.py` checks all of these, and
`src/run_stage1.py` now includes them in the verdict. A contract is present
exactly when b > 0. The tests confirm that broken contracts (two edges on one
triangle, a ring edge, no triad) are rejected.

One more point is now settled. RSST's coloring condition is about edge
tri-colourings of S modulo X. We test vertex 4-colourings of S with the ends of
each X-edge forced equal. These agree: S is a disc, so an edge-colouring whose
values sum to zero around every triangle (counting X-edges as zero) comes from a
vertex colouring, and conversely.

**2. Lemma L001 written and checked.** See
`lemmas/L001-consistency-in-vertex-language.md`. It proves that our Kempe orbits
on vertex colourings are exactly RSST's sets of edge-colourings fitting a signed
matching, so `maximal_consistent` computes their C′(K). The earlier worry about
a Hex-type lemma is gone: correctness of the program needs only L001, and the
geometric input stays RSST's theorem (3.1). `src/check_lemma_L001.py` implements
their definition literally and agrees with ours, as sets, on all 302
configurations with ring size at most 12. For ring sizes 13 and 14 the literal
check is too large as written; there we have the proof plus the matching counts.

**Still relied on, not re-proved here.** RSST (2.1) to (2.5) and (3.1) to (3.7)
as mathematics: the hand-written part of the reducibility half. And the whole
unavoidability half.

**Observation for Stage 2.** Of the 44 four-edge contracts, 34 have four triads,
2 have three and 8 have two. In every case each vertex meeting condition (ii)
is a triad, so condition (iii) never excludes anything in the data.

## 2026-12-07 — Stage 1: independent reducibility check

**Result.** Our own checker confirms all 633 RSST configurations: 249 are
D-reducible and 384 are C-reducible with the published contracts. For every
configuration, both counts in `unavoidable.conf` (`a`, the extendable ring
colorings, and `b`, the survivors of the Kempe argument) agree exactly with ours.
Full table: `results/stage1.csv`. To reproduce: `python -m src.run_stage1`
(about 8 minutes on 14 cores; needs numpy).

**How it was done.**
- Data downloaded from Robin Thomas's site (see `data/README.md`). All 633
  matrices satisfy conditions (1)-(7) of `reduce.tex`, so each one really is the
  free completion of a configuration.
- The checker (`src/reducibility.py`) works with vertex 4-colorings of the ring.
  RSST work with edge 3-colorings and signed matchings. The two are equivalent
  (Tait), and we did not read `reduce.c`. So the exact agreement of `a` and `b`
  on 633 cases is real evidence that both programs are right.

**Facts about the data worth remembering.**
- Ring sizes: 6 (1 configuration), 7 (1), 8 (5), 9 (8), 10 (31), 11 (81),
  12 (175), 13 (194), 14 (137). Largest free completion: 26 vertices.
- Contract sizes among the 384 C-reducible ones: 1 edge (264), 2 (15), 3 (61),
  4 (44). No contract uses a ring edge; 113 use an edge with one end on the ring.
  No two contract edges lie on a common triangle.
- Survivors `b` for C-reducible configurations: from 81 up to 138,557
  (median about 18,000).

**Not yet checked (open items).** Items 1 and 2 were closed later the same
day; see the entry above.
1. The side conditions in RSST's definition of a *contract* (the ones that make
   the collapsed graph a legitimate smaller graph: sparseness and the extra
   condition when |X| = 4). We checked only the coloring condition, plus the
   two facts above. Needs the exact definition from the paper (JCTB 70, 1997,
   section 3).
2. Our vertex-language Kempe closure assumes that, in a triangulated disk, the
   pattern of P-chains determines the pattern of Q-chains (a Hex-type lemma).
   The exact match with RSST's numbers supports this, but we have not written
   the proof down. It should become a lemma in `lemmas/`.
3. Unavoidability (the discharging half) is untouched.

**Next.** Stage 2: classify the 633 configurations and look for families. First
questions: which ones are D-reducible by a short chain of swaps, how many
closure rounds each needs, and what the 264 single-edge contracts have in common.

## 2026-12-07 — Project started

- Set up the repository and the roadmap (see `README.md`).
- Next: Stage 1. Get the RSST configuration and rule data, and write an independent
  D-reducibility and C-reducibility checker.
