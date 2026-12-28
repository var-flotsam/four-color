# PROPOSAL — Short walks: 21 configurations on one foundation

<!-- BEGIN BOX -->
> **This is a proposal. Nothing in it is adopted, and nothing in it is counted.** Coverage is decided in `lemmas/` by
> the collaborator and is 7 of 633 now; this file does not change that. What adopting it would take is said at the end.
<!-- END BOX -->

**Status:** draft (hand proofs; the finite steps are read from this text and followed by a program, see "Check"; not
formalized). The mathematics was read in earlier texts, see "Record". Two readers have gone through the first form of
this text and found no false step; it was mended after that, see "Corrected after two readings". A third has gone
through sections 1 to 8 and 15 of the mended form and found no false theorem; it was mended again, see "Corrected after
a third reading". A fourth has gone through sections 9 to 14, the lists partly by program only, and found no false
theorem, rule or line; five wordings were mended, see "Corrected after a fourth reading". Since then a fifth has gone
through Part I again, and others have compared the definitions and (2.1) with RSST's paper, see "Corrected after a fifth
reading and a comparison with the paper". No theorem and no case had to be changed. The last corrections have been read
by nobody but their writer. **All these readers were automated. No person has read this text yet, as far as we know.**

**What it rests on.** The statement (2.1) of Robertson, Sanders, Seymour and Thomas (RSST), *The Four-Colour Theorem*,
J. Combin. Theory Ser. B 70 (1997), 2–44, quoted as (∗) in section 1; their definitions, as sections 1 and 2 give them;
and the usual facts about curves in the plane. Everything else is proved here. Page numbers are those printed in the
authors' copy, 1 to 42, not those of the journal. (2.1) stands on p. 4 without a full proof: the paper refers to the
literature and to its own (6.5).

**Three parts.** Part I is the foundation, one configuration in full, and one theorem that settles nine. It can be read
and adopted by itself. Parts II and III use Part I only, not each other.

<!-- BEGIN PARTS -->
| Part | Sections | Configurations | Form |
|---|---|---|---|
| I | 1 to 8 | 21, 45, 46, 70, 71, 72, 92, 93, 107, 108 | 21 with a list of 19 lines; the others by tables of cases with reasons |
| II | 9 to 11 | 105, 396 | tables of cases with reasons |
| III | 12 to 15 | 12, 24, 27, 38, 48, 82, 344, 350, 383 | a rule and a list of 16 to 48 lines for each |
<!-- END PARTS -->

## Statement

A *graph* has finitely many vertices and edges; an edge joins two vertices, which are then *adjacent*, or *neighbours*;
a vertex *sees* its neighbours. The *degree* of a vertex is the number of edges at it. A *five*, *six*, *seven*, … is a
vertex of degree 5, 6, 7, …. A *4-colouring* gives each vertex one of the colours a, b, c, d so that neighbours have
different colours. A *plane* graph is drawn in the plane, or on the sphere, without crossings; a *planar* graph can be
drawn so. A *minimal counterexample* T is a plane graph without *loops* (edges from a vertex to itself) that has no
4-colouring and has as few vertices plus edges as possible. The Four Colour Theorem says that there is none.

A *configuration* is a small plane graph with a degree given for each of its vertices, and it *appears* in T if T
contains it with these degrees. Section 2 says this exactly. The numbers are the places in RSST's file of the 633,
`data/rsst/unavoidable.conf`. (The paper names a configuration by page, row and column of its Appendix, p. 5, and says
on p. 12 that one may take the file as the definition and the Appendix as an illustration.) In Theorems 2 to 4 a *row of
m vertices* consists of m consecutive neighbours of one vertex h; they are sixes and *pairs* of neighbouring fives, in
any order, and a pair counts as two vertices. Theorem 2 speaks of two kinds of configurations, both described in section
8.

**Theorem 1.** *Configuration 21 does not appear in a minimal counterexample.*

**Theorem 2.** *Let m ≥ 4. If m is odd, or if m = 4 and the row contains a pair, then the configurations of section 8
with a row of m vertices do not appear in a minimal counterexample.*

**Theorem 3.** *For every odd m ≥ 3 the configurations of section 10 with a row of m vertices do not appear in a minimal
counterexample.*

**Theorem 4.** *For every even m ≥ 4 the configurations of section 11 with a row of m vertices do not appear in a
minimal counterexample.*

**Theorem 5.** *Configurations 12, 24, 27, 38, 48, 82, 344, 350 and 383 do not appear in a minimal counterexample.*

## Covers

<!-- BEGIN COVERS -->
| Theorem | Part | RSST configuration numbers |
|---|---|---|
| 1 | I | 21 |
| 2 | I | 45, 46, 70, 71, 72, 92, 93, 107, 108 |
| 3 | II | 105 |
| 4 | II | 396 |
| 5 | III | 12, 24, 27, 38, 48, 82, 344, 350, 383 |
<!-- END COVERS -->

These are 21 configurations. None of them is covered in `lemmas/`, where 1, 2, 5, 8, 19, 77 and 99 are covered. While
this file is in `notes/` it covers nothing. *If* it were adopted, whole or in parts, alone or with the other proposal [A
hub with an odd number of fives](../notes/proposed-lemma-odd-fans.md) (2, 8, 324, 344, 622, of which 2 and 8 are covered
already; 344 is in both), the tally would be:

<!-- BEGIN TALLY -->
| Adopted | New | Covered then, alone | With the other proposal |
|---|---|---|---|
| Part I | 10 | 17 | 20 |
| Parts I and II | 12 | 19 | 22 |
| Parts I and III | 19 | 26 | 28 |
| all three | 21 | 28 | 30 |
<!-- END TALLY -->

## Part I. The foundation, configuration 21, and nine more

**The plan.** Suppose a configuration K appears in T. Take K out; a hole remains. K has a *ring*, a circuit of r places
around it. Let S be the set of colourings of the ring that come from 4-colourings of the rest of T.

- *(S1) No colouring in S can be continued into K,* or T would have a 4-colouring.
- *(S2) S contains a colouring that has one colour on certain sets of ring vertices,* because a graph smaller than T has
  a 4-colouring (section 4). There are only a few such colourings.
- *(S3) S is closed under certain exchanges of colours* (section 5).

We show for each of these few colourings that exchanges lead from it to one that can be continued into K. So none of
them is in S. This contradicts (S2), and K does not appear in T.

Configuration 21 is the example all the way through sections 2 to 6, and section 7 finishes it.

### 1. What is known about T

A *path* is a row of different vertices, each adjacent to the next. A *circuit* is a closed path, and a *triangle* is a
circuit of 3 edges. A circuit cuts the sphere into two *sides*. The *regions* of a plane graph are the pieces into which
its whole drawing cuts the sphere. RSST's (2.1) (p. 4), with their definitions (pp. 3 and 4) written out, says:

> **(∗)** T is a *triangulation*: every region is bounded by a triangle. If a circuit of T has at most 4 edges, one of
> its sides contains no vertex. If it has 5 edges, one of its sides contains at most one vertex.

We call a circuit *short* if it breaks (∗): at most 4 edges and a vertex on each side, or 5 edges and two vertices on
each side. So T has no short circuit.

*T has no two edges with the same ends.* They would form a circuit with 2 edges, and one side of it would contain no
vertex. All edges in that side would join the same two ends and cut it into regions with 2 edges, but every region has
3.

Because T is minimal, *every planar graph without loops that has fewer vertices and no more edges than T has a
4-colouring.* T is fixed from now on.

### 2. The configuration, its ring, and the ring in T

A *configuration* K is a connected graph drawn in the plane, with at least two vertices and with a degree, at least 5,
given for each vertex. Its infinite region is called the *outer* region, the others are the *inner* regions; we keep
these names when K is drawn on the sphere, where no region is infinite. (RSST draw on the sphere from the start and
name one region of K infinite, p. 4.) The *free completion* S₀ of K is K drawn in a disc, with a circuit around it, the
*ring*, and edges between K and the ring. The ring vertices are 1, …, r in this order. We use the following of S₀.
These are conditions on K; that they hold is said for each configuration below, and a program has tested them for all
633:

- **(K1)** S₀ has no loops and no two edges with the same ends; two ring vertices are adjacent only if they follow each
  other on the ring; all other edges have an end in K, and those with both ends in K are the edges of K.
- **(K2)** All regions inside the ring are bounded by triangles.
- **(K3)** A triangle of S₀ with all three corners in K is the boundary of an inner region of K. (No proof here needs
  this; the program tests it.)
- **(K4)** Every x in K has its given degree in S₀. Go round x and look at the *runs*, the longest stretches of
  consecutive neighbours that are ring vertices. Either there is at most one run (it may be long), or there are several
  and each of them has only one member.
- **(K5)** Every ring vertex has a neighbour in K. (This follows from (K1) and (K2): the region inside the ring at the
  edge from i to i+1 has a third corner. If this were a ring vertex, r would be 3 by (K1), and the region would be all
  of the inside; but K lies there.)

*How this agrees with RSST.* Their configuration (p. 4) is a connected plane graph without loops, with at least one
vertex, each inner region a triangle, and with a degree γ(v) for each vertex v. Let d(v) be the number of edges of K at
v. They ask: (i) K without v has at most two components, and if two, γ(v) = d(v) + 2; (ii) γ(v) ≥ 5, and γ(v) = d(v) if
v is not at the outer region, γ(v) > d(v) if it is; (iii) the ring size, a sum that is the length of the ring (p. 9), is
at least 2. In their free completion (pp. 8 and 9) the ring has no other edges between its vertices; the regions inside
it are triangles; without the ring it is K, and every inner region of K is one of its regions; and each v in K has
degree γ(v) in it. From this follow (K2), (K5), and (K4), where (i) says even more: there are at most two runs. So does
what (K1) says of loops, of adjacent ring vertices, and of the edges with an end in K. *Three things do not follow:*
that r ≥ 3, for RSST allow 2; that no two edges have the same ends, for they allow such edges, in K and between K and
the ring; and (K3), for they allow that a triangle of K has other vertices of K inside. These three are seen from the
lists and tables of the configurations. "At least two vertices" is asked here and not by RSST; each of the 633 has them.

*Example: configuration 21.* K has the seven vertices 12, …, 18, the ring has eleven. 12 is a six without a ring
neighbour; around it lie a five, 13, and five sixes, 14 to 18. The picture is cut open at 13, which is drawn twice.

<!-- BEGIN FIGURE 21 -->
```
   1 --- 2 --- 3 --- 4 --- 5 --- 6 --- 7 --- 8 --- 9 --- 10 -- 11 -- 1 --- 2
    \   /  \   |   /   \   |   /   \   |   /   \   |   /   \   |   /  \   /
     \ /     \ | /       \ | /       \ | /       \ | /       \ | /     \ /
     13 ----- 14 -------- 15 -------- 16 -------- 17 -------- 18 ----- 13
      |        |           |           |           |           |        |
      +--------+-----------+--------- 12 ----------+-----------+--------+
```
<!-- END FIGURE 21 -->

The same as lists: each vertex of K, and after the colon its neighbours in cyclic order, all lists in the same sense.
Such a box says all about a configuration. Ring vertices are the numbers up to r = 11.

<!-- BEGIN LISTS 21 -->
```
Ring: 1 to 11
12: 14, 15, 16, 17, 18, 13
13: 2, 14, 12, 18, 1
14: 2, 3, 4, 15, 12, 13
15: 4, 5, 6, 16, 12, 14
16: 6, 7, 8, 17, 12, 15
17: 8, 9, 10, 18, 12, 16
18: 13, 12, 17, 10, 11, 1
```
<!-- END LISTS 21 -->

**K appears in T** if K is a part of the drawing of T (perhaps of its mirror image), every edge of T between two
vertices of K is an edge of K, every inner region of K is a region of T, and every x in K has its given degree in T.
(This is RSST's definition, p. 5, but for the mirror image, which is not in it. They call two configurations
*isomorphic* if a homeomorphism of the sphere takes one to the other with the degrees; it may be a reflection. Their
(2.2) says that nothing isomorphic to one of the 633 appears in a minimal counterexample. So "K appears" here means that
a configuration isomorphic to K appears in their sense.) We suppose from now on that K appears in T. **H** is T without
the vertices of K.

The ring vertices are not vertices of T, for S₀ is a drawing of its own. But each has a natural *image* in T:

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

**Lemma 1 (images).** *There is a map ℓ from the ring vertices to the vertices of H with this property: write down, for
any x in K, its neighbours in S₀ in clockwise order, and replace every ring vertex i by ℓ(i); the result is the
clockwise list of the neighbours of x in T. Moreover:*

- *(a) if two ring vertices have a common neighbour in K, their images are different;*
- *(b) if i and i+1 follow each other on the ring, ℓ(i) and ℓ(i+1) are different and joined by an edge of H.*

*Proof.* Let O be the outer region of K. All ring vertices lie in O. Every edge of T at x ∈ K that is not in K runs into
O, because the inner regions of K are regions of T. A *corner* at x is a place in O between two consecutive edges of K
at x; if x has only one edge in K, the corner is all around it.

*Each corner contains an edge of T that is not in K.* This is clear if x has only one edge in K, as its degree is at
least 5. Otherwise let xy and xy′ be the edges at the corner, and suppose there is none between them. Then a region of T
lies in the corner. Its boundary is a triangle x y y′, and yy′ is an edge of T between two vertices of K, so an edge of
K. So this region lies in O and its boundary is in K. As O is connected, the region is all of O. Then all regions of K
are regions of T, and T = K. But a neighbour in K of a ring vertex has more edges in S₀, so also in T, than in K.
Contradiction.

*Each corner contains an edge of S₀ that is not in K.* If x has only one edge in K, this is clear again, as its degree
in S₀ is at least 5 by (K4). Otherwise suppose there is none between the edges xy and xy′ at the corner. Then a region
of S₀ lies in the corner, so in O. By (K2) its boundary is the triangle x y y′, and by (K1) yy′ is an edge of K. So the
boundary is in K and does not meet O. As O is connected, the region is all of O. But the ring lies in O. Contradiction.
So the runs around x correspond to the corners at x.

*Matching the edges.* The number of edges at x that are not in K is the same in S₀ and in T, because x has the same
degree in both. If there is at most one corner, all of them lie there. If there are several, S₀ has exactly one in each,
by (K4); T has at least one in each and as many in all, so also exactly one in each. So to each edge from x to a ring
vertex i belongs an edge e(x, i) of T, in such a way that the order around x is kept.

*The outer end of e(x, i) depends on i only.* By (K1) the only ring vertices that i sees are i−1 and i+1, so its
neighbours in K, x₁, …, x_n, follow each other around i. By (K2) there are regions with the corners i, xⱼ, xⱼ₊₁, and xⱼ
xⱼ₊₁ is an edge of K. At xⱼ the edge to i comes next after this edge, on the side of O, and the same holds at xⱼ₊₁. So
in T the edges e(xⱼ, i) and e(xⱼ₊₁, i) are next to this edge, on the same side, and belong to one region of T. Its
boundary is a triangle, so they have the same outer end. Call it ℓ(i). It is not in K, because an edge of T between two
vertices of K is in K.

This proves the main statement. As T has no two edges with the same ends, the neighbours of x in T are all different;
this is (a). For (b): the region of S₀ inside the ring at the edge from i to i+1 has a third corner x, which is in K, as
was said at (K5). So i and i+1 follow each other around x, and ℓ(i) and ℓ(i+1) follow each other around x in T. The
region between them is bounded by a triangle, so they are joined. ∎ (RSST's (3.3), p. 10, gives such a map for every
configuration that appears in any triangulation, and for edges and regions too; they omit the proof. It does not speak
of the order around x, and (a) needs also that T has no two edges with the same ends. Nothing here rests on (3.3).)

**Two ring vertices may have the same image,** if nothing excludes it. So "ring vertex i" and "its image ℓ(i)" are kept
apart in all proofs.

### 3. Different images, and images that are not adjacent

Let u ≠ v be ring vertices. A *K-path* from u to v is a path in S₀ whose inner vertices, at least one, are all in K. As
K is connected, (K5) gives one between any two ring vertices. It cuts the disc into two *sides*. In T its inner vertices
are the same and its ends are ℓ(u) and ℓ(v). To get a circuit of T we close it by a path R outside K.

```
      S₀:  P cuts the disc                       T:  P and R form the circuit C

      . - - -  q  - - - .                              l(q)  one side
      |                 |
      u -- x1 -- x2 --- v                    l(u) --- x1 --- x2 --- l(v)
      |                 |                      \       l(q')        /       other side, or on R
      . - - -  q' - - - .                       `--- R, in H ------´
```

**Lemma 2 (sides).** *Let P be a K-path from u to v, and let R be a path in H from ℓ(u) to ℓ(v); if ℓ(u) = ℓ(v), it is
this vertex alone. Then P, with its ends replaced by their images, and R form a circuit C of T. The two sides of C can
be named after the two sides of P so that*

- *(1) a vertex of K on a side of P lies on the side of C with the same name;*
- *(2) if a ring vertex q lies on a side of P and ℓ(q) is not on R, then ℓ(q) lies on the side of C with the same name.*

*Proof.* The inner vertices of P are in K and R is in H, so C has no repeated vertex. It has at least three edges: this
is clear if ℓ(u) ≠ ℓ(v), and if ℓ(u) = ℓ(v), then P has at least two inner vertices by Lemma 1 (a).

At an inner vertex x of P the two edges of P divide the other edges at x into two groups, one for each side of P. By
Lemma 1 the edges of T at x are divided in the same way by the two edges of C: one group leaves x to the left of C, the
other to its right, and left stays left from one inner vertex to the next. So all edges that leave P to one side go to
one side of C, and those to the other side to the other. This gives the names. An edge of T does not cross C.

(1) Let x′ ∈ K be on side A of P. As K is connected, there is a path in K from x′ to an inner vertex of P; stop at the
first vertex x of P. This path stays on side A, so its last edge arrives at x from side A. In T no vertex of it but x
lies on C, as C meets K only in P. So it stays on one side of C, and by its last edge this is A.

(2) By (K5) q has a neighbour x in K. If x is on P, the edge from x to q leaves P to side A, so its image leaves C to
side A. If not, x is on side A, because the edge xq does not cross P, and by (1) x is on side A of C. In both cases ℓ(q)
is on side A of C or on C. If it is on C, it is on R, as ℓ(q) is not in K. ∎

**Lemma 3 (different, not adjacent).** *Let P be a K-path from u to v with d edges. For each side of P count the
vertices of K on this side, and add 1 if there is an admitted ring vertex on this side, or 2 if there are on this side
two admitted ring vertices with a common neighbour in K.*

- *(a) Let 3 ≤ d ≤ 5. A ring vertex is admitted if it has a common neighbour in K with u or with v. If both counts are
  at least 1, and at least 2 if d = 5, then ℓ(u) ≠ ℓ(v).*
- *(b) Let 2 ≤ d ≤ 4. A ring vertex is admitted if its image is known, by Lemma 1 (a) or by (a) here, to be different
  from both ℓ(u) and ℓ(v). If both counts are at least 1, and at least 2 if d = 4, then ℓ(u) and ℓ(v) are not two
  different vertices joined by an edge.*

*Proof.* (a) Suppose ℓ(u) = ℓ(v). Then R is one vertex and C has d edges. An admitted ring vertex has another image
than u or v, by Lemma 1 (a), so its image is not on R. By Lemma 2 everything counted lies strictly on the two sides of
C. The vertices counted on one side are different; for two ring vertices this follows from their common neighbour. So C
is short, against (∗). (b) Suppose ℓ(u) and ℓ(v) are different and joined by an edge, and take this edge as R. Then C
has d + 1 ≤ 5 edges and is short for the same reason. ∎

*Example.* In configuration 21 let u = 2 and v = 6. The path 2, 14, 15, 6 has d = 3 edges. The ring vertex 4 is on one
side. It has the common neighbour 14 with 2 and the common neighbour 15 with 6, so it is admitted for (a) and for (b).
The vertex 12 of K is on the other side. So ℓ(2) and ℓ(6) are different and not adjacent.

### 4. Words, and a smaller graph

A *word* gives each ring vertex a colour so that neighbours on the ring have different colours. It is written as a row
of r letters, for the ring vertices 1, 2, …, r. It *extends* if it is part of a 4-colouring of S₀. A 4-colouring f of H
*shows* the word that gives i the colour f(ℓ(i)); by Lemma 1 (b) this is a word. **S** is the set of the words that the
4-colourings of H show. Renaming the colours leads from words of S to words of S.

> **(S1)** No word of S extends.

*Proof.* Suppose f shows a word that extends, and let g be the 4-colouring of S₀. Colour H by f and K by g. An edge of T
at x ∈ K goes, by Lemma 1, to a neighbour in K or to ℓ(i) for a neighbour i of x in S₀, and f(ℓ(i)) = g(i) ≠ g(x). So T
has a 4-colouring. Contradiction. ∎

A *merge* is a set of disjoint *merged sets* of ring vertices, each with at least two members. A word is *constant* on
the merge if it has one colour on each merged set. (Two merged sets may have the same colour.)

**Lemma 4 (contraction).** *Let a merge be given such that*

- *(i) for any two ring vertices of one merged set Lemma 3 (b) applies to some K-path, so their images are not two
  different adjacent vertices;*
- *(ii) any two ring vertices of different merged sets have different images by Lemma 1 (a) or Lemma 3 (a);*
- *(iii) for each merged set β there is a set J of vertices of K that is connected in K and contains a neighbour of
  every ring vertex of β, and the sets J of different merged sets have no vertex in common.*

*Then:*

> **(S2)** S contains a word that is constant on the merge.

*Example.* For configuration 21 we merge {2, 4, 6, 8, 10}, the ring vertices seen by two neighbours around 12 other than
1, and take J = {12, 14, 15, 16, 17, 18}. The edges that are contracted can be these; 13 and all other edges at J are
deleted.

```
                                  12
              /         /         |         \         \
            14         15         16         17        18
             |          |          |          |         |
             2          4          6          8        10
