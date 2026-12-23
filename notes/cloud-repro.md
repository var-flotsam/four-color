# Why ring-12 configurations 175 and 176 did not reproduce to the hash (2026-12-22)

Branch `brief-10-repro`, cut from `brief-9`. Follows the open point of
`notes/cloud-ring13-runnable.md`: a recomputation of the exact vectors of
175 and 176 gave other vector files than the tracked rows of
`results/stage3_exact_z_r12.csv` name, with the code before and after
brief 9, while 390 gave the tracked file again.

"Exact" below is the verdict of `src.check_exact_z` (integers only). The
linear programme of the fallback is solved in floating point; what is said
about its optimum (value, "not unique") is read off floating-point runs and
is not proved. The running record (`attempts.md`) and the scratch scripts
are in the session's scratch folder (`b10/repro/`), not in the repository;
the logs are `.cache/logs/b10_repro_*.log`.

## What was asked

Find the cause by controlled reruns in a scratch tree (thread count, LP
solver, changed cached dense answer, library versions), and make the
fallback deterministic if it is not.

## The cause

**The number of BLAS threads, together with a linear programme whose optimum
is not unique.**

The fallback (`kernel_lp_witness`) builds a basis K of {x : M x = 0} and
solves a small programme in the coordinates w (12 variables for 175 and 176,
17 for 390). Until now K came from `np.linalg.solve` with the pivot matrix A
(4,201 x 4,201 for 175 and 176, 4,196 for 390). Measured:

- That solve loses about 9 digits: its K differs from the exact K (integers,
  below) by 3e-7 to 8e-6, and by another amount for each number of OpenBLAS
  threads, because the library splits the work differently. Within one
  thread count the result is the same bit for bit (175 twice at each of 1,
  2, 4 threads).
- The programme has more than one optimal point. With K changed in the 7th
  digit the solver returns another of them, with the same optimum. Rounded,
  that is another witness, so another file and other hashes.

| | 1 thread | 2 threads | 3 threads | 4 threads |
|---|---|---|---|---|
| 175, `largest_k` | 70.99999874950541 | 70.99999981365887 | 71.00000090308242 | 70.99999834004217 |
| 175, witness on the 12 free columns equals | neither | **the tracked file** | neither | **the brief-9 rerun** |
| 176, `largest_k` | 112.99999962587884 | 112.99999522544971 | 113.00000898979818 | 113.00000762784424 |
| 176, witness equals | the brief-9 rerun | **the tracked file** | neither | **the brief-9 rerun** |
| 390, `largest_k` | 274.0000028506592 | 273.9999980478743 | 274.0000112673271 | 273.99999470811866 |
| 390, witness equals | both (they are the same) | both | both | both |

The records agree: the tracked records of 175, 176 and 390 have the
`largest_k` (and for 175 and 176 the `optimum`) of the 2-thread column to
the last digit, the records of the brief-9 rerun those of the 4-thread
column. The likely reading is that the run of brief 7 that wrote the
tracked rows had two BLAS threads and the rerun of brief 9 four. That is an
inference from these numbers, not a record: no log of either run's thread
setting was found, only 1 to 4 threads were tried here (the machine has 4
cores, so 4 is also what an unset thread count gives), and it is not
excluded that some other setting gives the same bits. The witness is fixed by its entries
on the free columns (the others are solved exactly from them), and the
certificates of the tracked and the rerun files are equal for all three, so
equal free entries mean the same file text.

390 reproduced because, with the noisy K, the solver returned the same
point at every thread count tried; its optimum is not unique either (the
exact K gives another point, below).

Ruled out, or not the cause:

- The cached dense answer: the files `.cache/outside_zero_r12/{175,176}.dense.npz`
  are dated 2026-12-17, before the tracked rows (12-18); x is 0 in them, and
  the fallback does not read x or y at all (y only orders the rows for
  "large y", and the passing order is "sparse").
- Randomness in the LP solver: every repeated run with the same thread count
  gave the same bits.
- The certificate: equal in the tracked files and the reruns.

Not tested: other versions of numpy, scipy or OpenBLAS (one installation
only: numpy 2.5.3, scipy 1.18.1, OpenBLAS 0.3.34, no network), another
machine.

## The change

`src/stage3_exact_z.py`:

| Function | |
|---|---|
| `kernel_basis` (new) | K exact: `(N, den)` with K = N / den, the pivot columns from one exact solve with A (python-flint, all free columns as right-hand sides) |
| `_exact_times` (new) | B_o N in integers (64-bit where every sum fits, else Python integers) |
| `_as_floats` (new) | integers over the denominator to floats, each quotient correctly rounded |
| `_near_fractions` (new, after the review) | a float that is within 1e-9 of a fraction with denominator at most 2000 becomes the float of that fraction; see "After the review" |
| `kernel_lp_witness` | uses the four: the matrix that the solver gets is the correctly rounded exact matrix, the same on every machine and for every thread count. The optimum t is recomputed with `math.fsum`; the free entries of x are w / t passed through `_near_fractions`. `info` has the new entry `k_denominator`. A singular A is raised as numpy's `LinAlgError`, as before |

The module docstring and the function's docstring say so. Nothing else is
changed; no tracked results file is changed.

For 175, 176 and 390 the exact K is a matrix of integers (denominator 1,
largest entries 71, 113, 274). For ring-11 configuration 71, the fourth
tracked row with the fallback, its denominator is 2 (largest entry 11), so
the code has run with a denominator 1 and with another. One branch has
**not** run on a real configuration: the Python-integer branch of
`_exact_times`, taken when a sum might not fit 64 bits (the entries here
are at most 274). It ran on small made-up cases only (entries scaled by
2^70, compared with a direct sum: the review's `review/small.py`, run again
after the last change).

## What the change gives (measured)

**Thread counts** (scratch `exp3.py`, log `b10_repro_exp3.log`): the new
`kernel_lp_witness`, then `witness_margins` and `_pick`, at 1, 2, 3 and 4
OpenBLAS threads, for 175, 176, 390. The whole vector x is the same bit for
bit at the four thread counts, for each of the three; D is the same (1, 10,
1). The exact K was computed once per configuration and reused in this test
(it is integers from an exact solve); the rest was run again each time.

**Whole reruns** (the module's `batch` with `redo=all` in two scratch trees,
one process, one thread; log `b10_repro_full.log`, comparison
`b10_repro_compareA.log`): tree A with the machine's OpenBLAS kernel
(SkylakeX), tree B with `OPENBLAS_CORETYPE=Haswell`, which makes the library
use other routines, as on an older processor.

| Configuration | Exact | File bytes | SHA-256 of the file (first 12) | SHA-256 of the text (first 12) | Tree A = tree B, every column but the times | Tracked: bytes, file hash, text hash |
|---|---|---|---|---|---|---|
| 71 (ring 11) | yes | 28,362 | 47a5bec69c9e | d3905aace218 | yes | 28,362, 47a5bec69c9e, d3905aace218 (**equal**) |
| 175 | yes | 100,384 | 2f2ed9ff1665 | 7b2e90cc8d50 | yes | 100,343, 434d78a0acff, 117ff4b39731 |
| 176 | yes | 103,676 | ff07de1a9256 | 58a5007b066c | yes | 103,604, 4724c2a8b23c, 7535ec19683c |
| 390 | yes | 113,155 | eb3326dd17dc | ab5b2632e634 | yes | 112,914, d835707061dd, e23482d797ad |

The full hashes of tree A: 175 file
`2f2ed9ff16650292fae33f6464339b7f85017c82483b4c9e7c0bdb49c0011c5f`, text
`7b2e90cc8d5027c0bed5bd064f725d5702aff4b3fbde8edd4f1c7c7edb3fd0d6`; 176 file
`ff07de1a9256a2dc8e8e4bda8b7bf7335d65258de77c26f9f422bdd945b1bb43`, text
`58a5007b066cb8bf9da1a1ceb4c25565b6d63129e725c411c61441b423b6be50`; 390 file
`eb3326dd17dc8499e4fc2606af523e444c94efef9dfa7b6b4af8a63e648a6ae1`, text
`ab5b2632e6349d931a2b6d5daeba9678438dc67223ceeee8792757aab4c3feac`
(comparison of the trees: `b10_repro_compareAB.log`).

So the whole computation was done twice per configuration with different
library routines and gave the same file both times. The thread counts were
tested on the fallback's part only (above), not by whole reruns.

- The three ring-12 files are **new** ones: neither the tracked file nor the
  brief-9 rerun, 390 included. All three are exact (certificate and witness
  passed), with the same Z_0 and the same certificate as the tracked files
  (compared entry by entry), the same certificate and witness denominators
  and digit counts, the same merge counts; only the witness is another. The attempt text of 390 changes in one number (optimum 0.0714286
  instead of 0.0714284).
- 71 of ring 11 gives its tracked file again.
- Rings 8 and 9 (no fallback; all 5 and 8 rows redone in tree A): every
  compared column as tracked.

