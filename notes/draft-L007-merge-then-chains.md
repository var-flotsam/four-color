# Draft L007: a merge (or a contract), then a finite list of Kempe steps

**Draft, not adopted: nothing here is counted as coverage. All proofs were reviewed; some remarks and
records were changed after the reviews, and these changes are listed below.**

*First round of reviews (the first version).* Two reviewers, separately from each other and from the
writing, read Lemmas 1 to 7 and Theorems 1 to 4 line by line, trying to refute them, and tested
statements with their own programs. They found no gap in a proof. (Theorem 2 then had one swap for each
pattern.) A third checked the certificates and `notes/merge-chains-proofs.md` in their form at that time.
This round covers: Setting; The outside is drawn around a hole; Splits, chains, patterns and swaps; The merge form
except its last paragraph; The contract form; in the worked example the merge and the extensions.

*Second round (the short steps).* One reviewer read the parts that were new, trying to refute them: the section Short
steps (Lemmas 8 to 11), Rule K, Theorem 2 and the remarks after it, the Kempe step of the worked example. These
were also tested with separate programs. The reviewer found no gap in a proof. Another reviewer checked the certificates, the table and
`notes/merge-chains-proofs.md` with a separate checker written from this text, and found no wrong certificate or number in them.

**Changed after the second round, not reviewed again:**

- this heading, and the sentence on the word *matching* in the definition of a pattern;
- in Derivations the paragraph "Why only earlier entries may be used" (the reason why D may not be the
  set of all change edges was wrong);
- in the worked example the sentence that says four members are the least possible;
- the last paragraph of The merge form, "What a reader has to check" (rewritten before the second round, but not
  named as new there; unchanged since);
- in the section on what is known and new the entry on the format and the paragraph of numbers; the section Check;
- `src/test_merge_chain_lemmas.py` (item 3 counts no case twice; the sentence of numbers) and its stored output;
- outside this file: in `notes/merge-chains-proofs.md` the rule for lists of cases and the layout of the
  evidence for merges; `src/check_merge_chains.py` now also compares the rows of the lemmas with
  `results/merge_chains.csv`; `src/import_merge_chains.py` now keeps the certificates named in
  `results/merge_chains_choices.csv`; `src/write_merge_chains.py`; `src/test_merge_chains.py`. The certificates were the same then.

**Added or changed later on 2026-12-24, not reviewed:** the certificates of ring size 14 and the shorter ones of
ring sizes 10 to 13; the paragraph of numbers and the passage on the search with more contracts; the remarks
after Lemma 11 on k = 7, on prime k and on the number of least families; the entry on Keller and Perles; the tests
of these things and the longer range k ≤ 7 of the older ones; the section Check. The reviews saw only the certificates
of ring sizes 6 to 13 as they were before. Lemmas, theorems and their proofs are unchanged.
Also the definition of a minimal counterexample in the Setting: it was the property that every loopless planar
graph with fewer vertices and no more edges has a 4-colouring. That is a consequence of RSST's definition (p. 3 of
the authors' copy of the paper) and weaker than it, so that (2.1) could not be quoted for it. The proofs use only this consequence and (2.1).

The defects found in the first round were in remarks, wording and records too; their mending was not
reviewed as such. The programs of the reviews are not in the repository; tests of the same kind are in
`src/test_merge_chain_lemmas.py`.

*Limits of the reviews:* the statements quoted from RSST were taken as L004 and
`src/reducibility.py` quote them, without looking at the paper again; Lemma C of L004 was
read, not reviewed afresh; Lemma 2 and the planarity of H′ in Lemma 5 were checked by reading
only; the second round read Lemmas 1 to 7 and Theorems 1, 3 and 4 only as far as the short steps
use them; the literature was not searched.

**What this is.** A way to write a reducibility proof as a short list. Delete the
configuration K from a minimal counterexample and look at the 4-colourings of
what is left. The colourings they show on the ring form a set S. A merge of ring
vertices (or a contract) says that S contains a colouring of a special kind.
A finite list of extensions and Kempe steps says that S contains none of that
kind. Only the special colourings have to be dealt with, not all of them.

**What it rests on.** Two statements of Robertson, Sanders, Seymour and Thomas
(RSST, *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997)), in the form
in which L004 quotes them: (2.1), a minimal counterexample is an internally
6-connected triangulation, and (3.3), a configuration that appears has a
projection. For the merge form also Lemma C of L004, when the safety of a merge is
shown with it. Everything else is proved here. In particular RSST's theorem (3.1),
on which L002 and L003 rest, is not cited but proved, in the form needed.

**What is known and what is new** is said at the end.

## Setting

**Graphs.** Graphs may have parallel edges and loops unless something else is
said. A *4-colouring* gives the two ends of every edge different colours, so a
graph with a loop has none. Colours are a, b, c, d.

**The counterexample.** T is a minimal counterexample: a plane graph without loops
that has no 4-colouring and has the fewest vertices plus edges among these. So every
loopless planar graph with fewer vertices and no more edges has a 4-colouring. By RSST's (2.1), T is a triangulation and is *internally
6-connected*: it has no *short circuit*, that is, no circuit with at most 5 edges
such that each of its two sides (open discs) contains a vertex of T, and at least
two vertices if the circuit has 5 edges. As shown in L004 (start of Lemma C), T
has no loops and no parallel edges.

**The configuration.** K is a configuration, S₀ its free completion, drawn in a
closed disc Δ. The boundary of Δ is the *ring*, a circuit with vertices 1, …, r in
this order and *ring edges* e₁, …, e_r, where eᵢ joins i and i+1 (indices are taken
mod r, so e_r joins r and 1). All vertices of S₀ not on the ring are the vertices of K, and
every region of S₀ inside Δ is a triangle. We assume two more things about K:
r ≥ 6, and no edge of S₀ other than the ring edges joins two ring vertices. Both hold for
all 633 configurations of the list (checked from the data file by
`src/test_merge_chain_lemmas.py`); of the first only r ≥ 4 is used. (L004 writes the
positions as 0, …, r−1; here they are 1, …, r.)

**K appears in T.** By RSST's (3.3) there is then a *projection* φ: it sends
vertices, edges and finite regions of S₀ to vertices, edges and regions of T, is the
identity on K, and

- two different vertices have the same image only if both are ring vertices, two
  different edges only if both are ring edges, two different regions never;
- incident objects have incident images.

Also, "appears" includes that every vertex of K has the same number of edges in S₀
and in T.

**The outside.** H is T with the vertices of K, and all edges at them, deleted. Put
ℓ(i) = φ(i) for the ring positions i = 1, …, r.

**Fact F.**
1. If y is a ring vertex, φ(y) is not in K.
2. Every edge of S₀ that is not a ring edge has an end in K, and so has its image.
3. φ(eᵢ) is an edge of H, and it joins ℓ(i) and ℓ(i+1), which are different.
4. At a vertex x of K, φ sends the edges of S₀ at x one-to-one onto the edges of T
   at x, and the regions of S₀ at x one-to-one onto the regions of T at x. The
   neighbours of x in S₀ have different images, and these are all the neighbours of x
   in T.

