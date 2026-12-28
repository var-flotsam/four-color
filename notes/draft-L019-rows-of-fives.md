# L019 — Four families of configurations with a hub and a row of fives, for every size

**Status:** draft. Theorem 1 is a hand proof for every size. Theorems 0 and 2 to 6 are proofs by tables that are the same
for every size: a search program found the tables, programs check them, and **no person has gone through the tables of
Theorems 2 to 6 as a whole.** Not adopted; not formalized. Nothing here is counted as coverage: that is decided in
`lemmas/`.

*Reading.* Two readers besides the writer went through this draft, the first through an earlier version, the second
through the version before the shorter table for Theorem 3, and neither refuted anything. The second read by hand: Lemmas
P, D, N, M and K, the Row Lemma and the crossing test, for every m; all of Theorems 0 and 1; Lemmas 1 to 12 of Theorem 2
and Lemmas 1 to 14 of the first table of Theorem 3. A third reader went through the shorter table for Theorem 3 only and
refuted nothing; by hand he read 14 of its 20 lemmas: 1 to 7, 9 to 12, 17, 18 and 20. **Read by hand by nobody:** Lemmas 13
to 27 of Theorem 2, Lemmas 8, 13 to 16 and 19 of Theorem 3, and the tables of Theorems 4, 5 and 6. All three tested the
tables they read, as they were at the time, with programs of their own that read the printed text. The second reader did
not repeat section 10. The changes of wording made after the second and the third report are in the record at the end; no
reader has seen them.

*A shorter arrangement* of Theorem 1 alone, in the form of a lemma and on one foundation with Theorem O of L016, is the
proposal [proposed-lemma-odd-fans.md](proposed-lemma-odd-fans.md) (not adopted).

A *hub* is a vertex h of any degree N. All configurations here have a hub, a fixed *end piece* next to it, and around the
rest of the hub a *row* of vertices of degree 5 (*fives*) that gets longer with N. Numbers like 8 and 344 are those of the
list of 633 configurations of Robertson, Sanders, Seymour and Thomas (RSST).

| Theorem | Family, hub N: not in a minimal counterexample | Members among the 633 | Lemmas | Kind of proof |
|---|---|---|---|---|
| **1** | **HexTail, every even N ≥ 6** | 8, 344 | 5 | **in words**, section 6 |
| 0 | Fan2, every odd N ≥ 5 | 1 | 3 | table, an exercise, section 7 |
| 2 | HexTail, every odd N ≥ 7 | 38, 583 | 27 | table, section 7 |
| 3 | Heptagon, every odd N ≥ 5 | 24, 113 | 20 | table, section 7 |
| 4 | HexFan, every even N ≥ 6 | 5, 329 | 31 | table in `results/row_families/hexfan-even.txt`, section 8 |
| 5 | HexFan, every odd N ≥ 7 | 27, 572 | 38 | table in `results/row_families/hexfan-odd.txt`, section 8 |
| 6 | Heptagon, every even N ≥ 8 | 405 | 171 | table in `results/row_families/heptagon-even.txt`, section 8; long |

*Not covered:* HexFan with N = 5 (configuration 2) and Heptagon with N = 6 (configuration 27, which is also HexFan with N
= 7 and so in Theorem 5). Section 10 says what else was tried.

**What it rests on.** (1) RSST, *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997), numbers (2.1) and (3.3), as
the adopted text [L004](../lemmas/L004-counting-relations.md) quotes them in its section on Lemma C, and the statements
C0, C1 and C2 proved there. (2) Section 3 of the draft [L016](draft-L016-odd-fans.md), that is, (P2) and Lemma 3 there;
section 3 below says why its proof holds here. The rest is proved here. In particular Lemma 1 of the draft L012 (added
edges) and rule (S3) of the draft L010, on which an earlier version rested, are not needed.

**How long it is.** The reference counts of this project are the two columns "List" and "Word by word" of the draft
[L012](draft-L012-added-edges.md). Both count the entries of a list for one configuration. Each theorem here is one proof
for a whole family and has **no list, so it has no value in either column**, also not for its members among the 633. For
orientation only, and not to be compared with those columns or with the limit of about 60:

<!-- BEGIN COUNTS -->
| Theorem | Family | s | Lemmas | Lines | New fronts | Fronts that the reducer allows |
|---|---|---|---|---|---|---|
| 0 | Fan2, odd hub | 6 | 3 | 6 | 9 | 6 |
| 1 | HexTail, even hub | 8 | 5 | 11 | 13 | 24 |
| 2 | HexTail, odd hub | 9 | 27 | 56 | 107 | 36 |
| 3 | Heptagon, odd hub | 8 | 20 | 42 | 67 | 18 |
| 4 | HexFan, even hub | 8 | 31 | 67 | 97 | 24 |
| 5 | HexFan, odd hub | 9 | 38 | 78 | 137 | 36 |
| 6 | Heptagon, even hub from 8 on | 11 | 171 | 366 | 874 | 144 |
<!-- END COUNTS -->

("Lines" are the swaps that are named. "New fronts" are the results that a reader has to look at.)

**Prior work.** *The statements are not new, and four of the reducers are not new either.* The public repository
`github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence) states that these families are reducible for
every size, and reports this as checked by the Lean kernel. Its pages name Jeff Patti, with an AI assistant, as authors.
Its proofs were not built or judged here. **The names of the families and the reducers of Theorems 0, 1, 2 and 3 are taken
from there;** the reducers of Theorems 4, 5 and 6 are others and were found here, as were all lemmas and tables. That the
ring colourings of such a family fall into finitely many classes that do not depend on the size is not new either: the
pages there do this, with other classes. The note [outside-families.md](outside-families.md) says more, and section 10
what is known about Fan2.

## 1. The configurations and the words

**The row.** Let m ≥ 0. The ring is the circuit 1, 2, …, r with r = s + 2m, where the number s is fixed for the family.
The ring vertices 1, …, s are the *front*. The row consists of the fives f₁, f₂, …, f₂ₘ. The five fᵢ is joined to h, to
the ring vertices s + i − 1 and s + i, and to its neighbours in the row; f₂ₘ is joined to 1 as well. The last vertex of
the end piece before the row is called **u**. It is joined to h, to s and to f₁. **If m = 0, there is no row and r = s.
Then "f₁" in the list of neighbours of u means the ring vertex 1, and "f₁, …, f₂ₘ" in the list of h means nothing** (h has
the vertex 1 in its list already). In every family 1 and 2 are neighbours of h.

K is the set of h, the end piece and the row. Here are the two members of Theorem 1 among the 633. Its end piece is x, y,
z, w, u, its s is 8, and N = 6 + 2m. Every edge is drawn but those at h that the figure names.

Configuration 8 (m = 0, N = 6), a ring with 8 vertices:

<!-- BEGIN FIGURE 8 -->
```
    . - - - - - - - - - 2 - - - - - - - - - .
    |                   |                   |
    |                   |                   |
    |                   h                   |
    |                                       |
    |         (h is joined to every         |
    |        vertex of the next row)        |
    |                                       |
    3---------x---------y---------u---------1
     \       /|\       / \       / \       /
      \     / | \     /   \     /   \     /
       \   /  |  \   /     \   /     \   /
        \ /   |   \ /       \ /       \ /
         4----5----z---------w---------8
              |   / \       /          |
              |  /   \     /           |
              | /     \   /            |
              |/       \ /             |
              6---------7--------------'
```
<!-- END FIGURE 8 -->

Configuration 344 (m = 1, N = 8), a ring with 10 vertices:

<!-- BEGIN FIGURE 344 -->
```
    . - - - - - - - - - - - - - - 2 - - - - - - - - - - - - - - .
    |                             |                             |
    |                             |                             |
    |                             h                             |
    |                                                           |
    |                   (h is joined to every                   |
    |                  vertex of the next row)                  |
    |                                                           |
    3---------x---------y---------u---------f1--------f2--------1
     \       /|\       / \       / \       / \       / \       /
      \     / | \     /   \     /   \     /   \     /   \     /
       \   /  |  \   /     \   /     \   /     \   /     \   /
        \ /   |   \ /       \ /       \ /       \ /       \ /
         4----5----z---------w---------8---------9---------10
              |   / \       /          |
              |  /   \     /           |
              | /     \   /            |
              |/       \ /             |
              6---------7--------------'
