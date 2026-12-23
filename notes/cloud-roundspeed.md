# Time of the exact rounding: where it went and a faster linear algebra (2026-12-22)

Branch `brief-10-roundspeed`, cut from `brief-9` (commit `81c1a4f`).

**What was asked.** The exact rounding (`src/stage3_exact_z.py`) takes about
20 minutes for a ring-13 configuration. Profile the stages on rings 11 and
12, say what dominates and why, and make it faster without changing a byte
of any vector file on rings 8 to 11 and on at least 10 ring-12
configurations. Report measured speedups per stage on ring 12 and an
extrapolation to ring 13, labelled as such.

**Result in one paragraph.** The time was in dense linear algebra modulo a
61-bit prime and in exact solves that each started from nothing. Both are
replaced: pivots by elimination modulo two small primes in float64 arrays
(the numpy matrix product does the work), exact solves by p-adic lifting
with one inverse per row order. On three ring-12 configurations measured
side by side the pivots take 13 to 17 times less processor time and the
solves 19 to 25 times less. The vector files are byte-identical to the
tracked ones on every configuration of rings 6 to 11 (127 files) and on
29 ring-12 configurations (18 in the session, 11 others by the reviewer).
**Nothing was run at ring 13** (the task forbade it: a batch was using the
memory). The ring-13 figures below are extrapolations and say so, and
**above ring size 12 the old linear algebra stays the default**: the new
one is taken there only with `EXACT_Z_LINEAR=float` (section "Changed
after review").

What is exact and what is not: the new code only chooses pivots and
proposes vectors. Every solution is confirmed in whole numbers (Python
integers) before it is used, and every file is judged by
`src.check_exact_z`, which was not touched and uses none of the new code.
All times are wall-clock or processor seconds on a shared machine and are
measurements, not guarantees.

## Where the time went (old code)

Sources: the tracked csv of ring 12 (175 rows), a cProfile run at ring 11
(`.cache/logs/b10_roundspeed_prof_old_r11_47.log`), and the stage benchmark
`bench.py old` (`.cache/logs/b10_roundspeed_bench.log`).

| | Pivots | Choice of D | Exact solves | Checker and counts | Total |
|---|---|---|---|---|---|
| Ring 11, 81 rows, sum of the csv columns | 526.2 s | 109.2 s | 620.8 s | 45.1 s | 1,317.4 s |
| Ring 12, 175 rows, sum | 13,804 s | 491 s | 18,164 s | 552 s | 33,199 s |
| Ring 12, share | 42 % | 1.5 % | 55 % | 1.7 % | |
| Ring 13, the 15 rows the batch had made when this was written, median | 645.9 s | 8.8 s | 480.2 s | 23.1 s | 1,162.2 s |

(Ring 11 sums are from `notes/cloud-exact-z-small-rings.md`; ring 12 from
the csv columns `seconds_*`; ring 13 from `.cache/exact_z_r13/*.json`, read
only, 15 files.) So 97 % of the ring-12 time is pivots and solves.

Why, stage by stage (ring 12, configuration 361: M is 17,954 x 4,213 with
2.9 % ones, rank 4,205; processor seconds from `bench.py old`):

| Stage | Seconds | What it does |
|---|---|---|
| Row pivots (`first_independent_rows`) | 92.0 | Blocks of 4,213 rows; per block a dense `nmod_mat` product, a reduced echelon form and a null space, all modulo 2^61 - 1. The matrix is given to python-flint as a Python list of 17.7 million numbers per block |
| Column pivots (`first_independent_columns`) | 24.6 | A second reduced echelon form, of the 4,205 pivot rows, from nothing |
| Certificate solve (`fmpz_mat.solve`, A^T) | 80.7 | A third elimination of the same 4,205 x 4,205 matrix, inside python-flint |
| Witness solve (`fmpz_mat.solve`, A) | 80.5 | A fourth |

- **The sparsity is not used.** M has 2 to 3 % ones (measured); every
  stage of the old code is dense work (read from the code). That it
  cannot easily be used, because elimination fills the matrix in, is my
  reasoning and was **not measured**: no sparse elimination was tried and
  no fill-in was counted.
- **The modulus is expensive.** Measured here on one core: python-flint
  does about 2.3e9 multiply-adds a second modulo 2^61 - 1 (1,000 x 1,000
  product in 0.44 s); the BLAS library behind numpy does about 24e9 in
  float64 (2,000 x 2,000 in 0.33 s). A factor of ten per operation.
- **The same matrix is eliminated four times or more**: twice for the
  pivots, and once in every exact solve. A solve costs the same whether the
  solution is short or long: 22.9 s for a certificate with denominator 1
  and 23.7 s for a witness with an 85-digit denominator (configuration
  410). So the cost is the elimination inside the solve, not the size of
  the answer.
- **Every further attempt pays again**: a second D, and the second row order
  (347 at ring 12, 596 at ring 13) repeats pivots and solves. 596 took 5
  solves of about 15 minutes each.
- Memory: the peaks are measured (760 to 1,112 MB at ring 12, 5.2 to 7.3
  GiB at ring 13). That the peak is the Python list given to python-flint
  is read from the code and was **not measured** (no memory profile was
  made).

## What was changed

New module `src/float_modular.py` (its docstring has the method):

| Function | What it does |
|---|---|
| `primes_for(size, count)` | The largest primes q with size * (q/2)^2 < 2^52, so that every sum of products of residues between -q/2 and q/2 is a whole number below 2^53 and float64 arithmetic is exact. About 2.07e6 for 4,213 columns, 1.26e6 for 11,298 |
| `rank_profile(M, q)` | First independent rows of M modulo q and first independent columns of those rows. Gauss-Jordan elimination, 512 rows at a time (`BLOCK`): a block is reduced by one matrix product, then eliminated within itself by halving (`_echelon`) |
| `agreed_profile(M)` | `rank_profile` for two primes; an answer only if both give the same rows and the same columns |
| `inverse(A, q)` | Inverse of the pivot matrix modulo q, in one array of the size of A |
| `Lifting(A)` | Exact solves of A v = b and A^T v = b by p-adic (Dixon) lifting: one inverse modulo a prime, shared by all solves of a row order; each base-q digit of the solution costs two products of a matrix with a vector; fractions are reconstructed from the digits (tried after 4, 8, 16, ... digits), and the result is returned only after A v = b has been confirmed in Python integers |
| `selftest()` | `python -m src.float_modular`: compares all of it with python-flint on 40 random matrices |

Changed in `src/stage3_exact_z.py`:

- `pivots(M)` (new): `agreed_profile`; if the two primes differ, the old
  `first_independent_rows` and `first_independent_columns` modulo 2^61 - 1.
- `exact_solve(A, rhs, lifting=None, transposed=False)`: uses the `Lifting`
  if there is one and its matrix is invertible modulo its prime, else
  `fmpz_mat.solve` as before. `exact_certificate` and `exact_witness` pass
  it on (new last argument).
- `exact_z`: calls `pivots`, makes one `Lifting` per row order when the first
  exact solve needs it (its time is counted under `seconds_solve`), and
  writes under `linear_algebra` in the record (json, not the csv) how the
  pivots were found, the primes, the seconds of pivots and inverse and the
  number of digits of each solve; `peak_at` has an entry after the inverse.
- `fast_for(ring)`: which path a ring size takes. Without
  `EXACT_Z_LINEAR` in the environment the float path up to ring size 12
  (`FAST_UP_TO`) and the old path above; `EXACT_Z_LINEAR=flint` or
  `=float` chooses one for every ring size. (As first written the float
  path was the default for every ring size; changed after review.)
- The module docstring has a paragraph on this. No csv column changed.

Not changed: `src/check_exact_z.py`, any tracked result, `notes/log.md`,
`README.md`, `lemmas/`. The old functions are still there and are the
fallback.

Why the output is the same. The first independent rows and columns are a
property of the matrix, not of the method, as long as no prime "misleads"
(divides a number that is not zero). The exact solution of an invertible
system is unique, and the fractions are returned in lowest terms as
python-flint returns them. So the same vectors are written. A small prime
misleads more often than a 61-bit one: for the columns the chance is
roughly rank / q per prime, about 0.2 % at ring 12 and 0.9 % at ring 13
(an estimate from the sizes, **not measured**). That is why two primes
must agree, and why the old elimination is kept for the case that they do
not. If both primes misled in the same way the pivots could differ from the
old ones; the file would then differ from what the old code writes, but it
would still be judged by the checker. In all runs here (146 row orders
in the final regression, 142 in the earlier one) the two primes agreed every time, so the fallback has
been exercised only in the sense that its functions are the old, tested
ones; **the branch "the primes differ" was never taken in a real run.**

## Measured at ring 12

Stage by stage, old and new in the same hour on the same machine, one
process, `OMP_NUM_THREADS=1`. The machine was shared (load 6 to 8 on 4
cores), so processor seconds are given; wall-clock was 1.3 to 2 times
more for both. Row order "sparse", the D of the tracked row. Sources:
`.cache/logs/b10_roundspeed_bench.log` (old), `b10_roundspeed_bench_final.log`
(new).

The "new" eliminations of this table were **not exactly the shipped
routine**: the benchmark script chose its two primes from the larger side
of M, while `agreed_profile` chooses them from the smaller side (found in
review). For 410 the primes are the same either way; for 20 and 361 the
table's eliminations ran modulo primes of about 1.4e6 and 1.0e6 instead
of 2,067,811 and 2,067,799. Inverse and solves are not affected. The
benchmark was run again after the review with the shipped primes
(`b10_roundspeedfix_bench.log`, processor seconds, another hour, same
kind of load): eliminations 410: 1.54 + 1.32 = 2.86; 20: 3.54 + 2.97 =
6.51; 361: 3.15 + 3.98 = 7.13 (against 3.79, 6.28, 9.18 in the table);
inverse 1.58, 6.36, 6.67; pivot hashes and vector hashes as before. The
two runs differ by as much where the primes were the same (410: 3.79 and
2.86) as where they were not, so nothing is concluded about the primes;
the factors of the table stand as measured, with that spread.

| Configuration | M | Rank | Old: row pivots + column pivots | New: two eliminations | Factor | Old: two solves | New: inverse + two solves | Factor | Peak old / new, MB |
|---|---|---|---|---|---|---|---|---|---|
| 410 | 2,770 x 4,213 | 2,727 | 47.4 + 17.4 = 64.7 | 1.94 + 1.85 = 3.79 | 17.1 | 22.9 + 23.7 = 46.5 | 1.58 + 0.03 + 0.29 = 1.90 | 24.5 | 760 / 309 |
| 20 | 8,679 x 4,213 | 4,129 | 75.0 + 21.8 = 96.8 | 3.11 + 3.17 = 6.28 | 15.4 | 66.3 + 71.3 = 137.6 | 6.83 + 0.45 + 0.06 = 7.34 | 18.7 | 1,048 / 461 |
| 361 | 17,954 x 4,213 | 4,205 | 92.0 + 24.6 = 116.6 | 4.73 + 4.45 = 9.18 | 12.7 | 80.7 + 80.5 = 161.1 | 7.88 + 0.57 + 0.06 = 8.51 | 18.9 | 1,086 / 553 |

In each of the three, the pivots (rows and columns, hashed) and the two
exact vectors (hashed) are the same for old and new. The peaks are of the
benchmark process, which holds less than `exact_z` does.

Whole configurations (`exact_z` through the batch, one worker, scratch
tree; log `.cache/logs/b10_roundspeed_final_r12.log`), against the tracked
rows. The tracked rows were made on another day with three workers, and
the unchanged stages (choice of D, checker) took 1.5 to 1.7 times longer
in my runs than in the tracked rows, so this comparison **understates** the
gain:

| Configuration | Pivots, tracked / new | Solves, tracked / new | Choice of D, tracked / new | Checker, tracked / new | Total, tracked / new | Peak MB, tracked / new |
|---|---|---|---|---|---|---|
| 20 | 71.5 / 8.2 | 115.4 / 8.2 | 2.8 / 4.2 | 2.8 / 3.1 | 193.4 / 25.8 | 1044 / 716 |
| 22 | 97.5 / 8.5 | 112.2 / 8.4 | 3.1 / 4.8 | 2.9 / 5.6 | 216.6 / 28.7 | 1112 / 731 |
| 63 | 77.9 / 5.6 | 113.2 / 7.8 | 3.8 / 4.8 | 2.9 / 4.5 | 199.3 / 24.2 | 1040 / 716 |
| 73 | 47.3 / 6.0 | 50.2 / 3.8 | 1.5 / 2.3 | 3.6 / 4.5 | 103.5 / 18.8 | 772 / 520 |
| 90 | 62.4 / 8.5 | 103.3 / 9.9 | 3.0 / 4.8 | 2.3 / 5.1 | 172.3 / 30.2 | 1039 / 719 |
| 137 | 50.0 / 5.3 | 43.0 / 4.3 | 1.7 / 3.2 | 3.0 / 5.9 | 98.6 / 20.8 | 756 / 479 |
| 347 | 135.0 / 14.2 | 319.1 / 16.6 | 5.0 / 6.7 | 5.2 / 6.7 | 465.3 / 46.4 | 932 / 702 |
| 360 | 112.3 / 11.6 | 124.4 / 8.9 | 3.6 / 6.2 | 2.7 / 6.5 | 244.1 / 34.9 | 1094 / 719 |
| 361 | 112.7 / 11.9 | 120.3 / 7.3 | 3.6 / 4.9 | 2.6 / 4.2 | 240.1 / 30.7 | 1083 / 712 |
| 362 | 84.4 / 5.3 | 107.3 / 6.9 | 2.8 / 3.3 | 3.2 / 3.5 | 198.6 / 20.2 | 1047 / 733 |
| 370 | 103.3 / 9.2 | 127.5 / 9.9 | 3.5 / 5.5 | 3.1 / 5.2 | 238.4 / 31.5 | 1095 / 714 |
| 371 | 69.1 / 8.6 | 122.3 / 9.5 | 3.1 / 5.3 | 3.2 / 5.8 | 198.8 / 31.3 | 966 / 716 |
| 390 | 91.2 / 9.4 | 128.9 / 9.3 | 3.6 / 9.1 | 3.3 / 4.9 | 228.5 / 34.6 | 1065 / 765 |
| 410 | 51.4 / 5.2 | 37.1 / 3.5 | 1.4 / 2.4 | 2.9 / 5.7 | 93.5 / 18.9 | 757 / 466 |
| 411 | 54.2 / 5.1 | 36.9 / 4.4 | 1.4 / 2.5 | 3.2 / 5.4 | 96.6 / 19.2 | 759 / 492 |
| 426 | 59.3 / 6.7 | 62.0 / 6.0 | 2.0 / 3.6 | 3.2 / 5.7 | 127.7 / 24.2 | 760 / 560 |
| 556 | 49.3 / 6.1 | 59.6 / 5.0 | 1.7 / 3.3 | 3.3 / 5.3 | 115.0 / 21.7 | 757 / 540 |
| 573 | 107.9 / 8.3 | 126.2 / 9.2 | 3.4 / 3.7 | 2.6 / 5.0 | 241.5 / 27.7 | 1069 / 717 |
| Sum of 18 | 1,436.7 / 143.7 | 1,908.9 / 138.9 | 51.0 / 80.6 | 56.0 / 92.6 | 3,471.8 / 489.8 | |

Seconds are wall-clock, as the csv has them. Pivots: a factor of 10.0 as
measured; solves 13.7; whole configurations 7.1. The new "solves" column
includes the inverse. 347 used both row orders (two eliminations and two
inverses), 390 the witness from the kernel programme. Peaks are of the
whole process: 466 to 765 MB against 756 to 1,112 MB.

After the change the unchanged stages (choice of D, the checker, building
B and the rest) are about 40 % of the time of a ring-12 configuration
(208 of 490 s in the sum above).

## Byte-identical: what was compared

`regress.py` runs the module's batch with `redo=all` in a scratch tree (the
modules' `CACHE` and `RES` pointed there, links to the real inputs);
`compare.py` compares every csv column but `file`, the times and `peak_mb`
with the tracked row and hashes the bytes of the vector file again.

| Ring | Rows run | Vector file byte-identical | Row identical in every compared column | Log |
|---|---|---|---|---|
| 6 | 1 of 1 | 1 | 1 | `b10_roundspeed_final_r6.log` |
| 7 | 1 of 1 | 1 | 1 | `..._r7.log` |
| 8 | 5 of 5 | 5 | 5 | `..._r8.log` |
| 9 | 8 of 8 | 8 | 8 | `..._r9.log` |
| 10 | 31 of 31 | 31 | 31 | `..._r10.log` |
| 11 | 81 of 81 (71 named in a run of its own: its dense answer is not complete) | 81 | 81 | `..._r11.log`, `..._r11_71.log` |
| 12 | 18 of 175: 20, 22, 63, 73, 90, 137, 347, 360, 361, 362, 370, 371, 390, 410, 411, 426, 556, 573 | 18 | 17 (347: `attempts`) | `..._r12.log` |

The comparison outputs are `.cache/logs/b10_roundspeed_final_compare_r{6,...,12}.log`.
All 145 are "exactly checked" by the checker inside the run, with merge
counts "equal" to the survey csv. This was the final code of the session
but for one docstring sentence in `src/stage3_exact_z.py`, edited 74
seconds after the ring-12 comparison ended (file times; found in review).
The reviewer's runs and the runs after the review are on later code
(section "Changed after review"). An earlier
version (before the in-place inverse and before the primes were chosen
from the smaller side of the matrix) had given the same on rings 6 to 10,
80 of ring 11 and 15 of ring 12 (`b10_roundspeed_new_r*.log`). The ring-12
choice covers both kinds of configuration (few and many rows), the one
that needs the second row order (347), the one with the witness fallback
(390), and the largest denominators on either side (347: 139 digits in
the certificate; 556 and 426: 165 and 161 digits in the witness). The
other 157 ring-12 configurations were **not** run with the new code.

Also run in the worktree after the change: `python -m src.test_reducibility`
prints `ok`; `python -m src.stage3_exact_z check 8` ends with "ring size 8:
5 rows; checked 5; all checked rows as stored"; `python -m src.float_modular`
prints "every result as python-flint gives it".

175 and 176 at ring 12 were left out as the task said (known not to
reproduce). 347 differs from its tracked row in the column `attempts` only:
one failed certificate in the sparse order instead of three. That is the
rule `NOT_FROM_ROUNDING` of brief 9 and was on record there; the file is
the same.

## Ring 13: an extrapolation, not a measurement

Nothing below was run. Assumptions: processor time of the new stages grows
with the cube of the matrix size (the work is dense matrix products;
(11,298 / 4,213)^3 = 19.3), one BLAS thread, a machine as loaded as today.
The unchanged stages are taken from the ring-13 records.

| | Like 603 and the 15 rows made so far (about 7,500 rows, rank about 7,000) | Like 596 (32,148 rows, rank 11,153, second row order needed) |
|---|---|---|
| Ring-12 model | 410 | 361 |
| Pivots, old, measured at ring 13 | 598 to 758 s (median 646) | 1,879 s (two row orders) |
| Pivots, new, extrapolated | 3.8 x 19.3 = about 75 s | 2 x 9.2 x 19.3 = about 350 s |
| Solves, old, measured at ring 13 | 414 to 720 s (median 480) | 4,437 s (5 solves) |
| Inverse, new, extrapolated | 1.6 x 19.3 = about 30 s | 2 x 7.9 x 18.7 = about 300 s |
| Lifting, new, estimated | about 10 to 30 s (two products of an 11,000-row matrix with a vector per digit, about 100 to 130 digits for a 316-digit denominator, plus the reconstruction) | about 30 to 60 s |
| Choice of D + checker, unchanged, measured | about 32 s | about 56 s |
| Whole rounding, old, measured | 1,051 to 1,446 s (median 1,162) | 6,379 s |
| Whole rounding, new, extrapolated | about 150 to 250 s | about 750 to 900 s |
| Factor, extrapolated | about 5 to 8 | about 7 to 8 |

Caveats, all untested:

- The cube law gave twice the real time when applied to the old code
  (old pivots of 410, 64.7 s x 19.3 = 1,250 s, against 598 to 758 s
  measured at ring 13), because python-flint multiplies with a
  sub-cubic method. For the new code I have no ring-13 point at all. The
  parts that are not matrix products (reducing modulo q, copying) grow
  more slowly than the cube at ring 12 sizes, so the figures may be high;
  cache effects at 1 GB arrays may make them low.
- With more BLAS threads the new stages get faster; the old ones did not
  use threads.
- Memory at ring 13, estimated from array sizes, not measured: the
  elimination holds at most two arrays of rank x (columns - rank) float64
  (at most 2 x 255 MB), the inverse one array of rank^2 float64 (0.4 GB
  for rank 7,155; 1.0 GB for rank 11,153) which stays until the row order
  is finished (in the code as first written it stayed longer, through the
  elimination of the next row order and through the checker: found in
  review and changed, see "Changed after review"), so it is there while the choice of D for the witness makes
  its own float copies (about 2 GB at rank 11,153, old code). The list
  conversions that made the old peak (5.2 to 7.3 GiB) are gone from the
  fast path. I expect a peak of 2 to 3 GiB for the 603 kind and 4 to 5 GiB
  for the 596 kind; under `run` the address-space limit applies as before.
- **The BLAS library under the address-space limit is untested with the
  float path.** Brief 9 recorded that OpenBLAS, refused memory under a
  small limit, called `exit` and hung in its own exit handler
  (`notes/cloud-ring13-runnable.md`). The float path does its work in
  BLAS inside the rounding process, which the old path did not (the old
  rounding used BLAS only for the choice of D). A MemoryError raised in
  Python is caught and the step is done the old way; a hang or an exit
  inside the library cannot be caught, and then the configuration ends
  without an answer (`run` stops a step without processor time after 300
  s and writes a row that says so). My memory estimate is well below the
  9.8 GiB the batch runs with, but the estimate is not a measurement.
  This is the reason why the float path is not the default above ring
  size 12.
- The two primes at ring 13 are 1,262,717 and 1,262,713. My estimate of the
  chance that they differ on a configuration is about 2 % per row order;
  then the pivots cost what they cost before (the solves stay fast).
- For the whole ring-13 chain the rounding was a little over half of the
  time per configuration (records `*.run.json`, read when 19 were there;
  18 of them: dense solve 642 to 1,765 s, rounding 1,051 to 1,446 s; the
  19th, 471, has 7.5 s and 2,840 s and was not looked into). If the extrapolation
  holds, a configuration takes about 1,100 s instead of about 2,100 s. The
  dense floating-point solve is then the larger part; it was not looked at
  here.
- What a change of the files does to a `run` that is going on (read from
  the code, **not tested**): `run` does each step in a process made with
  `multiprocessing`, which on Linux is a copy (fork) of the `run` process
  with `src.stage3_exact_z` as it was read at the start. So a `run`
  started before the files change keeps brief 9's rounding code to its
  end, and never imports `src/float_modular.py`. A `run` started after the
  change reads the new files. With the default as it is now
  (`FAST_UP_TO = 12`) a ring-13 configuration then takes the old path, in
  old functions that were not changed; what is new on that path is listed
  under "Changed after review". At ring sizes up to 12 rows made by the
  old and the new code can be mixed: the files are the same wherever both
  were run (not shown at ring 13).

## Changed after review

A review reran the regression on its own choice of configurations and
found six points. What it ran, and what was done about each point. The
review's logs are `.cache/logs/b10_roundspeedreview_*.log`, the logs of
the runs after the changes `.cache/logs/b10_roundspeedfix_*.log`; scratch
scripts in the session's scratch folder under `fix/`.

**The review's own runs** (code as it was before the changes below; one
process, one thread): rings 8, 9, 10 (5, 8, 31 rows) and all 81 of ring 11
identical to the tracked rows, file bytes included; at ring 12 eleven
configurations that were not among the session's 18 (92, 93, 128, 159, 244,
343, 428, 452, 463, 557, 600), all identical in every compared column and
in file bytes. Ring-12 sums, tracked against new, wall-clock: pivots 714.0
/ 82.4 s, solves 1,026.5 / 76.6 s, total 1,815.5 / 279.6 s; peak at most
724 MB. With the two primes forced to differ, rings 9 and 10 (39 rows)
were identical and the records say "differ, so: python-flint modulo 2^61 -
1": the branch that the session had never taken works when forced. It has
still **not been taken unforced**. With `EXACT_Z_LINEAR=flint`, ring 10:
31 rows identical. So 29 of the 175 ring-12 configurations have been run
with the float path; **the other 146 have not.**