*Proof.* (1) If φ(y) = x were in K, then φ(y) = φ(x) with x ≠ y, and x is not a ring
vertex. This is excluded. (2) The first half is part of the setting; the end in K is
fixed by φ. (4) No edge at x is a ring edge, so different edges at x have different
images; these are edges at x in T, and there are equally many in S₀ and T.
Regions: the same argument, since at x there are as many regions as edges. T has no
parallel edges, so different edges at x lead to different neighbours. (3) The ring
edge eᵢ lies on a triangle with third vertex x. If x were on the ring, two edges
between ring vertices would join it to i and i+1; they would be ring edges, and the
ring would be a triangle. So x is in K, and ℓ(i) ≠ ℓ(i+1) by (4). The image of eᵢ is
incident with both, so these are its ends, and by (1) neither is in K. ∎

**Repetitions are allowed.** ℓ need not be one-to-one. The walk
ℓ(1), ℓ(2), …, ℓ(r), ℓ(1) in H may pass a vertex several times, and it may use one
edge of H twice: φ(eᵢ) = φ(eⱼ) with i ≠ j is possible. For this reason everything
below is said about *positions* 1, …, r and about the r different ring edges
e₁, …, e_r, never about "the vertices of the ring in T".

**Ring colourings.** A *ring colouring* is a map κ from the positions to the colours
with κ(i) ≠ κ(i+1) for all i (mod r). It is written as a word, κ(1)κ(2)…κ(r).

- Ext is the set of ring colourings that *extend*: some 4-colouring of S₀ has the
  colours κ on the ring.
- S is the set of ring colourings *shown by H*: κ is in S if some 4-colouring f of H
  has f(ℓ(i)) = κ(i) for all i. For every 4-colouring f of H the map i ↦ f(ℓ(i))
  is a ring colouring, by Fact F(3).

Both sets are closed under renaming the colours (permuting a, b, c, d). So
colourings may be written in *standard form*: the letters a, b, c, d appear for the
first time in this order. A statement "κ is not in S" for a word in standard form
holds for all its renamings.

**Lemma 1.** S and Ext have no common element.

*Proof.* Suppose f is a 4-colouring of H and g one of S₀, and f(ℓ(i)) = g(i) for all
i. Colour T by f on H and by g on K. An edge of T with both ends outside K is an edge
of H, and f is proper. An edge of T at a vertex x of K is φ(xy) for an edge xy of S₀,
by Fact F(4). If y is in K, its ends have the colours g(x) ≠ g(y). If y is a ring
vertex, its ends are x and ℓ(y), with colours g(x) and f(ℓ(y)) = g(y) ≠ g(x). So T has
a 4-colouring, a contradiction. ∎

## The outside is drawn around a hole

**Lemma 2.** Add to H new vertices z₁, …, z_r and h and the edges zᵢℓ(i), zᵢzᵢ₊₁ and
hzᵢ for all i. The graph H⁺ obtained is planar. More exactly, it has a plane
drawing in which z₁, …, z_r lie in this order on a closed curve Γ made of the edges
zᵢzᵢ₊₁, and one of the two sides of Γ contains nothing but h and its edges.

*Proof.* We build a continuous map φ̂ from the closed disc Δ to the sphere on
which T is drawn, cell by cell.

- On vertices φ̂ = φ.
- Each edge of S₀ is mapped homeomorphically onto its image edge, ends to ends.
- Let t be a finite region of S₀. It is a triangle, and at most one of its three edges
  is a ring edge (proof of Fact F(3)). So its edges have three different images. These
  are incident with the region φ(t), which is a triangle, so they are its three
  edges. T has no loops or parallel edges, so the closed region φ(t) is a closed
  disc with this triangle as its boundary. The map already defined on the boundary
  of t is a homeomorphism onto the boundary of φ(t). Extend it to a homeomorphism of
  the closed discs (two closed discs are cones over their boundary circles; take
  the cone of the map).

The interior of Δ is the disjoint union of the vertices of K, the open edges that
are not ring edges, and the open finite regions. Different ones among these have
different images under φ, and different vertices, open edges and open regions of T
are disjoint. So φ̂ is one-to-one on the interior of Δ. The images are vertices of
K, open edges with an end in K (Fact F(2)), and open regions of T. None of them
meets the drawing of H.

Now draw in Δ, which we take to be a round disc, a slightly smaller circle Γ₀ with the
same centre, points z₁, …, z_r on it in the order of the ring, short disjoint arcs
from zᵢ to the ring vertex i, the point h at the centre, and the radii from h to the
zᵢ. The image of this picture under φ̂, together with the drawing of H, is a drawing
of H⁺. Its new edges do not cross: φ̂ is one-to-one on the interior of Δ. They
meet H only in the ends ℓ(i) of the edges zᵢℓ(i): the interior is mapped off H.
The image of the inside of Γ₀ contains nothing but h and its edges. ∎

This is the property "(H, ℓ) is disc-planar" of L004, which L004 derives from
RSST's (3.4) and (2.1); (3.4) is not used here. The property allows equal vertices
ℓ(i) = ℓ(j): then two new edges end at the same vertex of H.

## Splits, chains, patterns and swaps

A *split* divides the four colours into two pairs, {p, p′} | {q, q′}. There are
three. Fix a split and a ring colouring κ.

- The *type* of a position i is the pair that contains κ(i).
- A *change edge* is a ring edge eᵢ for which i and i+1 have different types. Going
  once around the ring one returns to the type one started with, so their number is
  even, say 2k.
- If k ≥ 1, the change edges cut the ring into 2k stretches of consecutive
  positions, the *arcs*. All positions in an arc have the same type, and the
  types alternate from arc to arc.
- A *pattern* is a division m of the 2k change edges into k pairs that do not cross:
  there are no two pairs {e, f}, {e′, f′} in m with e, e′, f, f′ in this order around
  the ring. The number of patterns is 1, 2, 5, 14 for k = 1, 2, 3, 4. (The checker
  says *matching* for pattern.)
- A pair {e, f} *separates* two positions if they lie in different pieces of the
  ring after e and f are removed. Two positions are in the same *block* of m if no
  pair of m separates them. (Draw each pair as a chord of a round disc; the chords
  do not meet, and a block consists of the positions around one of the k+1 regions.)
  Each block is a union of arcs. If k = 0, the only pattern is empty and all
  positions form one block.
- Let U be a set of positions. The *swap at U* changes the colour of each position in
  U to the other colour of the same pair, and leaves the other positions alone.
  The swap is *allowed* for m if U is a union of blocks of m. An allowed swap of a
  ring colouring gives a ring colouring: at a change edge the types stay different,
  and any other ring edge has both ends in one block, so both ends are swapped or
  neither is.

Now let f be a 4-colouring of H with f(ℓ(i)) = κ(i) for all i. For the fixed split, an
*f-chain* is a connected component of one of two subgraphs of H: the one induced by
the vertices with colours in {p, p′}, and the one induced by the vertices with
colours in {q, q′}. Every vertex of H lies in exactly one f-chain. Write i ~ j if ℓ(i)
and ℓ(j) lie in the same f-chain. This is an equivalence relation on the positions;
its classes are called *traces*.

Three things hold at once, and they settle the repetitions.

- (T1) If ℓ(i) = ℓ(j), then i ~ j.
- (T2) All positions of a trace have the same type.
- (T3) If eᵢ is not a change edge, then i ~ i+1, because φ(eᵢ) is an edge of H whose
  ends have colours in the same pair. So a trace is a union of arcs (if k ≥ 1).

If φ(eᵢ) = φ(eⱼ) for i ≠ j, then eᵢ and eⱼ are both change edges or neither is. They
remain two different ring edges, they count twice, and a pattern may pair them with
each other or with other change edges.

**Lemma 3 (traces do not cross).** There are no positions i₁ < i₂ < i₃ < i₄ with
i₁ ~ i₃, i₂ ~ i₄ and i₁ ≁ i₂.

