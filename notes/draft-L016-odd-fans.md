# L016 — For every odd k: a vertex with a path of k fives around it is not in a minimal counterexample

**Status:** draft (hand proof for all odd k ≥ 3; every finite step is also followed by a program for odd k from 3 to 13,
see section 9; not adopted; not formalized). Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* Two readers, one after the other, went through the text from which sections 4 to 6 and 8 were made. They
refuted no lemma, no step that the theorem needs and not the theorem. The second found false side remarks (which
words of Theorem J extend; Σ for k = 3; "the state stays to the end"); they are mended. A third reader went through
all of this text, with programs written anew, and refuted no lemma and not the theorem either. Found were a false
remark on even k, a description of the programs that said too much, and smaller faults (see the Record). **The
corrections made after that have been read by nobody else:** the reason under (∗) why T has no parallel edges, the
remark on even k after Lemma 2, the first item of section 8 with its table, and the new names in section 3. The
pointers to the later draft [L017](draft-L017-even-fans.md), which treats even k ≥ 8 and uses section 1 and Lemmas 1
and 3 of this text, are younger still.

*A shorter arrangement* of Theorem O alone, in the form of a lemma and without the history, is the proposal
[proposed-lemma-odd-fans.md](proposed-lemma-odd-fans.md) (not adopted). The 14 families have the names F1 to F14 there.

*For even k ≥ 8 there are two proofs,* L017 and the still later draft [L020](draft-L020-even-fans-second-proof.md).
Both rest on section 1 and Lemmas 1 and 3 of this text and need no other draft for their foundations. Recommended is
L020, because it has fewer cases (264 lines for 476, which name 384 partners for 578) and each swap has one definite
result; both have had two readers. For odd k this text is the only proof here for the whole family.

A *fan* Fan(k), k ≥ 3, is a vertex h, the *hub*, of degree k + 3 with a path v₁, …, v_k of vertices of degree 5
(*fives*) around it. The configurations 2, 24, 324, 567, 622 and 633 of the list of Robertson, Sanders, Seymour and
Thomas (RSST) are Fan(3), …, Fan(8).

| What | Statement | Status |
|---|---|---|
| Lemmas 1 and 2 | which vertices around a fan are different and not adjacent; S contains a word of a special form | hand proofs, section 2 |
| Lemma 3 | S is consistent for Kempe swaps (defined in section 3) | hand proof, section 3 |
| Lemma E | when a word of the special form extends | hand proof, section 4 |
| Theorem J | k odd: S contains a word of one of nine families | hand proof for all odd k, section 5; checked for odd k ≤ 13 |
| Lemmas B1 to B6, J1 to J8 | 14 families, the nine among them, have no word in S | hand proofs for all odd k, section 6; followed for odd k ≤ 13 |
| **Theorem O** | **for every odd k ≥ 3, Fan(k) does not appear in a minimal counterexample** | **hand proof for all odd k**, section 6 |
| 2, 324, 622 | Fan(3), Fan(5) and Fan(7), so not in a minimal counterexample | by Theorem O |
| even k | the same for Fan(4), Fan(6), Fan(8), … | **not proved here**, section 8; for all even k ≥ 8 proved in the later draft [L017](draft-L017-even-fans.md), 24 and 567 have lists |

**What it rests on.** (1) One statement of RSST, *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997), number
(2.1), which goes back to Birkhoff. It stands in section 2 as (∗), and is taken as L004 and the draft L007 quote it; the
paper was not opened for this text. (2) From topology: the Jordan curve theorem; that a simple curve across a disc cuts
it into two pieces; that contracting edges and deleting keep a graph planar. Everything else is proved here, so the text
can be read alone.

*A second way to the same foundations.* Lemmas 1 to 3 are special cases of drafts of this project. Lemma F of the draft
[L013](draft-L013-fans.md) (every proper non-crossing merge of a fan is safe) and Lemma 1 of the draft
[L012](draft-L012-added-edges.md) (merges with added edges) give Lemma 2, with the merge {x₀, x₃, x₅, …, x_k} and the
added edge q–x₀. Rule (S3) of the draft [L010](draft-L010-merge-and-walk.md), which is Theorem 1 of the draft
[L007](draft-L007-merge-then-chains.md), gives Lemma 3. A reader who accepts these three may skip the proofs in sections
2 and 3; what is proved from there on uses nothing else. A reader of sections 2 and 3 needs none of these drafts.

**How long it is.** The reference counts of this project are the two columns of L012, "List" and "Word by word". Both
count the entries of a list for one configuration. Theorem O is a proof in words for a whole family and has **no list,
so it has no value in either column**, also not for 2, 324 and 622. No other count is given in their place, and nothing
is said about the limit of about 60.

**Prior work.** *The statement is not new, and the reducer is not new either.* The public repository
`github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence) states that the "n−3 fan" is reducible for
every hub degree n ≥ 6, and reports this as checked by the Lean kernel (`Fan3.reducible`). That fan is Fan(k) with n = k
+ 3, for odd and even k. Its page `docs/fan-n3.html` names Jeff Patti, with an AI assistant, as its authors. The script
of the page draws "the merge of the Lean proof". For even n ≥ 8 it contracts the hub, x₀, x₃, x₅, …, x_k and fives
between them to one vertex. **This is the reducer of Lemma 2 and Theorem J** for k ≥ 5. (It was found here by a search
and compared later.) The page reports that the proof there is one finite check on automata, with 70 classes of
colourings and at most 6 rounds of swaps for even n ≥ 8, and 521 classes and at most 8 rounds for odd n ≥ 11; n = 6, 7
and 9 are checked there one at a time. It calls the result for all n "believed to be a new result". It also names
earlier hand proofs for single sizes, by Franklin (n = 6), Winn (1938) and Chojnacki (n = 7) and Chojnacki (n = 8, 9),
and a conjecture of Bernhart (1974) for every n. *What was read:* that page with its script, and the readme and the list
of references of that repository. *What was not:* its Lean files, its other pages, and the papers named. The Lean proof
was not built, so its correctness is not judged here. What this draft adds is a proof for all odd k that can be followed
by hand.

## 1. Words

**T** is a *minimal counterexample*: a plane graph without loops that has no 4-colouring, with as few vertices plus
edges as possible. (A 4-colouring gives neighbours different colours; the colours are a, b, c, d.) So every planar graph
without loops that has fewer vertices and fewer edges than T has a 4-colouring. A *circuit* is a closed path without
repeated vertices; it has two *sides*. A *region* is a piece into which the drawing cuts the sphere.

*Fan(k) appears in T* if T has a vertex h of degree k + 3 such that k consecutive neighbours v₁, …, v_k of h have degree
5. (This holds if Fan(k) appears in RSST's sense, where also the regions between consecutive fives have to be regions of
T.) The other three neighbours of h are called p, q, t, so that the neighbours of h in cyclic order are p, q, t, v₁, …,
v_k. We put v₀ = t and v_{k+1} = p. K is the set of h and all vᵢ, 1 ≤ i ≤ k. Here is Fan(5). The hub h is adjacent to
all vertices in the row below it, from t to p, and to q.

<!-- BEGIN FIGURE -->
```
      . - - - - - - - - - - - - - q - - - - - - - - - - - - - .
      |                           |                           |
      |                           h                           |
      |      (h is joined to every vertex of the next row)    |
      |                                                       |
      t ------ v1 ------ v2 ------ v3 ------ v4 ------ v5 --- p
       \      /  \      /  \      /  \      /  \      /  \   /
        \    /    \    /    \    /    \    /    \    /    \ /
          x0 ----- x1 ------ x2 ------ x3 ------ x4 ------ x5