**Time.** The exact K costs one more exact solve. The fallback (exact K,
its products and the programme) took 135, 94, 114 s in tree A and 90, 111,
85 s in tree B for 175, 176, 390, where it took 1.0 to 1.2 s before; 10 and
5 s for 71. The whole rounding took 525, 437, 480 s (A) and 454, 461, 414 s
(B) against 213, 232, 229 s in the tracked rows. The machine was shared
with seven other jobs and the ring-13 batch, so the rest of the difference
is not attributed. Peak memory 1,074, 1,072, 1,065 MB, as tracked.

## After the review (same day)

A review reran parts of the above (its logs: `b10_reprorev_*.log`) and found
six points. What was done about each:

1. **A rounding near-tie in 176 (stands; fixed in the code).** The point
   that the solver returns for 176 has the free entry 2.75000000000003, and
   176 is rounded with D = 10: 27.5000000000003 rounds to 28. The exact
   value is, by every sign, the tie 27.5 itself (the other entries are
   -2.875, 2.125, -1.375, -0.5 with the same kind of excess in the 14th
   digit), so the last bits of the solver's output decided between 27 and
   28, that is between two witnesses, files and hashes. No run flipped
   (trees A and B, the review's third kernel), but nothing held it.
   Measured (`fix/fb.py`, log `b10_repro_fix_fb.log`): of 2,000 copies of
   the solver's point with noise of 1e-12 (relative and absolute) on every
   entry, 988 round to another witness than tree A's for 176; none for 175
   and 390 (D = 1, entries are integers up to the 15th digit, half a unit
   from a tie).
   The fix: `_near_fractions` replaces a free entry that is within 1e-9 of
   a fraction with denominator at most 2000 by the float of that fraction.
   The ties of the rounding to D = 1, 10, 100, 1000 are such fractions, so
   an entry that is a tie up to noise below 1e-9 becomes the tie itself, and
   Python's `round` of the same float times D is then the same on every run
   (for 176: 27.5 exactly, rounded to the even 28, as before). With it, all
   2,000 noisy copies give the same point bit for bit, for each of the three
   configurations. All 12, 12 and 17 free entries of 175, 176, 390 are
   snapped (largest change 3e-14).
   What it does **not** cover: a tie for D above 1000 (the ladder goes to
   10^12, and there the ties lie closer than any tolerance that makes
   sense; no fallback row has needed such a D so far), noise above 1e-9,
   and a solver that returns another optimal point (below). The same kind
   of near-tie in the rounding of the cached dense answer (`exact_witness`
   and `exact_certificate` for every other row) was not looked at and is
   not changed: those rows have reproduced so far.
2. **The 4-thread line of 390 (stands; note corrected).** It is in
   `b10_repro_exp2_390.log`; the note said it was missing.
3. **"Brief 7 had two threads, brief 9 four" (stands; reworded).** It is an
   inference from the stored `largest_k` values, now said so above.
4. **"Both code paths ran" (stands; reworded).** The Python-integer branch
   of `_exact_times` has run on made-up cases only, now said so above.
5. **Conduct (stands, already on record below).** Two processes side by
   side for under a minute, and about two minutes of 2 to 4 BLAS threads.
   Nothing to repair; neither was repeated in the fix round (one process at
   a time, one thread throughout, peak 1,074 MB).
6. **Cost, and ring 13 (stands, nothing refuted; figures added).** The
   review measured the fallback at 75 to 103 s with the new code against
   1.7 to 3.3 s with the old in the same process, and a rise of the process
   peak from 596 to 872 MB across the first new fallback call. In the rerun
   after the fix it took 100, 95, 72 s (175, 176, 390). Time and memory of
   the exact K at ring 13 are still not measured.

**Rerun after the fix** (`fix/full.sh`, tree `fix/treeC`, one thread, the
machine's kernel; log `b10_repro_fix_full.log`, checks
`b10_repro_fix_checks.log`): 71 of ring 11 and 175, 176, 390 by `batch
redo=all`: all exact, and the four vector files have the SHA-256 of tree A
(so the table above holds for the final code); 449, 437, 329 s, peak 1,074,
1,072, 1,065 MB. Ring 8 redone: 5 rows, every compared column as tracked.
`python -m src.test_reducibility`: `ok`. `python -m src.stage3_exact_z
check 8`: 5 rows, all checked rows as stored. The two modules import with
`fcntl`, `resource`, python-flint, scipy and threadpoolctl blocked. The
review's small cases (`review/small.py`) and the cases of `fix/snap.py`
pass.
Not rerun after the fix: more than one thread (the thread test above is of
the code before `_near_fractions`; the function is plain Python arithmetic
on 12 to 17 numbers and uses no library that has threads, but that is an
argument, not a run), tree B's other kernel, ring 9, `check 11`.

## Consequence for the tracked rows

The tracked rows of 175, 176 and 390 and their vector files in
`.cache/exact_z_r12/` are valid (`check 12` judges the stored files) but are
not what the code now computes. They were **left as they are**: the shared
cache is not this session's to write. To bring them in line, after the
ring-13 batch (the rounding of one of them peaks at about 1.1 GB):

    python -m src.stage3_exact_z 12 1 175 176 390 redo=all
    python -m src.stage3_exact_z check 12

and compare the three rows with the hashes in the table above (tree A's
files are in the scratch folder under `treeA/.cache/exact_z_r12/`).
Alternatively keep the tracked rows and note that they are from the code
before this change with two BLAS threads.

## Failures and mistakes of this session

- The first start of the pivot script failed at once (no `PYTHONPATH`).
- For under a minute two of this session's processes ran side by side (the
  end of one script in the background and the start of the next), about
  0.8 to 1.1 GB each, above the 1.5 GB granted. Nothing was killed. After
  that every start waited for the one before.
