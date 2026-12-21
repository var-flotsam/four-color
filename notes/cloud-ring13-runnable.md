# Ring 13 made runnable with the repository's modules (2026-12-21)

Branch `brief-9`, cut from `brief-8`. Follows the ring-13 probe in
`notes/cloud-exact-z-small-rings.md`, which listed six defects. This note
says what was changed for each, what was run to show that ring sizes up to 12
are unaffected, and what one ring-13 configuration (603) gave from end to
end. **The ring-13 batch was not started.** One configuration of 194 is done.

Everything called "exact" below is the verdict of `src.check_exact_z`
(integers only). Everything about `two_sided` ("complete", Z_lo, O_lo) is a
floating-point verdict. The running record of the session (`attempts.md`)
and the scratch scripts named below are in the session's scratch folder, not
in the repository; the logs are in `.cache/logs/b9_*.log`.

## What changed

| Defect of the probe | Change | Where |
|---|---|---|
| 1. `two_sided` killed for lack of memory | The float copy of B on the non-extending colourings and its transpose are scipy sparse (CSR) matrices when one dense copy would be above 2e9 bytes (`SPARSE_COPY_FROM`); argument `sparse=` forces either. Up to ring 12 a copy is at most 0.65 GB, so the dense path is taken there and nothing changes | `src/stage3_merge_survey.py`: `two_sided` |
| 2. `_dense_workers` assumed 2.5 GB | Memory per worker by ring size (`DENSE_GB`: 12: 2.5, 13: 12.0); above 13 one worker (never measured) | `_dense_workers` |
| 3. Iteration limit 200 not reachable | `maxit=N` on the command line of `other ... check=dense`, through `other`, `_dense_one`, `_dense_answer`, `two_sided` to `_dense_ipm`. Default 200. A failure on record is reused only for the same cap, limit and maxit. The cache files and the `attempt` text name maxit only when it is not 200 | `other`, `_dense_one`, `_dense_answer`, `_dense_attempt`, the command line |
| 5. `exact_z` repeated a failure that does not depend on D | After a failure at "y >= 0 on N" (certificate) or "Bx >= 0 on N" (witness) the larger D of the same row order are skipped (`NOT_FROM_ROUNDING`); the attempt's text says so. Other failures go through the D as before | `src/stage3_exact_z.py`: `exact_z` (inner `rounding`) |
| No command built the ring-13 inputs | `python -m src.stage3_merge_survey prepare RING` builds `.cache/kempe_r{RING}.npz` and `.cache/rounds_r{RING}.npz` where missing, Ext from `extendable_ids`; writes nothing in `results/` | `prepare`; `rounds_for_ring(r, sets=None)` in `src/stage3_grouping.py` takes the sets as an argument and writes its file atomically |
| 4. and 6. Peak memory, the guard that polled | `python -m src.stage3_exact_z run RING ...`: see below | `run`, `_guarded`, `_limit_memory`, `_dense_step` |

Not changed: `src/check_exact_z.py`, `notes/log.md`, `README.md`, `lemmas/`,
any tracked results file. Defect 4 (the peak of 11,466 MiB on 596) is not
reduced; a configuration that needs more than the limit ends without an
answer and gets a row that says so.

### The command `run`

    python -m src.stage3_exact_z run RING [configurations ...] [memory=GIB] [seconds=N]
                                          [cap=N] [limit=SECONDS] [maxit=N] [redo=failed|all]

For each configuration, fewest extending colourings first: the dense solve in
a process of its own, then the rounding and check in another, never both at
once; a second `run` is refused by a lock file (Unix).

- Memory guard: each of these processes sets a hard limit on its own address
  space before it starts (`resource.setrlimit(RLIMIT_AS)`, default 12.5 GiB,
  `memory=`). Nothing polls. `resource` is imported inside the function; on
  Windows nothing is limited and the output says so.
- A step that uses no processor time for 300 s is stopped. This was added
  after a test: under a small limit OpenBLAS, refused memory, called `exit`
  and hung in its own exit handler (backtrace in `attempts.md`). This watch
  reads `/proc` and does poll; it is for the hang, not for the memory.
- `seconds=` (default 18000) is the time for one configuration, both steps.
- A dense answer that is not complete is rounded as well; the row's `source`
  then reads "... NOT complete (lower bounds)".
- One row per configuration in `results/stage3_exact_z_r{RING}.csv`, written
  after each configuration with the module's `write_csv` (temporary file,
  then `os.replace`). Vector files stay in `.cache/exact_z_r{RING}/`; the row
  has `file_bytes`, `file_sha256`, `text_sha256`. A configuration without an
  answer has exact = no and the reason in `failed`. Times, peaks and limits
  of both steps are in `.cache/exact_z_r{RING}/N.run.json` (under `dense`,
  `seconds` is the process and `answer.seconds` the solve).
- Started again, it skips what has a record with the recorded vector file,
  and what an earlier run ended without an answer (`redo=failed` tries those
  again). A run stopped from outside records nothing for the configuration
  it was at.

### Changed after review

Two reviews found faults in `run`; each was reproduced on ring 11 in a
scratch tree before and tested after the change.

