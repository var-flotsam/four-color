# Research log

Newest entries at the top. Record what was tried, what was learned, and which
approaches turned out to be dead ends, so no one repeats them.

## 2026-12-07 — Stage 2: structure

Full write-up: `notes/stage2-structure.md`. Summary:

- **Distance to a human proof, measured.** A line-by-line Kempe certificate for
  all 633 configurations has 1,275,265,015 lines; no reordering can bring it
  below 314,639,184. Ring sizes 13 and 14 account for 94.5% of it, and each
  extra ring vertex multiplies the work by about 4.5. The Birkhoff diamond
  (configuration 1) needs only 45 lines.
- **No redundancy.** No configuration appears in another. None of the 1,718
  sub-configurations with ring size at most 12 is D-reducible or C-reducible
  with one edge.
- **140 shapes**; within a shape the members differ by degrees.
- **Lowering one degree** of a list member gives a covered configuration in
  2,267 of 2,273 cases; 6 are open.
- **Contracts** fall into a few types (single interior edge: 264; star at one
  vertex: 62; ...).
- Kempe closures are deep: 4 to 20 rounds for D-reducible configurations.

**Dead ends recorded.** (1) Replacing configurations by smaller pieces of
themselves: nothing reducible found. (2) Shortening Kempe certificates by a
better choice of splits: at most a factor of 4.

**Not done.** Sub-configurations with ring size 13 and above; 2-to-4-edge
contracts for sub-configurations; 4-edge contracts for the 6 open
degree-lowering cases; a literature check on unavoidable sets with smaller rings.

**Next.** Stage 3, starting with L002: a written, checked hand proof for the
Birkhoff diamond generated from its certificate.

## 2026-12-07 — Stage 1 open items closed

**1. Contract side conditions: all 384 contracts pass.**
The exact definitions are in RSST's paper (JCTB 70, 1997; authors' copy at
`https://thomas.math.gatech.edu/PAP/fc.pdf`, not stored in this repository):
- p. 9: a contract X is a nonempty subset of E(S) − E(R), sparse in S, such that no
  colouring in C′ is the restriction of a tri-colouring of S modulo X;
- p. 6: sparse means every region has at most one edge of X, and the infinite
  region has none;
- theorem (3.2): 1 ≤ |X| ≤ 4;
- (3.6), p. 11: if |X| = 4 there is a *triad* (an interior vertex with at least
  three neighbours touching X; if its degree is 5, not every edge of X faces it).

`contract_problems` in `src/reducibility.py` checks all of these, and
`src/run_stage1.py` now includes them in the verdict. A contract is present
exactly when b > 0. The tests confirm that broken contracts (two edges on one
triangle, a ring edge, no triad) are rejected.

One more point is now settled. RSST's coloring condition is about edge
tri-colourings of S modulo X. We test vertex 4-colourings of S with the ends of
each X-edge forced equal. These agree: S is a disc, so an edge-colouring whose
values sum to zero around every triangle (counting X-edges as zero) comes from a
vertex colouring, and conversely.

**2. Lemma L001 written and checked.** See
`lemmas/L001-consistency-in-vertex-language.md`. It proves that our Kempe orbits
on vertex colourings are exactly RSST's sets of edge-colourings fitting a signed
matching, so `maximal_consistent` computes their C′(K). The earlier worry about
a Hex-type lemma is gone: correctness of the program needs only L001, and the
geometric input stays RSST's theorem (3.1). `src/check_lemma_L001.py` implements
their definition literally and agrees with ours, as sets, on all 302
configurations with ring size at most 12. For ring sizes 13 and 14 the literal
check is too large as written; there we have the proof plus the matching counts.

**Still relied on, not re-proved here.** RSST (2.1) to (2.5) and (3.1) to (3.7)
as mathematics: the hand-written part of the reducibility half. And the whole
unavoidability half.

**Observation for Stage 2.** Of the 44 four-edge contracts, 34 have four triads,
2 have three and 8 have two. In every case each vertex meeting condition (ii)
is a triad, so condition (iii) never excludes anything in the data.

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

**Not yet checked (open items).** Items 1 and 2 were closed later the same
day; see the entry above.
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