*Proof.* Suppose there are. Let A be the f-chain that contains ℓ(i₁) and ℓ(i₃), and B
the one that contains ℓ(i₂) and ℓ(i₄). They are different components, so they have no
vertex in common, even if ℓ takes some value several times. Cut the circle
z₁z₂…z_r into four paths Z₁, Z₂, Z₃, Z₄ such that Zⱼ contains z with index iⱼ. In H⁺
consider the five vertex sets

    {h},  Z₁ ∪ A,  Z₂ ∪ B,  Z₃,  Z₄.

They are disjoint, and each of them is connected: A is connected and joined to Z₁
by the edge from z_{i₁} to ℓ(i₁), and likewise for B and Z₂. Any two of the sets are
joined by an edge of H⁺:

- {h} is joined to each of the others by an edge hzᵢ;
- Z₁ and Z₂, Z₂ and Z₃, Z₃ and Z₄, Z₄ and Z₁ by an edge of the circle;
- Z₁ ∪ A and Z₃ by the edge from ℓ(i₃) in A to z_{i₃};
- Z₂ ∪ B and Z₄ by the edge from ℓ(i₄) in B to z_{i₄}.

Contracting each set to one vertex therefore turns H⁺ (after deleting what is left
over) into the complete graph K₅. Contracting and deleting keep a graph planar, and
K₅ is not planar. This contradicts Lemma 2. ∎

**Lemma 4 (from traces to a pattern).** Let k ≥ 1. Let the 2k arcs be divided into
classes such that arcs in the same class have the same type and classes do not cross
(in the sense of Lemma 3). Then there is a pattern m such that every block of m is a
union of classes.

*Proof.* By induction on k. For k = 1 there are two arcs, of different types, so each is
a class by itself. The only pattern has these two arcs as its blocks.

Let k ≥ 2. *Some arc is a class by itself.* If not all are, choose two different arcs
A, A′ of one class and one of the two stretches between them, such that the number of
arcs in the stretch is as small as possible. The stretch is not empty, because
neighbouring arcs have different types. Let C be an arc in it. Suppose C has a
companion C′ ≠ C in its class. If C is in the class of A, then A and C have a
smaller stretch between them. If not, C′ is not A or A′; it does not lie outside
the stretch, since the two classes would cross; and if it lies inside, C and C′ have a
smaller stretch. All of this is impossible, so C is a class by itself.

Let C be an arc that is a class by itself, e and f the change edges at its two ends,
and C⁻, C⁺ the arcs before and after it. They have the same type, and they are
different because 2k ≥ 4. Remove C and join C⁻ and C⁺ into one arc; there are now 2k−2
arcs with alternating types, and the change edges are the old ones without e and f. Join
the classes D⁻ of C⁻ and D⁺ of C⁺ into one class (if they are not the same class
already). *The new classes do not cross.* Only the class D⁻ ∪ D⁺ has to be looked at.
Suppose arcs X, X′ of a different class separate two arcs P, Q of D⁻ ∪ D⁺ around
the ring. If P and Q were both in D⁻ or both in D⁺, the old classes would cross.
So let P be in D⁻ and Q in D⁺. The arcs C⁻ and C⁺ have become one arc, so X and X′ do
not separate them. Hence X, X′ separate C⁻ from P or C⁺ from Q, and the old classes
cross, a contradiction.

By induction there is a pattern m′ of the 2k−2 change edges whose blocks are unions
of the new classes. Let m be m′ together with the pair {e, f}. No pair crosses {e, f},
because e and f are consecutive change edges. The pair {e, f} separates C from all other
arcs and separates no two other arcs, and no pair of m′ separates positions within C.
So the blocks of m are C and the blocks of m′ (with the joined arc replaced by C⁻ and
C⁺). C is a class; a block of m′ is a union of new classes, and so a union of old ones. ∎

**Definition.** Let M be a set of ring colourings that is closed under renaming the colours.
M is *consistent* if for every κ in M and every split there is a pattern m of the change edges
of κ such that every swap of κ that is allowed for m gives a colouring in M.

**Theorem 1 (S is consistent).** Let κ be in S and let a split be given. Then there is a
pattern m of the change edges of κ such that every swap of κ that is allowed for m gives
a colouring in S.

*Proof.* Let f be a 4-colouring of H that shows κ. If k = 0, the allowed swaps are the
swap at no position, which gives κ, and the swap at all positions, which renames
colours. Let k ≥ 1. By (T2), (T3) and Lemma 3, the traces divide the arcs into classes
as required in Lemma 4. Take the pattern m from that lemma, and let U be a union of
blocks of m. Then U is a union of traces.

Let W be the union of all f-chains that contain ℓ(i) for some i in U. Define f′ by
exchanging the two colours of its pair at every vertex in W and keeping f elsewhere.

- *f′ is a 4-colouring of H.* Take an edge of H. If its ends have colours in the same
  pair, they lie in the same f-chain, so both are changed or neither is. If the
  colours are in different pairs, this stays so.
- *f′ shows the swap of κ at U.* If i is in U, then ℓ(i) is in W and its colour is
  exchanged. If i is not in U, then ℓ(i) is not in W: otherwise i ~ j for some j in
  U, and i would be in U because U is a union of traces.

So the swap of κ at U is in S. ∎

*Remarks.* (1) The last step is where repeated vertices could do harm: if ℓ(i) = ℓ(j),
one cannot change position i without position j. The proof never tries to, since i and j
are in one trace by (T1), hence in one block of m. (2) The traces can be finer than the
blocks of m, and then H allows more swaps than the theorem says. Only the swaps
stated are used. (3) The pattern m depends on f and H, which we do not know. This is why
a Kempe step below has to be prepared for *every* pattern. (4) Lemma 4 is the purely
combinatorial half; the planarity of the drawing is used in Lemma 3 only.

## Short steps

A step that names a swap for each pattern needs 2, 5, 14, 42, 132, 429 lines for k = 2, 3, 4, 5, 6, 7. This
section shows that k lines can do. It is about positions and change edges only; the graph H
enters through Theorem 1 alone. Fix a ring colouring κ and a split with 2k change edges, k ≥ 1.

**End edges.** Let U be a union of arcs. Its *end edges* are the change edges eᵢ for which exactly
one of i and i+1 is in U. Walking once around the ring one enters U as often as one leaves it, so
their number is even. If there are none, U contains no position or all of them. If all
change edges are end edges, U consists of all positions of one type. In these two
cases the swap at U only renames colours.

Conversely, let D be a set of change edges with an even number of members, and let d₁ < d₂ < … < d₂ₛ
be their indices. Along the ring, membership in a set with end edges D changes exactly at the
members of D. So there are exactly two such sets, namely

    U(D) = {d₁+1, …, d₂} ∪ {d₃+1, …, d₄} ∪ … ∪ {d₂ₛ₋₁+1, …, d₂ₛ}

and its complement. The swaps at these two differ by the swap at all positions, which renames
colours. The *swap for D* is the swap at U(D). For a pair D = {eᵢ, eⱼ} with i < j it is the swap at
i+1, …, j. Call D *admissible* if its number of members is even and D is neither empty nor the set
of all change edges. For k = 1 no D is admissible; for k ≥ 2 every pair is.

Say that D *fits* a pattern m if every pair of m has both its edges in D or neither.

**Lemma 8 (when a swap is allowed).** The swap for D is allowed for m if and only if D
fits m. In particular the swap for a pair {e, f} is allowed for m if and only if {e, f} is a
pair of m.