- Stopping only the `run` process (SIGTERM or SIGKILL to its pid) left the
  step's process running alone, without time limit, holding the lock; when
  it ended it had written a record and no row, and no later run wrote the
  row. Now the step's process asks the system to end it when its parent
  ends (Linux `prctl`, `_end_with_parent`), `run` turns SIGTERM into an
  ordinary exit that stops the step first, and a configuration read back
  from its record has its row written again. Tested: SIGKILL and SIGTERM to
  the parent during a rounding (no process left, the same command accepted
  at once, row written); a tree left by the old code with a record and no
  row (the row appeared). Not on Linux nothing ties the step to its parent:
  stop the process group there.
- `redo=all` (or `redo=failed`) ending without an answer overwrote the row
  of an exact configuration with exact = no while record and vector file
  stayed. Now, if the earlier record is there with its recorded file, it
  and its row are left and the output says so. Tested with `memory=0.2`.
- A dense solve on record as an error (ValueError, ArithmeticError) was
  returned again by every `redo`. Now `redo=failed` and `redo=all` solve
  such a one again (`retry_error` of `_dense_answer`; the survey's commands
  do not set it, so they behave as before). An answer that is merely not
  complete is still reused for the same cap, limit and maxit. Tested with
  an error file written by hand; no real solve has stored one.
- A row without an answer no longer takes `source` from vectors left by an
  earlier dense answer when this run's dense step failed.
- The lock file is no longer emptied by a start that is refused.

## Checks that ring sizes up to 12 are unaffected

**`two_sided`** (scratch `ts_run.py`, `ts_compare.py`; logs `b9_ts_old.log`,
`b9_ts_new.log`, table `b9_ts_compare.log`). 31 solves on 29 configurations:
1, 2, 3, 4, 5, 8, 24, 6, 7, 12, 25, 26, 27, 38, 9, 35, 19, 77, 41, 49, 15,
70, 71, 370, 99, 347, 175, 428, 244 at cap 1e4, and 70, 71 also at cap 1e2.
Each was solved three times: the code before the change (`git archive HEAD`),
the code now with its default, and the code now with `sparse=True`. Two BLAS
threads each.

| Compared with the code before | Z_lo and O_lo the same | complete / not complete the same | y and x bit for bit |
|---|---|---|---|
| Now, default (dense up to ring 12) | 31 of 31 | 31 of 31 | 31 of 31 |
| Now, `sparse=True` | 31 of 31 | **30 of 31** | no (differences up to 9.8e5 where the largest y is 5.0e6, on 244) |

The one difference: 347 (ring 12). Before and default: not complete, "the
scale rule fails" (Z_lo holds against witnesses up to 1.3e4, the largest x is
1.6e4). Sparse: complete (holds to 2.9e4). The answer brief 6 cached for 347
is complete (1.9e4). So 347 sits on that threshold and its verdict moves with
the floating-point path; its two sets are the same in all three. In these
runs 24 solves were complete and 7 not (70 and 71 at 1e4, 71 at 1e2, 175,
428, 244, 347) by the code before. This is why the sparse path is taken by
size only: at rings up to 12 the code path is the old one. At ring 13 the
sparse path cannot be compared with the dense one, which does not fit.

**`exact_z`** (scratch `regress_exact.py`: the module's `batch` with
`redo=all`, the modules' cache and results folders pointed at a scratch tree
with links to the real inputs, so no tracked file and no shared record was
rewritten; `compare_exact.py` compares every csv column but the times, the
peak and `file`). Logs `b9_exact_regress_small.log`, `b9_exact_regress_r12.log`.

| Ring | Rows redone | Exact | Same Z_0 size as tracked | Every compared column equal | Differences |
|---|---|---|---|---|---|
| 8 | 5 of 5 | 5 | 5 | 5 | none |
| 9 | 8 of 8 | 8 | 8 | 8 | none |
| 10 | 31 of 31 | 31 | 31 | 31 | none |
| 12 | 14 of 175 (347, 175, 176, 390, 244, 99, 600, 20, 557, 371, 428, 370, 131, 413) | 14 | 14 | 11 | 347: `attempts` only; 175, 176: `file_bytes` and both hashes |

- 347: one failed certificate in sparse order instead of three, then the
  same witness and certificate; both hashes as tracked. The attempt path
  changed, the vectors did not.
- 175 and 176: the attempt text is the same, the hashes are not. Their
  witness comes from the linear programme of the fallback, in floating
  point. The code before the change, run now on the two
  (`b9_exact_old_175_176.log`), gives the same new hashes as the code now
  (text hashes beginning 4138b77b938d and 1e237514b5e1). So the difference
  from the tracked rows does not come from this change; the fallback's vector
  is not reproducible from the run of brief 7 to a run now. Why was not
  found. 390, the third with the fallback, reproduced its tracked hash. The
  tracked rows and files of 175 and 176 were left as they are; `check 12`
  judges the stored files, not a recomputation.