**1. The float path was the default at every ring size, ring 13 included,
without ever having run there, and nothing caught a failure in it
(stands).** Changed:

- Above ring size 12 the old path is the default (`fast_for`,
  `FAST_UP_TO = 12`); `EXACT_Z_LINEAR=float` asks for the float path
  there. Any other value than `float` or `flint` is an error.
- An exception in the float elimination (MemoryError included) makes
  `pivots` start again the old way; the record says "float64 elimination
  gave up (...)". An exception while the `Lifting` is made or in one of
  its solves makes that solve go to `fmpz_mat.solve`; the record has the
  reason under `lifting_gave_up`.
- What cannot be caught: a hang or an exit inside the BLAS library (see
  the ring-13 caveats). That is left to `run`'s watch and is the reason
  for the default.

Tested (scratch trees, `regress_force.py`, failures forced in the float
path in every worker process, then compared with the tracked rows):

| Forced | Ring 9 | Ring 10 | What the records say |
|---|---|---|---|
| `agreed_profile` raises MemoryError | 8 of 8 identical | 31 of 31 | every row order: "float64 elimination gave up (MemoryError: forced), so: python-flint modulo 2^61 - 1" |
| `Lifting` cannot be made (MemoryError) | 8 of 8 | 31 of 31 | every row order: `lifting_ready` false, `lifting_gave_up` "MemoryError: forced" |
| every `Lifting.solve` raises ArithmeticError | 8 of 8 | 31 of 31 | every row order has `lifting_gave_up` |
| every second `Lifting.solve` of a process raises ValueError | 8 of 8 | 31 of 31 | 5 of 8 and 26 of 31 row orders have `lifting_gave_up` (the others made one solve only) |
| nothing; `FAST_UP_TO` set to 9 (the default above the limit) | 8 of 8, float path | 31 of 31, all "python-flint modulo 2^61 - 1", no lifting | |
| nothing; `EXACT_Z_LINEAR=float` / `=flint` | | 31 of 31 each | |