```

*Proof.* For each merged set β let M consist of its set J and the images of its ring vertices. By (iii) and Lemma 1 the
edges of T with one end in J and the other in M connect M; choose among them a *tree* (a connected graph without
circuits) with exactly the vertices of M. By (ii) and (iii) the sets M of different merged sets are disjoint. In T
delete all vertices of K that are in no J, and all edges at vertices of the sets J that are not in the trees. Then
contract the trees, that is, shrink each of them until it is one vertex. The new graph T′ is planar. Its edges are the
edges of H.

*T′ has no loop.* A loop would come from an edge of H between two different vertices of one M, so between different
images of two ring vertices of β. This is excluded by (i).

T′ has fewer vertices than T, since the vertices of K are gone or shrunk away, and fewer edges. So it has a 4-colouring.
Give each vertex of H the colour of the vertex of T′ that it became part of. This is a 4-colouring of H, because every
edge of H is still there and its ends became different vertices. The word it shows is constant on the merge. ∎

### 5. Kempe steps

**Splits, arcs, patterns.** A *split* divides the colours into two pairs: ab ∣ cd, ac ∣ bd or ad ∣ bc. Take a word and a
split.

- A *change edge* is a ring edge whose ends have colours in different pairs. There is an even number 2k of them. If k ≥
  1, they cut the ring into 2k *arcs*; the *type* of an arc is its pair of colours. The types alternate.
- A *pattern* joins the change edges two by two by *chords* that do not cross: there are no chords ee′ and ff′ with the
  order e, f, e′, f′ on the ring. A chord *separates* two arcs if it has one on each side.
- Two arcs are in one *block* of the pattern if no chord separates them.
- To *swap* a set of arcs means to exchange, on every arc of the set, the two colours of its type.

*All arcs of a block have one type:* between two arcs of different types lies an odd number of change edges, because the
types alternate; so some chord has exactly one of its two ends there, and it separates the two arcs.

*Example.* Configuration 21, the word `bababadacac`, split ab ∣ cd. The arcs are 1 to 6, and then 7, 8, 9, 10, 11 each
alone. So there are six change edges, and five patterns; one of them is

```
    1 2 3 4 5 6 | 7 | 8 | 9 | 10 | 11 |            chords:  e1–e4,  e2–e3,  e5–e6
    b a b a b a | d | a | c | a  | c  |
                e1  e2  e3  e4   e5   e6           blocks:  {1…6, 10},  {7, 9},  {8},  {11}