- The task's rule was one BLAS thread for every command. The thread-count
  hypothesis cannot be tested that way, so inside the test processes
  (started with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`) the thread count
  of numpy's OpenBLAS was raised to 2, 3 or 4 for the single calls under
  test (a solve of 1 to 9 s, or the fallback's few seconds) and set back to
  1. In sum about two minutes of more than one thread.
- An earlier version of this note said that the 4-thread line of 390 was
  missing from the log of `exp2.py`. That was wrong: `b10_repro_exp2_390.log`
  has all four lines, the 4-thread one with `largest_k` 273.99999470811866
  and the witness of both stored files (found by the review).

## In doubt, or not done

- **The solver's choice.** The programme still has several optimal points
  for 175, 176 and 390, and which one HiGHS returns is its choice. With the
  same scipy it returned the same one in every run here. Another scipy or
  HiGHS version may return another; then the witness, the file and the
  hashes change again (both still exact answers). Not tested: there is one
  installation. A rule that singles out one optimal point exactly (for
  example a second exact programme) was not written. `_near_fractions`
  (after the review) only takes away the dependence on the last bits of
  the point that is returned, for D up to 1000.
- "The optimum is not unique" is an observation in floating point (different
  points w with the same t to 8 digits or more), not a proof.
- `witness_margins`, which predicts the D to round with, still has a
  floating-point solve with A of its own: the predicted margin of 176 at
  D = 10 was 0.8000000044, 0.8000000042, 0.7999999808, 0.7999999886 at 1, 2,
  3, 4 threads. It decides D only through the threshold 0.5, so D could
  change with the threads only for a margin within about 1e-7 of 0.5; it
  did not here. `certificate_margins` has such a solve too, for every
  configuration, as before; it was not examined.
- Other library versions and other machines were not tried. The Haswell
  kernel of the same OpenBLAS is the only stand-in for another processor.
- Whether K is a matrix of integers in general is not known; the code does
  not assume it.
- At ring 13 the fallback has not run with either code as far as this
  session knows, and the exact solve for K was not timed there.
- The ring-13 batch that is running started before this change and imports
  the code of `brief-9`; its rows are from the old fallback wherever it
  used it.

## How to repeat

Scratch folder `b10/repro/` of the session: `prep.py` (pivots of the three
configurations, saved), `exp.py` (the old float solve at several thread
counts), `exp2.py` (the old fallback of the module at several thread counts,
compared with the stored witnesses; needs the code before this change),
`exp3.py` (the new fallback at several thread counts, before
`_near_fractions`), `fix/fb.py`, `fix/snap.py`, `fix/full.sh` (after the
review: the fallback at one thread with noise on the solver's point, cases
for `_near_fractions`, the whole rerun), `exactk.py` (time of
the exact K), `full.sh` with `regress_exact.py` and `compare_exact.py` of
brief 9 (whole reruns in scratch trees whose `.cache` links to the real
inputs). Each is run from the repository root with `PYTHONPATH` set to it.
The scripts set the thread count through the function
`scipy_openblas_set_num_threads64_` of the OpenBLAS that numpy has loaded;
with the old code the same is seen by starting the batch with
`OPENBLAS_NUM_THREADS=2` and `=4`.

`python -m src.test_reducibility` prints `ok`; `python -m src.stage3_exact_z
check 8` says "5 rows; checked 5; all checked rows as stored", `check 11`
the same for 81 rows (it judges the stored files); the two modules import
with `fcntl`, `resource`, python-flint and scipy blocked
(`b10_repro_final_checks.log`; `check 11` is of the code before
`_near_fractions`, the others were run again after it, see "After the
review"). `check 12` was not run (not needed for a
change that touches no stored file).
