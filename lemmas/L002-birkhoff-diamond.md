# L002 — The Birkhoff diamond is D-reducible, by hand

**Status:** checked (complete written certificate, verified by computer; not formalized)

**What is new here.** Nothing mathematically: this is Birkhoff's theorem of 1913.
What this file adds is a complete proof of the Kempe-chain part that a person can
check line by line: 16 lines showing colourings extend, and 22 lines of chain
swaps. It is also the template for every later certificate lemma, so the rules
for reading a certificate are proved here once.

## The configuration

RSST configuration 1. Four vertices u₁, u₂, u₃, u₄, each of degree 5. The edges
among them are u₁u₂, u₂u₃, u₃u₄, u₄u₁ and u₁u₃: two triangles sharing the edge u₁u₃.

Its free completion adds a ring of six vertices v₁, …, v₆ (in order around the
outside), joined as follows.

| Ring vertex | Neighbours in the configuration |
|---|---|
| v₁ | u₁, u₄ |
| v₂ | u₁, u₂ |
| v₃ | u₂ |
| v₄ | u₂, u₃ |
| v₅ | u₃, u₄ |
| v₆ | u₄ |

The ring edges are e₁ = v₁v₂, e₂ = v₂v₃, …, e₆ = v₆v₁.

## Statement

**L002.** Let 𝒞 be the set of 4-colourings of the ring that extend to a
4-colouring of the free completion. Then the only consistent set of ring
colourings disjoint from 𝒞 is the empty set. In RSST's terms, C′(K) = ∅: the
Birkhoff diamond is D-reducible.

"Consistent" is meant in the vertex-colouring form of lemma L001: a set B of ring
colourings, closed under renaming the colours, such that for every κ ∈ B and
every split of the four colours into two pairs there is a non-crossing perfect
matching m of the change edges of κ with the whole orbit O(κ, split, m) inside B.

**Consequence, using RSST.** By their theorem (3.1) and the argument of (3.7), a
D-reducible configuration cannot appear in a minimal counterexample to the Four
Colour Theorem. That step is theirs and is not re-proved here.

## Notation

- Colours are 1, 2, 3, 4. A ring colouring is written as a word of six digits,
  the colours of v₁, …, v₆. So 121314 means v₁ = 1, v₂ = 2, v₃ = 1, v₄ = 3,
  v₅ = 1, v₆ = 4.
- Colourings are taken up to renaming colours. Each class is written in
  *standard form*: reading left to right, the first colour is 1 and each new
  colour is the smallest one not used yet. There are exactly 31 standard words
  for a ring of six. (The 6-cycle has 3⁶ + 3 = 732 proper 4-colourings. One class,
  121212, has 12 members; the other 30 have 24 each.)
- A *split* is a division of the colours into two pairs, such as {1,4} | {2,3}.
- For a colouring and a split, a *change edge* is a ring edge whose two ends have
  colours in different pairs. Removing the change edges cuts the ring into *arcs*.
- A *pattern* is a way of joining the change edges in pairs by chords across the
  disc that do not cross. With 2 change edges there is 1 pattern, with 4 there
  are 2, and with 6 there are 5.
- The chords of a pattern cut the disc into regions. A *block* is the set of ring
  vertices on the boundary of one region. Two ring vertices are in the same block
  exactly when no chord separates them.
- A *swap* at a set U of ring vertices exchanges, at each vertex of U, its colour
  with the other colour of the same pair. A swap is *allowed* for a pattern when
  U is a union of blocks.

## The three rules, and why they are sound

Let C′ be the largest consistent set disjoint from 𝒞. Call a ring colouring
**good** if it is not in C′. We must show every colouring is good.

**Rule E (extension).** If a colouring extends to the free completion, it is good.

*Why.* It is in 𝒞, and C′ is disjoint from 𝒞.