```
<!-- END FIGURE -->

The ring is the circuit p q t x₀ x₁ … x_k; the xᵢ are defined in section 2. The neighbours are:

- h: p, q, t, v₁, …, v_k;
- vᵢ: h, vᵢ₋₁, xᵢ₋₁, xᵢ, vᵢ₊₁. So **v₁ sees t, x₀, x₁, and v_k sees x_{k−1}, x_k, p**.

A *word* is a colouring of the ring in which neighbours on the ring have different colours, written p q t x₀ x₁ … x_k.
Words that differ by renaming the colours are not distinguished. A word *extends* if h, v₁, …, v_k can be coloured so
that neighbours differ, also from their neighbours on the ring. "With hub a" means: h gets the colour a; "with hub b" is
used in the same way.

H is T without K. **S** is the set of words that the 4-colourings of H show on the ring.

> **(S1)** No word of S extends.

*Proof.* Otherwise the colouring of H and the colours of h, v₁, …, v_k together would be a 4-colouring of T, because
every edge of T at a vertex of K goes to one of the neighbours named above. ∎

The plan: S contains a word of a special form (Lemma 2), and it is not among those that extend, so it is in one of nine
families (Theorem J). Kempe swaps (section 3) lead every word of these families to a word that extends (Lemmas B1 to
J8). So there is no T.

## 2. The surroundings of a fan, and the reducer

What we quote, (2.1) of RSST, with their definition of "internally 6-connected" written out:

> **(∗)** T is a triangulation (every region is bounded by a circuit of three edges). If C is a circuit of T with at
> most 4 edges, one of its sides contains no vertex. If C is a circuit with 5 edges, one of its sides contains at most
> one vertex.

*T has no parallel edges.* This is not part of (2.1) but follows from it (as in L004, section on Lemma C). Two edges
with the same ends form a circuit with 2 edges. By (∗) one of its sides contains no vertex. T has no loops, so all edges
in that side join the same two ends, and they cut it into regions with two edges. But every region has three.

So *a circuit with 3 edges bounds a region*: one side has no vertex, and an edge in it would be parallel to
one of the circuit. The neighbours of a vertex y, in cyclic order around y, are all different. Two consecutive ones are
adjacent and form with y a region.

*The vertices xᵢ.* Let 1 ≤ i ≤ k. The regions h vᵢ₋₁ vᵢ and h vᵢ vᵢ₊₁ show that vᵢ₋₁, h, vᵢ₊₁ are consecutive around vᵢ.
As vᵢ has five neighbours, there are two more, between vᵢ₋₁ and vᵢ₊₁ on the other side. Call the one next to vᵢ₋₁ xᵢ₋₁
and the one next to vᵢ₊₁ xᵢ. The vertex xᵢ gets its name twice for 1 ≤ i ≤ k − 1, from vᵢ and from vᵢ₊₁. Both times it
is the third vertex of the region at the edge vᵢvᵢ₊₁ other than the one with h, so it is the same vertex. So the
neighbours of vᵢ in cyclic order are

> h, vᵢ₋₁, xᵢ₋₁, xᵢ, vᵢ₊₁, and these five are different.

**Lemma 1.** (a) No xᵢ is h or a neighbour of h. (b) x₀, …, x_k are different. (c) If j ≥ i + 2, xᵢ and xⱼ are not
adjacent.

*Proof.* (a) xᵢ is a neighbour of some five v (of vᵢ, or of v₁ if i = 0), so it is not h. If it were a neighbour of h,
then h, v, xᵢ would be a circuit with 3 edges, so a region, and xᵢ would be next to h around v. But the vertices next to
h around v = vⱼ are vⱼ₋₁ and vⱼ₊₁, and xᵢ is different from them.

(b) Let i < j and suppose xᵢ = xⱼ.

- *j = i + 1.* Both are neighbours of vⱼ, and these are different.
- *j = i + 2.* Then xᵢ is adjacent to vᵢ₊₁ and to vᵢ₊₂, and xᵢ vᵢ₊₁ vᵢ₊₂ is a region. So xᵢ is next to vᵢ₊₂ around vᵢ₊₁.
  But there h and xᵢ₊₁ are next to vᵢ₊₂, and xᵢ is neither.
- *j ≥ i + 3.* Then xᵢ, vᵢ₊₁, h, vⱼ is a circuit with 4 edges. The neighbours vᵢ₊₂ and p of h lie on different sides of
  it, and by (a) they are not on it. This contradicts (∗).

(c) Suppose xᵢ and xⱼ are adjacent.

- *j = i + 2.* Then xᵢ, vᵢ₊₁, vᵢ₊₂, xᵢ₊₂ is a circuit with 4 edges. Around vᵢ₊₁ the neighbour xᵢ₊₁ lies between xᵢ and
  vᵢ₊₂ on one side, and h on the other. Neither is on the circuit, by (a) and (b). This contradicts (∗).
- *j ≥ i + 3.* Then xᵢ, vᵢ₊₁, h, vⱼ, xⱼ is a circuit with 5 edges. On one side lie p, q and t. On the other side lies
  vᵢ₊₂, and also xᵢ₊₁, because around vᵢ₊₁ the neighbours xᵢ₊₁ and vᵢ₊₂ follow one another between xᵢ and h. By (a) and
  (b) none of these is on the circuit. So there are at least two vertices on each side, which contradicts (∗). ∎

So p, q, t, x₀, …, x_k are k + 4 different vertices, none of them in K. Consecutive ones are adjacent: p, q and q, t by
the regions at h, t, x₀ by the region at v₁, xᵢ₋₁, xᵢ by the region at vᵢ, and x_k, p by the region at v_k. They form
the *ring*, a circuit of H, and every 4-colouring of H shows a word on it.

**Lemma 2 (the reducer).** Let k ≥ 3 be odd. Then S contains a word in which x₀, x₃, x₅, …, x_k have one colour, say a,
and p, q, t have other colours.

*Proof.* Let M consist of h, of v₁, v₃, v₅, …, v_k, and of x₀, x₃, x₅, …, x_k. Take T. Delete v₂, v₄, …, v_{k−1}. Of the
edges at v₁ keep only v₁h and v₁x₀; of the edges at vᵢ, i = 3, 5, …, k, keep only vᵢh and vᵢxᵢ. The edges that were kept
connect M. Contract them, so that M becomes one vertex m. The result is planar.

*It has no loop.* A loop would come from an edge between two vertices of M that was neither deleted nor contracted. All
edges that are left at v₁, v₃, … are contracted. So it would join two of h, x₀, x₃, x₅, …, x_k. By Lemma 1 (a) h is
adjacent to none of the others, and by Lemma 1 (c) no two of the others are adjacent, because their numbers differ by at
least 2.

The new graph has fewer vertices and fewer edges than T, so it has a 4-colouring. Let a be the colour of m. Give every
vertex of H the colour it has there, and x₀, x₃, …, x_k the colour a. This is a 4-colouring of H: every edge of H is
still there, and its ends have become different vertices. The edges hp, hq and ht have become edges at m. So p, q, t do
not have the colour a. ∎

(*Even k.* The same contraction can be made for even k, with the odd i up to k − 1 and with v₂, v₄, …, v_k deleted. The
proof is the same: h is in M, so hp, hq and ht become edges at m. It gives a word of S in which x₀, x₃, x₅, …, x_{k−1}
have the colour a and p, q, t have other colours. But x_k is not in M. It can have any colour other than a and that of
p, and Theorem J says nothing about such words. See section 8.)

## 3. Splits, patterns, swaps

A *split* divides the colours into two pairs: ab | cd, ac | bd or ad | bc. Fix a word and a split for which both pairs
occur.

- An *arc* is a longest stretch of consecutive ring vertices with colours of one pair, its *type*. The types alternate
  around the ring. A ring edge between two arcs is a *change edge*. Arcs are written as sets, for instance {q, t}.
- A *pattern* joins the change edges two by two; two that are joined form a *chord*. No two chords may *cross*, that is,
  for two chords e, e′ and f, f′ the order around the ring is never e, f, e′, f′. A chord cuts the ring into two parts
  and *separates* two arcs if they lie in different parts. Two arcs are in one *block* if no chord separates them. "The
  block of x" is the block with the arc of x. A *singleton* is a block with one arc only.

In the proofs "pair" is a pair of colours, "arc" is always such a stretch of the ring, and "chord" is a word for two
joined change edges, not for a curve.

All arcs of a block have one type: between two arcs of different type there is an odd number of change edges, so some
chord has exactly one of its edges there. To *swap* some blocks of one type (a *Kempe swap*) means to exchange the two
colours of that type in all their arcs. The result is again a word.

Three facts are used all the time. Let two arcs A, A′ be given; they cut the rest of the ring into two *stretches*.

- **(P1)** *The two arcs next to an arc A are in one block exactly if A is a singleton.*
- **(P2)** *If A and A′ are in one block, every block of the other type lies in one of the two stretches between them.*
- **(P3)** *If A and A′ are in one block and the arc O of the same type is not in it, the whole block of O lies in one
  of the two stretches.*

*Proof.* (P1) Let e and f be the change edges at the ends of A. If the pattern joins e with f, this chord separates A
from all other arcs, and no chord has exactly one of its edges between the two arcs next to A; so these are in one
block. If it joins e with g ≠ f, this chord separates the two arcs next to A. The arc next to g on the side of A is not
A, because g ≠ f. It is in the block of A, because a chord that separates the two would cross the chord e, g. (P2) and
(P3) Let O be an arc that is not in the block of A and A′. Some chord separates O from A. It does not separate A from
A′. So it cuts the ring into a part with A and A′ and a part with O, and the part with O lies in one stretch. Every arc
outside this part is separated from O. So the block of O lies in this part, and in this stretch. ∎

**Lemma 3 (consistency).** Let w be a word of S, and take a split for which both pairs occur in w. Then there is a
pattern of w such that swapping any blocks of one type gives a word of S again.

*Proof.* Let f be a 4-colouring of H that shows w. A *chain* is a connected component of the graph on the vertices of H
whose colours are in one pair of the split. All vertices of an arc are in one chain. Two arcs are *linked* if they are
in one chain. The arcs that belong to one chain form a *class*.

*(i) K fills one side of the ring.* Let D be the union of all vertices of K, all edges at them (without their ends
outside K) and all regions at them. D is open, and it is connected because K is. A point on the boundary of D lies on
one of the triangles at K, but not in D. So it is a vertex outside K or on a side of such a triangle that does not meet
K. By the lists of neighbours in cyclic order these sides are the edges of the ring. So the boundary of D lies on the
ring, and D does not meet the ring. Hence D is a whole side of the ring. No vertex and no edge of H lies in D.

*(ii) Classes do not cross:* if four arcs A₁, O₁, A₂, O₂ follow in this order around the ring, and A₁, A₂ are linked and
O₁, O₂ are linked, then all four are in one chain. *Proof.* Suppose the chains are different. Then there are a path P′
in H from a vertex r₁ of A₁ to a vertex r₃ of A₂ and a path Q′ in H from a vertex r₂ of O₁ to a vertex r₄ of O₂, and
they have no common vertex. All ring vertices have a neighbour in K, and K is connected. So there is a path W from r₁ to
r₃ through K, which runs in D except for its ends. It cuts D into two pieces, D₁ and D₂; on the boundary of one of them,
say D₁, lies r₂, and on that of the other lies r₄. P′ and W together form a closed curve J without self-crossing. J does
not meet D₁ or D₂, because P′ is in H. Near an inner point of W there are only points of W, D₁ and D₂, and both sides of
J come near to it. So D₁ and D₂ are on different sides of J. The points r₂ and r₄ are not on J, so r₂ is on the side of
D₁ and r₄ on the side of D₂. But Q′ joins them and does not meet J. This is impossible.

*(iii) The pattern.* Take the arcs of one type, call it the first. For every class of such arcs let A₁, …, A_n be its
arcs in their order around the ring. For i = 1, …, n join the change edge at the end of Aᵢ with the one at the beginning
of Aᵢ₊₁, where A_{n+1} = A₁. (For n = 1 these are the two ends of A₁.) Every change edge is the end or the beginning of
exactly one arc of the first type, so it is in exactly one chord. No two chords cross: the stretches from Aᵢ to Aᵢ₊₁ of
one class have no arc in common. And by (ii) a different class lies in one of these stretches, so each chord of it has
both its edges there.

The blocks of the first type are the classes. No chord separates two arcs of a class: a chord of the same class cuts off
a stretch without arcs of the class (or, if n = 1, there is nothing to separate), and a chord of another class cuts off
a stretch between two consecutive arcs of that class, which by (ii) contains all of our class or nothing. Two different
classes are separated: the second lies between Aᵢ and Aᵢ₊₁ of the first, and the chord there separates it from the
first. A block of the second type is a union of classes: if a chord separates two arcs O, O′ of the second type, then n
≥ 2 and exactly one of them lies between some Aᵢ and Aᵢ₊₁, so by (ii) they are not linked. (For n = 1 the chord
separates only A₁ from the rest.)

*(iv) The swap.* Let U be a union of blocks of one type, so a union of classes. Exchange the two colours of their type
in all chains that contain an arc of U. This gives a 4-colouring of H: the ends of an edge with colours in one pair are
in one chain, and if the colours of the ends are in different pairs, they stay so. It changes the ring exactly in U,
because an arc outside U is in another chain. So the swapped word is in S. ∎

**How this is used.** To show that no word of a family is in S, it is enough to name a split and to give, for *every*
pattern of every word w of the family, a swap of blocks of one type after which the word extends or lies in a family for
which this is known already. For if w were in S, then by Lemma 3 there would be a pattern for which the new word is in
S, against (S1) or against what is known. All swaps below are of blocks without p.

## 4. Lemma E: words with x₃ = x₅ = … = x_k = a

Let k be odd. We look at words with p, q, t ≠ a and x₃ = x₅ = … = x_k = a. The *labels* are x₄, x₆, …, x_{k−1} (none for
k = 3); they are b, c or d. Give h the colour a. Let **Σ** be the set of colours that v₃ can have if h, v₁, v₂, v₃ are
coloured so that

- v₁ avoids a, t, x₀, x₁; v₂ avoids a, x₁, x₂, v₁; v₃ avoids a, x₂, v₂.

For k = 3 the vertex v₃ also sees p. *This is left out in the definition of Σ.*

**Lemma E.** Such a word extends if one of these holds:

- (a) Σ has at least two colours;
- (b) Σ contains a colour other than p;
- (c) Σ = {s} and some label is s.

*Proof.* The fives v₄ and v₅ both see a (h, and x₃ or x₅) and the label x₄; the fives v₆ and v₇ both see a and x₆; and
so on. Nothing else on the ring matters, but that v_k sees p. Call v₄v₅, v₆v₇, … the *couples*, each with its label, and
the colour of v₃, v₅, v₇, … the *state*. Let σ be the state before a couple with the label e.

- If σ ≠ e, the first five of the couple can get only the third colour (not a, e, σ), and then the second gets σ: *the
  state stays*.
- If σ = e, the first five can get either of the two colours other than a and e, and the second gets the other one: *two
  states are possible*, the two colours other than a and e.

If two states are possible before a couple, then two are possible after it. If neither is e, both stay. If one is e, it
leads to the two colours other than a and e. At the end v_k has to avoid p, and one of two states always does. This
proves (a) and, because of the label s, (c). In case (b) the state s ≠ p is kept, or at some label there are two. For k
= 3 there are no labels, and v₃ needs a colour of Σ other than p, which (a) and (b) give. ∎

*Notation.* A word is written as its *front* p q t x₀ x₁ x₂ x₃ and its *tail* τ = x₄ a x₆ a … x_{k−1} a. τ′ is the tail
after a swap of some labels. "→ E (α, β, γ)" means: the swapped word is as written, with hub a the colours α, β, γ of
v₁, v₂, v₃ are the only possible ones (without regard to p), so Σ = {γ}, and the word extends by Lemma E, by (b) because
γ ≠ p = d, or by (c) where this is said.

## 5. Theorem J: nine families

**Theorem J.** *Let k ≥ 3 be odd and let Fan(k) appear in a minimal counterexample. Then S contains a word of one of the
nine families X0, G1, G2, G3, G4, H1, H2, H3, H4* in this table. (The other five are used in section 6.) The front is
followed by the tail, in which the labels stand between a's.

<!-- BEGIN FAMILIES -->
| Family | p q t x₀ x₁ x₂ x₃ | Labels | Split | Uses | Lemma |
|---|---|---|---|---|---|
| D4 | d c b d b d a | b, c, d | ab \| cd |  | B1 |
| Z | d c b d c d a | b, c, d | ad \| bc | D4 | B2 |
| V2 | d c d b d b a | b, c, d, at least one d | ad \| bc |  | B3 |
| V1 | d c d b c b a | b, c | ab \| cd | V2 | B4 |
| X1 | d c b d c b a | b, c | ac \| bd | V1, Z | B5 |
| X0 | d c b a c b a | b, c | ad \| bc | X1 | B6 |
| G1 | d c d a b d a | b, c, d | ab \| cd |  | J1 |
| G2 | d c d a c d a | b, c, d | ac \| bd |  | J2 |
| G3 | d c d a d b a | b, c | ab \| cd |  | J3 |
| G4 | d c d a d c a | b, c | ac \| bd |  | J4 |
| H1 | d c b a c b a | b, c, d, at least one d | ac \| bd |  | J5 |
| H2 | d c b a d b a | b, c, d, at least one d | ad \| bc |  | J6 |
| H3 | d c b a d b a | b, c | ab \| cd | X0, H1, H2 | J7 |
| H4 | d c b a d c a | b, c | ad \| bc | H3 | J8 |
<!-- END FAMILIES -->

*Proof.* By Lemma 2, S contains a word with x₀ = x₃ = x₅ = … = x_k = a and p, q, t ≠ a. So Lemma E applies. Because x₀ =
a, Σ depends only on t, x₁, x₂. The colours of p, q, t, x₁, x₂ are b, c or d, with p ≠ q, q ≠ t, x₁ ≠ x₂. (x₁ ≠ a
because of x₀, x₂ ≠ a because of x₃.) Name them so that p = d and q = c. Then t is b or d, and there are six choices for
x₁ x₂:

<!-- BEGIN FRONTS -->
| p q t x₁ x₂ | Σ | Extends | Left over |
|---|---|---|---|
| d c b b c | {b} | always |  |
| d c b b d | {b} | always |  |
| d c b c b | ∅ | – | X0, H1 |
| d c b c d | {c} | always |  |
| d c b d b | ∅ | – | H2, H3 |
| d c b d c | {d} | if a label is d | H4 |
| d c d b c | {b} | always |  |
| d c d b d | ∅ | – | G1 |
| d c d c b | {c} | always |  |
| d c d c d | ∅ | – | G2 |
| d c d d b | {d} | if a label is d | G3 |
| d c d d c | {d} | if a label is d | G4 |
<!-- END FRONTS -->

For example d c b d c: v₁ avoids a, b, d, so v₁ = c; v₂ avoids a, d, c, so v₂ = b; v₃ avoids a, c, b, so Σ = {d}. And
d c b c b: v₁ = d, and v₂ would have to avoid a, c, b, d; so Σ = ∅.

If Σ contains a colour other than p = d, the word extends by Lemma E (b). If Σ = {d}, it extends by Lemma E (c) as soon
as a label is d. Words of S do not extend. So the word has one of the three fronts with Σ = {d} and only labels b and c,
or one of the four fronts with Σ = ∅ and any labels. For Σ = ∅ and t = b we put the words with only labels b, c and
those with at least one d in different families. This gives the nine families. ∎

*Two families are a little too large.* The words of G1 and G3 in which all labels are b extend, with hub b: take v₁ = c,
v₂ = a, and v₃, …, v_k = c, d, c, …, c; then v_k = c ≠ d = p. This does no harm, since the lemmas show that no word of
the families is in S. For odd k ≤ 15 no other word of the nine families extends, and every word that the reducer allows
and that does not extend is in them (by program):

<!-- BEGIN COUNTS -->
| k | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---|---|---|---|---|---|---|
| Words allowed | 12 | 36 | 108 | 324 | 972 | 2916 | 8748 |
| of them do not extend | 5 | 16 | 46 | 130 | 370 | 1066 | 3106 |
| Words of the nine families | 7 | 18 | 48 | 132 | 372 | 1068 | 3108 |
<!-- END COUNTS -->

## 6. The 14 lemmas and Theorem O

In every word of a family p = d, q = c, t ≠ a and x₃ = x₅ = … = x_k = a. A swap of blocks of the pair *without* a
changes no a. Of the pair with a only the blocks {x₀}, {x₁} and {x₀, x₁} are swapped, which do not reach x₃, and the arc
R in B4 (together with x₀), J3, J4 and J7; for R the new word is written out.

**The first six** are Lemmas B1 to B6 of the draft L013, section 8.

**Lemma B1 (D4).** *No word* d c b d b d a τ *with labels b, c, d is in S.*
*Proof.* Split ab | cd. Arcs: {p, q}, {t}, {x₀}, {x₁}, {x₂}, then those of the tail, beginning with the ab-arc of x₃.
- (1) If {x₁} is a singleton, swap it: `d c b d a d a τ` → E (c, b, c).
- (2) If its block contains {t}, then {x₀} is a singleton by (P1). Swap it: `d c b c b d a τ` → E (d, c, b).
- (3) Otherwise its block contains an ab-arc after x₂. By (P2) the block of {x₂} lies between x₁ and that arc, so it
  consists of x₂ and perhaps some labels. Swap it: `d c b d b c a τ′` → E (c, d, b). ∎

**Lemma B2 (Z).** *No word* d c b d c d a τ *with labels b, c, d is in S.*
*Proof.* Split ad | bc. Arcs: the ad-arc that ends with p, {q, t}, {x₀}, {x₁}, then the ad-arc that begins with x₂, and
so on. (If no label is b or c, the last one is the arc of p; that changes nothing.)
- (1) If {x₀} is a singleton, swap it: `d c b a c d a τ` → E (d, b, c).
- (2) Otherwise {q, t} and {x₁} are in different blocks by (P1). The block of {x₁} consists of x₁ and perhaps some
  labels b, c. Its swap gives d c b d b d a τ′, a word of D4. ∎

**Lemma B3 (V2).** *No word* d c d b d b a τ *with labels b, c, d, at least one of them d, is in S.*
*Proof.* Split ad | bc. Arcs: the ad-arc that ends with p, {q}, {t}, {x₀}, {x₁}, {x₂}, the ad-arc that begins with x₃
(it is the arc of p if all labels are d), and so on.
- (1) If {x₁} is a singleton, swap it: `d c d b a b a τ` → E (c, d, c).
- (2) If its block contains {t}, then {x₀} is a singleton by (P1). Swap it: `d c d c d b a τ` → E (b, c, d). Here Σ =
  {d} = {p}, but a label is d: case (c).
- (3) Otherwise its block contains an ad-arc after x₂, perhaps that of p, and by (P2) the block of {x₂} consists of x₂
  and perhaps some labels b, c. Swap it: `d c d b d c a τ′` → E (c, b, d). A label is d, since only b and c were
  exchanged: case (c). ∎

**Lemma B4 (V1).** *No word* d c d b c b a τ *with labels b, c is in S.*
*Proof.* If all labels are b (or k = 3), the word extends with hub b: v₁ = a, v₂ = d, and v₃, …, v_k = c, d, c, …, c,
with v_k = c ≠ p. Otherwise let x_{2j+2} be the first label c, j ≥ 1. Split ab | cd. Arcs: {p, q, t}, {x₀}, {x₁}, R =
{x₂, …, x_{2j+1}}, {x_{2j+2}}, and so on; the only cd-arcs after x₁ are single labels c.
- (1) If {x₀} is a singleton, swap it: `d c d a c b a τ` → E (b, d, c).
- (2) Otherwise its block has another ab-arc, and all of these come after x₁.
  - (α) *R is not in the block of {x₀}.* By (P1) {x₁} is not a singleton, and by (P2) its block consists of x₁ and at
    least one label c. Its swap gives d c d b d b a τ′ with a label d, a word of V2.
  - (β) *The block of {x₀} contains R and one more arc.* By (P1) {x₁} is a singleton, and by (P2) the block of
    {x_{2j+2}} consists of labels c. Swap both: again a word of V2.
  - (γ) *The block of {x₀} consists of {x₀} and R.* Swap it. Now p q t x₀ x₁ = d c d a c, x₂ … x_{2j+1} = a b a b … a b,
    x_{2j+2} = c, and the rest is unchanged. With hub a take v₁ = b, v₂ = d, then v₃, …, v_{2j+1} = c, d, …, c, then
    v_{2j+2} = d and v_{2j+3} = b. From there on each couple sees a and a label b or c, as in Lemma E: the state is b,
    or, from the first later label b on, there are two states. Since b ≠ p, the word extends. ∎

**Lemma B5 (X1).** *No word* d c b d c b a τ *with labels b, c is in S.*
*Proof.* Split ac | bd. Arcs: {p}, {q}, {t, x₀}, {x₁}, {x₂}, the ac-arc that begins with x₃, and so on.
- (1) If {x₁} is a singleton, swap it: `d c b d a b a τ` → E (c, d, c).
- (2) If its block contains {q}, then {t, x₀} is a singleton by (P1). Its swap gives d c d b c b a τ, a word of V1.
- (3) Otherwise its block contains an ac-arc after x₂. By (P2) the block of {x₂} consists of x₂ and perhaps some labels
  b. Its swap gives d c b d c d a τ′, a word of Z. ∎

**Lemma B6 (X0).** *No word* d c b a c b a τ *with labels b, c is in S.*
*Proof.* Split ad | bc. Arcs: {x_k, p}, {q, t}, {x₀}, {x₁, x₂}, and then single vertices.
- (1) If the block of {q, t} does not contain {x₁, x₂}, it consists of q, t and perhaps some labels. Swap it:
  `d b c a c b a τ′` → E (b, d, c).
- (2) Otherwise {x₀} is a singleton by (P1). Its swap gives d c b d c b a τ, a word of X1. ∎

**The other eight.** J1 is Lemma B7 of L013, where the family is called Y.

**Lemma J1 (G1).** *No word* d c d a b d a τ *with labels b, c, d is in S.*
*Proof.* Split ab | cd. Arcs: {p, q, t}, {x₀, x₁}, {x₂}, then those of the tail, beginning with the ab-arc of x₃.
- (1) If {x₀, x₁} is a singleton, swap it: `d c d b a d a τ` → E (c, b, c).
- (2) Otherwise its block contains another ab-arc, which comes after x₂. By (P2) the block of {x₂} consists of x₂ and
  perhaps some labels c, d. Swap it: `d c d a b c a τ′` → E (c, d, b). ∎

**Lemma J2 (G2).** *No word* d c d a c d a τ *with labels b, c, d is in S.*
*Proof.* Split ac | bd. Arcs: {p}, {q}, {t}, {x₀, x₁}, {x₂}, then those of the tail, beginning with the ac-arc of x₃.
- (1) If {x₀, x₁} is a singleton, swap it: `d c d c a d a τ` → E (b, c, b).
- (2) If its block contains {q}, then {t} is a singleton by (P1). Swap it: `d c b a c d a τ` → E (d, b, c).
- (3) Otherwise its block contains an ac-arc after x₂. By (P2) the block of {x₂} consists of x₂ and perhaps some labels
  b, d, without t and p. Swap it: `d c d a c b a τ′` → E (b, d, c). ∎

**Lemma J3 (G3).** *No word* d c d a d b a τ *with labels b, c is in S.*
*Proof.* If all labels are b (or k = 3), the word extends with hub b, as said after Theorem J: v₁ = c, v₂ = a, and v₃,
…, v_k = c, d, c, …, c. Otherwise let x_{2j} be the first label c, j ≥ 2. Split ab | cd. Arcs: {p, q, t}, {x₀}, {x₁}, R
= {x₂, …, x_{2j−1}}, {x_{2j}}, and so on; the only cd-arcs after x₁ are single labels c.
- (1) *{x₁} is not in the block of p.* Its block consists of x₁ and perhaps some labels c. Swap it: `d c d a c b a τ′`
  → E (b, d, c).
- (2) *{x₁} is in the block of p and R is a singleton.* Swap R. Now p q t x₀ x₁ = d c d a d, x₂ … x_{2j−1} = a b a b … a
  b, x_{2j} = c, and the rest is unchanged. With hub a take v₁ = c, v₂ = b. Then v₃, …, v_{2j−1} see only a and b, so
  they alternate between c and d; choose them so that v_{2j−1} = c (v₃ may be c or d, because v₂ = b). Then v_{2j} = d
  and v_{2j+1} = b. From there on the state is b, or, from the first later label b on, there are two states, as in Lemma
  E. Since b ≠ p, the word extends.
- (3) *{x₁} is in the block of p and R is not a singleton.* By (P2), used for p and x₁, the block of R does not contain
  {x₀}, so it contains an ab-arc after R. By (P2) the block of {x_{2j}} lies between R and that arc, so it consists of
  labels c. Swap it: `d c d a d b a τ′` → E (b, c, d). Here Σ = {d} = {p}, but the label x_{2j} is now d: case (c). ∎

**Lemma J4 (G4).** *No word* d c d a d c a τ *with labels b, c is in S.*
*Proof.* Split ac | bd. Arcs: {p}, {q}, {t}, {x₀}, {x₁}, R = {x₂, x₃, …} up to the vertex before the first label b,
x_{2j}, or up to x_k if there is no label b; and so on. The only bd-arcs after x₁ are single labels b.
- (1) *{x₁} is not in the block of p.* Its block consists of x₁, perhaps t, and perhaps some labels b. Swap it:
  `d c d a b c a τ′` → E (c, d, b), or, if t is in it, `d c b a b c a τ′` → E (c, d, b).
- (2) *{x₁} is in the block of p and R is a singleton.* Swap R. Now p q t x₀ x₁ = d c d a d, and then a c a c … a c up
  to the end of R. With hub a take v₁ = b, v₂ = c. If there is a label b, then v₃, …, v_{2j−1} see only a and c, so they
  alternate between b and d; choose them so that v_{2j−1} = b (v₃ may be b or d, because v₂ = c). Then v_{2j} sees a, c,
  b, so v_{2j} = d, and v_{2j+1} = c. From there on the state is c, or, from the first later label c on, there are two
  states. Since c ≠ p, the word extends. If R ends with x_k, choose v_k = b ≠ p in the same way (v₃ = b if k = 3).
- (3) *{x₁} is in the block of p and R is not a singleton.* By (P2), used for p and x₁, the block of R contains neither
  {q} nor {x₀}, so it contains an ac-arc after R; in particular there is a label b. By (P2) the block of {x_{2j}} lies
  between R and that arc, so it consists of labels b. Swap it: `d c d a d c a τ′` → E (c, b, d). Here Σ = {d} = {p}, but
  the label x_{2j} is now d: case (c). ∎

**Lemma J5 (H1).** *No word* d c b a c b a τ *with labels b, c, d, at least one of them d, is in S.*
*Proof.* Split ac | bd. Arcs: {p}, {q}, {t}, {x₀, x₁}, {x₂}, then those of the tail, beginning with the ac-arc of x₃.
- (1) *{x₂} is in the block of t.* Then {x₀, x₁} is a singleton by (P1). Swap it: `d c b c a b a τ` → E (d, c, d). Here
  Σ = {d} = {p}, but a label is d, since the labels are unchanged: case (c).
- (2) *{x₂} is in neither the block of t nor that of p.* Its block consists of x₂ and perhaps some labels b, d. Swap it:
  `d c b a c d a τ′` → E (d, b, c).
- (3) *{x₂} is in the block of p and not in that of t.* By (P3), used for p and x₂, the block of {t} lies between p and
  x₂, where {t} is the only bd-arc. So {t} is a singleton. Swap it: `d c d a c b a τ` → E (b, d, c). ∎

**Lemma J6 (H2).** *No word* d c b a d b a τ *with labels b, c, d, at least one of them d, is in S.*
*Proof.* Split ad | bc. Arcs: the ad-arc that ends with p, {q, t}, {x₀, x₁}, {x₂}, then those of the tail, beginning
with the ad-arc of x₃.
- (1) *{x₂} is not in the block of {q, t}.* Its block consists of x₂ and perhaps some labels b, c. Swap it:
  `d c b a d c a τ′` → E (c, b, d). Here Σ = {d} = {p}, but a label is d, since only b and c were exchanged: case (c).
- (2) *Otherwise* {x₀, x₁} is a singleton by (P1). Swap it: `d c b d a b a τ` → E (c, d, c). ∎

**Lemma J7 (H3).** *No word* d c b a d b a τ *with labels b, c is in S.*
*Proof.* Split ab | cd. Arcs: {p, q}, {t, x₀}, {x₁}, R = {x₂, x₃, …} up to the vertex before the first label c, x_{2j},
or up to x_k if there is no label c; and so on. The only cd-arcs after x₁ are single labels c.
- (1) *{x₁} is not in the block of p.* Its block consists of x₁ and perhaps some labels c. Its swap gives
  d c b a c b a τ′. If a label was swapped, it is now d and the word is in H1. Otherwise the word is in X0.
- (2) *{x₁} is in the block of p and R is a singleton.* Swap R. Now p q t x₀ x₁ = d c b a d, and then a b a b … a b up
  to the end of R. With hub a take v₁ = c, v₂ = b. If there is a label c, then v₃, …, v_{2j−1} alternate between c and
  d; choose them so that v_{2j−1} = c (v₃ may be c or d, because v₂ = b). Then v_{2j} = d and v_{2j+1} = b. From there
  on the state is b, or, from the first later label b on, there are two states. Since b ≠ p, the word extends. If R ends
  with x_k, choose v_k = c ≠ p in the same way (v₃ = c if k = 3).
- (3) *{x₁} is in the block of p and R is not a singleton.* By (P2), used for {p, q} and x₁, the block of R does not
  contain {t, x₀}, so it contains an ab-arc after R; in particular there is a label c. By (P2) the block of {x_{2j}}
  lies between R and that arc, so it consists of labels c. Its swap gives d c b a d b a τ′ with a label d, a word of H2.
  ∎

**Lemma J8 (H4).** *No word* d c b a d c a τ *with labels b, c is in S.*
*Proof.* Split ad | bc. Arcs: {x_k, p}, {q, t}, {x₀, x₁}, {x₂}, and then single vertices.
- (1) *{x₂} is not in the block of {q, t}.* Its block consists of x₂ and perhaps some labels. Its swap gives
  d c b a d b a τ′ with labels b, c, a word of H3.
- (2) *Otherwise* {x₀, x₁} is a singleton by (P1). Swap it: `d c b d a c a τ` → E (c, b, d) or (c, d, b). Here v₁ = c,
  and v₂ may be b or d. So Σ = {b, d}, and the word extends by Lemma E (a). ∎

*There is no circle.* The table in section 5 names for every family those its lemma uses ("Uses"), and they all stand
above it.

**Theorem O.** *For every odd k ≥ 3, Fan(k) does not appear in a minimal counterexample.*

*Proof.* If it did, S would contain a word of one of the nine families, by Theorem J. By Lemmas B6 and J1 to J8 it
contains none. ∎

So 2, 324 and 622 are not in a minimal counterexample. For 2 the lemma L003 has a proof already, and L012 has one for
324. For 622 there was only a candidate in L013, a list with 106 things to check by the column "List" and 154 by "Word
by word".

## 7. An example: k = 5

*The reducer.* For k = 5 (configuration 324) the vertex set M is h, v₁, v₃, v₅, x₀, x₃, x₅, and v₂, v₄ are deleted:

```
      t ------ v1 ------ v2 ------ v3 ------ v4 ------ v5 --- p          h - v1 - x0
              *         del       *         del       *                  h - v3 - x3      contracted
          x0*      x1        x2        x3*       x4        x5*           h - v5 - x5
