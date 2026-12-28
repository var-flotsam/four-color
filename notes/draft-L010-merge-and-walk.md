# L010 — Reducibility proofs by a merge, a colouring rule and a few Kempe steps

**Status:** draft (hand proofs; the finite steps are checked by computer, see section 12; not adopted; not
formalized). Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* One reader went through an earlier version and refuted no proof, but asked for corrections. A second
reader read the whole text, refuted nothing, and asked for 14 more corrections; they are taken in, see "Record"
at the end. The proofs for odd d after Theorem A and after Theorem B were written after that second reading; they
were read once more by hand, with no gap found. The wording of the corrections has been read by nobody else.
Section 9 was written by the second
reader and gone through once more by hand when it was put into this file.

**What it rests on.** The adopted L004 (Lemma C) and the **draft** L007 (Lemmas 1 and 5 and Theorem 1 for all
proofs; Lemmas 8 and 10 for the lists), and through them two statements, (2.1) and (3.3), and the definitions of
configuration, "appears", free completion and minimal counterexample of Robertson, Sanders, Seymour and Thomas
(RSST), *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997). The paper was not opened when this draft was
written: the statements are taken as L004 quotes them, the definitions were given from memory. Automated readers
compared them with the paper on 2026-12-28 and found no difference that a proof depends on; no person has, as far
as we know. Section 9 shows how L007 can be replaced by two facts of the draft L009 and a page of proof. Everything
else that is used is proved here. The words used in the table are explained in section 1.

**It may rest on L021 instead.** The later draft [L021](draft-L021-one-foundation.md) proves (S1), (S2), (S3), Lemma
C and what is said below on windows and fans from (2.1) alone. With it neither L004 nor L007 nor (3.3) is needed, nor
is section 9 with L009. Sections 2 to 7 would stay word for word; section 5 of L021 names the paragraphs that would
change. Nothing in this text has been changed for it.

**Prior work.** The public repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence)
reported earlier, as checked by the Lean kernel, that certain families of configurations are reducible for every size
from a stated one on. Nine of the 14 configurations here belong to families there: 12, 21, 24, 27, 38, 48, 82, 344 and
383. The families are named under "Prior work" in L021 and described in [outside-families.md](outside-families.md).
Besides, **the whole of Theorem A** is there for every size, as the case of an even hub of `Wheels.reducible_one`
(`lean/Extras/Wheels`), credited there to Winn (1938); see section 5 of that note. The paper was not opened here.
Whether the smallest members are within the range stated there was not looked up; its reducers were not compared with
the merges here, and its proofs were not built or judged.

| Section | Configurations | Form of the proof | Separate things to check |
|---|---|---|---|
| 2, Theorem A (free parameter) | 21; 12 with a short list | words; 12: words and 13 lines | 17; 27 |
| 3, Theorem B (free parameter) | 82; 38 with a short list | words; 38: words and 9 lines | 28; 33 |
| 4, Theorem C | 92, 93; 45, 46 with short lists | words; 45: 26 lines, 46: 19 lines | 30, 30; 50, 43 |
| 5, Theorem D | 383 and 344, both with short lists | words; 383: 27 lines, 344: 23 lines | 59; 55 |
| 6 | 24, 27, 48 | colouring rule in words, then a list of 36, 38, 33 lines | 50, 52, 49 |
| 7 | 350 | colouring rule and two common swaps in words, then 32 lines | 58 |

The draft [L011](draft-L011-hubs.md) goes on from here: with the tools of section 1 it proves 105, 107, 108 and 396 in
words. For 24, 27, 38, 45, 46, 48, 344, 349, 350 and 383 the draft [L012](draft-L012-added-edges.md) has proofs with
fewer things to check by its first count, though word by word only for 24. They use added edges or lemmas on parts and
so rest on more, also on the draft L008. (349 is only a candidate here.) The draft
[L014](draft-L014-two-fronts-and-tables.md) has one more theorem in words, with a free parameter, which settles 45, 46,
92 and 93 without the lists used here, but for one window for 45 and 46, and also 70, 71, 72, 107 and 108. The draft
[L019](draft-L019-rows-of-fives.md) treats 344 in words, and 24, 27 and 38 by tables, as members of families with a hub
of any size; it does not use this draft.

These are 14 configurations. Only 21, 82, 92 and 93 are free of lists. **The lists of the other ten are tables,
not arguments in words**; they are short because of three families of swaps that need no look at patterns. In
most results only a few constant colourings do not extend. In Theorem C it is 45 of 122 for 92 and 93, and 18 of
41 for 45 and 46; there the argument treats most of them together. 349 has a proof of the same kind as 350, but
with 64 things to check, so it is a candidate (section 8).

*How things are counted.* One for each pair of merged positions or pair across two merged blocks (safety of the
merge), one for each case of a colouring rule, one for each case of a Kempe step and one more if a new colouring
has to be checked there, one for each line of a list. A swap that is settled in words for several entries of a
list at once is one thing, however many lines of the list show it: in section 7, 17 lines are marked "common
swap", but they are only 6 things, two swaps for each of three kinds of words. The breakdown stands at each
result. The tools of section 1 are read once and not counted (about eight more things). The number of lines and
of safety pairs is computed, the rest is counted by hand.

The numbers that are computed, for the 14 configurations and three more files (the candidates 349 and 3, and the
earlier list for 105, which has a proof in words by now, section 8) (colourings up to
renaming the colours; "left over by the words": the constant colourings that the argument in words does not
settle, which are the entries of the list without the mark "helper"):

<!-- BEGIN TABLE -->
| Configuration | Ring | Pairs for safety | Constant colourings | Not extending | Left over by the words | Entries of the list | Lines | Common swaps |
|---|---|---|---|---|---|---|---|---|
| 21 | 11 | 10 | 81 | 5 | 0 | 0 | 0 | 0 |
| 12 | 9 | 6 | 27 | 3 | 2 | 4 | 13 | 0 |
| 82 | 11 | 15 | 81 | 5 | 0 | 0 | 0 | 0 |
| 38 | 9 | 10 | 27 | 3 | 2 | 3 | 9 | 0 |
| 92 | 12 | 21 | 122 | 45 | 0 | 0 | 0 | 0 |
| 93 | 12 | 21 | 122 | 45 | 0 | 0 | 0 | 0 |
| 45 | 10 | 15 | 41 | 18 | 4 | 6 | 26 | 0 |
| 46 | 10 | 15 | 41 | 18 | 3 | 5 | 19 | 0 |
| 383 | 12 | 21 | 122 | 16 | 5 | 6 | 27 | 0 |
| 344 | 10 | 15 | 41 | 7 | 4 | 6 | 23 | 0 |
| 24 | 8 | 10 | 14 | 3 | 3 | 11 | 36 | 0 |
| 27 | 9 | 10 | 27 | 7 | 7 | 11 | 38 | 0 |
| 48 | 10 | 10 | 41 | 6 | 6 | 8 | 33 | 0 |
| 350 | 11 | 15 | 81 | 12 | 12 | 12 | 32 | 17 |
| 349 (candidate) | 11 | 15 | 81 | 12 | 12 | 12 | 38 | 12 |
| 105 (earlier list) | 11 | 15 | 81 | 15 | no rule written | 15 | 55 | 0 |
| 3 (candidate) | 8 | 6 | 18 | 13 | no rule written | 16 | 42 | 0 |
<!-- END TABLE -->

## 1. Setting and tools

**Graphs.** Two vertices joined by an edge are *adjacent*, or *neighbours*. The *degree* of a vertex is the
number of edges at it. A *path* is a sequence of different vertices, each adjacent to the next. A *circuit* is a
path with at least three vertices whose last vertex is also adjacent to the first, together with that edge. A
*plane graph* is a graph drawn in the plane without crossing edges; the drawing cuts the plane into *regions*.
It is a *triangulation* if every region, also the unbounded one, is bounded by a circuit of three edges, a
triangle. A *4-colouring* gives every vertex one of the colours a, b, c, d such that neighbours have different
colours.

A *minimal counterexample* to the Four Colour Theorem is, as in RSST and in the draft L009, a plane graph T
without loops (edges from a vertex to itself) that has no 4-colouring and for which the number of vertices plus
the number of edges is as small as possible. Consequently every plane graph without loops that has fewer
vertices and no more edges has a 4-colouring. By RSST's (2.1), which is about this definition, T is a
triangulation.

**Configurations.** A *configuration* K is a connected plane graph, given with a degree for each of its
vertices. (RSST ask some more conditions, which make the free completion below exist and be unique. All K in
this text are among the 633 or are described together with their free completion.) It *appears* in T if T
contains a copy of K in which two vertices are adjacent exactly if they are in K, the bounded regions of K are
regions of T, and every vertex has in T its given degree. To prove K *reducible* is to prove that it does not
appear in a minimal counterexample. The *free completion* S₀ of K adds a circuit around it, the *ring*, with
vertices 1, …, r, so that every vertex of K has its given degree and all regions inside the ring are triangles.
In all cases below r ≥ 6, and the only edges between two ring vertices are the r edges of the ring; L004 and
L007 use this. If K appears in T, every vertex of S₀ has an *image* in T: a vertex of K has itself in the copy,
and a ring vertex has a vertex of T outside K. Different ring vertices may have the same image. We say that a
vertex of K *sees* the ring vertices adjacent to it. A *five*, *six*, … is a vertex of K of that degree. A *hub*
is a vertex h of K that sees no ring vertex; its neighbours form a circuit, the *rim*. A hub with its rim is a
*wheel*. If neighbours x, x′ on the rim have a common neighbour on the ring, we say it is *shared* by x and x′.

A *ring colouring* gives each ring vertex one of the colours a, b, c, d, neighbours on the ring different. It is
written as a word. It *extends* if it can be completed to a 4-colouring of S₀. Colourings that differ by
renaming colours are not distinguished. A word is in *standard form* if the letters a, b, c, d appear in it for
the first time in this order.

Suppose K appears in a minimal counterexample T. Let S be the set of ring colourings that come from 4-colourings
of T with K deleted. We use from L007:

- **(S1)** (Lemma 1) No colouring in S extends.
- **(S2)** (Lemma 5) Let some ring vertices be *merged*, that is, put into disjoint blocks. If the merge is
  proper, non-crossing and safe, S contains a colouring that is *constant*: it has one colour on each block.
  (Different blocks may have equal colours.)
- **(S3)** (Theorem 1) Below.

A merge is *proper* if no block contains two neighbours on the ring. It is *non-crossing* if there are no four
ring vertices u, v, u′, v′ in this order around the ring with u, u′ in one block and v, v′ in another. It is
*safe* if two vertices of one block never have images that are different and adjacent in T, and two vertices of
different blocks never have the same image.

Safety is tested with Lemma C of L004, on S₀ alone. Consider a path from u to w whose vertices other than u and
w, its *inner* vertices, lie in K. It cuts the disc inside the ring into two sides.

- *C1.* If two ring vertices have a common neighbour in K, their images are different.
- *C3.* The images of u and w are also different if there is such a path with 3 or 4 edges and count at least 1
  on each side, or with 5 edges and count at least 2 on each side.
- *C4.* Let u and w not be neighbours in S₀. Their images are not different adjacent vertices if there is such a
  path with 2 or 3 edges and count at least 1 on each side, or with 4 edges and count at least 2 on each side.

The *count* of a side is the number of vertices of K on it, plus a contribution of ring vertices that is **at
most 2**. A ring vertex y on that side is *admitted* if it is adjacent to an inner vertex of the path and, for
C3, has a common neighbour in K with u or with w; for C4, has an image different from those of both u and w, by
C1 or C3. One admitted ring vertex, or several, add 1; they add 2 if two of them have a common neighbour in K.

So for a merge one checks C4 for every two vertices of one block (such a merge is proper), and C1 or C3 for
every two vertices of different blocks. In the text we name on each side only as many counted vertices as are
needed.

