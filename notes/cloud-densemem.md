# Peak memory of the dense solve (`two_sided`) (2026-12-22)

Branch `brief-10-densemem`, cut from `brief-9`. One file of code changed:
`src/stage3_merge_survey.py`.

**Nothing at ring 13 was run for this note.** The ring-13 batch was running
on the same machine and this work had 1.5 GB. Every ring-13 number below
that is not marked "measured (earlier)" is an extrapolation from array sizes.
Everything `two_sided` says (Z_lo, O_lo, complete) is a floating-point
verdict, here as before; this note is about memory and about whether the
floating-point numbers stayed the same.

## What was asked

At ring 13 the dense solve peaked at 8.7 GiB for configurations with a small
Z_lo and at 11.2 GiB (11,466 MiB) for 596, in the steps `polished` and
`settled`; larger configurations might not fit in 12.2 GiB. Find the arrays
that make the peak, reduce it without float32 and without changing a bit of
the results on the dense path up to ring 12 (to be shown on at least 20
configurations including 370, 244, 347, 99 of ring 12), and estimate the
ring-13 peak.

## Which arrays made the peak

Read from the code and from the log of the earlier 596 run
(`.cache/logs/b8_r13_dense_596_sparse.log`; d = 4,066, G is 58,978 x 4,066 =
1,830 MiB), then measured stage by stage on rings 10 to 12 (below).
m = partitions, f = |Ext|, k = non-extending colourings, d = m - rank,
G = k x d, Gz = (rows named) x d. One number is 8 bytes.

| Where | What was held besides G | Ring 13, 596 (sizes computed; the RSS figures are from the earlier log) |
|---|---|---|
| All the time after the first SVD | B on Ext as a dense float matrix and its transpose (2 f m); the full square matrices of the SVD, m x m and f x f, kept alive by the slices `right[:rank]`, `left[:, :rank]` | 2 x 642 MiB; 974 + 424 MiB of which 350 + 13 MiB unused |
| First SVD (B on Ext, full matrices) | the matrix, scipy's copy of it, a further array of that size, both square matrices, LAPACK's work space | not in the earlier log (the poll printed nothing during the SVD) |
| `g_size` (longest row of G) | `G * G`, a second G | 1,830 MiB |
| Every interior-point step | `G * weights[:, None]`, a second G | RSS 6,410 MiB between products, 8,241 MiB inside (measured earlier) |
| `polished`, second SVD | Gz; the U of the first SVD, never used but alive as `_`; the argument `w * (Gz @ span)`; scipy's copy of it; U; a second U (scipy 1.18 returns row-major matrices and holds both while it turns one) | 6 arrays of 739 to 766 MiB + work (a count from the code; it accounts for the peak, 11,466 MiB, measured earlier; the arrays were not counted by measurement) |
| `settled` | G[rows], scipy's copy, U, the second U | 4 x 766 MiB |

So the 8.7 GiB of the small configurations is the scaled copy of G in the
interior-point product (G is 2.1 GiB there), and the 11.2 GiB of 596 is
`polished` with 24,696 colourings named.

## What was changed

All in `src/stage3_merge_survey.py`.

| Change | Function | Changes numbers? |
|---|---|---|
| B on Ext goes to the first SVD column-major and is given up to LAPACK, which is called directly (gesdd with the work space it asks for, the routine `scipy.linalg.svd` uses): no copy, no second square matrices | `two_sided`, new `_svd_given_up` | no |
| Of that SVD only `left[:, :rank]`, `right[:rank]` and N are kept, as copies (row-major: see failures) | `two_sided` | no |
| After the SVD, B on Ext and its transpose are scipy sparse matrices, on both paths. They are used only in `_exact_sums`, whose products are exact whatever the order of addition | `two_sided` | no |
| `g_size` squares G 4,096 rows at a time | `two_sided` | no |
| `polished`: the first SVD on a column-major copy of G[named] made 1,024 rows at a time and given up; its U is dropped at once; Gz is freed while `Gz @ span` is scaled in place and decomposed, and taken from G again for the loop. `settled`: the same for its SVD. At most two arrays of the size of Gz at a time | `polished`, `settled` (inside `two_sided`), new `_rows_fortran`, `_svd_given_up` | no |
| `product_rows=N`: the product of each interior-point step summed over blocks of N rows of G, so that the scaled copy is N rows long. **Off by default** and not connected to any command line | `_dense_ipm`, argument of `two_sided` | **yes** (last digits of the product, then the path of the method) |