```

e1 and e4 have 7, 8, 9 between them, so 10 stays with 1…6; e2 and e3 cut off 8; e5 and e6 cut off 11.

**Chains and classes.** Let f be a 4-colouring of H that shows the word. Take the graph formed by the vertices of H with
colours in one pair of the split and the edges of H between them. A *chain* is a connected component of it: a connected
piece that is not part of a larger one. If i and i+1 are in one arc, ℓ(i) and ℓ(i+1) are joined by an edge of H, so they
are in one chain. So the images of an arc lie in one chain. The arcs whose images lie in the same chain form a *class*.
All its arcs have one type. Ring vertices with the same image are in one class.

```
      Why two classes do not cross: i and i' are in one class, j and j' in another.

      S₀:  . - - -  j  - - - .         T:            l(j)
           |                 |
           i --- x --- x' -- i'         l(i) -- x ------ x' -- l(i')      P, inner vertices in K
           |                 |              \       l(j')     /
           . - - -  j' - - - .               `-- o --- o ----´           R, in the chain of i and i'

      P and R form a circuit C. The images of j and j' are on different sides of it. Their chain would have to
      cross C, and it cannot.
```

**Lemma 5 (consistency).** *Take a word of S and a split.*

> **(S3)** There is a pattern such that swapping any union of its blocks gives a word of S again.

(If k = 0, there are no change edges; we count the whole ring as one arc and one block, and its swap only renames
colours.)

*Proof.* Let f be a 4-colouring of H that shows the word.

*Step 1: classes do not cross.* Suppose there are ring vertices i, j, i′, j′ in this order around the ring, i and i′ in
a class with the chain D, j and j′ in a class with another chain E. Take a K-path P from i to i′ and a path R in D from
ℓ(i) to ℓ(i′), and C as in Lemma 2. The ring vertices j and j′ lie on different sides of P. Their images are in E, so
not on R. By Lemma 2 (2) they lie on different sides of C. But E is connected and does not meet C, since C consists of
vertices of K and of D. Contradiction.

*Step 2: the pattern.* Take the arcs of one type, called the first. For each class of them let A₁, …, A_n be its arcs in
ring order, and A_{n+1} = A₁. For i = 1, …, n join the change edge at the end of A_i with the change edge at the
beginning of A_{i+1}. Each change edge is the end or the beginning of exactly one arc of the first type, so it is joined
exactly once. The chord cuts off the *gap* G_i, the arcs strictly between A_i and A_{i+1} (all arcs but A₁ if n = 1).

```
      one class A₁, A₂, A₃ of the first type:      A₁ )--- G₁ ---( A₂ )--- G₂ ---( A₃ )--- G₃ ---( A₁
                                                      `---------´     `---------´     `---------´
                                                     each pair ) ( of ends of a gap is a chord
```

*The chords do not cross.* The gaps of one class have no arc in common. If 𝒜 and ℬ are two classes of the first type,
then by step 1 all arcs of ℬ lie in one gap of 𝒜, so all chords of ℬ have both ends there.

*No chord separates two arcs of one class.* Take the chord with the gap G_i of a class 𝒜. No arc of 𝒜 is in G_i. Another
class of the first type is in G_i as a whole or not at all, as was just said. Suppose a class of the second type has one
arc in G_i and one outside. Then n ≥ 2, and A_i and A_{i+1} separate the two arcs, against step 1. So **every block of
the pattern is a union of classes.**

*Step 3: the swap.* Let U be a union of blocks, so a union of classes. In the chains that belong to them exchange the
two colours of their type. The result f′ is a 4-colouring of H: an edge with both ends in one chain keeps different
colours; two adjacent vertices with colours in one pair are in one chain; and colours in different pairs stay so. A ring
vertex in U changes its colour. A ring vertex not in U is in another class, so its image is in another chain and keeps
its colour. So f′ shows the word with U swapped. ∎

> **How this is used.** To show that a word is not in S, name a split and give, for *every* pattern, a union of blocks
> after whose swap the word extends or is known not to be in S. For if the word were in S, one of these new words would
> be in S.

We write **p ~ q** if the arcs of the ring vertices p and q are in one block, and **p ≁ q** if not. **D(p)** is the
block that contains p.

For two arcs we call *stretch between them* the arcs that lie strictly between them on one of the two ways round the
ring; so there are two stretches. For ring vertices p and q we mean the arcs of p and q. (If they are in one arc, the
only stretch is the rest of the ring.)

**Lemma 6 (what lies between).** *Let a pattern be given.*

- *(a) The arcs between two joined change edges, on either side, are a union of blocks. If the two follow each other,
  the arc between them is a block.*
- *(b) Let p ~ q, and take a stretch between them. If exactly one arc lies there, it is a block.*
- *(c) If three arcs X, Y, Z lie there in this order and Y is not in the block of p, then Y is a block and X ∪ Z is a
  block.*
- *(d) Blocks do not cross: if p ~ p′ and q ~ q′, and the arcs of p, q, p′, q′ follow each other in this order round the
  ring, then all four are in one block.*

*Proof.* (a) A block lies on one side of each chord. If the two change edges follow each other, one side is a single
arc. For (b) and (c): no chord separates p from q, so each chord has both ends in the stretch or none. (b) There are two
change edges, and they are joined. Use (a). (c) There are four change edges e₁, e₂, e₃, e₄. If e₁e₂ and e₃e₄ were
joined, no chord would separate Y from p. The only other way without crossing is e₁e₄, e₂e₃. Then Y is cut off by e₂e₃;
X and Z are separated from Y by e₂e₃, from the rest by e₁e₄, and by no chord from each other. (d) If p ≁ q, some chord
separates p from q. It separates neither p from p′ nor q from q′, so p and p′ lie on one side of it and q and q′ on the
other. In the order p, q, p′, q′ it would need four ends, but it has two. ∎

The number of patterns grows fast (2, 5, 14, 42 for 4, 6, 8, 10 change edges). The next lemma says that k swaps are
enough if they are well chosen.

```
      Window: k+1 change edges in a row,         Fan: from one change edge e over 1, 3, 5, … arcs
      swap one arc between two of them

       |  A  |  B  |  C  |                         e |-- 1 --|
       e1    e2    e3    e4   (k = 3)              e |-------- 3 --------|
                                                   e |-------------- 5 --------------|    (k = 3)

      Tail family: arcs of one type A1, A2, A3, A4; swap  A2 A3 A4,  or  A3 A4,  or  A4,
      or the arc of the other type between A4 and A1.                                     (k = 4)
```

**Lemma 7 (families of swaps).** *Let a pattern with 2k change edges be given, k ≥ 2. In each of the following families
at least one of the k swaps is at a union of blocks.*

- ***Window:** k + 1 change edges that follow each other, and the k arcs between neighbours among them.*
- ***Fan:** one change edge e, and the k sets of all arcs from e on to the change edge that is 1, 3, 5, …, 2k − 1 steps
  further, always in the same direction.*
- ***Tail family:** the arcs A₁, …, A_k of one type in ring order; the swaps at A_{j+1} ∪ … ∪ A_k for j = 1, …, k − 1,
  and at the arc between A_k and A₁.*

*Proof.* *Window.* Only k − 1 change edges are not in the window, so not every one of its k + 1 edges is joined to one
outside. Among the chords with both ends in the window take one, ef, with the fewest change edges between e and f. If
there were one between them, its partner would be there too, because chords do not cross, and this chord would have
fewer. So e and f follow each other; use Lemma 6 (a).

*Fan.* The change edges between e and its partner are joined among themselves, so their number is even, and the partner
is an odd number of steps from e. Use Lemma 6 (a).

*Tail family.* If A₁ and A_k are in one block, the arc between them is a block by Lemma 6 (b). Otherwise let A_m, m < k,
be the last arc in the block of A₁. Suppose some A_i with i ≤ m and some A_j with j > m are in one block. By the choice
of m this is not the block of A₁, so 1 < i < m. But the order is A₁, A_i, A_m, A_j, against Lemma 6 (d). So no block has
arcs both among A₁, …, A_m and among A_{m+1}, …, A_k. As a block has no arcs of the other type either, A_{m+1} ∪ … ∪ A_k
is a union of blocks. ∎

*The same swap in another form.* Take a set U of arcs, and replace the arcs of one type in U by all other arcs of this
type. If U is a union of blocks, so is the new set, because the arcs of a block have one type; and its swap gives the
same word but for the names of the two colours of this type. So a family stays good if some of its sets are replaced in
this way, for one type or for both. In particular one can take the rest of the ring in place of a set of neighbouring
arcs.

*How the lists name a family.* "Fan from 4|5": e is the ring edge between 4 and 5, and the sets begin at 5 and go on
upwards; "fan from 5|4": they begin at 4 and go downwards. "Tail family from 6 to 2": A₁ is the arc that begins with the
ring vertex 6, and A_k the one that begins with 2, where an arc begins with its first vertex going upwards on the ring;
the arcs are taken in the direction in which the lines show them. (Only in entry 6 of the list of 48 do they go
downwards: A₁ = 9 10 1, and then 7, 5, 3.) A window needs no name, as its lines are neighbouring arcs. Where a set was
replaced as in the last remark, the line ends with "for" and the set of the family. For example, in entry 3 of the list
of 12 the word is bacacbcbc, with the split ab ∣ cd and the fan from 4|5. Its k = 4 sets are 5; 5 6 7; 5 6 7 8 9; and 5
6 7 8 9 1 2 3. The rest of the ring for the last one is 4 alone. So this line is

```
      4          bacbcbcbc  E bcdada  for 1 2 3 5 6 7 8 9
```

### 6. Hubs and walks

In this text a *hub* is a vertex h of K that sees no ring vertex. (The proposal on odd fans uses the word more widely:
its hub has three ring neighbours, and Lemma 8 does not speak about it.) The neighbours of h in cyclic order form a
circuit, the *rim*. A ring vertex v is *shared* by two consecutive rim vertices R, R′ if there is a region with the corners v, R,
R′. The vertices of K that are neither the hub nor on the rim lie *behind* the rim, on the side away from the hub; such
a vertex is behind a vertex of the rim if it is adjacent to it, and behind an edge of the rim if it is adjacent to both
ends. In configuration 21 nothing is behind the rim. The hub is 12, and 2 is shared by 13 and 14, 4 by 14 and 15, …, 10
by 17 and 18, 1 by 18 and 13.

**Lemma 8 (rim).** *Let two different ring vertices u and v each be shared by two consecutive rim vertices of a hub h of
degree at least 5. Then their images are different. If they do not follow each other on the ring, Lemma 3 (b) applies to
them.*

*Proof.* Let R₀, R₁, … be the rim in cyclic order, its length n the degree of h. Let u be shared by R_i and R_{i+1}, and
v by R_j and R_{j+1}, where j is reached from i by g steps, 1 ≤ g ≤ n/2 (else exchange u and v). Here g is not 0: the
edge R_iR_{i+1} is in two regions, one has the third corner h, and the other has only one third corner. The indices are
read round the rim.

- *g = 1.* Both see R_{i+1}, so their images are different by Lemma 1 (a). If they do not follow each other on the ring,
  there is another neighbour y of R_{i+1} between them, away from h; for otherwise u, v and R_{i+1} are the corners of a
  region, u and v are adjacent, and by (K1) they follow each other. Take the path u, R_{i+1}, v. On one side is h, on
  the other y. If y is a ring vertex, it is admitted, as it shares R_{i+1} with both.
- *g = 2.* Take the path u, R_{i+1}, R_{i+2}, v. On one side is h. On the other is y, the third corner of the region at
  the edge R_{i+1}R_{i+2} that does not contain h. R_{i+1} has degree at least 5, so y ≠ u, and likewise y ≠ v. If y is
  a ring vertex, it shares R_{i+1} with u and R_{i+2} with v, so it is admitted for Lemma 3 (a) and (b).
- *g ≥ 3.* Then n ≥ 6. Take the path u, R_{i+1}, h, R_{j+1}, v with 4 edges. On one side are the g − 1 ≥ 2 rim vertices
  R_{i+2}, …, R_j, on the other the n − g − 1 ≥ 2 rim vertices R_{j+2}, …, R_i. This is enough for Lemma 3 (a) and (b).
  ∎

**Walks.** Let labels n₁, …, n_m from {b, c, d} be given, m ≥ 0. A *walk* from α ∈ {b, c, d} along these labels is a row
x₀ = α, x₁, …, x_m of colours in {b, c, d} with x_j ≠ n_j and x_j ≠ x_{j−1}. Step j is *free* if x_{j−1} = n_j; then x_j
can be two colours. Otherwise x_j is the third colour besides n_j and x_{j−1}. A walk is *forced* if no step is free;
then it is the only walk from α. If it ends in β, we say that the walk from α *is forced to* β.

*Why they occur.* If the hub and the ring vertices shared by the rim have the colour a, then each rim vertex has to
avoid a, the colour of its remaining ring neighbour, its *label*, and the colour of the rim vertex before it.

**Lemma 9 (walks).** *(a) If the walk from α is not forced, there are walks from α ending in each of the two colours
other than n_m. (b) If the walks from two different colours α, β are both forced, then all labels are the third colour
γ; the ends are α, β in this order if m is even, and β, α if m is odd. In particular the set of the two ends is {α, β}.
(c) If m ≥ 1 and the start may be chosen from two colours, each of the two colours other than n_m is the end of a walk.*

*Proof.* Let F_j be the set of colours possible for x_j. If F_{j−1} has two members, then each of the two colours other
than n_j differs from one of them, so F_j consists of these two colours. This gives (c). It gives (a) too: a walk that
is not forced has a free step, so m ≥ 1, and F_j has two members from the first free step on. (b) Step 1 is not free, so
n₁ ≠ α, β and n₁ = γ. So the walks go to β and α, and we repeat the argument. ∎

*Example.* Along the labels b, b, d, c the walk from c is c, d, c, b, d: it is forced, and ends in d.

### 7. Configuration 21 in full

**The merge** is {2, 4, 6, 8, 10}, with J = {12, 14, 15, 16, 17, 18}. *(i) of Lemma 4* is Lemma 8, since these five are
shared by rim vertices and no two of them follow each other on the ring; there is only one merged set, so nothing to do
for (ii); (iii) is seen in the lists. So by (S2) S contains a word with one colour at 2, 4, 6, 8, 10.

**Names of the colours.** We call this colour a. The neighbours 1 and 11 of 2 and 10 follow each other on the ring, so
they have two other colours; call them b (at 1) and c (at 11). The labels at 3, 5, 7, 9 are b, c or d. These are 81
words.

**The rule.** Give 12 the colour a, 13 the colour c and 18 the colour d. This fits. For 14, 15, 16, 17 there remains a
walk from c along the labels at 3, 5, 7, 9 that does not end in d. *It exists unless the walk from c is forced to d*
(Lemma 9 (a)).

In the tables of rules "walk from 13, end not 18" means a walk that starts with the colour of 13 and does not end in
that of 18.

<!-- BEGIN MERGE 21 -->
| Merged | J |
|---|---|
| 2, 4, 6, 8, 10 | 12, 14, 15, 16, 17, 18 |
<!-- END MERGE 21 -->
<!-- BEGIN RULE 21 -->
Names: 2 = a, 1 = b, 11 = c. Row: 14, 15, 16, 17 with labels at 3, 5, 7, 9.

| If | Colours | Then |
|---|---|---|
| always | 12 = a; 13 = c; 18 = d | walk from 13, end not 18 |
<!-- END RULE 21 -->

**The words left over.** Which walks from c are forced to d in four steps? If the walk avoids b, it alternates between c
and d and is at c after four steps. So it passes b, at the time 1, 2 or 3, or at 1 and 3. This gives five walks, and the
labels are read off, for label n_j is the colour that is neither x_{j−1} nor x_j:

<!-- BEGIN LEFT 21 -->
| Walk from 13 | Labels at 3, 5, 7, 9 | Word |
|---|---|---|
| c, b, d, c, d | d, c, b, b | badacababac |
| c, d, b, c, d | b, c, d, b | babacadabac |
| c, d, c, b, d | b, b, d, c | bababadacac |
| c, b, d, b, d | d, c, c, c | badacacacac |
| c, b, c, b, d | d, d, d, c | badadadacac |
<!-- END LEFT 21 -->

**The first word with all patterns.** `bababadacac`, split ab ∣ cd, has the change edges e1 (between 6 and 7), e2 (7,
8), e3 (8, 9), e4 (9, 10), e5 (10, 11), e6 (11, 1). For each of the five patterns one swap of a block gives a word that
extends; the last column has the colours of 12, 13, …, 18.

<!-- BEGIN PATTERNS 21 -->
| Chords | Blocks | Swap | New word | Colours of 12, …, 18 |
|---|---|---|---|---|
| e1–e2, e3–e4, e5–e6 | {1…6, 8, 10}, {7}, {9}, {11} | 9 | bababadadac | acdcbcd |
| e1–e2, e3–e6, e4–e5 | {1…6, 8}, {7}, {9, 11}, {10} | 10 | bababadacbc | bdcdcda |
| e1–e4, e2–e3, e5–e6 | {1…6, 10}, {7, 9}, {8}, {11} | 11 | bababadacad | adcdbdc |
| e1–e6, e2–e3, e4–e5 | {1…6}, {7, 9, 11}, {8}, {10} | 10 | bababadacbc | bdcdcda |
| e1–e6, e2–e5, e3–e4 | {1…6}, {7, 11}, {8, 10}, {9} | 9 | bababadadac | acdcbcd |
<!-- END PATTERNS 21 -->

*The first row, checked by hand:* the chords e1–e2, e3–e4 and e5–e6 cut off 7, 9 and 11, each alone, and the other arcs
stay together. The block {9} is swapped, so 9 becomes d instead of c. Now 12 = a, and 13 = c sees 1 = b, 2 = a and 14 =
18 = d; 14 = d sees 3 = b and 13 = 15 = c; 15 = c sees 5 = b, 14 = d and 16 = b; 16 = b sees 7 = d and 15 = 17 = c; 17 =
c sees 9 = d, 16 = b and 18 = d; 18 = d sees 11 = c, 1 = b and 13 = 17 = c. The vertices 14 to 18 see a besides, at the
hub and at 2, 4, 6, 8, 10. All this fits. The other rows are read in the same way. So this word is not in S. The table
uses only the swaps at 9, 10 and 11. These are the three arcs between the four change edges e3, e4, e5, e6: a window. By
Lemma 7 this is no accident, and the table was not needed: it is enough to write down the three swaps.

**All five words.** In this list an entry has a word, a split, and the family of Lemma 7. Each line has the ring
vertices that are swapped, the new word, and after E the colours of 12, 13, …, 18 with which it extends. *The reader
checks* that the lines form a family as named, that each swap is right, and that the colours fit.

<!-- BEGIN LIST 21 -->
```
 1. bababadacac  split ab ∣ cd, window
      9         bababadadac  E acdcbcd
      10        bababadacbc  E bdcdcda
      11        bababadacad  E adcdbdc
 2. badacababac  split ab ∣ cd, window
      11        badacababad  E adbdcdc
      1 2       abdacababac  E adcbcdb
      3         bacacababac  E acdbdcd
 3. babacadabac  split ab ∣ cd, window
      7         babacacabac  E acdbdcd
      8 9 10    babacadbabc  E bdcdcda
      11        babacadabad  E adcbcdc
 4. badacacacac  split ab ∣ cd, window
      9         badacacadac  E acbdbcd
      10        badacacacbc  E cdbdbda
      11        badacacacad  E adbdbdc
      1 2       abdacacacac  E adcdbdb
      3         bacacacacac  E acdbdbd
 5. badadadacac  split ab ∣ cd, tail family from 3 to 11
      5 7 9 11  badacacadad  E adcbdbc
      7 9 11    badadacadad  E adbcdbc
      9 11      badadadadad  E adcbcbc
      11        badadadacad  E adbcbdc
      1 2       abdadadacac  E adcbcdb
```
<!-- END LIST 21 -->

So none of the five words is in S, by (S3). The other 76 extend and are not in S, by (S1). This contradicts (S2), and
proves Theorem 1. ∎

### 8. A seven with a triangle behind it: nine configurations

**Rows of units.** Let h be a hub, and let x₁, …, x_m be consecutive rim vertices that form a *row of units*: each unit
is a *six*, or a *pair* of neighbouring fives, and m counts the vertices, so a pair counts 2; and each x_j sees in K
only h and its two neighbours on the rim. We write 6 for a six and P for a pair, so 66P6 is a row with m = 5. If x_j and
x_{j+1} are in different units, let v_j be the ring vertex that they share. The two vertices of a pair share a ring
vertex too, but this one is their label. So each x_j sees exactly one ring vertex n_j, its *label*, besides the shared
ones at the ends of its unit: the middle one of the three that a six sees, or the one that the two fives of a pair
share. We write n_j also for its colour.

```
        six:   x_{j-1} --- x_j --- x_{j+1}            pair:   x_{j-1} --- x_j --- x_{j+1} --- x_{j+2}
                      \   / | \   /                                  \   /   \   /     \    /
                       v --n_j-- v'                                    v --- n_j ------- v'      (n_{j+1} = n_j)
```

The rest of K is the *front*. The theorems of sections 8, 10 and 11 have a fixed front and any row.

*Letters.* In sections 8, 10, 11 and 15 the same letters have the same place. In K: h is the hub, x₁, …, x_m the row, f
the rim vertex before x₁, g the rim vertex after x_m (in section 8 this is f again), k (section 10) and w (section 15)
other rim vertices, and y, z, with or without a number, vertices behind the rim. On the ring: o is shared by f and x₁,
v_j by x_j and x_{j+1}, t by x_m and g; p, u, q, s come after t; n_j is a label. A and B are merged sets; A, B, C, D, E,
G with a number are cases in a table. P is a pair of fives in the name of a row, and was a path in section 3.

**The configurations.** K is a hub h of degree m + 1 with the rim f, x₁, …, x_m, where x₁, …, x_m is a row of units, and
three more vertices y₁, y₂, y₃ behind the rim, adjacent to each other; y₁ and y₂ are adjacent to f. The ring is 1, 2, 3,
4, o, and then the ring vertices of the row from x₁ to x_m; or 1, 2, 3, 4, 5, o and then these. In the first case y₂ is
a five and o is the ring vertex 5 (*first kind*), in the second y₂ is a six and o = 6 (*second kind*).

<!-- BEGIN FIGURE 2 -->
```
x_m ---------------------- f ------------------------ x₁
   \                  /   / \   \                   /
     \            /     /     \     \             /
       \      /       /         \       \      /
         1 --------- y₁ -------- y₂ -------- o
          \         / \         / \         /
            \     /     \     /     \     /
              \ /         \ /         \ /
               2 --------- y₃ -------- 4
                   \       |       /
                       \   |   /
                           3
```
<!-- END FIGURE 2 -->

The picture is of the first kind: 4 and o = 5 are joined. In the second kind 5 stands between 4 and o = 6 and is joined
to 4, y₂ and o. Not drawn: the hub h, which is joined to f and to all of the row; the row between x₁ and x_m; its ring
vertices.

<!-- BEGIN FRONT 2 -->
| Vertex | Its neighbours in cyclic order |
|---|---|
| h | f, x_m, …, x₁ |
| f | h, x₁, o, y₂, y₁, 1, x_m |
| y₁ | f, y₂, y₃, 2, 1 |
| y₂ (first kind) | f, o, 4, y₃, y₁ |
| y₂ (second kind) | f, o, 5, 4, y₃, y₁ |
| y₃ | y₁, y₂, 4, 3, 2 |
| x_j | h, x_{j+1}, its ring vertices, x_{j−1} |
<!-- END FRONT 2 -->

(In the last line x₀ and x_{m+1} are f. x₁ sees o, and x_m sees 1.) Hence n₁ = o + 1, and n_m = r is the last ring
vertex. *(K1) to (K5) hold.* (K1) and (K2) are seen from the picture and the table: every region inside the ring has
three corners, and no edge is there twice. (K3): the triangles in K are those of h with an edge of the rim, f y₁ y₂, and
y₁ y₂ y₃, and all of them are regions; there are no others, as the rim has m + 1 ≥ 5 vertices and no two of them are
adjacent but neighbours. (K4): x_j has one run of ring vertices, so have y₁, y₂ and y₃; f has two runs with one member
each. (K5) follows. *m ≥ 4* is asked because the degree of h, m + 1, has to be at least 5.

**Theorem 2** says: *if m ≥ 4 is odd, or if m = 4 and the row contains a pair, K does not appear in T.*

*One member in full* is configuration 45: the first kind with the row 6P6. Its hub is 15, f is 11, y₁, y₂, y₃ are 12,
13, 17, the row is 14, 18, 19, 16, and o = 5. The rim is cut open between 18 and 19, which are joined; the ring vertex
8, the label of this pair, is drawn twice; and 15, not drawn, is joined to the five vertices of the lowest line.

<!-- BEGIN FIGURE 45 -->
```
                                     3
                                /    |    \
                            /        |        \
                       2 ----------- 17 ---------- 4
                        \ \         / \         / /
                        \   \      /   \      /   /
                         \    \   /     \   /    /
 8 ------ 9 ------ 10 --- 1 ---- 12 ---- 13 --- 5 ----- 6 ----- 7 ------ 8
  \      / \       /    /   \     \     /     /   \     |     /  \      /
   \    /    \    /   /       \    \   /    /      \    |    /    \    /
   \   /      \   /  /           \ \   / /           \  |  /       \   /
    \ /         \/ /               \\ //              \ | /         \ /
     19 -------- 16 ---------------- 11 --------------- 14 --------- 18
```
<!-- END FIGURE 45 -->

<!-- BEGIN LISTS 45 -->
```
Ring: 1 to 10
11: 13, 5, 14, 15, 16, 1, 12
12: 2, 17, 13, 11, 1
13: 5, 11, 12, 17, 4
14: 6, 7, 18, 15, 11, 5
15: 16, 11, 14, 18, 19
16: 10, 1, 11, 15, 19, 9
17: 12, 2, 3, 4, 13
18: 7, 8, 19, 15, 14
19: 16, 15, 18, 8, 9
```
<!-- END LISTS 45 -->

**The merge.** Let B be the set of ring vertices shared by neighbouring units. A = {1, o} ∪ B is one merged set, {2, 4}
the other. The sets J are:

<!-- BEGIN SETS 2 -->
| Merged | J |
|---|---|
| A | h, f, x₁, …, x_m |
| 2, 4 | y₃ |
<!-- END SETS 2 -->

The vertices of A are shared by rim vertices, and no two follow each other on the ring, so Lemma 8 gives (i) of Lemma 4
for A. The other pairs are in this table. "One side" and "other side" name vertices that count there in Lemma 3; v ∈ B
is shared by x_j and x_{j+1}.

<!-- BEGIN PATHS 2 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 2, 4 | not adjacent | 2, y₃, 4 | y₁ | 3 |
| 1, 2 | different | both see y₁ | | |
| o, 4 | different | both see y₂ | | |
| 1, 4 | different | 1, y₁, y₂, 4 | f | y₃ |
| o, 2 | different | o, y₂, y₁, 2 | f | y₃ |
| v, 2 | different | 2, y₁, f, h, x_j, v | y₂, y₃ | x_{j+1}, 1 |
| v, 4 | different | 4, y₂, f, h, x_{j+1}, v | y₁, y₃ | x_j, o |
<!-- END PATHS 2 -->

**The words.** By (S2) S contains a word with one colour, a, on A, and one colour on {2, 4}; as 2 is next to 1, this is
not a, and we call it b. The labels are b, c or d. The vertex 3 is a or, after renaming, c. If 3 = c we speak of a
*c-word*, if 3 = a of an *a-word*. In the second kind 5 is c or d, and for a-words we rename so that 5 = c. In all
tables below h = a, unless something else is said. Where h = a, the x_j form a walk: x_j differs from n_j and from
x_{j−1}, x₁ also differs from f, and x_m differs from f.

> **Rule.** A c-word extends if the walk from b along n₁, …, n_m is not forced to b: take h = a, f = b, y₃ = a, and for
> y₁, y₂ the colours c, d in the order for which y₂ ≠ 5 (in the first kind any order).

**8.1 c-words.** Let κ be a c-word for which the walk from b is forced and returns to b. If this walk avoids c, it
alternates between b and d; then all labels are c and m is even. This word (in the second kind: these two words, 5 = c
and 5 = d) is called W and settled first, in 8.2. Otherwise let i be the first time with x_i = c, and Q the ring vertex
with the label n_i. (In Part II the letter Q is used for the last label of another sort.) The labels before Q are c; Q
is b or d; x_{i−1} is the other one of b, d, call it β; and i < m, because the walk ends in b.

*How to read the tables.* For a word take the rows whose column "For" fits it. In this table they have one split. For
every pattern take the row whose condition "If" holds. The set in the column "Swap" is a union of blocks then. After the
swap the word extends with the colours given for h, y₃, y₂, y₁, f and the x_j described in the last column, or it is a
word of the kind named.

<!-- BEGIN CASES C -->
| Case | For | Split | If | Swap | h, y₃, y₂, y₁, f | The x_j |
|---|---|---|---|---|---|---|
| C1 | first kind, or 5 = d | ac ∣ bd | 2 ≁ Q | D(2) | a, a, c, b, d | walk from d, end not d |
| C2 | first kind, or 5 = d | ac ∣ bd | 2 ~ Q | D(o) | a, d, a, c, d | d and b in turn from f to x_{i−1}; x_i = β; walk on, end not d |
| C3 | 5 = c | ab ∣ cd | 3 ~ 5 | {4} | a, d, b, c, d | walk from d, end not d |
| C4 | 5 = c | ab ∣ cd | 3 ≁ 5 | D(3) | a c-word with 5 = d, after the exchange of the names c and d | |
<!-- END CASES C -->

*C1.* The ring vertices 4 and, in the second kind, 5 are b or d after the swap, whether or not they are in D(2), so the
colours fit. D(2) has the type bd, so 3 stays c, which fits with y₃ = a. The labels before Q are still c, and Q is
unchanged. So the new walk from d is the old one with b and d exchanged up to time i − 1, and there it is at the colour
of Q: step i is free. By Lemma 9 (a) some walk ends in a colour other than d.

*C2.* Let Z consist of the ring vertices from o to the one before Q. It has only the colours a and c, so it is one arc.
Between 2 and Q lie the arc {3}, the arc Y that consists of 4 (and 5), and Z. If 2 ~ 4, then {3} and Z are blocks by
Lemma 6 (b); if not, {3} ∪ Z is a block by Lemma 6 (c). In both cases D(o) consists of Z and perhaps 3. So 3 is a or c
after the swap, and both fit with y₃ = d. After the swap o and the vertices of B before Q are c, and the labels before Q
are a. So x_j with j < i sees a and c and is b or d; x_i sees c, Q and h = a, so it is β, and this is not x_{i−1},
because the alternation now starts with f = d and not with b. (If i = 1, there is no x_j before x_i, β is b, and x₁ = b
differs from f = d.) From β we go on along n_{i+1}, …, n_m. If the walk from β were forced to d, compare it with the old
walk, which goes from c to b, forced, along the same labels: by Lemma 9 (b) the ends {b, d} would be the starts {c, β},
which is false. So there is a walk that does not end in d.

*C3.* Between 3 and 5 lies only 4, so {4} is a block. If the walk from d were forced to d, then by Lemma 9 (b), applied
to the starts b and d, all labels would be c and m would be even. This is the word W, which was excluded.

*C4.* The block D(3) contains neither 5 nor any vertex coloured a or b. After the swap 3 = d and 5 = c. This word is
settled: by the rule, as a word W, or by C1 and C2.

**8.2 The words W.** These words need an even m. So for odd m there are none, and **this is the only place where "m odd"
is used.** There remains m = 4 with a pair in the row, and all labels are c. The rows are 6P6, P66, 66P and PP. For each
of them the swaps named in its lines are at single arcs that follow each other on the ring, and there are at least half
as many of them as change edges:

- 6P6: {n₁}, {o+2}, {n₂}, {o+4}, {n₄} in this order, 5 arcs; 8 change edges in the first kind, 10 in the second;
- P66: the arc of 2, the arc of o, {n₁}, {o+2}, 4 arcs; 8 change edges;
- PP: the same 4 arcs; 6 change edges;
- 66P: {r−1}, {r}, {1}, the arc of 2, 4 arcs; 8 change edges.

(o+2 is the ring vertex two places after o.) So for every pattern one of them is a block, by Lemma 7 (window).

<!-- BEGIN CASES W -->
| Row | Split | Swap | Result |
|---|---|---|---|
| 6P6 | ab ∣ cd | {n₁}, {n₂} or {n₄} | rule |
| 6P6 | ab ∣ cd | {o+2} | h = c, f = b, y as in the rule; x = d, a, b, d |
| 6P6 | ab ∣ cd | {o+4} | h = c, f = b, y as in the rule; x = d, b, a, d |
| P66 or PP | ad ∣ bc | the arc of 2 | rule |
| P66 or PP | ad ∣ bc | the arc of o | h = c, f = b, y₃, y₂, y₁ = a, c, d if 5 = d and d, a, c if not; x = a, d, b, d |
| P66 or PP | ad ∣ bc | {n₁} | rule |
| P66 or PP | ad ∣ bc | {o+2} | h = c, f = b, y as in the rule; x = d, a, b, d |
| 66P | ad ∣ bc | {r−1} | h = c, f = b, y as in the rule; x = d, b, a, d |
| 66P | ad ∣ bc | {r} | rule |
| 66P | ad ∣ bc | {1} | h = c, f = b, y₃, y₂, y₁ = d, c, a if 5 = d and a, d, c if not; x = d, b, d, a |
| 66P | ad ∣ bc | the arc of 2 | rule |
<!-- END CASES W -->

"If 5 = d" speaks of the ring vertex 5 of the second kind; in the first kind the other colours, after "and", are taken.
"y as in the rule" means y₃ = a and y₁, y₂ as there.

*Why the rule applies.* In the lines marked "rule" that change one label vertex the walk from b meets a free step. For
the row 6P6: with n₁ = d it goes to c, and the next label is c; with n₂ = n₃ = d it is at d at time 1; with n₄ = d it is
at d at time 3. For P66 and PP with n₁ = n₂ = b the first step is free. For 66P with n₃ = n₄ = b the walk is at b at
time 2. The arc of 2 under ad ∣ bc consists of 2, 3, 4 (and of 5, if 5 = c); swapping it is, after the exchange of the
names b and c, the same as changing all labels to b, and then the first step is free. So no c-word is in S.

**8.3 a-words.** Now 3 = a, and 5 = c in the second kind. In both splits ac ∣ bd and ad ∣ bc the vertices 2 and 4 have
the same type and {3} is the only arc between them. The words for which the following is true are the harder ones:

> (1) The walk from c along n₂, …, n_m is forced to n₁.

*Names in the first kind.* Here c and d play the same part, since no vertex 5 fixes c. If n₁ or n_m is d and neither is
c, we exchange the names c and d. So in the first kind either n₁ or n_m is c, or n₁ = n_m = b; and then (1) is false,
because a walk does not end in the colour of its last label.

*Which split.* A word can fit rows with different splits. **So first a split is chosen, by the first line of this table
that fits, and then only the rows named there are used.** Among them A0 is asked first.

<!-- BEGIN ORDER A -->
| For | (1) | Split | Rows |
|---|---|---|---|
| n₁ = c or n_m = c | any | ac ∣ bd | A0, A1 |
| n₁ = b | false | ad ∣ bc | A0, A2, A3, A4 |
| second kind, n₁ = d | false | ab ∣ cd | A5, A6 |
| second kind | true | ac ∣ bd | A0, B1, B2, B3, B4, B5 |
<!-- END ORDER A -->

<!-- BEGIN CASES A -->
| Case | For | Split | If | Swap | h, y₃, y₂, y₁, f | The x_j |
|---|---|---|---|---|---|---|
| A0 | all | ac ∣ bd or ad ∣ bc | 2 ~ 4 | {3} | a c-word | |
| A1 | n₁ = c or n_m = c | ac ∣ bd | 2 ≁ 4 | D(2) | a, c, d, b, c | walk from c, end not c |
| A2 | n₁ = b | ad ∣ bc | 2 ≁ 4 ~ n₁ | {o} | a, c, a, d, b | x₁ = c, walk on, end not b |
| A3 | n₁ = b | ad ∣ bc | 4 ≁ 2 ~ n₁ | {3, o} | a, c, a, d, b | x₁ = c, walk on, end not b |
| A4 | n₁ = b | ad ∣ bc | 2 ≁ 4, n₁ ≁ 2, n₁ ≁ 4 | D(n₁) | an a-word with n₁ = c | |
| A5 | second kind, n₁ = d | ab ∣ cd | 5 ~ n₁ | {o} | a, d, a, c, d | x₁ = c, walk on, end not d |
| A6 | second kind, n₁ = d | ab ∣ cd | 5 ≁ n₁ | D(5) | an a-word with n₁ = c, after the exchange of the names c and d | |
<!-- END CASES A -->

*A0.* {3} is a block by Lemma 6 (b). Under ad ∣ bc 3 becomes d, and we exchange the names c and d. No c-word is in S.
*A1.* After the swap 2 = d, and 1, 3, 4, 5, o have the colours they had; so the five colours fit. The labels c have
stayed c. If n₁ = c, the first step of the walk from c is free; if n_m = c, no walk ends in c. *A2.* Under ad ∣ bc the
only arc between 4 (or 5) and n₁ is {o}. *A3.* Between 2 and n₁ lie the arcs {3}, {4} (or {4, 5}) and {o}; as 2 ≁ 4, the
set {3, o} is a block by Lemma 6 (c). In A2 and A3 the vertex x₁ sees d, b and h = a. *A5.* The only arc between 5 and
n₁ is {o}. Here x₁ sees b, d and a. In A2, A3 and A5 the walk goes on from x₁ = c along n₂, …, n_m and must not end in
n₁. There is such a walk, because (1) is false.

*First kind.* By the choice of the names the first two lines of the table on the split take every a-word. So all are
settled, and with 8.1 no word that is constant on the merge is in S, against (S2).

*Second kind.* Let κ be an a-word that is not settled yet: the last line of that table. Then n₁ and n_m are b or d, and
(1) holds; moreover n_m ≠ n₁, because n₁ is the end of the walk. So {n₁, n_m} = {b, d}. Also:

> (2) The walk from c along n₁, …, n_m is not forced to c.

If it were, it would be at n_m at time 1 (the colour other than c and n₁). Then the walks along n₂, …, n_m from n_m and
from c would both be forced, with the ends c and n₁. By Lemma 9 (b) the two ends are the two starts, but n₁ ≠ n_m.

Take ac ∣ bd. By A0 we may assume 2 ≁ 4. All labels stand on the ring between 4 and 1, from n₁ to n_m.

<!-- BEGIN CASES B -->
| Case | If | Swap | h, y₃, y₂, y₁, f | The x_j |
|---|---|---|---|---|
| B1 | n_m ≁ 2, n_m ≁ 4, n_m ≁ n₁ | D(n_m) | an a-word with n₁ = n_m | |
| B2 | n_m ≁ 2, and n_m ~ 4 or n_m ~ n₁ | D(2) | a, c, d, b, c | walk from c, end not c |
| B3 | n_m ~ 2 ~ n₁ | {4} | a, c, b, d, c | walk from c, end not c |
| B4 | n_m ~ 2 ≁ n₁ and n₁ = d | {1} | a, c, d, a, b | the walk of (1) |
| B5 | n_m ~ 2 ≁ n₁ and n₁ = b | {1} ∪ D(2) | a, c, d, a, b | walk from b along n₁, …, n_{m−1}, end not d; x_m = d |
<!-- END CASES B -->

*B1.* The new word is an a-word with n₁ = n_m, so (1) fails for it and it is settled by A0 and A2 to A6. *B2.* No label
is in D(2): if n_m ~ 4, all labels up to n_m lie between 4 and n_m, and 2 does not, so by Lemma 6 (d) 2 is in one block
with none of them; if n_m ~ n₁, the same holds with n₁ in place of 4. So the labels are unchanged, and by (2) there is a
walk. *B3.* Between 2 and n₁ lie the arcs {3}, {4} and {5, o}, and 4 ≁ 2; so {4} is a block by Lemma 6 (c). The labels
are unchanged, and by (2) there is a walk. *B4, B5.* The only arc between n_m and 2 is {1}, so it is a block. After its
swap 1 = c. *B4.* Now n₁ = d, n_m = b. In (1) x_m = n₁ = d; it sees n_m = b, 1 = c and h = a. And x₁ = c differs from f
= b. *B5.* Now n₁ = b and n_m = d, and n_m becomes b, while n₁ is unchanged. The first step from b is free, so by Lemma
9 (a) a walk along n₁, …, n_{m−1} can end in a colour other than d. Then x_m = d sees b, c and a.

*There is no circle:* A6 and A4 lead to A1 or a c-word, B1 to A0 and A2 to A6, and c-words lead only to c-words with 5 =
d, which lead nowhere further. So no word that is constant on the merge is in S, against (S2). This proves Theorem 2. ∎

**The nine configurations.** "K" gives the vertices h; f; y₁, y₂, y₃; x₁, …, x_m, and "Ring" the ring vertices that play
the parts of 1, 2, …, r. With these numbers the table of the front becomes the lists of neighbours, as was done for 45
above; so the reader can write down the others, and compare them with RSST's file. (The list printed for 45 goes round
in the opposite sense to the table of the front, and so do the lists of the others in RSST's file but for 70 and 92;
this only turns the picture over.)