*Proof.* Let D fit m, and let i and j be in one block of m. Walk along the ring from i to j. No pair
of m separates i from j, so the walk uses both edges of each pair of m or neither. As D consists of
whole pairs of m, the walk uses an even number of members of D. So i and j are both in U(D) or both
outside, and U(D) is a union of blocks.

Now let D not fit m: m has a pair {e, f} with e in D and f not in D. Remove e and f from the ring.
Two pieces are left, each with one end of e and one end of f as its last positions (perhaps the same
position). In each piece these two positions lie in one block of m: {e, f} does not separate them,
and any other pair of m has both edges in this piece or both in the other, since it does not cross
{e, f}. If U(D) were a union of blocks, then in each piece the end of e would be in U(D) exactly if
the end of f is. The two ends of f are both in U(D) or both outside, because f is not in D. So the
same would hold for the two ends of e, but e is in D. Contradiction.

For the last sentence: {e, f} fits m exactly if the partner of e in m is f. ∎

**Definition.** A set F of admissible sets D is a *sufficient family* if every pattern of the 2k change
edges is fitted by at least one D in F. This depends only on the cyclic order of the
change edges, not on K, H or κ. For k = 1 there is no sufficient family.

**Lemma 9.** Let κ be in S, let a split be given, and let F be a sufficient family for the change
edges of κ. Then for at least one D in F the swap for D turns κ into a colouring in S.

*Proof.* Let m be the pattern of Theorem 1. Some D in F fits m. By Lemma 8 the swap for D is allowed for
m, so by Theorem 1 its result is in S. ∎

*Repeated positions* need no further care. By the choice of m in Theorem 1 (Lemma 4), every block of
m is a union of traces. So the set U(D) used in the proof contains each trace wholly or not at all,
also a trace made of several arcs, and positions with ℓ(i) = ℓ(j) stay together. Suppose for
instance that φ(eᵢ) = φ(eⱼ), i ≠ j, and that D contains eᵢ but not eⱼ. Then U(D) contains one of the
positions i, i+1 and both or neither of j, j+1, although ℓ takes the same two values there. So U(D)
cuts a trace, D does not fit m, and it is another member of F that the lemma provides. The cases k =
0 and k = 1 are left out for good reason: there every allowed swap only renames colours.

**Lemma 10 (windows and fans).** Let k ≥ 2. Each of the following is a sufficient family of k pairs.

1. A *window*: take k+1 change edges that follow one another (among the change edges), and the k pairs of
   neighbours among them.
2. A *fan*: take one change edge e, and the pairs {e, f} for the k change edges f that are reached from e
   after 1, 3, 5, …, 2k−1 steps from change edge to change edge.

*Proof.* Let m be a pattern. By Lemma 8 we have to find a pair of the family in m.

(1) Only k−1 change edges are not in the window, so not every edge of the window has its partner
outside. Among the pairs of m with both edges in the window take one, {e, f}, with the fewest window
edges between e and f. If there were an edge between them, its partner would also lie between them,
since pairs do not cross, and these two would be closer together. So e and f are neighbours.

(2) The change edges between e and its partner f are paired among themselves, so their number is even
and f is reached after an odd number of steps. ∎

**Lemma 11 (k is least for pairs).** Let k ≥ 2. A sufficient family that consists of pairs has at least k
members.

*Proof.* Number the change edges 0, 1, …, 2k−1 around the ring and place them at the corners of a
regular 2k-gon. For each odd number c = 1, 3, …, 2k−1 let m_c consist of the pairs {x, c−x}, taken
mod 2k. As c is odd, x and c−x are different. The map x ↦ c−x is a reflection of the polygon, so the
chords of these pairs are parallel and do not cross: m_c is a pattern. A pair {x, y} is in m_c only
if c ≡ x+y mod 2k. So no two of the k patterns m_c have a pair in common, and a sufficient family
needs a member for each of them. ∎

*Larger sets D.* A set D of four or more change edges gives swaps that no pair gives, and
such swaps are used. They do not make a step shorter for k ≤ 6: listing all patterns by
computer shows that no sufficient family has fewer than k members for k = 2, …, 6. This is checked,
not proved here.

*When k is a prime number* there is a proof, and ring size 14 needs the case k = 7. Suppose an admissible D fits two
of the patterns m_c and m_{c′} of the last proof, c ≠ c′. Then D is mapped to itself by x ↦ c−x and by x ↦ c′−x, so also
by doing one after the other, which is x ↦ x + s with s = c′−c, an even number that is not 0 mod 2k. As k is a prime,
the multiples of s are all the even numbers mod 2k. So D contains all x of one parity or none of them. The map x ↦ c−x
exchanges the parities, because c is odd. So D is empty or contains all change edges, and is not admissible. Hence each
D fits at most one of the k patterns m_c, and a sufficient family has at least k members, also with larger sets D.
Nothing is said here about k ≥ 8 that is not a prime; such k need a ring size of at least 16.

*How many least families there are.* For k = 2, …, 8 the computer finds 4, 12, 32, 80, 192, 448, 1024 sufficient
families that consist of k pairs, that is k·2^(k−1) each time. According to the extracts seen, Keller and Perles
prove this number for every k (see the end of this draft). With larger sets D there are further families of k
members for k = 3, 4 and 5, namely 84, 1328 and 14640, and none for k = 2 (all listed by computer; larger k were not
counted). The family in the worked example is one of the 1328.

## Derivations

**Definition.** A *derivation* for K is a finite list κ₁, κ₂, …, κ_N of ring colourings in
which each κₙ is there for one of two reasons.

- **Rule E (extension).** κₙ is in Ext. The evidence is a 4-colouring of S₀.
- **Rule K (Kempe step).** There are a split and a sufficient family F for the change edges of
  κₙ such that for **every** D in F the swap for D turns κₙ, up to renaming colours, into one of the
  **earlier** entries κ₁, …, κₙ₋₁. The evidence is the split, one line for each D in F with the result of
  its swap, and the reason why F is sufficient: a window, a fan, or a comparison with all patterns.

The entries of a derivation are called *removed*.

**Theorem 2.** Let K appear in a minimal counterexample T, and let S be as above. Then no
entry of a derivation for K is in S.

*Proof.* By induction on n; suppose κ₁, …, κₙ₋₁ are not in S. If κₙ is there by Rule E, it
is not in S by Lemma 1. Let it be there by Rule K and suppose it is in S. By Lemma 9 the swap for some D
in F leads to a colouring in S. This is a renaming of some earlier κⱼ. As S is closed under
renaming, κⱼ is in S. Contradiction. ∎

**One swap for each pattern** is a special case. Suppose that for every pattern m there is a union
U_m of blocks of m whose swap turns κₙ into an earlier entry, up to renaming, and that κₙ is not
itself a renaming of an earlier entry. Then no swap at a U_m only renames colours, so the set D_m of
end edges of U_m is admissible. U(D_m) is U_m or its complement, so a union of blocks of m, and D_m
fits m by Lemma 8. So the different sets among the D_m form a sufficient family. Conversely, a
sufficient family has for each m a member D that fits m, and U_m = U(D) will do. So both forms
remove the same colourings; only the number of lines differs.

