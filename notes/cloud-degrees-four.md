# Four-edge contracts for the two open degree-lowered configurations of ring size 12

Date: 2026-12-22. Programme: `src/stage2_degrees_four.py`; table:
`results/stage2_degrees_four.csv`. Nothing here is a lemma, and nothing here
changes coverage (coverage is decided in `lemmas/`).

## Question

`notes/stage2-structure.md`, section 5: lowering one degree of a member of the
RSST list gives 2,273 configurations; 6 were left open because no contract of
up to 3 edges was found and 4 edges were never searched
(`results/stage2_degrees_followup.csv`). Two of the six have ring size 12:
from configuration 23 at vertex 18 and from configuration 83 at vertex 20.
The other four (from 203, 207, 216, 297) have ring size 13 and were **not
touched** here.

## Result (exact; integer and combinatorial checks only, no floating point)

Both have a contract of 4 edges.

**Two vertex numberings occur; they differ by one.** The parent (a member of
the list, ring size 13) has ring 1..13 and configuration vertices 14..21. The
lowered configuration, as `free_completion.build` returns it, has ring 1..12
and configuration vertices 13..20, and its configuration vertex u is the
parent's vertex u+1 (checked: the adjacency among configuration vertices is
the parent's with every number lowered by one, for both cases;
`.cache/logs/b10_lowered_probe.log`). The column "vertex" of
`results/stage2_degrees_followup.csv` and of `results/stage2_degrees_four.csv`,
and the phrases "from 23 at vertex 18" and "from 83 at vertex 20", use the
**parent's** numbers. Contracts, triads and every other vertex number in this
note and in the `contract` column use the **lowered** numbers. So the vertex
whose degree was lowered (6 to 5 in both cases) is vertex 17 of the lowered
configuration in case 23 and vertex 19 in case 83. In particular the triad
"18" of case 23 is not the lowered vertex (it is the parent's vertex 19, of
degree 5 before and after).

| From | Vertex lowered: parent's number | the same vertex in the lowered numbering | Ring | Surviving colourings | Contract X (lowered numbering) | Triads found (lowered numbering) |
|---|---|---|---|---|---|---|
| 23 | 18 | 17 | 12 | 11,442 | 2-14, 12-14, 4-15, 6-15 | 13, 14, 15, 18 |
| 83 | 20 | 19 | 12 | 11,498 | 2-15, 4-15, 6-13, 12-13 | 13, 14, 15, 16 |

Degrees of the configuration vertices, lowered numbering 13..20:
6, 6, 6, 6, 5, 5, 6, 5 (case 23; parent 6, 6, 6, 6, 6, 5, 6, 5 on 14..21) and
7, 5, 6, 5, 6, 6, 5, 5 (case 83; parent 7, 5, 6, 5, 6, 6, 6, 5).

What was checked, for each of the two:

1. The lowered configuration was rebuilt as `stage2_degrees_followup.py` does
   (`interior_rotation`, drop the first outside neighbour of the vertex,
   `build`). The maximal consistent set was recomputed with
   `extendable_ids`, `kempe_orbits(12)`, `maximal_consistent`: 3,339 / 3,350
   of the 22,144 ring colourings extend, and 11,442 / 11,498 survive. The
   survivor counts equal those in `results/stage2_degrees_followup.csv`
   (asserted in the programme).
2. `contract_problems` returns no problem for X (non-ring edges, sparse, a
   triad exists).
3. For **every** surviving colouring, `reducibility.contract_extends` returns
   False for X, and a second routine written for this job
   (`collapsed_colouring`: backtracking on the uncollapsed graph, equal colours
   across X, different colours across every other edge) finds no colouring.
   This is `verify_contract`; it is run by the search when it stops and again,
   from the csv alone, by `python -m src.stage2_degrees_four verify`.

So each of the two lowered configurations is **C-reducible in RSST's sense as
checked by this repository's checker** (`contract_problems` for the side
conditions of JCTB 70 (1997), (3.2) and (3.6); the maximal consistent set
of lemma L001's vertex-language reading). Of the 6 open cases of section 5,
4 remain open, all of ring size 13.

