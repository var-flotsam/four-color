# L021 — One foundation for L010, L011 and Theorem T of L014

**Status:** draft (Lemmas 1 to 6 are hand proofs; the finite steps are checked by program, see section 9; not adopted;
not formalized). Nothing here is counted as coverage: that is decided in `lemmas/`.

**Reading.** Two readers besides the writer went through Lemmas 1 to 6 line by line, the first in an earlier wording,
the second in the present one, and tested the finite steps with programs of their own. Neither found a wrong step. The
second also followed every use of the lemmas in the three drafts. He asked for seven corrections; they are in the
record at the end, and so are those that came later from a reader of the proposal on short walks. They have been read
by nobody but the writer.

**What it rests on.** One statement of Robertson, Sanders, Seymour and Thomas (RSST), *The Four-Colour Theorem*, J.
Combin. Theory Ser. B 70 (1997), namely (2.1), quoted as (∗) in section 1; their definitions; and the usual facts
about curves in the plane. No lemma of `lemmas/` and no other draft is used in the proofs of Lemmas 1 to 6.

**What it is for.** The drafts [L010](draft-L010-merge-and-walk.md), [L011](draft-L011-hubs.md) and Theorem T of
[L014](draft-L014-two-fronts-and-tables.md) treat 21 configurations. They begin with a colouring of the ring that is
constant on certain blocks, and change it by Kempe steps. Why such a colouring exists, and why the steps are allowed,
they take from the draft L007, from L004 and from RSST's (3.3); section 9 of L010 is a second way, through the draft
L009. Here all of it is proved from (∗) alone, in six lemmas:

| Lemma | What it says | Used for |
|---|---|---|
| 1 | the ring vertices have images in T, and these are arranged around K as in the drawing of K | all that follows, and (S1) |
| 2 | a path through K and a path outside K form a circuit, and one can tell what lies on its two sides | Lemmas 3 and 5 |
| 3 | when two images are different, and when they are not adjacent | the conditions of Lemma 4 |
| 4 | contraction: some 4-colouring is constant on the blocks | (S2) |
| 5 | consistency: which Kempe steps are allowed | (S3) |
| 6 | which short families of swaps are enough for every pattern | the lists and the cases |

*Three questions in short.*

- *Which merges are safe?* Those whose pairs pass the conditions C1, C3, C4 of L004 (Lemma 3 here), and for which
  every block has its own connected set of vertices of K that sees it (Lemma 4). All merges of the three drafts are of
  this kind (section 7).
- *Which divisions of the ring have to be looked at?* Only the *patterns*, as in sections 2 to 7 of L010. The more
  numerous divisions into classes of section 9 of L010 are not needed: Lemma 5 leads from classes to a pattern.
- *Do the ring vertices have to be different in T?* In the drafts L016 and L019 this is proved first. **For 70, 93,
  107 and 108 it does not follow from (∗)** (section 8). The lemmas here do not need it.

## 1. The setting

A *graph* has vertices and edges, finitely many. Two vertices joined by an edge are *adjacent*, or *neighbours*; a
vertex *sees* its neighbours. A *4-colouring* gives each vertex one of the colours a, b, c, d so that neighbours
differ. A *plane* graph is drawn in the plane, or on the sphere, without crossings; a *planar* graph can be drawn so.
A *region* is a piece into which the drawing cuts the sphere. A *circuit* is a closed path without repeated vertices.
It cuts the sphere into two *sides*.

A *minimal counterexample* T is a plane graph without *loops* (edges from a vertex to itself) that has no 4-colouring
and has as few vertices plus edges as possible. So a planar graph without loops that has fewer vertices and no more
edges has a 4-colouring. T is fixed from now on.

> **(∗)** T is a *triangulation*: every region is bounded by a circuit of 3 edges. If a circuit of T has at most 4
> edges, one of its sides contains no vertex. If it has 5 edges, one of its sides contains at most one vertex.

This is RSST's (2.1), with their definition written out. We call a circuit *short* if it breaks (∗): at most 4 edges
and a vertex on each side, or 5 edges and two vertices on each side. So T has no short circuit.

- *T has no two edges with the same ends.* They would form a circuit with 2 edges, and one side of it would contain no
  vertex. All edges in that side would join the same two ends and cut it into regions with 2 edges, but every region
  has 3.
- *Every vertex of T has degree at least 5* (the *degree* is the number of edges at it). T has more than five
  vertices, since it has no 4-colouring and is not a complete graph on five vertices, which is not planar. The
  neighbours of a vertex of degree 3 or 4 would form a circuit with 3 or 4 edges, with this vertex on one side and
  another on the other. A vertex of degree 0 or 1 cannot lie on the boundary of a region that is bounded by a circuit.
  At a vertex v of degree 2, with the neighbours u and w, both regions would be bounded by the circuit v, u, w, since
  there is only one edge uw; these two regions with their boundary fill the sphere, so T would have only three
  vertices. (Lemmas 1 to 6 do not use this property of T.)

**The configuration and its ring.** A *configuration* K is a connected plane graph with at least two vertices, and
with a prescribed degree, at least 5, for each vertex. Its *free completion* S₀ is K drawn in a disc with a circuit
around it, the *ring*. The ring vertices are 1, …, r in this order. An edge of S₀ is a *ring edge* or has an end in K.
Of S₀ we use:

- **(K1)** r ≥ 6; no loops, no two edges with the same ends; two ring vertices are adjacent only if they follow each
  other on the ring.
- **(K2)** All regions inside the ring are triangles.
- **(K3)** K is connected. A triangle of S₀ with all three corners in K is a finite region of K.
- **(K4)** Every x in K has its prescribed degree in S₀. Go round x and look at the *runs*, the longest stretches of
  consecutive neighbours that are ring vertices. Either there is at most one run, or each run has only one member.
- **(K5)** Every ring vertex has a neighbour in K. (This follows from (K1) and (K2).)

*K appears in T* if K is a part of the drawing of T (perhaps of its mirror image), every edge of T between two
vertices of K is an edge of K, every finite region of K is a region of T, and every x in K has its prescribed degree
in T. We suppose this from now on, and want a contradiction for the configurations of the three drafts. **H** is T
without the vertices of K.

