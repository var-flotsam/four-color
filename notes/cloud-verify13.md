# A second checker for the exact-Z files, made ready for ring 13 (2026-12-22)

Branch `brief-10-verify13`, cut from `brief-9` (81c1a4f). **Nothing was run
at ring size 12 or 13.** What is below about ring 13 is arithmetic from
smaller rings and from a synthetic test, and is marked so.

## What was asked

An independent verifier of the vector files (own reader, Python integers,
no import of `src.check_exact_z` or `src.stage3_exact_z`) existed only in a
session's scratch folder. It took B dense from `relation_matrix` and turned
it into Python lists by rows and by columns; at ring 13 (66,430 colourings,
11,298 partitions, 14,766,388 ones, numbers of
`notes/cloud-exact-z-small-rings.md`) that is a 750 MB table and then about
30 million list entries. Asked: a version that judges one ring-13 file in
about 2 GB and a few minutes, in the repository, tested on the 127 files of
rings 6 to 11 and with mutations; not to be run at ring 13 now.

## What was done

Two new files, nothing else touched. A review of the first version found
six points, all small; what was done about each is in "After the review"
below, and the text and tables here are as they stand after it.

`src/verify_exact_z.py`

    python -m src.verify_exact_z RING CONFIG [FILE] [csv=PATH] [merges=no]
    python -m src.verify_exact_z all RING [csv=PATH] [merges=no]
    python -m src.verify_exact_z matrix RING
    python -m src.verify_exact_z rows RING [csv=PATH]

- `Text`, `read_file`: the file is read as a stream (gzip in pieces of 64
  kB, line by line); both hashes and the byte count are formed on the way.
  Stricter than the scratch version in one point: bytes after the end of the
  gzip stream, or a second stream, are refused.
- `columns(ring)`: B by columns as one int32 array of row positions (4 bytes
  for each one), built from `canonical_colorings` and `proper_noncrossing`
  by comparing columns of the table of colourings. No dense B. **This is
  the method of `relation_matrix` in `src/counting.py`, kept sparse**: that
  the two agree compares two copies of one method. The tests of B that go
  another way are against the definition (a colouring is constant on every
  block, tested on Python tuples): every pair in `matrix RING`, and a
  sample in every judgement (`sample_definition`: 50,000 random pairs and
  50,000 random stored ones, and that the rows of each column increase and
  lie in range). The sample is what will run at ring 13; it can miss a
  wrong entry.
- `judge`: B^T Y = 0 as 11,298 sums of Python integers; BX by adding X_j to
  the rows of column j; then the sign conditions. Two extra counts that must
  be none if certificate and witness both hold (Y > 0 on N outside Z_0, BX >
  0 on Z_0) are counted, and Y . BX = 0 is tested as a check of the
  module's own arithmetic.
- `merge_counts`: the survey's four counts by set comparison; the safety
  rule is imported (`merge_is_safe`, `surely_distinct` of
  `src/stage3_small_identities.py`), and the selection of the safe merges
  follows `safe_partitions` of `src/stage3_merge_survey.py` step for step
  (not imported, written after it). The four merge counts are a recount by
  the same rule, not an independent derivation. What is this module's own
  there: which colourings a partition leaves in N and whether they lie in
  Z_0, taken from its own columns.
- `verify`: one file against its csv row (every column this module can
  recompute: ring, exact, certificate, witness, sizes, alone, denominators,
  digits, bytes, both hashes, the four merge counts, `failed` empty) and
  against the survey's row where there is one. The row's `file` is not a
  compared column: the two hashes and the byte count decide whether the
  file judged is the row's; `row_file` in the output says whether the path
  is the same.
- `rows RING`: judges nothing, builds no matrix; names the rows without a
  vector file and the vector files no row names.
- Exit status 0: passes, nothing differs; 1: rejected or missing, or the
  command is not understood (a name that is not a number, as the split
  forms `N.certificate`, gives one line of JSON, not a traceback); 2: passes
  but a column differs or there is no row.

