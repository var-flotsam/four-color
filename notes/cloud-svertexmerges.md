# Brief-10 task "vertex merges": short record (2026-12-22/23)

**Asked.** Run the `vertex` route (exact integer vertex certificate, then
`fewest_nonzero` on its support, entries up to 12, then up to 100) for every
maximal safe merge with a certificate of the 16 ring-10 configurations
without a small certificate, a short limit per merge, smallest targets
first; rings 8 and 9 if time remains. Under 300 MB, one process, one thread.

**Done.** New module `src/stage3_vertex_merges.py` (commands `list`, `run`,
`lattice`, `write`, `check`; `lattice` added after review); results `results/stage3_small_identities_r10_merges.csv`
and `.json`, and the same two files for ring sizes 9 and 8 (the brief named
only the ring-10 pair; the other four are extra files, and so is this
short record); the note `notes/cloud-cert-search-merges.md` has all numbers. No existing file was
changed.

- Ring 10, the 16 configurations: 821 maximal merges, 821 exact vertex
  certificates (589–655 non-zero entries, 10–30 digits), no small
  certificate. The solver was run on the support for 43 merges only
  (targets 6–24; 18 of them with 60 s, 25 with 5 s) and found nothing.
  **778 merges had no solver run.** This is less than the brief asked.
- Ring 10, 19 and 77 (extra): 387 vertex certificates; 3 and 4 merges with a
  small certificate, none smaller than the stored ones.
- Ring 9 (run again after review with 30 s per bound for all 296 merges;
  the first version used 5 s for most and was a snapshot of the cut-off):
  197 merges with a certificate, 85 of them with largest entry at most 12;
  configuration 27 has one with 92 non-zero entries, largest 12 (stored:
  114, largest 8); configuration 7 one with 202 non-zero entries but largest
  33 (stored: 206, largest 10). Ring 8: 64 merges, 64 certificates, none
  smaller than stored.
- 7 + 197 + 64 = 268 certificates in the three json files, all passed
  `check_one`.
- After review: exact decisions on the support (`lattice`) for 82 ring-10
  merges and all merges of rings 9 and 8; where the box was small enough
  (23 / 8 merges at ring 10 for entries up to 12 / 100, 16 / 7 at ring 9,
  24 / 11 at ring 8) they never contradicted a solver verdict.
- `python -m src.test_reducibility`: ok. `python -m src.stage3_exact_z check 8`:
  "ring size 8: 5 rows; checked 5; all checked rows as stored".

**Measured against extrapolated.** The brief counted on seconds per merge
(2 s for the vertex step in the earlier note). Measured here under a load of
5 to 10 on 4 cores: 1.5 to 7.1 s (median 3.6 s) for the vertex step at ring
10 and 6.0 s on average for the whole record of a merge without solver (an
earlier version said "5 to 10 s for the vertex step": wrong label); with the
solver, 18 s per merge at a 5 s limit and about 40 s at a 30 s limit, because
both bounds run into the limit for nearly every target above 12. 60 s per
bound over 821 merges would have been 10 to 25 hours. Wall time used, from
the log timestamps: about 83 minutes for the 821 vertex certificates, 28
minutes for the 18 merges with 60 s, 1 minute for ring 8, 50 minutes for the
first ring-9 run (18 at 20 s, 32 at 5 s), 28 minutes for 19 and 77; then
about 2.4 hours of work for the ring-9 rerun at 30 s. (An earlier version
gave 1.5 hours, 55 and 40 minutes; those were estimates, not read off the
logs.) Peak memory of a process 200 MB (limit 300), except three `lattice`
merges of a first version that reached 294, 330 and 359 MB for about a
minute before it was replaced.

**Not as asked.** The runs of 2026-12-22 were made directly in the work tree
(its `.cache` is a link to the shared cache), not in a scratch tree with
redirected folders. The module writes no cache file; nothing but logs was
found changed there. Later runs used a redirecting wrapper.

**Failures.** Two started plans were stopped (30 s limit after 6 merges, 5 s
limit after 43 merges) and the ring-9 run with 20 s after 62; their finished
merges are in the csv files. Details in `notes/cloud-cert-search-merges.md`,
"Failures and things in doubt".

**How to repeat.** See the end of `notes/cloud-cert-search-merges.md`. The
KEEP folders of this run were in a scratch directory and are not in the
repository; the logs are `.cache/logs/b10_vertexmerges_*`.