**The ring in T.** S₀ is a drawing of its own; the ring vertices are not vertices of T. But each has a natural *image*
there.

```
     in S₀: x with ring vertices i, i+1             in T: the same place around x

            i ------- i+1                                l(i) ----- l(i+1)
             \       /                                      \       /
      y ----- \     / ----- y'                       y ----- \     / ----- y'
               \   /                                          \   /
                 x                                              x
```

We turn S₀ over, if necessary, so that K lies in S₀ and in T in the same sense and not as a mirror image; this holds
from now on.

**Lemma 1 (images).** *There is a map ℓ from the ring vertices to the vertices of H with this property: write down,
for any x in K, its neighbours in S₀ in clockwise order, and replace every ring vertex i by ℓ(i); the result is the
clockwise list of the neighbours of x in T. Moreover:*

- *(a) (C1) if two ring vertices have a common neighbour in K, their images are different;*
- *(b) if i and i+1 follow each other on the ring, ℓ(i) and ℓ(i+1) are different and joined by an edge of H.*

*Proof.* Let O be the infinite region of K. All ring vertices lie in O. Every edge of T at x ∈ K that is not in K runs
into O, because the finite regions of K are regions of T. A *corner* at x is a place in O between two consecutive
edges of K at x; if x has only one edge in K, the corner is all around it.

*Each corner contains an edge of T that is not in K.* This is clear if x has only one edge in K, as its degree is at
least 5. Otherwise let xy and xy′ be the edges at the corner, and suppose there is none between them. Then a region of
T lies in the corner. It is a triangle x y y′, and yy′ is an edge of T between two vertices of K, so an edge of K. So
this region lies in O and its boundary is in K. As O is connected, the region is all of O. Then all regions of K are
regions of T, and T = K. But a neighbour in K of a ring vertex has more edges in S₀, so also in T, than in K.
Contradiction.

*Each corner contains an edge of S₀ that is not in K.* This is clear again if x has only one edge in K. Otherwise, if
there were none, the triangle of S₀ in the corner would have all its corners in K without being a finite region of K,
against (K3). So the runs around x correspond to the corners at x.

*Matching the edges.* The number of edges at x that are not in K is the same in S₀ and in T, because x has the same
degree in both. If there is at most one corner, all of them lie there. If there are several, S₀ has exactly one in
each, by (K4); T has at least one in each and as many in all, so also exactly one in each. So to each edge from x to a
ring vertex i belongs an edge e(x, i) of T, in such a way that the order around x is kept.

*The outer end of e(x, i) depends on i only.* By (K2) the neighbours x₁, …, x_n of i in K form with i triangles i xⱼ
xⱼ₊₁, and xⱼ xⱼ₊₁ is an edge of K. At xⱼ the edge to i comes next after this edge, on the side of O, and the same
holds at xⱼ₊₁. So in T the edges e(xⱼ, i) and e(xⱼ₊₁, i) are next to this edge, on the same side, and belong to one
region of T. It is a triangle, so they have the same outer end. Call it ℓ(i). It is not in K, because an edge of T
between two vertices of K is in K.

This proves the main statement. As T has no two edges with the same ends, the neighbours of x in T are all different;
this is (a). For (b): the region of S₀ at the ring edge from i to i+1 is a triangle with a third corner x in K. So i
and i+1 follow each other around x, and ℓ(i) and ℓ(i+1) follow each other around x in T. The region between them is a
triangle, so they are joined. ∎

(RSST's (3.3) gives such a map, for edges and regions too. It does not speak of the order around x, and (a) needs
also that T has no two edges with the same ends.) **Two ring vertices may have the same image,** and two ring edges
may go to one edge of H. Section 8 has examples. So "ring vertex i" and "its image ℓ(i)" are kept apart in all
proofs.

**Words.** A *word* gives each ring vertex a colour so that neighbours on the ring have different colours. It
*extends* if it is part of a 4-colouring of S₀. A 4-colouring f of H *shows* the word that gives i the colour f(ℓ(i));
by (b) this is a word. **S** is the set of the words that the 4-colourings of H show. Renaming the colours leads from
words of S to words of S.

> **(S1)** No word of S extends.

*Proof.* Suppose f shows a word that extends, and let g be the 4-colouring of S₀. Colour H by f and K by g. An edge of
T at x ∈ K goes, by Lemma 1, to a neighbour in K or to ℓ(i) for a neighbour i of x in S₀, and f(ℓ(i)) = g(i) ≠ g(x).
So T has a 4-colouring. Contradiction. ∎

## 2. The two sides of a path through K

Let u ≠ w be ring vertices. A *K-path* from u to w is a path in S₀ whose inner vertices, at least one, are all in K.
By (K3) and (K5) there is one between any two ring vertices. It cuts the disc into two *sides*. In T its inner
vertices are the same and its ends are ℓ(u) and ℓ(w). To get a circuit of T we close it by a path R outside K.

```
      S₀:  P cuts the disc                       T:  P and R form the circuit C

      . - - -  y  - - - .                              l(y)  one side
      |                 |
      u -- x1 -- x2 --- w                    l(u) --- x1 --- x2 --- l(w)
      |                 |                      \       l(y')        /       other side, or on R
      . - - -  y' - - - .                       `--- R, in H ------´