**Splits and swaps.** A *split* such as ac | bd divides the colours into two pairs. A *change edge* is a ring
edge whose ends have colours in different pairs. The change edges cut the ring into *arcs*; the *type* of an arc
is its pair of colours, and types alternate. There are 2k change edges. A *stretch* is a set of consecutive
positions. Two change edges cut the ring into two stretches; the pair of them *separates* two positions if these
lie in different stretches, and two pairs *cross* if one separates the two edges of the other. A *pattern* pairs
up all change edges so that no two pairs cross. Two positions are in the same *block* if no pair separates them.
(These blocks have nothing to do with the blocks of a merge.) Blocks do not cross: if i, i′ lie in one block and
j, j′ in another, the four positions do not lie in the order i, j, i′, j′ around the ring, because a pair that
separates i from j has i and i′ in one stretch and j and j′ in the other. We write i ~ j for "same block" and i
≁ j otherwise. A block is a union of arcs of one type. *Swapping* a union of blocks exchanges the two colours of
its pair there. (S3) says:

> If κ is in S, then for each split there is a pattern such that swapping any union of blocks gives again a
> colouring in S.

So to show κ ∉ S it suffices to choose a split and to give, for **every** pattern, a union of blocks after whose
swap the colouring extends, or is known not to be in S. This is called a *Kempe step*. Swapping a set U of
positions of one type, or the other positions of that type, gives the same colouring up to renaming.

**Arc facts.** (i) If exactly one arc lies between two positions of the same block, it is a block. (ii) Let
three arcs X, Y, Z in this order lie between two positions P, Q with P ~ Q, and let P ≁ Y. Then Y is a block and
X ∪ Z is a block.

*Proof.* P ~ Q means that every pair of the pattern has both or none of its edges on the stretch from P to Q. So
the change edges there are paired among themselves. In (i) there are two, and they form a pair. In (ii) there
are four, e₁, e₂, e₃, e₄ in order. Pairing e₁e₂, e₃e₄ would give P ~ Y. The only other non-crossing pairing is
e₁e₄, e₂e₃, which gives the claim. ∎

**Walks.** Let labels n₁, …, n_m from {b, c, d} be given, m ≥ 1. A *walk* from α ∈ {b, c, d} is a sequence x₀ =
α, x₁, …, x_m in {b, c, d} with x_j ≠ n_j and x_j ≠ x_{j−1}. Step j is *free* if x_{j−1} = n_j (then x_j can be
two colours); otherwise x_j is the third colour besides n_j and x_{j−1}. A walk is *forced* if no step is free;
then it is the only walk from α. If it ends in β, we say that the labels *force* α *to* β.

**Walk Lemma.** (a) If the walk from α is not forced, there are walks from α ending in each of the two colours
other than n_m. (b) If the walks from two different colours α, β are both forced, then all labels are the third
colour γ; the ends are α, β in this order if m is even, and β, α if m is odd. In particular the set of the two
ends is {α, β}. (c) If the start may be chosen from two colours, each of the two colours other than n_m is the
end of a walk.

*Proof.* Let R_j be the set of colours possible for x_j. If R_{j−1} has two members, then each of the two
colours other than n_j differs from one of them, so R_j consists of these two colours. This gives (c), and (a)
because R_j has two members after the first free step. (b) Step 1 is not free, so n₁ ≠ α, β and n₁ = γ. So the
walks go to β and α, and we repeat the argument. ∎

**List Lemma.** Let C be a circuit, and give every vertex x of C a list L(x) of two colours. Unless C has an odd
number of vertices and all lists are equal, the vertices of C can be coloured from their lists such that
neighbours differ.

*Proof.* If all lists are equal, the number of vertices is even, and we colour alternately. Otherwise there are
neighbours x, y with L(x) ≠ L(y). Give x a colour α that is in L(x) but not in L(y). Go round C from x, away
from y, and give each vertex a colour of its list different from that of the vertex before; one of the two is
always possible. The last vertex is y. Its neighbours are the vertex before it and x; as α is not in L(y), again
only one colour of the list is excluded. ∎

**Lists.** For the colourings that the arguments leave over there are lists. An entry names a split and k swaps
such that for every pattern at least one of them is a union of blocks; each line shows the positions of the
swap, the result, and one of three reasons: the letter E with colours of the vertices r+1, r+2, … of K; an
*earlier* entry, where "(as w)" gives the standard form w of the result if it is a different word; or, in
section 7 only, the words "common swap", explained there. An entry marked "helper" is not constant on the merge;
it stands there because later entries refer to it. So no entry of a list is in S. The k swaps are, but for two
entries, of three kinds, where nothing has to be compared with patterns:

- a *window*: k+1 consecutive change edges, and the swaps at the k single arcs between neighbours among them;
- a *fan*: a change edge e, and the swaps at the stretches from e to the change edges 1, 3, 5, …, 2k−1 steps
  further;
- a *tail family*: let A₁, …, A_k be the arcs of one type in ring order; the swaps at A_{j+1} ∪ … ∪ A_k for j =
  1, …, k−1, and at the arc between A_k and A₁.

(A swap may be written as the other positions of its type, or as the complement of the stretch.) That windows
and fans suffice is Lemma 10 of L007, together with its Lemma 8, which says that the swap at a stretch between
two change edges is at a union of blocks if the pattern pairs these two edges.

**Lemma T.** For every pattern some member of a tail family is a union of blocks (k ≥ 2).

*Proof.* If A₁ ~ A_k, the arc between them is a block by arc fact (i). Otherwise let A_m be the last arc in the
block of A₁, so m < k. An arc after A_m in the same block as an arc A_j with 1 < j < m would belong to a block
that crosses the block of A₁, unless A_j is in the block of A₁ itself; and no arc after A_m is in the block of
A₁, by the choice of m. So A_{m+1} ∪ … ∪ A_k is a union of blocks. ∎

## 2. Theorem A: wheels with one single five — 21 and 12

**Theorem A.** Let K be a hub h of even degree d ≥ 6 and its rim. The rim consists of one five f and, in the
rest of the circuit, of *units*: single sixes, or pairs of neighbouring fives. Then K does not appear in a
minimal counterexample.

*Notation.* Go round the rim: f = x₀, x₁, …, x_e, g, with e = d−2, an even number. Let s be the ring vertex
shared by f and g. Here a five on the rim sees two ring vertices, a six sees three. Let B be the set of ring
vertices shared by neighbours of different units, without s (f counts as a unit). Every x_j (1 ≤ j ≤ e) sees
exactly one vertex outside B, call it n_j: the middle one of a six, the shared one of a pair. For g it is s and
one more, m. If x_e and g form a pair, m is the vertex shared by them, so n_e and m are the same vertex; then
n_e has the colour of m, and the set {P, m, n_{l+1}} below may have two members only. The vertex f sees s and
one vertex of B. In ring order we have s, B, n₁, B, …, B, m: vertices in and not in B alternate, except that m
and s are neighbours. (We write n_j also for the colour of this vertex, its *label*.)

*Merge.* B is one block; no two vertices of B are neighbours on the ring, so the merge is proper, and with one
block it is non-crossing. **Safety.** Let u, w ∈ B be shared by x_i, x_{i+1} and by x_j, x_{j+1} (indices round
the rim), and g′ = j−i. If g′ = 1, the rim vertex between them is a six; use u, x_{i+1}, w: on one side is h, on
the other the middle vertex of the six. If g′ = 2, use u, x_{i+1}, x_{i+2}, w: one side has h, the other the
shared vertex of x_{i+1}, x_{i+2}. If 3 ≤ g′ ≤ d−3, use u, x_{i+1}, h, x_{j+1}, w: each side has two rim
vertices. For g′ > d−3 exchange u and w.

*Constant colourings.* Let B have colour a. The neighbours m and s have two other colours; say s = b, m = c. All
labels are b, c or d. Give the hub colour a, g colour d and f colour c. These fit. Then x₁, …, x_e must form a
walk from c along n₁, …, n_e that does not end in d. By the Walk Lemma this exists unless **the walk from c is
forced and ends in d**.

*The Kempe step.* Let it be so; x₀ = c, …, x_e = d is the forced walk. Take ab | cd. Each position coloured c or
d is an arc by itself. While the walk avoids b, it alternates between c and d and the labels are b. As e is
even, a walk from c to d must pass b. Call j a *b-time* if x_j = b; let i be the first one and l the last one; l
< e. A label is c or d exactly if its step goes to or from b. So the positions coloured c or d are m and the
vertices n_j, n_{j+1} for the b-times j. Put P = n_i, and consider the sets

    {P, m, n_{l+1}}   and   {n_{j+1}, n_{j′}} for consecutive b-times j < j′.

*Case 1: some block D of type cd cuts one of these sets* (contains a part of it but not all). If m ∉ D let U =
D, otherwise let U be all other positions coloured c or d. U does not contain m, cuts the same set and is a
union of blocks. Swap U. The colours of B, s and m remain. We claim that the walk from c is no longer forced
with end d. Follow it. If P is in U, step i has become free. If not, the walk comes to b at time i. After a
b-time j the walk goes on with the colour other than n_{j+1}, and at time j′ it is again forced to b exactly if
n_{j+1} and n_{j′} were both changed or both kept; otherwise step j′ is free. If no step is free, then n_{l+1}
is the changed one, all colours after time l are exchanged, and the end is c. So the colouring extends.

*Case 2: no such block cuts a set.* Then P ~ m. The stretch from m to P past s consists, between them, of s and
positions coloured a and labels b. It is one arc I and a block, by arc fact (i). Swap I: here a and b are
exchanged. In the new colouring f sees a and b; x_j with j < i sees label a and vertices of B coloured b; x_i
sees P and a vertex of B in I, coloured b (it cannot share P with x_{i−1}, whose label differs); g sees s = a, m =
c and a. Colour h = a, g = b. Exchange c and d on x₀, …, x_{i−1}: these colours fit. For x_i the colours a, b
and that of P are forbidden; so x_i = δ, the *old* colour of x_{i−1}. This is different from the new one. From
x_i go on with a walk along n_{i+1}, …, n_e that must not end in g's colour b. Here i < e, because the old walk
ends in d. Suppose this is impossible: the walk from δ is forced and ends in b. The old walk goes from x_i = b
to d, forced, along the same labels. By the Walk Lemma (b) the two ends are the two starts, so δ = d, and as b
goes to d, e − i is odd. The old x_{i−1} is d and the old walk alternates from x₀ = c until time i−1, so i−1 is
odd and i is even. Then e is odd, a contradiction. So the colouring extends. By (S3) no exceptional colouring is
in S, by (S1) no other constant one, against (S2). ∎

**Configuration 21** (ring 11; hub 12; rim 13, …, 18, one five and five sixes) is the case d = 6 with all units
sixes: f = 13, x₁, …, x₄ = 14, …, 17, g = 18, merged 2, 4, 6, 8, 10; s = 1, m = 11, labels at 3, 5, 7, 9.
Reader: 10 pairs for safety, 7 in the argument (rule; position of the b-times; claim on the sets; colouring;
block I; colouring; last contradiction): **17**.

**Odd d.** Evenness of d was used twice: a b-time exists, and the contradiction at the end. For odd d (e odd)
the argument fails only for the label words n₁ … n_e that consist of an odd number of b's followed by an even
number of c's, possibly none. They have to be settled otherwise.

*Proof.* Without a b-time all labels are b, and their number e is odd. If there is a b-time, Case 1 works as
before, so only Case 2 can fail, and then the walk from δ is forced and ends in b. By the Walk Lemma (b), δ = d,
e − i is odd, and all labels after n_i are the third colour besides b and d, which is c. The old walk alternates
between c and d from x₀ = c to x_{i−1} = d, so i − 1 is odd and the first i − 1 labels are b. The label n_i is
neither x_{i−1} = d nor x_i = b, so it is c. So there are i − 1 b's, an odd number, and then e − i + 1 c's, an
even number. ∎