Also with every second solve failing: 347 and 410 of ring 12; both files
byte-identical to the tracked ones (347 differs in `attempts` as before).
At unit level (`unitfix.py`, log `b10_roundspeedfix_unit.log`): `fast_for`
for rings 6, 12, 13, 14 with and without the variable; the three fallbacks
give the same pivots and the same fractions as python-flint; a singular
matrix still raises ZeroDivisionError. The failures were forced by
replacing a function, **not by a real lack of memory**: no run was made
under an address-space limit, so how numpy and the BLAS library behave
when they are refused memory in this code is not known.

**2. Two reasons were written as facts (stands).** The bullets on sparsity
and on the memory peak in "Where the time went" now say what was measured
and what is reasoning.

**3. The stage benchmark did not use the shipped primes (stands).** Said
under the table, with a second run that uses them.

**4. The inverse was held longer than the note said (stands).** `exact_z`
now gives the `Lifting` back before the pivots of the next row order are
looked for and before the checker runs. Tested (`freed.py`, log
`b10_roundspeedfix_freed.log`): in ring 10, configurations 9 and 35, and
ring 12, configuration 347 (two row orders, two liftings), no `Lifting`
object was alive at the second elimination or at the checker; the text
hashes are the tracked ones. What that saves at ring 13 was not measured
(at ring 12 the process peak of 347 was 708 MB against 702 MB before:
the peak is elsewhere).