```

**Lemma 2 (sides).** *Let P be a K-path from u to w, and let R be a path in H from ℓ(u) to ℓ(w); if ℓ(u) = ℓ(w), it is
this vertex alone. Then P, with its ends replaced by their images, and R form a circuit C of T. The two sides of C can
be named after the two sides of P so that*

- *(1) a vertex of K on a side of P lies on the side of C with the same name;*
- *(2) if a ring vertex y lies on a side of P and ℓ(y) is not on R, then ℓ(y) lies on the side of C with the same
  name.*

*Proof.* The inner vertices of P are in K and R is in H, so C has no repeated vertex. It has at least three edges:
this is clear if ℓ(u) ≠ ℓ(w), and if ℓ(u) = ℓ(w), then P has at least two inner vertices by Lemma 1 (a).

At an inner vertex x of P the two edges of P divide the other edges at x into two groups, one for each side of P. By
Lemma 1 the edges of T at x are divided in the same way by the two edges of C: one group leaves x to the left of C,
the other to its right, and left stays left from one inner vertex to the next. So all edges that leave P to one side
go to one side of C, and those to the other side to the other. This gives the names. An edge of T does not cross C.

(1) Let v ∈ K be on side A of P. As K is connected, there is a path in K from v to an inner vertex of P; stop at the
first vertex x of P. This path stays on side A, so its last edge arrives at x from side A. In T no vertex of it but x
lies on C, as C meets K only in P. So it stays on one side of C, and by its last edge this is A.

(2) By (K5) y has a neighbour x in K. If x is on P, the edge from x to y leaves P to side A, so its image leaves C to
side A. If not, x is on side A, because the edge xy does not cross P, and by (1) x is on side A of C. In both cases
ℓ(y) is on side A of C or on C. If it is on C, it is on R, as ℓ(y) is not in K. ∎

This is C2 of L004 with two changes. R may be any path in H; there it is at most one edge. And y need not be adjacent
to an inner vertex of P. The first change is what makes Kempe chains accessible (Lemma 5).

**Lemma 3 (C3 and C4).** *Let P be a K-path from u to w with d edges. Count on each side of P the vertices of K, and
add 1 if there is an admitted ring vertex, 2 if there are two admitted ring vertices with a common neighbour in K.*

- *C3. Let 3 ≤ d ≤ 5. A ring vertex is admitted if it has a common neighbour in K with u or with w. If both counts are
  at least 1, and at least 2 if d = 5, then ℓ(u) ≠ ℓ(w).*
- *C4. Let 2 ≤ d ≤ 4. A ring vertex is admitted if its image is different from those of u and of w by C1 or C3. If
  both counts are at least 1, and at least 2 if d = 4, then ℓ(u) and ℓ(w) are not two different vertices joined by an
  edge.*

*Proof.* C3. Suppose ℓ(u) = ℓ(w). Then R is one vertex and C has d edges. An admitted ring vertex has another image
than u or w, by C1, so its image is not on R. By Lemma 2 everything counted lies strictly on the two sides of C. The
vertices counted on one side are different; for two ring vertices this follows from their common neighbour, by C1. So
C is short, against (∗). C4. Suppose ℓ(u) and ℓ(w) are different and joined by an edge, and take this edge as R. Then
C has d + 1 ≤ 5 edges and is short for the same reason. ∎

(L004 and L010 admit only ring vertices adjacent to an inner vertex of P. So every path printed in the drafts serves
here.)

*Example.* In configuration 24 let u = 1 and w = 3, both neighbours of the vertex 9. The path 1, 9, 3 has d = 2 edges.
On one side is the ring vertex 2, whose image is different from those of 1 and 3 by C1, since all three see 9; on the
other is the vertex 10 of K. So ℓ(1) and ℓ(3) are not adjacent.

## 3. Contraction

A *merge* is a set of disjoint *blocks* of ring vertices, each with at least two. A word is *constant* on it if it has
one colour on each block.

**Lemma 4 (contraction).** *Let a merge be given such that*

- *(i) any two ring vertices of one block satisfy C4 for some K-path;*
- *(ii) any two ring vertices of different blocks satisfy C1, or C3 for some K-path;*
- *(iii) each block β has a set J of vertices of K that is connected in K and contains a neighbour of every ring
  vertex of β, and the sets of different blocks have no vertex in common.*

*Then:*

> **(S2)** S contains a word that is constant on the merge.

Example: configuration 24 with the blocks {1, 3, 7} and {4, 6}. The sets J are {9, 12} and {10, 11}. K has one more
vertex, 13. The two *trees* (connected graphs without circuits) that are contracted are these; 13 and all other edges
at 9, 10, 11, 12 are deleted.

```
        1 --- 9 --- 3              4 --- 10 --- 11 --- 6
              |
              12 --- 7
```

*Proof.* For each block β let M consist of its set J and the images of its ring vertices. By (iii) and Lemma 1 the
edges of T with one end in J and the other in M connect M; choose a tree of such edges with exactly the vertices of M.
By (ii) and (iii) the sets M of different blocks are disjoint. In T delete all vertices of K that are in no J, and all
edges at vertices of the sets J that are not in the trees. Then contract the trees, that is, shrink each of them until
it is one vertex. The new graph T′ is planar. Its edges are the edges of H.

*T′ has no loop.* A loop would come from an edge of H between two different vertices of one M, so between different
images of two ring vertices of β. This is excluded by (i).

T′ has fewer vertices than T, since the vertices of K are gone or shrunk away, and fewer edges. So it has a
4-colouring. Give each vertex of H the colour of the vertex of T′ that it became part of. This is a 4-colouring of H,
because every edge of H is still there and its ends became different vertices. The word it shows is constant on the
merge. ∎

If two ring vertices of one block have the same image, nothing changes. That the blocks do not cross on the ring is
not asked for; it follows from (iii). For if u, v, u′, v′ followed each other on the ring, u and u′ in one block and v
and v′ in another, a K-path from u to u′ through the one set J and one from v to v′ through the other would meet.

## 4. Kempe steps

**Splits, arcs, patterns.** A *split* divides the colours into two pairs: ab ∣ cd, ac ∣ bd or ad ∣ bc. Take a word and
a split.

- A *change edge* is a ring edge whose ends have colours in different pairs. There is an even number 2k of them. If k
  ≥ 1, they cut the ring into 2k *arcs*; the *type* of an arc is its pair of colours. The types alternate.
- A *pattern* joins the change edges two by two by *chords* that do not cross: there are no chords ee′ and ff′ with
  the order e, f, e′, f′ on the ring. A chord *separates* two arcs if it has one on each side.
- Two arcs are in one *block of the pattern* if no chord separates them. An arc is *alone* if no other arc is in its
  block.
- To *swap* a set of arcs means to exchange, on every arc of the set, the two colours of its type.

(The blocks of a merge and the blocks of a pattern are two things; L010 uses the word for both, and which is meant is
always clear from the context.)

*All arcs of a block have one type:* between two arcs of different types lies an odd number of change edges, because
the types alternate; so some chord has exactly one of its two ends there, and it separates the two arcs.

*Example.* This is entry 7 of the list of 24 in L010. The ring vertices are 1 to 8, an arc is written by its ring
vertices, and the change edge n lies behind the n-th arc. The four change edges have two patterns. For each of them
one swap leads to a word that is known not to be in S. So the word itself is not in S, by Lemma 5.

<!-- BEGIN EXAMPLE -->
`abcbdcab`, split ab ∣ cd, arcs 7812 · 3 · 4 · 56:

| Chords | Blocks | Swap | New word | Not in S, because |
|---|---|---|---|---|
| 1–2, 3–4 | {7812, 4}, {3}, {56} | {3} | `abdbdcab` | it is `abcbcdab`, entry 5 there |
| 1–4, 2–3 | {7812}, {3, 56}, {4} | {4} | `abcadcab` | it extends, 9 to 13 being dbabc |
<!-- END EXAMPLE -->

**Chains and classes.** Let f be a 4-colouring of H that shows the word. A *chain* is a connected piece of the graph
formed by the vertices of H with colours in one pair of the split and the edges of H between them. If i and i+1 are in
one arc, ℓ(i) and ℓ(i+1) are joined by an edge of H, so they are in one chain. So the images of an arc lie in one
chain. The arcs whose images lie in the same chain form a *class*. All its arcs have one type. Ring vertices with the
same image are in one class.

```
      Why two classes do not cross: i and i' are in one class, j and j' in another.

      S₀:  . - - - j - - - .                  T:   P and the path R in the chain of i and i'
           |               |                       form a circuit C; the images of j and j' are
           i ----- P ----- i'                      on different sides of it; their chain would
           |               |                       have to cross C, and it cannot.
           . - - - j' - - -.