**All fives, odd d** (a remark; no configuration of the 633). If all rim vertices are fives and d ≥ 7 is odd,
every constant colouring extends, so K does not appear in a minimal counterexample, by (S1) and (S2), without a
Kempe step. All units are then pairs, and x_e and g form a pair, so n_e = m = c. The labels at the steps 1, …,
e−1 come in equal pairs. If none of these steps is free, each pair of them leads back to the colour before it,
so x_{e−1} = c, and step e has the label c and is free. If one of them is free, the walk is not forced either.
So by the Walk Lemma (a) there is a walk that does not end in d. For d = 5 the ring has only 5 vertices, and
L004 needs 6. (The draft L009 leaves this case out. According to it, from secondary sources, Birkhoff proved the
result on such vertices.)

**Configuration 12** (ring 9; hub 10; rim 11, …, 15, one five, four sixes) has d = 5: f = 11, x₁, x₂, x₃ = 12,
13, 14, g = 15, merged 2, 4, 6, 8; s = 1, m = 9, labels at 3, 5, 7. The argument settles all labels but bbb and
bcc: entries 1 and 4 of this list.

<!-- BEGIN LIST 12 -->
```
 1. ababababc  split ac | bd, k = 4, window
      7                        abababcbc  E bcdcad
      8                        abababadc  E adcdcb
      2 3 4 5 6 7 8            adcdcdcdc  E dcabab
      2                        adabababc  E abcdcd
 2. abcbcacac  split ab | cd, k = 4, fan (helper)
      5                        abcbdacac  E acdcbd
      5 6 7                    abcbdbdac  E bcdacd
      5 6 7 8 9                abcbdbdbd  E bdacac
      4                        abcacacac  E acdbdb
 3. ababcacac  split ac | bd, k = 2, window (helper)
      2                        adabcacac  E abcdbd
      3                        abcbcacac  entry 2
 4. ababcbcbc  split ab | cd, k = 3, window
      9                        ababcbcbd  E bdcadc
      5 6 7 8 9                ababdadad  entry 3 (as ababcacac)
      5                        ababdbcbc  E bcdcad
```
<!-- END LIST 12 -->

Reader: 6 + 7 + 1 (which words are left) + 13 lines: **27**.

## 3. Theorem B: a wheel with one more five behind it — 82 and 38

**Theorem B.** Let K be a hub h of even degree d ≥ 6, its rim, and a five z outside the rim adjacent to two rim
neighbours u, w. Let u have degree 7, w degree 5; next to w is a five f, and the rim vertices other than u, w
and f are cut into units (sixes, pairs of neighbouring fives). Then K does not appear in a minimal
counterexample.

*Notation.* The rim is u, w, f = x₀, x₁, …, x_e with e = d−3, an **odd** number; x_e is next to u. The ring is,
in order,

    q, B, n₁, B, …, B, n_e, t, y, p, y′        (t belongs to B)

If x_j, x_{j+1} form a pair, n_j and n_{j+1} are the same ring vertex, written once.

w sees q; f sees q and the first B; z sees p, y′, q; u sees t, y, p; x_j sees vertices of B and one more, n_j,
as before.

*Merge.* B is one block, {y, y′} the other. It is non-crossing, as only p lies between y and y′. **Safety.**
Within B: as for Theorem A, with u in place of x_{e+1}. For y, y′ use y, u, z, y′: on the sides are w and the
ring vertex p. Across: y and t both see u. For y′ and t use y′, z, u, t (sides: w; ring vertex y). For y and a
vertex v of B shared by x_j, x_{j+1}: if j = e−1 use y, u, x_e, v (h; ring vertex t), otherwise y, u, h, x_j, v
(w; x_{j+1}). For y′ and v: if j = 0 use y′, z, w, f, v (h; ring vertex q), otherwise y′, z, w, h, x_j, v (two
on each side: f and ring vertex q; u and x_{j+1}).

*Constant colourings.* Let B = a. As y sees t on the ring, y = y′ = b, say, and q, next to y′ and B, is c, say.
Then p is a, c or d. Hub: always a.

- p = d: u = c, z = a. The vertices w, f are left with b, d, in either order. So the walk from f has two
  possible starts and can avoid the end c. *Extends.*
- p = c: u = d, z = a, w = b, f = d. *Extends unless the walk from d is forced and ends in d.*
- p = a: u = c, z = d, w = b, f = d. *Extends unless the walk from d is forced and ends in c.*

*The Kempe step.* Let κ be one of the exceptions, x₀ = d, …, x_e its forced walk. Take ac | bd. Every position
coloured b or d is an arc by itself.

*Case 0: y ~ y′.* Then p, between them, is a block. Swap it: p changes between a and c. The labels are the same,
so the walk from d has the same end, and it is not the one now forbidden. Extends.

*From now on y ≁ y′.* Call j a c-time if x_j = c. There is one: if p = a the walk ends in c; if p = c, a walk
from d to d without c would alternate and e would be even. Let i be the first c-time, l the last one, P = n_i.
As in Theorem A the labels b, d are the n_j, n_{j+1} at c-times j; all labels before n_i are c. Consider the
sets

    {P, y, n_{l+1}} if p = c,   {P, y′} if p = a,   and {n_{j+1}, n_{j′}} for consecutive c-times j < j′.

*Case 1: some block D of type bd cuts one of them.* Let U be D or all other positions of type bd, so that y ∉ U.
Swap U. For p = c the vertices u = d, z = a, w = b, f = d are still possible, and as in Theorem A the walk has a
free step or ends in b. For p = a: if y′ is kept, u, z, w, f remain possible, and if y′ becomes d, take u = c, z =
b, w = d, f = b. So the start is exchanged exactly if y′ is changed. If exactly one of y′, P is changed, step i
is free; otherwise some later step is. Extends.

*Case 2: none is cut, and p = c.* Then P ~ y ≁ y′. Between y and P lie the arcs {p}, {y′} and I, the stretch
from q up to the position before P. By arc fact (ii) {y′} and {p} ∪ I are blocks. Swap both. Now q = p = a, y =
b, y′ = d, B is c in I and t = a, and the labels in I are a. Colour h = a, z = b. Exchange b and d on x₀, …,
x_{i−1}; so f = b. For x_i the colours a, c and that of P are forbidden, so x_i is the old colour of x_{i−1}. Go
on with any walk. Now u may be c or d; choose one different from x_e, and give w the other one. Then w differs
from q = a, from h = a, z = b, f = b. Extends.

*Case 3: none is cut, and p = a.* Then P ~ y′, and I is the only arc between them, so a block. Swap I and the
block of y′ (which does not contain y). Now q = p = a, y = b, y′ = d, B is c in I and t = a, labels in I are a.
Colour h = a, u = d, z = b, w = c, f = d, and keep x₀, …, x_{i−1}. P has changed, so x_i is forced to be ε, the
colour in {b, d} other than x_{i−1}. Go on with a walk along the new labels that must not end in u = d. Suppose
this is impossible. No set was cut, so along the new labels the walk from c (at time i) is still forced and ends
in c. By the Walk Lemma (b) (or directly if i = e) ε = d, and e − i is even. So x_{i−1} = b; the walk alternates
from x₀ = d until time i−1, so i−1 is odd and i is even. Then e is even, a contradiction. Extends. So by (S1)
and (S3) no constant colouring is in S, against (S2). ∎

**Odd d.** For odd d (e even) the argument fails only for p = c with all labels c, and for p = a with labels c…c
d followed by pairs bb or dd, the number of c's being odd.

*Proof.* The rule for p = d and the Cases 0, 1 and 2 do not use that e is odd, except for the existence of a
c-time. Without one, p = c, the walk alternates between d and b, and all labels are c. If there is one, only
Case 3 can fail, and then ε = d, e − i is even, and by the Walk Lemma (b) all *new* labels after n_i are b. So
x_{i−1} = b, the walk alternates from x₀ = d until then, and i − 1 is odd. The first i − 1 labels are c, and
n_i, which is neither x_{i−1} = b nor x_i = c, is d. Along the new labels, all b, the walk from c is at c at
every second time after i. As no set is cut, these are also the c-times of the old walk; so for each of them but
the last, j say, {n_{j+1}, n_{j+2}} is one of the sets. The swap changed both of its members or none, and they
are equal after it, so they were equal before: bb or dd. ∎

**Configuration 82** (ring 11) has d = 6 and three sixes: h = 12, u = 18, w = 13, f = 14, x₁, x₂, x₃ = 15, 16,
17, z = 19; q = 1, y = 9, p = 10, y′ = 11; merged {2, 4, 6, 8}, {9, 11}; labels at 3, 5, 7. Reader: 15 pairs; 3
rules; Case 0 (2), the c-times and sets (2), Case 1 (1), Case 2 (2), Case 3 (3): **28**.

**Configuration 38** (ring 9) has d = 5 and two sixes: h = 10, u = 15, w = 11, f = 12, x₁, x₂ = 13, 14, z = 16;
q = 1, y = 7, p = 8, y′ = 9; merged {2, 4, 6}, {7, 9}; labels at 3, 5. Here e is even. The argument fails for
two words only: p = c with labels cc (no c-time), and p = a with labels cd. These are entries 1 and 3 of this
list (in standard form).

<!-- BEGIN LIST 38 -->
```
 1. abababcac  split ab | cd, k = 2, window
      7                        abababdac  E abdcdcd
      8                        abababcbc  E bcdcdad
 2. ababcadad  split ac | bd, k = 4, window (helper)
      9                        ababcadab  E abdcdcd
      2 3 4 5 6 7 8 9          adcdacbcb  E dbcabad
      2                        adabcadad  E adbcdbc
      3                        abcbcadad  E bdcadcb
 3. ababcbdbd  split ab | cd, k = 3, window
      8                        ababcbdad  E bdcdacb
      9                        ababcbdbc  E abdcdcd
      5 6 7 8 9                ababdacac  entry 2 (as ababcadad)
```
<!-- END LIST 38 -->

Reader: 10 + 13 + 1 + 9 lines: **33**.

## 4. Theorem C: a seven with three fives behind it — 92, 93, 45, 46

*Notation.* K is a hub h of degree d, its rim s = x₀, x₁, …, x_m with m = d−1, and three fives y₁, y₂, y₃,
adjacent to each other. The vertex s has degree 7 and is adjacent to y₁ and y₂. The rest x₁, …, x_m of the rim
is cut into units. Ring vertices, in order: 1, 2, 3, 4, 5, then n₁, B, …, n_m (vertices of B between labels of
different units). Here s sees 1 and 5, y₁ sees 1, 2, y₂ sees 4, 5, y₃ sees 2, 3, 4; x₁ sees 5, x_m sees 1.

**Theorem C.** Let d = 6, and let the units contain at least one pair. Then K does not appear in a minimal
counterexample.

*Merge.* A = {1, 5} ∪ B is one block, {2, 4} the other. It is non-crossing, as 2 and 4 lie between 1 and 5, and
no other vertex of A does. **Safety.** Within A as for Theorem A (for 1, 5 use 5, s, 1: h; y₁). For 2, 4 use 2,
y₃, 4 (y₁; ring vertex 3). Across: 1, 2 both see y₁, and 4, 5 both see y₂. For 1, 4 use 1, y₁, y₂, 4 and for 5,
2 use 5, y₂, y₁, 2 (s; y₃). For v ∈ B shared by x_j, x_{j+1} use 2, y₁, s, h, x_j, v (sides: y₂, y₃; x_{j+1} and
ring vertex 1) and 4, y₂, s, h, x_{j+1}, v (y₁, y₃; x_j and ring vertex 5).

*Constant colourings.* A = a and 2 = 4 = b. The labels are b, c, d; vertex 3 is a or, after renaming, c. If 3 =
c we speak of a *c-word*, if 3 = a of an *a-word*.

