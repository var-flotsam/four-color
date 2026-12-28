# L001 — Consistency in vertex language

**Status:** checked (proof written; confirmed by computer for ring sizes 6 to 12; not formalized)

**Role.** This is an infrastructure lemma. It covers no configurations by itself.
It shows that the Kempe-chain computation in `src/reducibility.py`, which uses
vertex 4-colourings of the ring, computes exactly the set C′(K) that Robertson,
Sanders, Seymour and Thomas (RSST) define with edge 3-colourings and signed
matchings. Every later lemma about reducibility can then be stated and checked in
vertex language.

Source for RSST's definitions: *The Four-Colour Theorem*, J. Combin. Theory Ser. B
70 (1997), section 3, p. 7, and p. 9 for C′(K) (pages of the authors' copy:
`https://thomas.math.gatech.edu/PAP/fc.pdf`).

## Setting

- **Ring.** R is a cycle with vertices v₀, …, v_{r−1} and edges eᵢ = vᵢvᵢ₊₁
  (indices mod r).
- **Colours.** The four colours are the elements of the group V = ℤ₂ × ℤ₂ =
  {0, a, b, c}, where c = a + b. Every element is its own negative, and the three
  nonzero elements add up to 0.
- **Vertex colouring.** A map φ : V(R) → V with φ(u) ≠ φ(v) on every edge uv.
- **Edge-colouring.** Any map κ : E(R) → {a, b, c}. (RSST call the three colours
  −1, 0, 1.)
- **Tait map.** τ(φ)(uv) = φ(u) + φ(v). This is nonzero because φ is proper, so
  τ(φ) is an edge-colouring.
- **Renaming.** A permutation σ of the four colours.

**RSST's definitions (p. 7), restated.**

- A *signed matching* M is a set of pairs {e, f} of ring edges, each pair carrying
  a sign μ = ±1, such that the pairs are disjoint and no two pairs cross. (RSST
  phrase "do not cross" as: e and f lie in the same component of R with e′ and f′
  deleted.) E(M) is the set of edges that occur in a pair.
- For a colour θ, an edge-colouring κ *θ-fits* M if
  (i) E(M) = {e : κ(e) ≠ θ}, and
  (ii) for each pair ({e, f}, μ): κ(e) = κ(f) if and only if μ = +1.
- A set 𝒞 of edge-colourings is *consistent* if for every κ ∈ 𝒞 and every colour θ
  there is a signed matching M such that κ θ-fits M and 𝒞 contains every
  edge-colouring that θ-fits M.

**Our definitions.** Fix a vertex colouring φ and a nonzero colour θ.

- The *split* for θ: the two cosets {0, θ} and V ∖ {0, θ}. Each is a pair of colours.
- A *change edge* of φ is an edge whose ends lie in different pairs. Equivalently,
  τ(φ)(e) ≠ θ. Going once around the cycle we return to the pair we started in, so
  the number of change edges is even, say 2k.
- If k ≥ 1, deleting the change edges leaves 2k paths, the *arcs*. All vertices of
  an arc lie in one pair, and the pairs alternate from arc to arc.
- Let m be a perfect matching of the change edges with no two pairs crossing. Draw
  R as a circle bounding a disc and each pair of m as a chord. The chords are
  disjoint and cut the disc into k + 1 regions. A *block* is the set of arcs on the
  boundary of one region.
- The *orbit* O(φ, θ, m) is the set of all colourings φ + θ·1_U + t, where U is the
  set of vertices in a union of blocks, 1_U is its indicator function, and t ∈ V is
  a constant. In words: on any collection of blocks, swap the two colours of the
  pair. If k = 0, there are no change edges and the orbit is {φ + t}.

These orbits are what the code enumerates. A block is the trace on the ring of one
Kempe chain. That picture is motivation only; the lemma is pure combinatorics on
the cycle.

## Statement

**Fact 1 (Tait on a cycle).** τ(φ) = τ(φ′) if and only if φ′ = φ + t for a constant
t. An edge-colouring κ equals τ(φ) for some vertex colouring φ if and only if
Σₑ κ(e) = 0 in V. This holds if and only if the numbers of edges coloured a, b and
c all have the same parity as r. (Such κ are called *balanced* in the authors' notes
on their program, `data/rsst/reduce.tex`, section 3; the word is not in the paper.)