```

**Lemma 5 (consistency).** *Take a word of S and a split.*

> **(S3)** There is a pattern such that swapping any union of its blocks gives a word of S again.

(If k = 0, a swap only renames colours.)

*Proof.* Let f be a 4-colouring of H that shows the word.

*Step 1: classes do not cross.* Suppose there are ring vertices i, j, i′, j′ in this order around the ring, i and i′
in a class with the chain D, j and j′ in a class with another chain E. Take a K-path P from i to i′ and a path R in D
from ℓ(i) to ℓ(i′), and C as in Lemma 2. The ring vertices j and j′ lie on different sides of P. Their images are in
E, so not on R. By Lemma 2 (2) they lie on different sides of C. But E is connected and does not meet C, since C
consists of vertices of K and of D. Contradiction.

*Step 2: the pattern.* Take the arcs of one type, called the first. For each class of them let A₁, …, A_n be its arcs
in ring order, and A_{n+1} = A₁. For i = 1, …, n join the change edge at the end of A_i with the change edge at the
beginning of A_{i+1}. Each change edge is the end or the beginning of exactly one arc of the first type, so it is
joined exactly once. The chord cuts off the *gap* G_i, the arcs strictly between A_i and A_{i+1} (all arcs but A₁ if n
= 1).

```
      one class A₁, A₂, A₃ of the first type:      A₁ )--- G₁ ---( A₂ )--- G₂ ---( A₃ )--- G₃ ---( A₁
                                                      `---------´     `---------´     `---------´
                                                     each pair ) ( of ends of a gap is a chord
```

*The chords do not cross.* The gaps of one class have no arc in common. If 𝒜 and ℬ are two classes of the first type,
then by step 1 all arcs of ℬ lie in one gap of 𝒜, so all chords of ℬ have both ends there.

*No chord separates two arcs of one class.* Take the chord with the gap G_i of a class 𝒜. No arc of 𝒜 is in G_i.
Another class of the first type is in G_i as a whole or not at all, as was just said. Suppose a class of the second
type has one arc in G_i and one outside. Then n ≥ 2, and A_i and A_{i+1} separate the two arcs, against step 1. So
**every block of the pattern is a union of classes.**

*Step 3: the swap.* Let U be a union of blocks, so a union of classes. In the chains that belong to them exchange the
two colours of their type. The result f′ is a 4-colouring of H: an edge with both ends in one chain keeps different
colours; two adjacent vertices with colours in one pair are in one chain; and colours in different pairs stay so. A
ring vertex in U changes its colour. A ring vertex not in U is in another class, so its image is in another chain and
keeps its colour. So f′ shows the word with U swapped. ∎

**How this is used.** To show that a word is not in S it is enough to name a split and, for every pattern, a union of
blocks after whose swap the word extends or is known not to be in S. The number of patterns grows fast (2, 5, 14, 42
for 4, 6, 8, 10 change edges). The next lemma says that a few swaps are enough.

```
      Window: k+1 change edges in a row,         Fan: from one change edge e over 1, 3, 5, … arcs
      swap one arc between two of them

       |  A  |  B  |  C  |                         e |-- 1 --|
       e1    e2    e3    e4   (k = 3)              e |-------- 3 --------|
                                                   e |-------------- 5 --------------|    (k = 3)

      Tail family: arcs of one type A1, A2, A3, A4; swap  A2 A3 A4,  or  A3 A4,  or  A4,
      or the arc of the other type between A4 and A1.                                     (k = 4)
```

**Lemma 6 (arc facts and families of swaps).** *Let a pattern with 2k change edges be given.*

- *(a) The stretch between two joined change edges is a union of blocks. If the two follow each other, the arc between
  them is a block.*
- *(b) Let P and Q be ring vertices in one block, and take one of the two stretches between them. If exactly one arc
  lies there, it is a block. If three arcs X, Y, Z lie there in this order and Y is not in the block of P, then Y is a
  block and X ∪ Z is a block.*
- *(c) Let k ≥ 2. In each of the following families at least one of the k swaps is at a union of blocks.*
  *Window: k + 1 change edges that follow each other, and the k arcs between neighbours among them.*
  *Fan: one change edge e, and the k stretches from e to the change edges 1, 3, 5, …, 2k − 1 steps further.*
  *Tail family: the arcs A₁, …, A_k of one type in ring order; the swaps at A_{j+1} ∪ … ∪ A_k for j = 1, …, k − 1, and
  at the arc between A_k and A₁.*

*Proof.* (a) A block lies on one side of each chord. If the two change edges follow each other, one side is a single
arc.

(b) No chord separates P from Q, so each chord has both ends in the stretch or none. *One arc:* there are two change
edges, and they are joined. Use (a). *Three arcs:* there are four change edges e₁, e₂, e₃, e₄. If e₁e₂ and e₃e₄ were
joined, no chord would separate Y from P. The only other way without crossing is e₁e₄, e₂e₃. Then Y is cut off by
e₂e₃; X and Z are separated from Y by e₂e₃, from the rest by e₁e₄, and by no chord from each other.

(c) *Window.* Only k − 1 change edges are not in the window, so not every one of its k + 1 edges is joined to one
outside. Among the chords with both ends in the window take one, ef, with the fewest change edges between e and f. If
there were one between them, its partner would be there too, because chords do not cross, and this chord would be
shorter. So e and f follow each other; use (a).

*Fan.* The change edges between e and its partner are joined among themselves, so their number is even, and the
partner is an odd number of steps from e. Use (a).

*Tail family.* If A₁ and A_k are in one block, the arc between them is a block by (b). Otherwise let A_m, m < k, be
the last arc in the block of A₁. Suppose some A_i with i ≤ m and some A_j with j > m are in one block. By the choice
of m this is not the block of A₁, so 1 < i < m. Some chord separates A₁ from A_i. It separates neither A₁ from A_m nor
A_i from A_j. So A₁ and A_m lie on one side of it and A_i and A_j on the other. But their order is A₁, A_i, A_m, A_j.
Contradiction. So no block has arcs both among A₁, …, A_m and among A_{m+1}, …, A_k. As a block has no arcs of the
other type either, A_{m+1} ∪ … ∪ A_k is a union of blocks. ∎

((b) and the tail family are from L010, the window and the fan from L007.)

## 5. What would change on adoption

| In the drafts | Taken there from | Here |
|---|---|---|
| (S1) | L007, Lemma 1 (section 9 of L010: L009, Fact 1) | (S1) in section 1 |
| C1, C3, C4 | L004, Lemma C, with RSST's (3.3) | Lemmas 1 and 3 |
| (S2) | L007, Lemma 5 (section 9: Fact 3′ and L009, Fact 2) | Lemma 4, with the sets J of section 7 |
| (S3) | L007, Lemmas 2 to 4 and Theorem 1 (section 9: (S3′) and the Separation Lemma) | Lemma 5 |
| windows and fans | L007, Lemmas 8 and 10 | Lemma 6 (a), (c) |
| arc facts, tail family (Lemma T) | proved in L010 | Lemma 6 (b), (c), the same statements |

(S1), (S2), (S3) are here the same statements as in section 1 of L010, but that (S2) asks for the sets J besides; and
"pattern" and "block" have the same meaning. So **sections 2 to 7 of L010, sections 2 to 4 of L011 and section 2 of
L014 stay as they are, word for word.** So do the Walk Lemma, the List Lemma, the arc facts and Lemma T in section 1
of L010 and the Parity fact in section 1 of L011. These paragraphs would change:

- **L010, top:** "What it rests on" (L021 in place of L004, L007, L009 and (3.3)), and in "Reading" the sentence on
  section 9.
- **L010, section 1:** in "Configurations" the sentence that L004 and L007 need r ≥ 6; the paragraph "We use from
  L007" with (S1), (S2), (S3), where (S2) gets (iii) of Lemma 4 as a further condition (section 7 below gives the sets
  for it; "non-crossing" then follows); the sentence "Safety is tested with Lemma C of L004"; and the sentence that
  takes windows and fans from Lemmas 8 and 10 of L007. The first paragraph there, on the minimal counterexample as in
  L009, and the remark on d = 5 in section 2 name L004 and L009 for another purpose and can stay.