*c-words.* Colour h = a, y₃ = a, y₁ and y₂ with c and d, s = b. This extends unless the walk from b along n₁, …,
n_m is forced and returns to b. Let it be so. Take ac | bd. Every position coloured b or d is an arc by itself.
The walk passes c, since otherwise it would alternate between b and d and m = 5 would be even. Let i be the
first time with x_i = c, and P = n_i; the labels before are c.

- *2 ≁ 4.* Swap the block of 2: now 2 = d, 4 = b, 3 = c, A = a. Take h = y₃ = a. For (s, y₁, y₂) all of (b, c,
  d), (c, b, d), (d, b, c) are possible. Let s be the new label n₁. Then step 1 is free, and a walk ends in a
  colour different from s. Extends.
- *2 ~ 4 ≁ P.* Swap the block of P. This is again a c-word, and in its walk from b step i is free. Extends.
- *2 ~ 4 ~ P.* The stretch I from 5 up to the position before P is the only arc between 4 and P, so a block.
  Swap I: now 5 = c, the vertices of B in I are c and the labels in I are a. Colour h = a, y₁ = c, y₂ = a, y₃ =
  d, s = d. Exchange b and d on x₁, …, x_{i−1}. For x_i the colours a, c and that of P are forbidden, so x_i =
  δ, the old colour of x_{i−1}. Go on with a walk that must not end in s = d. If this is impossible, i = m or
  the walk from δ is forced to d. (i = m is impossible as the old walk ends in b.) The old walk goes from c to
  b, forced, along the same labels. By the Walk Lemma (b) {c, δ} = {b, d}, a contradiction. Extends.

So no c-word is in S.

*a-words.* Take ac | bd.

- *2 ~ 4.* Then {3} is a block. Its swap gives 3 = c: a c-word, which is not in S.
- *2 ≁ 4.* Swap the block of 2: 2 = d, 4 = b, 3 = a. Colour h = a, y₃ = c, y₁ = b, y₂ = d, s = c. Extends unless
  the walk from c along the new labels is forced and returns to c. Such a walk is at c at time 0, perhaps in
  between, and at time 5; two such times differ by at least 2, and the labels c are exactly those of the steps
  not from or to c. So the times are 0, 5 or 0, 2, 5 or 0, 3, 5, and the labels c stand exactly at the places
  {2, 3, 4} or {4} or {2}. The swap does not move the labels c.

So an a-word is settled unless its labels c stand at {2, 3, 4}, {2} or {4}. With ad | bc in place of ac | bd
(exchange the names c, d) it is settled unless its labels d stand so. Both exceptions hold together only for {2}
and {4}, that is for the labels bcbdb and bdbcb. A pair gives two equal labels next to each other, which these
words do not have. ∎

**Configurations 92 and 93** (ring 12): h = 17, s = 13, y₁, y₂, y₃ = 14, 15, 19, x₁, …, x₅ = 16, 20, 22, 21, 18;
merged {1, 5, 7, 9, 11}, {2, 4}. In 92 the pair is 20, 22 (labels at 6, 8, 8, 10, 12), in 93 it is 16, 20
(labels at 6, 6, 8, 10, 12). Reader, for each: 21 pairs; 1 rule; c-words 4, a-words 2, places of c 1, both
exceptions 1: **30**.

**Configurations 45 and 46** (ring 10) have d = 5, so m = 4: h = 15, s = 11, y₁, y₂, y₃ = 12, 13, 17, x₁, …, x₄ =
14, 18, 19, 16; merged {1, 5, 7, 9}, {2, 4}. The pair is 18, 19 in 45 (labels at 6, 8, 8, 10) and 14, 18 in 46
(labels at 6, 6, 8, 10). The argument is the same, with these exceptions. A c-word has no time with x_i = c
exactly if its labels are cccc. For an a-word the times are 0, 4 or 0, 2, 4, so the labels c stand at {2, 3} or
nowhere; and the labels must not be cccc (or dddd), because {3} would lead to the c-word cccc. Up to exchanging
c and d, both splits fail for bbbb, bccb and cccc. In 46 the first two labels are equal, so bccb does not occur.
The exceptional words are settled by the lists, which use no other word from the argument.

*Configuration 45* (entries 1, 2, 3, 6 are the a-words bccb, the c-word cccc, and the a-words cccc and bbbb):

<!-- BEGIN LIST 45 -->
```
 1. abababacab  split ad | bc, k = 5, window
      2 3 4 5 6 7 8 9 10       acdcdcdbdc  E cdaadbbca
      2                        acababacab  E dbccacdbd
      3                        abdbabacab  E bcdcacabd
      4                        abacabacab  E dcbcacdbd
      5                        ababdbacab  E bcacacdbd
 2. abcbacacac  split ab | cd, k = 4, window
      6                        abcbadacac  E bcdcadadb
      7                        abcbacbcac  E bcddcdaab
      8                        abcbacadac  E bcddadabc
      9                        abcbacacbc  E bcddcdaba
 3. ababacacac  split ac | bd, k = 2, window
      2                        adabacacac  E cbdbadcdb
      3                        abcbacacac  entry 2
 4. abacababab  split ad | bc, k = 5, window (helper)
      5                        abacdbabab  E bcacadddc
      6                        abacacabab  E dcbbacdcd
      7                        abacabdbab  E dcbcbcdad
      8                        abacabacab  E dcbcacdbd
      9                        abacababdb  E dcbcbcdda
 5. abacacacac  split ad | bc, k = 5, window (helper)
      6                        abacabacac  E dcbcabdbd
      7                        abacacdcac  E dcbbcbdad
      8                        abacacabac  E dcbbabdcd
      9                        abacacacdc  E dcbbcbdda
      10                       abacacacab  E dcbbacddb
 6. ababababab  split ac | bd, k = 5, window
      2 3 4 5 6 7 8 9 10       adcdcdcdcd  E dcaacbbba
      2                        adabababab  entry 5 (as abacacacac)
      3                        abcbababab  E bcdcadadc
      4                        abadababab  entry 4 (as abacababab)
      5                        ababcbabab  E bcadacdcd
```
<!-- END LIST 45 -->

*Configuration 46* (the a-words bbbb, cccc and the c-word cccc):

<!-- BEGIN LIST 46 -->
```
 1. abcbacacac  split ad | bc, k = 4, window
      2 3 4                    acbcacacac  E cbdbadadb
      5                        abcbdcacac  E bcaacdddb
      6                        abcbabacac  E bcdcadadb
      7                        abcbacdcac  E bcddcdaab
 2. ababacacac  split ac | bd, k = 2, window
      2                        adabacacac  E cbdbadcdb
      3                        abcbacacac  entry 1
 3. abacababab  split ac | bd, k = 4, window (helper)
      2                        adacababab  E bcdcadbdc
      3 4 5                    abcacbabab  E dcbabcdcd
      6                        abacadabab  E dcbbacdcd
      7                        abacabcbab  E dcbcbcdad
 4. abacacacac  split ab | cd, k = 4, window (helper)
      4                        abadacacac  E cdbbadcdb
      5                        abacbcacac  E dcaacbdbd
      6                        abacadacac  E dcbbabdcd
      7                        abacacbcac  E dcbbcbdad
 5. ababababab  split ac | bd, k = 5, window
      2 3 4 5 6 7 8 9 10       adcdcdcdcd  E dcaacbbba
      2                        adabababab  entry 4 (as abacacacac)
      3                        abcbababab  E bcdcadadc
      4                        abadababab  entry 3 (as abacababab)
      5                        ababcbabab  E bcadacdcd
```
<!-- END LIST 46 -->

Reader: 45: 15 + 9 + 26 lines = **50**; 46: 15 + 9 + 19 lines = **43**.

## 5. Theorem D: an eight with two fives behind it — 383 and 344

*Notation.* K is a hub h of degree d = e+3 with rim u, w, f = x₀, x₁, …, x_e; u has degree 8, w and f have
degree 5, x₁, …, x_e is cut into units. Behind the edge uw is a five z, behind the edge uz a five z₂. The ring
is, in order,

    q, B, n₁, B, …, B, n_e, t, p, g, q₂, y        (t belongs to B)

If x_j, x_{j+1} form a pair, n_j and n_{j+1} are the same ring vertex, written once.

w sees q; f sees q and the first B; u sees t, p, g; z₂ sees g, q₂, y; z sees y, q; x_j sees vertices of B and
n_j.

**Theorem D.** Let K be as in the notation, with d ≥ 5, and merge B ∪ {g} into one block, {q, q₂} into another.
If K appears in a minimal counterexample, then every constant colouring in S, renamed such that B = g = a and q =
q₂ = b, has p = b and is of one of two kinds:

- *y ≠ a*, renamed to y = c, and its labels force c to c;
- *y = a*, and its labels are *bad*, and they are still bad after c and d have been exchanged in them. Here
  labels are called bad if they force c to c, or force d to d, or have the label c at exactly the same places as
  some labels n₁, …, n_e that force d to b.

Hence, if it is shown in some other way that no colouring of these two kinds is in S, then K does not appear in
a minimal counterexample.

The theorem alone does not exclude K: the colourings of the two kinds are left to a list.

*The merge* is non-crossing, as only y lies between q₂ and q. **Safety.** Within B as for Theorem B. For t, g
use t, u, g (h; ring vertex p). For g and v ∈ B shared by x_j, x_{j+1}: v, x_e, u, g if j = e−1 (h; ring vertex
t), otherwise v, x_j, h, u, g (two on each side: x_{j+1}, x_{j+2}; w, z). For q, q₂ use q, z, z₂, q₂ (u; ring
vertex y). Across: q and the first B both see f; g and q₂ both see z₂; for q, g use q, z, z₂, g (u; ring vertex
q₂); for q, t use q, z, u, t (w; z₂); for q and the other v use q, w, h, x_{j+1}, v (f; u). For q₂: q₂, z₂, u, t
or q₂, z₂, u, x_e, v if j = e−1 (z; ring vertex g), otherwise q₂, z₂, u, h, x_{j+1}, v (z, w; x_{j+2} and ring
vertex g).

*Constant colourings.* B = g = a, q = q₂ = b. Hub: a. The vertex y is a or, after renaming, c; p is b, c or d.

- **p ≠ b** *extends.* Colour u = b. The vertices w, f are left with c, d in either order, so there is a walk
  from f not ending in b. If y = a, let z have the colour of f and z₂ that of w; if y = c, let z = a, z₂ = d.
- **p = b, y = c** *(a C-word)*: u = c, w = d, z = a, z₂ = d, f = c. *Extends unless the walk from c is forced
  and returns to c.*
- **p = b, y = a** *(a T-word)* is treated by a Kempe step.

*Kempe step for T-words.* Take ac | bd. The positions p, q, q₂ and the labels b, d are arcs by themselves, and
so are g and y.

- *p ≁ q and p ≁ q₂.* Swap the block of p. Then p = d and q = q₂ = b, y = a: extends by the first rule.
- *p ~ q ~ q₂.* Then {y} is a block. Swap it: a C-word with the same labels. Extends unless the labels force c
  to c.
- *p ~ q₂ ≁ q.* Swap the block of p: p = q₂ = d, q = b. Colour u = b, w = c, z = d, z₂ = c, f = d. Extends
  unless the new labels force d to b.
- *p ~ q ≁ q₂.* Between p and q lie {g}, {q₂}, {y}. By arc fact (ii) {q₂} and {g, y} are blocks. Swap them: g =
  y = c, q₂ = d. Colour u = d, w = c, z = a, z₂ = b, f = d. Extends unless the labels force d to d.

So a T-word in S has bad labels. Exchanging the names c and d (that is, using ad | bc in place of ac | bd) gives
the same for the labels with c and d exchanged. With the first two rules this proves the statement on the two
kinds. By (S2), S contains a constant colouring if K appears; this gives the last sentence of the theorem. ∎