Shape of the two contracts: two edges at each of two vertices of the
configuration, each edge going to a ring vertex (23: vertices 14 and 15, both
of degree 6; 83: vertex 15 of degree 6 and vertex 13 of degree 7; lowered
numbering, and in neither case the vertex whose degree was lowered). For
comparison, the stored contracts of the parents (ring 13, in the parents' own
numbering) are 1-15, 3-15, 5-16, 7-16 (configuration 23) and 1-14, 7-14, 3-16,
5-16 (configuration 83): the same type. Among the 384 list members with a contract, 113 have a contract
edge at a ring vertex, and 27 of the 44 four-edge contracts consist of such
edges only (counted from `data/` with `rsst_format.parse`).

Each contract is minimal in this sense: dropping any one of its edges leaves a
3-edge set that passes the side conditions but lets survivors extend
(23: 308, 308, 353, 353 survivors for the four choices; 83: 480, 480, 360,
402). With X collapsed, 792 (23) and 576 (83) of the 22,144 ring colourings
extend, none of them a survivor.

## The search

Candidate sets = sets of non-ring edges that pass `contract_problems`, in the
order of `itertools.combinations` over the sorted edge list, sizes 1, 2, 3, 4.
Both configurations have 33 non-ring edges (40,920 four-edge sets each).

| From | Candidates, size 1 / 2 / 3 / 4 | All | Tested when the search stopped | Seconds | Peak MB |
|---|---|---|---|---|---|
| 23 at 18 | 33 / 474 / 3,900 / 20,114 | 24,521 | 7,495 | 118 | 47 |
| 83 at 20 | 33 / 474 / 3,899 / 20,213 | 24,619 | 9,723 | 95 | 52 |

Seconds and peak MB are those of the run that **stopped at the first
contract**; they are not the time of a full enumeration. No full enumeration
of the candidates was run. Before the run, "about 3 minutes per configuration
for all candidates" was extrapolated from the first 4,500 sets in 34 s; that
extrapolation was too low, because those sets are the ones of size 1 to 3 and
the rate fell once the four-edge sets began (case 23 in
`.cache/logs/b10_lowered_search.log`: 4,500 sets at 34 s, 5,000 at 68 s,
7,495 at 113 s, about 70 s per 2,500 four-edge sets; case 83 was faster in
places). At the rate of case 23 all 24,521 candidates would take roughly 9
minutes or more; this too is an extrapolation, not a measurement. It matters
for anyone who wants the count of all four-edge contracts or plans the ring-13
cases, where both the number of survivors and the number of sets are larger.

Memory: the ring-12 Kempe table is 5.2 MiB of arrays; a process that only
loads it peaks at 37 MB (30 MB before loading), and testing all 40,920
four-edge sets with `contract_problems` takes about 3 s per configuration
(`.cache/logs/b10_lowered_probe.log`, a rerun of the first probe, whose output
had not been kept; that first probe had shown 41 MB and 2 s on the terminal).
The search itself peaked at 47 and 52 MB.

The search stops at the first contract, so:

- **Sizes 1 to 3 were searched completely again** (4,407 and 4,406 sets) and
  gave nothing, which agrees with `stage2_degrees_followup.csv`.
- Of the four-edge candidates only the first 3,088 (23) and 5,317 (83) were
  tested. How many four-edge contracts there are in all was **not** counted.
- Every set rejected before the stop (7,494 and 9,722) was rejected by a
  stored witness: a surviving ring colouring and an explicit colouring of the
  whole free completion, constant on X and proper elsewhere, checked edge by
  edge (`witness_ok`) and confirmed by `contract_extends`.
  `python -m src.stage2_degrees_four check 12 STATE` re-reads them:
  7,494 of 7,494 and 9,722 of 9,722 pass. The witness files are in the scratch
  tree, not in the repository; a rerun writes them again (which survivor is
  the witness can differ after a resumed run, because the order in which
  survivors are tried depends on earlier hits).

Checks of the new routine: on the 49 list members of ring size at most 11 that
have a stored contract, `verify_contract` accepts the stored contract against
the recomputed maximal consistent set; on 10,904 random (edge set, ring
colouring) pairs from those configurations the two extension routines agree.