**Lemma L001.** Let φ be a vertex colouring of R, κ = τ(φ), and θ a nonzero colour.

1. For every non-crossing perfect matching m of the change edges of φ, there is
   exactly one choice of signs that makes m into a signed matching M which κ θ-fits.
2. For that M, the set of edge-colourings that θ-fit M is exactly τ(O(φ, θ, m)).
3. Every signed matching that κ θ-fits arises as in part 1.

**Corollary.** A set 𝒞 of edge-colourings is consistent in RSST's sense if and only
if 𝒞 = τ(B) for a set B of vertex colourings, closed under adding constants, with
this property: for every φ ∈ B and every nonzero θ there is a matching m such that
O(φ, θ, m) ⊆ B. So the maximal consistent subset of 𝒞* − 𝒞(K) is the image under τ
of the largest set B of non-extendable vertex colourings with that property. That
set B is what `maximal_consistent` computes.

## Proof

**Fact 1.** If τ(φ) = τ(φ′), then δ = φ + φ′ satisfies δ(u) + δ(v) = 0 on every
edge, so δ is constant. Given κ, set φ(v₀) = 0 and φ(vᵢ₊₁) = φ(vᵢ) + κ(eᵢ). This is
consistent around the cycle exactly when Σ κ(e) = 0, and φ is proper because κ is
never 0. Finally, if n_a, n_b, n_c count the edges of each colour, then
Σ κ(e) = n_a·a + n_b·b + n_c·(a + b) = (n_a + n_c)·a + (n_b + n_c)·b. This is 0
exactly when n_a ≡ n_c ≡ n_b (mod 2), and then r = n_a + n_b + n_c ≡ n_a (mod 2). ∎

**Parts 1 and 3.** Suppose κ θ-fits a signed matching M. Condition (i) says that
E(M) is the set of edges with κ(e) ≠ θ, which is the set of change edges. So the
pairs of M form a non-crossing perfect matching m of the change edges. Condition
(ii) then determines every sign: μ = +1 exactly when κ(e) = κ(f). Conversely, for
any non-crossing perfect matching m of the change edges, these signs give a signed
matching that κ θ-fits. ∎

**Part 2.** Let M be as in part 1. The two colours other than θ form the coset
V ∖ {0, θ}, so they differ by θ. Hence for a pair {e, f} of M and any colouring λ
satisfying (i),

> λ(e) + λ(f) is 0 or θ, and it is 0 exactly when λ(e) = λ(f). (∗)

*Step 1: a colouring that fits M comes from a vertex colouring.* Let κ′ θ-fit M.
By (i), κ′ and κ have the same θ-coloured edges. By (ii) and (∗),
κ′(e) + κ′(f) = κ(e) + κ(f) for every pair. Summing over all edges gives
Σ κ′ = Σ κ = 0. By Fact 1, κ′ = τ(φ′) for some φ′.

*Step 2: the difference is constant on arcs.* Let δ = φ + φ′. On an edge uv that
is not a change edge, κ = κ′ = θ, so δ(u) + δ(v) = 0. On a change edge, κ and κ′
are both in the coset V ∖ {0, θ}, so δ(u) + δ(v) is 0 or θ. Replacing φ′ by
φ′ + δ(v₀), which does not change τ(φ′), we get δ(v₀) = 0. Then δ takes values in
{0, θ} and is constant on each arc. Write δ(A) for its value on arc A. For a change
edge e between arcs A and A′, put

> χ(e) = κ(e) + κ′(e) = δ(A) + δ(A′).

*Step 3: fitting M means χ agrees on each pair.* Given (i), κ′ satisfies (ii) if
and only if κ′(e) + κ′(f) = κ(e) + κ(f) for every pair, by (∗). That is the same
as χ(e) = χ(f) for every pair.

*Step 4: χ agrees on each pair if and only if δ is constant on each block.*
Take a chord with ends e and f. Going around the circle, name the arcs next to
them so that the order is A₁, e, A₂, …, A₃, f, A₄, …. The region on one side of
the chord has A₂ and A₃ on its boundary, and the region on the other side has A₄
and A₁. So A₂ and A₃ are in one block, and A₄ and A₁ are in one block.