**Configuration 383** (ring 12): h = 13, u = 19, w = 14, f = 15, x₁, x₂, x₃ = 16, 17, 18 (sixes), z = 20, z₂ =
21; q = 1, t = 8, p = 9, g = 10, q₂ = 11, y = 12; merged {2, 4, 6, 8, 10}, {1, 11}; labels at 3, 5, 7. With
three labels, c is forced to c by dcb and bcd; d to d by cdb and bdc; d to b by ccc, bbc, cdd, with the labels c
at {1, 2, 3}, {3}, {1}. So, up to exchanging c and d, the T-words cdb, cbd, bcd and the C-words dcb, bcd are
left over. They are in this list, so by Theorem D the proof is complete.

<!-- BEGIN LIST 383 -->
```
 1. abcbdbababab  split ad | bc, k = 5, tail family
      12                       abcbdbababac  E adcdcdcbd
      5 7 9 11                 abcbabdbdbdb  E dbcacacda
      7 9 11                   abcbdbdbdbdb  E dbcacacda
      9 11                     abcbdbabdbdb  E abcdcdcda
      11                       abcbdbababdb  E abcdcdcda
 2. abcbabdbabab  split ac | bd, k = 5, tail family
      12                       abcbabdbabad  E bcdacadbc
      3 5 9 11                 ababcbdbcbcb  E bdcdacacd
      5 9 11                   abcbcbdbcbcb  E bdcadcacd
      9 11                     abcbabdbcbcb  E bdcadcacd
      11                       abcbabdbabcb  E dbcacacda
 3. ababcbdbabab  split ac | bd, k = 5, tail family
      12                       ababcbdbabad  E acdcdcdbc
      3 5 9 11                 abcbabdbcbcb  E bdcadcacd
      5 9 11                   abababdbcbcb  E abdcdcdca
      9 11                     ababcbdbcbcb  E bdcdacacd
      11                       ababcbdbabcb  E abdcdcdca
 4. ababcbdbabac  split ad | bc, k = 5, fan
      12                       ababcbdbabab  entry 3
      3 4 5 6 7 8 9 10 11      abdcbcacdcdc  E cbdadbadb
      7 8 9 10 11              ababcbacdcdc  E bcdcadadb
      9 10 11                  ababcbdbdcdc  E bcdcacadb
      11                       ababcbdbabdc  E acdcdcdba
 5. abcadabababd  split ad | bc, k = 4, window (helper)
      10                       abcadababdbd  E adcdbdcba
      11                       abcadababacd  E abcdbcdcb
      2 3 4 5 6 7 8 9 10 11    acbdadcdcdcd  E cdbababca
      2 3                      acbadabababd  E acbdbcdbc
 6. abcbdbababad  split ab | cd, k = 3, window
      12                       abcbdbababac  E adcdcdcbd
      3 4 5 6 7 8 9 10 11 12   abdacabababc  entry 5 (as abcadabababd)
      3                        abdbdbababad  E bcdcacdbc
```
<!-- END LIST 383 -->

Reader: 21 pairs; 2 rules; 4 cases with 3 new colourings and 1 for the conditions, 1 for the forced label words;
27 lines: **59**.

**Configuration 344** (ring 10): h = 15, u = 11, w = 14, f = 17, x₁, x₂ = 18, 16 (sixes), z = 13, z₂ = 12; q =
6, t = 1, p = 2, g = 3, q₂ = 4, y = 5; merged {1, 3, 7, 9}, {4, 6}; labels at 8, 10. With two labels, c is
forced to c by bb and dd; d to d by bb and cc; d to b by bd, without a label c. So the T-words bb, cc and the
C-words bb, dd are left over. They are in this list, so by Theorem D the proof is complete.

<!-- BEGIN LIST 344 -->
```
 1. ababcbabab  split ad | bc, k = 4, window
      2                        acabcbabab  E bdacaddc
      3                        abdbcbabab  E cadabddc
      4 5 6                    abacbcabab  E cdabaddc
      7                        ababcbdbab  E cdadbdac
 2. ababababab  split ac | bd, k = 5, own family
      2 4                      adadababab  E bcdcaddc
      5                        ababcbabab  entry 1
      2 4 5 9 10               adadcbabcd  E cbadabcd
      6                        ababadabab  E dcbabccd
      4                        abadababab  E cbdabddc
 3. ababcabdad  split ac | bd, k = 4, own family (helper)
      5 6 9                    ababacbdcd  E dcbacbda
      4 5 6 7 8                abadacdbad  E cbdadbbc
      3                        abcbcabdad  E dabcabdc
      4                        abadcabdad  E cbdbabdc
 4. abacabadad  split ac | bd, k = 4, tail family (helper)
      3 4 5                    abcacbadad  E dbacabdc
      2 8 10                   adacababab  E bdcdaccd
      2 10                     adacabadab  E bdcacddb
      2                        adacabadad  E bdcadccb
 5. abababacac  split ac | bd, k = 3, window
      4                        abadabacac  entry 4 (as abacabadad)
      5                        ababcbacac  E cdadabcd
      6                        ababadacac  E dcbacbbd
 6. ababcbadad  split ab | cd, k = 3, window
      5                        ababdbadad  E dcacabdc
      6 7                      ababcabdad  entry 3
      8                        ababcbacad  E cdadabcd
```
<!-- END LIST 344 -->

*The two families of their own.* Entry 2, ababababab with ac | bd. All positions are single arcs. If 4, 5 or 6
is a block, its swap is in the list. Otherwise 5 is in one block with 1 or 9 only (if 5 ~ 3 or 5 ~ 7, then 4 or
6 would be a block). If 5 ~ 1, then 2, 3, 4 lie between them, and since 4 is not a block, {2, 4} is one. If 5 ≁
1, then {5, 9} is a block and separates 6, 7, 8 from the others, and {2, 4, 10} is a union of blocks; so {2, 4,
5, 9, 10} is a union of blocks. Entry 3, ababcabdad with ac | bd. The arcs are {1}, {2}, {3}, {4}, {5, 6}, {7,
8}, {9}, {10}. If 3 or 4 is a block, its swap is in the list. Otherwise 4 is in one block with {7, 8} or 10, not
with 2 (then 3 would be a block). If 4 ~ 10, then {5, 6} and 9 are separated from 1 and 3, so {5, 6, 9} is a
union of blocks. If 4 ~ {7, 8} but not 10, then {5, 6} is a block, and so is {4, 7, 8}; so {4, 5, 6, 7, 8} is a
union of blocks.

Reader: 15 pairs; 11 in the argument; 23 lines; 6 cases for the two families: **55**.

## 6. Configurations 24, 27 and 48: a colouring rule and a list

Here the constant colourings that do not extend are few and settled by a list. That the others extend is said in
words. That those in the list do not extend is not needed for the proof (it is checked). Each table of paths
gives for each pair the path and what is counted on its two sides.

**Configuration 24** (ring 8). K = {9, …, 13}: 9 is a seven and sees 1, 2, 3; the other four are fives, 10 sees
3, 4, 5, 11 sees 5, 6, 12 sees 6, 7, 13 sees 7, 8, 1; 9 is adjacent to all of them, and 10, 11, 12, 13 form a
path. Merged {1, 3, 7}, {4, 6}.

<!-- BEGIN PATHS 24 -->
| Pair | Path | Counted on the two sides |
|---|---|---|
| 1, 3 merged (C4) | 1, 9, 3 | ring 2; 10 |
| 1, 7 merged (C4) | 1, 13, 7 | 9; ring 8 |
| 3, 7 merged (C4) | 3, 9, 12, 7 | 10; 13 |
| 4, 6 merged (C4) | 4, 10, 11, 6 | ring 5; 9 |
| 1, 4 in different blocks (C3) | 1, 9, 10, 4 | ring 2; 11 |
| 1, 6 in different blocks (C3) | 1, 9, 11, 6 | 10; 12 |
| 3, 4 in different blocks (C1) | common neighbour 10 | |
| 3, 6 in different blocks (C3) | 3, 9, 11, 6 | 10; 12 |
| 7, 4 in different blocks (C3) | 7, 12, 9, 10, 4 | 13; 11 |
| 7, 6 in different blocks (C1) | common neighbour 12 | |
<!-- END PATHS 24 -->

Let 1 = 3 = 7 = a and 4 = 6 = b. Then 5 is a or (renaming) c.

- 5 = c, 2 ≠ b: 9 = b, 10 = d, 11 = a; 13 is c or d, different from 8; 12 is the other of c, d.
- 5 = c, 2 = b, 8 ≠ b: 9 = c, 10 = d, 11 = a, 12 = d, 13 = b.
- 5 = a, 2 ≠ b: 9 = b; 13 is c or d, different from 8, and so is 11; 12 and 10 have the other colour.

Left over are 2 = b with 5 = c and 8 = b, and 2 = b with 5 = a and 8 = b or 8 ≠ b: three words up to renaming,
the entries of the list not marked as helpers.

<!-- BEGIN LIST 24 -->
```
 1. abababac  split ac | bd, k = 3, fan
      6                        ababadac  E dcbcb
      3 4 5                    abcdcbac  E dbacb
      5                        ababcbac  E cdadb
 2. abacabab  split ac | bd, k = 3, fan (helper)
      7                        abacabcb  E cbdad
      2 3 4 5 6                adcacdab  E bdacd
      6                        abacadab  E dbcbc
 3. abcbadad  split ac | bd, k = 4, tail family (helper)
      4                        abcdadad  E dbcbc
      2 4 5 6 8                adcdcbab  E badcd
      2 4 5 6 7 8              adcdcbcb  E badad
      3                        ababadad  E dcbcb
 4. abcbcbad  split ac | bd, k = 4, tail family (helper)
      3                        ababcbad  E cdadb
      2 6 8                    adcbcdab  E bdacd
      2 8                      adcbcbab  E badcd
      2                        adcbcbad  E bdadc
 5. abcbcdab  split ac | bd, k = 4, window (helper)
      8                        abcbcdad  E dabcb
      2 3 4 5 6 7 8            adadabcd  E cbdab
      2                        adcbcdab  E bdacd
      3                        ababcdab  E cdabd
 6. abcbcbac  split ac | bd, k = 3, window (helper)
      2                        adcbcbac  E badcd
      3                        ababcbac  E cdadb
      4                        abcdcbac  E dbacb
 7. abcbdcab  split ab | cd, k = 2, window (helper)
      3                        abdbdcab  entry 5 (as abcbcdab)
      4                        abcadcab  E dbabc
 8. abcbdbac  split ab | cd, k = 3, window (helper)
      3                        abdbdbac  entry 4 (as abcbcbad)
      4                        abcadbac  E dbacb
      5                        abcbcbac  entry 6
 9. abcbdbab  split ad | bc, k = 3, window (helper)
      6                        abcbdcab  entry 7
      7                        abcbdbdb  E dacac
      8                        abcbdbac  entry 8
10. ababcbab  split ad | bc, k = 3, window
      2                        acabcbab  E bdacd
      3                        abdbcbab  entry 9 (as abcbdbab)
      4 5 6                    abacbcab  E cdabd
11. abababab  split ac | bd, k = 4, fan
      5                        ababcbab  entry 10
      5 6 7                    ababcdcb  E cdabd
      2 3 4                    adcdabab  entry 3 (as abcbadad)
      4                        abadabab  entry 2 (as abacabab)
```
<!-- END LIST 24 -->

Reader: 10 pairs, 3 rules, 1 (what is left), 36 lines: **50**.

**Configuration 27** (ring 9). K = {10, …, 15}: 10 is a seven, sees 1, 2, 3 and is adjacent to 11, 12, 13, 14;
11 sees 3, 4, 5; 12 sees 5, 6; 13 sees 6; 14 is a six and sees 8, 9, 1; 15 sees 6, 7, 8 and is adjacent to 13
and 14; 11, 12, 13, 14 form a path. Merged {1, 3, 5}, {6, 8}.