**Why only earlier entries may be used.** A Kempe step proves an implication: *if* its results are
not in S, *then* κₙ is not in S. This gives something only if the hypothesis has been shown before.
The shortest circle is a colouring that is its own result. Take r = 8 and κ = abababac with the split {a, b} | {c, d}. The change edges are
e₇ and e₈, and the swap at 8 gives abababad, in standard form abababac again. If this counted as a
step, it would remove abababac for every configuration with ring size 8. For configuration 4 that
would be wrong: there abababac does not extend, and it lies in the set C′ described below (computed
in `src/test_merge_chain_lemmas.py`), so no derivation removes it. The same happens when two steps
refer to each other. So a reader checks for every result that it extends or stands higher up.

**Why D may not be the set of all change edges.** Not because it would be wrong. The swap for this D only
renames colours, so its result stands higher up only if κₙ itself does, and then κₙ is removed
already. Such a D can therefore never help. But it fits every pattern, so if it were admitted, it would be a sufficient
family by itself, and the computed statement that larger sets D need k members too would be false.

**What derivations can reach.** Call G the set of all colourings that occur in some derivation.
Derivations can be put one after another, so G is the largest set obtainable. Its complement is
disjoint from Ext, and it is consistent: if κ is not in G and a split is given, then for some
pattern no allowed swap leads into G, as otherwise a Kempe step in the form with one swap for each
pattern could be added. (For k ≤ 1 the allowed swaps are renamings.) Conversely the induction of
Theorem 2, applied to any set that is closed under renaming, consistent and disjoint from Ext in
place of S (Lemma 9 uses nothing else about S), shows that such a set misses G. So the complement of
G is the largest consistent set disjoint from Ext, the set called C′ in L002. A colouring can be
removed exactly if it is not in C′.

## The merge form

Let τ be a partition of the positions 1, …, r into blocks. (These are blocks of τ; they
have nothing to do with the blocks of a pattern.) A block is *big* if it has more than one
position. A ring colouring is *constant on τ* if it has one colour on each block.

**Hypotheses on τ.**

- (M1) τ is *non-crossing*: there are no i₁ < i₂ < i₃ < i₄ with i₁, i₃ in one block and
  i₂, i₄ in another.
- (M2) τ is *safe* for K: whenever K appears in a minimal counterexample, then, with H
  and ℓ as above,
  - (a) if i and j are in the same block, ℓ(i) and ℓ(j) are not two different
    vertices joined by an edge of H (they may be equal);
  - (b) if i and j are in two different big blocks, ℓ(i) ≠ ℓ(j).

L004 also asks that no block contain two neighbouring positions (τ is *proper*) and that
there be a big block. If K appears in a minimal counterexample, the first follows from (a) and Fact
F(3): ℓ(i) and ℓ(i+1) are two different vertices joined by an edge of H. The proofs below use it
only in that case. (If K never appears, (M2) asks nothing, and nothing has to be proved.)
The second is not needed: without big blocks "constant on τ" says nothing, and the theorem below is
the usual statement about D-reducible configurations.

**How (M2) is checked.** By Lemma C of L004, whose proof is given there and is not
repeated: τ is safe if any two positions in one block satisfy the hypothesis of its
part C4 and any two positions in different big blocks satisfy that of C1 or C3. These are
conditions on S₀ alone. Their proofs use RSST's (2.1) and (3.3) and nothing else from
outside.

**Lemma 5 (the merge; from the proof of Theorem B(c) of L004).** Let K appear in a minimal
counterexample T and let τ satisfy (M1) and (M2). Then S contains a colouring that is
constant on τ.

*Proof.* Let H′ be the graph obtained from H by making the vertices ℓ(i), i in β, into one
vertex, for every big block β of τ. The edges are kept.

*H′ has no loop.* By (b) the sets {ℓ(i) : i in β} for different big blocks β are
disjoint, so these sets are exactly the sets that become single vertices. A loop
could only come from an edge of H joining two different vertices of one of these sets,
since H has no loops. This is excluded by (a).

*H′ is planar.* Take the drawing of Lemma 2, and remove h and its edges. The inside of Γ
is now empty. Up to a homeomorphism it is a round disc with z₁, …, z_r on its circle in
this order. For different big blocks β the polygons (or segments) spanned by the points
zᵢ, i in β, are disjoint, because τ is non-crossing. Choose a point w_β in each polygon
or segment, not on the circle, and join it to all zᵢ, i in β, by straight segments.
The result is a plane graph. In it the set {w_β} ∪ {zᵢ, ℓ(i) : i in β} is connected,
and for different β these sets are disjoint, by (b). Contract each of them to a
vertex, omitting the loops that arise, and delete the zᵢ whose block is not big and the
edges between the zᵢ. What remains is planar, and it contains H′.

H′ has fewer vertices than T, since K is not empty, and no more edges. By the
minimality of T it has a 4-colouring. Read on H, this is a 4-colouring f of H for which
f(ℓ(i)) = f(ℓ(j)) whenever i, j are in one block. The ring colouring it shows is in S and
constant on τ. ∎

**Theorem 3 (a merge, then chains).** Let K be a configuration and let τ satisfy (M1) and
(M2). Suppose there is a derivation for K in which every ring colouring constant on τ
occurs, up to renaming colours. Then K does not appear in a minimal counterexample.

*Proof.* If it did, S would contain a colouring constant on τ, by Lemma 5, and
that colouring would not be in S, by Theorem 2. ∎

The derivation may contain other colourings as well, used on the way. By the remark
on what derivations can reach, a derivation as required exists exactly if no colouring
in C′ is constant on τ. If all colourings constant on τ extend, no Kempe step is
needed and this is the Corollary in L006.

**What a reader has to check** for one configuration: the safety of τ (a short list of paths); that
the list of colourings constant on τ is complete; one line for each extension; and for each Kempe
step the change edges, that the family is sufficient, and one line for each of its members. A window
or a fan is recognised at a glance. Any other family has to be compared with all patterns, once for
each family and not once for each step; that work is not in the count of lines.

## The contract form

In place of a merge of ring vertices one can collapse a few edges of S₀. This is RSST's
own reducer. It is needed where no merge is available: for configuration 4 every merge
that passes Lemma C (there are 90) has a constant colouring in C′
(`notes/cloud-hybrid-closure.md`; computed again in `src/test_merge_chain_lemmas.py`).

**Hypotheses on X** (RSST, p. 6, 9, 10 and 11 of the authors' copy; as recorded in `contract_problems` in
`src/reducibility.py`). X is a set of edges of S₀, none of them a ring edge, and

- (X1) 1 ≤ |X| ≤ 4;
- (X2) X is *sparse*: no finite region of S₀ has two edges of X;
- (X3) if |X| = 4, there is a *triad*: a vertex v of K such that at least three neighbours
  of v are ends of edges in X, and, if v has degree 5, not every edge of X *faces* v. An
  edge faces v if it is not incident with v but lies on a triangle of S₀ with v.

Let Con(X) be the set of ring colourings κ for which there is a map g from the vertices
of S₀ to the colours with g(i) = κ(i) on the ring, with the same colour at the two ends
of each edge in X, and with different colours at the ends of every other edge of S₀.

**Lemma 6.** Let K appear in a minimal counterexample T, let X satisfy (X1) to (X3), and let
Y = φ(X). Then T has no circuit C with exactly one edge outside Y.

This fact is RSST's (3.5), p. 11, together with (2.1), and L004 cites it. The proof below
is written out from (2.1) and (3.3) so that nothing else is cited. Compared by an
automated reader with theirs on 2026-12-28: the idea is the same, and cases are written
out that they leave to the reader.

*Proof.* Two preparations.