"No" means: compared byte for byte with the function of `brief-9`, see the
next section for what exactly was compared. `scipy.sparse` is now imported
inside `two_sided` on both paths (not at the top of the module).
`_svd_given_up` falls back to `scipy.linalg.svd` if scipy does not offer
gesdd through `get_lapack_funcs`; that fallback was not exercised. It also
hands a matrix with no rows or no columns to `scipy.linalg.svd` (added after
review: LAPACK's work-space query raised a ValueError there, where
`scipy.linalg.svd` returns empty matrices). `two_sided` never asks for that
(each of its four calls is guarded), so no result depended on it. Tested
apart: the shapes (0, 5), (5, 0), (0, 0), thin and full, give the same as
`scipy.linalg.svd`, and 80 non-empty cases (10 shapes; random, 0/1, rank 1,
zero; thin and full) are byte-identical to it
(`.cache/logs/b10_densemem_fix_svd.log`).

An earlier version of the comments in the code said "up to seven" arrays
where this note counts six; the comments now say six.

`DENSE_GB` (12 GB per ring-13 worker), `stage3_exact_z.py` and the default
of its `memory=` were left as they are: nothing was measured at ring 13.

## Same numbers as before: what was compared

The function of `brief-9` (`git archive brief-9`, "old") against the
function now, each solve in a process of its own, one BLAS thread, y and x
compared as bytes, Z_lo, O_lo, complete, and the text of the rounds (without
the seconds of each solve). Scratch scripts `ts_run.py`, `ts_compare.py`,
`batch.sh`; logs `.cache/logs/b10_densemem_*.log`.

| Path | Configurations | Solves | Sets and verdict the same | y and x byte for byte |
|---|---|---|---|---|
| dense (the default up to ring 12) | rings 6 to 10: 1, 2, 3, 4, 5, 8, 24, 6, 7, 12, 25, 26, 27, 38, 9, 35, 19, 77; ring 11: 41, 49, 15, 70, 71, 134, 355, 42, 53, 72, 342, 21, 51, 202, and 70, 71 also at cap 1e2 | 34 on 32 configurations | 34 | 34 |
| `sparse=True` (what runs at ring 13) | the 18 of rings 6 to 10; ring 11: 70, 71, 15, 342; ring 12: 370, 99, 347, 244 | 26 | 26 | 26 |
| `sparse=True`, ring 12, code of 22:00 (before the last change, the direct call for the first SVD) | 175, 428 | 2 | 2 | 2 |

**The dense path at ring 12 was not run: 370, 244, 347 and 99 were compared
on the sparse path only.** On the dense path the float copy of B off Ext and
its transpose alone are 2 x 635 MiB at ring 12, in the old function and in
the new one (2.3 GB was measured for that path in brief 6), and this work
had 1.5 GB. The changes are the same lines on both paths; that they give the
same bytes on the dense path is shown up to ring 11 only. To do the ring-12
dense comparison when 2.5 GB are free, see "How to repeat".

Of the 26 + 34 solves, 70, 71 (both caps), 244 and 175 go through
`polished`; 244 does so twice (2,340 and 7,241 colourings named), and all
with an O_lo go through `settled`. 244, 175, 428, and 70, 71 at cap 1e4 end
"not complete" in both versions; 347 ends complete on the sparse path in
both (as brief 9 saw: it is not complete on the dense path).

### After review: what was added, and what is still missing

A review of the above found nothing that differed and added runs of its own;
the file was then changed once more (`_svd_given_up` on an empty matrix, and
comments: source md5 `e6126836...`, before that `d1953b36...`), and the
comparisons were run again with that file. One BLAS thread, one process per
solve, as before.