<!-- BEGIN MEMBERS 2 -->
| Configuration | Kind | Row | K | Ring |
|---|---|---|---|---|
| 45 | first | 6P6 | 15; 11; 12, 13, 17; 14, 18, 19, 16 | 1 2 3 4 5 6 7 8 9 10 |
| 46 | first | P66 | 15; 11; 12, 13, 17; 14, 18, 19, 16 | 1 2 3 4 5 6 7 8 9 10 |
| 70 | second | 66P | 14; 12; 17, 16, 20; 15, 19, 18, 13 | 1 11 10 9 8 7 6 5 4 3 2 |
| 71 | second | P66 | 14; 12; 16, 17, 20; 13, 18, 19, 15 | 7 8 9 10 11 1 2 3 4 5 6 |
| 72 | second | 6P6 | 16; 12; 13, 14, 18; 15, 19, 20, 17 | 1 2 3 4 5 6 7 8 9 10 11 |
| 92 | first | 66P6 | 17; 13; 15, 14, 19; 18, 21, 22, 20, 16 | 5 4 3 2 1 12 11 10 9 8 7 6 |
| 93 | first | P666 | 17; 13; 14, 15, 19; 16, 20, 22, 21, 18 | 1 2 3 4 5 6 7 8 9 10 11 12 |
| 107 | second | 66P6 | 18; 14; 15, 16, 20; 17, 21, 23, 22, 19 | 1 2 3 4 5 6 7 8 9 10 11 12 13 |
| 108 | second | P666 | 18; 14; 15, 16, 20; 17, 21, 23, 22, 19 | 1 2 3 4 5 6 7 8 9 10 11 12 13 |
<!-- END MEMBERS 2 -->

This ends Part I. It proves Theorems 1 and 2, for ten configurations.

## Part II. Two more fronts: configurations 105 and 396

Part II uses Part I and the following fact.

### 9. The last label that is c or d

**Lemma 10 (parity).** *In a forced walk from b, x_j has the colour b exactly if the number of labels coloured c or d
among n₁, …, n_j is even.*

*Proof.* If n_j is c or d, then the colours of x_{j−1} and x_j are the two of b, c, d other than n_j, and one of them is
b. If n_j is b, neither is b. So the walk goes to b or leaves it exactly at the labels c, d, and it starts at b. ∎

**The number Q.** Let the walk from b be forced to c or to d. Then not all labels are b, for the first step would be
free. Let Q be the number of the last label coloured c or d (for a pair, whose two labels are one ring vertex, the
larger number), and write Q also for this ring vertex. (This is another Q than in 8.1, where it was the first label that
is not c.) In both theorems below the last ring vertices are *t, p, u, q, s*, in this order, after the ring vertices of
the row; t and u have the colour a, and p has the colour b when we use Q. The labels after Q are b.

- **(Q1)** *x_Q is the colour of {c, d} other than n_Q, and from there on the walk alternates between c and d.* For the
  end is not b, and along labels b the walk alternates between the other two colours.
- **(Q2)** *If vertices coloured c or d are swapped and Q is not, and the walk from b is forced after the swap too, then
  the new walk agrees with the old one from x_Q on.* For the swap does not change which labels are c or d, so by Lemma
  10 x_Q is not b again, hence the colour of {c, d} other than n_Q; and the labels after Q are b.
- **(Q3)** *Let I be the stretch from Q on to q, that is, the arcs strictly between them. For the split ab ∣ cd it is
  one arc.* It consists of the labels after Q (colour b), the shared ring vertices after Q (colour a), and t, p, u
  (colours a, b, a). So if q ~ Q, then I is a block, by Lemma 6 (b).

### 10. A five, a seven and a five on the rim: configuration 105

**The configurations.** K is a hub h of degree m + 3 with the rim f, x₁, …, x_m, g, k, where x₁, …, x_m is a row of
units, and two more vertices behind the rim, y and z. f and k are fives, g is a seven, y a six and z a five. The ring
is, in order, o, the ring vertices of the row, t, p, u, q, s; here o is shared by f and x₁, and t by x_m and g.

<!-- BEGIN FIGURE 3 -->
```
x_m -------------------- g ----------------- k ------------- f --------- x₁
   \                  / / \ \               /  \            / \         /
     \             /   /   \   \           /     \         /   \       /
      \         /     /     \     \       /        \     /       \   /
        \    /       /       \       \   /           \  /         \ /
          t ------- p ------- u ------- y ------------ z --------- o
                                \      /  \           /       /
                                 \    /     \       /     /
                                  \  /         \  /   /
                                    q ---------- s
```
<!-- END FIGURE 3 -->

Not drawn: the hub h, which is joined to all of the first line and to the row between x₁ and x_m; and the ring vertices
of the row.

<!-- BEGIN FRONT 3 -->
| Vertex | Its neighbours in cyclic order |
|---|---|
| h | f, k, g, x_m, …, x₁ |
| f | h, x₁, o, z, k |
| k | h, f, z, y, g |
| g | h, k, y, u, p, t, x_m |
| y | g, k, z, s, q, u |
| z | k, f, o, s, y |
| x_j | h, x_{j+1}, its ring vertices, x_{j−1} |
<!-- END FRONT 3 -->

(Here x₀ is f and x_{m+1} is g.) *(K1) to (K5) hold.* (K1) and (K2) are seen from the picture and the table. (K3): the
triangles in K are those of h with an edge of the rim, k f z, k z y and k y g, and all are regions. (K4): h and k see no
ring vertex, and each other vertex has one run: f {o}, g {u, p, t}, y {s, q, u}, z {o, s}. The rim has m + 3 ≥ 6
vertices.

<!-- BEGIN LISTS 105 -->
```
Ring: 1 to 11
12: 15, 16, 17, 18, 13, 14
13: 12, 18, 20, 1, 14
14: 2, 3, 15, 12, 13, 1
15: 3, 4, 5, 16, 12, 14
16: 5, 6, 7, 17, 12, 15
17: 7, 8, 9, 19, 18, 12, 16
18: 13, 12, 17, 19, 20
19: 9, 10, 11, 20, 18, 17
20: 11, 1, 13, 18, 19
```
<!-- END LISTS 105 -->

These are the lists of configuration 105, which has the row 666; the numbers are explained at the end of the section. As
for 45, the lists go round in the opposite sense to the table of the front.

**Theorem 3** says: *if m ≥ 3 is odd, K does not appear in T.*

**The merge** is one set B: the ring vertices shared by neighbouring units, with o, t and u.

<!-- BEGIN SETS 3 -->
| Merged | J |
|---|---|
| B | all of K |
<!-- END SETS 3 -->

All members of B but u are shared by rim vertices of h, so Lemma 8 is enough for them. k is a hub too, with the rim h,
f, z, y, g; u is shared by g and y, and o by f and z, so Lemma 8 settles u and o. The other pairs with u:

<!-- BEGIN PATHS 3 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| u, t | not adjacent | u, g, t | h | p |
| u, v, for v shared by x_{m−1} and x_m | not adjacent | u, g, x_m, v | h | t |
| u, v, for v shared by x_j and x_{j+1}, j ≤ m−2 | not adjacent | u, g, h, x_j, v | x_{j+1}, x_m | k, y |
<!-- END PATHS 3 -->

**The words.** B has the colour a. Then q, s and p are not a, and q ≠ s. Let e be the colour that is not a, q or s.

> **Rule.** Give h the colour a. Then y = e, z = q, k = s, g = q, f = e, and g needs p ≠ q. So the word extends if p ≠ q
> and the walk from e along n₁, …, n_m is not forced to q.

The words left over have one of three *states*. Rename the colours so that p, q, s are as in the table.

<!-- BEGIN STATES 3 -->
| State | p, q, s | e | Walk |
|---|---|---|---|
| I | b, c, d | b | from b, forced to c |
| II | b, b, c | d | any |
| III | b, c, b | d | from d, forced to c |
<!-- END STATES 3 -->

(They are p = e, p = q and p = s.) The table is read as those of section 8. "As before" means the colours of the old
walk of the state.

<!-- BEGIN CASES 3 -->
| Case | State | Split | If | Swap | h, y, z, k, g, f | The x_j |
|---|---|---|---|---|---|---|
| E1 | I | ab ∣ cd | q ≁ Q | D(q) | a, b, d, c, d, b | walk from f, end not g |
| E2 | I | ab ∣ cd | q ~ Q | I | a, a, b, c, d, d | from x_Q on as before; before x_Q a walk from f |
| E3 | II | ac ∣ bd | p ~ q | {u} | a, a, b, c, d, d or a, a, d, b, d, c | walk from f, end not g |
| E4 | II | ac ∣ bd | p ≁ q | D(p) | state I | |
| E5 | III | ad ∣ bc | p ~ q | {u} | a, a, c, b, c, d or a, a, c, d, c, b | walk from f, end not g |
| E6 | III | ad ∣ bc | p ≁ q | D(p) | state II | |
<!-- END CASES 3 -->

*E1.* q and s are neighbours of type cd, so in one arc. After the swap q = d and s = c, while p and B are kept; e is b
again. If the new walk from b is not forced, it can end in a colour other than d. If it is forced, by (Q2) it ends as
the old one, in c ≠ d.

*E2.* By (Q3) I is a block. After its swap y sees b, c, d; g sees b, a, b besides h, k and y. The vertices x₁, …,
x_{Q−1} see no vertex of I. x_Q sees n_Q and h; the shared vertex after it (t if Q = m), which is in I and has the
colour b now; and, if it is a six, the shared vertex before it, coloured a (the second five of a pair does not see one).
So it is the colour of {c, d} other than n_Q, as before. After Q the x_j see a label a and shared vertices coloured b,
so they alternate between c and d as before, and end in c ≠ g. Before x_Q we need a walk from f = d along n₁, …, n_{Q−1}
that does not end in the colour of x_Q. The old walk from b along the same labels is forced. If the walk from d is not
forced, it can end in two colours, one of them good. If it is forced, or if Q = 1, then by Lemma 9 (b) these labels are
all c, and the walk from d ends in d if Q − 1 is even and in b if it is odd. Only the end d with x_Q = d is bad. Then
the old walk is at d after Q steps, Q is odd, and it alternates between d and c afterwards. As m is odd, m − Q is even,
and it ends in d (**here m odd is used**). But it ends in c, a contradiction.

*E3.* The only arc between p and q is {u}, so it is a block. After its swap y sees c, b, c, and there are two choices
for f. By Lemma 9 (c) there is a walk from one of them that ends in a colour other than g. *E4.* After the swap p = d,
while q, s and B are kept: state I, with d for e. The word extends by the rule or is of state I. *E5.* As E3; after the
swap u = d. *E6.* After the swap p = c. The vertex s is in the arc of its neighbour q, so it is kept. This is state II.

*There is no circle:* III leads to II by E6, II to I by E4, and words of state I are settled by E1 and E2 at once.

So no word that is constant on the merge is in S, against (S2). This proves Theorem 3. ∎

<!-- BEGIN MEMBERS 3 -->
| Configuration | Row | h; f; x₁, …, x_m; g; k; y; z | Ring from o on |
|---|---|---|---|
| 105 | 666 | 12; 13; 14, 15, 16; 17; 18; 19; 20 | 1 2 3 4 5 6 7 8 9 10 11 |
<!-- END MEMBERS 3 -->

### 11. A five and an eight side by side on the rim: configuration 396

**The configurations.** K is a hub h of degree m + 2 with the rim f, x₁, …, x_m, g, where x₁, …, x_m is a row of units,
and two more vertices behind the rim, y and z. f is a five, g an eight, y and z are fives. The ring is as in section 10;
again o is shared by f and x₁, and t by x_m and g.

<!-- BEGIN FIGURE 4 -->
```
x_m ------------------------- g ------------------------- f ------------ x₁
   \                      / / | \ \                      /  \           /
     \                /   /   |   \   \                /     \        /
      \           /     /     |     \      \          /        \     /
        \     /       /       |       \        \    /           \  /
          t ------- p ------- u ------- y -------- z ------------ o
                               \       /  \       /          /
                                \     /    \    /       /
                                  \ /       \  /   /
                                   q -------- s
```
<!-- END FIGURE 4 -->