```

So S has a word p q t a x₁ x₂ a x₄ a with p, q, t ≠ a. There are 36 such words, 12 fronts with 3 labels x₄. By the table
of Theorem J 18 are left over: X0 and H3, H4, G3, G4 have two words each (x₄ = b, c), H1 and H2 one (x₄ = d), G1 and G2
three.

*One word.* Take d c b a d c a c a, the word of H4 with x₄ = c:

| p | q | t | x₀ | x₁ | x₂ | x₃ | x₄ | x₅ |
|---|---|---|---|---|---|---|---|---|
| d | c | b | a | d | c | a | c | a |

*It does not extend.* p, q, t have the colours d, c, b, so h must have a. Then v₁ avoids a, b, d and is c. v₂ avoids a,
d, c and is b. v₃ avoids a, c, b and is d. v₄ avoids a, c, d and is b. v₅ avoids a, c, b and must be d; but p = d.

*Suppose it is in S.* Lemma J8 takes the split ad | bc. Its arcs are {x₅, p}, {q, t}, {x₀, x₁}, {x₂}, {x₃}, {x₄}, so
there are 6 change edges, and 5 patterns. For one of them all swaps of blocks of one type stay in S. The column "Case"
is that of Lemma J8.

<!-- BEGIN PATTERNS -->
| Blocks of type ad | Blocks of type bc | Case | Swap | New word |
|---|---|---|---|---|
| {p, x₀, x₁, x₃, x₅} | {q, t} {x₂} {x₄} | 1 | {x₂} | d c b a d b a c a |
| {p, x₀, x₁, x₅} {x₃} | {q, t} {x₂, x₄} | 1 | {x₂, x₄} | d c b a d b a b a |
| {p, x₅} {x₀, x₁, x₃} | {q, t, x₄} {x₂} | 1 | {x₂} | d c b a d b a c a |
| {p, x₃, x₅} {x₀, x₁} | {q, t, x₂} {x₄} | 2 | {x₀, x₁} | d c b d a c a c a |
| {p, x₅} {x₀, x₁} {x₃} | {q, t, x₂, x₄} | 2 | {x₀, x₁} | d c b d a c a c a |
<!-- END PATTERNS -->

In case 2 the new word is d c b d a c a c a, and it extends: h = a, and v₁, …, v₅ = c, d, b, d, b. In the figure:

```
      t=b ---- v1=c ---- v2=d ---- v3=b ---- v4=d ---- v5=b --- p=d       h = a,  q = c
          x0=d ---- x1=a ---- x2=c ---- x3=a ---- x4=c ---- x5=a