Shared with the first checker, so not tested by comparing the two:
`canonical_colorings`, `extendable_ids`, `proper_noncrossing`, `parse`, and
for the merge counts the two safety functions. Unlike `src.check_exact_z`,
Ext is not compared with `.cache/rounds_r{RING}.npz`. Modules loaded: with
merge counts `src.counting`, `src.reducibility`, `src.rsst_format`,
`src.stage3_small_identities` and, through the last, `src.stage3_grouping`,
`src.certificate` and multiprocessing; with `merges=no` only the first
three.

`src/test_verify_exact_z.py`: the mutation test (`python -m
src.test_verify_exact_z [RING/CONFIG ...]`), damaged copies in a temporary
folder; and damaged matrices given to the sample test.

## Results (all exact: integer tests; logs `.cache/logs/b10_verify13_*.log`)

Logs of the runs after the review: `b10_verify13_fix_*.log`.

| Test | Result |
|---|---|
| `matrix` 6 to 11: own columns against `relation_matrix` (the same method, dense) | equal at every ring size (140; 637; 3,382; 17,290; 92,573; 495,088 ones) |
| the same against the definition, every pair | equal for 6 to 11 (465; 3,276; 24,934; 190,240; 1,483,983; 11,698,885 pairs, 0 differ); ring 11 took 27 s |
| the sample against the definition | 0 of 50,000 pairs and 0 of 50,000 ones differ at each ring size 6 to 11 |
| the sample given a damaged matrix (rings 8 to 11) | every twentieth one dropped: noticed; every twentieth one moved by one row: noticed; two columns exchanged: noticed (4 of 4); one entry moved: noticed at 8 and 9, **not noticed at 10 and 11** (as expected of a sample) |
| `all` 6, 7, 8, 9, 10, 11 (1, 1, 5, 8, 31, 81 rows) | 127 of 127 passed; 0 columns differ from the tracked csv rows; 0 differ from the survey's rows; no file without a row, no row without a file; witness passed in 109, not needed in 18 |
| time and memory there | ring 11, 81 files in one process: 15.5 s on a quiet machine (first version), 25.4 s (the reviewer) and 37.4 s (after the review, with the sample; seven other jobs running). At most 1.1 to 1.8 s a file. Peak 43 to 44 MB each time. The times depend on the load; the memory did not |
| mutations on 8/8, 8/5, 9/26, 10/35, 11/15, 11/82 | 226 file cases: the 24 that must pass pass (stored file; compressed again; not compressed; with carriage returns), the 202 damaged ones are all rejected. With the 20 matrix cases: "ok (246 cases)" |
| the same on 6/1, 7/2, 8/3, 9/7, 10/13, 11/335, 11/572 | 277 file cases: 28 pass as they must, 249 rejected; "ok (307 cases)" |
| the loop of the ring-13 command, imitated at ring 11 with FILE and csv= | row and file agree: status 0; file copied elsewhere: status 0, `row_file` says another path; row with z0_size changed by hand: status 2, column named; no row: status 2; file of configuration 16 under the name 17: status 1; name `335.certificate`: status 1, one line of JSON; `rows` then names the row without a file and the file without a row, status 2 |
| `rows` on the batch's ring-13 csv (names only; no matrix, no vector file opened) | 17 rows; without a file: 457 and 460 (exact = no, MemoryError in the batch); no file without a row |
| commands that are not understood (`11`; `matrix`; `matrix x`; `all 11 12`; four arguments) | the usage text, status 1 |
| modules blocked: fcntl, resource, flint, scipy, check_exact_z, stage3_exact_z, stage3_merge_survey | the judgement and the merge counts run; none of the three src modules is loaded; `peak_mb` is null |
| `python -m src.test_reducibility` | ok |
| `python -m src.stage3_exact_z check 8` | 5 rows, all checked rows as stored |

The mutations: one certificate entry changed; two changed by +1 and -1
(column 0 of B holds every colouring, so one changed entry is always caught
there; this one is caught in another column: 1, 2, 4 or 127 in the thirteen
files); a sign changed; all entries
negated; denominator 0, negative, negative with all entries negated; a
colouring moved into or out of Z_0; an extending colouring in Z_0; Z_0 not
increasing or miscounted; witness entry changed, negated, removed, zero,
denominator 0, block twice; text cut off, `end` missing, no final line
feed, text after `end`; gzip cut off, bytes or a second stream after it, one
byte changed; another configuration, ring size or first line stated;
malformed integers; a line more or fewer in a block; Ext larger or smaller
by one colouring; the file judged as another configuration.