Not drawn, as before: h, joined to all of the first line and to the whole row, and the ring vertices of the row.

<!-- BEGIN FRONT 4 -->
| Vertex | Its neighbours in cyclic order |
|---|---|
| h | f, g, x_m, …, x₁ |
| f | h, x₁, o, z, g |
| g | h, f, z, y, u, p, t, x_m |
| z | g, f, o, s, y |
| y | g, z, s, q, u |
| x_j | h, x_{j+1}, its ring vertices, x_{j−1} |
<!-- END FRONT 4 -->

*(K1) to (K5) hold.* (K1) and (K2) are seen from the picture and the table. (K3): the triangles in K are those of h with
an edge of the rim, g f z and g z y, and all are regions. (K4): h sees no ring vertex, and each other vertex has one
run: f {o}, g {u, p, t}, z {o, s}, y {s, q, u}. The rim has m + 2 ≥ 6 vertices.

<!-- BEGIN LISTS 396 -->
```
Ring: 1 to 13
14: 17, 18, 19, 20, 15, 16
15: 14, 20, 21, 1, 16
16: 2, 3, 17, 14, 15, 1
17: 3, 4, 5, 18, 14, 16
18: 5, 6, 7, 19, 14, 17
19: 7, 8, 9, 20, 14, 18
20: 9, 10, 11, 22, 21, 15, 14, 19
21: 1, 15, 20, 22, 13
22: 20, 11, 12, 13, 21
```
<!-- END LISTS 396 -->

These are the lists of configuration 396, which has the row 6666. Again they go round in the opposite sense to the
table.

**Theorem 4** says: *if m ≥ 4 is even, K does not appear in T.*

**The merge** is one set B: the ring vertices shared by neighbouring units, with o, t and u. Again Lemma 8 is enough but
for u:

<!-- BEGIN SETS 4 -->
| Merged | J |
|---|---|
| B | all of K |
<!-- END SETS 4 -->
<!-- BEGIN PATHS 4 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| u, t | not adjacent | u, g, t | h | p |
| u, o | not adjacent | u, g, f, o | h | z |
| u, v, for v shared by x_{m−1} and x_m | not adjacent | u, g, x_m, v | h | t |
| u, v, for v shared by x_j and x_{j+1}, j ≤ m−2 | not adjacent | u, g, h, x_j, v | x_{j+1}, x_m | f, z |
<!-- END PATHS 4 -->

**The words.** B has the colour a; q, s and p are not a, and q ≠ s; e is the colour that is not a, q or s.

> **Rule.** Give h the colour a. Then y = e, z = q, g = s, f = e, and g needs p ≠ s. So the word extends if p ≠ s and
> the walk from e along n₁, …, n_m is not forced to s.

<!-- BEGIN STATES 4 -->
| State | p, q, s | e | Walk |
|---|---|---|---|
| I | b, c, d | b | from b, forced to d |
| II | b, b, c | d | from d, forced to c |
| III | b, c, b | d | that from b is not forced to c |
| IV | b, c, b | d | from b, forced to c |
<!-- END STATES 4 -->

(In state III nothing is said about the walk from e = d.)

<!-- BEGIN CASES 4 -->
| Case | State | Split | If | Swap | h, y, z, g, f | The x_j |
|---|---|---|---|---|---|---|
| G1 | I | ab ∣ cd | q ≁ Q | D(q) | a, b, d, c, b | walk from f, end not g |
| G2 | I | ab ∣ cd | q ~ Q | I | a, a, b, c, d | from x_Q on as before; before x_Q a walk from f |
| G3 | II | ac ∣ bd | p ~ q | {u} | a, a, b, d, c | walk from f, end not g |
| G4 | II | ac ∣ bd | p ≁ q | D(p) | state I | |
| G5 | III | ad ∣ bc | p ~ q | {u} | a, a, d, c, b | walk from f, end not g |
| G6 | III | ad ∣ bc | p ≁ q | D(p) | state II | |
| G7 | IV | ab ∣ cd | q ≁ Q | D(q) | state III, after the exchange of the names c and d | |
| G8 | IV | ab ∣ cd | q ~ Q | I | a, a, c, d, b | all as before |
<!-- END CASES 4 -->

*G1.* As E1: after the swap q = d, s = c, and the new walk, if it is forced, ends in d ≠ c. *G2.* As E2; y sees b, c, d
again. Now the bad case is this: x_Q = d after an odd number Q of steps. As m is even, m − Q is odd, and the old walk
ends in c (**here m even is used**). But it ends in d. *G3.* {u} is the only arc between p and q. After the swap y sees
c, b, c. If the walk from c were forced to d, then with the forced walk from d and Lemma 9 (b) the labels would all be
b, and, m being even, the walk from d would end in d; but it ends in c. *G4.* After the swap p = d: a word that extends
by the rule, or of state I. *G5.* After the swap u = d, and y sees d, c, b. There is a walk, because that from b is not
forced to c. *G6.* After the swap p = c, and s, in the arc of its neighbour q, is kept: p = q. The word extends by the
rule or is of state II.

*G7.* After the swap q = d, and p = s = b are kept. If the new walk from b is forced, then by (Q2) it agrees with the
old one from x_Q on and ends in c. Exchange the names c and d, so that q = c again: the walk from b is not forced to c.
This is state III. There is no circle: if the new word does not extend at once, IV leads to III by G7, III to II by G6
and II to I by G4, and words of state I are settled by G1 and G2. *G8.* By (Q3) I is a block. After its swap y sees b,
c. As in E2 all x_j can keep the colours of the old walk from b, which ends in c ≠ d.

So no word that is constant on the merge is in S, against (S2). This proves Theorem 4. ∎

<!-- BEGIN MEMBERS 4 -->
| Configuration | Row | h; f; x₁, …, x_m; g; y; z | Ring from o on |
|---|---|---|---|
| 396 | 6666 | 14; 15; 16, 17, 18, 19; 20; 22; 21 | 1 2 3 4 5 6 7 8 9 10 11 12 13 |
<!-- END MEMBERS 4 -->

## Part III. Nine configurations with a rule and a list

### 12. How these sections are read

Each configuration is treated as 21 in section 7, in five boxes:

1. *the lists* of neighbours of the vertices of K, and the ring size r. The ring vertices are the numbers up to r. That
   (K1) to (K5) hold is seen from the lists;
2. *the merge,* with a set J for each merged set (Lemma 4 (iii));
3. *the paths* for (i) and (ii) of Lemma 4. "Not adjacent" means Lemma 3 (b), "different" Lemma 1 (a) or Lemma 3 (a).
   The vertices named under "One side" and "Other side" are those that are counted. Pairs of which both members are
   shared by rim vertices of the hub are not in the table: Lemma 8 settles them. (24 and 27 have no hub);
4. *the rule:* how the colours are named, and colourings of K for all words that are constant on the merge but a few. If
   a name is left open, the rule holds for each choice. Take the first row whose condition holds. "Done": all of K is
   coloured. "Then 13, 12": colour these vertices in this order, each with any colour that is left. *The reader checks*
   that one is left: the neighbours that have a colour when a vertex gets its turn show at most three colours. For
   example, in the first row for 24 the vertex 13 sees a at 7, 1, b at 9 and the colour of 8; then 12 sees a at 7, 11, b
   at 6, 9 and the colour of 13. "Walk from x, end not y": the walk along the row that is named, with the labels at the
   ring vertices named; if there is no such walk, the word is left over. "List": the word is left over;
5. *the list* for the words left over. An entry has a word, a split, and a family of Lemma 7. How the family is named,
   and what "for" means at the end of a line, is said after Lemma 7. Each line has the ring vertices that are swapped,
   the new word, and a reason why it is not in S: E with colours of the vertices r+1, r+2, … of K, or an earlier entry,
   up to the names of the colours. An entry marked *helper* is not left over by the rule; later entries refer to it.

So no entry of the list is in S. The words that are constant on the merge extend or are entries. This contradicts (S2),
and the configuration does not appear in T.

### 13. Two wheels and two relatives: configurations 12, 38 and 82

**Configuration 12.** The hub 10 is a five; around it lie a five, 11, and four sixes. So it is like
configuration 21, but the rim has four sixes and not five, and the hub is a five and not a six.

<!-- BEGIN LISTS 12 -->
```
Ring: 1 to 9
10: 12, 13, 14, 15, 11
11: 2, 12, 10, 15, 1
12: 2, 3, 4, 13, 10, 11
13: 4, 5, 6, 14, 10, 12
14: 6, 7, 8, 15, 10, 13
15: 11, 10, 14, 8, 9, 1
```
<!-- END LISTS 12 -->

<!-- BEGIN MERGE 12 -->
| Merged | J |
|---|---|
| 2, 4, 6, 8 | 10, 11, 12, 13, 14, 15 |
<!-- END MERGE 12 -->

All pairs are settled by Lemma 8.

<!-- BEGIN RULE 12 -->
Names: 2 = a, 1 = b, 9 = c. Row: 12, 13, 14 with labels at 3, 5, 7.

| If | Colours | Then |
|---|---|---|
| always | 10 = a; 11 = c; 15 = d | walk from 11, end not 15 |
<!-- END RULE 12 -->

<!-- BEGIN LIST 12 -->
```
 1. badadabac  split ab ∣ cd, window
      9          badadabad  E adbcdc
      1 2        abdadabac  E adcbcb
      3          bacadabac  E acdbcd
 2. babababac  split ad ∣ bc, window
      7          bababacac  E acdcbd
      8          babababdc  E bdcdca
      1 9        cabababab  E abcdcd
      2          bdbababac  E bacdcd
 3. bacacbcbc  split ab ∣ cd, fan from 4|5 (helper)
      5          bacadbcbc  E bcdcad
      5 6 7      bacadadbc  E acdbcd
      5 6 7 8 9  bacadadad  E adbcbc
      4          bacbcbcbc  E bcdada  for 1 2 3 5 6 7 8 9
 4. babacbcbc  split ad ∣ bc, window (helper)
      2          bdbacbcbc  E bacdad
      3          bacacbcbc  entry 3
 5. babacacac  split ab ∣ cd, window
      9          babacacad  E adcbdc
      5 6 7 8 9  babadbdbd  entry 4  for 1 2 3 4
      5          babadacac  E acdcbd
```
<!-- END LIST 12 -->

**Configurations 82 and 38.** Again a hub with a rim: a seven, two fives, and three sixes for 82, two for 38. Behind
the edge between the seven and one of the fives there is one more five.

*Configuration 82.* The hub is 12, the rim 13, 14, 15, 16, 17, 18, the five behind it 19.

<!-- BEGIN LISTS 82 -->
```
Ring: 1 to 11
12: 15, 16, 17, 18, 13, 14
13: 12, 18, 19, 1, 14
14: 2, 15, 12, 13, 1
15: 2, 3, 4, 16, 12, 14
16: 4, 5, 6, 17, 12, 15
17: 6, 7, 8, 18, 12, 16
18: 8, 9, 10, 19, 13, 12, 17
19: 10, 11, 1, 13, 18
```
<!-- END LISTS 82 -->

The picture is cut open at 14, which is drawn twice. Not drawn: the hub, and the ring edge from 1 to 2.

<!-- BEGIN FIGURE 82 -->
```
                                                                 11
                                                              / /  \
                                                            /   /   \
                                                         /      /     \
  2 --- 3 --- 4 --- 5 --- 6 --- 7 --- 8 ----- 9 ----- 10 ----- 19 ----- 1
  \ \    \    /\    \    / \    |    /  \      \     /      /   \      / \
   \  \   \  /   \  \   /   \   |   /     \    \    /    /      \     /   \
   \    \ \  /    \  \ /      \ | /          \  \  /   /         \  /     \
    \     \\/       \\/        \|/             \\ / /            \ /       \
    14 ---- 15 ----- 16 ------- 17 ------------- 18 ------------- 13 ------ 14
```
<!-- END FIGURE 82 -->

<!-- BEGIN MERGE 82 -->
| Merged | J |
|---|---|
| 2, 4, 6, 8 | 12, 14, 15, 16, 17 |
| 9, 11 | 18, 19 |
<!-- END MERGE 82 -->

<!-- BEGIN PATHS 82 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 9, 11 | not adjacent | 9, 18, 19, 11 | 10 | 12 |
| 2, 9 | different | 2, 14, 12, 18, 9 | 15 | 13 |
| 2, 11 | different | 2, 14, 13, 19, 11 | 12 | 1 |
| 4, 9 | different | 4, 15, 12, 18, 9 | 16 | 13 |
| 4, 11 | different | 4, 15, 12, 13, 19, 11 | 16, 17 | 14, 1 |
| 6, 9 | different | 6, 17, 18, 9 | 7 | 12 |
| 6, 11 | different | 6, 17, 18, 19, 11 | 7 | 12 |
| 8, 9 | different | both see 18 | | |
| 8, 11 | different | 8, 18, 19, 11 | 9 | 12 |
<!-- END PATHS 82 -->

<!-- BEGIN RULE 82 -->
Names: 2 = a, 9 = b, 1 = c. Row: 15, 16, 17 with labels at 3, 5, 7.

| If | Colours | Then |
|---|---|---|
| 10 = d | 12 = a; 18 = c; 19 = a; 13, 14 = d, b or b, d | walk from 14, end not 18 |
| 10 = c | 12 = a; 18 = d; 19 = a; 13 = b; 14 = d | walk from 14, end not 18 |
| 10 = a | 12 = a; 18 = c; 19 = d; 13 = b; 14 = d | walk from 14, end not 18 |
<!-- END RULE 82 -->

<!-- BEGIN LIST 82 -->
```
 1. cacacababab  split ac ∣ bd, window
      9              cacacabadab  E cabdbdbd
      10             cacacababcb  E abdbdcda
      11             cacacababad  E adbdbdcb
 2. cacadababca  split ac ∣ bd, window (helper)
      8              cacadabcbca  E cdbdbdab
      9              cacadabadca  E cabdbdbd
      1 2 3 4 10 11  acacdababac  E acbdbcdb
 3. cacadababcb  split ab ∣ cd, tail family from 1 to 10
      3 5 10         cadacababdb  E adbcbdca
      5 10           cacacababdb  E adbdbdca
      10             cacadababdb  E abdbcdca
      11             cacadababca  entry 2
 4. cabadacabca  split ac ∣ bd, window (helper)
      6 7 8          cabadcacbca  E cdbdbdab
      9              cabadacadca  E cabdbdbd
      1 2 10 11      acbadacabac  E adbdbdcb
 5. cabadacabcb  split ab ∣ cd, tail family from 1 to 10
      5 7 10         cabacadabdb  E adbcdbca
      7 10           cabadadabdb  E adbdcbca
      10             cabadacabdb  E adbcbdca
      11             cabadacabca  entry 4
 6. cadadadabad  split ab ∣ cd, tail family from 11 to 7 (helper)
      3 5 7          cacacacabad  E cadbdbdb
      5 7            cadacacabad  E cadbdbdb
      7              cadadacabad  E adbcbdcb
      8 9 10         cadadadbabd  E abdcbcda
 7. cababababab  split ac ∣ bd, tail family from 11 to 9
      3 5 7 9        cadadadadab  E abdbcbcd
      5 7 9          cabadadadab  E dabcbcbd
      7 9            cababadadab  E abdcdbcd
      9              cabababadab  entry 6
      10             cababababcb  E abdcdcda
 8. cabadadabab  split ac ∣ bd, tail family from 11 to 9
      3 5 7 9        cadababadab  E abdbcdcd
      5 7 9          cabababadab  entry 6
      7 9            cabadabadab  E dabcbcbd
      9              cabadadadab  E dabcbcbd
      10             cabadadabcb  E abdcbcda
```
<!-- END LIST 82 -->

If 10 = d, the vertices 13 and 14 have the colours b and d in either order, so by Lemma 9 (c) there is always a walk as
wanted. The same holds for 38 below, if 8 = d, with 11 and 12.

*Configuration 38.* The hub is 10, the rim 11, 12, 13, 14, 15, the five behind it 16.

<!-- BEGIN LISTS 38 -->
```
Ring: 1 to 9
10: 13, 14, 15, 11, 12
11: 10, 15, 16, 1, 12
12: 2, 13, 10, 11, 1
13: 2, 3, 4, 14, 10, 12
14: 4, 5, 6, 15, 10, 13
15: 6, 7, 8, 16, 11, 10, 14
16: 8, 9, 1, 11, 15
```
<!-- END LISTS 38 -->

The picture is cut open at 12, which is drawn twice. Not drawn: the hub, and the ring edge from 1 to 2.

<!-- BEGIN FIGURE 38 -->
```
                                                            9
                                                         /  / \
                                                      /    /    \
                                                   /      /        \
  2 ----- 3 ----- 4 ---- 5 ---- 6 ----- 7 ----- 8 ------- 16 ------- 1
  \ \      \     /  \    \     /  \      \     /       /   \       /  \
   \   \    \   /    \   \    /     \    \    /     /      \      /    \
   \     \  \   /      \  \ /          \  \  /   /          \   /       \
    \       \\ /        \ \/             \\ / /             \  /         \
    12 ------ 13 -------- 14 ------------- 15 -------------- 11 --------- 12
```
<!-- END FIGURE 38 -->

<!-- BEGIN MERGE 38 -->
| Merged | J |
|---|---|
| 2, 4, 6 | 10, 12, 13, 14 |
| 7, 9 | 15, 16 |
<!-- END MERGE 38 -->

<!-- BEGIN PATHS 38 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 7, 9 | not adjacent | 7, 15, 16, 9 | 8 | 10 |
| 2, 7 | different | 2, 12, 10, 15, 7 | 13 | 11 |
| 2, 9 | different | 2, 12, 11, 16, 9 | 10 | 1 |
| 4, 7 | different | 4, 14, 15, 7 | 5 | 10 |
| 4, 9 | different | 4, 14, 15, 16, 9 | 5 | 10 |
| 6, 7 | different | both see 15 | | |
| 6, 9 | different | 6, 15, 16, 9 | 7 | 10 |
<!-- END PATHS 38 -->

<!-- BEGIN RULE 38 -->
Names: 2 = a, 7 = b, 1 = c. Row: 13, 14 with labels at 3, 5.

| If | Colours | Then |
|---|---|---|
| 8 = d | 10 = a; 15 = c; 16 = a; 11, 12 = d, b or b, d | walk from 12, end not 15 |
| 8 = c | 10 = a; 15 = d; 16 = a; 11 = b; 12 = d | walk from 12, end not 15 |
| 8 = a | 10 = a; 15 = c; 16 = d; 11 = b; 12 = d | walk from 12, end not 15 |
<!-- END RULE 38 -->

<!-- BEGIN LIST 38 -->
```
 1. cacacabcb  split ac ∣ bd, window
      7                cacacadcb  E cadbdbd
      8                cacacabab  E abdbdcd
 2. cacadcbcb  split ab ∣ cd, window (helper)
      9                cacadcbca  E cdbdbab
      1                dacadcbcb  E abcdbda
      2                cbcadcbcb  E cbadbad
      3                cadadcbcb  E abdcbda
 3. cacadabab  split ac ∣ bd, window
      8                cacadabcb  E abdbcda
      9                cacadabad  E adbdbcb
      1 2 3 4          acacdabab  entry 2
 4. cadabcbcd  split ac ∣ bd, window (helper)
      4                cadcbcbcd  E cbdbada
      5                cadadcbcd  E abdcbda
      6                cadababcd  E abdbcda
      7                cadabcdcd  E adbcdba
 5. cabababcb  split ac ∣ bd, fan from 7|8
      8                cabababab  E abdcdcd
      1 2 8 9          acbababad  E acbdcdb
      1 2 3 4 8 9      acdcbabad  entry 4
      1 2 3 4 5 6 8 9  acdcdcbad  E cbdabdc
```
<!-- END LIST 38 -->