| What | By | Source | Solves | y, x, sets, verdict, text the same |
|---|---|---|---|---|
| The two tables above again (34 dense of rings 6 to 11; 26 `sparse=True` of rings 6 to 12 incl. 370, 99, 347, 244) | this work | `e6126836` | 60 | 60 (`b10_densemem_fix_compare.log`) |
| Dense path, rings 9 to 11, configurations not used above (28 of rings 9 and 10, 30 of ring 11, 11 more at caps 1e2 and 1e6; two go through `polished`) | the review | `d1953b36` | 69 | 69 (`b10_densemem_review_q1.log`) |
| `sparse=True`, ring 12: 175, 428 (against the old answers saved above), 20 | the review | `d1953b36` | 3 | 3 (`b10_densemem_review_q3.log`) |
| Dense path on **made-up problems of ring-12 width**: all Ext rows of a ring-12 configuration and 4,000 of its non-extending colourings drawn at random (370, 244 twice, 99, 347, 175, 20); none goes through `polished` | the review | `d1953b36` | 7 | 7 (`b10_densemem_review_q2.log`) |
| The same kind with 6,000 colourings: 244 at caps 1, 1e4, 1e6; 370 at cap 1; 347 at caps 1, 1e2; 99 at caps 1, 1e2; 428, 20 at 1e4. Four go through `polished` (244 and 347 at cap 1, 99 at both caps; 99 names all 6,000) | this work | `e6126836` | 10 | 10 (`b10_densemem_fix_sub12.log`) |

The made-up problems are not the configurations: they have the 4,213
columns and the Ext of a ring-12 configuration, so the first SVD, `left`,
`right`, N and the dense copies of B on Ext are of ring-12 size, but G has
4,000 or 6,000 rows instead of about 18,800, and their Z_lo and O_lo say
nothing about the configuration. They show that old and new agree on the
dense branch at that width, including `polished` and `settled`; they are
not the comparison that was asked for.

**Still missing: 370, 244, 347 and 99 themselves on the dense path.** The
old function needs about 2.3 GB there and neither this work nor the review
had more than 1.5 GB. By reading: no changed line depends on which path is
taken (the first SVD and what is kept of it come before the paths differ in
anything but the type of `Bn`; B on Ext is sparse on both; `g_size`,
`polished` and `settled` work on G whatever made it). That is an argument,
not a run.

Recorded from the review, not of this work: one of the review's processes
(the old function on the made-up problem for 175, Ext 4,424) reached 1,598
MiB resident for some seconds, above its 1.5 GB; nothing was killed. In the
runs added here the highest was 1,338 MiB (old function, 99 with 6,000
rows), watched from outside with a kill at 1,450 MiB that never fired.

`product_rows` (block of 512 rows on the dense path, 2,048 on the sparse
path) against the old function: Z_lo, O_lo and complete the same in 34 of 34
dense solves (rings 6 to 11) and in 4 of 4 ring-12 sparse solves
(370, 347, 99, 244). The vectors are not the same: y and x byte for byte in
11 of 34; the largest difference of y is 4.7 % of the largest y in the dense
set, and 5.3e3 where the largest y is 1.1e5 on 347 (another solution of the
same programme; 94 iterations instead of 90).

## Measured memory, ring 12 (sparse path)

Resident memory in MiB: `VmHWM` of the process, set back before each stage,
so "highest" is the peak inside the stage. "Before the interior point"
includes G. One process per solve.

| Configuration (f, d, rows of the largest small SVD) | Code | First SVD, highest | Before the interior point | Interior point, highest | Small SVDs, highest | Peak of `two_sided` |
|---|---|---|---|---|---|---|
| 370 (3,311; 934; 14,885) | old | 1,055 | 813 | 983 | 1,281 | 1,281 |
| | new | 730 | 606 | 749 | 830 | 830 |
| | new, `product_rows=2048` | 730 | 606 | 629 | 842 | 842 |
| 99 (3,300; 934; 18,844 = all) | old | 1,053 | 811 | 982 | 1,417 | 1,417 |
| | new | 730 | 609 | 748 | 894 | 894 |
| 347 (3,236; 1,014; 2,753) | old | 1,032 | 819 | 1,006 | 959 | 1,032 |
| | new | 715 | 620 | 774 | 681 | 774 |
| | new, `product_rows=2048` | 714 | 620 | 644 | 672 | 714 |
| 244 (3,127; 1,125; 7,241, `polished` twice) | old | 1,002 | 828 | 1,041 | 1,287 | 1,287 |
| | new | 693 | 599 | 815 | 826 | 826 |
| 175 (4,424; 82; 9,854), code of 22:00 | old | 1,378 | 808 | 815 | 836 | 1,378 |
| | new (first SVD still through scipy) | 939 | 519 | 532 | 533 | 939 |

The process itself starts at about 154 MiB at ring 12 (interpreter 61, B 93).
At rings 10 and 11 G is tiny (d is 0 to 448) and the first SVD is the peak:
ring 11 on the dense path old 311 to 377 MiB, new 260 to 344 MiB (16 solves).

