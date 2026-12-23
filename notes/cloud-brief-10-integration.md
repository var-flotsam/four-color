# Brief 10: the nine side tasks on one branch (2026-12-23)

Branch `brief-10`, cut from `brief-9` at 81c1a4f ("Ring 13: rows so far").
It holds the work of nine side tasks, each done and reviewed in a worktree
of its own, and one joining change in `src/stage3_exact_z.py`. This note
says what was joined, what was chosen where two tasks changed the same
lines, which statements of the tasks' own notes no longer hold on this
branch, and what was tested on the joined code.

**Nothing was run at ring size 13 or 14.** The ring-13 batch was running
from the `brief-9` tree the whole time; its tree, its lock, its folders in
`.cache/` and `results/stage3_exact_z_r13.csv` were not touched, and this
branch does not change that csv (it has the 81c1a4f version; `brief-9` has
moved on, so a later merge must keep `brief-9`'s file).

"Exact" below is the verdict of the checker (`src/check_exact_z.py`,
integer arithmetic) on a vector file. Everything said about a linear
programme (optimum, margin, bound, "no witness found") is floating point.

## What is on the branch

| Commit | Task | Files |
|---|---|---|
| 1 | verify13 | `src/verify_exact_z.py`, `src/test_verify_exact_z.py`, `notes/cloud-verify13.md` |
| 2 | szsets | `src/stage3_z_sets.py`, `results/stage3_z_sets.csv`, `results/stage3_z_pairs.csv`, `notes/cloud-z-sets.md` |
| 3 | shybrid | `src/stage3_hybrid_closure.py`, `results/stage3_hybrid_closure.csv`, `notes/cloud-hybrid-closure.md` |
| 4 | slowered | `src/stage2_degrees_four.py`, `results/stage2_degrees_four.csv`, `notes/cloud-degrees-four.md` |
| 5 | svertexmerges | `src/stage3_vertex_merges.py`, `results/stage3_small_identities_r{8,9,10}_merges.{csv,json}`, `notes/cloud-cert-search-merges.md`, `notes/cloud-svertexmerges.md` |
| 6 | densemem | `src/stage3_merge_survey.py` (changed), `notes/cloud-densemem.md` |
| 7 | roundspeed | `src/float_modular.py` (new), `src/stage3_exact_z.py` (changed), `notes/cloud-roundspeed.md` |
| 8 | repro | `src/stage3_exact_z.py` (changed), `notes/cloud-repro.md` |
| 9 | lpmem | `src/stage3_exact_z.py` (changed), `notes/cloud-lpmem.md` |
| 10 | joining | `src/stage3_exact_z.py` (`kernel_lp_witness` and two docstrings), this note |
| 11 to 14 | after the review of the branch | `results/stage2_degrees_four.csv` and its writer, `notes/cloud-verify13.md`, `src/stage3_exact_z.py` (a docstring and one record text), this note: see "After the review" |

The 27 new files of the nine tasks (3, 4, 3, 3, 9, 1, 2, 1, 1 in the order
of the table; this note first said 24, a miscount) have 27 different paths
and none existed at 81c1a4f. At commit 10 each file was as its worktree had
it, with one exception: in `notes/cloud-roundspeed.md` the absolute path of
the session's scratch folder was replaced by its last two folder names (one
sentence in "How to repeat"). Commits 11 to 13 changed four more of the
tasks' files ("After the review"). Nothing from `.cache/` is on the branch.

## The three changes of `src/stage3_exact_z.py`

- **roundspeed**: pivots by float64 elimination modulo two primes and
  exact solves by p-adic lifting (`src/float_modular.py`) for ring sizes up
  to 12, python-flint above and as the way back.
- **repro**: in the witness fallback (`kernel_lp_witness`) the kernel basis
  K and B_o K are computed exactly (`kernel_basis`, `_exact_times`,
  `_as_floats`), the optimum is recomputed with `fsum`, and the free entries
  go through `_near_fractions`; so the programme HiGHS gets does not depend
  on the BLAS library or its thread count.