- **The words "proper", "non-crossing" and "safe" keep their meaning in L010.** The sets J belong to (S2) only and are
  no part of "safe": Lemma 1 of L012 uses these words too, also for 324 and for a merge of 325, for which there are no
  sets J ([L021b](draft-L021b-foundation-for-lists.md), section 1).
- **L010, sections 9 and 12:** section 9 is no longer needed and can go, with the item "The same for all divisions
  into classes" in section 12; in "By hand only" there, L021 comes in place of L004, L007 and L009, and the words on
  section 9 go.
- **L011:** "What it rests on" at the top, and "By hand only" in section 9. (Section 1 there sends the reader to
  section 1 of L010 and can stay.)
- **L014:** "What it rests on" at the top and "By hand only" in section 7, both for Theorem T only. Sections 3 and 4
  use Lemma 1 of L012 on added edges, and go on resting on what L012 rests on, or on this text and its continuation
  [L021b](draft-L021b-foundation-for-lists.md).
- **Two places that refer to section 9 of L010:** the item "The same for all divisions into classes (L010, section 9)"
  in section 9 of L011, and the sentence "The same for all divisions into classes that do not cross (L010, section 9)"
  in section 7 of L014. If that section goes, they go with it, or refer to the classes of section 4 here. The first
  lines of `src/merge_walk_families.py` and `src/merge_walk_hubs.py` name that section too.
- **L010, section 8** (candidates, not results): a merge there would need (iii) of Lemma 4 as well. Sets J exist for
  the merges of 349, 3, 105 (the earlier list), 236 and 390; section 7 gives them.

The proposal [A hub with an odd number of fives](proposed-lemma-odd-fans.md) proves its own contraction and
consistency lemmas for the case that all ring vertices are different in T. It does not need this text, and this text
does not need it.

## 6. Section 9 of L010