### 14. Four small ones: configurations 24, 27, 48 and 350

*Configuration 24.* A seven, 9, with four fives in a path around it.

<!-- BEGIN LISTS 24 -->
```
Ring: 1 to 8
9: 2, 3, 10, 11, 12, 13, 1
10: 3, 4, 5, 11, 9
11: 10, 5, 6, 12, 9
12: 11, 6, 7, 13, 9
13: 12, 7, 8, 1, 9
```
<!-- END LISTS 24 -->

<!-- BEGIN FIGURE 24 -->
```
           4 ----------- 5 ----------- 6 ----------- 7 ----------- 8
         /   \         /   \         /   \         /   \         /   \
      /       \       /     \       /     \       /     \       /       \
    /           \   /         \   /         \   /         \   /           \
  3 ------------- 10 ---------- 11 ---------- 12 ---------- 13 ------------ 1
       \ \            \          \           /          /            / /
           \     \        \        \       /        /        /     /
                \       \      \    \     /    /      /       /
                    \           \  \  \ /  /  /           /
                         \             9             /
                              \        |        /
                                  \    |    /
                                       2
```
<!-- END FIGURE 24 -->

<!-- BEGIN MERGE 24 -->
| Merged | J |
|---|---|
| 1, 3, 7 | 9, 12 |
| 4, 6 | 10, 11 |
<!-- END MERGE 24 -->

<!-- BEGIN PATHS 24 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 1, 3 | not adjacent | 1, 9, 3 | 2 | 10 |
| 1, 7 | not adjacent | 1, 13, 7 | 9 | 8 |
| 3, 7 | not adjacent | 3, 9, 12, 7 | 10 | 13 |
| 4, 6 | not adjacent | 4, 10, 11, 6 | 5 | 9 |
| 1, 4 | different | 1, 9, 10, 4 | 2 | 11 |
| 1, 6 | different | 1, 9, 11, 6 | 10 | 12 |
| 3, 4 | different | both see 10 | | |
| 3, 6 | different | 3, 9, 11, 6 | 10 | 12 |
| 7, 4 | different | 7, 12, 9, 10, 4 | 13 | 11 |
| 7, 6 | different | both see 12 | | |
<!-- END PATHS 24 -->

<!-- BEGIN RULE 24 -->
Names: 1 = a, 4 = b, 5 = a or c.

| If | Colours | Then |
|---|---|---|
| 5 = c; 2 ≠ b | 9 = b; 10 = d; 11 = a | then 13, 12 |
| 5 = c; 8 ≠ b | 9 = c; 10 = d; 11 = a; 12 = d; 13 = b | done |
| 5 = a; 2 ≠ b | 9 = b | then 13, 12, 11, 10 |
| otherwise | | list |
<!-- END RULE 24 -->

<!-- BEGIN LIST 24 -->
```
 1. abababac  split ac ∣ bd, fan from 6|5
      6              ababadac  E dcbcb  for 1 2 3 4 5 7 8
      3 4 5          abcdcbac  E dbacb
      5              ababcbac  E cdadb
 2. acabacac  split ab ∣ cd, fan from 7|6 (helper)
      7              acabacbc  E bcdad  for 1 2 3 4 5 6 8
      2 3 4 5 6      adbabdac  E cdabd
      6              acabadac  E dcbcb
 3. abcbadad  split ac ∣ bd, tail family from 5 to 3 (helper)
      4              abcdadad  E dbcbc
      2 4 5 6 8      adcdcbab  E badcd  for 1 3 7
      2 4 5 6 7 8    adcdcbcb  E badad  for 1 3
      3              ababadad  E dcbcb
 4. abcbcbad  split ac ∣ bd, tail family from 4 to 2 (helper)
      3              ababcbad  E cdadb
      2 6 8          adcbcdab  E bdacd
      2 8            adcbcbab  E badcd
      2              adcbcbad  E bdadc
 5. abcbcdab  split ac ∣ bd, window (helper)
      8              abcbcdad  E dabcb
      2 3 4 5 6 7 8  adadabcd  E cbdab  for 1
      2              adcbcdab  E bdacd
      3              ababcdab  E cdabd
 6. abcbcbac  split ac ∣ bd, window (helper)
      2              adcbcbac  E badcd
      3              ababcbac  E cdadb
      4              abcdcbac  E dbacb
 7. abdbcdab  split ab ∣ cd, window (helper)
      3              abcbcdab  entry 5
      4              abdacdab  E cbabd
 8. abdbcbad  split ab ∣ cd, window (helper)
      3              abcbcbad  entry 4
      4              abdacbad  E cbadb
      5              abdbdbad  entry 6
 9. abdbcbab  split ac ∣ bd, window (helper)
      6              abdbcdab  entry 7
      7              abdbcbcb  E cadad
      8              abdbcbad  entry 8
10. ababcbab  split ad ∣ bc, window
      2              acabcbab  E bdacd
      3              abdbcbab  entry 9
      4 5 6          abacbcab  E cdabd
11. abababab  split ac ∣ bd, fan from 5|4
      5              ababcbab  entry 10  for 1 2 3 4 6 7 8
      5 6 7          ababcdcb  E cdabd  for 1 2 3 4 8
      2 3 4          adcdabab  entry 3
      4              abadabab  entry 2
```
<!-- END LIST 24 -->

*Configuration 27.* A seven, 10; around it 11, 12, 13, three fives, and the six 14; and one more five, 15, adjacent to
13 and 14 on the side away from 10.

<!-- BEGIN LISTS 27 -->
```
Ring: 1 to 9
10: 2, 3, 11, 12, 13, 14, 1
11: 3, 4, 5, 12, 10
12: 11, 5, 6, 13, 10
13: 12, 6, 15, 14, 10
14: 13, 15, 8, 9, 1, 10
15: 13, 6, 7, 8, 14
```
<!-- END LISTS 27 -->

<!-- BEGIN FIGURE 27 -->
```
                                                7
                                             /  |  \
                                          /     |     \
                                       /        |        \
         4 ----------- 5 ---------- 6 --------- 15 -------- 8 -------- 9
       /   \         /   \        /   \        /  \         /       /   \
      /     \       /     \      /      \     /      \     /    /         \
    /         \   /         \   /        \  /           \ /  /             \
  3 ----------- 11 ---------- 12 --------- 13 ----------- 14 -------------- 1
       \ \           \          \         /           /              / /
           \     \       \        \      /        /          /     /
                \       \     \    \     /     /      /       /
                    \           \ \  \  /  /  /           /
                         \             10            /
                              \        |        /
                                  \    |    /
                                       2
```
<!-- END FIGURE 27 -->

<!-- BEGIN MERGE 27 -->
| Merged | J |
|---|---|
| 1, 3, 5 | 10, 11 |
| 6, 8 | 15 |
<!-- END MERGE 27 -->

<!-- BEGIN PATHS 27 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 1, 3 | not adjacent | 1, 10, 3 | 2 | 11 |
| 1, 5 | not adjacent | 1, 10, 11, 5 | 3 | 12 |
| 3, 5 | not adjacent | 3, 11, 5 | 4 | 10 |
| 6, 8 | not adjacent | 6, 15, 8 | 7 | 10 |
| 1, 6 | different | 1, 10, 12, 6 | 11 | 13 |
| 1, 8 | different | both see 14 | | |
| 3, 6 | different | 3, 10, 12, 6 | 11 | 13 |
| 3, 8 | different | 3, 10, 14, 8 | 11 | 1 |
| 5, 6 | different | both see 12 | | |
| 5, 8 | different | 5, 11, 10, 14, 8 | 12 | 1 |
<!-- END PATHS 27 -->

<!-- BEGIN RULE 27 -->
Names: 1 = a, 6 = b, 9 = c.

| If | Colours | Then |
|---|---|---|
| 2 ≠ b; 7 = c; 4 ≠ c | 10 = b; 11 = c; 12 = d; 13 = c; 14 = d; 15 = a | done |
| 2 ≠ b; 7 ≠ c | 10 = b; 13 = a; 14 = d; 15 = c | then 11, 12 |
| 4 ≠ b; 7 ≠ c | 10 = c; 11 = b; 12 = d; 13 = a; 14 = d; 15 = c | done |
| otherwise | | list |
<!-- END RULE 27 -->

<!-- BEGIN LIST 27 -->
```
 1. acacabcbc  split ab ∣ cd, tail family from 9 to 7
      8      acacabcac  E dbcabd
      2 4 7  adadabdbc  E bcdadc
      4 7    acadabdbc  E bcdadc
      7      acacabdbc  E bdcadc
 2. abacabcbc  split ab ∣ cd, window
      7      abacabdbc  E cbdadc
      8      abacabcac  E cbdabd
      9      abacabcbd  E dbcacd
 3. abadabcbc  split ab ∣ cd, window
      7      abadabdbc  E cbdadc
      8      abadabcac  E cbdabd
      9      abadabcbd  E dbcacd
 4. adacabcbc  split ab ∣ cd, tail family from 9 to 7
      8      adacabcac  E cbdabd
      2 4 7  acadabdbc  E bcdadc
      4 7    adadabdbc  E bcdadc
      7      adacabdbc  E bdcadc
 5. abababadc  split ac ∣ bd, tail family from 6 to 4 (helper)
      5      ababcbadc  E cdadbc
      2 4 8  adadababc  E bcdadc
      2 4    adadabadc  E cbdabc
      4      abadabadc  E cbdabc
 6. abababcac  split ad ∣ bc, tail family from 6 to 4 (helper)
      5      ababdbcac  E dcacbd
      2 4 9  acacabcab  E bdcacd
      2 4    acacabcac  E dbcabd
      4      abacabcac  E cbdabd
 7. ababcbdbc  split ad ∣ bc, window (helper)
      2      acabcbdbc  E bdacda
      3      abdbcbdbc  E cadadc
      4 5 6  abacbcdbc  E cdabda
 8. adababadc  split ac ∣ bd, tail family from 6 to 4 (helper)
      5      adabcbadc  E cdadbc
      2 4 8  abadababc  E cbdadc
      2 4    abadabadc  E cbdabc
      4      adadabadc  E cbdabc
 9. abababdbc  split ac ∣ bd, window
      4      abadabdbc  E cbdadc
      5      ababcbdbc  entry 7
      6 7 8  ababadbdc  E cdbabc
10. abababcbc  split ab ∣ cd, window
      7      abababdbc  entry 9
      8      abababcac  entry 6
11. ababababc  split ac ∣ bd, tail family from 8 to 6
      7      abababcbc  entry 10
      2 4 6  adadadabc  entry 5
      4 6    abadadabc  entry 8
      6      ababadabc  E cdbadc
```
<!-- END LIST 27 -->

*Configuration 48.* The hub 11 is a five, with the rim 12, 13, 14, 15, 16; 17 is a five behind the edge from 15 to 16.

<!-- BEGIN LISTS 48 -->
```
Ring: 1 to 10
11: 13, 14, 15, 16, 12
12: 2, 13, 11, 16, 1
13: 2, 3, 4, 14, 11, 12
14: 4, 5, 6, 15, 11, 13
15: 6, 7, 8, 17, 16, 11, 14
16: 12, 11, 15, 17, 10, 1
17: 15, 8, 9, 10, 16
```
<!-- END LISTS 48 -->

The picture is cut open at 12, which is drawn twice. Not drawn: the hub, and the ring edge from 1 to 2.

<!-- BEGIN FIGURE 48 -->
```
                                                          9
                                                        / | \
                                                      /   |   \
                                                    /     |     \
  2 ----- 3 ----- 4 ----- 5 ----- 6 ----- 7 ----- 8 ----- 17 ---- 10 ---- 1
  \  \     \     /  \     \     /    \     \     /     /   \     /     /  \
   \    \   \   /      \   \   /        \   \   /   /       \   /   /      \
    \       \ \ /         \ \ /           \ \ / /             \ / /         \
    12 ------- 13 --------- 14 ------------- 15 -------------- 16 --------- 12
```
<!-- END FIGURE 48 -->

<!-- BEGIN MERGE 48 -->
| Merged | J |
|---|---|
| 2, 4, 6, 8, 10 | 11, 13, 15, 16 |
<!-- END MERGE 48 -->

<!-- BEGIN PATHS 48 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 2, 8 | not adjacent | 2, 12, 11, 15, 8 | 13, 14 | 16, 17 |
| 2, 10 | not adjacent | 2, 12, 16, 10 | 11 | 1 |
| 4, 8 | not adjacent | 4, 14, 15, 8 | 6 | 11 |
| 4, 10 | not adjacent | 4, 14, 11, 16, 10 | 15, 17 | 12, 13 |
| 6, 8 | not adjacent | 6, 15, 8 | 7 | 11 |
| 6, 10 | not adjacent | 6, 15, 16, 10 | 17 | 11 |
| 8, 10 | not adjacent | 8, 17, 10 | 9 | 11 |
<!-- END PATHS 48 -->

<!-- BEGIN RULE 48 -->
Names: 2 = a, 1 = b, the first of 7, 9 that is not b is c. Row: 13, 14 with labels at 3, 5.

| If | Colours | Then |
|---|---|---|
| 7 = b; 9 = b | | list |
| 7 = b; 5 ≠ b | 11 = a; 17 = b; 14 = b | then 13, 12, 16, 15 |
| 7 = b; 3 ≠ b | 11 = a; 17 = b; 13 = b | then 14, 15, 16, 12 |
| 7 = b | | list |
| 9 = b | 11 = a; 15 = b | then 14, 13, 12, 16, 17 |
| 9 = c | 11 = a; 16 = c | then 12, 13, 14, 15, 17 |
| 3 = b; 5 = b | 11 = a; 12 = c; 13 = d; 14 = c; 15 = b; 16 = d; 17 = c | done |
| 3 = c; 5 = c | 11 = a; 12 = c; 13 = b; 14 = d; 15 = b; 16 = d; 17 = c | done |
| otherwise | 11 = a; 12 = d; 15 = d; 16 = c; 17 = b | walk from 12, end not 15 |
<!-- END RULE 48 -->

<!-- BEGIN LIST 48 -->
```
 1. babababaca  split ac ∣ bd, window
      7                   bababadaca  E adcdbcd
      8 9 10              babababcac  E bcdcdab
      2 3 4 5 6 7 8 9 10  bcdcdcdcac  E cdbabad  for 1
      2                   bcbababaca  E badcdcb
 2. babacababa  split ac ∣ bd, tail family from 1 to 9
      10                  babacababc  E bdcdcad
      3 7 9               badacadada  E acbdbdc
      7 9                 babacadada  E acdbcdb
      9                   babacabada  E adcbdcb
 3. bacabababa  split ad ∣ bc, tail family from 1 to 9
      10                  bacabababd  E bcdcdac
      3 5 7 9             babacacaca  E adcbdcb
      5 7 9               bacacacaca  E adbdbcd
      7 9                 bacabacaca  E adbcbcd
      9                   bacababaca  E adbcdcb
 4. bacadababa  split ad ∣ bc, tail family from 1 to 9
      10                  bacadababd  E bcdcdac
      3 7 9               babadacaca  E adcbdcb
      7 9                 bacadacaca  E adbcbcd
      9                   bacadabaca  E adbcdcb
 5. bababababa  split ad ∣ bc, tail family from 1 to 9
      10                  bababababd  E bcdcdac
      3 5 7 9             bacacacaca  E adbdbcd
      5 7 9               babacacaca  E adcbdcb
      7 9                 bababacaca  E adcdbcd
      9                   babababaca  entry 1
 6. babdbdcabc  split ad ∣ bc, tail family from 9 to 3 (helper)
      2                   bdbdbdcabc  E dcacbad
      2 3 4 6 8           bdcabacdbc  E acbcbda  for 3
      2 3 4 5 6 8         bdcacacdbc  E acbdbda  for 3 5
      2 3 4 5 6 7 8       bdcacabdbc  E acbdcda  for 3 5 7
 7. bacacababc  split ad ∣ bc, fan from 8|7 (helper)
      8                   bacacabdbc  E acbdcda  for 1 2 3 4 5 6 7 9 10
      3 4 5 6 7           babdbdcabc  entry 6
      5 6 7               bacabdcabc  E dcbcbad
      7                   bacacacabc  E cdbdbad
 8. bacacababa  split ac ∣ bd, window
      9                   bacacabada  E acbdcdb
      10                  bacacababc  entry 7
      2 3 4 5 6 7 8 9 10  bcacacdcdc  E cabdadb  for 1
```
<!-- END LIST 48 -->

*Configuration 350.* **The hub is the five 17,** with the rim 12, 16, 19, 20, 18. One rim vertex, 12, is an eight, and
behind it lie three fives in a row, 13, 14, 15. In the rule 12, 17 and the three fives 13, 14, 15 are coloured first.
Then 16, 19, 20, 18, the rest of the rim, form a walk that starts at 12 and has to come back to 12: 16 must differ from
12, and so must 18. Their labels are at 7, 7, 9, 11, because 16 and 19 both see 7 (they are a pair of fives), 20 sees 9
and 18 sees 11. The first row of the paths is used in the second: 4 is counted for the pair 2, 5.

<!-- BEGIN LISTS 350 -->
```
Ring: 1 to 11
12: 14, 15, 6, 16, 17, 18, 1, 13
13: 2, 3, 14, 12, 1
14: 3, 4, 15, 12, 13
15: 4, 5, 6, 12, 14
16: 7, 19, 17, 12, 6
17: 18, 12, 16, 19, 20
18: 11, 1, 12, 17, 20, 10
19: 7, 8, 20, 17, 16
20: 18, 17, 19, 8, 9, 10
```
<!-- END LISTS 350 -->

The picture is cut open between 19 and 20, which are joined; 8 is drawn twice, and the hub 17 is not drawn.

<!-- BEGIN FIGURE 350 -->
```
                                2 ----- 3 ----- 4 ----- 5
                               / \     / \     / \     / \
                              /   \   /   \   /   \   /   \
                             /     \ /     \ /     \ /     \
  8 ---- 9 ---- 10 -- 11 -- 1 ----- 13 ---- 14 ---- 15 ---- 6 ----- 7 ----- 8
   \     /    /  \    \    /   \     \      /     /      /  \      / \     /
    \    /   /     \  \   /       \    \    /   /    /       \    /   \    /
      \ /  /        \  \ /           \  \  /   /  /          \  /      \  /
       \/ /           \\/               \ \/ //               \/        \ /
        20 ----------- 18 ---------------- 12 --------------- 16 ------- 19
```
<!-- END FIGURE 350 -->

<!-- BEGIN MERGE 350 -->
| Merged | J |
|---|---|
| 1, 6, 8, 10 | 16, 17, 18, 19 |
| 2, 5 | 12, 13, 15 |
<!-- END MERGE 350 -->