Times are not comparable between the rows: the machine was shared with the
ring-13 batch and seven other jobs (load 8 to 9 on 4 cores).

## Ring 13: extrapolation

Not measured. An array-size model (scratch `model.py`): the arrays listed
above, 61 MiB for the interpreter, 2 % ones in B, and two fitted terms for
the first SVD (rise above the RSS before the call: old 2 f m + f^2 + m^2 +
4 min(f, m)^2 numbers, new f^2 + m^2 + 2.5 min(f, m)^2; fitted on 7 shapes
of rings 11 and 12, within 5 % there). At ring 12 the model gives 810, 866,
734 and 767 MiB for the new peaks of 370, 99, 347, 244 against 830, 894, 774
and 826 measured: 2 to 7 % low. For the old code at ring 13 it gives 8,612
MiB for 603 against 8,883 measured earlier, and 11,297 for 596 against
11,466: 1.5 to 3 % low. So read the figures below as about 5 % low, and as
resident memory. What `memory=` limits is the address space (`RLIMIT_AS`),
and that is higher by an amount that was not measured for the new code:

- in the runs of brief 9 (old code, peak in the interior point or in
  `polished`) it was 430 MiB above the resident peak;
- where the new peak is the first SVD (the row "f = 11,561, rank 9,000"),
  LAPACK's work array is allocated whole but the model's term for it is a fit
  to what became resident: gesdd asks for 3.00 min(f, m)^2 numbers with full
  matrices (asked of LAPACK at the ring-13 shapes, nothing allocated:
  2,922 MiB for 11,561 x 11,298, 1,271 MiB for 7,452 x 11,298, 992 MiB for
  6,581 x 11,298; `.cache/logs/b10_densemem_fix_svd.log`) against the
  model's 2.5 min^2 (2,435 and 1,059 MiB). So in that row the address space
  is about a further 0.5 GiB above the figure: roughly 6,343 + 5 % + 490 +
  430 = about 7.6 GiB, still an extrapolation;
- for the thin SVDs of `polished` and `settled` gesdd asks for 4.00 d^2
  numbers (505 MiB at d = 4,066, 688 MiB at d = 4,746), which the model
  counts in full.

| Ring 13 | Old code | New code | New, `product_rows=4096` | Stage of the new peak |
|---|---|---|---|---|
| 603 (f 6,581, d 4,746, Z_lo 939) | 8,612 (measured earlier: 8,883) | **7,101** | 5,082 | interior-point product |
| 596 (f 7,452, d 4,066, 24,696 named) | 11,297 (measured earlier: 11,466) | **6,498** | 6,498 | `polished` |
| sizes of 596, every colouring named | 17,678 | 8,625 | 8,625 | `polished` |
| sizes of 603, every colouring named | 20,135 | 9,784 | 9,784 | `polished` |
| f = 11,561 (the largest Ext), rank 9,000 assumed, every colouring named | 12,221 | 6,343 | 6,343 | first SVD |
| the same with rank 8,000 assumed | 15,494 | 7,357 | 7,357 | `polished` |

All MiB, all extrapolated except where it says measured. In words: about
6.9 GiB instead of 8.7 for the configurations seen so far in the batch
(Z_lo of 227 to 2,530), about 6.3 GiB instead of 11.2 for 596, and under
about 10 GiB (9.6 GiB + 5 %) in the worst case the model can construct from
the sizes seen (every non-extending colouring named in `polished`, which
happened at ring 12 in `settled` for 99). The ranks of B on Ext for the
large-Ext configurations of ring 13 are not known; the two last rows assume
them.

What remains at the peak in the new code: G itself (1.8 to 2.2 GiB), B as
int8 held by the caller (716 MiB), `right[:rank]` (about 600 MiB), N and
`left` (350 to 400 MiB each), and then either one scaled copy of G (the
product) or a copy of Gz and its U.

## Failures and dead ends

- Keeping `left[:, :rank]` and `right[:rank]` as column-major copies changed
  the last digits (18 of 18 small solves differed in y, at 1e-14 relative;
  sets and verdicts the same). scipy returns both row-major, and numpy calls
  another BLAS routine for a column-major matrix. Row-major copies are
  byte-identical.