*(i) No region of T has two edges in Y.* Let y ≠ y′ be edges in Y on a region t of T. By Fact
F(2), y has an end x in K, and t is a region at x, so t = φ(s) for a region s of S₀ at x,
by Fact F(4). The three edges of s have different images (proof of Lemma 2), which are the
edges of t. So s has edges with images y and y′. These are not ring edges, since
images of ring edges have no end in K. Different edges that are not ring edges have
different images, so the edges of s in question are the members of X with images y and y′.
This contradicts (X2).

*(ii) Every vertex of T has degree at least 5, and T has at least 12 vertices.* T has no
4-colouring, so it has at least 5 vertices, and if it had exactly 5, it would be the
complete graph K₅, which is not planar. So it has at least 6. Let x have degree d ≤ 4.
T has no loops or parallel edges and all regions are triangles, so d ≥ 3 and the
neighbours of x form a circuit of length d, with only x on one side. On the other side
there is a vertex, since T has more than d + 1 vertices. This is a short circuit, a
contradiction. A triangulation with n vertices has 3n − 6 edges, so 6n − 12 ≥ 5n.

Now let C be a circuit with all edges but one in Y. Its length is at most |X| + 1 ≤ 5, and
at least 3 since T has no loops or parallel edges.

*Length 3 or 4.* As C is not short, one side of C contains no vertex. That side is cut by
edges of T into triangles with all their vertices on C: one region if C has length 3, two
if it has length 4. These one or two regions have at least 2 or 3 edges in Y. So one
region has two of them, against (i).

*Length 5, some side without a vertex.* That side consists of three regions. Four edges
of C are in Y, so again some region has two, against (i).

*Length 5, both sides with a vertex.* Then |X| = 4, all of Y lies on C, and the ends of the
edges in Y are exactly the five vertices of C. C is not short, so one side, call it the
inside, contains exactly one vertex w. The neighbours of w are on C, and there are at
least five of them by (ii). So w is joined to all five vertices of C, and the inside
consists of the five triangles at w. Let v be the triad. By Fact F(4), v has in T at
least three neighbours that are ends of edges in Y, that is, vertices of C.

- *v = w.* Then v has degree 5 in T, hence in S₀. Let e be in X. Its image is an edge
  of C and lies on a region t at v. As in (i), t = φ(s) for a region s of S₀ at v, and e
  is an edge of s. e is not incident with v, because its image is not. So e faces v. This
  holds for every e in X, against (X3).
- *v is on C.* Two neighbours of v on C are joined to it by edges of C. A third one, u, is
  joined to v by an edge that is not on C. It runs outside C, since the edges inside end at
  w. It cuts the outside into two discs, bounded by circuits of lengths 3 and 4. The
  other side of each of these circuits contains w, so the two discs contain no vertex.
  Then T has only 6 vertices, against (ii).
- *v is outside C.* The edges from v to three neighbours on C cut the outside into three
  discs. They are bounded by circuits of lengths a + 2, b + 2, c + 2, where a, b, c ≥ 1 are
  the lengths of the three parts of C, a + b + c = 5. The other side of each circuit
  contains w. So a disc bounded by at most 4 edges contains no vertex. A disc bounded by 5
  edges occurs only for the parts 1, 1, 3 in some order, and only once. The other side of
  this circuit contains w and the vertex of C between the two parts of length 1, that is
  two vertices, so the disc contains at most one. Hence T has at most 5 + 1 + 1 + 1 = 8
  vertices, against (ii). ∎

**Lemma 7 (the contract).** Let K and X be as in Lemma 6. Then S contains a colouring in
Con(X).

*Proof.* Let T′ be T with all edges in Y contracted. It is planar. A loop of T′ would come
from an edge of T outside Y whose two ends are joined by a path of edges in Y; the two
together form a circuit with exactly one edge outside Y, against Lemma 6. So T′ has no
loops. X is not empty and T has no loops, so T′ has fewer vertices than T, and it has
fewer edges. By minimality it has a 4-colouring. Read on T it is a map f with
equal colours at the ends of each edge in Y and different colours at the ends of every
other edge.

Every edge in Y has an end in K, so f is a 4-colouring of H. Let κ be the ring
colouring shown by f; it is in S. Put g(u) = f(φ(u)) for the vertices u of S₀. Then
g(i) = κ(i) on the ring. If e is in X, its ends have equal colours under g. If e is
another edge of S₀, then φ(e) is not in Y: for a ring edge because φ(e) has no end in K,
and otherwise because different edges that are not ring edges have different images.
The ends of φ(e) are the images of the ends of e, so g gives them different colours.
So κ is in Con(X). ∎

**Theorem 4 (a contract, then chains).** Let X satisfy (X1) to (X3). Suppose there is a
derivation for K in which every colouring in Con(X) occurs, up to renaming colours. Then
K does not appear in a minimal counterexample.

*Proof.* Lemma 7 and Theorem 2, as for Theorem 3. ∎

By the remark on what derivations can reach, the hypothesis says that Con(X) and C′ have
no common element. That is RSST's condition on a contract, up to the translation of L001.
What differs is only what is written down: a derivation of the colourings in Con(X),
not of everything outside C′.

**What is cited for this form:** RSST's (2.1) and (3.3), and the wording of (X1) to (X3).
Lemma C of L004 is not used.

## Worked example: configuration 8

RSST configuration 8 has ring size 8. The ring vertices are 1, …, 8; the vertices of K are
9, …, 14. Numbering as in `data/rsst/unavoidable.conf`. Besides the ring edges the edges
of the free completion are the 23 edges in this table: 13 between the ring and K, and 10
inside K (each of these appears twice).

| Vertex of K | Neighbours on the ring | Neighbours in K |
|---|---|---|
| 9 | none | 10, 11, 12, 13, 14 |
| 10 | 1, 2 | 9, 11, 14 |
| 11 | 2, 3 | 9, 10, 12 |
| 12 | 3, 4, 5 | 9, 11, 13 |
| 13 | 5, 6, 7 | 9, 12, 14 |
| 14 | 7, 8, 1 | 9, 10, 13 |

So 9 is the centre of a wheel with rim 10, 11, 12, 13, 14.

This configuration is D-reducible: its set C′ is empty, so every ring colouring can be removed,
and Kempe steps alone would exclude it, without any merge. The merge is used to make the proof
short: only 14 colourings have to be removed, and one step is enough.

### The merge

τ has the big block {1, 3, 5, 7}; 2, 4, 6, 8 are single. It is non-crossing, as there is
only one big block.

*τ is safe.* There is only one big block, so (M2)(b) asks nothing. For (a) we use C4 of
L004: for positions u and w that are not neighbours, take a path from u to w through K with
d edges, 2 ≤ d ≤ 3. It cuts the disc into two sides. If each side has a vertex of K, or
a ring vertex y that is joined to an inner vertex of the path and has φ(y) ≠ φ(u), φ(w),
then φ(u) and φ(w) are not two different vertices joined by an edge. (Otherwise the image
of the path and that edge would be a short circuit.) By C1, φ(y) ≠ φ(u) holds
whenever y and u have a common neighbour in K. Here is the evidence, which is the same
as in L005.