<!-- BEGIN PATHS 350 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 2, 4 | different | 2, 13, 14, 4 | 3 | 12 |
| 2, 5 | not adjacent | 2, 13, 12, 15, 5 | 14, 4 | 16, 17 |
| 1, 2 | different | both see 13 | | |
| 1, 5 | different | 1, 12, 15, 5 | 13 | 16 |
| 6, 2 | different | 6, 12, 13, 2 | 16 | 14 |
| 6, 5 | different | both see 15 | | |
| 8, 2 | different | 8, 19, 16, 12, 13, 2 | 17, 18 | 14, 15 |
| 8, 5 | different | 8, 19, 16, 12, 15, 5 | 13, 14 | 6, 7 |
| 10, 2 | different | 10, 18, 12, 13, 2 | 1 | 14 |
| 10, 5 | different | 10, 18, 12, 15, 5 | 13 | 16 |
<!-- END PATHS 350 -->

<!-- BEGIN RULE 350 -->
Names: 1 = a, 2 = b, the first of 3, 4 that is not a is c. Row: 16, 19, 20, 18 with labels at 7, 7, 9, 11.

| If | Colours | Then |
|---|---|---|
| 3, 4 = a, c or c, a | 12 = c; 17 = a; 13 = d; 14 = b; 15 = d | walk from 12, end not 12 |
| 3, 4 = c, d | 12 = b; 17 = a; 13 = d; 14 = a; 15 = c | walk from 12, end not 12 |
<!-- END RULE 350 -->

<!-- BEGIN LIST 350 -->
```
 1. abcdbacadad  split ad ∣ bc, window
      4            abcabacadad  E cdbdbabdc
      5            abcdcacadad  E cdabbabdc
      6            abcdbdcadad  E cdbaadbbc
 2. abacbabadad  split ad ∣ bc, window
      3            abdcbabadad  E bcadcacdb
      4 5          ababcabadad  E bdcdcacdb
      6            abacbdbadad  E bcdaadccb
 3. abcdbadacac  split ac ∣ bd, window
      1 8 9 10 11  cbcdbadcaca  E dabcbcbad
      2            adcdbadacac  E dbacbabcd
      3            abadbadacac  E dcbcbabcd
 4. abcababadad  split ad ∣ bc, window
      1 8 9 10 11  dbcababdada  E badccdcab
      2 3          acbababadad  E bdcdcacdb
      4            abcdbabadad  E bdaccacdb
 5. abacbadadad  split ab ∣ cd, window
      4            abadbadadad  E dcbccabbc
      5 6          abacabdadad  E cdbdadbbc
      7            abacbacadad  E cdbdbabdc
      8            abacbadbdad  E cdbdbdbac
 6. abcabadabab  split ad ∣ bc, window
      11           abcabadabac  E cdbdbabcd
      1            dbcabadabab  E badccacbd
      2 3          acbabadabab  E bdcdcacbd
      4            abcdbadabab  E bdaccacbd
 7. abcabadadad  split ab ∣ cd, window
      3            abdabadadad  E dcbccabbc
      4 5 6        abcbabdadad  E cdadadbbc
      7            abcabacadad  E cdbdbabdc
      8            abcabadbdad  E cdbdbdbac
 8. abacbadabab  split ad ∣ bc, window
      3            abdcbadabab  E bcadcacbd
      4 5          ababcadabab  E bdcdcacbd
      6 7 8        abacbdadbab  E bcdacadbc
      9            abacbadacab  E cdbdbadcb
 9. abcdbacacac  split ad ∣ bc, window
      4            abcabacacac  E cdbddabbd
      5            abcdcacacac  E cdabdabbd
      6            abcdbdcacac  E bdacacddb
      7            abcdbabacac  E bdaccaddb
      8            abcdbacdcac  E bdacdcdab
10. abacbababab  split ad ∣ bc, window
      3            abdcbababab  E bcaddaccd
      4 5          ababcababab  E bdcddaccd
      6            abacbdbabab  E bcdacaddc
      7            abacbacabab  E cdbdbaddc
      8            abacbabdbab  E cdbddbdac
11. abcabababab  split ad ∣ bc, tail family from 2 to 11
      5 7 9 11     abcacacacac  E cdbddabbd
      7 9 11       abcabacacac  E cdbddabbd
      9 11         abcababacac  E cdbddabcd
      11           abcabababac  E cdbddabcd
      1            dbcabababab  E badcdaccd
12. abcdbadadad  split ac ∣ bd, tail family from 2 to 11
      4 5 7 9 11   abcbdababab  E bdacdaccd
      7 9 11       abcdbababab  E bdacdaccd
      9 11         abcdbadabab  E bdaccacbd
      11           abcdbadadab  E bdaccadbc
      1            cbcdbadadad  E dabccabbc
```
<!-- END LIST 350 -->



### 15. An eight with two fives behind it: configurations 383 and 344

**The configurations.** K is a hub h with the rim g, w, f, x₁, …, x_m; g is an eight, w and f are fives, x₁, …, x_m are
sixes. Behind the edge gw lies a five z; behind g, and adjacent to z, lies a five z₂. The ring is, in order, q, the
shared ring vertex of f and x₁, the ring vertices of the row, t, p, u, q₂, s; here t is shared by x_m and g.

<!-- BEGIN FIGURE 5 -->
```
x_m ------------------------- g ---------------- w --------- f ----------- x₁
   \                      / / | \ \              / \        /  \          /
     \                /   /   |   \  \           /   \      /   \        /
      \           /     /     |    \     \      /     \    /      \    /
        \     /       /       |      \      \   /       \  /       \  /
          t ------- p ------- u ------ z₂ ----- z ------- q -------- o
                                \     /  \      /      /
                                 \    /   \    /    /
                                  \  /      \ /  /
                                    q₂ ------ s
```
<!-- END FIGURE 5 -->

Not drawn, as before: h, joined to all of the first line and to the whole row, and the ring vertices of the row.

<!-- BEGIN FRONT 5 -->
| Vertex | Its neighbours in cyclic order |
|---|---|
| h | f, w, g, x_m, …, x₁ |
| g | h, w, z, z₂, u, p, t, x_m |
| w | h, f, q, z, g |
| f | h, x₁, o, q, w |
| z | g, w, q, s, z₂ |
| z₂ | g, z, s, q₂, u |
| x_j | h, x_{j+1}, its ring vertices, x_{j−1} |
<!-- END FRONT 5 -->

(o is the ring vertex shared by f and x₁.) *(K1) to (K5) hold:* (K1) and (K2) are seen from the picture and the table.
(K3): the triangles in K are those of h with an edge of the rim, g w z and g z z₂, and all are regions. (K4): h sees no
ring vertex, and each other vertex has one run: g {u, p, t}, w {q}, f {o, q}, z {q, s}, z₂ {s, q₂, u}.

<!-- BEGIN MEMBERS 5 -->
| Configuration | Row | h; g; w; f; x₁, …, x_m; z; z₂ | Ring from q on |
|---|---|---|---|
| 383 | 666 | 13; 19; 14; 15; 16, 17, 18; 20; 21 | 1 2 3 4 5 6 7 8 9 10 11 12 |
| 344 | 66 | 15; 11; 14; 17; 18, 16; 13; 12 | 6 7 8 9 10 1 2 3 4 5 |
<!-- END MEMBERS 5 -->

**The merge.** B is the set of ring vertices shared by neighbours among f, x₁, …, x_m, g, so it contains o and t. B ∪
{u} is one merged set, {q, q₂} the other. In numbers, with the lists of neighbours (again in the opposite sense to the
table), the sets J, and the pairs that Lemma 8 does not settle (q is shared by w and f):

*Configuration 383.*

<!-- BEGIN LISTS 383 -->
```
Ring: 1 to 12
13: 16, 17, 18, 19, 14, 15
14: 13, 19, 20, 1, 15
15: 2, 16, 13, 14, 1
16: 2, 3, 4, 17, 13, 15
17: 4, 5, 6, 18, 13, 16
18: 6, 7, 8, 19, 13, 17
19: 8, 9, 10, 21, 20, 14, 13, 18
20: 1, 14, 19, 21, 12
21: 19, 10, 11, 12, 20
```
<!-- END LISTS 383 -->

<!-- BEGIN MERGE 383 -->
| Merged | J |
|---|---|
| 2, 4, 6, 8, 10 | 13, 15, 16, 17, 18, 19 |
| 1, 11 | 20, 21 |
<!-- END MERGE 383 -->

<!-- BEGIN PATHS 383 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 2, 10 | not adjacent | 2, 15, 13, 19, 10 | 16, 17 | 14, 20 |
| 4, 10 | not adjacent | 4, 16, 13, 19, 10 | 17, 18 | 14, 15 |
| 6, 10 | not adjacent | 6, 18, 19, 10 | 8 | 13 |
| 8, 10 | not adjacent | 8, 19, 10 | 9 | 13 |
| 1, 11 | not adjacent | 1, 20, 21, 11 | 13 | 12 |
| 2, 11 | different | 2, 15, 13, 19, 21, 11 | 16, 17 | 14, 20 |
| 4, 11 | different | 4, 16, 13, 19, 21, 11 | 17, 18 | 14, 15 |
| 6, 11 | different | 6, 18, 19, 21, 11 | 7 | 13 |
| 8, 11 | different | 8, 19, 21, 11 | 9 | 13 |
| 10, 1 | different | 10, 19, 14, 1 | 20 | 13 |
| 10, 11 | different | both see 21 | | |
<!-- END PATHS 383 -->

*Configuration 344.*

<!-- BEGIN LISTS 344 -->
```
Ring: 1 to 10
11: 2, 3, 12, 13, 14, 15, 16, 1
12: 3, 4, 5, 13, 11
13: 12, 5, 6, 14, 11
14: 13, 6, 17, 15, 11
15: 14, 17, 18, 16, 11
16: 15, 18, 9, 10, 1, 11
17: 14, 6, 7, 18, 15
18: 15, 17, 7, 8, 9, 16
```
<!-- END LISTS 344 -->

<!-- BEGIN MERGE 344 -->
| Merged | J |
|---|---|
| 1, 3, 7, 9 | 11, 15, 16, 17, 18 |
| 4, 6 | 12, 13 |
<!-- END MERGE 344 -->

<!-- BEGIN PATHS 344 -->
| Pair | Show | Path | One side | Other side |
|---|---|---|---|---|
| 1, 3 | not adjacent | 1, 11, 3 | 2 | 12 |
| 3, 7 | not adjacent | 3, 11, 14, 17, 7 | 12, 13 | 15, 16 |
| 3, 9 | not adjacent | 3, 11, 16, 9 | 12 | 1 |
| 4, 6 | not adjacent | 4, 12, 13, 6 | 5 | 11 |
| 1, 4 | different | 1, 11, 12, 4 | 2 | 13 |
| 3, 4 | different | both see 12 | | |
| 3, 6 | different | 3, 11, 13, 6 | 12 | 14 |
| 7, 4 | different | 7, 17, 14, 11, 12, 4 | 15, 16 | 13, 5 |
| 9, 4 | different | 9, 16, 11, 12, 4 | 1 | 13 |
<!-- END PATHS 344 -->

**The words.** B and u have the colour a, and q and q₂ the colour b. The vertex s is a or, after renaming, c; p is b, c
or d. The hub has always the colour a. For words of the first two rows of the next table it is said at once how they
extend.

<!-- BEGIN RULES 5 -->
| Words | h, g, w, z, z₂, f | The x_j |
|---|---|---|
| p ≠ b, s = a | a, b, c, d, c, d or a, b, d, c, d, c | walk from f, end not g |
| p ≠ b, s = c | a, b, c, a, d, d or a, b, d, a, d, c | walk from f, end not g |
| p = b, s = c | a, c, d, a, d, c | walk from f, end not g |
<!-- END RULES 5 -->

In the first two rows f can be chosen from two colours, so by Lemma 9 (c) such a word always extends. A word of the
third row, a *c-word*, extends unless its labels force the walk from c to c. There remain the words with p = b and s =
a, the *a-words*.

<!-- BEGIN CASES 5 -->
| Case | Split | If | Swap | h, g, w, z, z₂, f | The x_j |
|---|---|---|---|---|---|
| D1 | ac ∣ bd | p ≁ q and p ≁ q₂ | D(p) | a word with p ≠ b | |
| D2 | ac ∣ bd | q ~ p ~ q₂ | {s} | a c-word with the same labels | |
| D3 | ac ∣ bd | q ≁ p ~ q₂ | D(p) | a, b, c, d, c, d | walk from f, end not g |
| D4 | ac ∣ bd | q ~ p ≁ q₂ | {u, s} ∪ {q₂} | a, d, c, a, b, d | walk from f, end not g |
<!-- END CASES 5 -->

*D1.* p = d now, while q, q₂ and s are kept. *D2.* {s} is the only arc between q₂ and q. *D3.* Now p = q₂ = d and q = b.
*D4.* Between p and q lie {u}, {q₂}, {s}. By Lemma 6 (c) {q₂} and {u, s} are blocks. After the swap u = s = c and q₂ =
d.

**The words left over.** When can the way by ac ∣ bd fail for an a-word with the labels n₁, …, n_m? D1 never fails. The
others fail only if

- (D2) the labels force the walk from c to c, so that the c-word is not settled by the rule; or
- (D3) *after the swap* the labels force the walk from d to b. D(p) can contain any of the labels coloured b or d, and
  it exchanges b and d there. So the labels *before* the swap are such labels with b and d exchanged at some places, or
  at none; or
- (D4) the labels force the walk from d to d.

One can also take ad ∣ bc in place of ac ∣ bd: this is the same way with the names c and d exchanged. **An a-word is
left over only if both ways can fail.** In the next table x and y stand for b or d, each by itself.

<!-- BEGIN LEFT 5 -->
| Configuration | c is forced to c | d to d | d to b | the last, before the swap in D3 | c-words left over | a-words left over |
|---|---|---|---|---|---|---|
| 383 | bcd, dcb | bdc, cdb | bbc, ccc, cdd | xyc, ccc, cxy | bcd, dcb | bcd, cbd, cdb |
| 344 | bb, dd | bb, cc | bd | xy | bb, dd | bb, cc |
<!-- END LEFT 5 -->

*How the last column comes out,* for 383. By ac ∣ bd the way can fail for the labels in the second, third and fifth
column: bcd, dcb, bdc, cdb, ccc, xyc and cxy, which are 11. By ad ∣ bc it can fail for these with c and d exchanged. In
both sets are bcd, bdc, cbd, dbc, cdb and dcb, and no others. For example cbd: it has the form cxy, so the swap in D3
may make cdd of it, and cdd forces d to b. With c and d exchanged it is dbc; this has the form xyc, and the swap may
make bbc of it, which forces d to b too. But ccc is settled: exchanged it is ddd, and this is not in the first set. Of
two a-words that differ by the exchange of c and d the table names one, so three remain. For 344 the first set is bb,
dd, cc, bd, db, the second bb, cc, dd, bc, cb; both have bb, cc and dd, and dd is cc with other names. The words left
over are entries of these lists, which are read as section 12 says.

*Configuration 383.*

<!-- BEGIN LIST 383 -->
```
 1. bacadabababa  split ac ∣ bd, tail family from 1 to 11
      12                      bacadabababc  E adcbcdcad
      5 7 9 11                bacabadadada  E dacbcbcdb
      7 9 11                  bacadadadada  E dacbcbcdb
      9 11                    bacadabadada  E acdbcdbdc
      11                      bacadababada  E bacdcdcdb
 2. bacabadababa  split ad ∣ bc, tail family from 1 to 11
      12                      bacabadababd  E acdbcbdac
      3 5 9 11                babacadacaca  E badcdcdcb
      5 9 11                  bacacadacaca  E cadbdbdcb
      9 11                    bacabadacaca  E cadbdbdcb
      11                      bacabadabaca  E dacbcbcdb
 3. babacadababa  split ad ∣ bc, tail family from 1 to 11
      12                      babacadababd  E acdcbcdac
      3 5 9 11                bacabadacaca  E cadbdbdcb
      5 9 11                  bababadacaca  E badcdcdcb
      9 11                    babacadacaca  E badcdcdcb
      11                      babacadabaca  E badcdcdcb
 4. babacadababc  split ac ∣ bd, fan from 12|11
      12                      babacadababa  entry 3  for 1 2 3 4 5 6 7 8 9 10 11
      3 4 5 6 7 8 9 10 11     badcacbcdcdc  E cadbdabda
      7 8 9 10 11             babacabcdcdc  E acdcbdbda
      9 10 11                 babacadadcdc  E acdcbcbda
      11                      babacadabadc  E acdcbcdab
 5. badbcbababac  split ad ∣ bc, window (helper)
      10                      badbcbabacac  E bcdcacdab
      11                      badbcbababdc  E badcadcda
      2 3 4 5 6 7 8 9 10 11   bdacbcdcdcdc  E dcababadb  for 1 12
      2 3                     bdabcbababac  E bdacadcad
 6. badacabababc  split ab ∣ cd, window
      12                      badacabababd  E acdbdcdac
      3 4 5 6 7 8 9 10 11 12  bacbdbababad  entry 5  for 1 2
      3                       bacacabababc  E adcdbdcad
```
<!-- END LIST 383 -->

*Configuration 344.* Its row 18, 16 has the labels at 8 and 10. In the picture at the head of this section put 11 for g,
14 for w, 17 for f, 18 for x₁, 16 for x_m, 13 for z, 12 for z₂, and 1, 2, 3, 4, 5, 6, 7 for t, p, u, q₂, s, q, o.

<!-- BEGIN LIST 344 -->
```
 1. ababcbabab  split ad ∣ bc, window
      2           acabcbabab  E bdadaccd
      3           abdbcbabab  E cadabddc
      4 5 6       abacbcabab  E cdabaddc
      7           ababcbdbab  E cdadbdac
 2. ababababab  split ac ∣ bd, own family
      2 4         adadababab  E bcdcaddc
      5           ababcbabab  entry 1
      2 4 5 9 10  adadcbabcd  E cbadabcd
      6           ababadabab  E dcbabccd
      4           abadababab  E cbdabddc
 3. ababcabdad  split ac ∣ bd, own family (helper)
      5 6 9       ababacbdcd  E dcbacbda
      4 5 6 7 8   abadacdbad  E cbdadbbc
      3           abcbcabdad  E dabcabdc
      4           abadcabdad  E cbdbabdc
 4. acabacadad  split ab ∣ cd, tail family from 6 to 2 (helper)
      3 4 5       acbabcadad  E dcababdc
      2 8 10      adabacacac  E bcdacddb
      2 10        adabacadac  E bcdacddb
      2           adabacadad  E cdbadbbc
 5. abababacac  split ac ∣ bd, window
      4           abadabacac  entry 4
      5           ababcbacac  E cdadabcd
      6           ababadacac  E dcbacbbd
 6. ababcbadad  split ab ∣ cd, window
      5           ababdbadad  E dcacabdc
      6 7         ababcabdad  entry 3
      8           ababcbacad  E cdadabcd
```
<!-- END LIST 344 -->

*The two families of their own* in this list, for entries 2 and 3, are not among those of Lemma 7. In each case below
the swap in the last column is in the list. The cases are asked in this order, and "~" means one block, as always.

*Entry 2,* `ababababab`, split ac ∣ bd. All ten ring vertices are single arcs, a at the odd ones, b at the even ones.

| Case | Then | Swap |
|---|---|---|
| 4, 5 or 6 is a block | | 4, 5 or 6 |
| 5 ~ 1 | 3 is not in this block, or 4 would be a block. 2, 3, 4 lie between 1 and 5; by Lemma 6 (c) {2, 4} is a block | 2 4 |
| otherwise 5 ~ 9 | see below | 2 4 5 9 10 |