**Rule K (Kempe step).** Let κ be a colouring and fix a split with at least one
change edge. Suppose that for *every* pattern m there is an allowed swap that
turns κ into a good colouring. Then κ is good.

*Why.* Suppose κ ∈ C′. By consistency there is a pattern m whose whole orbit lies
in C′. The orbit consists of κ and everything obtained from κ by allowed swaps
for m. But one of those is good, that is, not in C′. Contradiction.

**Rule S (symmetry).** Let σ be a symmetry of the free completion that maps the
ring to itself. If κ is good, so is σ(κ), the colouring that puts the colour of
each v on σ(v).

*Why.* σ maps colourings that extend to colourings that extend, so σ(𝒞) = 𝒞. On
the ring, σ is a rotation or a reflection. So it maps change edges to change
edges, non-crossing patterns to non-crossing patterns and blocks to blocks, and
hence orbits to orbits. Therefore σ(C′) is again a consistent set disjoint from
𝒞, and σ(C′) ⊆ C′ because C′ is the largest one. The same holds for σ⁻¹. So if
σ(κ) were in C′, then κ would be in σ⁻¹(C′) ⊆ C′.

Renaming colours needs no rule: C′ is closed under renaming (L001, final remark),
which is why standard words suffice.

## How to check one Kempe step

Take step K3 below: κ = 121314 with the split {1,4} | {2,3}.

1. *Change edges.* v₁, v₃, v₅, v₆ have colours in {1,4}; v₂, v₄ have colours in
   {2,3}. So the change edges are e₁, e₂, e₃, e₄, and the arcs are {v₂}, {v₃},
   {v₄} and {v₅, v₆, v₁}.
2. *Patterns.* Four change edges give two patterns: {e₁–e₂, e₃–e₄} and
   {e₁–e₄, e₂–e₃}. Both are listed.
3. *First pattern.* The chord e₁–e₂ cuts off v₂ alone, so {v₂} is a block.
   Swapping there turns 2 into 3 and gives 131314, which is 121213 in standard
   form. That was shown good in step K2.
4. *Second pattern.* The chord e₂–e₃ cuts off v₃ alone, so {v₃} is a block.
   Swapping there turns 1 into 4 and gives 124314, which is 123413 in standard
   form. That is line E14.

Every pattern leads to a good colouring, so 121314 is good by Rule K.

## Symmetries used

<!-- BEGIN SYMMETRIES -->
- σ1: v1→v4, v2→v5, v3→v6, v4→v1, v5→v2, v6→v3, u1→u3, u2→u4, u3→u1, u4→u2
- σ2: v1→v2, v2→v1, v3→v6, v4→v5, v5→v4, v6→v3, u2→u4, u4→u2
- σ3: v1→v5, v2→v4, v4→v2, v5→v1, u1→u3, u3→u1
<!-- END SYMMETRIES -->

Each is a symmetry of the free completion, as one can check against the table of
neighbours above.

## Proof

### Part 1: sixteen colourings extend (Rule E)

Each line gives a ring colouring and colours for u₁, …, u₄. To check a line,
confirm that the five edges among the uᵢ and the ten edges between ring and
configuration all join different colours.

<!-- BEGIN E-TABLE -->
| Label | Ring v1…v6 | Configuration |
|---|---|---|
| E1 | 121232 | u1=3, u2=4, u3=1, u4=4 |
| E2 | 121234 | u1=3, u2=4, u3=1, u4=2 |
| E3 | 121312 | u1=3, u2=4, u3=2, u4=4 |
| E4 | 121313 | u1=3, u2=4, u3=2, u4=4 |
| E5 | 121323 | u1=3, u2=4, u3=1, u4=4 |
| E6 | 121343 | u1=3, u2=4, u3=1, u4=2 |
| E7 | 123132 | u1=3, u2=4, u3=2, u4=4 |
| E8 | 123213 | u1=3, u2=1, u3=4, u4=2 |
| E9 | 123214 | u1=3, u2=1, u3=4, u4=2 |
| E10 | 123232 | u1=3, u2=4, u3=1, u4=4 |
| E11 | 123234 | u1=3, u2=1, u3=4, u4=2 |
| E12 | 123243 | u1=3, u2=4, u3=1, u4=2 |
| E13 | 123412 | u1=3, u2=1, u3=2, u4=4 |
| E14 | 123413 | u1=3, u2=1, u3=2, u4=4 |
| E15 | 123414 | u1=4, u2=1, u3=2, u4=3 |
| E16 | 123432 | u1=3, u2=1, u3=2, u4=4 |
<!-- END E-TABLE -->

