# Briefs for cloud sessions (written 2026-12-15)

Five self-contained compute jobs for a cloud session that has **no access to
GitHub**. The session gets the repository as the file `four-color.bundle`
(made with `git bundle create four-color.bundle main`); unpack it with
`git clone four-color.bundle four-color` and work in that folder. Results
come back as patch files, one per brief.

## Rules for every brief

- Start from `main`. Read `CLAUDE.md`, `README.md`,
  `lemmas/L004-counting-relations.md` and the top entries of `notes/log.md`
  first.
- Never report anything that code has not checked. Say what is exact and what
  is a floating-point solver verdict. "Not found within the time limit" is
  never "does not exist". Keep failures and dead ends on record.
- Python in `src/`; run modules as `python -m src.<name>` from the repository
  root with the packages in `requirements.txt` installed.
- The `.cache/` folder is not in the repository; cached linear-programme
  results will be recomputed.
- Other sessions work in parallel on other files. Touch only the files named
  in your brief. Do not edit `notes/log.md`, `README.md` or anything in
  `lemmas/`.
- Do not push anywhere and do not try to reach GitHub. Put each brief's work
  on its own branch cut from `main` (`brief-1` … `brief-5`), commit it there
  (commit messages end with
  `Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>`), and deliver it
  as one patch file made with
  `git format-patch main..brief-N --stdout > brief-N.patch`.
  The patch must contain everything the brief asks for (code, results files,
  the note). Do not put files from `.cache/` in it.
- Before making the patch, check that it applies: in a fresh
  `git clone four-color.bundle check`, run `git am ../brief-N.patch`.
- `python -m src.test_reducibility` must still print `ok`.
- Check the machine's cores and memory first and choose worker counts that fit.

## Brief 1 — Longer searches for small certificates, ring sizes 10 and 11

`python -m src.stage3_merge_survey search RING [seconds] [top] [full|maximal|zero] [workers] [configurations ...]`
searches, for each configuration that has a real-valued merge certificate, for
an integer certificate with few non-zero entries (`fewest_nonzero` in
`src/stage3_small_identities.py`, entries bounded by `MAX_ENTRY = 12`). On
2026-12-14 it found certificates only for configurations 77 (ring 10), 82 and
105 (ring 11). Nothing was found within 5 minutes for 9, 10, 13, 14, 19, 28,
33, 35, 37, 48, 111, 113, 117, 325, 329, 344, 567 (ring 10) or within 10
minutes for 21, 51, 202, 349, 350 (ring 11). The other 41 ring-11
configurations with a real-valued merge certificate were never tried.

1. Rerun the search for those 22 configurations with a much longer time limit
   (30–60 minutes each). For those still failing, a second pass with a larger
   entry bound (for example 100; make the bound a parameter, do not change the
   default silently). Start with the smallest targets: 48, 344, 14, 28, 329
   at ring 10; 21, 349, 350, 51, 202 at ring 11. Each ring-11 worker needs
   roughly 1–2 GB.
2. If time allows, try the remaining ring-11 configurations, 10 minutes each.
3. Re-check everything found with `python -m src.check_small_identities`.

Files: `src/stage3_merge_survey.py`, `src/stage3_small_identities.py`
(parameters only), `results/stage3_small_identities.csv/.json/.md`, new note
`notes/cloud-cert-search.md`.

Done: `brief-1.patch` with the results and the note, which lists what was run
(commands, limits, bounds, workers, machine size), which configurations got a
certificate (entries, largest entry, witnesses, sums), which did not, and what
failed.

## Brief 2 — Identity generators at ring sizes 10 and 11

`src/stage3_identity_generators.py` (read its docstring) shows that up to ring
size 9 every identity is a combination of chord lifts of four-term
identities: the lifts of the three in `PRIM` (sizes 4, 6, 8) span everything
at sizes 5 and 7 and all but one dimension at 6, 8 and 9, and a four-term
identity of that size fills the gap.

1. Add a ring-9 four-term identity to `PRIM` (for example +abababcac
   −abababcad −abababcbc +abababcbd; verify exactly that it is an identity and
   outside the span of the lifts from 4, 6, 8) and confirm the lifts of the
   four span all 588 identities at ring size 9.
2. Run ring sizes 10 (2,461 colourings, 1,858 identities) and 11 (7,381
   colourings). The dense matrix and full SVD will not fit: build lifts in
   batches and keep an independent subset, stopping once the rank reaches the
   dimension. Exact elimination modulo a large prime is preferred if feasible,
   since it makes the ranks exact. Keep the exact check that every lift
   satisfies Bᵀy = 0.
3. For 10 and 11 report: dimension, rank of lifts from smaller sizes, number
   of new dimensions, and whether four-term identities of that size fill the
   gap (if so add one to `PRIM`; if not, exhibit a shortest new identity).