I went through its proofs once more and found no error in them; this is one reading by hand. Every finite step of it
was checked by program (section 9 below). It is sound, but no longer needed. It needs more than this text: a
continuous map of the disc (Fact 2 of L009), an extended graph with an extra circuit, convex hulls, and that the
complete graph on five vertices is not planar. It also works with the divisions into classes themselves, which are
more numerous than the patterns (55 for 14 if k = 4; 273 for 42 if k = 5; 1428 for 132 if k = 6). So it has to prove
the arc facts and the three families of Lemma 6 a second time, and sections 2 to 7 have to be read again with "class"
for "block". Its remark that nothing else changes was confirmed by program for the covered configurations of Theorems
A to D, and the same holds for Theorems E, F, G and T.

## 7. The sets J for the theorems

For every row of units and every size, with the names of the drafts:

<!-- BEGIN SETS -->
| Theorem | Blocks | J of the first block | J of the second block |
|---|---|---|---|
| A | B | h and the rim | – |
| B | B; {y, y′} | h, x₀, …, x_e | u, z |
| C | A; {2, 4} | h, s, x₁, …, x_m | y₃ |
| D | B ∪ {g}; {q, q₂} | h, u, x₀, …, x_e | z, z₂ |
| E | B | all of K | – |
| F | A; {2, 4} | h, s, x₁, …, x_m | y₃ |
| G | B | all of K | – |
| T | A; {2, 4} | h, s, x₁, …, x_m | y₃ |
<!-- END SETS -->

*Proof of (iii) of Lemma 4.* Each first set is a hub with neighbours of it, so it is connected, or all of K; u and z,
and z and z₂, are adjacent. A ring vertex shared by two neighbours on the rim sees one of them in J. In B the vertex t
sees x_e, y sees u and y′ sees z. In D the vertices t and g see u, q sees z and q₂ sees z₂. In C, F and T the ring
vertices 1 and z see s (z is 5 in C and 6 in F), and y₃ sees 2 and 4. In E and G there is nothing to show. ∎

*(K1) to (K5) for these families.* A vertex x_j of a row has the hub, two neighbours on the rim, and then two or three
ring vertices that follow each other: one run. The other vertices of K have the lists of neighbours printed in the
drafts, which do not depend on the row; only the hub does, and it sees no ring vertex. The vertex s in Theorems C, F
and T has two runs with one member each. All vertices of K hang on the hub directly or by the front. The ring has at
least 6 vertices except for the rim of five fives, which L010 leaves out.

For the four configurations that L010 treats by a rule and a list alone, the smallest sets, found by program:

<!-- BEGIN SMALL -->
| Configuration | Blocks | Sets J |
|---|---|---|
| 24 | {1, 3, 7}; {4, 6} | 9, 12; 10, 11 |
| 27 | {1, 3, 5}; {6, 8} | 10, 11; 15 |
| 48 | {2, 4, 6, 8, 10} | 11, 13, 15, 16 |
| 350 | {1, 6, 8, 10}; {2, 5} | 16, 17, 18, 19; 12, 13, 15 |
<!-- END SMALL -->

For the merges of section 8 of L010, *which are no results,* the smallest sets, found in the same way. By the same
program every pair there is safe by Lemma 3. For 105 this is the merge of the earlier list, not that of Theorem E:

<!-- BEGIN CANDIDATES -->
| Configuration | Blocks | Sets J |
|---|---|---|
| 349 | {1, 6, 8, 10}; {2, 5} | 16, 17, 18; 12, 13, 15 |
| 3 | {1, 4}; {6, 8} | 9, 11; 15 |
| 105 | {1, 3, 5, 7}; {8, 10} | 12, 14, 16; 17, 19 |
| 236 | {1, 7, 9, 11}; {2, 4, 6} | 18, 20, 21; 16, 17, 19 |
| 390 | {1, 5, 7, 9, 11}; {2, 4} | 13, 16, 18, 23; 20 |
<!-- END CANDIDATES -->

## 8. Do the ring vertices have different images?

Lemma 3 of L016 and Lemma K of L019 say "the ring is a circuit of T". For that all ring vertices must have different
images. L019 proves this for its families from paths with at most 5 edges (Lemma P and Lemma D there). For the 21
configurations of the three drafts:

<!-- BEGIN DIFFERENT -->
| Configuration | Have the ring vertices different images? |
|---|---|
| 12, 21, 24, 27, 38, 48, 82, 105, 344, 350, 383, 396 | yes, by Lemma P of L019 |
| 45, 46, 71, 72, 92 | yes, by Lemma P and other short circuits, found by the program |
| 70 | **not by (∗) alone.** One image in an example: 3 and 10 (27 vertices), 4 and 10 (26 vertices) |
| 93 | **not by (∗) alone.** One image in an example: 3 and 7 (30 vertices), 3 and 8 (29 vertices) |
| 107 | **not by (∗) alone.** One image in an example: 3 and 9 (37 vertices), 3 and 10 (37 vertices) |
| 108 | **not by (∗) alone.** One image in an example: 3 and 9 (37 vertices) |
<!-- END DIFFERENT -->

- *Second row.* Lemma P leaves pairs open, always with the ring vertex that only y₃ sees (3 in the names of the
  theorems). If the two had one image, the ring would become two circuits of T through this vertex, and there is a
  short circuit among the edges at K, the ring and, where one of the two circuits has at most 5 edges, the inside of
  it. Such an inside has at most one vertex, by (∗), and every way to fill it was tried. This is a finite check by
  program, not written out.
- *The rows with bold letters.* There are triangulations without a short circuit in which the configuration appears
  and the two ring vertices named have the same image. The number of vertices is that of the triangulation.

These triangulations are not minimal counterexamples, and nothing is said about whether such a pair can coincide in a
minimal counterexample. They show that it cannot be excluded *from (∗) alone*. Another property of a minimal
counterexample might exclude it; none is known here. The proofs above are not touched: a circuit through K and a chain
takes the place that the ring has in L016 and L019.

## 9. What is checked by program

*Covered* means here: one of the 21 configurations 12, 21, 24, 27, 38, 45, 46, 48, 82, 92, 93, 344, 350, 383 (L010),
105, 107, 108, 396 (L011) and 45, 46, 70, 71, 72, 92, 93, 107, 108 (L014, Theorem T).

`python -m src.check_foundation` (about a minute; its tools are in `src/foundation.py`), results of 2026-12-25:

- (K1) to (K5) for all 633 free completions of the data file.
- For the covered configurations the merges: (i) and (ii) of Lemma 4 for all 306 pairs with a path found anew; each of
  the 261 printed rows of paths for them (the files of L010 and L011; 45 of these rows stand in the text of L010 as
  well, for 24, 27, 48 and 350, and are the same there), with only the vertices named there counted; (iii), with the
  smallest sets J. The same for the merges of section 8 of L010: 78 pairs and 36 printed rows.
- Step 2 of Lemma 5: each division into classes that do not cross gives a pattern whose blocks are unions of classes,
  k ≤ 7. Lemma 6 for all patterns, k ≤ 7.
- The finite steps of section 9 of L010.
- *The words, without the arguments of the drafts:* the constant words, and the helpers of the lists, fall in rounds
  of single Kempe steps until no constant word is left; once for all patterns, once for all divisions into classes,
  with the same numbers. All 273 lines of the ten lists of L010.
- Lemmas 1 to 5 on 840 random triangulations in which a covered configuration appears; in 419 of them ring vertices
  share an image, in 153 ring edges do. Among this are 240 contractions of Lemma 4, followed on the drawing, and 30237
  swaps. Lemma 3 is tested backwards: where its conclusion fails, the circuit named is short. *These are tests, not
  proofs.*
- Section 8.
- With the step programs of the drafts: Theorems A to G and T for the covered members, every case, for all patterns
  and for all divisions; the words left over are the same and are entries of the lists; the rules of 24, 27, 48 and 350.
- (K1) to (K5) and the table SETS of section 7 for all members with ring size at most 15, every pair safe up to 13. A
  member is here a theorem with a row. Many rows give the same configuration (a row and its mirror image; in A also
  its rotations; and every member of C and of F is one of T):

<!-- BEGIN MEMBERS -->
| Theorem | A | B | C | D | E | F | G | T | all |
|---|---|---|---|---|---|---|---|---|---|
| Rows | 247 | 61 | 56 | 29 | 61 | 56 | 59 | 112 | 681 |
| Different configurations | 94 | 61 | 36 | 29 | 61 | 56 | 59 | 92 | 396 |
<!-- END MEMBERS -->

- The credit under "Prior work", as far as the note [outside-families.md](outside-families.md) goes. The program tests
  on the plane graphs that the members named there for a family arise from the first by putting in fives at one place.
  It does not test what the outside repository says.
- The tables of this text between the marks BEGIN and END. Of the table of section 10 only this: the configurations, and
  that "Besides" names the Walk Lemma, the List Lemma and the Parity fact exactly where the sections with the proofs do.
  Its column "Lemmas used" is by hand. *The rest of the prose is read by no program,* the statements of Lemmas 1 to 6
  included: a false change there is accepted.

`python -m src.test_foundation` (12853 tests) makes changes in all of this, nearly all of them one change that makes
something false, and asks that each is refused for the reason expected. The other tests compute a number in a second
way, for instance the number of words that extend, which agrees with the one RSST print for the 15 covered
configurations with r ≤ 11. In C4 of Lemma 3 a ring vertex has to have another image than *both* ends. For the 146108
paths with at most 4 edges between ring vertices that are not neighbours, in all 633 configurations, a program that
asks this for one end only gives the same answers; `test_foundation` counts this. So no result shows the condition, and
it is tested by itself.

*By hand only:* Lemmas 1 to 6 as general statements; the table of section 7 beyond ring size 15; that the definitions
of RSST are as given here.

## 10. What each theorem then rests on

All of them rest on the definitions of a minimal counterexample, of "configuration", "appears" and "free completion";
on (∗); on Lemmas 1 to 6; and on two facts from topology: a circuit cuts the sphere into two sides, and deleting and
contracting edges keep a graph planar. RSST's paper was not opened for this text. (∗) is taken as L004 quotes it, the
definitions as the drafts L009 and L010 give them; automated readers compared them with the paper on 2026-12-28, no
person has, as far as we know. That r ≥ 6, that no two edges have the same ends, and (K3) do not follow from RSST's
definitions; they are seen from the lists. None of them rests on L007, L009, (3.3), contracts, or a largest
consistent set. Besides this each rests on its own section, and on this:

<!-- BEGIN RESTS -->
| Theorem | Configurations | Lemmas used | Besides |
|---|---|---|---|
| L010, A, even degree | 21 | 1–5, 6 (b) | Walk Lemma |
| L010, B, even degree | 82 | 1–5, 6 (b) | Walk Lemma |
| L010, C, with a pair | 92, 93 | 1–5, 6 (b) | Walk Lemma |
| L010, A, B, C and lists | 12, 38, 45, 46 | 1–6 | Walk Lemma, the words left over, and the lists |
| L010, D | 383, 344 | 1–6 | Walk Lemma, the lists, two families of swaps of their own for 344 |
| L010, sections 6 and 7 | 24, 27, 48, 350 | 1–6 | the colouring rules (List Lemma for 48, Walk Lemma for 48 and 350) and the lists |
| L011, E | 105 | 1–5, 6 (b) | Walk Lemma, Parity fact |
| L011, F | 107, 108 | 1–5, 6 (b) | Walk Lemma |
| L011, G | 396 | 1–5, 6 (b) | Walk Lemma, Parity fact |
| L014, T, m odd | 92, 93, 107, 108 | 1–5, 6 (b) | Walk Lemma |
| L014, T, m = 4 | 45, 46, 70, 71, 72 | 1–5, 6 (b), window in 6 (c) | Walk Lemma, the table of the words W |
<!-- END RESTS -->

The Walk Lemma and the List Lemma are proved in section 1 of L010, the Parity fact in section 1 of L011; they use
nothing else. Theorems with a free size rest on their text alone for sizes beyond those that programs went through.
For the lists a program has read every line; a reader has to do so too.

*Not treated.* Sections 3 and 4 of L014 and the drafts L012, L013, L015 and L018 use merges with added edges (Lemma 1
of L012). They are not covered by Lemma 4 as it stands. The draft [L021b](draft-L021b-foundation-for-lists.md) continues
this text with Lemmas 7 to 12 for the lists of L012, L015 and L018 and the case tables of L014.