| Pair | Path | On one side | On the other side |
|---|---|---|---|
| 1, 3 | 1, 10, 11, 3 | ring vertex 2 (common neighbour with 1: 10; with 3: 11) | vertex 9 |
| 1, 5 | 1, 14, 13, 5 | ring vertex 7 (with 1: 14; with 5: 13) | vertex 9 |
| 1, 7 | 1, 14, 7 | ring vertex 8 (with 1 and with 7: 14) | vertex 9 |
| 3, 5 | 3, 12, 5 | ring vertex 4 (with 3 and with 5: 12) | vertex 9 |
| 3, 7 | 3, 12, 13, 7 | ring vertex 5 (with 3: 12; with 7: 13) | vertex 9 |
| 5, 7 | 5, 13, 7 | ring vertex 6 (with 5 and with 7: 13) | vertex 9 |

### The colourings constant on τ

Call the common colour of 1, 3, 5, 7 a. Each of the positions 2, 4, 6, 8 lies between two of
these, so it may have any of the colours b, c, d: 3⁴ = 81 colourings. Renaming b, c, d puts
them in groups of 6, except the 3 that use only one of the colours, which form one group.
This gives (81 − 3)/6 + 1 = 14 colourings in standard form: abababab and the 13
colourings E1 to E13 below.

### Fourteen extensions (Rule E)

Each line gives the colours of the ring vertices 1, …, 8 and of the vertices 9, …, 14. To
check a line: neighbouring ring vertices have different letters, also 8 and 1; and the 23
edges of the first table join different letters.

| Label | Ring 1…8 | K: 9…14 | Constant on τ |
|---|---|---|---|
| E1 | abababac | acdcdb | yes |
| E2 | ababacab | acdcbd | yes |
| E3 | ababacac | acdcbd | yes |
| E4 | ababacad | acdcdb | yes |
| E5 | abacabab | acdbcd | yes |
| E6 | abacabac | acdbcb | yes |
| E7 | abacabad | acdbcb | yes |
| E8 | abacacab | adcbdc | yes |
| E9 | abacacac | acdbdb | yes |
| E10 | abacacad | acdbdb | yes |
| E11 | abacadab | acdbcd | yes |
| E12 | abacadac | acdbcb | yes |
| E13 | abacadad | acdbcb | yes |
| E14 | abcbabab | bcadcd | no (used in the step below) |

For example E8: 9 = a, 10 = d, 11 = c, 12 = b, 13 = d, 14 = c. The centre has a, the
rim has d, c, b, d, c, and 14 and 10 are different. On the ring, 1 … 8 = a, b, a, c, a, c,
a, b: 10 = d against 1, 2 = a, b; 11 = c against 2, 3 = b, a; 12 = b against
3, 4, 5 = a, c, a; 13 = d against 5, 6, 7 = a, c, a; 14 = c against 7, 8, 1 = a, b, a.

### One Kempe step (Rule K)

**K1. abababab**, split {a, c} | {b, d}.

Positions 1, 3, 5, 7 have the colour a, positions 2, 4, 6, 8 the colour b. So all eight
ring edges are change edges, every position is an arc, and k = 4. A swap
turns a into c and b into d. The family has four members. No sufficient family for k = 4 has
fewer: for families of pairs this is Lemma 11; for families with larger sets D, like this one, it is checked by computer
and not proved (see the remark after Lemma 11).

| Partner of e₂ | D | Swap at U(D) | Result | In standard form | Removed by |
|---|---|---|---|---|---|
| e1 | e1, e2 | 2 | adababab | abacacac | E9 |
| e3 | e2, e3 | 3 | abcbabab | abcbabab | E14 |
| e5 | e3, e4 | 4 | abadabab | abacabab | E5 |
| e7 | e1, e2, e7, e8 | 2, 8 | adababad | abacacab | E8 |

*The family is sufficient.* It is neither a window nor a fan, so we go through the patterns by the
partner of e₂. It is e₁, e₃, e₅ or e₇, because an even number of change edges lies between two
partners.

- e₁ or e₃: the pair is the set D of the first or second line.
- e₅: between e₂ and e₅ only e₃ and e₄ are left, so {e₃, e₄} is a pair, the D of the third line.
- e₇: on the side of {e₂, e₇} away from e₃ only e₈ and e₁ are left, so {e₁, e₈} is a pair. The D of the
  last line consists of the two pairs {e₂, e₇} and {e₁, e₈}, so it fits.

This takes the place of a list of all 14 patterns.

### Conclusion

E1 to E14 and then abababab form a derivation: the step K1 uses E5, E8, E9 and E14 only,
which stand before it. All 14 colourings constant on τ occur in it. By Theorem 3,
configuration 8 does not appear in a minimal counterexample. ∎

Size: 14 extension lines and 4 swap lines (18 together), and 6 pairs for the safety of τ.
The derivation stored in `results/merge_chains/` may use another family of the same size.

## What is known and what is new

*Known.*

- Swapping the two colours of a pair on a component is Kempe's idea (1879). That the
  colourings shown by the outside form a consistent set is RSST's; it is their theorem
  (3.1), stated for edge colourings and signed matchings. L001 translates their
  definition into vertex colourings. Theorem 1 is this fact, not a new one.
- Rules E and K are those of L002, and removing colourings one after another is the usual
  computation for D-reducibility. Theorem 4 is RSST's C-reducibility with a shorter list
  to check.
- The merge of ring vertices, its safety and Lemma 5 are from L004; the case without
  Kempe steps is L006.
- The combination "a merge, then chains" first appeared in this repository as a by-product
  in `notes/cloud-hybrid-closure.md` (steps 1 to 6 and section 2). That note left open
  whether RSST's fact may be used when ring positions coincide in H. It may: see "wraps" on p. 7 of the
  authors' copy, (3.1) on p. 8 and (3.4) on p. 10 and 11.
- That the partner of a change edge lies an odd number of steps away, and that a non-crossing
  pairing joins two neighbours, are elementary facts.
- That windows suffice (part of Lemma 10) and that k is least (Lemma 11) are known in another language: C. Keller
  and M. A. Perles, *On the smallest sets blocking simple perfect matchings in a convex geometric
  graph*, Israel J. Math. 187 (2012), 465–484 (arXiv 0911.3350). For 2k points on a circle they describe all the smallest
  sets of pairs that meet every non-crossing perfect matching, call them *blockers*, and count k·2^(k−1) of them. (Found on
  2026-12-24 by a web search and seen only in extracts, not read in full. The proofs here do not depend on it.)
- Configuration 8 already has a proof in L005, by a counting identity.

*Written out in this repository, novelty not established.* A web search on 2026-12-24 did not find these
points elsewhere, but the likely places (Birkhoff 1913, Bernhart 1948, Whitney and Tutte 1972, Stromquist
1975) have not been read. "Not found" is not "new".

- The use of a blocker as one Kempe step (Rule K with a sufficient family; Lemmas 8 and 9).
- A complete proof of Theorem 1 in vertex language that allows equal ring positions
  and a ring edge walked twice. RSST's (3.1) and (3.4) allow this too.
- The proof of Lemma 2 (the outside is disc-planar) from the projection; the planarity of
  H′ in Lemma 5 read off this drawing, without Whitney's theorem; and the proof of Lemma
  6 from (2.1) and (3.3).
- The format: a derivation only of the colourings that the merge or the contract allows.
  `src/check_merge_chains.py` checks the derivations. All those for ring sizes up to 11 and the shorter ones for
  larger rings are in `results/merge_chains/`; the others are not in the repository (see the numbers
  below). The shortest are printed in `notes/merge-chains-proofs.md`.

All 633 configurations are known to be reducible (RSST). What this draft adds is the form of the proofs, not the
fact. The certificates are certificates and not coverage: that each of the 633 configurations has one does not add a
single configuration to what this project counts as covered. That is decided in `lemmas/` alone.

