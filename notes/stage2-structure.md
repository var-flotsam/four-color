# Stage 2: structure of the 633 configurations

Date: 2026-12-07. Everything here was computed by the scripts named in each
section; the tables are in `results/`. Nothing in this note is a proof. It
records what the data looks like and what that suggests for Stage 3.

Vocabulary: the *interior* is the configuration itself (without the ring);
γ(v) is the degree a vertex must have; a *shape* is the interior plane graph
with the degrees ignored.

## 1. The headline: how far we are from a human-checkable proof

`src/stage2_closure.py` → `results/stage2_closure.csv`

A person checking the Kempe-chain part of a reducibility proof by hand would
work through a *certificate*. For each ring colouring that does not extend into
the configuration, the certificate names one split of the colours into two
pairs, and then, for each of the Cat(k) non-crossing chain patterns that split
allows, one chain swap that leads to a colouring already known to be good. One
pattern is one line to check.

| Ring size | Configurations | Lines per configuration (median) | Share of all lines |
|---|---|---|---|
| 6 | 1 | 45 | 0.00% |
| 7 | 1 | 191 | 0.00% |
| 8 | 5 | 892 | 0.00% |
| 9 | 8 | 4,174 | 0.00% |
| 10 | 31 | 19,479 | 0.04% |
| 11 | 81 | 84,190 | 0.51% |
| 12 | 175 | 394,212 | 4.94% |
| 13 | 194 | 1,572,405 | 22.66% |
| 14 | 137 | 6,870,069 | 71.84% |
| **all** | **633** | | **1,275,265,015 lines** |

On top of that come 4.8 million extension checks (showing that a colouring
does extend) and 10 million contract checks.

Three conclusions.

1. **Each extra ring vertex multiplies the work by about 4.5.** Ring sizes 13
   and 14 account for 94.5% of all lines.
2. **Cleverness inside this style of proof gains at most a factor of 4.** If
   every colouring could use its cheapest split regardless of order, the total
   would still be 314,639,184 lines.
3. **So line-by-line Kempe certificates cannot be made human-checkable for the
   RSST set.** Progress needs either (a) arguments that settle many colourings
   at once, or (b) an unavoidable set with smaller rings, which means reworking
   the discharging half as well.

The one clear exception: configuration 1, the Birkhoff diamond, needs 45 lines
(25 at best). That is a hand proof, and a natural first lemma.

**New progress measure.** Besides coverage (0 / 633), we now track *certificate
lines*: 1,275,265,015. A lemma that replaces line-by-line checking for a family
lowers it.

## 2. Kempe arguments are deep, even for small configurations

Same script. The closure removes colourings in rounds; a colouring removed in
round t depends on colourings removed in earlier rounds.

- D-reducible configurations need 4 to 20 rounds (median 10).
- C-reducible ones need 5 to 130 rounds (median 17) before the surviving set
  stabilises.
- Only 4% to 38% (median 11%) of the Kempe-removable colourings go in round 1.
- Even the Birkhoff diamond needs 5 rounds.

So no configuration in the list is reducible by a one-step argument.

## 3. The list has no redundancy

`src/stage2_features.py` → `results/stage2_containment.csv`;
`src/stage2_subconfigs.py` → `results/stage2_subconfigs.csv`

- No configuration is a mirror image or relabelling of another.
- No configuration appears inside another (0 pairs out of 633 × 632).
- A *sub-configuration* is a proper subset of a configuration's vertices, with
  the same degrees, that is itself a configuration. There are 34,820 of these,
  5,481 distinct. All 1,718 with ring size at most 12 were tested: **none is
  D-reducible, and none is C-reducible with a one-edge contract.**

Limits of that test: contracts of 2 to 4 edges were not searched for
sub-configurations, and the 3,763 sub-configurations with ring size 13 to 18
were not tested (sizes above 14 are beyond the current tables).

Reading: we cannot shorten the proof by replacing a configuration with a
smaller piece of itself.

## 4. Shapes and degrees

`src/stage2_features.py` → `results/stage2_features.csv`

- Interior sizes run from 4 to 12 vertices (most have 8 or 9).
- 493 configurations have every vertex next to the ring; 123 have one hidden
  vertex and 17 have two.