- `scipy.linalg.svd(..., overwrite_a=True)` on a column-major copy was the
  first version of the small SVDs. Byte-identical, but measured on 99 it
  still held three arrays of the size of the matrix, not two (U twice). The
  direct LAPACK call replaced it. My first count ("two arrays") was wrong
  until measured.
- The first direct call failed with an AttributeError
  (`scipy.linalg.lapack.dgesdd_lwork` used without `get_lapack_funcs`).
- The interior-point product cannot be made smaller without changing the
  order of the additions; no byte-identical way was found. Hence
  `product_rows` is an option and off.
- My own address-space limit of 1,500 MiB stopped the old function on 99
  ("Memory error in scipy.linalg.svd" at about 850 MiB resident): the limit
  was the test's, not the code's. Later runs: limit 2,600 MiB and an outside
  watch that kills above 1,400 MiB resident. The old function on 99 reached
  1,417 MiB between two polls of the watch and was not stopped.
- The source changed three times while ring-12 runs were queued (stage by
  stage as measurements came in). The rows marked "code of 22:00" are of
  the version before the last change; every other "new" row is of the final
  file. 175 and 428 were not run again by this work; the review ran them with
  `d1953b36` (byte for byte, see "After review"). They were not run with the
  last file `e6126836`, which differs from `d1953b36` in comments and in the
  early return for an empty matrix only.
- Two waiting queue scripts were not stopped by `pkill` (wrong pattern) and
  were found and stopped by process id before they had started anything.

## In doubt

- The ring-12 dense path was not compared on the configurations themselves,
  only on made-up problems of that width (see "After review").
- The address space of the new code was not measured anywhere near ring-13
  size; the allowance above the resident figures is partly brief 9's (old
  code) and partly LAPACK's own request.
- No ring-13 run: the peaks are a model. The model's first-SVD term is a
  fit, not an account of what LAPACK allocates.
- Byte-identity was shown with one BLAS thread on this machine (numpy 2.5.3,
  scipy 1.18.1, OpenBLAS). With several threads, or another BLAS, old and
  new each give other last digits than here; that old and new still agree
  with each other there was not tested.
- Ring-13 answers already stored by the batch were made by the old code. If
  the new code is byte-identical at ring 13 too (not tested, expected from
  the above), a recomputation gives the same files; with `product_rows` it
  would not.
- `product_rows` kept sets and verdicts in all 38 solves tried, but
  347 shows how far the vectors move, and 347 is the configuration whose
  verdict already depends on the path. It should not be switched on for a
  ring whose results are to be compared with stored ones.

## How to repeat

Scratch folder of the session: `.../scratchpad/b10/densemem/` (`ts_run.py`,
`ts_compare.py`, `stages.py`, `model.py`, `batch.sh`, `attempts.md`; the old
tree in `old/`, the saved answers in `out/`).

    git archive brief-9 src data | tar -x -C OLD            # the function before
    cd TREE && PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
        python ts_run.py OUT TAG MODE LIMIT_MIB CONFIG[:cap] ...
    python ts_compare.py OUT old_dense final_dense
    python stages.py OUT old_sparse final_sparse -- 370_10000
    python model.py

`TREE` is `OLD` with `TAG` old, or this worktree with another tag; `MODE` is
`dense`, `sparse`, or either with `+rowsN`. For the comparison that is
missing (needs about 2.5 GB free):

    ... ts_run.py OUT old dense 4000 370 244 347 99      (in OLD)
    ... ts_run.py OUT final dense 4000 370 244 347 99    (in this worktree)
    python ts_compare.py OUT old_dense final_dense

`python -m src.test_reducibility` prints `ok`; `python -m
src.stage3_exact_z check 8` says "5 rows; checked 5; all checked rows as
stored" (configurations 3, 4, 5, 8, 24, each "EXACT, as in the row"); both
modules import with `fcntl` and `resource` blocked, and scipy is not loaded
at import. Commands and raw output for the last file (`e6126836`):
`.cache/logs/b10_densemem_fix_checks.log`. The earlier log
`b10_densemem_final_checks.log` is a summary without the commands.

The runs added after review: scratch `fix/` (`q.sh`, `scout.sh`,
`svdtest.py`, answers in `fix/out3`) and `review/` (`run_sub.py`, `cmp.py`),
logs `.cache/logs/b10_densemem_fix_*.log`. `fix/scout.sh` was a search with
the new function alone for made-up problems that reach `polished` (10 runs,
one did, at cap 1); its answers are not part of any comparison.