**Numbers.** (This paragraph and the passage after it, on the search with more contracts, have to be brought up to
date when the certificates change.) Source:
`results/merge_chains.csv`; `src/test_merge_chain_lemmas.py` compares the paragraph with that table and
fails if they differ. 633 configurations of ring sizes 6 to 14 have a derivation that the checker accepts;
149 of these derivations are stored in the repository. The other 484 are in separate files outside it, and
their rows can be checked again only with those files. With the lines that justify the reducer 15 proofs
have at most 100 lines and 118 at most 500, and all of these are stored in the repository. The shortest
proof has 15 lines, the longest one in the repository 2515, and the longest of all 116224.
Each member of a family is one line; a comparison of a family with all patterns is not
counted. The proofs are those found, not shown to be shortest.

**The search with more contracts (2026-12-24).** The first certificates came from a search that did not look for
contracts. It was given the one of RSST's file and in a few cases another one: of the 169 contracts it ended
with, 159 are RSST's. A second search listed the sets of one to four edges that can serve as a contract, gave
each a score that estimates the work left, and tried the best ones. It started from the certificate known
before, tried merges too, and went on improving. The table counts lines with those that justify the reducer, so
for a contract also its contracted colourings (the colourings of the free completion with the edges of X
collapsed). Before and after, for each configuration: `results/merge_chains_contract_search.csv`. In the table
"another" means another reducer of the same kind.

| Ring sizes | Reducer before | Configurations | Shorter | By another | By the other kind | Sum before | Sum after | Median before | Median after |
|---|---|---|---|---|---|---|---|---|---|
| 6 to 13 | merge | 373 | 189 | 15 | 1 | 629338 | 610332 | 909 | 909 |
| 6 to 13 | contract | 123 | 103 | 84 | 0 | 2943002 | 1544693 | 17375 | 13437 |
| 14 | merge | 89 | 89 | 15 | 1 | 1511942 | 1127856 | 10781 | 9363 |
| 14 | contract | 46 | 46 | 37 | 0 | 5776090 | 2875147 | 126920.5 | 59970 |

*What the columns "before" rest on.* Where this search found a shorter certificate, the earlier one is no longer in
the present files. The 135 earlier ones of ring size 14 are kept in `merge-chains-ring-14-before.zip`, and those of
ring sizes 12 and 13 with more than 500 lines (without those that justify the reducer) in
`merge-chains-rings-12-13.zip`. Both files are outside the repository; the second is packed with LZMA, which some
programs cannot open, but `python -m zipfile -e FILE FOLDER` can. The others are in `results/merge_chains/` as it was
before `brief-15` (history of the repository). `python -m src.test_merge_chain_lemmas before PATH` checks such files
and compares them with the table of results just named. Without them the columns "before" and the number of RSST's
contracts given above can only be compared with that table, not counted again from certificates.

- *What it gained.* Many proofs became shorter; most of the lines saved are in proofs that had a contract. From
  ring size 8 on every configuration also had more search time than before, so the table does not show how much
  is due to the new contracts alone. (Ring sizes 6 and 7 were not searched again.)
- *What it did not gain.* At ring sizes 6 to 13 this search brought no further configuration down to 128, 200, 300
  or 500 lines or fewer: 23, 41, 64 and 118 configurations have at most so many lines before and after, and
  without the lines that justify the reducer 25, 44, 66 and 126. The proofs short enough to be read are the same
  configurations as before.
- *Ring size 14.* All 137 configurations of ring size 14 have a certificate now; configurations 318 and 613 had
  none before. The shortest has 794 lines, the median is 18938 and the longest has 116224. By the report of the
  search, the first one found no usable reducer for 318 and 613 because it stopped too early when it computed
  which colourings can be removed at all.
- *What was not searched.* The lists hold up to 123458 sets of edges for one configuration, and only the best
  ones by score were tried. None was tried where all scores were much worse than that of the best merge; at ring
  sizes 12 to 14 a sample of the colourings sometimes decided this. By the logs of the search no contract from
  the list was tried for 6 of 81, 106 of 175, 107 of 194 and 70 of 137 configurations of ring sizes 11, 12, 13
  and 14. All of these had a merge already. The others got at most 150 contracts each (at most 24 at ring size
  14), and those with little promise were dropped after a first attempt or before it. Each run had a time limit.
  So a shorter proof with an untried contract, or with more time, is not excluded, and no lower bound is
  claimed.
- *The programs* of this search are not in the repository; `src/merge_chain_search.cpp` is the earlier one, and
  it cannot make steps with 7 pairs of change edges, which 135 of the 137 certificates of ring size 14 contain.
  No program that searches has to be trusted: the checker decides.

## Covers

None. Whether a configuration counts is decided in `lemmas/`, not here.

## Check

- *By computer*, `python -m src.test_merge_chain_lemmas` (output kept in
  `results/merge_chain_lemma_tests.txt`):
  - the facts about the 633 free completions used in the Setting;
  - Lemma 4 for every division into non-crossing classes, k = 1, …, 7 (complete for these k), and that each
    time every window and every fan (k ≥ 2) has a member D for which U(D) is a union of classes;
  - Theorem 1 on 400 random connected plane graphs with at most 8 vertices, the ring being the
    boundary walk of a face, of length 6 to 9. Only walks that pass some vertex twice were
    kept, because these are the cases in question; 376 of the 400 also use an edge twice. S was
    consistent every time. As a control, S was not consistent for 163 of 207 random closed
    walks that need not bound a face. These graphs do not come from a configuration;
  - Lemma 9 on the same 400 graphs, for every colouring in S (up to renaming), split, window and fan, none counted
    twice: 137,660 cases, no exception. In 104,233 of them only one member of the family leads into S, so the family without it would
    have given a false step;
  - the statements about end edges and Lemmas 8, 10 and 11 with all patterns, k = 1, …, 7 (complete for these k), and
    that for k = 2, …, 6 larger sets D give no sufficient family with fewer than k members; for k = 2, 3, 5, 7 that no
    admissible D fits two of the patterns m_c;
  - the number k·2^(k−1) of sufficient families of k pairs, k = 2, …, 8; for k ≤ 5 every set of k pairs was tried, for
    larger k every choice of one pair from each m_c, which is enough by the proof of Lemma 11; the number of sufficient
    families of k members with at least one larger set, k = 2, …, 5 (complete for these k);
  - Lemma 6 on 85 internally 6-connected triangulations with 12 to 27 vertices, for every circuit of
    length 3 to 5. No exception. If the clause about facing in (X3) is left out, there are 5,850;
  - the tables of the worked example, read from this file: the neighbours against
    `data/rsst/unavoidable.conf`, the 6 pairs, that the colourings constant on τ are the 14 listed,
    every extension on every edge, every swap with its result, and that in each of the four cases for the
    partner of e₂ the set D fits every pattern of that case; and the safety of τ with `partition_is_safe`;
  - what is said about C′ for configurations 3, 4 and 8;
  - the paragraph of numbers, and the table and the numbers of lines and configurations in the passage on the search with more
    contracts. (How many steps with 7 pairs the certificates contain, and what the search did, is not tested there.)
- A random test is evidence, not proof. The proofs of Lemmas 1 to 11 and Theorems 1 to 4 are not
  formalized. No test can try Theorems 3 and 4 as a whole, since there is no counterexample.
- *Before this can become a lemma:* a review of the changes listed at the top, and a
  comparison of the quoted statements with RSST's paper.