### Part 2: the other fifteen are good (Rules K and S)

Each step names a colouring and a split, and has one line per pattern. In each
line, "Swap at" is a union of blocks for that pattern, "Result" is the colouring
after the swap in standard form, and "Known from" says where the result was shown
good. A label such as K4·σ2 means "the image under σ2 of the colouring of step K4".

<!-- BEGIN K-STEPS -->
**K1. 121212**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e4, e5–e6 | v2 | 121313 | E4 |
| e1–e2, e3–e6, e4–e5 | v2 | 121313 | E4 |
| e1–e4, e2–e3, e5–e6 | v3, v6 | 123214 | E9 |
| e1–e6, e2–e3, e4–e5 | v1 | 123232 | E10 |
| e1–e6, e2–e5, e3–e4 | v1 | 123232 | E10 |

**K2. 121213**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e4, e5–e6 | v2 | 121312 | E3 |
| e1–e2, e3–e6, e4–e5 | v2 | 121312 | E3 |
| e1–e4, e2–e3, e5–e6 | v3 | 123214 | E9 |
| e1–e6, e2–e3, e4–e5 | v1 | 123234 | E11 |
| e1–e6, e2–e5, e3–e4 | v1 | 123234 | E11 |

By symmetry σ1: **123212** is good.

**K3. 121314**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e4 | v2 | 121213 | K2 |
| e1–e4, e2–e3 | v3 | 123413 | E14 |

By symmetry σ1: **123242** is good.

**K4. 121324**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e3–e4, e5–e6 | v4 | 121323 | E5 |
| e3–e6, e4–e5 | v5 | 121314 | K3 |

By symmetry σ1: **123424** is good.
By symmetry σ2: **123142** is good.
By symmetry σ3: **123134** is good.

**K5. 121342**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e4–e6 | v2 | 121324 | K4 |
| e1–e6, e2–e4 | v1 | 123142 | K4·σ2 |

By symmetry σ1: **123434** is good.

**K6. 123124**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e4–e6 | v2 | 123142 | K4·σ2 |
| e1–e6, e2–e4 | v1 | 121324 | K4 |

**K7. 123123**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e5–e6 | v3 | 123124 | K6 |
| e2–e6, e3–e5 | v1, v2 | 123213 | E8 |

**K8. 123143**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e4–e6 | v3 | 123134 | K4·σ3 |
| e2–e6, e3–e4 | v4 | 123243 | E12 |

By symmetry σ2: **123423** is good.
<!-- END K-STEPS -->

### Part 3: nothing is left

The sixteen colourings of Part 1, the eight of the K-steps, and their seven
images under symmetries are 31 different standard words. So every ring colouring
is good, C′ is empty, and the Birkhoff diamond is D-reducible. ∎

## Covers

RSST configuration number: 1.

## Check

How to run it: `python -m src.lemma_certificates check`

The certificate is stored in `certificates/L002-config-001.json`. The check
confirms that it is for configuration 1 of `unavoidable.conf`; that
`certificate.verify` accepts it (this re-derives every change edge, every
pattern, every block, every swap and every symmetry from scratch, and shares no
code with the generator beyond putting words in standard form); that the tables
printed above are exactly the certificate; and that the main checker of Stage 1
also finds the configuration D-reducible.

Result: passed, 2026-12-07.