**5. Exceptions of the float path were not caught (stands).** Same change
as under 1. None has been seen unforced.

**6. Two things were missing from the note (stands).** Small rings are
slower (now under "Failures and dead ends"); "This is the final code" was
not literally true (now said where it stood).

**The regression again, on the code after these changes** (scratch tree,
`redo=all`, one worker, compared as before; logs
`b10_roundspeedfix_main_r*.log`, `..._main_compare_r*.log`). The source
files were not edited after these runs began (file times).

| Ring | Rows run | Vector file byte-identical | Row identical in every compared column | Time tracked / new, s | Peak MB |
|---|---|---|---|---|---|
| 6 | 1 of 1 | 1 | 1 | 1.4 / 0.3 | 52 |
| 7 | 1 of 1 | 1 | 1 | 0.2 / 0.4 | 52 |
| 8 | 5 of 5 | 5 | 5 | 1.6 / 2.1 | 53 |
| 9 | 8 of 8 | 8 | 8 | 1.6 / 3.4 | 55 |
| 10 | 31 of 31 | 31 | 31 | 107.7 / 30.9 | 75 |
| 11 | 81 of 81 (71 named in a run of its own) | 81 | 81 | 1,317.4 / 304.3 | 175 |
| 12 | 12 of 175: 20, 92, 244, 347, 361, 390, 410, 426, 463, 556, 557, 600 | 12 | 11 (347: `attempts`) | 2,224.4 / 317.5 | 765 |