**`prepare`** (scratch `prep_test.py`, scratch cache): for rings 6 to 12 the
rounds files built from `extendable_ids` equal the files in the cache, array
by array (1, 1, 5, 8, 31, 81, 175 entries), and so do the Kempe files. At
ring 13 the file built equals the probe's.

**`maxit`** (scratch `maxit_test.py`, ring 9, configuration 26, scratch
cache): `maxit=1` ends "ipm iteration limit" and is stored as a failure with
maxit 1; the same command reuses it; without `maxit` it is solved again and
is complete, with the failure listed in front ("at most 1 iterations"). The
json of a default run has no entry `maxit`.

**The guards** (scratch tree, ring 10, configurations 9 and 35): with too
little memory both steps end without an answer and get a row (three ways
seen: MemoryError, the process ending itself, the hang stopped by the
watch); a second start skips them; `redo=failed` takes them up; `seconds=9`
stops the rounding of 35 at the time limit. Only tiny limits were tried: no
ring-13 process has hit the limit.

`python -m src.test_reducibility` prints `ok`. `python -m src.stage3_exact_z
check R` says "all checked rows as stored" for R = 6, 7, 8, 9, 10, 11 (1, 1,
5, 8, 31, 81 rows) and for 13 (1 row) (`b9_final_checks.log`). The modules
import with `fcntl`, `resource`, python-flint and scipy blocked.

## Configuration 603 from end to end

    python -m src.stage3_exact_z run 13 603

from a cache without any ring-13 file under the official names (log
`b9_run13_603.log`; nothing of `.cache/b8_probe_r13/` was read).

| Step | Time | Peak memory | Address space | Outcome |
|---|---|---|---|---|
| Prerequisites (Kempe orbits, Ext of 194, rounds) | 72 s | not recorded | | `.cache/kempe_r13.npz`, `.cache/rounds_r13.npz` |
| Dense solve, sparse path, 4 BLAS threads | 762 s solve, 770 s process | 8,872 MiB | 9,302 MiB | complete (floating point); Z_lo 939, O_lo 58,910 of 59,849 |
| Rounding and check | 1,407 s (pivots 758.0, choice of D 8.3, solves 609.3, checks 23.7) | 5,262 MiB | 5,490 MiB | **exact**: certificate and witness passed |
| The whole command | 2,249 s | 8,909 MiB (sum over all python processes, watched from outside every second) | | one row in `results/stage3_exact_z_r13.csv` |

- Exact Z_0: 939 of 59,849, the probe's number. The vector file is the
  probe's byte for byte (1,714,437 bytes, the same SHA-256 of file and of
  text), the dense y is the probe's bit for bit, and the merge counts are the
  same (safe merges 9,341, with certificate 0, outright 0).
- Slower than the probe (656 s and 1,281 s there). Not explained.
- The address space was 430 MiB and 228 MiB above the peak memory. The limit
  of 12.5 GiB is 12,800 MiB; the probe's peak for 596 was 11,466 MiB. With
  the same overhead 596 would have about 900 MiB to spare. That is
  arithmetic; 596 was not run again.
- `check 13` judged the stored file again: exact, as in the row. The second
  start of the command read the configuration back in 0 s.
- `python -m src.stage3_merge_survey other 13 1 603 check=dense` then ran
  with the cached answer (8 s) and wrote
  `results/stage3_merge_survey_r13_other.csv`; that file was deleted again,
  it is not part of this work.

## To start the whole ring

    nohup setsid python -m src.stage3_exact_z run 13 memory=12.2 >> .cache/logs/b9_r13_batch.log 2>&1 &

603 is read back. The same command takes a stopped run up again. By the
probe's arithmetic (2 configurations, now 3 runs) this is several days.

## In doubt, or not done

- The sparse path of `two_sided` is what runs at ring 13 and cannot be
  compared with the dense path there. On rings up to 12 it named the same
  sets in 31 of 31 solves and a different verdict once.
- No ring-13 step has met the memory limit, the time limit or the stall
  watch. How a ring-13 process ends when it is refused memory was not seen.
  If scipy raises something other than MemoryError there, `_dense_answer`
  would store it as a failure of the configuration; a plain start reuses
  it, `redo=failed` solves it again.
- The limit is on address space, not on memory in use, and it is per
  process. The session's own limit (13.35 GiB for everything) is not read:
  with the default 12.5 GiB there are about 0.85 GiB for everything else in
  the session, so nothing else heavy may run beside the batch. The whole
  ring was started with `memory=12.2` for that reason.
- `maxit` above 200 was not tried on 596; whether more iterations make its
  answer complete is not known.
- The rule of defect 5 covers negative entries only. A singular pivot
  matrix or a failed equation still goes through all three D.
- 175 and 176 at ring 12: a recomputation gives other vector files than the
  tracked ones (both exact, same Z_0), with the code before and after.
- `check 12` was run at the end (`b9_check12.log`): 175 rows, all checked
  rows as stored. That judges the stored files; it recomputes nothing.
- Defect 4 of the probe (peak memory in the step that moves y) is as it was.
- `_dense_workers` gives one worker at ring 13 on this machine (15.7 GiB)
  and would give two on a machine with 24 GB or more; 12 GB per worker rests
  on two configurations.