In the last case 5 is not alone, not with 3 or 7 (4 or 6 would be a block) and not with 1. So {5, 9} is a block. By
Lemma 6 (d) no block has a member among 6, 7, 8 and another among 10, 1, 2, 3, 4. So the even ones outside, {2, 4, 10},
are a union of blocks, and with {5, 9} we have the swap.

*Entry 3,* `ababcabdad`, split ac ∣ bd. The arcs are {1}, {2}, {3}, {4}, {5, 6}, {7, 8}, {9}, {10}; of type bd are 2, 4,
{7, 8} and 10.

| Case | Then | Swap |
|---|---|---|
| 3 or 4 is a block | | 3 or 4 |
| 4 ~ 10 | between 4 and 10 lie {5, 6}, {7, 8} and 9. By Lemma 6 (d) no block has a member there and another among 1, 2, 3, unless it is the block of 4, which has type bd. So {5, 6} ∪ {9} is a union of blocks | 5 6 9 |
| otherwise 4 ~ 7, as 4 is not alone and not with 2 (3 would be a block) | {5, 6} lies alone between 4 and 7, so it is a block. The block of 4 has not 2 and not 10, so it is {4, 7, 8} | 4 5 6 7 8 |

This proves Theorem 5. ∎

## Check

How to run it: `python -m src.check_proposed_walks` (about 10 seconds) and `python -m src.test_proposed_walks` (two to
three minutes). Both find this file in `notes/` or, once it is moved, in `lemmas/`.

**Read from this text** is everything between the marks but the box at the head and the last section, and the five
theorems word by word. The first program does this with it:

- *21 and the configurations of Part III.* The lists of neighbours are those of the file of RSST, and (K1) to (K5) hold.
  Every pair of a merge is settled by a printed path, with the vertices named on its two sides, or by Lemma 8, whose
  paths are tried on each hub. The sets J are as Lemma 4 asks. The rule is followed for every word that is constant on
  the merge; the words it leaves over are exactly the entries of the list that are not helpers. In each list every swap,
  every new word, every colouring, every reference and the name of the family are checked, and for every pattern one of
  the swaps is at a union of blocks. A family has to be exactly one that Lemma 7 names, beginning where the entry says,
  with the sets behind "for" in the place of those they stand for. For 21 also the five walks and the table with all
  patterns.
- *Pictures.* The picture of 21, those of the fronts in sections 8, 10, 11 and 15, and those of 45, 24, 27, 38, 48, 82
  and 350 have exactly the edges of the tables and lists between the vertices they show, but for the edges that the text
  names as not drawn.
- *Theorems 2, 3, 4.* For every row of units with at most 13 ring vertices the configuration is built from the table of
  its front; then (K1) to (K5), the sets J, the paths, and for every word that is constant on the merge and every
  pattern the table of cases: the split is the one that the text says to choose, exactly one case holds, the swap is a
  union of blocks, the colours fit on all of K, a word that is named instead is of the kind named, and the references do
  not run in a circle. Every row of every table is used. These are 57 configurations and 106095 pairs of a word and a
  pattern. With `15` behind the command it does the same up to 15 ring vertices (121 configurations, 1497370 pairs,
  about two minutes). The eleven members named here are those of the file, with the numbers given, and so are the
  printed lists of 45, 105 and 396.
- *Section 15:* all words of 383 and 344, and the table of what is left over, with the argument for its last column.
- *Lemmas 6, 7, 9 and 10* for all patterns with up to 14 change edges and up to 7 labels.
- *Verdict without these proofs:* for each of the 21 single Kempe steps with patterns settle every word that is constant
  on the merge, and the checker of Stage 1 finds the configuration D-reducible.

The second program has second ways, by other programs of this repository as far as they are named here, and damage
tests:

- *Second ways.* The ten lists, line by line, for all patterns and for all divisions of the arcs into classes, with the
  merges tested by Lemma C of L004, and the printed paths; the tables of Theorem 2 and its nine members are cell by cell
  those of the draft L014, but for the names of the vertices and cases, and `src/check_two_fronts.py` follows those; the
  members of sections 10, 11 and 15 are built in another way; for the 25 members of Theorems 2 to 4 with at most 11 ring
  vertices single Kempe steps settle every word without the tables (this uses `src/foundation.py`, as the first program
  does). For sizes that the theorems leave out (the row 6666 and m = 6 in Theorem 2, m = 4 in Theorem 3, m = 3 and 5 in
  Theorem 4) the tables fail, as they should.
- *Damage.* 12 false changes of the program are noticed. Four false texts are refused for the reason that is meant (too
  few counted vertices on a path with 5 and with 4 edges, a swap that is no union of blocks, (K4)). Of 14639 changes of
  one number, letter, name or sign, or of a whole line, in this text 14554 are refused; the other 85 leave a true
  statement, for instance another vertex that counts in Lemma 3, and the reason is given for each.

**Not checked by any program,** so by hand only: (∗) is quoted; the definitions, and that they are RSST's (automated
readers compared them with page images of the paper, pages 3 to 5 and 8 to 11 of the authors' copy, on 2026-12-28; no
person has, as far as we know); what is said in section 2 on how they agree with RSST's; Lemmas 1 to 10 as general
statements; the wording of (S1), (S2) and (S3); the reasons given in the cases; the examples in words; the two families
of their own in section 15 as an argument, with their two small tables (that the swaps serve for every pattern is
checked); the pictures in sections 2 to 6 but that of 21, and the sketch of a six and a pair in section 8; Theorems 2, 3
and 4 for more ring vertices. A false change there is accepted.

(For a reader of this file alone: "Stage 1", "D-reducible" and "Lemma C of L004" are names from other texts of this
repository and of RSST. They occur only in this section and are not needed for the proofs.)

Result: passed, 2026-12-28.

## Record

**Prior work.** The reducing contraction, and Kempe chains with patterns, are classical (Birkhoff; RSST), and no novelty
is claimed for the lemmas of Part I. That all 633 configurations are reducible is a result of RSST. The public
repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence; its pages name Jeff Patti, with
an AI assistant, as authors) states that many families are reducible for every size from some size on, and reports this
as checked by the Lean kernel. Ten of the 21 belong to families treated there: 12 and 48 to F12, 21 to F21 and F98, 24
to Fan3 and Heptagon, 27 to Heptagon and HexFan, 38 and 344 to HexTail, 82 and 383 to F19, 396 to F21. Whether these
small members are within the range of the statements on these families was not looked up. **For 12 and 21 there is
more:** they are wheels (a hub with all its neighbours, sixes and fives, and nothing behind them) with one single five,
and both are special cases of the theorem `Wheels.reducible_one` there, which is reported for every size of the hub. For
an even hub, so for 21, that repository credits the result to Winn (1938); the case of an odd hub, so of 12, is reported
there as their own, as far as they know. See section 5 of the note [outside-families.md](../notes/outside-families.md).
The other eleven are in none of the 17 families of that note; that says nothing about other pages there. Nothing of that
repository was built or judged here, and the papers of Birkhoff and Winn were not opened. What is added here are proofs
that can be followed by hand.

**Sources in this repository.** Lemmas 1 to 6 are those of the draft [L021](../notes/draft-L021-one-foundation.md), but
for Lemma 6 (d). L021 took from earlier texts: the conditions of Lemma 3 from
[L004](../lemmas/L004-counting-relations.md), the direct contraction of Lemma 4 from the drafts
[L016](../notes/draft-L016-odd-fans.md) and [L019](../notes/draft-L019-rows-of-fives.md), steps 1 and 2 of Lemma 5 from
L016. Of Lemma 7 the window and the fan are from the draft [L007](../notes/draft-L007-merge-then-chains.md), the tail
family from [L010](../notes/draft-L010-merge-and-walk.md), as is Lemma 9; Lemma 10 is from L011. Theorem 2 is Theorem T
of the draft [L014](../notes/draft-L014-two-fronts-and-tables.md), section 2; Theorems 3 and 4 are Theorems E and G of
[L011](../notes/draft-L011-hubs.md). Section 15 is Theorem D of [L010](../notes/draft-L010-merge-and-walk.md), and the
lists of 24, 27, 48, 344 and 383 are from there, written with the names of the colours that the rules use. In these
drafts are the history of the search and what was tried and failed. Readers besides the writers have gone through L010,
L011, L014 and L021, two or three each, and refuted none of these theorems.

**Different from the drafts,** and so read only by the two readers of this text:

- Lemma 7 has the three families with one proof each on the basis of Lemma 6 (a), and a remark on the same swap in
  another form.
- Lemma 8 settles most pairs of the merges at once. Its paths were in the drafts, for each theorem again. That it also
  serves for the hub 17 of 350 and the hub k in section 10 was noticed when the program refused rows of paths that were
  not needed.
- The configurations 21, 12, 82 and 38 have one rule and a complete list each. Theorems A and B of L010, which settle
  such hubs of every even degree and with them 21 and 82, are left out. The lists of 21 and 82 were made anew by a small
  search. In the list of 12 one entry is new and one has other swaps than in L010, in that of 38 two are new and two
  have other swaps, and in that of 350 five have other swaps.
- The rules of 48 and 350 are tables, and no lemma on lists of colours for a circuit is needed.
- Theorems C and F of L010 and L011 are not used, since Theorem 2 has their configurations.

*Failures on the way.* The search for the lists of 12, 24, 48 and 344 with two rounds of helpers left words over, so
older lists were kept, for 12 in part. The same search for 383 without the cases D1 to D4 gave a list of 88 lines.

**Corrected after two readings.** One reader went through the text from the top by hand, as a student would, with this
file alone; the other tried to refute it, by hand and with programs of his own. Neither found a false step or a false
line. The first did not check the lists of 38, 82, 24, 27, 48 and 383 line by line. What was wrong or in the way, and is
mended:

- *Wrong.* The picture in section 10 had no edge from g to y, and that in section 11 none from g to the vertex that is
  now called z (this was said beside it). The words on how to read the tables said that the rows for a word have one
  split; for the table of a-words this is false, and only the program had the right order. Now a table says which split
  to choose. In section 15 the column "d to b" had the labels after a swap where the next step needs those before it. A
  chain was called "a connected piece", which has to be a connected component. 12 was called "21 with two sixes fewer";
  the rim has one six less, and the hub is a five.
- *Credit.* It was said that nobody had looked up whether 12 and 21 are in the range of the outside theorems, though our
  own note says that both are special cases of `Wheels.reducible_one`. The words on (3.3) at Lemma 1, and the sources of
  Lemmas 3, 4, 5, 7, 9 and 10, were missing.
- *Not said.* Where "m odd" and "m ≥ 4" are used in Theorem 2; why (K1) to (K5) hold in sections 8, 10, 11 and 15; the
  mirror image, and why the ring has no place, in Lemma 1; that blocks do not cross (now Lemma 6 (d)); two small cases
  in Lemma 8; the order and number of the arcs for the words W; what happens to 3, and the case i = 1, in the case now
  called C2; that there is no circle in section 10; why a colour is left when vertices are coloured in order.
- *Hard to follow.* The cases K1 to K4 had nearly the names of the conditions (K1) to (K5) and are C1 to C4 now. The
  letters s, z, y, u, w, g changed their meaning between the sections. The lists did not say where a fan or a tail
  family begins, nor where a set stands for another one; 18 lines do that. The explanation for 350 stood behind its
  list. The two families of their own were one dense paragraph. Sections 13 to 15 had no pictures, and no member of
  Theorem 2 was shown in full. Many words were used before they were defined, or not defined ("behind", "outer region",
  "stretch", "row").
- *Program.* Three false changes of it were noticed by no test: one counted vertex taken as enough for a path with 5
  edges, a swap in the tables of cases that is no union of blocks, and (K4) not asked at a cut vertex. There are tests
  for them now. The description of the second program said that its second ways share nothing with the first, which is
  not true of all.

**Corrected after a third reading.** An independent reader followed sections 1 to 8 and 15 of the mended form by hand,
with the pictures of the later sections, and tested with programs of his own the printed lists of neighbours, the ten
lists of words, Lemmas 6 and 7, Theorem 2 up to 13 ring vertices and section 15. He found no false theorem, lemma, table
entry or line. He did not read closely the proofs of sections 9 to 11 and the rules, merges and paths of sections 13 and
14; the fourth reader did. What was wrong, or said badly, and is mended:

- *Two wrong pictures.* In those of Lemma 2 and of Lemma 5 both images stood outside the circuit C, so on the same side,
  though the lemmas say that they are on different sides. No program reads these pictures.
- *Lemma 4.* The tree was to be chosen among all edges with an end in J. Such an edge can lead to a vertex outside M,
  and then the next sentences fail. Now both ends are in M.
- *Lemma 1.* That S₀ is turned over, if necessary, was said only in the proof, and is used in later sections too.
- *Section 8.* B1 was said to lead to A1 to A6; it leads to A0 and A2 to A6. A0 did not say that c and d are exchanged
  under ad ∣ bc. In C2 a "stretch" contained one of its ends, against section 5. v_j was not said to belong to different
  units.
- *Printed lists.* Those of 45, 105, 396, 383 and 344 go round in the opposite sense to the tables of the fronts; this
  was not said.
- *Words.* "Behind an edge" was not defined, and "hub" means more in the other proposal. "Not checked by any program"
  left out the sketch in section 8.

*Left as it was:* for eight members of Theorem 2 the lists of neighbours are not printed; they come from the table of
the front, as is shown for 45. Configuration 12 has no picture of its own. The letters A and B are both merged sets and
names of cases.

**Corrected after a fourth reading,** 2026-12-28. Another independent reader went through sections 9 to 14. *By hand:*
Lemma 10 and (Q1) to (Q3); Theorem 3 for every odd m and Theorem 4 for every even m, with every case; every row of the
rules of sections 13 and 14; and of the lists all entries of 12 and 38 and some of each of 82, 24, 27, 48 and 350. *By
programs of his own,* which use nothing of this repository: these seven configurations completely, with every entry of
their lists; the tables of cases of Theorem 3 for all rows with m = 3 and 5 and of Theorem 4 for all with m = 4 and 6,
and for seven rows with m = 7. Larger rows rest on the proof by hand. He found no false theorem, lemma, case, merge,
path, rule or line. What was said badly, and is mended:

- *Section 5.* The name "tail family from 9 to 3" in entry 6 of the list of 48 had two readings, since this family alone
  goes downwards and its first arc is 9 10 1. Now it is said where an arc begins.
- *Section 11.* In G7 the reason why there is no circle left out the states II and IV.
- *Section 13.* That both choices of two colours lead to a walk was said for 82 and not for 38.
- *Section 14.* For 350 it was not said that the rule colours 13, 14 and 15 before the walk; and the first row of the
  paths was said to be used in "later ones", but it is used in the second only.

*Not checked by him:* (∗) and the definitions against the paper; section 15; the pictures of 38, 82, 48 and 350, and at
those of sections 10 and 11 and of 24 and 27 he only looked. By program only: the printed paths of sections 13 and 14,
the entries not read by hand, and, but for 12 and 24, which words the rules leave over.

**Corrected after a fifth reading and a comparison with the paper,** 2026-12-28. Four automated readers. One went
through Part I by hand, every proof line by line, and with separate programs through Lemmas 6, 7 and 9, the list of 21,
and Theorem 2 up to 15 ring vertices, and found no false statement. A second compared the definitions with the sources
in this repository, a third compared them and (2.1) with page images of the paper, and a fourth tried to refute that
comparison. Until then nobody had opened the paper for this text; the definitions were said from memory. *They agree
with the paper* but for what section 2 names now: the mirror image, "at least two vertices", and three things that RSST
do not ask and that are seen from the lists (r ≥ 3 and no two edges with the same ends, both in (K1), and (K3)). What
was mended:

- *Lemma 1.* The argument for the corners of S₀ left out a vertex with only one edge in K. It used (K3); now it does
  without, and (K3) is needed nowhere.
- *(S3)* spoke of blocks for k = 0, where none were defined. *B3* gave half of its reason. That the printed lists go
  round in the opposite sense is not true of 70 and 92 in RSST's file.
- *Section 2* says now what is RSST's in the definitions and what is not.
- *Said more than is true:* that RSST's (3.3) "says the same" as Lemma 1.
- *Program.* The test of (K3) counted the regions of K. A triangle with vertices inside is not noticed so; now every
  triangle in K is looked at. All 633 pass, and so do the members of Theorems 2 to 4 that are followed. An example that
  the old test let through is in `src/test_foundation.py`.

*Not checked by them:* the proofs of (2.1) and (3.3), which the paper does not give in full; the journal's edition; that
the file agrees with the Appendix of the paper beyond a sample.

**Length.** Part I has about 59 thousand characters, Part II 15 and Part III 43, with pictures, tables and lists; the
other proposal has 64 in all. Sections 1 to 7 are meant for one sitting, section 8 for another; the reader who worked as
a student found Theorem 2 the heaviest part. Part II is easier after it, and the lists of Part III are long but not
hard. Theorems 2, 3 and 4 and the cases D1 to D4 are proofs in words for tables of cases; the lists have 288 lines
together, 19 of them in Part I.

<!-- BEGIN ADOPTION -->
## What adopting this would take

This section and the box at the head go when the file is adopted. The collaborator would have to

1. read the text, or Part I alone, and compare with RSST's paper what is quoted: (2.1) (p. 4), and the words
   "configuration" (p. 4), "free completion" (pp. 8 and 9) and "appears" (p. 5) in section 2 (automated readers did this
   on 2026-12-28; no person has, as far as we know);
2. move the file to `lemmas/L…-short-walks.md` with the next number that no lemma and no draft in `notes/` has (the
   program finds any `lemmas/L*-short-walks.md`), put the number into the title, set the status to "checked",
   delete this section and the box, and mend what "Status" and "Record" say about adoption and about who has read it. In
   "Covers" some sentences are compared word by word: when they are changed, or when a number is adopted that is not in
   the program yet, `check_numbers` in `src/check_proposed_walks.py` has to be changed with them (the sentences that
   begin "These are 21 configurations" and "(2, 8, 324", and the set `ADOPTED` for the tally);
3. *for Part I alone:* leave Parts II and III in `notes/`, and Theorems 3 to 5 with them. The program reads one file
   with all three parts, so until the others follow it needs the whole text in one place. To adopt the whole file and
   count only Part I needs no change of the program;
4. add a row to the index in `lemmas/README.md`, and change `README.md`: "Covered so far", the coverage, and the
   certificate lines still unread (now 1,274,780,385; from the column `kempe_lines` of `results/stage2_closure.csv`):

<!-- BEGIN UNREAD -->
| Adopted | Coverage, alone | Lines unread, alone | Coverage, with the other proposal | Lines unread, with it |
|---|---|---|---|---|
| Part I | 17 | 1,269,942,857 | 20 | 1,269,827,199 |
| Parts I and II | 19 | 1,267,915,242 | 22 | 1,267,799,584 |
| Parts I and III | 26 | 1,269,290,553 | 28 | 1,269,194,374 |
| all three | 28 | 1,267,262,938 | 30 | 1,267,166,759 |
<!-- END UNREAD -->

5. in `src/make_overview.py` add the number to `ADOPTED`, take the steps that bring nothing new out of the list in
   `steps`, mend the sentences that name steps by number or this file, and run it; in `src/test_overview.py` leave out
   the new number where the adopted lemmas are compared with the files in `lemmas/certificates/` (these proofs have no
   such file);
6. mend the links to this file, and write the entry in `notes/log.md`.

Of these steps only the second was tried on a copy: with the file moved, and this section and the box deleted, both
programs pass; with the sentence "These are 21 configurations" changed and the program not, the first one refuses, as
said.
<!-- END ADOPTION -->