Ring 12, the twelve: pivots 874.9 / 97.7 s (factor 9.0), solves 1,266.5 /
87.7 s (14.4), choice of D 31.6 / 50.6 s, checker 39.3 / 57.1 s, total
factor 7.0; wall-clock, machine load about 9 on 4 cores. In all 140 row
orders of these runs the two primes agreed, every lifting was ready and
none gave up. `python -m src.float_modular`: every result as python-flint
gives it; `python -m src.test_reducibility`: `ok`; `python -m
src.stage3_exact_z check 8`: "ring size 8: 5 rows; checked 5; all checked
rows as stored" (`b10_roundspeedfix_checks.log`). Both modules import with
`fcntl`, `resource`, python-flint and scipy blocked.

**Open after the review.**

- Nothing at ring 13 or 14 has been run with the float path, and nothing
  under an address-space limit. Before `FAST_UP_TO` is raised: one
  ring-13 configuration under `run` with `EXACT_Z_LINEAR=float`, when the
  memory is free, with its file compared with the one the old path wrote.
- 146 of 175 ring-12 configurations have not been run with the float path
  (175 and 176 among them, which do not reproduce with the old path
  either).
- "The two primes differ" has only been forced, never met.
- A wrong value of `EXACT_Z_LINEAR` is noticed inside each configuration,
  not at the start of the command: every configuration then gets a record
  "error in the rounding code, ValueError ...". Not changed.