<!-- BEGIN PATHS 27 -->
| Pair | Path | Counted on the two sides |
|---|---|---|
| 1, 3 merged (C4) | 1, 10, 3 | ring 2; 11 |
| 1, 5 merged (C4) | 1, 10, 11, 5 | ring 3; 12 |
| 3, 5 merged (C4) | 3, 11, 5 | ring 4; 10 |
| 6, 8 merged (C4) | 6, 15, 8 | ring 7; 10 |
| 1, 6 in different blocks (C3) | 1, 10, 12, 6 | 11; 13 |
| 1, 8 in different blocks (C1) | common neighbour 14 | |
| 3, 6 in different blocks (C3) | 3, 10, 12, 6 | 11; 13 |
| 3, 8 in different blocks (C3) | 3, 10, 14, 8 | 11; ring 1 |
| 5, 6 in different blocks (C1) | common neighbour 12 | |
| 5, 8 in different blocks (C3) | 5, 11, 10, 14, 8 | 12; ring 1 |
<!-- END PATHS 27 -->

Let 1 = 3 = 5 = a. Then 6 = 8 = b, and 9, between 8 and 1, is c, say.

- 2 ≠ b and 7 = c and 4 ≠ c: 10 = b, 14 = d, 15 = a, 13 = c, 12 = d, 11 = c.
- 2 ≠ b and 7 ≠ c: 10 = b, 14 = d, 15 = c, 13 = a; 11 is c or d, different from 4; 12 is the other one.
- 2 ≠ c, 4 ≠ b, 7 ≠ c: 10 = c, 11 = b, 12 = d, 13 = a, 14 = d, 15 = c.

Left over are 2 = b with 4 = b or 7 = c, and 2 ≠ b with 4 = 7 = c. These are 7 words: the entries of the list
not marked as helpers.

<!-- BEGIN LIST 27 -->
```
 1. ababacbcb  split ac | bd, k = 4, tail family
      8                        ababacbab  E dcbacd
      2 4 7                    adadacdcb  E bcdadb
      4 7                      abadacdcb  E cbdadb
      7                        ababacdcb  E cdbadb
 2. abacabcbc  split ab | cd, k = 3, window
      7                        abacabdbc  E cbdadc
      8                        abacabcac  E cbdabd
      9                        abacabcbd  E dbcacd
 3. abacabdbd  split ab | cd, k = 3, window
      7                        abacabcbd  E dbcacd
      8                        abacabdad  E cbdabc
      9                        abacabdbc  E cbdadc
 4. abacadcdc  split ad | bc, k = 4, tail family
      8                        abacadcac  E cdbadb
      2 4 7                    acabadbdc  E dcbabc
      4 7                      ababadbdc  E cdbabc
      7                        abacadbdc  E cdbabc
 5. abababacd  split ad | bc, k = 4, tail family (helper)
      5                        ababdbacd  E dcacbd
      2 4 8                    acacababd  E bdcacd
      2 4                      acacabacd  E dbcabd
      4                        abacabacd  E cbdabd
 6. abababcac  split ad | bc, k = 4, tail family (helper)
      5                        ababdbcac  E dcacbd
      2 4 9                    acacabcab  E bdcacd
      2 4                      acacabcac  E dbcabd
      4                        abacabcac  E cbdabd
 7. ababcbdbc  split ad | bc, k = 3, window (helper)
      2                        acabcbdbc  E bdacda
      3                        abdbcbdbc  E cadadc
      4 5 6                    abacbcdbc  E cdabda
 8. abacacabd  split ad | bc, k = 4, tail family (helper)
      5                        abacdcabd  E dbabcd
      2 4 8                    acabacacd  E dcbabd
      2 4                      acabacabd  E bcdacd
      4                        ababacabd  E dcbacd
 9. abababcbd  split ad | bc, k = 3, window
      4                        abacabcbd  E dbcacd
      5                        ababdbcbd  entry 7 (as ababcbdbc)
      6 7 8                    ababacbcd  E cdbabd
10. abababcbc  split ab | cd, k = 2, window
      7                        abababdbc  entry 9 (as abababcbd)
      8                        abababcac  entry 6
11. ababababc  split ac | bd, k = 4, tail family
      7                        abababcbc  entry 10
      2 4 6                    adadadabc  entry 5 (as abababacd)
      4 6                      abadadabc  entry 8 (as abacacabd)
      6                        ababadabc  E cdbadc
```
<!-- END LIST 27 -->

Reader: 10 pairs, 3 rules, 1, 38 lines: **52**.

**Configuration 48** (ring 10). K = {11, …, 17}: the hub 11 is a five with rim 12, 13, 14, 15, 16 of degrees 5,
6, 6, 7, 6; 17 is a five adjacent to 15 and 16. Merged 2, 4, 6, 8, 10. Apart from merged vertices, 12 and 16 see
1; 13 sees 3; 14 sees 5; 15 sees 7; 17 sees 9.

<!-- BEGIN PATHS 48 -->
| Pair | Path | Counted on the two sides |
|---|---|---|
| 2, 4 merged (C4) | 2, 13, 4 | ring 3; 11 |
| 2, 6 merged (C4) | 2, 13, 14, 6 | ring 4; 11 |
| 2, 8 merged (C4) | 2, 12, 11, 15, 8 | 13, 14; 16, 17 |
| 2, 10 merged (C4) | 2, 12, 16, 10 | 11; ring 1 |
| 4, 6 merged (C4) | 4, 14, 6 | ring 5; 11 |
| 4, 8 merged (C4) | 4, 14, 15, 8 | ring 6; 11 |
| 4, 10 merged (C4) | 4, 14, 11, 16, 10 | 15, 17; 12, 13 |
| 6, 8 merged (C4) | 6, 15, 8 | ring 7; 11 |
| 6, 10 merged (C4) | 6, 15, 16, 10 | 17; 11 |
| 8, 10 merged (C4) | 8, 17, 10 | ring 9; 11 |
<!-- END PATHS 48 -->

Let the merged vertices and the hub have colour a. The odd positions and the other vertices of K have colours b,
c, d. Let 1 = b.

- *7 = 1 = b.* If 9 = b, the word is left over. Let 9 = c. Put 17 = b. Then 15 and 16 have the lists {c, d}, 12
  has {c, d}, and 13, 14 may have two colours. By the List Lemma for the rim, a circuit of five vertices, this
  is possible unless 3 = 5 = b; that word is left over.
- *7 = c.* If 9 = b: put 15 = b, walk along 14, 13, 12, 16; the end 16 is c or d; 17 is the other one. If 9 = c:
  put 16 = c, walk along 12, 13, 14, 15; the end 15 is b or d; 17 is the other one. If 9 = d: either 16 = c, 12 =
  d, 15 = d, 17 = b, or 16 = d, 12 = c, 15 = b, 17 = c. The first needs a walk from d along the labels at 3, 5,
  7 that does not end in b, the second one from c that does not end in d. If both were impossible, both walks
  would be forced and all labels would be b by the Walk Lemma, but 7 = c.

Left over are 1 = 7 = 9 = b with any colours of 3 and 5 (five words up to renaming), and 1 = 3 = 5 = 7 = b, 9 =
c.

<!-- BEGIN LIST 48 -->
```
 1. ababababcb  split ad | bc, k = 4, window
      7                        abababdbcb  E bdcdacd
      8 9 10                   abababacbc  E acdcdba
      2 3 4 5 6 7 8 9 10       acdcdcdcbc  E cdababd
      2                        acabababcb  E abdcdca
 2. ababcbabab  split ad | bc, k = 4, tail family
      10                       ababcbabac  E adcdcbd
      3 7 9                    abdbcbdbdb  E bcadadc
      7 9                      ababcbdbdb  E bcdacda
      9                        ababcbabdb  E bcdacda
 3. abcbababab  split ac | bd, k = 5, tail family
      10                       abcbababad  E acdcdbc
      3 5 7 9                  ababcbcbcb  E bdcadca
      5 7 9                    abcbcbcbcb  E bdadacd
      7 9                      abcbabcbcb  E bdacacd
      9                        abcbababcb  E bcadcda
 4. abcbdbabab  split ac | bd, k = 4, tail family
      10                       abcbdbabad  E acdcdbc
      3 7 9                    ababdbcbcb  E bdcadca
      7 9                      abcbdbcbcb  E bdacacd
      9                        abcbdbabcb  E bcdacda
 5. ababababab  split ac | bd, k = 5, tail family
      10                       ababababad  E acdcdbc
      3 5 7 9                  abcbcbcbcb  E bdadacd
      5 7 9                    ababcbcbcb  E bdcadca
      7 9                      abababcbcb  E bdcdacd
      9                        ababababcb  entry 1
 6. abacacdbad  split ad | bc, k = 4, tail family (helper)
      2                        acacacdbad  E cdbdabc
      2 3 4 6 8                acdbabdcad  E bdacacb
      2 3 4 5 6 8              acdbdbdcad  E bdacacb
      2 3 4 5 6 7 8            acdbdbacad  E bdacdcb
 7. abcbcbabac  split ac | bd, k = 4, fan (helper)
      8                        abcbcbadac  E bcadcdb
      3 4 5 6 7                abadadcbac  entry 6 (as abacacdbad)
      5 6 7                    abcbadcbac  E dcacabd
      7                        abcbcbcbac  E cdadabd
 8. abcbcbabab  split ad | bc, k = 3, window
      9                        abcbcbabdb  E bcadcda
      10                       abcbcbabac  entry 7
      2 3 4 5 6 7 8 9 10       acbcbcdcdc  E cbadadb
```
<!-- END LIST 48 -->

Reader: 10 pairs, 5 cases (7 = b; three values of 9; the last argument), 1, 33 lines: **49**.

## 7. Configuration 350: two swaps for nearly all words

**Configuration 350** (ring 11). K = {12, …, 20}. The hub-like vertex 12 has degree 8 and sees 1 and 6. In front
of it are the fives 13, 14, 15: 13 sees 1, 2, 3, 14 sees 3, 4, 15 sees 4, 5, 6; 13, 14, 15 form a path and all
are adjacent to 12. Behind it the vertex 17, a five without ring neighbours, has the neighbours 12, 16, 19, 20,
18 in this order around it. 16 sees 6, 7; 19 sees 7, 8; 20 sees 8, 9, 10; 18 sees 10, 11, 1. Merged {1, 6, 8,
10}, {2, 5}.

<!-- BEGIN PATHS 350 -->
| Pair | Path | Counted on the two sides |
|---|---|---|
| first: 2 and 4 have different images (C3) | 2, 13, 14, 4 | ring 3; 12 |
| 1, 6 merged (C4) | 1, 12, 6 | 13; 16 |
| 1, 8 merged (C4) | 1, 18, 20, 8 | 12; ring 10 |
| 1, 10 merged (C4) | 1, 18, 10 | 12; ring 11 |
| 6, 8 merged (C4) | 6, 16, 19, 8 | ring 7; 12 |
| 6, 10 merged (C4) | 6, 12, 18, 10 | 16; 13 |
| 8, 10 merged (C4) | 8, 20, 10 | ring 9; 12 |
| 2, 5 merged (C4) | 2, 13, 12, 15, 5 | 14, ring 4; 16, 17 |
| 1, 2 in different blocks (C1) | common neighbour 13 | |
| 1, 5 in different blocks (C3) | 1, 12, 15, 5 | 13; 16 |
| 6, 2 in different blocks (C3) | 6, 12, 13, 2 | 16; 14 |
| 6, 5 in different blocks (C1) | common neighbour 15 | |
| 8, 2 in different blocks (C3) | 8, 19, 16, 12, 13, 2 | 17, 18; 14, 15 |
| 8, 5 in different blocks (C3) | 8, 19, 16, 12, 15, 5 | 13, 14; ring 6 and 7 |
| 10, 2 in different blocks (C3) | 10, 18, 12, 13, 2 | ring 1; 14 |
| 10, 5 in different blocks (C3) | 10, 18, 12, 15, 5 | 13; 16 |
<!-- END PATHS 350 -->