## Prior work

The reducing contraction and Kempe chains with patterns are classical (Birkhoff; RSST). C1 to C4 are from
[L004](../lemmas/L004-counting-relations.md), the direct contraction in this form from the drafts
[L016](draft-L016-odd-fans.md) and [L019](draft-L019-rows-of-fives.md), steps 1 and 2 of Lemma 5 from L016, where all
ring vertices are different. New against our drafts is that they may have the same image. No novelty is claimed for
the lemmas of this text.

The public repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence) reported earlier
that the fan and HexTail families and others are reducible for every size, checked by the Lean kernel. **Ten of the 21
configurations belong to families treated there:**

<!-- BEGIN CREDIT -->
| Configuration | Family there |
|---|---|
| 12 | F12 |
| 21 | F21, F98 |
| 24 | Fan3, Heptagon |
| 27 | Heptagon, HexFan |
| 38 | HexTail |
| 48 | F12 |
| 82 | F19 |
| 344 | HexTail |
| 383 | F19 |
| 396 | F21 |
| 45, 46, 70, 71, 72, 92, 93, 105, 107, 108, 350 | in none of the 17 families of the note |
<!-- END CREDIT -->

The names are those of that repository; the note [outside-families.md](outside-families.md) describes the families,
and L016 and L019 say more on four of them. Each theorem there is stated from some size on; whether the smallest of
these members are within that range was not looked up. That the other eleven are in none of the 17 families of the
note says nothing about other pages of that repository. Its reducers for F12, F19, F21 and F98 were not compared with
the merges here, and its proofs were not built or judged. L010 and L011 name that repository now as well.

## Record

- *First version, 2026-12-25, and its reader.* Nothing was refuted, neither in Lemmas 1 to 6 nor in a finite claim.
  The reader's own programs repeated (K1) to (K5) for the 633; the merges of the 21, with the same smallest sets J;
  section 8, with the same pairs and numbers of vertices; patterns and divisions for k ≤ 6; the words and the 273
  lines. Not repeated that way: the cases of Theorems A to G and T, the printed rows of paths, k = 7, and the members
  beyond the 21.
- *Seven corrections* were asked for, and all were made. (1) The credit named only 24, 27, 38 and 344; six more belong
  to families of the public repository. (2) "681 members" counted the same configuration several times. (3) It was
  said that every foundation "must" allow ring vertices with the same image; shown is only that (∗) does not exclude
  it, for 70 and 93 as well as for 107 and 108. (4) It was said that only section 1 of L010 would have to be changed.
  (5) That all arcs of a block have one type was used in Lemma 6 (c) and not said. (6) The table of section 10 did not
  name the Parity fact. (7) Step 1 of Lemma 5 was not credited to L016.
- *Errors of the programs on the way.* A first check of section 8 said that only 107 and 108 are exceptions. It filled
  small holes with too many vertices, so that the filling itself made the short circuit; with all fillings tried, 70
  and 93 came in. The reader for the rows of paths first missed the second vertex in "ring 5 and 6" and refused a
  right row. The first check of the credit put a new five only between two neighbours of the hub and refused a right
  family.
- *This wording, 2026-12-25.* The text was rewritten in the words of the proposal for `lemmas/` ("class" for what was
  called "trace", "ring vertex" and "image"), with pictures, the example of section 4 and the marked tables. No lemma
  and no proof was changed in substance.
- *Second reader, 2026-12-25, of this wording.* Nothing was refuted. By pencil: Lemmas 1 to 6, and their uses in sections
  2 to 7 of L010, 2 to 4 of L011 and 2 of L014. By his own programs: (K1) to (K5), the merges and the printed rows, step
  2 of Lemma 5 and Lemma 6 for k ≤ 7, the 273 lines, the words, section 8, and the families for rows of up to 11
  vertices. Not repeated that way: the cases of Theorems A to G and T for free sizes, the numbers 681 and 396, and the
  finite steps of section 9 of L010. *Seven corrections* were asked for; each was tested, each was right, and all were
  made. (1) Section 1 gave no reason why T has no vertex of degree 0, 1 or 2. (2) The table of section 10 named only the
  List Lemma for 48; its case 7 = c, 9 = d uses the Walk Lemma. The program compares this now. (3) Two false changes of
  the program passed all tests: that C4 admits a ring vertex which differs from one end only, and that a hole of 5
  edges is never filled with an inner vertex. No result changes by either; both are refused now. (4) Section 5 let
  section 9 of L010 go and did not name the places that refer to it. (5) It did not say that (iii) concerns section 8 of
  L010 as well. (6) "All 420 pairs" counted 114 pairs twice, as six merges stand in two drafts, and "306 printed rows"
  counted 45 rows twice. The numbers are 306 and 261. (7) L010, L011 and the overview did not say which of their
  configurations belong to families of the public repository.
- *What his false copies showed.* Of 30 false changes 25 were refused. The others were the two of (3) and three of the
  prose: hypothesis (iii) of Lemma 4 cut out, a bound in Lemma 3 lowered, and the column "Lemmas used" of section 10
  falsified. These three would be accepted still, as section 9 says.
- *Later:* two pointers to the continuation L021b, in section 5 (item L014) and at the end of section 10. And a
  correction in section 5, asked for by a reader of L021b: it had put the sets J into the paragraph of L010 that says
  what "safe" is. Lemma 1 of L012 uses that word, and would then not speak of 324. Now they are a condition of (S2)
  only. Nothing else was changed.
- *After a reading of the proposal on short walks.* An independent reader went through sections 1 to 8 and 15 of [that
  text](proposed-lemma-short-walks.md), which has Lemmas 1 to 6 with nearly the same words, and not through this one.
  Three of the defects found there stood here too and are mended. (1) In the picture of Lemma 2 both images stood
  outside the circuit C, so on the same side. (In that of Lemma 5 the ring, which was not joined to the four vertices
  on it, is drawn anew.) (2) In Lemma 4 the tree was to be chosen among all edges with an end in J, which can lead out
  of M; now both ends are in M. (3) That S₀ is turned over if K appears as a mirror image was not said before Lemma 1.