## Failures and dead ends

- Two bugs in the first version, both found by the unit test before any
  real run: an update that sliced past the rows it was meant for (shape
  error), and a reduction modulo q that silently did nothing on a
  Fortran-ordered array (numpy's fancy column indexing returns one), found
  through "base is not invertible". The second kind of bug gives wrong
  numbers rather than an error; the selftest now covers it, and every
  solution is confirmed in integers in any case.
- First inverse: Gauss-Jordan of (A | I) through the general elimination.
  It was the largest stage (8.7 s of processor time on 361) and raised the
  peak to 706 MB. Leaving out the unit columns of rows not yet read saved
  11 % of the time and **raised** the peak to 773 MB (a view kept a large
  array alive, and scipy made a dense 64-bit copy of A on the way to a
  sparse one). Replaced by the in-place inverse (6.4 to 7.9 s, peak 553
  MB).
- Block size: 256, 512, 1,024, 2,048 rows gave the same time within noise
  on 361 (3.9 to 4.6 s per elimination); smaller blocks hold less memory.
  512 was chosen; no tuning beyond that.
- My first end-to-end baseline of the old code was stopped after one row
  (20: 354 s against 193 s in the tracked row) because wall-clock on the
  shared machine was not comparable. The stage benchmark with processor
  seconds replaced it.
- Small ring sizes are slower with the float path, not faster: ring 8
  took 2.0 to 2.6 s against 1.6 s in the tracked rows, ring 9 3.5 to 4.2 s
  against 1.6 s (the compare logs of the session and of the review). The
  fixed costs (importing scipy, two eliminations and an inverse where one
  solve took milliseconds) are larger than the work. Nothing was done
  about it: the sums are seconds.
- Not done: nothing at ring 13 or 14; no multi-thread measurement; the
  choice of D (a float LU) and the checker were not made faster and are
  now a visible share; the inverse still costs as much as both
  eliminations together, and an LU with triangular solves modulo q would
  be about three times cheaper in operations (not tried); a way to confirm
  the pivots with one prime instead of two (not found).
- In doubt: the estimate of how often the two primes differ is a rule of
  thumb. If it is much too low at ring 13, the pivots fall back to the old
  speed more often than said.

## How to repeat

    python -m src.float_modular                       # selftest against python-flint
    python -m src.stage3_exact_z 8 1 redo=all         # in a copy of the tree: rewrites csv rows and files
    EXACT_Z_LINEAR=flint python -m src.stage3_exact_z 8 1 redo=all    # the old path
    EXACT_Z_LINEAR=float python -m src.stage3_exact_z run 13 603      # the float path above ring size 12: NEVER RUN
    python -m src.stage3_exact_z check 8              # the checker on the stored files

The scripts of this session (`bench.py`, `regress.py`, `compare.py`,
`unit.py`, `prof.py`, the running record `attempts.md`) are in the
session's scratch folder (`b10/roundspeed/` there), not in the
repository. Logs: `.cache/logs/b10_roundspeed_*.log`. Machine: 4 cores,
16 GB, shared with other sessions; Python 3.13.18, numpy 2.5.3 (BLAS:
scipy-openblas 0.3.34), scipy 1.18.1, python-flint 0.9.0.