Let 1 = 6 = 8 = 10 = a and 2 = 5 = b. For the colours of (3, 4) we may assume (a, c), (c, a) or (c, d). Put 17 =
a. Then 12, 16, 19, 20, 18 have colours b, c, d, and if 12 = α, the vertices 16, 19, 20, 18 form a walk from α
along the labels at 7, 7, 9, 11 whose end is not α. We say α is *blocked* if there is none, that is, if the walk
from α is forced and returns to α. The front allows:

| (3, 4) | 12 | 13, 14, 15 |
|---|---|---|
| (a, c) or (c, a) | c | d, b, d |
| (c, d) | b | d, a, c |

So the word extends unless c (in the first line) or b (in the second) is blocked. Forced walks returning to c or
b: there are four label words for each, so 12 words are left over.

*Two common swaps.* Take ad | bc. In the words left over whose labels are not all d, look at the swaps at

| (3, 4) | first swap | front after it | second swap | front after it |
|---|---|---|---|---|
| (a, c) | {3} | 12 = b; 13, 14, 15 = c, a, d | {4, 5} | 12 = b; 13, 14, 15 = d, c, d |
| (c, a) | {4} | 12 = b; 13, 14, 15 = d, a, c | {2, 3} | 12 = b; 13, 14, 15 = d, c, d |
| (c, d) | {4} | 12 = c; 13, 14, 15 = d, b, d | {5} | 12 = c; 13, 14, 15 = d, a, b |

These swaps do not touch the labels, and the vertex 12 changes between b and c. By the Walk Lemma (b), b and c
are both blocked only if all labels are d. So the result extends. In the list such lines are marked "common
swap"; each entry with labels not all d uses both or some of them.

<!-- BEGIN LIST 350 -->
```
 1. abacbababab  split ad | bc, k = 5, window
      3                        abdcbababab  common swap
      4 5                      ababcababab  common swap
      6                        abacbdbabab  E bcdacaddc
      7                        abacbacabab  E cdbdbaddc
      8                        abacbabdbab  E cdbddbdac
 2. abacbabadad  split ad | bc, k = 3, window
      3                        abdcbabadad  common swap
      4 5                      ababcabadad  common swap
      6                        abacbdbadad  E bcdaadccb
 3. abacbadabab  split ad | bc, k = 4, window
      3                        abdcbadabab  common swap
      4 5                      ababcadabab  common swap
      6 7 8                    abacbdadbab  E bcdacadbc
      9                        abacbadacab  E cdbdbadcb
 4. abacbadadad  split ab | cd, k = 4, window
      4                        abadbadadad  E dcbcbaccb
      5 6                      abacabdadad  E cdbdadbbc
      7                        abacbacadad  E cdbdbabdc
      8                        abacbadbdad  E cdbdbdbac
 5. abcabababab  split ad | bc, k = 5, tail family
      2 3 4 5 6 7 8 9 10 11    acbdcdcdcdc  E cdabadbba
      2 3                      acbabababab  common swap
      7 9 11                   abcabacacac  E cdbdbaddb
      9 11                     abcababacac  E cdbddabcd
      11                       abcabababac  E cdbddabcd
 6. abcababadad  split ad | bc, k = 3, window
      2 3 4 5 6 7              acbdcdcadad  E cdabadbbc
      2 3                      acbababadad  common swap
      4                        abcdbabadad  common swap
 7. abcabadabab  split ad | bc, k = 4, window
      11                       abcabadabac  E cdbdbabcd
      2 3 4 5 6 7 8 9 10 11    acbdcdadcdc  E cdabbdbca
      2 3                      acbabadabab  common swap
      4                        abcdbadabab  common swap
 8. abcabadadad  split ab | cd, k = 4, window
      3                        abdabadadad  E dcbcbaccb
      4 5 6                    abcbabdadad  E cdadadbbc
      7                        abcabacadad  E cdbdbabdc
      8                        abcabadbdad  E cdbdbdbac
 9. abcdbacacac  split ad | bc, k = 5, window
      4                        abcabacacac  common swap
      5                        abcdcacacac  common swap
      6                        abcdbdcacac  E bdacacddb
      7                        abcdbabacac  E bdaccaddb
      8                        abcdbacdcac  E bdacdcdab
10. abcdbacadad  split ad | bc, k = 3, window
      4                        abcabacadad  common swap
      5                        abcdcacadad  common swap
      6                        abcdbdcadad  E cdbaadbbc
11. abcdbadacac  split ad | bc, k = 4, window
      4                        abcabadacac  common swap
      5                        abcdcadacac  common swap
      6 7 8                    abcdbdadcac  E cdbabadcb
      9                        abcdbadabac  E bdaccadbc
12. abcdbadadad  split ac | bd, k = 5, tail family
      2 3 4 5 6 7 8 9 10 11    adabdcbcbcb  E bcdaacdda
      2                        adcdbadadad  E dbacbaccb
      7 9 11                   abcdbababab  E bdaccaddc
      9 11                     abcdbadabab  E bdaccacbd
      11                       abcdbadadab  E bdaccadbc
```
<!-- END LIST 350 -->

Reader: 16 pairs and paths, 3 for the rule, 1 for the 12 words, 6 for the common swaps (17 lines of the list),
32 other lines: **58**.

## 8. Candidates (not results)

- **349** (ring 11). Every step of the proof passes, but it has 64 things to check, more than the limit of about
  60 set for this work. It is section 7 word for word, with these changes: 16 is a six and sees 6, 7, 8; 19 sees
  8, 9; 20 is a five and sees 9, 10; so the labels stand at 7, 9, 9, 11. The merge, the colours of 12, 13, 14,
  15 and the common swaps are the same. In the table of paths two rows must be changed, because 20 is not
  adjacent to 8: for 1, 8 the path 1, 12, 16, 8 (counted: 13; 17), and for 8, 10 the path 8, 19, 20, 10 (ring 9;
  12). The other rows hold as they stand. The list has 12 entries and 38 lines besides the common swaps
  (`results/merge_walk/configuration-349.txt`); two of its entries use no common swap although their labels are
  not all d.
- **105** (ring 11) *was* a candidate here and is a result now: Theorem E of the draft L011 proves it in words,
  with another merge, {1, 3, 5, 7, 9}, and 22 things to check. The earlier record: with the merge {1, 3, 5, 7},
  {8, 10} 15 constant colourings do not extend; the list has 15 entries and 55 lines and is checked
  (`results/merge_walk/configuration-105-earlier-list.txt`). With 15 pairs for safety and a rule for the
  extensions it is above 70. The rule was never written.
- **3** (ring 8), merge {1, 4}, {6, 8}: a list of 16 entries and 42 lines is checked
  (`results/merge_walk/configuration-003.txt`). With the pairs and the five colourings that extend it may stay
  below 60. But 13 of the 18 constant colourings do not extend, so this is a table with no idea behind it, and
  it was not written up.
- Shortest lists found (made only of windows, fans and tail families), each too long: 396: 63 lines; 25: 77; 6:
  81; 324: 82; 202: 85; 236: 88; 134: 89; 71: 136; 70: 137; 109: 140; 72: 153. These numbers come from a search
  program that is not in the repository; the lists are not kept and no checker has read them. (396 has a proof in
  words by now, Theorem G of L011; 324 has a list in the draft [L012](draft-L012-added-edges.md) and a proof in words in the draft
  [L016](draft-L016-odd-fans.md).)
- **236** (ring 12), merge {1, 7, 9, 11}, {2, 4, 6}, and **390** (ring 12), merge {1, 5, 7, 9, 11}, {2, 4}: 58
  constant colourings do not extend, but each of them falls to a single Kempe step (`src/check_merge_walk.py`).
  This is the pattern of Theorem C, so an argument in words may exist. For 236 one was sketched, not finished.
- By the ranking also interesting (few steps deep, or few exceptions), with no short list found: 355, 97, 98,
  107, 108, 326, 121, 7, 111, 51. (107 and 108 have a proof in words by now, Theorem F of L011.)

## 9. The same proofs without patterns

*By hand; no program checks the proofs of this section.* With it the proofs rest on L004 and on Facts 1 and 2 of
the draft L009, and L007 is not needed. Fact 1 of L009 is (S1). Fact 2 there says that the graph H = T − K,
together with a circuit z₁z₂…z_r, a vertex z adjacent to all z_i, and the edges from z_i to the image ℓ(i) of
the ring vertex i, is planar; call this graph H⁺. The proofs of both facts do not use that K is a wheel. Two
more things of L007 have to be replaced: Lemma 5, which is (S2), and Theorem 1 with Lemmas 8 and 10.

**Fact 3′ (the merge).** Let the merge be non-crossing and safe. Then H has a 4-colouring that is constant on
every block.

*Proof.* The proof of Fact 2 of L009 gives a continuous map Φ of a round disc Δ, with the ring positions on its
boundary, to the sphere; inside Δ it is one-to-one, and the image of the inside does not meet H. In Δ choose for
every block β a point w_β inside the convex hull of its positions and join it to these positions by straight
segments. As the merge is non-crossing, the hulls are disjoint. The image of the segments under Φ, together with
H, is a plane graph. By safety, different blocks have no image in common, so the edges at the different w_β can
be contracted (of several edges from w_β to the same vertex all but one are deleted first). The result is H with
the images of each block made into one vertex. It is planar. A loop would come from an edge of H between two
different images of one block; safety excludes it. It has fewer vertices than T and no more edges, so it has a
4-colouring. ∎

**Traces.** Let f be a 4-colouring of H that shows the ring colouring κ, that is, κ gives position i the colour
f(ℓ(i)). Fix a split. A *chain* is a connected component of the graph formed by the vertices of H whose colours
are in one of the two pairs, with the edges of H between them. Two positions are in the same *trace*, written i
~ j, if their images are in the same chain. A trace consists of positions of one type, and it is a union of
arcs, because the image of a ring edge that is not a change edge joins two vertices of one chain. Positions with
the same image are in one trace. If the two colours of each pair are exchanged on all chains that belong to a
union U of traces, f becomes another 4-colouring of H, and it shows the swap of κ at U. So:

> **(S3′)** If κ is in S, then for each split the positions are divided into traces, and swapping any union of
> traces gives again a colouring in S.

**Separation Lemma.** Different traces do not cross: there are no positions i, j, i′, j′ in this order around
the ring with i ~ i′, j ~ j′ and i ≁ j.

*Proof.* Let D and A be the chains of ℓ(i) and of ℓ(j). They have no vertex in common. Cut the circuit z₁…z_r of
H⁺ into four paths Z₁, …, Z₄, following each other in this order, that contain the vertices z with the indices
i, j, i′, j′. The sets {z}, Z₁ ∪ D, Z₂ ∪ A, Z₃, Z₄ are disjoint, and each is connected. Any two of them are
joined by an edge: z to all others; consecutive paths by an edge of the circuit, also Z₄ and Z₁; Z₃ to D by the
edge from index i′; Z₄ to A by the edge from index j′. Contracting each set to one vertex gives the complete
graph K₅, which is not planar. But H⁺ is planar. ∎

**Arc facts for traces.** (i) If exactly one arc lies between two positions P ~ Q on one of the two ways round,
it is a trace. (ii) If three arcs X, Y, Z lie there in this order, and P ≁ Y, then Y is a trace and X ∪ Z is a
union of traces.

*Proof.* An arc between P and Q that is not in the trace of P has the rest of its trace between P and Q too, by
the Separation Lemma. In (i) there is no other arc, and the arc has the other type than P. In (ii) X and Z have
the other type than P and Y; so Y is alone, and the traces of X and of Z stay within X ∪ Z. ∎

**Windows, fans, tail families for traces.** For each of these families of a split with 2k change edges, k ≥ 2,
some member is a union of traces.