Resume: the state file is written every 500 sets. A run stopped after 25 s and
started again resumed at set 4,000 (153 witness lines written after the last
checkpoint were dropped) and ended with the same two contracts and the same
numbers of sets tested.

## Merge alone (optional item)

`python -m src.stage2_degrees_four merge` applies `merges_alone` of
`src/stage3_merge_only.py` to the two lowered configurations: 843 safe merges
(23) and 1,917 (83); **for none of them do all constant colourings extend.**
(The safety rule is the sufficient test `safe_partitions`, as in that module;
a merge it does not call safe was not tried.)

## What is not shown, and what is in doubt

- Nothing about the four ring-13 cases.
- The Kempe table was read from `.cache/kempe_r12.npz` (written 2026-12-15) and
  was not regenerated by the search. In the review of this work it was
  regenerated with `kempe_orbits(12)` into a scratch folder and found
  identical to the cached file, array by array (7 arrays). That removes a
  stale or damaged cache file as a source of error; it is the same code, so it
  is not a second implementation.
- **The survivor set rests on one implementation.** `maximal_consistent` and
  the Kempe-orbit construction of `src/reducibility.py` were not written a
  second time. The review compared them with the authors' numbers at ring size
  12: on 18 list members (12 random, and 20, 62, 64, 66, 89, 90, which have
  four-edge contracts) the number of extending colourings and the size of the
  maximal consistent set equal the values in the data file in 18 of 18, and
  `verify_contract` accepts the 12 stored contracts among them. The extension
  counts (3,339 / 3,350; 792 / 576 with X collapsed), the side conditions, the
  minimality numbers and the stored witnesses were reproduced in the review
  with separate brute-force code. Those review scripts are in the scratch tree,
  not in the repository.
- "C-reducible" is as this repository's checker reads RSST's definitions; the
  authors' program was not run on these two configurations.
- The degree-lowering observation stays an observation. These two cases are no
  longer candidates for a counterexample among the six; that is all.

## How to repeat

    python -m src.stage2_degrees_four 12 STATE_DIR     # search; see below for the time
    python -m src.stage2_degrees_four verify           # re-check the contracts in the csv
    python -m src.stage2_degrees_four check 12 STATE_DIR
    python -m src.stage2_degrees_four merge 12

The search took 118 s + 95 s (about 4 minutes, at most 52 MB) because it stops
at the first contract of each configuration; that is not the time of a full
search. Without STATE_DIR the state goes to `.cache/stage2_degrees_four/`. The first
argument is the largest ring size to take from the open rows; 13 would also
take the four ring-13 rows and needs the ring-13 Kempe table (not tried).

## Record of the run: failures and slips

- The first probe script failed with `No module named 'src'` (script outside
  the repository; rerun with `PYTHONPATH=.`). Its figures were printed to the
  terminal only; see "Memory" above for the logged rerun.
- The first resume test was invalid: the process id taken from `$!` after
  `nohup setsid ... &` was not the Python process, so the "stopped" run kept
  running and a second run wrote to the same state folder at the same time
  (two processes of about 50 MB each for about two minutes, against the
  one-process rule of the session; the results csv was rewritten with the same
  contracts and different seconds). That folder was deleted. The test was
  repeated in a fresh folder with the process found by `pgrep`; that is the
  resume test reported above. The csv in the repository is the one from the
  first, undisturbed run.
- A mode that tested all 4-edge sets, including those failing the side
  conditions, was written for the case "no contract found" and removed without
  being run.
- The run-time extrapolation made before the search was too low (see "The
  search").
- The first version of this note gave the lowered vertex in the parent's
  numbering next to contracts in the lowered numbering without saying so;
  corrected above.
- Not done: the four ring-13 cases; a count of all four-edge contracts; a
  second implementation of the maximal consistent set.

Logs: `.cache/logs/b10_lowered_search.log`, `b10_lowered_verify.log`,
`b10_lowered_sanity.log`, `b10_lowered_probe.log`, `b10_lowered_fix.log`.