```
<!-- END FIGURE 344 -->

**All members are configurations in the sense of RSST,** also those that are not among the 633. This is needed because
their (3.3) is used. The regions inside the ring are triangles, the ring has no chord, and r ≥ 6. What else has to be
seen is: every vertex of K has at least five neighbours; its ring neighbours follow each other around it; and K stays
connected when one vertex v is taken out. (RSST ask a little less in the last point.) For m = 0 these are finite checks,
made by program. The size does not matter: the degrees in the end piece do not depend on m, a five of the row has degree
5, and h has degree N ≥ 5. If v is not h, the rest of the row hangs on h, and what is left of the end piece is as for m
= 0. If v is h, the row is a path that begins at u, and the end piece is as for m = 0.

**Words.** T is a *minimal counterexample*: a plane graph without loops that has no 4-colouring, with as few vertices plus
edges as possible. Suppose that one of our configurations *appears* in T, in the sense of RSST. H is T without K. A *word*
is a colouring of the ring with the colours a, b, c, d in which neighbours on the ring differ. It *extends* if K can be
coloured as well, so that all neighbours differ. **S** is the set of words that the 4-colourings of H show on the ring.
(By Lemma D below the ring is a circuit of H.) Renaming the colours leads from words of S to words of S.

> **(S1)** No word of S extends.

Otherwise the colouring of H and that of K would together be a 4-colouring of T: every edge of T at a vertex of K goes to
a neighbour that the lists name.

In all words below the vertices s, s + 2, s + 4, …, r have the colour **a**. The colours of s + 1, s + 3, …, r − 1 are the
**labels**. They are b, c or d, and there are m of them. So a word is a front followed by label, a, label, a, …. "Labels
c, d" means that only these letters occur; not both need occur, and there may be none. ∅, {c}, {cd} are *sets of labels*:
no label at all; only c occurs; c and d both occur. The addition "m ≥ 1" in the first line of a lemma means that there is
at least one label: "labels c, d, m ≥ 1" are the sets {c}, {d}, {cd}, and "all labels d, m ≥ 1" is the set {d}. **p is the
colour of the ring vertex 1.** It is never a, as 1 is a neighbour of r.

## 2. The surroundings in T

When K appears in T, there is by (3.3) of RSST a map φ of the disc with K and its ring into T. It leaves K as it is, and
at every vertex of K it carries the edges one-to-one to all edges of T there, in the same order. It may give two ring
vertices the same image. L004 says this in detail. We use from there

- **C0, C1**: a ring vertex goes to a vertex outside K, and two ring vertices with a common neighbour in K have different
  images. This includes neighbours on the ring.
- **C2**: let P be a path from a ring vertex v to a ring vertex w with all inner vertices in K, and let C be the circuit
  φ(P), or φ(P) with one more edge of T from φ(v) to φ(w). Then the vertices of K on different sides of P lie strictly on
  different sides of C; and a ring vertex joined to an inner vertex of P goes strictly to the same side as the vertices of
  K on its side of P, unless its image is φ(v) or φ(w).
- **(2.1) of RSST**: T is a triangulation, and it has no *short circuit*, that is, no circuit with at most 4 edges that
  has a vertex on both sides, and none with 5 edges that has at least two vertices on both sides.

**Lemma P (paths).** Let P be a path with d edges from a ring vertex v to a ring vertex w, all inner vertices in K.
*Count* on each side of P vertices of K, and ring vertices joined to an inner vertex of P.

1. Let 3 ≤ d ≤ 5, and let every counted ring vertex have an image known to differ from φ(v) or from φ(w). If at least one
   vertex is counted on each side, for d = 5 at least two, then φ(v) ≠ φ(w).
2. Suppose that all ring vertices have different images. Let v and w not be neighbours on the ring, 2 ≤ d ≤ 4. If at least
   one vertex is counted on each side, for d = 4 at least two, then φ(v) and φ(w) are not adjacent in T.

Of two ring vertices counted on one side the images have to be different.

*Proof.* 1. If φ(v) = φ(w), then φ(P) is a circuit with d edges. A counted ring vertex goes neither to φ(v) nor to φ(w),
because these are the same. So by C2 the counted vertices lie strictly on the two sides of the circuit. They are
different, so the circuit is short. 2. An edge of T from φ(v) to φ(w) makes φ(P) a circuit with d + 1 edges, and it is
short for the same reason. ∎

(These are C3 and C4 of L004. New is only that in 1 the images may be known to differ for any reason, not just by C1.)

**Lemma D.** *In all families of this draft all ring vertices have different images.*

*Proof.* Neighbours on the ring have, by C1. All other pairs follow from Lemma P, part 1, in this order. For f₀ read u, so
that s + i is joined to fᵢ, and for i < 2m also to fᵢ₊₁.

- *s + i and s + j with 0 ≤ i, i + 2 ≤ j ≤ 2m.* If j = i + 2: the path s + i, fᵢ₊₁, fᵢ₊₂, s + j; on the sides lie s + i +
  1, which has a common neighbour with both ends, and h. If j ≥ i + 3: the path s + i, fᵢ₊₁, h, fⱼ, s + j; on the sides
  lie fᵢ₊₂ and u.
- *1, 2 or 3, where it is a neighbour of h, and s + i with i ≥ 1.* The path goes over h and fᵢ. On one side lies u. On the
  other side lies 1 for the vertices 2 and 3, and fᵢ₊₁ for the vertex 1; for i = 2m the vertex 1 is a neighbour of s + i.
- *1 and s, if m ≥ 1.* The path 1, h, u, s; on the sides lie f₁ and x. (For m = 0 they are neighbours.)
- *Any other vertex c < s of the front and s + i with i ≥ 1.* The table **ARMS** of the family has a path from c to h that
  does not meet u. Go on with fᵢ and s + i. On one side count 1 and 2, whose images are different from each other and, by
  the second point, from that of s + i. On the other side count the vertices of K that the table names.
- *Two vertices of the front.* The table **RING** of the family. A row "1, 2 | 5, 6, 7 | h, y, z | x | u" stands for the
  six paths 1, h, y, z, 5 and so on, with x and u counted on the two sides. Counted ring vertices have a common neighbour
  with one end of the path. (Only in one row of Theorem 6, for 6 and 11, the reason is an earlier row.)

The paths of ARMS and RING have at most 5 edges, and where they have 5, two vertices are named for each side. The row of
fives lies between s and 1 on one side of the paths of RING and does not change what is counted. So the tables, which do
not name m, hold for every m. ∎

So from now on we write v for φ(v): the ring is a circuit of T, and *two vertices of K and the ring are joined by an edge
at K in T exactly if the lists of neighbours say so*. T may have further edges between ring vertices, outside.

**Lemma N.** *In every family two vertices of the ring that the table CONTRACTION puts into one block are not adjacent in
T.*

*Proof.* By Lemma P, part 2. Two vertices s + 2i and s + 2j, i < j:

- j = i + 1: the path s + 2i, f₂ᵢ₊₁, f₂ᵢ₊₂, s + 2j; on the sides lie s + 2i + 1 and h.
- j ≥ i + 2: the path s + 2i, f₂ᵢ₊₁, h, f₂ⱼ, s + 2j; on one side lie f₂ᵢ₊₂ and f₂ᵢ₊₃, on the other 1 and 2.

The other pairs stand in the table **BLOCKS** of the family; a row with s + 2j holds for every j from 1 to m. ∎

## 3. The reducer, and Kempe swaps

**Lemma M (the merge).** *For every family S contains a word with the properties that the row "gives" of its table
CONTRACTION names: every set in braces has one colour, and the colours named with ≠ are different.*

*Proof.* The table names one or two sets of vertices, M and M′, which have no vertex in common. In T delete all vertices
of K that are in none of them, and the edges in the last column. Then contract the edges in the third column. They form a
tree on each set (rows with f₂ⱼ stand for all j from 1 to m), so each set becomes one vertex. The new graph is planar.

*It has no loop.* A loop would come from an edge of T with both ends in one set that was neither contracted nor deleted.
If one end is in K, the lists of neighbours show it; the third and the last column name all these edges. If both ends are
on the ring, they are in one block, against Lemma N.

The new graph has fewer vertices and fewer edges than T, so it has a 4-colouring. Give every vertex of H the colour it has
there, where the ring vertices in a set get the colour of the vertex that the set became. This is a 4-colouring of H:
every edge of H is still there, and its ends became different vertices. So its word is in S. A set in braces has one
colour. The inequalities come from edges that are still there: h–2 gives that the block with h differs from 2, and in the
same way z–6 (Theorems 1 and 4), w–6 (Theorem 6) and x–h (Theorems 0 and 2) give the others. ∎

By this lemma s, s + 2, …, r have one colour in every family. We call it a.

**Splits, patterns, blocks.** This is section 3 of L016, in short. A *split* divides the colours into two pairs, for
example ab ∣ cd. An *arc* is a longest stretch of consecutive ring vertices with colours of one pair, its *type*. The
types alternate. A *pattern* joins the changes between arcs two by two by *chords* that do not cross. Two arcs are in one
*block* if no chord separates them; then they have the same type. To *swap* some blocks of one type means to exchange the
two colours of that type in all their arcs.

- **(P2)** If the arcs A, A′ are in one block and B, B′ in one block of the other type, then around the ring A and A′ do
  not separate B from B′. We say that *the chord from A to A′ and the chord from B to B′ do not cross*.

**Lemma K (consistency).** *Let w be a word of S, and take a split for which both pairs occur in w. Then there is a
pattern of w such that swapping any blocks of one type gives a word of S again.*

*Proof.* This is Lemma 3 of L016, stated there for fans. What its proof uses of a fan is this: K is connected; the ring is
a circuit of T; every ring vertex has a neighbour in K; and the union of the vertices of K with all edges and regions at
them is one side of the ring. The first is clear, the second is Lemma D. In the disc every ring edge lies on a triangle
with a vertex of K, which gives the third. For the fourth: the boundary of that union consists of ring vertices and of
those sides of the triangles at K that do not meet K, and these are the ring edges; so the union is open and connected,
does not meet the ring, and has its boundary on the ring, and it is a whole side. The rest of the proof there speaks only
of the ring, of H and of colours, and holds word for word. ∎

**How this is used.** To show that no word of some kind is in S, name a split and give, for *every* pattern of every such
word, a swap of blocks of one type after which the word extends or is already known not to be in S.

## 4. The Row Lemma

Colour h with some e, and let U(e) be the set of colours that u can get when h and the end piece are coloured properly.
Here f₁ is left out (for m = 0: the ring vertex 1 as a neighbour of u). U(e) depends on the front only. It is empty if a
ring neighbour of h has the colour e.

**Row Lemma.** Let w be a word with a at s, s + 2, …, r. It extends in each of these cases:

- **E**: U(a) contains a colour x ≠ p.
- **E\***: U(a) contains p, and p is among the labels.
- **H, hub e**: every label is e (or there is no label), e ≠ a, and U(e) contains a colour x ≠ p.

**R (a swapped beginning).** Let the vertices s, s + 2, … have the colour e ≠ a up to the first label L that is neither a
nor e, let the labels before L be a, and let the word go on after L as before: a, label, a, …, a. It extends if e ≠ p and
L ∈ U(a).

*Proof.* E and E\*. The hub is a. If m = 0, u only has to differ from the vertex 1, that is, from p: case E. (E\* needs a
label.) Let m ≥ 1. The fives f₁ and f₂ both see a and the first label, f₃ and f₄ both see a and the second label, and so
on. Besides, f₂ₘ sees p. Call the colour of u, f₂, f₄, … the *state*. If the state σ is not the label, the couple can take
the third colour and then σ again: the state stays. If σ is the label, the couple can take the two colours other than a
and σ in either order: *two states are possible*. Two possible states stay two. If the label is neither of them, both
stay; if it is one of them, that one leads to the two colours other than a and the label. At the end f₂ₘ has to avoid p.
In case E the state x is kept, or there are two states, and one of them is not p. In case E\* the state p is kept until
the first label p, and from there on there are two states.

H. The hub is e. Every five of the row sees e and a, on the ring and at h, so the fives can alternate in the two other
colours, beginning with the one that is not x. (x is one of these two: u sees s, which is a, and h.) Then f₂ₘ has the
colour x ≠ p. If m = 0, u = x ≠ p is all that is needed.

R. The hub is a, and u = L. Up to L the fives see only a and e, so they alternate in the two other colours, one of which
is L. The number of fives before the couple at L is even, so the last of them (or u) has the colour L. The first five of
the couple at L sees a, e, L and takes the fourth colour. The second sees L, that colour and a, and takes e. So the state
behind this couple is e ≠ p, and it goes on as in case E. ∎

**How results are written.** "`bcbacdba` E dbadc" means: the new word has this front, case E holds, and d, b, a, d, c are
colours of the end piece, in the order of its list, u last. The reader checks that they are proper with hub a (or the hub
that is named), and besides, with p the first letter of the *new* front:

- for E: the last colour is not p;
- for E\*: the last colour is p, and p is among the labels of the new word;
- for H: the last colour is not p, and every label of the new word is the colour of the hub (or there is no label);
- for R: the last colour is the letter L, and the new letter at s is not p.

"L5" means that the new word belongs to Lemma 5 of the same family, "(b ↔ c)" after this renaming. "L17 for ∅, {d}": these
are the sets of labels of the *new* word, before the renaming. "First label c" names the letter L of case R.

A result that begins with **W** (for "whole") comes from a swap of the arc of s when this arc is all of s, …, r. The swap
exchanges a with another colour at all these vertices. To have a at s, s + 2, …, r again, the same two colours are then
exchanged in the whole word. The front that is printed is the one after this renaming, and what follows W is read as
above. Section 5 has an example.

## 5. Lines, and why some line always applies

**Arcs of a word.** Front arcs are written by their vertices: "123 · 4 · 5" is the arc of 1, 2, 3, then those of 4 and of
5. Call the pair with a the *row type*. The arc of s has the row type; it goes on behind s as long as the labels are of
the row type. The **row** means all *other* arcs of the row type that contain one of s + 2, …, r. If the vertex 1 is of
the row type, its arc is joined to that of r and belongs to the row. (If there is no label of the other type, then s, …, r
is one arc, and it also contains 1 if that has the row type. This arc counts as the arc of s and not as part of the row.)
The labels of the other type are arcs by themselves. L₁ is the first of them.

**A line** "X, not with Y, Z → …" reads: *look at the block of the arc X. If it meets neither Y nor Z **nor the row**,
swap it.* For "X and X′" take the blocks of both arcs. The block may contain other arcs of the front; all possible sets of
these are listed: "with 7:". If X is not of the row type, the block may also contain any labels of the other type. They
are exchanged too, so the set of labels can change, and the results listed take this into account. If X or another arc of
the block is the arc of s, the swap gives a swapped beginning, case R. But if the word has no label of the other type, the
arc of s is all of s, …, r. Then a is renamed back after the swap, and the result is marked W.

*Example for W.* Heptagon with an odd hub, Lemma 2: front `bcbdbcba`, labels c, split ac ∣ bd. The line "8, not with 2" swaps
a and c at 8 and at everything behind it. If the block of 8 does not contain 6, the front becomes `bcbdbcbc`. Exchanging a and
c in the whole word gives `babdbaba`, and behind 8 the word is as it was, with labels c.

*When "with 1" is no choice.* If the word has no label of the other type and the vertex 1 has the row type, then the arc of 1
and that of s are one arc, though the first line of the lemma lists them apart. A swap of the arc of s then always takes the
arc of 1 with it, and every result of the line begins with "with 1". This happens in four lemmas only, 104, 109, 160 and 161
of Theorem 6. There 11 = s, and the words have no labels.

So every line, *when it applies*, gives a word that is not in S.

**Crossing test.** Suppose that no line of a lemma applies. Then for every line there is a chord from an arc X of the line
to an arc that is forbidden for it, with both ends in one block. Forbidden are the arcs after "not with", and the row if X
has the row type. By (P2) no two of these chords cross if their types differ. **A lemma is proved if, whichever forbidden
arcs are taken, two chords of different type cross.** In the tables this is always so. For the test the arcs stand in a
circle in this order: the front arcs, then behind s in turn a label of the other type and an arc of the row. A label and
an arc of the row may be anywhere behind s, except that L₁ stands before the whole row.

*Example.* HexTail with an odd hub, Lemma 14: front `bcbdbabca`, split ad ∣ bc, arcs 123 · 4 · 5 · 6 · 78 · 9. The lines
are "78, not with 123, 5" and "6, not with 9". If neither applies, 78 is in a block with 123 or 5, and 6 is in a block
with 9 or the row. The vertex 6 lies between 5 and 78, and 9 and the row lie between 78 and 123. So the chord from 6 to 9
or the row crosses the chord from 78 to 5, and also the one from 78 to 123.

**The order of the lemmas.** A result "L*n*" always points to a lemma with a smaller number. So the lemmas are proved one
after the other. In each the claim is that no word with the named front and the named labels is in S.

**The plan of every theorem.** Suppose a member of the family appears in T. By Lemma M, S contains a word whose front is
in the table **FRONTS** and which has a at s, s + 2, …, r. By that table it extends, against (S1), or it belongs to a
lemma, against the lemmas. FRONTS has all fronts that Lemma M allows, with a at s and the other colours named b, c, d in
the order of their first use.

## 6. Theorem 1: HexTail with an even hub

**Theorem 1.** *For every even N ≥ 6 the configuration HexTail with hub N does not appear in a minimal counterexample.*

Here s = 8, N = 6 + 2m, r = 8 + 2m. Colours are listed in the order x y z w u. For the figures see section 1.

<!-- BEGIN END HexTailEven -->
| vertex | neighbours in cyclic order |
|---|---|
| x | h, 3, 4, 5, z, y |
| y | z, w, u, h, x |
| z | x, 5, 6, 7, w, y |
| w | z, 7, 8, u, y |
| u | f₁, h, y, w, 8 |
| h | 1, 2, 3, x, y, u, f₁, …, f₂ₘ |
<!-- END END HexTailEven -->

**The surroundings.** The tables for Lemmas D and N:

<!-- BEGIN RING HexTailEven -->
| one of | one of | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1, 2 | 4 | h, x | 3 | u |
| 1, 2 | 5, 6, 7 | h, y, z | x | u |
| 2 | 8 | h, u | w | 1 |
| 3, 4 | 6, 7 | x, z | 5 | h |
| 3, 4, 5 | 8 | x, y, u | w | h |
| 6 | 8 | z, w | 7 | h |
<!-- END RING HexTailEven -->
<!-- BEGIN ARMS HexTailEven -->
| the ring vertex | path from it to h | on the side of s |
|---|---|---|
| 4, 5 | x, h | u |
| 6, 7 | z, x, h | u, w |
<!-- END ARMS HexTailEven -->
<!-- BEGIN BLOCKS HexTailEven -->
| pair | and | path between them | on one side | on the other side |
|---|---|---|---|---|
| 4 | 8 | x, h, u | w, y | 1, 2 |
| 4 | s + 2j | x, h, f₂ⱼ | u, w | 1, 2 |
<!-- END BLOCKS HexTailEven -->

For example the first row of BLOCKS: if 4 and 8 were adjacent in T, then 4, x, h, u, 8 would be a circuit with 5 edges,
with w and y on one side and 1 and 2 on the other. That is a short circuit. The six rows of RING and the pairs with a
common neighbour (those among 1, 2, 3 at h, among 3, 4, 5 at x, among 5, 6, 7 at z, and 7, 8 at w) are all pairs of the
front but 1 and 8, which Lemma D treats.

**The reducer.**

<!-- BEGIN CONTRACTION HexTailEven -->
| one vertex | made of | contracted edges | deleted edges |
|---|---|---|---|
| M | h, x, z, u, 4, 8, f₂ⱼ, s + 2j | h–x, x–z, x–4, h–u, u–8, h–f₂ⱼ, f₂ⱼ–s + 2j | – |
| gives | {4, 8, 10, …, r} | 2 ≠ 4, 4 ≠ 6 | |
<!-- END CONTRACTION HexTailEven -->

In T delete y, w and f₁, f₃, …, f₂ₘ₋₁. Contract h, x, z, u, f₂, f₄, …, f₂ₘ and 4, 8, 10, …, r along the edges named to one
vertex M. *There is no loop.* The neighbours of h are 1, 2, 3, x, y, u and the row; those of x are h, 3, 4, 5, z, y; those
of z are x, 5, 6, 7, w, y; those of u are f₁ (or 1), h, y, w, 8; those of f₂ⱼ are h, its neighbours in the row, s + 2j − 1
and s + 2j (and 1 for j = m). So the only edges at them inside the set are the contracted ones. Two of 4, 8, 10, …, r are
not adjacent in T by Lemma N. *The colours.* The new graph has a 4-colouring; let a be the colour of M. It gives a word of
S with a at 4, 8, 10, …, r. The edges h–2 and z–6 have become edges at M, so 2 and 6 are not a. (1, 3, 5 and 7 are not a
either, as neighbours of r, 4, 4 and 8.)

So the front is p₁ p₂ p₃ a p₅ p₆ p₇ a with letters b, c, d elsewhere. Let p₁ = b and p₂ = c. That leaves 2 choices for p₃
and 12 for p₅ p₆ p₇, so 24 fronts.

<!-- BEGIN FRONTS HexTailEven -->
23 fronts always extend: `bcbabcba` E cbadc, `bcbabcda` E cdabc, `bcbabdba` E cbadc, `bcbabdca` E cdabc, `bcbacbca` E dbadc, `bcbacbda` E dcabd, `bcbacdba` E dbadc, `bcbacdca` E dbadc, `bcbadbca` E cdabc, `bcbadbda` E cdabc, `bcbadcba` E cbadc, `bcbadcda` E cdabc, `bcdabcba` E cbadc, `bcdabcda` E cdabc, `bcdabdba` E cbadc, `bcdabdca` E cdabc, `bcdacbca` E bdabc, `bcdacbda` E bdabc, `bcdacdca` E bdabc, `bcdadbca` E bdabc, `bcdadbda` E bdabc, `bcdadcba` E cbadc, `bcdadcda` E bdabc.

One front is left; by the set of labels:

- `bcdacdba`: Lemma 5 for ∅, {c}, {d}, {cd}; E* bdacb for {b}, {bc}, {bd}, {bcd}
<!-- END FRONTS HexTailEven -->

So S contains a word with the front `bcdacdba` and labels c, d only. We show that this is impossible. τ stands for the
part of the word behind 8, and τ′ for this part after a swap that changed some labels but no a.

**Lemma 1.** `bcbdcdba` τ, labels c, d. *Proof.* Split ad ∣ bc; the arcs are 123, 4, 5, 6, 7, 8, …. If the block of 4
meets neither 6 nor 8 nor the row, it is 4 alone. Swap it: `bcbacdba` τ → E dbadc. Otherwise it contains 6 or an arc
behind 7, and the chord separates 5 from 123. Then the block of 123 consists of 123, perhaps 7, and some labels c. Swap
it: `cbcdcdba` τ′ → E bdacb, or `cbcdcdca` τ′ → E bcadb. ∎

**Lemma 2.** `bcdbadba` τ, labels c, d. *Proof.* Split ab ∣ cd; the arcs are 1, 23, 45, 6, 78, …. If the block of 23 does
not contain 6, it consists of 23 and some labels. Swap it: `bdcbadba` τ′ → E dbcdc. Otherwise 45 is alone between 23 and
6. Swap it: `bcdabdba` τ → E cbadc. ∎

**Lemma 3.** `bcdbcbda` τ, labels b, c, d. *Proof.* Split ab ∣ cd; the arcs are 1, 23, 4, 5, 6, 7, 8, …. If the block of
23 does not contain 5, it consists of 23, perhaps 7, and some labels. Swap it: `bdcbcbda` τ′ → E dcabd, or `bdcbcbca` τ′ →
E dbadc. Otherwise 4 is alone. Swap it: `bcdacbda` τ → E bdabc. ∎

**Lemma 4.** `bcdbcdba` τ, labels c, d. *Proof.* Split ac ∣ bd; the arcs are 1, 2, 34, 5, 67, 8, …. If the block of 5
contains 2, then 34 is alone between them. Swap it: `bcbdcdba` τ, a word of Lemma 1. If it contains 8 or an arc of the row
but not 2, then the chord separates 67 from 1 and 34. So the block of 67 consists of 67 and some labels d. Swap it:
`bcdbcbda` τ′ with labels b, c, d, a word of Lemma 3. Otherwise 5 is alone. Swap it: `bcdbadba` τ, a word of Lemma 2. ∎

**Lemma 5.** `bcdacdba` τ, labels c, d. *Proof.* Split ab ∣ cd; the arcs are 1, 23, 4, 56, 78, …. If the block of 23 does
not contain 56, it consists of 23 and some labels. Swap it: `bdcacdba` τ′ → E dbadc. Otherwise 4 is alone. Swap it:
`bcdbcdba` τ, a word of Lemma 4. ∎

Lemma 5 contradicts what the reducer gives. This proves Theorem 1. ∎

(In Lemmas 2, 3 and 5 the vertex 1 has the row type, and its arc belongs to the row; nothing was swapped there. For m = 0
there are no labels and no row, and the proof stays as it is. That is configuration 8.)

*The same five lemmas in the short form of the tables below:*

<!-- BEGIN LEMMAS HexTailEven -->
1. `bcbdcdba`, labels c, d; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 8
   - 4, not with 6, 8 → `bcbacdba` E dbadc
   - 123, not with 5 → `cbcdcdba` E bdacb; with 7: `cbcdcdca` E bcadb
2. `bcdbadba`, labels c, d; ab ∣ cd; arcs 1 · 23 · 45 · 6 · 78
   - 23, not with 6 → `bdcbadba` E dbcdc
   - 45, not with 78 → `bcdabdba` E cbadc
3. `bcdbcbda`, labels b, c, d; ab ∣ cd; arcs 1 · 23 · 4 · 5 · 6 · 7 · 8
   - 4, not with 6, 8 → `bcdacbda` E bdabc
   - 23, not with 5 → `bdcbcbda` E dcabd; with 7: `bdcbcbca` E dbadc
4. `bcdbcdba`, labels c, d; ac ∣ bd; arcs 1 · 2 · 34 · 5 · 67 · 8
   - 5, not with 2, 8 → `bcdbadba` L2
   - 67, not with 1, 34 → `bcdbcbda` L3
   - 34, not with 1, 67, any label → `bcbdcdba` L1
5. `bcdacdba`, labels c, d; ab ∣ cd; arcs 1 · 23 · 4 · 56 · 78
   - 23, not with 56 → `bdcacdba` E dbadc
   - 4, not with 78 → `bcdbcdba` L4
<!-- END LEMMAS HexTailEven -->

## 7. Theorems 0, 2 and 3

The proof is the plan at the end of section 5. **What the reader has to do for a lemma:** check the colours given for E,
E\*, H and R with the conditions at the end of section 4, check that the results L*n* have the front and the labels of
that lemma, and make the crossing test. For Theorems 2 and 3 the small tables RING, ARMS and BLOCKS for Lemmas D and N (8,
3 and 3 rows, and 6, 2 and 3 rows) stand only in the files that section 8 describes.

### Theorem 0 (an exercise): Fan2 with an odd hub

**Theorem 0.** *For every odd N ≥ 5 the configuration Fan2 with hub N, a hub with a path of N − 2 fives around it, does
not appear in a minimal counterexample.* Here s = 6 and N = 5 + 2m. h has only two neighbours on the ring, 1 and 2. For m
= 0 this is configuration 1, the Birkhoff diamond. The table is short and a good place to learn the method: (a) check
Lemma D with RING and ARMS; (b) draw the contraction; (c) find the six fronts; (d) check the three lemmas. In Lemma 3 the
second line has no "not with": forbidden is only the row.

<!-- BEGIN END Fan2odd -->
| vertex | neighbours in cyclic order |
|---|---|
| x | y, h, 2, 3, 4 |
| y | h, x, 4, 5, u |
| u | h, y, 5, 6, f₁ |
| h | 1, 2, x, y, u, f₁, …, f₂ₘ |
<!-- END END Fan2odd -->
<!-- BEGIN RING Fan2odd -->
| one of | one of | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1 | 3 | h, x | 2 | u |
| 1 | 4, 5 | h, y | x | u |
| 2, 3 | 5, 6 | x, y, u | 4 | h |
| 4 | 6 | y, u | 5 | h |
<!-- END RING Fan2odd -->
<!-- BEGIN ARMS Fan2odd -->
| the ring vertex | path from it to h | on the side of s |
|---|---|---|
| 3, 4 | x, h | u |
| 5 | y, h | u |
<!-- END ARMS Fan2odd -->
<!-- BEGIN BLOCKS Fan2odd -->
| pair | and | path between them | on one side | on the other side |
|---|---|---|---|---|
| 2 | 4 | x | 3 | h |
<!-- END BLOCKS Fan2odd -->
<!-- BEGIN CONTRACTION Fan2odd -->
| one vertex | made of | contracted edges | deleted edges |
|---|---|---|---|
| M | x, 2, 4 | x–2, x–4 | – |
| M′ | h, u, 6, f₂ⱼ, s + 2j | h–u, u–6, h–f₂ⱼ, f₂ⱼ–s + 2j | – |
| gives | {2, 4}, {6, 8, …, r} | 2 ≠ 6 | |
<!-- END CONTRACTION Fan2odd -->
<!-- BEGIN FRONTS Fan2odd -->
4 fronts always extend: `bcacba` E bdc, `bcacda` E dbc, `bcbcda` E dbc, `bcdcba` E bdc.

The other 2 fronts, by the set of labels:

- `bcbcba`: Lemma 1 for every set
- `bcdcda`: H, hub d, abc for ∅, {d}; Lemma 2 for {b}, {bc}, {bd}, {bcd}; Lemma 3 for {c}, {cd}
<!-- END FRONTS Fan2odd -->
<!-- BEGIN LEMMAS Fan2odd -->
1. `bcbcba`, labels b, c, d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6
   - 4, not with 2, 6 → `bcbaba` E dcd
   - 3, not with 5 → `bcdcba` E bdc; with 1: `dcdcba` E bdc
2. `bcdcda`, labels b, c, d, at least one b; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6
   - 4, not with 2, 6 → `bcdada` E* bcb
   - 3, not with 5 → `bcbcda` E dbc; with 1: `dcbcda` E dbc
3. `bcdcda`, labels c, d, at least one c; ad ∣ bc; arcs 12 · 3 · 4 · 56
   - 12 and 4, not with L₁ → `cbdbda` L2 (b ↔ c)
   - 56 → `bcdcad` R bdc; with 3: `bcacad` R bdc
<!-- END LEMMAS Fan2odd -->

### Theorem 2: HexTail with an odd hub

**Theorem 2.** *For every odd N ≥ 7 the configuration HexTail with hub N does not appear in a minimal counterexample.*
Here s = 9 and N = 7 + 2m. m = 0 is configuration 38, m = 1 is 583.

<!-- BEGIN END HexTailOdd -->
| vertex | neighbours in cyclic order |
|---|---|
| x | 4, 5, v, y, h, 3 |
| y | z, h, x, v, w |
| z | 8, u, h, y, w |
| w | 7, 8, z, y, v |
| v | 6, 7, w, y, x, 5 |
| u | f₁, h, z, 8, 9 |
| h | 1, 2, 3, x, y, z, u, f₁, …, f₂ₘ |
<!-- END END HexTailOdd -->
<!-- BEGIN CONTRACTION HexTailOdd -->
| one vertex | made of | contracted edges | deleted edges |
|---|---|---|---|
| M | x, v, 3, 5, 7 | x–v, x–3, x–5, v–7 | v–5 |
| M′ | h, u, 9, f₂ⱼ, s + 2j | h–u, u–9, h–f₂ⱼ, f₂ⱼ–s + 2j | – |
| gives | {3, 5, 7}, {9, 11, …, r} | 2 ≠ 9, 3 ≠ 9 | |
<!-- END CONTRACTION HexTailOdd -->
<!-- BEGIN FRONTS HexTailOdd -->
23 fronts always extend: `bcbabcbca` E dcbdad, `bcbabcbda` E cdbcac, `bcbabdbca` E dcbdad, `bcbabdbda` E cdbcac, `bcbcbcbca` E dcbdad, `bcbcbdbca` E dcbdad, `bcbdbcbda` E cdbcac, `bcbdbdbda` E cdbcac, `bcdadadba` E cdcabd, `bcdadadca` E cdbabd, `bcdadbdba` E cbdcac, `bcdadbdca` E bdbacd, `bcdadcdba` E cbdcac, `bcdadcdca` E cdbabd, `bcdbdadba` E cdcabd, `bcdbdadca` E cdbabd, `bcdbdbdba` E cbdcac, `bcdbdcdba` E cbdcac, `bcdbdcdca` E cdbabd, `bcdcdadba` E bdcacd, `bcdcdadca` E bdbacd, `bcdcdbdba` E bdcacd, `bcdcdbdca` E bdbacd.

The other 13 fronts, by the set of labels:

- `bcbababca`: Lemma 15 for ∅, {c}; E* dbdacb for {b}, {bc}, {bd}, {bcd}; Lemma 16 for {d}, {cd}
- `bcbababda`: H, hub d, cabcdc for ∅, {d}; E* dbcacb for {b}, {bc}, {bd}, {bcd}; Lemma 4 for {c}, {cd}
- `bcbcbabca`: Lemma 22 for ∅, {c}; E* dbdacb for {b}, {bc}, {bd}, {bcd}; Lemma 23 for {d}, {cd}
- `bcbcbabda`: H, hub d, acbadc for ∅, {d}; E* dbcacb for {b}, {bc}, {bd}, {bcd}; Lemma 13 for {c}, {cd}
- `bcbcbcbda`: H, hub d, acbadc for ∅, {d}; Lemma 5 for {b}, {bc}, {bd}, {bcd}; Lemma 11 for {c}, {cd}
- `bcbcbdbda`: Lemma 21 for ∅, {c}, {d}, {cd}; E* dbcacb for {b}, {bc}, {bd}, {bcd}
- `bcbdbabca`: Lemma 14 for ∅, {c}, {d}, {cd}; E* cbdadb for {b}, {bc}, {bd}, {bcd}
- `bcbdbabda`: H, hub d, acbadc for ∅, {d}; E* cbcadb for {b}, {bc}, {bd}, {bcd}; Lemma 6 for {c}, {cd}
- `bcbdbcbca`: Lemma 10 for ∅, {c}, {d}, {cd}; E* cbdadb for {b}, {bc}, {bd}, {bcd}
- `bcbdbdbca`: Lemma 12 for every set
- `bcdbdbdca`: Lemma 26 for ∅, {c}; Lemma 8 for {b}, {bc}, {bd}, {bcd}; Lemma 27 for {d}, {cd}
- `bcdcdcdba`: Lemma 3 for every set
- `bcdcdcdca`: Lemma 24 for ∅, {c}; E* bcdbab for {b}, {bc}, {bd}, {bcd}; Lemma 25 for {d}, {cd}
<!-- END FRONTS HexTailOdd -->
<!-- BEGIN LEMMAS HexTailOdd -->
1. `bcbdacaca`, labels c, d; ad ∣ bc; arcs 123 · 45 · 6 · 7 · 8 · 9
   - 8, not with 123, 6 → `bcbdacaba` E cbdcdc
   - 7, not with 9 → `bcbdacdca` E cdbabd; with 45: `bcbadcdca` E cdbabd
2. `bcbdadaba`, labels b, c, d; ac ∣ bd; arcs 1 · 2 · 34 · 5 · 6 · 7 · 8 · 9
   - 7, not with 2, 5, 9 → `bcbdadcba` E cdcabd
   - 6, not with 8 → `bcbdababa` E cbdcdc; with 1: `dcbdababa` E cbdcdc; with 34: `bcdbababa` E cbdcdc; with 1, 34: `dcdbababa` E cbdcdc
3. `bcdcdcdba`, labels b, c, d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 78 · 9
   - 6, not with 2, 9 → `bcdcdadba` E bdcacd; with 4: `bcdadadba` E cdcabd
   - 78, not with 3, 5 → `bcdcdcbda` E bdbcac; with 1: `dcdcdcbda` E bdbcac
4. `bcbababda`, labels c, d, at least one c; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 89
   - 89, not with 4 → `bcbababad` R cbdcdc; with 6: `bcbabdbad` R cbdcac
   - 5 and 7, not with L₁ → `bcbacacda` E dcbabc; with 123: `cbcacacda` E* dcbabc
5. `bcbcbcbda`, labels b, c, d, at least one b; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 78 · 9
   - 6, not with 2, 9 → `bcbcbabda` E* dbcacb; with 4: `bcbababda` E* dbcacb
   - 78, not with 3, 5 → `bcbcbcdba` E dbdcac; with 1: `dcbcbcdba` E dbdcac
6. `bcbdbabda`, labels c, d, at least one c; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 89
   - 6 and 89 → `bcbdbdbad` R cbdcac; with 4: `bcbabdbad` R cbdcac
   - 123 and 5, not with L₁ → `cbcdcabda` E* bcbadc; with 7: `cbcdcacda` E* bcbadc
7. `bcdababda`, labels c, d, at least one c; ad ∣ bc; arcs 12 · 34 · 5 · 6 · 7 · 89
   - 6, not with 34 → `bcdabdbda` E cdbcac; with 89: `bcdabdbad` R cbdcac
   - 5, not with 7, L₁ → `bcdacabda` E bcbadc; with 12: `cbdacabda` E* bcbadc
8. `bcdbdbdca`, labels b, c, d, at least one b; ab ∣ cd; arcs 1 · 23 · 4 · 5 · 6 · 78 · 9
   - 78, not with 23, 5 → `bcdbdbcda` E* cdcbab
   - 6, not with 9 → `bcdbdadca` E cdbabd; with 4: `bcdadadca` E cdbabd
9. `bcbdadaca`, labels b, c, d; ad ∣ bc; arcs 123 · 4567 · 8 · 9
   - 123, not with 8 → `cbcdadaca` L2 (b ↔ c)
   - 4567, not with 9 → `bcbadadca` E cdbabd
10. `bcbdbcbca`, labels c, d; ab ∣ cd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8 · 9
    - 5 and 7, not with 3, 9 → `bcbdacaca` L1
    - 4, not with 8 → `bcbcbcbca` E dcbdad; with 2: `bdbcbcbca` E dcbdad; with 6: `bcbcbdbca` E dcbdad; with 2, 6: `bdbcbdbca` E dcbdad
11. `bcbcbcbda`, labels c, d, at least one c; ad ∣ bc; arcs 1234567 · 89
    - 89 → `bcbcbcbad` R dbdcac
    - 1234567, not with L₁ → `cbcbcbcda` L5 (b ↔ c)
12. `bcbdbdbca`, labels b, c, d; ab ∣ cd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8 · 9
    - 5 and 7, not with 3, 9 → `bcbdadaca` L9
    - 4, not with 8 → `bcbcbdbca` E dcbdad; with 2: `bdbcbdbca` E dcbdad; with 6: `bcbcbcbca` E dcbdad; with 2, 6: `bdbcbcbca` E dcbdad
13. `bcbcbabda`, labels c, d, at least one c; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 78 · 9
    - 6, not with 2, 9 → `bcbcbcbda` L11; with 4: `bcbabcbda` E cdbcac
    - 78, not with 3, 5 → `bcbcbadba` E dbdacc; with 1: `dcbcbadba` E dbdacc
14. `bcbdbabca`, labels c, d; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 78 · 9
    - 78, not with 123, 5 → `bcbdbacba` E cbdadc
    - 6, not with 9 → `bcbdbdbca` L12; with 4: `bcbabdbca` E dcbdad
15. `bcbababca`, labels c; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 89
    - 1, not with 3, 5 → `dcbababca` E dbdacb; with 7: `dcbabadca` E dbdacb
    - 2, not with 6, 89 → `babababca` H, hub c, dabdcd; with 4: `babcbabca` H, hub c, adbacd
16. `bcbababca`, labels c, d, at least one d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 89
    - 89, not with 2, 4 → `bcbababac` R dbcdcd; with 6: `bcbabcbac` R cdbcad
    - 5 and 7, not with L₁ → `bcbadadca` E cdbabd; with 1: `dcbadadca` E* cdbabd; with 3: `bcdadadca` E cdbabd; with 1, 3: `dcdadadca` E* cdbabd
17. `bcbadabda`, labels d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 78 · 9
    - 78, not with 1, 3, 5 → `bcbadadba` E cdcabd
    - 5, not with 1, 3, 78, any label → `bcbababda` H, hub d, cabcdc
    - 6, not with 4, 9 → `bcbadcbda` E cdbcac; with 2: `babadcbda` H, hub d, cbacac
18. `bcbadabda`, labels c, d, at least one c; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 78 · 9
    - 6, not with 2, 4, 9 → `bcbadcbda` E cdbcac
    - 5, not with 78 → `bcbababda` L4 for {c}, {cd}; E* dbcacb for {bc}, {bcd}; with 1: `dcbababda` E dbcacb; with 3: `bcdababda` L7 for {c}, {cd}; E* cbcadb for {bc}, {bcd}; with 1, 3: `dcdababda` E cbcadb
19. `bcbcdabda`, labels c, d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 78 · 9
    - 3, not with 5, 78 → `bcdcdabda` E bdbacc; with 1: `dcdcdabda` E bdcacb
    - 4, not with 2, 9 → `bcbadabda` L17 for ∅, {d}; L18 for {c}, {cd}; with 6: `bcbadcbda` E cdbcac
20. `bcbcadbda`, labels c, d; ad ∣ bc; arcs 1234 · 56 · 7 · 89
    - 1234, not with 7 → `cbcbadbda` E dbcacb
    - 56, not with 89 → `bcbcdabda` L19
21. `bcbcbdbda`, labels c, d; ab ∣ cd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8 · 9
    - 5, not with 3, 7, 9 → `bcbcadbda` L20
    - 4, not with 6 → `bcbdbdbda` E cdbcac; with 2: `bdbdbdbda` E cdbcac; with 8: `bcbdbdbca` L12; with 2, 8: `bdbdbdbca` H, hub c, adbacd for ∅, {c}; L11 (c ↔ d) for {d}, {cd}
22. `bcbcbabca`, labels c; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 89
    - 1, not with 3, 5 → `dcbcbabca` E dbdacb; with 7: `dcbcbadca` E dbdacb
    - 2, not with 6, 89 → `babcbabca` H, hub c, adbacd; with 4: `babababca` H, hub c, dabdcd
23. `bcbcbabca`, labels c, d, at least one d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 89
    - 3 and 5, not with 7, L₁ → `bcdcdabca` E bdbacd; with 1: `dcdcdabca` E* bdbacd
    - 6, not with 2 → `bcbcbcbca` E dcbdad; with 4: `bcbabcbca` E dcbdad; with 89: `bcbcbcbac` R dbcdad; with 4, 89: `bcbabcbac` R cdbcad
24. `bcdcdcdca`, labels c; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 89
    - 1, not with 3, 5, 7 → `dcdcdcdca` E bcdbab
    - 2, not with 89 → `badcdcdca` H, hub c, bdabad; with 4: `badadcdca` H, hub c, bdabad; with 6: `badcdadca` H, hub c, adbabd; with 4, 6: `badadadca` H, hub c, bdbacd
25. `bcdcdcdca`, labels c, d, at least one d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 89
    - 89, not with 2, 4, 6 → `bcdcdcdac` R bdcbad
    - 6, not with 2, 89 → `bcdcdadca` E bdbacd; with 4: `bcdadadca` E cdbabd
    - 7, not with 3, 5, L₁ → `bcdcdcbca` E bcbdad; with 1: `dcdcdcbca` E* bcbdad
26. `bcdbdbdca`, labels c; ac ∣ bd; arcs 1 · 2 · 34567 · 89
    - 1, not with 34567 → `dcdbdbdca` L12 (b ↔ d)
    - 2, not with 89 → `badbdbdca` H, hub c, adbacd
27. `bcdbdbdca`, labels c, d, at least one d; ac ∣ bd; arcs 1 · 2 · 34567 · 89
    - 89, not with 2 → `bcdbdbdac` R cdcbad
    - 34567, not with L₁ → `bcbdbdbca` L12; with 1: `dcbdbdbca` L8 (b ↔ d)
<!-- END LEMMAS HexTailOdd -->

### Theorem 3: Heptagon with an odd hub

**Theorem 3.** *For every odd N ≥ 5 the configuration Heptagon with hub N does not appear in a minimal counterexample.*
Here s = 8 and N = 5 + 2m. m = 0 is configuration 24, m = 1 is 113.

The table is a shorter one than this draft had at first, see the end of this section.

<!-- BEGIN END HeptagonOdd -->
| vertex | neighbours in cyclic order |
|---|---|
| x | u, h, 3, 4, 5, y, z |
| y | x, 5, 6, 7, z |
| z | x, y, 7, 8, u |
| u | f₁, h, x, z, 8 |
| h | 1, 2, 3, x, u, f₁, …, f₂ₘ |
<!-- END END HeptagonOdd -->
<!-- BEGIN CONTRACTION HeptagonOdd -->
| one vertex | made of | contracted edges | deleted edges |
|---|---|---|---|
| M | x, y, 3, 5, 7 | x–y, x–3, x–5, y–7 | y–5 |
| M′ | h, u, 8, f₂ⱼ, s + 2j | h–u, u–8, h–f₂ⱼ, f₂ⱼ–s + 2j | – |
| gives | {3, 5, 7}, {8, 10, …, r} | 2 ≠ 8 | |
<!-- END CONTRACTION HeptagonOdd -->
<!-- BEGIN FRONTS HeptagonOdd -->
6 fronts always extend: `bcdadbda` E bacd, `bcdadcda` E bacd, `bcdbdbda` E cabd, `bcdbdcda` E cabd, `bcdcdbda` E bacd, `bcdcdcda` E bacd.

The other 12 fronts, by the set of labels:

- `bcbababa`: Lemma 10 for every set
- `bcbabcba`: Lemma 4 for ∅, {c}, {d}, {cd}; E* cadb for {b}, {bc}, {bd}, {bcd}
- `bcbabdba`: Lemma 7 for ∅, {d}; E* cadb for {b}, {bc}, {bd}, {bcd}; Lemma 8 for {c}, {cd}
- `bcbcbaba`: H, hub d, acdc for ∅, {d}; Lemma 13 for {b}, {bc}, {bd}, {bcd}; Lemma 18 for {c}, {cd}
- `bcbcbcba`: Lemma 19 for ∅, {c}, {d}, {cd}; E* dacb for {b}, {bc}, {bd}, {bcd}
- `bcbcbdba`: H, hub d, acdc for ∅, {d}; E* dacb for {b}, {bc}, {bd}, {bcd}; Lemma 20 for {c}, {cd}
- `bcbdbaba`: H, hub d, acdc for ∅, {d}; Lemma 11 for {b}, {c}, {bc}, {bd}, {cd}, {bcd}
- `bcbdbcba`: Lemma 2 for ∅, {c}; E* cadb for {b}, {bc}, {bd}, {bcd}; Lemma 3 for {d}, {cd}
- `bcbdbdba`: H, hub d, acdc for ∅, {d}; E* cadb for {b}, {bc}, {bd}, {bcd}; Lemma 9 for {c}, {cd}
- `bcdadada`: Lemma 14 for every set
- `bcdbdada`: Lemma 12 for ∅, {c}; Lemma 16 for {b}, {bc}, {bd}, {bcd}; Lemma 17 for {d}, {cd}
- `bcdcdada`: Lemma 15 for every set
<!-- END FRONTS HeptagonOdd -->
<!-- BEGIN LEMMAS HeptagonOdd -->
1. `bcdbcdca`, sets of labels {b}, {d}, {b, c}, {b, d}, {c, d}, {b, c, d}; ab ∣ cd; arcs 1 · 23 · 4 · 567 · 8
   - 4, not with 8 → `bcdacdca` E badc
   - 567, not with 23 → `bcdbdcda` E cabd
2. `bcbdbcba`, labels c; ac ∣ bd; arcs 1 · 2 · 345 · 6 · 7 · 8
   - 1, not with 345, 7 → `dcbdbcba` E cadb
   - 8, not with 2 → `babdbaba` W, H, hub c, adcd; with 6: `babdbcba` W, H, hub c, adcd
3. `bcbdbcba`, labels c, d, at least one d; ac ∣ bd; arcs 1 · 2 · 345 · 6 · 7 · 8
   - 345 and 7, not with L₁ → `bcdbdcda` E cabd; with 1: `dcdbdcda` E* cabd
   - 8, not with 2 → `bcbdbcbc` R cdad; with 6: `bcbdbabc` R cdad
4. `bcbabcba`, labels c, d; ad ∣ bc; arcs 123 · 4 · 567 · 8
   - 4, not with 8 → `bcbdbcba` L2 for ∅, {c}; L3 for {d}, {cd}
   - 567, not with 123 → `bcbacbca` E dabc
5. `bcbdcbca`, sets of labels {b}, {b, c}, {b, d}, {c, d}, {b, c, d}; ad ∣ bc; arcs 123 · 4 · 567 · 8
   - 4, not with 8 → `bcbacbca` E dabc
   - 567, not with 123 → `bcbdbcba` E* cadb for {b}, {bc}, {bd}, {bcd}; L2 for {c}; L3 for {cd}
6. `bcbdcdca`, labels b, c, d, at least one b; ac ∣ bd; arcs 1 · 2 · 34 · 5 · 6 · 78
   - 5, not with 2, 78 → `bcbdadca` E* cbdb
   - 6, not with 34 → `bcbdcbca` L5 for {b}, {bc}, {bd}, {cd}, {bcd}; H, hub d, adbc for {d}; with 1: `dcbdcbca` L1 (b ↔ d)
7. `bcbabdba`, labels d; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 8
   - 7, not with 123 → `bcbabdca` E dabc; with 5: `bcbacdca` E dabc
   - 8, not with 4, 6 → `bcbdbaba` W, H, hub d, acdc
8. `bcbabdba`, labels c, d, at least one c; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 8
   - 123 and 5, not with L₁ → `cbcacdba` E dacb; with 7: `cbcacdca` E* badc
   - 7, not with 123 → `bcbabdca` E dabc; with 5: `bcbacdca` E dabc
   - 8, not with 4, 6 → `bcbabdbd` R dcac
9. `bcbdbdba`, labels c, d, at least one c; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 8
   - 123 and 5, not with L₁ → `cbcdcdba` E bacd; with 7: `cbcdcdca` E* badc
   - 123, not with 5, 7, L₁ → `cbcdbdba` L6 (b ↔ c)
   - 4 and 8 → `bcbabdbd` R dcac; with 6: `bcbababd` R dcac
10. `bcbababa`, labels b, c, d; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 8
    - 6, not with 8 → `bcbabdba` L7 for ∅, {d}; E* cadb for {b}, {bc}, {bd}, {bcd}; L8 for {c}, {cd}; with 4: `bcbdbdba` H, hub d, acdc for ∅, {d}; E* cadb for {b}, {bc}, {bd}, {bcd}; L9 for {c}, {cd}
    - 7, not with 123, 5 → `bcbabaca` E cdbd
11. `bcbdbaba`, sets of labels {b}, {c}, {b, c}, {b, d}, {c, d}, {b, c, d}; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 8
    - 6, not with 8 → `bcbdbdba` E* cadb for {b}, {bc}, {bd}, {bcd}; L9 for {c}, {cd}; with 4: `bcbabdba` E* cadb for {b}, {bc}, {bd}, {bcd}; L8 for {c}, {cd}
    - 7, not with 123, 5 → `bcbdbaca` E cdbd
12. `bcdbdada`, labels c; ac ∣ bd; arcs 1 · 2 · 345 · 6 · 7 · 8
    - 1, not with 345, 7 → `dcdbdada` H, hub b, acbc for ∅; L11 (b ↔ d) for {c}
    - 8, not with 2 → `badbdcda` W, H, hub c, abcd; with 6: `badbdada` W, H, hub c, abcd
13. `bcbcbaba`, labels b, c, d, at least one b; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8
    - 3 and 5, not with 7 → `bcdcdaba` E bcdc; with 1: `dcdcdaba` E bcdc
    - 6, not with 2, 8 → `bcbcbcba` E* dacb; with 4: `bcbabcba` E* cadb
14. `bcdadada`, labels b, c, d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8
    - 3 and 5, not with 7 → `bcbabada` E dcbc; with 1: `dcbabada` E dcbc
    - 6, not with 2, 8 → `bcdadcda` E bacd; with 4: `bcdcdcda` E bacd
15. `bcdcdada`, labels b, c, d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8
    - 3 and 5, not with 7 → `bcbcbada` E dcbc; with 1: `dcbcbada` E dcbc
    - 6, not with 2, 8 → `bcdcdcda` E bacd; with 4: `bcdadcda` E bacd
16. `bcdbdada`, labels b, c, d, at least one b; ab ∣ cd; arcs 1 · 23 · 4 · 5 · 6 · 7 · 8
    - 6, not with 8 → `bcdbdbda` E cabd; with 4: `bcdadbda` E bacd
    - 7, not with 23, 5 → `bcdbdaca` E* cbdb
17. `bcdbdada`, labels c, d, at least one d; ac ∣ bd; arcs 1 · 2 · 345 · 6 · 7 · 8
    - 345 and 7, not with L₁ → `bcbdbaba` H, hub d, acdc for {d}; L11 for {bd}, {cd}, {bcd}; with 1: `dcbdbaba` L16 (b ↔ d)
    - 8, not with 2 → `bcdbdadc` R cbad; with 6: `bcdbdcdc` R cabd
18. `bcbcbaba`, labels c, d, at least one c; ad ∣ bc; arcs 12345 · 6 · 7 · 8
    - 12345 and 7, not with L₁ → `cbcbcaca` L13 (b ↔ c)
    - 8 → `bcbcbabd` R dcac; with 6: `bcbcbdbd` R dcac
19. `bcbcbcba`, labels c, d; ac ∣ bd; arcs 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8
    - 3 and 5, not with 7 → `bcdcdcba` E badc; with 1: `dcdcdcba` E badc
    - 6, not with 2, 8 → `bcbcbaba` H, hub d, acdc for ∅, {d}; L18 for {c}, {cd}; with 4: `bcbababa` L10
20. `bcbcbdba`, labels c, d, at least one c; ad ∣ bc; arcs 12345 · 6 · 7 · 8
    - 12345 and 7, not with L₁ → `cbcbcdca` E* dabc
    - 8 → `bcbcbdbd` R dcac; with 6: `bcbcbabd` R dcac
<!-- END LEMMAS HeptagonOdd -->

**Two tables for Theorem 3.** The first table of this draft for Theorem 3 is kept in
`results/row_families/heptagon-odd-first-table.txt`, as a second way. It has the same reducer and proves the same
theorem. The table above is less to read, but not by much:

<!-- BEGIN TWOTABLES -->
| Theorem 3 | Lemmas | Lines | New fronts | Arcs after "not with" | Signs, lemmas | Signs, table of fronts |
|---|---|---|---|---|---|---|
| first table | 23 | 51 | 83 | 82 | 5559 | 1190 |
| table above | 20 | 42 | 67 | 53 | 4628 | 1121 |
<!-- END TWOTABLES -->

("Signs" are the characters in the file: first of the part with the lemmas, then of the table that sends every front to
a lemma.) The numbers of lines and of results fall by about a fifth, that of signs by about a sixth, with or without the
table of fronts; the kind of work is the same. Lemmas 1 to 14 of the first table have been read by hand, and 14 lemmas
of the new one. *How it was found:* a search program, not in the repository, looked for lemmas that hold for many fronts
at once ("a or b here, c or d there"). Taken apart into lemmas with one front each, its table gave this one.

*For Theorems 2, 4 and 5 nothing was replaced.* **The numbers of the other tables in this paragraph are a report: no
program here checks them.** They come from search programs that are not in the repository, and the tables they count are
not kept. Only the numbers for the tables that stand here are checked (table of counts at the beginning). The same
search gave tables for them too. In the form used here that for Theorem 2 has 55 lines and 108 new fronts in place of 56
and 107, and that for Theorem 5 has 74 and 133 in place of 78 and 137. That is no real gain, and for Theorem 2 a reader
has gone through 12 of the lemmas here. For Theorem 4 the new table was longer than the old one in its own form (68
lines and 111 results against 67 and 97), and was not rewritten. In that other form, with several fronts to a lemma,
there are only 10, 10, 14 and 14 lemmas for Theorems 2 to 5, but a reader has to work out the arcs of every front
himself, and the results are as many. So it was not taken. No minimum is claimed: a shorter table may exist.

## 8. Theorems 4, 5 and 6, and the files

**Theorem 4.** *For every even N ≥ 6 the configuration HexFan with hub N does not appear in a minimal counterexample.* Here
s = 8, N = 6 + 2m; m = 0 is configuration 5, m = 1 is 329. The reducer is that of Theorem 1, with the same contracted edges (y
and f₁, f₃, … are deleted). File `results/row_families/hexfan-even.txt`.

<!-- BEGIN END HexFanEven -->
| vertex | neighbours in cyclic order |
|---|---|
| x | y, h, 3, 4, 5, z |
| y | u, h, x, z, 7 |
| z | 7, y, x, 5, 6 |
| u | h, y, 7, 8, f₁ |
| h | 1, 2, 3, x, y, u, f₁, …, f₂ₘ |
<!-- END END HexFanEven -->

**Theorem 5.** *For every odd N ≥ 7 the configuration HexFan with hub N does not appear in a minimal counterexample.* Here
s = 9, N = 7 + 2m; m = 0 is configuration 27, m = 1 is 572. The reducer gives one colour at {4, 7, 9, 11, …, r}, and 2 ≠ 4.
File `results/row_families/hexfan-odd.txt`.

<!-- BEGIN END HexFanOdd -->
| vertex | neighbours in cyclic order |
|---|---|
| x | y, h, 3, 4, 5, w |
| y | z, h, x, w, 7 |
| z | h, y, 7, 8, u |
| w | 7, y, x, 5, 6 |
| u | h, z, 8, 9, f₁ |
| h | 1, 2, 3, x, y, z, u, f₁, …, f₂ₘ |
<!-- END END HexFanOdd -->

**Theorem 6.** *For every even N ≥ 8 the configuration Heptagon with hub N does not appear in a minimal counterexample.* Here
s = 11, N = 8 + 2m; m = 0 is configuration 405. With the shorter front s = 9 no reducer was found (section 10). So the two
fives next to the end piece are counted to the end piece: they are g₁ and u, and u₁ is the five before them. This is why N
= 6 is missing: there the row is too short. The reducer gives one colour at {4, 8, 11, 13, …, r}, and 2 ≠ 4, 4 ≠ 6. File
`results/row_families/heptagon-even.txt`, with 171 lemmas.

<!-- BEGIN END HeptagonEven -->
| vertex | neighbours in cyclic order |
|---|---|
| x | 4, 5, w, z, y, h, 3 |
| y | 8, u₁, h, x, z |
| z | 7, 8, y, x, w |
| w | 6, 7, z, x, 5 |
| u₁ | g₁, h, y, 8, 9 |
| g₁ | h, u₁, 9, 10, u |
| u | h, g₁, 10, 11, f₁ |
| h | 1, 2, 3, x, y, u₁, g₁, u, f₁, …, f₂ₘ |
<!-- END END HeptagonEven -->

**The files.** `results/row_families/` has one text file for each of the seven families, in the same form, and an eighth one with
the first table of Theorem 3. Lines that
begin with # are remarks; one of them gives the family, s, N and r. Then come seven parts, each after its name in square
brackets:

| Part | What it is | Explained in |
|---|---|---|
| [END] | the end piece and the hub: the neighbours of each vertex in cyclic order; this order is also that of the colours in the results | section 1 |
| [CONTRACTION] | the sets that become one vertex, the edges contracted and deleted inside them, and in the row "gives" what the word of S has | Lemma M |
| [RING] | two vertices of the front have different images | Lemma D |
| [ARMS] | a vertex of the front and one behind s have different images | Lemma D |
| [BLOCKS] | two vertices of a block are not adjacent in T | Lemma N |
| [FRONTS] | all fronts that the reducer allows, with the reason why each extends or the lemma it belongs to | section 5 |
| [LEMMAS] | the lemmas, with "front, labels; split; arcs" in the first line and one line for each swap | sections 1 (labels), 4 and 5 |

The tables of sections 6 to 8 are copies of these parts; what is not copied is in the files only.

## 9. The members among the 633, and what was checked

"List / Word by word" are the two counts of L012 for the shortest list in the drafts of this repository. A theorem of this
draft has no such count.

<!-- BEGIN MEMBERS -->
| Configuration | Family | N | Here | Before this draft |
|---|---|---|---|---|
| 1 | Fan2 | 5 | Theorem 0 | adopted (L002) |
| 8 | HexTail | 6 | Theorem 1 | adopted (L005) |
| 344 | HexTail | 8 | Theorem 1 | L010 in words with a short list; L015: 34 / 74 |
| 38 | HexTail | 7 | Theorem 2 | L010 in words; L012: 23 / 42 |
| 583 | HexTail | 9 | Theorem 2 | L018: 49 / 141 |
| 24 | Heptagon | 5 | Theorem 3 | L010; L012: 20 / 39 |
| 113 | Heptagon | 7 | Theorem 3 | L015: 47 / 89 |
| 5 | HexFan | 6 | Theorem 4 | adopted (L005) |
| 329 | HexFan | 8 | Theorem 4 | L015: 60 / 103; L018: 59 / 100 |
| 27 | HexFan | 7 | Theorem 5 | L010; L012: 32 / 61 |
| 572 | HexFan | 9 | Theorem 5 | only a candidate, L018: 71 / 139 |
| 405 | Heptagon | 8 | Theorem 6 | only a candidate, L018: 104 / 224 |
<!-- END MEMBERS -->

(The counts of the draft [L018](draft-L018-ring-11-and-shorter.md) were added when this draft was put on top of it. A *candidate*
is a list with more than 60 by the first count. The one for 405 is not in the repository, only its counts are.)

**Programs.** `python -m src.check_row_families` and `python -m src.test_row_families`, each well under three minutes.
Both take a larger size as an option. Read from this text are the tables between the marks BEGIN and END, the figures, the
counts, the first three columns of the table of members, and the names of files. *Everything else is not read:* a false
change of the prose is accepted. The proof of Theorem 1 stands in the program as a copy made by hand.

`src/check_row_families.py`, results of 2026-12-25:

- *Without any size,* and for the first table of Theorem 3 as well: every line of the 295 lemmas, with every set of labels, every set of other front arcs in the block
  and every set of labels that can result; the crossing test; every front that the reducer allows with every set of
  labels. The results are computed again and have to be those printed, letter by letter. In the crossing test the row gets
  as many labels of the other type as there are lines, plus two. That is enough: a choice of forbidden arcs uses at most
  one arc behind s for each line, and the arcs that it does not use, except L₁ and the last arc of the row, can be left
  out without making a crossing.
- *For m = 0 to 3* (up to 6 with the option, which was run once): the configurations; every path and counted vertex of
  Lemmas D and N, and that no pair is missing; the contractions of Lemma M; the numbers among the 633.
- The proof of Theorem 1 as written, with all "alone" and "consists of", for every word and every pattern, m = 0 to 3 (to
  6 with the option).

`src/test_row_families.py`, second ways:

- *Words on the configurations themselves,* rings with at most 17 vertices (19 with the option, which was run once): every
  word that Lemma M allows extends or belongs to a lemma. For every word of every lemma and *every* pattern some line
  applies, and every line that applies gives a word that extends, by trying all colours on the whole configuration, or
  belongs to an earlier lemma. These are 1996664 pairs of a word and a pattern up to ring 17, and 14842122
  up to ring 19; the first table of Theorem 3 is gone through as well.
- The Row Lemma against trying, for random fronts, m = 0 to 3; the merges are safe by the program for Lemma C of L004, m =
  0 to 2.
- *Damage:* all 626 removals of one line and all 295 of one lemma are refused. Of 1111 removals of one arc after "not
  with" 980 are refused. The other 131 leave a lemma that is still right on the configurations with m = 0 to 2 (m = 0, 1
  for Theorem 6). False changes of the tables, of the files and of this draft between its marks are refused.

**By hand only:** (S1), Lemmas P, D, N and M as statements about T and for every m; Lemma K; the Row Lemma for every m;
that the crossing test is enough. (2.1) and (3.3) of RSST are quoted. Section 10 is a report.

## 10. What was tried, and what was known

**What did not work.** The following comes from search programs that are not in the repository; the statements "no reducer
works" were repeated with a second program. *They speak of one kind of proof and of the sizes named, and do not say that
no proof exists.* A reducer is here a merge of 1, …, s without crossings together with inequalities whose edges cross
neither the merge nor each other, with s standing for s, s + 2, …, r. It *works* if every front it allows is settled for
every set of labels by swaps as in section 5, with one split for all words with the same front and the same set of labels.

- *Heptagon with an even hub, s = 9:* no reducer works (m = 0 to 3), also if every word may have its own split (m = 0 to
  2). With s = 11 some do; one gives Theorem 6.
- *Fans with N − 3 fives and an odd hub, s = 8:* no reducer works (m = 0 to 3). The drafts L016 and L017 treat these fans.
- *HexFan with an odd hub, s = 7,* which would include configuration 2: no reducer works (m = 0 to 3).
- *Without swapping the arc of s* no reducer works for the families of Theorems 0, 2, 3, 4 and 5 with these s (m = 0 to
  3). So case R is needed there. The proof of Theorem 1 does without.
- *Two families with 21 as a member* (F21 and F98 of the note [outside-families.md](outside-families.md)) and F119, all
  with even hub: for F21 with s = 11 and F119 with s = 10 no reducer works (m = 0 to 2). For F98 with s = 11 some do (m ≤
  3), but the search for a table stopped with 272 pairs of a front and a set of labels unsettled.
- All fronts and lemmas were found by local search. No minimum is claimed.

**Fan2.** What follows is taken from the page `docs/fan-n2.html` of the outside repository; the papers were not opened.
For an even hub the page credits the theorem to Franklin (1922). It says that Winn (1940) states it for every hub above 7,
that its authors know no earlier written proof for an odd hub, and it gives a hand proof of its own for every odd hub from
7 on, with the merge of Theorem 0 and at most two swaps. Nothing in Theorem 0 is claimed as new.

**Method.** The state, the swapped beginning and the facts on blocks are those of the drafts L013 and L016. New against
them is that the row is separated from the front completely, so that one Row Lemma serves every family, and that the
crossing test replaces the distinction of cases.

## Record

- The first proof that the merges are safe used C3 and C4 of L004 for the pairs in question only, Lemma 1 of L012 for the
  added edges and rule (S3) of L010. For the pair 6, 11 of Theorem 6 C3 was not enough, and an extension of it was used.
  Lemma D makes all this unnecessary: once all ring vertices are different, one contraction does for every reducer.
- *Errors on the way.* The first program for the tables did not know the swapped beginning, lines with a condition on the
  labels, or words with one label (case H), and stopped three times; each was then added to the method. An early crossing
  test refused three good lemmas, because it assumed labels of the other type where there are none.
- *First reading,* of an earlier version. Read by hand were the Row Lemma, the crossing test, the old proof that the merges are
  safe, and Theorem 1. The report asked for twelve corrections, none of them in a proof. Among them: the conditions listed at
  the end of section 4 had been missing, "nothing else is needed" had been said instead; members outside the 633 have to
  be configurations (section 1); the credit for Fan2 was too short; "new" was said without "against our drafts"; the
  restrictions of the searches in section 10 were not named.
- *Second reading* (2026-12-25, of the whole draft; the paragraph "Reading" at the top says which parts by hand). Nothing was
  refuted, and no proof, table or count had to be changed. Five points of wording were wrong or missing. Each was tested
  before it was mended, and each was justified. (1) Four lemmas of Theorem 6 have results that all begin with "with 1", and
  the text did not say why (now section 5); a run over all lemmas, 298 at that time, found this in no other. (2) For m = 0 "f₁" was said to
  mean the vertex 1 "in the lists of neighbours". That is wrong for the list of h, where 1 would stand twice (section 1).
  (3) W was explained in section 5 only and not where the other signs are, and there "the whole row" was said, although the
  row as defined does not contain the arc of s (sections 4 and 5). (4) "m ≥ 1" in the first line of seven lemmas of Theorem 6
  was not explained (section 1). (5) Three remarks in `src/check_row_families.py` still had the numbers 1, 2 and 3 for Lemmas
  D, N and M.
- *What the second reader's false copies showed.* Of 33 changes of tables, files or figures the program refused 31. The other
  two are true statements: Lemma 1 of Theorem 1 holds with labels b, c, d as well, and in the table RING of Theorem 6 the
  vertex 10 can stand for u₁ in the row for 6 and 11. Five false changes of the prose were accepted, among them a wrong
  colour in the proof of Lemma 1 and "N ≥ 6" in Theorem 6. So the prose rests on readers alone, as section 9 says.
- *A shorter table for Theorem 3* (2026-12-25, after both readings). The numbers of section 9 changed with it: before,
  there were 298 lemmas with 635 lines, 2031287 and 15097169 pairs, and 1140, 1003 and 137 removals of an arc. The example
  for W in section 5 is now one from the new table.
- *Third reading* (2026-12-25, only of the shorter table for Theorem 3 and of what was said about it). Nothing was refuted. By
  hand: the 14 lemmas named at the top. By a program of the reader's own, written from the text: both tables, every front
  that the reducer allows on rings with 8 to 16 vertices, every lemma with every pattern for m = 0 to 4 (the new table to 5),
  and the crossing test. He counted the comparison of the two tables again. Of 22 false or changed copies of the new
  table the program here refused all. His own accepted one: Lemma 1 seems to hold with the set of labels {c} too, on
  every ring tried, up to 16 vertices. *Three faults of the prose,* each right and mended: (1) the paragraph "Reading" still
  said that the second reader had read the present version; (2) it was not said plainly enough that no program here
  checks the numbers for the other tables of Theorems 2, 4 and 5; (3) the column "Signs" counted the lemmas only and
  did not say so. "About a fifth less to read," as it was put when the table was brought in, is right for lines and
  results; by signs it is a sixth.
- *While the programs of this draft were written:* the generator of the table RING first took paths that exist for m = 0
  only (from 1 to u). The test of the sides refused them.
