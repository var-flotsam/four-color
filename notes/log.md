# Research log

Newest entries at the top. Record what was tried, what was learned, and which
approaches turned out to be dead ends, so no one repeats them.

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

**Not yet checked (open items).**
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