## Ring 13: extrapolated, not measured

The largest size this module has run on is ring 11 (495,088 ones), 30
times fewer ones than ring 13. **The first run at real size will be the
ring-13 run itself** (or ring 12, see below). Every figure in the middle
column is an estimate, not a bound.

| Part | Ring 11, measured | Ring 13, estimate | From |
|---|---|---|---|
| read the file | 0.0 s | 0.13 s | synthetic file of 2.2 MB (59,849 small integers, 11,298 integers of 370 digits; the batch's rows so far have at most 367) |
| Ext (`extendable_ids`) | 0.03 to 0.05 s | not known | |
| `proper_noncrossing` | 0.05 to 0.06 s | not known (about 2.4 times a ring so far) | 0.007 / 0.023 / 0.048 s at 9 / 10 / 11 |
| B by columns, the rest | 0.15 to 0.16 s | **about 10 s, could be more** | 0.008 / 0.031 / 0.145 s at 9 / 10 / 11: 4.7 times from 10 to 11 and still rising; the work is partitions x ring size x colourings, about 8.5 times a ring. The first version said 4 to 7 s, scaled from a time that also held `proper_noncrossing`; that was too low |
| the sample against the definition | 1.0 to 1.5 s | a few seconds | the number of draws does not grow; the one pass over all positions does (59 MB more for a moment) |
| B^T Y | 0.06 s together | 1.1 s | synthetic: 14.8 million random positions, the module's statements |
| BX | | 7.4 s | the same, X of 370 digits |
| merge counts | 0.09 s | not known | |
| memory | 43 MB | 200 to 400 MB | positions 59 MB, twice while they are joined, once more in the sample's pass; the table of colourings as tuples; synthetic peak 115 MB with one copy |

The synthetic test (scratch `synthetic.py`, log `b10_verify13_synthetic.log`)
is not the ring-13 matrix: random positions of the same number, and 59,849
rows where B has 66,430. So: about a minute and well under 2 GB a file is
what the arithmetic says. It has not been seen. The ring-11 times under
the estimates were taken on a machine whose load changed (see the table
above), so the estimates carry that too.

Ring 12 (10 tracked files in `results/exact_z_r12/`, csv
`results/stage3_exact_z_r12.csv`) was not judged in this session or by the
reviewer: not allowed beside the batch. It is the natural first step up
(one process, one matrix for the ten files), to be run when memory allows:

    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -m src.verify_exact_z all 12

## To run it later at ring 13 (one file at a time, one process each)

From the root of a tree that has this module and `.cache` (the first line
below), with the csv the batch writes (`CSV` below: in the session it was
`results/stage3_exact_z_r13.csv` of the tree the batch ran from, another
worktree; where the batch's rows are in this tree, leave `csv=$CSV` out):

    cd ROOT_OF_THE_TREE; CSV=PATH_OF_THE_BATCH_CSV
    for f in .cache/exact_z_r13/*.txt.gz; do n=$(basename $f .txt.gz); OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -m src.verify_exact_z 13 $n $f csv=$CSV >> .cache/logs/b10_verify13_r13.log 2>&1; echo "$n status $?" >> .cache/logs/b10_verify13_r13.log; done
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -m src.verify_exact_z rows 13 csv=$CSV >> .cache/logs/b10_verify13_r13.log 2>&1; echo "rows status $?" >> .cache/logs/b10_verify13_r13.log

One file alone: the line inside the loop with `n=603` and
`f=.cache/exact_z_r13/603.txt.gz`. Every status of the loop must be 0, with
`"differs": []`, `"row": "compared"` and `"row_file": "the file judged"` in
each line. The first file should be watched for its `peak_mb` and `seconds`
before the loop is left alone. It reads the files and the csv and writes
only the log.

The loop goes over files, so it never mentions a row that has no file. The
last line (`rows`) does: it names them (now 457 and 460, exact = no) and any
vector file without a row, and its status is 2 while there is one of either.
That status is a statement about the batch, not about a judged file. While
the batch runs, a file can be there a moment before its row: such a file
gets status 2 ("no row in the csv") in the loop and is to be judged again.
The batch's unfinished files end in `.tmp` and are not taken by the loop.

## Failures

- The first default list of the mutation test named 8/1, which is not a
  ring-8 configuration; it stopped with FileNotFoundError. Corrected.
- The first set of mutations never reached the test "Y >= 0 on N": every
  change of Y was caught earlier at column 0 of B^T Y. Case 2b was added
  for it.
- A command of the final checks contained `all 13`, which would have built
  the ring-13 matrix. It was refused before anything ran, and removed.
- The module's docstring first gave 59,849 as the number of ring-13
  colourings; that is the number of non-extending ones of configuration
  603. Corrected.
- After the review: the sample was first 200,000 draws of each kind and
  took 5.2 s at ring 11, more than the judgement itself; cut to 50,000
  (1.0 to 1.5 s).
- After the review: `rows` and `all` first looked for files without a row
  in `.cache/exact_z_r{RING}/` at every ring size and reported the two
  cache copies at ring 11 (41, 49), which would have turned `all 11` to
  status 2. Now only `results/` and the folders the rows name are looked
  into.

## After the review

A reviewer reran the first version (127 files, a comparison of 960 damaged
files with `src.check_exact_z` in scratch, 300 two-entry changes) and found
no wrong result, and six points:

1. *The independence of B and of the merge counts was overstated.* Stands.
   `columns` is the method of `relation_matrix`; `merge_counts` follows
   `safe_partitions`. Said so now in the module and above. Added: the test
   against the definition for every pair at rings 10 and 11 as well
   (before: up to 9), from the sparse columns; and the sample in every
   judgement, so that something other than the shared method looks at B at
   ring 13. The merge counts stay a recount by the same rule: no second
   rule exists to compare with.
2. *Ring 12 was not judged.* Stands, and stays open (not allowed in this
   session either). The command is above.
3. *The estimate of the matrix build was too low.* Stands. Table corrected.
4. *Command gaps.* All four stand: (a) a name that is not a number gave a
   traceback, now one line of JSON, status 1; (b) one argument gave an
   IndexError, now the usage text; (c) rows without a file were not
   mentioned by the loop: `rows` added, and `all` names them in its summary
   (they still do not change the status of `all`); (d) the row's `file` was
   not compared with the file judged: `row_file` now says so; it is told
   and not made a difference, because the hashes and the byte count
   already decide it and a copy of the file elsewhere is not an error.
5. *The list of imports was incomplete.* Stands. Corrected above and in the
   module.
6. *The ring-11 times were not reproduced on a busier machine.* Stands as a
   remark; all three timings are in the table now.

The review's own tests live in scratch only. Of them, the two-entry change
is now case 1b of the mutation test. The comparison with
`src.check_exact_z` on damaged files is deliberately not in the repository
(this module's tests do not import the first checker).

## In doubt

- Everything in the ring-13 table. In particular the time of
  `extendable_ids` and of the merge counts at ring 13 is not known;
  `merges=no` leaves the second out.
- "Maximal with certificate" compares every pair of merges with
  certificate. All ring-13 rows so far have 0 of them; a configuration with
  thousands would make that part slow (quadratic).
- The sample test of the matrix is a sample: at rings 10 and 11 it did not
  notice one moved entry. At ring 13 nothing tests every entry of B against
  the definition; what speaks for B there is that the same statements gave
  B equal to the definition in every pair at rings 6 to 11.
- The four merge counts are a recount by the survey's own rule and steps.
- `all` now also looks into every folder a row names. At ring 11 the cache
  holds two vector files (41, 49) that no row names; they are not reported
  because the rows name `results/`. (Both are byte for byte the tracked
  files of the same name, by `cmp`.)
- The shared functions named above are inputs of both checkers.
- The ring-13 rows name files in `.cache/`, which is not in the repository:
  the check can be repeated only where those files are.
- No file of ring 12 was judged (not allowed in this session's memory).
- Whether the module imports on Windows was read from the code and tested
  only by blocking `fcntl` and `resource` on Linux.

## To repeat

    python -m src.verify_exact_z matrix 11       (and 6 ... 10; half a minute at 11)
    python -m src.verify_exact_z all 11          (and 6 ... 10)
    python -m src.verify_exact_z rows 11
    python -m src.test_verify_exact_z