*Proof.* *Fan.* Let X₁, …, X₂ₖ be the arcs in order from the change edge e, and X_m the last one in the trace of
X₁. By its type m is odd. No arc after X_m is in one trace with an arc up to X_m, by the Separation Lemma and
the choice of m. So X₁ ∪ … ∪ X_m, a member of the fan, is a union of traces.

*Window.* Let A₁, …, A_k be its arcs and O₁, …, O_k the other arcs, in ring order. Suppose no A_j is a trace. If
two of the A's are in one trace, take two such with the fewest arcs between them. They have the same type, and
the arc next to one of them, on the way to the other, has the other type; it is an A and lies in another trace.
It is not a trace by itself, so it has a companion, and by the Separation Lemma this lies between the two as
well, so it is an A too. These two are closer together, a contradiction. So each A_j has a companion C_j among
the O's. The A_j are in different traces, so the C_j are different and, as traces do not cross, they come in the
reverse order: C_j = O_{k+1−j}. But O_{k+1−j} is 2k+1−2j steps after A_j, an odd number, so the types differ, a
contradiction.

*Tail family:* the proof of Lemma T, with "trace" for "block". ∎

With this, "block" is to be read as "trace", and "for every pattern" as "for every division into traces", in
sections 2 to 7; nothing else changes. (In Case 2 of Theorem B "{p} ∪ I is a block" becomes "is a union of
traces"; the same for {g, y} in Theorem D.)

*What is checked by program.* The Separation Lemma allows only divisions of the arcs into classes of one type
that do not cross. For k change-edge pairs there are more of them than patterns (55 against 14 for k = 4).
`src/check_merge_walk.py` goes through the steps of Theorems A to D also for all these divisions, for smaller
members (section 12), and it finds for each entry of the lists, and for each of them, a swap that is at a union
of classes; the arc facts and the three kinds of families are tested so for k ≤ 6.

## 10. The ranking

`results/merge_walk_ranking.csv` has one row for each of the 496 configurations of ring size at most 13 (all of
the 633 with r ≤ 13; the 137 of ring size 14 were not done), and two lines before the names of the columns that
say how it was computed. All numbers are up to renaming colours. It gives

- the number of rotations and reflections of the ring that extend to the free completion (`symmetries`);
- the number of non-crossing merges that pass Lemma C of L004 (`safe_merges`), and how many of them have no
  constant colouring in C′, the largest consistent set (`safe_merges_without_constant_colouring_in_Cprime`). For
  *consistent* see L001 and L007. Only then can Kempe steps finish the proof; we call such a merge *usable*;
- up to four usable merges with the fewest constant colourings that do not extend (`fewest_1`, …), and up to two
  with the least depth (`shallow_1`, `shallow_2`). For each: the number of constant colourings, of those not
  extending, the same up to symmetries of configuration and merge, and the least depth. The *depth* is the
  number of rounds until the last one is removed, if in each round every ring colouring is removed that one
  Kempe step can remove;
- the numbers of contracts of one edge, and the best one. A *contract* of one edge means that one edge of S₀
  with an end in K is contracted in place of a merge (L004, Theorem B(b), with the conditions of RSST quoted in
  `src/reducibility.py`);
- the length of the shortest list found by the search programs, and the state in this draft.

The table was made by search programs that are not in the repository. The command `python -m
src.check_merge_walk ranking` (about six minutes) computes again, for all 496 rows and without a difference: the
symmetries, the numbers of safe and of usable merges, and for each of the 2234 merges named that it is safe and
usable and its four numbers. It does not compute again: that the merges named are the best ones, the contracts,
and the lengths of lists. An independent reader had computed, for all rows and without a difference, the number
of contracts of one edge that allow no colouring in C′, by a program that is not in the repository either; the
best contracts were compared only for configurations 8 and 12.

An empty field means *not found by this search*. For merges this is a complete search over the merges that pass
Lemma C; other merges may be safe too. For lists it means very little.

## 11. What was tried and failed

- **No usable merge.** For 123 of the 496 configurations every merge passing Lemma C has a constant colouring in
  C′. They are 4; 29, 34, 36, 328; ten of ring 11 (40, 52, 60, 124, 330, 334, 336, 339, 342, 404); 37 of ring
  12; 71 of ring 13.
- **Contracts of one edge.** Of the 496 configurations 411 have a contract of one edge without a colouring in
  C′, among them 67 of the 123 without a usable merge, which is a use of them. But they leave far more
  colourings: 81 instead of 1 for configuration 12, 32 instead of 1 for configuration 8. No proof in words came
  out of them. (These counts come from the table; the contracts were not computed again in the repository.)
- **Odd hub degree.** The proofs of Theorems A and B fail for odd d for certain label words, and we found no
  single step that repairs this uniformly. For 12 and 38 the words needed lists with helpers. For Theorem C with
  d = 5 and Theorem D with d = 5 and d = 6 (all sixes) it is similar.
- **Theorem C with d = 6 and only sixes** (ring 14, not in the list of 633): the argument fails for the label
  word bdbcb. For Theorem D with d = 6 and a pair (ring 10, not in the list of 633) no words are left over, so
  its argument is complete there. For d = 7, and for d = 8 with one pair or none, words are left over again; for
  d = 8 with two pairs (ring 12, not in the list of 633) none are.
- **Uniform rules.** For ring ≤ 12 a program looked for merges where one rule of the form "take the split that
  pairs the colours of positions p and q", applied in rounds, settles all words. It found some for 12 of the 302
  configurations: 1, 2, 5, 12, 19, 21, 38, 51, 77, 82, 99, 105. The rules for 21 and 82 became Theorems A and B.
  For 105 there is a merge, {1, 3, 5, 7}, {9, 11}, with only three words left over and the rule p = 2, q = 8,
  three steps deep; but the shortest derivation found for it has 13 entries and 62 lines, seven of them with
  families of their own.
- **Longer lists.** The search for lists of windows, fans and tail families ran over all 373 configurations with
  a usable merge and r ≤ 13, with a time limit and a limit on helpers. It found lists for 32 of them (and a
  separate run over more merges one for configuration 6), counting 19, 77 and 99, which need no Kempe step. For
  the others nothing was found; this says nothing about existence. Two earlier versions were stopped as too
  slow.
- **The programs of these searches** (uniform rules, lists, ranking) are not in the repository. What they found
  is checked here as far as it is printed or in `results/merge_walk/`; what they did not find is no statement.

## 12. Programs

`python -m src.check_merge_walk` (about a minute) and `python -m src.test_merge_walk` (about half a minute). The
programs are pure Python; `numpy` is used only for the largest consistent set (through `src/reducibility.py`)
and in the mode `ranking`. The files read are those of `results/merge_walk/`, one for each of the 14
configurations, for the candidates 349 and 3 and for the earlier list of 105: the merge, the path for each pair,
and the list. The files of 105, 107, 108 and 396 there belong to L011 (`src/check_hubs.py`). Results
of 2026-12-24:

- **Theorems A to D**, for every member with ring size at most 15 for A (123 with d even, 124 with d odd) and B
  (30 and 31), every member with d = 5, 6 for C (13) and with d = 5, …, 8 for D (18). The program builds the
  free completion from the notation of the text. It confirms the ring order and what each vertex sees; the path
  given in the text for each pair of merged positions, and safety once more with the repository's own test of
  Lemma C (`partition_is_safe`); the colouring rule for every constant colouring, by the colouring it describes;
  for every colouring left over and every pattern the case that applies, that the sets named cover the positions
  concerned, that what is swapped is a union of blocks (or one block, where the text says so), the claim on the
  walk, and the new colouring as described. For even d nothing is left over in A and B; for odd d the words left
  over have the form proved in sections 2 and 3; for C and D they are those named in sections 4, 5 and 11. For
  rims of 7, 9, …, 15 fives alone every constant colouring extends.
- **The same for all divisions into classes** (section 9) in place of the patterns: A and B up to ring size 11,
  C as above, D with d = 5, 6.
- **The configurations**: that the ten configurations of sections 2 to 5 are the members named, with the
  vertices named; every path of the 17 tables, with only the vertices named on the two sides counted; every line
  of the 13 lists; every entry for every pattern and every division into classes; the kind of each family; the
  marks "helper" and "common swap"; the rules of sections 6 and 7, and the common swaps, by the colourings they
  describe; and that the words the text leaves over are exactly the entries that are not helpers. For 105 and 3
  no rule is written; there the program compares with the constant colourings that do not extend.
- **Independently of the arguments in words**: the constant colourings that neither extend nor stand in the list
  fall to one Kempe step each (found by trying all swaps), and no constant colouring is in the largest
  consistent set computed by `src/reducibility.py`.
- **Tools**: the Walk Lemma for up to 8 labels; the List Lemma for circuits of 3 to 6 vertices, lists from four
  colours; the arc facts and the windows, fans and tail families for k ≤ 6; the label words named in Theorems C
  and D; the case distinctions for the two families of 344.
- **This text**: the lists, the tables of paths and the table of results between the marks `BEGIN` and `END` are
  compared with the files and with what is computed, the number of lines of each list, and the two changed rows
  for 349, which are read from section 8; the two old rows are refused for 349.
- **Damage**: `src/test_merge_walk.py` changes files, text and steps, one place at a time: 6368 changes; each is
  refused for the reason expected. It also computes patterns, divisions, walks, extensions, sides of paths and
  symmetries in a second way.
- `python -m src.check_merge_walk ranking` computes a part of the ranking again (section 10).

**By hand only** (no program checks them): the general proofs in sections 1 to 5 beyond the sizes above, in
particular Theorems A and B for ring sizes above 15 and Theorem D for d > 8; all of section 9 except what its
last paragraph says; the statements taken from L004, L007, L009 and RSST; that the prose describes the same
steps as the programs; the counts "things to check" other than lines and pairs; the entry numbers named in the
prose; and in sections 8, 10 and 11 what is said there to come from programs that are not in the repository.

## Record

- **Errors made and corrected.** A safety path in Theorem D (for g and v) was first written with the wrong rim
  vertex and was rejected by the check. The search missed the list for 12 until second-level helpers were
  allowed. The list for 383 first needed comparisons with patterns; this led to Lemma T. The first draft of
  section 7 had two colours exchanged in the last row of its table; found on rereading against the checker.
- **Found by the first reader.** Section 8 said that the table of paths of 350 holds for 349 as it stands; two
  of its paths do not exist there. Theorem D had an argument but no statement. The List Lemma was quoted from
  another file that the status did not name. No program compared the words left over by the rules of sections 6
  and 7 with the entries of the lists: a left-over entry could be deleted and every check still passed. The
  lists were in fact complete; the checkers now make the comparison.
- **Limits of the checks.** The programs check the steps of the arguments on every member up to the stated ring
  size, not the general proofs. Theorems A and B for larger d rest on the text alone.
- **Second reading, 14 corrections**, each checked again before it was taken in. The definition of a minimal
  counterexample was the property "every plane graph without loops with fewer vertices and no more edges has a
  4-colouring", which is weaker than RSST's definition, so that (2.1) could not be quoted for it; the draft L007
  had the same fault and is mended with this one. The ring orders printed in Theorems B and D lacked the last
  label. The list of what is used of L007 named Lemma 9, which is not used, and not Lemma 8. Stretch, separate,
  cross, helper, "(as …)", "common swap" and contract were not defined. The other corrections are clearer
  wording, the case i = e in Theorem A, the clause on position 3 in the second family of 344, which was never
  used, and the statements for odd d, which are now proved.
- The proof for odd d after Theorem A proposed in that reading had an error of parity: it said that e − i is
  even, where it is odd; so the number of c's came out wrong against its own statement. The statement was right.
  The proof above is a new one.
- When the checkers were rewritten for the repository, the counts of members, colourings, patterns and cases for
  Theorems A and B were the same as those of the first programs. For Theorem C 124 patterns fewer are looked at,
  because the names c and d are given in the order of the text and so the other split is sometimes tried first;
  the words left over are the same.