- There are **140 shapes**. 50 occur once. The 20 most common shapes hold 292
  configurations, and the most common one holds 33.
- Within a shape, members differ only in their degrees, for instance
  `5 5 7 5 8 5 5 5` and `5 6 7 6 8 5 5 5` for the 33-member shape.
- Heesch's rule of thumb (interior size minus 3r/2 − 6) separates the two kinds
  well: the higher the margin, the more likely D-reducible. All 37
  configurations with margin above −2 are D-reducible, and 174 of the 183 with
  margin at most −5.5 are C-reducible.

## 5. Lowering a degree almost always stays covered

`src/stage2_degrees.py` → `results/stage2_degrees.csv`;
`src/stage2_degrees_followup.py` → `results/stage2_degrees_followup.csv`

Take a configuration from the list, pick a vertex with at least two ring
neighbours and degree at least 6, and lower its degree by 1. This gives 2,273
new configurations (from 626 of the 633).

| Outcome | Count |
|---|---|
| It is another member of the list | 371 |
| A member of the list appears inside it | 1,613 |
| Neither, but it is D-reducible | 187 |
| Neither, but C-reducible with 1 edge | 87 |
| Neither, but C-reducible with 2 or 3 edges | 9 |
| Open (no contract of up to 3 edges; 4 edges not searched) | 6 |

So **2,267 of 2,273 (99.7%) are covered**, and the 6 open cases are not known
to fail. They come from configurations 23, 83, 203, 207, 216 and 297.

Reading: within a shape, the reducible degree patterns look like a region
closed under lowering degrees, and the list members sit on its upper edge. This
is an observation, not a theorem. I know of no proof that lowering a degree
preserves reducibility, and the 6 open cases could be counterexamples.

## 6. Contracts come in a few types

`src/stage2_features.py`, columns `contract_*`

- 264 contracts are a single edge. It always joins two interior vertices, never
  a ring vertex, and never a 5–5 or 5–6 pair. The commonest degree pairs are
  6–7 (54), 5–8 (49), 7–7 (38), 5–7 (36) and 6–6 (28).
- 62 contracts are *stars* (all edges at one vertex). Of these, 27 are three
  alternate spokes of a degree-6 vertex, 16 are three spokes of a degree-7
  vertex with gaps 2, 2, 3, and 6 are three spokes of a degree-8 vertex.
- Of the 44 four-edge contracts, 18 consist of two edges at each of two
  degree-6 vertices.

## 7. What this suggests for Stage 3

In order of how promising they look.

1. **L002: the Birkhoff diamond by hand.** Generate its 45-line certificate
   automatically, print it in readable form, and check it. The diamond's
   symmetry should shorten it further. This gives coverage 1 / 633
   and, more usefully, a working pipeline from certificate to written proof.
2. **Arguments that settle many colourings at once.** The certificate count is
   the thing to beat. Candidates: use the symmetry of a configuration; group
   colourings by their restriction to part of the ring; look for "block" lemmas
   where one chain pattern disposes of a whole family.
3. **The degree-lowering observation.** If something like it could be proved,
   it would be a genuinely structural statement. It would not shorten the RSST
   list (which already sits on the upper edge), but it might let a proof for
   one member of a shape carry over to others. First step: settle the 6 open
   cases with a 4-edge contract search.
4. **Smaller rings.** The largest lever by far, and the hardest: it needs a
   different unavoidable set, so it belongs with the discharging half. I do not
   know of a published unavoidable set of reducible configurations with maximum
   ring size below 14; this should be checked in the literature before any work
   starts.
   *Checked 2026-12-07: none is known, every such set must reach ring size 12,
   and ring size 12 is still far too costly. See `notes/literature-ring-size.md`.*

## Tools added in this stage

- `src/free_completion.py`: builds the free completion of any configuration
  from its interior and degrees. Tested by rebuilding all 633 originals.
- `src/contract_search.py`: finds a contract of up to 4 edges meeting RSST's
  side conditions.
- `appears_in` and canonical forms in `src/stage2_features.py`. The containment
  test was checked on 77 constructed sub-configurations, all found.