4. If exact rank is feasible, redo sizes 4–9 exactly and say whether the
   floating-point table is confirmed.

Files: `src/stage3_identity_generators.py`,
`results/stage3_identity_generators.csv`, new note
`notes/cloud-identity-generators.md`.

Done: `brief-2.patch` with module, csv and the note (table for sizes 4–11, what
is exact, run times, memory, failed approaches).

## Brief 3 — Merge survey at ring size 12 (and an estimate for 13)

**Returned 2026-12-16, partial:** 148 of 175 answered, 13 cross-checked, ring 13 not
started. See `notes/cloud-merge-survey-r12.md` and the log.

`src/stage3_merge_survey.py` computes per configuration the forced-zero set Z
(`forced_zero`, one linear programme; mode `zero`) and cross-checks it with an
independent programme (`outside_zero`; mode `other`). Done for all 127
configurations with ring size at most 11; ring sizes 12–14 (506
configurations) have never been run. At ring 11 each programme took about a
minute with `highs-ipm`; simplex stalled for hours and one programme needed
`presolve=False`. Ring 12 has about 22,000 colourings.

1. Measure the ring-12 relation matrix (`relation_matrix(12)` in
   `src/counting.py`) and time `forced_zero` on one or two ring-12
   configurations before launching anything wide. If the dense matrix does
   not fit, add a sparse variant; keep smaller rings unchanged and confirm by
   rerunning ring 8 or 9 against the committed results.
2. Run `zero` for as many ring-12 configurations as is feasible, with a
   per-configuration cache, then `other` for the same ones.
3. Only if ring 12 completes comfortably, estimate ring 13 from one
   configuration. Do not start a multi-day run.

Files: `src/stage3_merge_survey.py`, `src/counting.py` (sparse variant only),
new `results/stage3_merge_survey_r12_*.csv/.json`, new note
`notes/cloud-merge-survey-r12.md`.

Done: `brief-3.patch` with results and the note (how many configurations run,
how many have a merge certificate, need no reducer, have none, agree in the
cross-check; solver failures; run times; machine size; what was not done).

## Brief 4 — Configuration 77's certificate as a combination of lifts

`src/stage3_identity_rewrite.py` builds all generators at a ring size (the
four-term identities of that size plus every chord lift of every four-term
identity of every smaller size) and looks for integer coefficients c with
Σ cᵢ gᵢ = y and small Σ|cᵢ|, then verifies exactly. Brief 5 uses it on
ring sizes 6 and 8 and may change it. Whether the generators span all
identities at ring size 10 is not known.

1. Copy the module to `src/stage3_identity_rewrite_r10.py` and make it work at
   ring size 10 (tens of thousands of generators: sparse, deduplicated, watch
   memory). Test the copy at ring size 6 on `1:merge` first.
2. Settle feasibility with a linear programme for `77:merge`. If infeasible,
   report that and stop. If feasible, look for a sparse integer or
   small-denominator combination (the integer programme; if too slow,
   restrict to generators near the certificate's support, use binary
   indicators on a reduced set, or column generation).
3. Verify the final combination exactly and write it out readably.

Files: `src/stage3_identity_rewrite_r10.py`,
`results/stage3_identity_rewrite_r10.json/.md`, new note
`notes/cloud-rewrite-77.md`. Do not touch
`results/stage3_identity_rewrite.json/.md`.

Done: `brief-4.patch`; the note gives the number of generators, whether a
combination exists, the fewest generators found (proved minimal or not), the
comparison with the 176 sums the certificate needs otherwise, run times,
memory, and failed approaches.

## Brief 5 — The certificates of configurations 1, 5 and 8 as combinations of lifts

Same module as brief 4, at ring sizes 6 and 8 (69 and 2,534 generators):
`python -m src.stage3_identity_rewrite 1:merge 5:merge 8:merge`. This has
never completed. A first version with a linear programme returned
coefficients that were not small fractions (for example 17/90 for `1:merge`);
the committed version uses an integer programme (y scaled by 1, 2 or 6,
coefficients bounded) and was interrupted before producing anything.

1. Get an exactly verified combination for `1:merge` (the Birkhoff diamond,
   6 entries, 12 sums). Then `5:merge` (22 entries) and `8:merge` (28
   entries).
2. Aim for few generators: after a feasible combination exists, minimise the
   number of generators used (binary indicators), within a time limit, and
   say whether the minimum is proved.
3. If no integer combination exists even after scaling, find the exact
   rational one (solve exactly, for example over fractions or modulo primes
   with reconstruction) and report its denominators.

Files: `src/stage3_identity_rewrite.py`,
`results/stage3_identity_rewrite.json/.md`, new note
`notes/cloud-rewrite-158.md`.

Done: `brief-5.patch`; the note gives, per certificate, the number of
generators against the number of sums it replaces, the coefficients, whether
minimal, run times, and failed approaches.