```

In case 1 the new word is one of the two words of H3 for k = 5, and Lemma J7 goes on with the split ab | cd. The next
table follows *every* pattern of every word that is reached. One row stands for all patterns for which the lemma takes
the same swap, and "Patterns" says how many these are. The words of the last column "Then: in …" are treated further
down. At the end all words are led to words that extend. So d c b a d c a c a is not in S. For one word this takes many
rows; the lemmas say the same for all words of all lengths. **This table is an illustration, not a list in the sense of
L012**, and it is not counted.

<!-- BEGIN EXAMPLE -->
| Word | Family | Split | Patterns | Swap | New word | Then |
|---|---|---|---|---|---|---|
| d c b a d c a c a | H4 | ad / bc | 2 | x₂ | d c b a d b a c a | in H3 |
| d c b a d c a c a | H4 | ad / bc | 1 | x₂, x₄ | d c b a d b a b a | in H3 |
| d c b a d c a c a | H4 | ad / bc | 2 | x₀, x₁ | d c b d a c a c a | hub a, v = c, d, b, d, b |
| d c b a d b a c a | H3 | ab / cd | 2 | x₁ | d c b a c b a c a | in X0 |
| d c b a d b a c a | H3 | ab / cd | 1 | x₁, x₄ | d c b a c b a d a | in H1 |
| d c b a d b a c a | H3 | ab / cd | 1 | x₄ | d c b a d b a d a | in H2 |
| d c b a d b a c a | H3 | ab / cd | 1 | x₂, x₃ | d c b a d a b c a | hub a, v = c, b, c, d, b |
| d c b a d b a b a | H3 | ab / cd | 1 | x₁ | d c b a c b a b a | in X0 |
| d c b a d b a b a | H3 | ab / cd | 1 | x₂, x₃, x₄, x₅ | d c b a d a b a b | hub a, v = c, b, c, d, c |
| d c b a c b a c a | X0 | ad / bc | 2 | q, t | d b c a c b a c a | hub a, v = b, d, c, d, b |
| d c b a c b a c a | X0 | ad / bc | 2 | x₀ | d c b d c b a c a | in X1 |
| d c b a c b a c a | X0 | ad / bc | 1 | q, t, x₄ | d b c a c b a b a | hub a, v = b, d, c, d, c |
| d c b a c b a d a | H1 | ac / bd | 5 | x₂ | d c b a c d a d a | hub a, v = d, b, c, b, c |
| d c b a c b a d a | H1 | ac / bd | 2 | x₂, x₄ | d c b a c d a b a | hub a, v = d, b, c, d, c |
| d c b a c b a d a | H1 | ac / bd | 5 | x₀, x₁ | d c b c a b a d a | hub a, v = d, c, d, b, c |
| d c b a c b a d a | H1 | ac / bd | 2 | t | d c d a c b a d a | hub a, v = b, d, c, b, c |
| d c b a d b a d a | H2 | ad / bc | 1 | x₂ | d c b a d c a d a | hub a, v = c, b, d, b, c |
| d c b a d b a d a | H2 | ad / bc | 1 | x₀, x₁ | d c b d a b a d a | hub a, v = c, d, c, b, c |
| d c b a c b a b a | X0 | ad / bc | 2 | q, t | d b c a c b a b a | hub a, v = b, d, c, d, c |
| d c b a c b a b a | X0 | ad / bc | 2 | x₀ | d c b d c b a b a | in X1 |
| d c b a c b a b a | X0 | ad / bc | 1 | q, t, x₄ | d b c a c b a c a | hub a, v = b, d, c, d, b |
| d c b d c b a c a | X1 | ac / bd | 2 | t, x₀ | d c d b c b a c a | in V1 |
| d c b d c b a c a | X1 | ac / bd | 2 | x₁ | d c b d a b a c a | hub a, v = c, d, c, d, b |
| d c b d c b a c a | X1 | ac / bd | 1 | x₂ | d c b d c d a c a | in Z |
| d c b d c b a b a | X1 | ac / bd | 5 | t, x₀ | d c d b c b a b a | in V1 |
| d c b d c b a b a | X1 | ac / bd | 5 | x₁ | d c b d a b a b a | hub a, v = c, d, c, d, c |
| d c b d c b a b a | X1 | ac / bd | 3 | x₂ | d c b d c d a b a | in Z |
| d c b d c b a b a | X1 | ac / bd | 1 | x₂, x₄ | d c b d c d a d a | in Z |
| d c d b c b a c a | V1 | ab / cd | 2 | x₁, x₄ | d c d b d b a d a | in V2 |
| d c d b c b a c a | V1 | ab / cd | 2 | x₀ | d c d a c b a c a | hub a, v = b, d, c, d, b |
| d c d b c b a c a | V1 | ab / cd | 1 | x₀, x₂, x₃ | d c d a c a b c a | hub a, v = b, d, c, d, b |
| d c b d c d a c a | Z | ad / bc | 2 | x₁ | d c b d b d a c a | in D4 |
| d c b d c d a c a | Z | ad / bc | 1 | x₁, x₄ | d c b d b d a b a | in D4 |
| d c b d c d a c a | Z | ad / bc | 2 | x₀ | d c b a c d a c a | hub a, v = d, b, c, d, b |
| d c d b c b a b a | V1 | none | – | none | it extends itself | hub b, v = a, d, c, d, c |
| d c b d c d a b a | Z | ad / bc | 2 | x₁ | d c b d b d a b a | in D4 |
| d c b d c d a b a | Z | ad / bc | 1 | x₁, x₄ | d c b d b d a c a | in D4 |
| d c b d c d a b a | Z | ad / bc | 2 | x₀ | d c b a c d a b a | hub a, v = d, b, c, d, c |
| d c b d c d a d a | Z | ad / bc | 1 | x₁ | d c b d b d a d a | in D4 |
| d c b d c d a d a | Z | ad / bc | 1 | x₀ | d c b a c d a d a | hub a, v = d, b, c, b, c |
| d c d b d b a d a | V2 | ad / bc | 2 | x₀ | d c d c d b a d a | hub a, v = b, c, d, b, c |
| d c d b d b a d a | V2 | ad / bc | 2 | x₁ | d c d b a b a d a | hub a, v = c, d, c, b, c |
| d c d b d b a d a | V2 | ad / bc | 1 | x₂ | d c d b d c a d a | hub a, v = c, b, d, b, c |
| d c b d b d a c a | D4 | ab / cd | 5 | x₀ | d c b c b d a c a | hub a, v = d, c, b, d, b |
| d c b d b d a c a | D4 | ab / cd | 5 | x₁ | d c b d a d a c a | hub a, v = c, b, c, d, b |
| d c b d b d a c a | D4 | ab / cd | 3 | x₂ | d c b d b c a c a | hub a, v = c, d, b, d, b |
| d c b d b d a c a | D4 | ab / cd | 1 | x₂, x₄ | d c b d b c a d a | hub a, v = c, d, b, c, b |
| d c b d b d a b a | D4 | ab / cd | 2 | x₀ | d c b c b d a b a | hub a, v = d, c, b, d, c |
| d c b d b d a b a | D4 | ab / cd | 2 | x₁ | d c b d a d a b a | hub a, v = c, b, c, d, c |
| d c b d b d a b a | D4 | ab / cd | 1 | x₂ | d c b d b c a b a | hub a, v = c, d, b, d, c |
| d c b d b d a d a | D4 | ab / cd | 5 | x₀ | d c b c b d a d a | hub a, v = d, c, b, c, b |
| d c b d b d a d a | D4 | ab / cd | 5 | x₁ | d c b d a d a d a | hub a, v = c, b, c, b, c |
| d c b d b d a d a | D4 | ab / cd | 3 | x₂ | d c b d b c a d a | hub a, v = c, d, b, c, b |
| d c b d b d a d a | D4 | ab / cd | 1 | x₂, x₄ | d c b d b c a c a | hub a, v = c, d, b, d, b |
<!-- END EXAMPLE -->

## 8. Even k: what was tried

**Nothing is proved here for general even k.** The later draft [L017](draft-L017-even-fans.md) proves for every even
k ≥ 8, so also for 633 (k = 8), that Fan(k) is not in a minimal counterexample. It uses the merge {x₀, x₃, x₅, …,
x_{k−3}}, {p, x_{k−1}} named below and a proof by 113 cases that a program has checked. For k = 4 and 6 the drafts
L012 (24) and L013 (567) have lists. What follows is the record of what was tried before. The repository named at
the head reports a proof for all n = k + 3, also for odd n; it was not built or checked here.

*Rounds.* A word is *settled in round* n if it has a split for which every pattern has a swap of blocks of one type to a
word that extends or is settled in a round before n. A word that is settled is not in S, by Lemma 3 and (S1). **"Not
found" and "not settled" are not "does not exist":** they hold only for the reducers, helper words and swaps that were
tried.

**The reducer of Lemma 2 for even k.** As said after Lemma 2, S contains a word with x₀ = x₃ = x₅ = … = x_{k−1} = a and
p, q, t ≠ a, and x_k is free but for the colours a and p. (An earlier version of this text set this reducer aside
because p could have the colour of the hub. That was wrong.) What is lost against odd k is Lemma E: v_k now sees x_k,
which need not be a. The table counts the words that do not extend, up to renaming the colours. *Words of the form* are
those with p, q, t ≠ a and x₃ = x₅ = … = x_{k−1} = a, the form that sections 4 to 6 use on the way for odd k.

<!-- BEGIN EVEN -->
| k | 4 | 6 | 8 | 10 |
|---|---|---|---|---|
| Words left over | 13 | 34 | 92 | 256 |
| Not settled, only words of the form on the way | 5 | 14 | 30 | 62 |
| Largest round of the others | 6 | 5 | 5 | 5 |
| Not settled, any words on the way | 0 | 0 | 0 | 0 |
| Largest round | 4 | 7 | 8 | 9 |
<!-- END EVEN -->

So with words of the form alone, and one-type swaps, some words stay open for each of these k. With any words on the way
none does. This is a computation for these k alone, not a proof in words, and the number of rounds has grown at every
step so far. Whether the reducer works for every even k is open here. `src/test_odd_fans.py` computes the table (k = 10
with the option `even 10`, about ten minutes).

What follows now comes from search programs that are not in the repository and is not checked by any program here.

- *The reducer of Theorem U of L013 for even k* ({t, x₁}, {x₂, x₄, …, x_k}, edge q–x₂): the largest round of its words
  is 4, 4, 6, 8 for k = 4, 6, 8, 10. It grows, so no fixed number of layers is in sight.
- *Merge {t, x₁}, {x₂, x₄, …, x_{k−2}}, {p, x_{k−1}}, edge q–x₂:* 6, 12, 24 and 48 words are left over for k = 6, 8, 10,
  12, with largest rounds 4, 5, 5, 6. An attempt at a proof by hand with three helper families broke down: one helper
  does not follow from the others in one step.
- *Merge {x₀, x₃, x₅, …, x_{k−3}}, {p, x_{k−1}}, edges q–x₃ and p–x₃.* This is what the page of the outside
  repository draws for odd n ≥ 11, that is, even k ≥ 8. If only words with x₃ = x₅ = … = x_{k−3} are used on the
  way, all words left over fall in at most 10 rounds, for k = 8, 10, 12 and 14 alike. With swaps of both types at
  once 8 rounds are enough for k = 8 and 10, the number that the page gives. This is the reducer of
  [L017](draft-L017-even-fans.md), which proves the statement for all even k ≥ 8 with it.
- *Searches for a reducer with few rounds* for k = 8: among merges with added edges (no new vertices) that contain x₂ =
  x₄ = x₆, or x₃ = x₅, or x₄ = x₆, none was found that leaves only words of at most 4 rounds; some leave words of at
  most 5. For k = 10 these searches were stopped by their time limit without an answer.

*Odd k, other ways.* The families Qx and Qd of L013, section 8, are not used here. Whether they meet S for all odd k was
not proved, and it no longer matters for the fans with odd k.

## 9. Programs

`python -m src.check_odd_fans` and `python -m src.test_odd_fans`. Both take a larger k as an option
(`python -m src.check_odd_fans 15`).

**What is read from this text, and what is not.** Read and compared are the tables between the marks `BEGIN` and `END`,
except the figure of Fan(5); the claims "→ E (…)" in the proofs of the 14 lemmas; in this section the numbers of
patterns, of divisions, of pairs of a word and a pattern up to k = 13, and of false changes; and that the files named
exist. *Everything else is not read.* The conditions of the cases, which block is swapped, the split and the words in
the sentence of a lemma, the colourings written out in B4, J3, J4 and J7, and what is said of (∗), Lemmas 1 to 3 and
Lemma E stand in the program as a copy made by hand. **So a false change of the prose is accepted.** The third reader
made 39 false changes of this text on copies. The 35 in places that the normal run does not read were accepted, among
them (P1), Lemma E (b) and Lemma E (c) turned into their contrary, "every k" in Theorem O, "proved" for even k, a wrong
split in B1 and wrong colourings in B4 and J3. The 4 in places that are read were refused. (This was repeated for this
version, with the same result.) So the programs show that the proofs *as copied there* are right for the k looked at.
That the copy says the same as the text has to be compared by a reader.

Results of 2026-12-25:

- **Section 2**, for every k looked at: the circuits in the proof of Lemma 1 are carried out for all i, j on the cyclic
  lists of neighbours, with the vertices named on the two sides; the sides of the triangles at K that do not meet K are
  the ring; the edges contracted in Lemma 2 form a tree on M. That T is as said in (∗) and the topology are not checked.
- **Section 3**: (P1), (P2) and (P3) for all 625 patterns with at most 14 arcs, and the pairing in step (iii) of Lemma 3
  for all 625 divisions of up to 7 arcs of the first type into classes that do not cross: the chords do not cross, the
  blocks of the first type are the classes, and those of the second are unions of classes.
- **Section 5**: the tables FRONTS and FAMILIES are read from this text. All words that the reducer allows are listed
  for odd k from 3 to 13: what does not extend is in the nine families, these are exactly the words that the proof
  leaves over, and just the two named words of G1 and G3 extend, by the colouring given. "Extends" is computed along the
  path of fives, and for k ≤ 9 also by trying all colours on the graph.
- **Section 6**: all 14 proofs are followed for odd k from 3 to 13 in 500623 pairs of a word and a pattern. "Followed"
  means: the program finds the case by its copy of the conditions; it takes the block that the copy names; it has to be
  a singleton where the text says so, and it must not contain what the text excludes; the new word, its front and the
  colours in "→ E" have to be those printed here, with no other colours of v₁, v₂, v₃; in the cases with R and with hub
  b the colouring described has to fit, and after it one state or two; or the new word has to be in the family named.
  The arguments with (P1) to (P3) are not followed, only what they claim is tested.
- **Section 7**: the two tables of the example are computed.
- **Second ways** (`src/test_odd_fans.py`), odd k ≤ 11: with the graph and the test "extends" of L012 and L013 and
  patterns made in another way, every pattern of every word has a one-type swap to a word that extends or lies in an
  earlier family; Theorem J again; the merge {x₀, x₃, …, x_k} with the edge q–x₀ is drawable and safe by Lemma C of
  L004, as in L013; for k ≥ 5 it is the merge that the page of the outside repository draws, compared with a copy by
  hand of what the script of the page does, not with the page itself.
- **Section 8**: the table EVEN for k = 4, 6, 8, and with the option `even 10` for k = 10; that the reducer is drawable
  and safe there, as above. The rest of section 8 is not checked.
- **Damage** (`src/test_odd_fans.py`), with k ≤ 7: 13 false changes of the program and 946 false changes of this text
  (rows, fronts, splits, uses, colours, counts and claims, all in places that are read) are refused.
- With the option 15 `src/check_odd_fans.py` found nothing wrong either: 3814983 pairs of a word and a pattern for odd k from
  3 to 15. The program from which it was made had reported the same number. The column k = 15 of the table of
  counts in section 5 is compared only with this option; without it, a false number there is accepted.

**By hand only:** everything for k > 15, that is, the general proof; (S1), Lemma 1 as a statement on T, Lemma 2, Lemma 3
but for its step (iii), Lemma E as a general statement; (∗) is quoted. Section 8 but for its table, and what is said of
the outside repository, but for its merge, are reports.

## Record

- The reducer was found by a search for reducers whose words fall in few rounds for k = 5, 7, 9, not by thought. That
  the page of the outside repository draws the same merge was noticed later.
- **Errors made and corrected before this text.** (1) It was said that the words that do not extend are *exactly* those
  of the nine families. False: the words of G1 and G3 with all labels b extend. The program had tested one inclusion
  only. (2) For k = 3 the set Σ was defined with v₃ ≠ p; then three rows of the table of fronts and the claim Σ = {b, d}
  in Lemma J8 were false. No conclusion was wrong. (3) "The state stays to the end" in B4, J3, J4 and J7 is false if a
  later label is that state; then there are two states. (4) (P1) was cited from a text whose proof of it was incomplete;
  the proof here is that of L013. (5) That the outside repository uses the same reducer was at first only guessed, and
  that its reducer for even k is the third one of section 8 was overlooked.
- **New in this text:** Lemmas 1 to 3 with their proofs, so that L007, L010, L012 and Lemma F of L013 are not needed;
  (P3), which case (3) of J5 uses (it had been used there without being named); (P1) in place of (P2) as the reason why
  the arc between two arcs of one block is a singleton; the example.
- **Faults of the programs, found while they were written.** The option for k = 15 first ended with a program error after all
  steps had passed, because the table of counts had no column for it; it was run again after the repair. The damage test
  once left out the changes of one claim, whose line was broken in two; the comparison of its number with this text showed
  that.
- **Third reading.** Each finding was tested before anything was changed, and none was rejected. (1) *False:* the
  remarks after Lemma 2 and in section 8 that for even k the vertex p might have the colour of the hub. The edge hp
  becomes an edge at m for even k too. The reducer had been set aside for this wrong reason; it is now looked at in
  section 8. The reader had counted 13, 34 and 92 words left over for k = 4, 6, 8, and 5, 14 and 30 of them not settled
  with words of the form; a second program gives the same. New is that with any words on the way none is left; the
  reader's program, changed for this, gives the same for k = 4 and 6. (2) Section 9 read as if the programs compared the
  proofs with the text. It now says what is read, and that false changes elsewhere are accepted; the head of
  `src/check_odd_fans.py` says it too. (3) That T has no parallel edges was given as a part of (2.1). It is a
  consequence; the proof is added. (4) R was the ring and an arc, B a block, an arc and a part of names, "pair" had
  three meanings, and "with hub b" and "Kempe swap" were not defined. Now R is only the arc in B4, J3, J4 and J7; joined
  change edges are a chord; v₄v₅, v₆v₇, … are couples. (5) Comments in the two programs named statements of an older
  text. (6) It was not said that the column k = 15 of the table of counts is compared only with the option 15. (7) It
  was not said that the page of the outside repository reports n = 6, 7 and 9 as checked one at a time and calls its
  result "believed to be a new result", nor that the test of its merge uses a copy by hand.