- **lpmem**: the fallback has two solvers. HiGHS for a programme of at most
  `LP_DIRECT_ENTRIES` = 500,000 matrix entries, and the new
  `interior_point_margin` (on an orthonormal basis Q of the kernel, QR of a
  floating-point K) for a larger one, because HiGHS needed 20 to 30 times
  the bytes of the matrix.

The three were merged with `git merge-file` against the 81c1a4f version.

**roundspeed with repro: no conflict.** (Commit 8 is that merge result.)

**That result with lpmem: four conflicts and one place that merged without
a conflict mark but wrongly.**

1. *The constants after `NOT_FROM_ROUNDING`* (roundspeed's `FAST_UP_TO`
   against lpmem's `LP_DIRECT_ENTRIES`, `LP_GAP`, `LP_MAXIT`): both kept.
2. *The functions before `kernel_lp_witness`* (repro's four helpers against
   lpmem's `_largest_step` and `interior_point_margin`): both kept; the
   signature of `kernel_lp_witness` is lpmem's (`method`, `gap`, `maxit`,
   `say`).
3. *The docstring of `kernel_lp_witness`*: rewritten, see the choice below.
4. *The body of `kernel_lp_witness`* (repro's exact K against lpmem's
   choice of solver): rewritten, see the choice below.
5. *The last lines of `kernel_lp_witness`, no conflict mark.* The merge
   kept repro's `x = K @ free; x[rest] = free` for both solvers. On the
   interior path K has been replaced by Q, which has no unit rows on the
   free columns, so `x[rest] = free` would have written the coordinates in
   Q over entries of x: a wrong x (the exact check would then have rejected
   it or, worse for the search, no witness would have been found). Mended
   by giving each solver its own ending.

Commit 9 is an interim state on purpose: where lpmem and repro touch the
same lines it has the fallback exactly as the lpmem worktree had it
(checked: the text of `kernel_lp_witness` equals lpmem's), with repro's
helpers defined and not called. It compiles; it was not tested beyond that.
Commit 10 is the choice.

### The choice in `kernel_lp_witness`

The solver is chosen first, from the size alone (rows of O times free
columns plus one, as in lpmem), before any K is made. Then:

- **"highs" (at most 500,000 entries): repro's code, whole.** Exact K by
  one python-flint solve, exact B_o K, floats entry by entry, HiGHS, `fsum`
  for the optimum, `_near_fractions`, unit rows written exactly, and
  `k_denominator` in the record.
- **"interior" (more entries, or forced): lpmem's code, whole.** K by
  `np.linalg.solve` in floating point, Q by QR, `interior_point_margin`,
  x = Q w / t. No exact K, no `_near_fractions`.

Why the exact K is not used on the interior path: `kernel_basis` and
`_exact_times` hold K and B_o K as lists of Python integers. For
configuration 457 of ring 13 (58,474 rows of O, 3,755 free columns, 11,298
partitions) that is 42 million and 220 million Python integers, by
arithmetic well above 5 GB for the second alone, before any float matrix
exists. lpmem's whole point is that the fallback fits beside the 5.2 to
5.3 GB the pivot stage already takes there. This is arithmetic from the
sizes, not a measurement. On the HiGHS path the size limit bounds rows of O
times free columns, so B_o K is small there; K itself (partitions times
free columns) is small only where O is not: at ring 12 at most 25 free
columns for 19,000 rows of O. In the tracked rows of rings 6 to 12 the
programmes of HiGHS size have at most 94 free columns (328 of ring 10 and
44 of ring 11; 47 at ring 12, configuration 580), and none of the 17
ring-13 rows at 81c1a4f is of that size (O has 57,142 rows or more, so at
most 7 free columns would be). A configuration with a few dozen rows of O
and thousands of free columns would take the HiGHS path with a K of
several GB at ring 13 (arithmetic) and a python-flint solve with thousands
of right-hand sides. None is on record; the code does not guard against
it; under `run` the address-space limit would end the step with a
MemoryError row (not kept), not with a wrong result. The docstring of
`kernel_lp_witness` first said the free columns were bounded by the limit;
commit 13 says this instead.

A second reason: Q comes from a floating-point QR, so the interior path
would depend on the library even with an exact K in front of it.

### What no longer holds of each note

Of `notes/cloud-lpmem.md` and its report:

- "For every fallback seen up to ring 12 the default path is the old HiGHS
  code unchanged" does not hold: the default path for them is HiGHS with
  repro's exact K.
- "390 on the HiGHS path reproduces its tracked hash" (text hash
  e23482d797ad) does not hold: 390 now gives ab5b2632e634 (below). 176's
  1e237514b5e1 and 175's c6863ec70eed are not what the branch gives either:
  58a5007b066c and 7b2e90cc8d50. 71 of ring 11 still gives its tracked
  hash d3905aace218.
- The cost of the HiGHS path is no longer only HiGHS's 20 to 30 times the
  matrix: the exact K adds one python-flint solve with the pivot matrix.
  Measured here at ring 12 (175, 176, 390): 46 to 53 s in the fallback, and
  the process peak rises from 508 to 561 MB at the fallback's entry to
  1,042 to 1,043 MB at its end. At ring 13 neither is measured.
- "The process peak equalled the pivot-stage peak, so the fallback did not
  raise it" was measured with the old pivots. With roundspeed's float path
  the pivot stage peaks lower, and the fallback is now the highest point of
  the process in the forced runs below (11/334: 123 MB at entry, 176 MB at
  the end, interior; 11/330 forced to HiGHS: 128 MB to 642 MB).
- Holds as written: everything about `interior_point_margin` itself, the
  record texts, the choice by size, and the ring-13 estimate and retry
  command (460 and 457 take the interior path, which is lpmem's code; but
  see "Open" for the pivots at ring 13, which roundspeed leaves to
  python-flint, as lpmem assumed).

Of `notes/cloud-repro.md` and its report:

- "The matrix handed to the solver is the same bits on any machine or
  thread count" holds **only on the HiGHS path**. A programme above 500,000
  entries (none on record up to ring 12 unless forced; 460 and 457 of ring
  13) goes to the interior path with a floating-point K, as before repro.
  The witness found there, and so the file and its hashes, may differ with
  the BLAS library and its thread count. Not tested here (one thread only).
- The near-tie guard `_near_fractions` is likewise not applied on the
  interior path.
- `k_denominator` is in the record only for "highs".
- Holds, and was checked again here: the four files of repro's table. 175,
  176 and 390 of ring 12 from this branch are byte for byte the files of
  repro's scratch trees A and C; 71 of ring 11 is the tracked file.
- repro's timing (fallback 85 to 135 s at ring 12, whole rounding 329 to
  525 s) is superseded: with roundspeed's linear algebra around it the
  whole rounding of 175, 176, 390 took 60, 69, 69 s here, of which the
  fallback 46, 53, 51 s. `kernel_basis` itself still uses `fmpz_mat.solve`,
  not the lifting.

Of `notes/cloud-roundspeed.md`:

- "Vector files byte-identical to the tracked ones on 29 configurations of
  ring 12" included 390. On this branch 390 is no longer the tracked file
  (repro's change, above). 347, 410 and 556 were rerun here and are.
- The tracked rows and the files in `.cache/exact_z_r12/` of 175, 176 and
  390 are exact and valid but are not what this branch computes. They were
  left as they are. To replace them after the batch has ended:
  `python -m src.stage3_exact_z 12 1 175 176 390 redo=all`, then `check 12`
  (file SHA-256 to expect: 2f2ed9ff1665..., ff07de1a9256...,
  eb3326dd17dc...; text SHA-256 7b2e90cc8d50..., 58a5007b066c...,
  ab5b2632e634...).

## Tests on the joined code (commit 10)

All of these ran with the default linear algebra: the float path at rings
6 to 12, not the python-flint path a ring-13 `run` takes ("After the
review").

One process at a time, `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`, Python
3.13.18, numpy 2.5.3, scipy 1.18.1, python-flint 0.9.0, on the machine the
ring-13 batch was running on. The rounding was redone in scratch trees
(`CACHE` and `RES` of `src.check_exact_z` and `src.stage3_exact_z` pointed
at an empty tree with links to the cached dense answers and the tracked
merge-survey tables; `batch(..., redo="all")`, one worker). Largest
process peak of anything below: 1,043 MB.

| Test | Outcome |
|---|---|
| `python -m src.test_reducibility` | `ok` (with `.cache/sets_r6.npz` and `sets_r7.npz` present: "After the review") |
| `python -m src.stage3_exact_z check 6` ... `check 11` | 1, 1, 5, 8, 31, 81 rows; each "all checked rows as stored" |
| Rounding redone, rings 6 and 7 (1 + 1) | files byte for byte the tracked ones; rows equal |
| Rounding redone, ring 8 (all 5) | 5 of 5 files byte for byte the tracked ones; rows equal |
| Rounding redone, ring 9 (all 8) | 8 of 8, likewise |
| Rounding redone, ring 10 (all 31) | 31 of 31, likewise; 14 s |
| Rounding redone, ring 11 (all 81; 71 named by itself, it has no complete dense answer) | 81 of 81, likewise, 71 (HiGHS fallback with exact K) included; 125 s against 1,317 s tracked; peak 234 MB |
| Rounding redone, ring 12: 347, 410, 556 | exact; file SHA-256 as in the tracked rows (their files are not in `results/`, so hash against the row, not bytes against a tracked file); 347's row differs in `attempts` only, as roundspeed's note says; peaks 702, 466, 540 MB |
| Rounding redone, ring 12: 175, 176, 390 | exact, Z_0 9,854 / 9,854 / 7,529 as tracked; **files differ from the tracked rows as repro's note says** and equal repro's files byte for byte; 390 done twice, same bytes; peaks 1,043, 1,043, 1,042 MB |
| Fallback forced, cached x negated, 11/334 | rounding of the cached x fails in the exact check at D = 10^12; interior path, 15 steps, margin 0.196238, bound 0.197936; exact, Z_0 44 as tracked; peak 176 MB |
| Fallback forced, cached x negated, 11/124 | same sequence; interior, 18 steps, margin 0.0884785, bound 0.0887934; exact, Z_0 162 as tracked; peak 168 MB |
| The same, 11/330, solver forced to HiGHS (314 free columns: the exact K with a denominator of 42 digits) | exact, Z_0 10 as tracked; fallback 33.5 s; peak 642 MB |
| 12/175 with the solver forced to interior | exact, Z_0 9,854; 12 steps; peak 719 MB |
| `python -m src.float_modular` | 40 matrices, every result as python-flint gives it |
| `python -m src.test_verify_exact_z` | `ok (246 cases)` |
| `python -m src.stage3_z_sets selftest` | `selftest: ok` |
| `python -m src.stage3_hybrid_closure regress` | rings 10 and 11: 31 of 31 and 81 of 81 rows as stored |
| `python -m src.stage2_degrees_four verify` | both contracts: side conditions hold, no surviving colouring extends |
| `python -m src.stage3_vertex_merges check 8`, `9`, `10` | 64, 197, 7 certificates re-checked from scratch, all ok |
| Every module of `src` imported with `fcntl` and `resource` blocked | 39 of 41 import, all of brief 10 among them. The two that do not are older and unchanged here: `src/stage3_identity_rewrite_r10.py` (`import resource` at the top) and `src/stage3_shared_identities.py` (a script that reads `sys.argv[1]` when imported) |

The forced runs give other files than the tracked ones for their
configurations (another witness), as they must; they were written to a
scratch tree only. The margins, bounds and step counts of 334 and 124 are
those of lpmem's own runs.

A first pass of rings 8 to 11 showed every row differing in the column
`survey_csv` ("no row" instead of "equal"): the scratch tree had no
merge-survey tables. The files were byte-identical already; the pass was
repeated with the tables linked in, and that is what the table reports.

## After the review (commits 11 to 14)

Three reviewers read the branch at commit 10 (7a993f5) and reran parts of
it. They refuted nothing in the merge. What they found, and what was done:

- **`results/stage2_degrees_four.csv` had CRLF line ends** (the csv
  module's default; no csv tracked at 81c1a4f has them). A plain `git am`
  strips them without a message, so the applied tree was not the tree of
  the branch. Commit 11: the same three lines with LF, and the writer in
  `src/stage2_degrees_four.py` has `lineterminator="\n"` as the other
  writers of `results/` have. `python -m src.stage2_degrees_four verify`
  on the LF file: both contracts hold.
- **`notes/cloud-verify13.md` had this session's absolute worktree paths**
  in its ring-13 command block. Commit 12: placeholders (`ROOT_OF_THE_TREE`,
  `CSV=PATH_OF_THE_BATCH_CSV`); the commands are otherwise the same.
- **The docstring of `kernel_lp_witness` gave a bound on the free columns
  that is not one** (above, "The choice"). Commit 13: wording only.
- **The record of a singular pivot matrix in the fallback said "in
  floating point" for both solvers.** On the HiGHS path it comes from the
  exact solve in `kernel_basis`. Commit 13: that case is recorded as "the
  pivot matrix is singular (exactly: the python-flint solve of the kernel
  basis says so)"; the interior path keeps the old text. Tried on a
  made-up singular 2 x 2 pivot matrix: each path raises with its own
  text. It cannot arise for true pivots, and no computed number changes.
- **The count of new files** in this note was 24; it is 27 (corrected
  above).
- **The python-flint path was not run by the tests of commit 10.** Every
  rounding test in the table above ran with the default linear algebra,
  which is the float path at rings 6 to 12, while a ring-13 `run` takes
  python-flint pivots and solves by default (`fast_for(13)` is False). One
  reviewer ran it on a scratch copy of 7a993f5 with `EXACT_Z_LINEAR=flint`,
  one thread: rings 8, 9, 10 in full (5, 8, 31) and ring 11 in full (80 in
  the batch and 71 by name); all 125 files have the SHA-256 of the tracked
  rows and all other row columns are equal; ring 11 took 786 s, peak
  215 MB. The same reviewer forced the fallback at ring 11 on that path
  for 334, 124 (interior) and 71 (HiGHS): the same x and file as with
  float pivots (for 44 the python-flint run's output was cut off and not
  repeated). That is the reviewer's run, on commit 10, not repeated on the
  later commits (which change no computed number), and not at ring 12.
- **Fallbacks forced by the reviewers on other configurations** (cached x
  negated, zeroed or rolled): 11/47, 11/404, 11/116, 12/141 (interior, up
  to 1,403 free columns by 19,302 rows of O), 11/342, 11/17, 10/29
  (HiGHS), 11/568, 10/327, 9/25 (both); every file exact by
  `src/check_exact_z.py`, Z_0 as tracked. The interior path at ring-13
  size (3,755 free columns, 58,474 rows of O) remains unrun.
- **`python -m src.test_reducibility` needs `.cache/sets_r6.npz` and
  `.cache/sets_r7.npz`** (`rounds_for_ring` of `src/stage3_grouping.py`):
  in a fresh clone without `.cache` it stops with FileNotFoundError
  instead of printing `ok`. The same at 81c1a4f; the three files involved
  are unchanged on this branch and are not files of this brief, so this
  was left as it is. Every `ok` reported here was with the two files
  present.
- **The integration worktree's `.cache` was a link to the shared cache**
  that also holds the running batch's lock and folders. It is not on the
  branch. Looked at afterwards: nothing in the shared cache outside the
  batch's own folders and log was changed after the link was made. The
  tests of commits 11 to 13 below were run from a scratch copy of the
  tree instead, with links to the single cache entries of rings 6 to 12
  only, and the link in the worktree was removed.

Tests on commit 13 (8fb317b; commit 14 is this note only), in a scratch
copy made with `git archive`, one process at a time, one thread, under an
address-space limit of 1.5 GB, default linear algebra (float at these ring
sizes):

| Test | Outcome |
|---|---|
| `python -m src.test_reducibility` | `ok` |
| `python -m src.stage3_exact_z check 6` ... `check 11` | 1, 1, 5, 8, 31, 81 rows; each "all checked rows as stored" |
| Rounding redone, rings 6 to 11 (1, 1, 5, 8, 31, 81; 71 by name) | 127 of 127 files byte for byte the tracked ones; rows equal; ring 11 in 126 s, peak 234 MB |
| Rounding redone, ring 12: 347, 410, 556 | exact; file SHA-256 as in the tracked rows; 347's row differs in `attempts` only, as before |
| Rounding redone, ring 12: 175, 176, 390 | exact; file SHA-256 2f2ed9ff1665, ff07de1a9256, eb3326dd17dc and text SHA-256 7b2e90cc8d50, 58a5007b066c, ab5b2632e634, the values given above for this branch (not the tracked rows'); peak 1,043 MB |
| Fallback forced, cached x negated, 11/330 on HiGHS and 11/334 (interior, 15 steps, margin 0.196238) | exact, Z_0 10 and 44 as tracked; peaks 643 and 177 MB |
| `python -m src.stage2_degrees_four verify` (LF csv) | both contracts hold |
| `python -m src.float_modular`, `python -m src.test_verify_exact_z` | 40 matrices as python-flint; `ok (246 cases)` |
| Every module of `src` imported with `fcntl` and `resource` blocked | 39 of 41, the same two older modules failing |
| `git format-patch 81c1a4f..brief-10 --stdout`, then plain `git am` in a fresh clone at 81c1a4f | see the last paragraph of this section |

Not rerun on commit 13: `stage3_z_sets selftest`, `stage3_hybrid_closure
regress`, `stage3_vertex_merges check` (their files are unchanged since
commit 10).

The patch check (which the tests of commit 10 had left out): the patch of
commits 1 to 13 with this note as it was before this paragraph (14
messages) was applied with a plain `git am` in a fresh clone checked out at
81c1a4f. Status 0, and the tree that results is the tree of the branch
(the same tree hash; `git diff` empty), with no whitespace warning. In
that clone, `python -m src.test_reducibility` prints `ok` once the two
cache files named above are copied in. The reviewer's check of the patch
of commit 10 had given a tree differing in the CRLF csv. The check was
repeated on the final patch after this paragraph was written; its outcome
is in the session's report, not here.

## Not done, and open

- Nothing at ring 13 or 14. On this branch a ring-13 `run` takes
  python-flint pivots and solves (roundspeed's default above ring 12), and
  460 and 457 would take the interior fallback; none of that has run. The
  python-flint path on the joined code has been run at rings 8 to 11 only,
  by a reviewer ("After the review").
- The HiGHS path has no guard against many free columns with few rows of
  O ("The choice"); none is on record.
- Ring 12: 6 of 175 configurations redone on the joined code. `check 12`
  was not run.
- More than one BLAS thread was not tried (one thread was the rule here),
  so the thread independence of the HiGHS path rests on repro's test of the
  same lines, and the thread dependence of the interior path on reasoning.
- The exact K on the HiGHS path at ring 13: time and memory unmeasured.
  Before the fallback of a ring-13 configuration with few free columns is
  relied on, it should be measured with the batch stopped.
- `kernel_basis` could use the lifting roundspeed provides instead of
  `fmpz_mat.solve`; not tried.
- The intermediate commits were not tested one by one; only commits 10
  and 13 were.
- `densemem`'s change of `two_sided` was not rerun here beyond what the
  module's importers exercise (`test_reducibility`, the checks above); its
  own comparisons are in `notes/cloud-densemem.md`.
- The two older modules that do not import without `resource` or without
  arguments were left alone: they are not files of this brief.