(⇐) If δ is constant on blocks, then δ(A₂) = δ(A₃) and δ(A₁) = δ(A₄). So
χ(e) = δ(A₁) + δ(A₂) = δ(A₄) + δ(A₃) = χ(f).

(⇒) Induction on k. If k = 1, there is one chord and two arcs, each a block by
itself, so there is nothing to prove. Let k > 1. Because the chords do not cross,
some chord has ends e, f that are consecutive change edges: take a chord with the
fewest change edges on one of its sides; any chord starting on that side would have
to end there too and would have fewer. For this chord, A₂ = A₃ is the single arc
between e and f, and it is a block by itself. The arcs A₁ and A₄ are in one block.
From χ(e) = χ(f) we get δ(A₁) + δ(A₂) = δ(A₂) + δ(A₄), so δ(A₁) = δ(A₄). Now
remove the chord and merge A₁, A₂, A₄ into one arc with value δ(A₁). The result is
a picture with k − 1 chords. Its blocks are the old blocks, except that {A₂} is
gone and A₁, A₄ have become one arc. The values χ at the remaining change edges
are unchanged. By induction δ is constant on the blocks of the smaller picture,
and so on the blocks of the original one.

*Step 5: conclusion.* By steps 1 to 4, if κ′ θ-fits M then κ′ = τ(φ′) with
φ′ = φ + θ·1_U + t, where U is a union of blocks. So κ′ ∈ τ(O(φ, θ, m)).
Conversely, let φ′ = φ + θ·1_U + t with U a union of blocks. Then φ′ is proper:
inside an arc we added a constant, and across a change edge the two ends are still
in different pairs. Its change edges are those of φ, so τ(φ′) satisfies (i). And
δ = θ·1_U is constant on blocks, so by step 4 (⇐) and step 3, τ(φ′) satisfies (ii).
If k = 0, M is empty, the only colouring that fits it is the all-θ colouring κ
itself, and the orbit is {φ + t}. ∎

**Corollary.** Let 𝒞 be consistent and κ ∈ 𝒞. For each θ, κ θ-fits some signed
matching, so the number of edges with colour ≠ θ is even. So r − n_θ is even for
all three θ, κ is balanced, and κ = τ(φ) by Fact 1. So 𝒞 = τ(B) with
B = τ⁻¹(𝒞), which is closed under adding constants. By the lemma, "there is a
signed matching M that κ θ-fits, with every colouring fitting M in 𝒞" says the same
as "there is m with O(φ, θ, m) ⊆ B". The converse direction is the same argument
read backwards. ∎

## Remark: working up to renaming of colours

The code stores one colouring per class under the 24 renamings of the colours.
This is legitimate for the following reason. Every permutation σ of V has the form
σ(x) = L(x) + t, where L is an automorphism of the group V (it permutes a, b, c)
and t is a constant. Then τ(σ∘φ) = L∘τ(φ), and σ maps the orbit O(φ, θ, m) onto
O(σ∘φ, L(θ), m). So renaming carries orbits to orbits. The set of non-extendable
colourings is closed under renaming, and the largest set with the corollary's
property inside it is unique. Hence that largest set is also closed under renaming,
and the computation can be done on classes.

## What this lemma does not do

It does not prove that the ring colourings which extend to the *outside* of a
configuration form a consistent set. That is RSST's theorem (3.1), the Kempe-chain
argument, and we rely on their proof. L001 only shows that our program computes
the object their theorem is about.

## Covers

No configurations (infrastructure).

## Check

How to run it: `python -m src.check_lemma_L001` (about 90 seconds).

`src/check_lemma_L001.py` implements RSST's definition literally: all 3^r
edge-colourings, all signed matchings, no symmetry reduction and no use of vertex
colourings. It confirms two things.

1. For each ring size 6 to 12, the family of sets {colourings fitting M}, taken up
   to renaming, equals the family of orbits used by `src/reducibility.py`.
2. For all 302 RSST configurations with ring size at most 12, the maximal
   consistent set from the literal definition is the same set as ours (131 of
   these are nonempty).

Result: passed, 2026-12-07. Ring sizes 13 and 14 (331 configurations) are too
large for the literal version as written. For those, the proof above applies, and
our counts |C′(K)| agree with the published ones.
