# PROPOSAL — Short walks: 21 configurations on one foundation

<!-- BEGIN BOX -->
> **This is a proposal. Nothing in it is adopted, and nothing in it is counted.** Coverage is decided in `lemmas/` by
> the collaborator and is 7 of 633 now; this file does not change that. What adopting it would take is said at the end.
<!-- END BOX -->

**Status:** draft (hand proofs; the finite steps are read from this text and followed by a program, see "Check"; not
formalized). The mathematics was read in earlier texts, see "Record". This text has been read by nobody but its writer.

**What it rests on.** The statement (2.1) of Robertson, Sanders, Seymour and Thomas (RSST), *The Four-Colour Theorem*,
J. Combin. Theory Ser. B 70 (1997), quoted as (∗) in section 1; their definitions, as sections 1 and 2 give them; and
the usual facts about curves in the plane. Everything else is proved here.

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
contains it with these degrees. Section 2 says this exactly. The numbers are those of RSST's list of 633.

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
hub with an odd number of fives](../notes/proposed-lemma-odd-fans.md) (2, 8, 324, 344, 622, of which 2 and 8 are covered already;
344 is in both), the tally would be:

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

A *path* is a row of different vertices, each adjacent to the next. A *circuit* is a closed path. It cuts the sphere
into two *sides*. A *region* is a piece into which the whole drawing cuts the sphere. RSST's (2.1), with their
definition written out, says:

> **(∗)** T is a *triangulation*: every region is bounded by a circuit of 3 edges. If a circuit of T has at most 4
> edges, one of its sides contains no vertex. If it has 5 edges, one of its sides contains at most one vertex.

We call a circuit *short* if it breaks (∗): at most 4 edges and a vertex on each side, or 5 edges and two vertices on
each side. So T has no short circuit.

*T has no two edges with the same ends.* They would form a circuit with 2 edges, and one side of it would contain no
vertex. All edges in that side would join the same two ends and cut it into regions with 2 edges, but every region has
3.

Because T is minimal, *every planar graph without loops that has fewer vertices and no more edges than T has a
4-colouring.* T is fixed from now on.

### 2. The configuration, its ring, and the ring in T

A *configuration* K is a connected plane graph with at least two vertices, with a degree, at least 5, given for each
vertex. Its *free completion* S₀ is K drawn in a disc with a circuit around it, the *ring*. The ring vertices are 1, …,
r in this order. We use of S₀:

- **(K1)** S₀ has no loops and no two edges with the same ends; two ring vertices are adjacent only if they follow each
  other on the ring; all other edges have an end in K.
- **(K2)** All regions inside the ring are triangles.
- **(K3)** A triangle of S₀ with all three corners in K is a finite region of K.
- **(K4)** Every x in K has its given degree in S₀. Go round x and look at the *runs*, the longest stretches of
  consecutive neighbours that are ring vertices. Either there is at most one run, or each run has only one member.
- **(K5)** Every ring vertex has a neighbour in K. (This follows from (K1) and (K2).)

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
vertices of K is an edge of K, every finite region of K is a region of T, and every x in K has its given degree in T.
(RSST's definitions are said from memory here, and have to be compared with the paper.) We suppose from now on that K
appears in T. **H** is T without the vertices of K.

The ring vertices are not vertices of T, for S₀ is a drawing of its own. But each has a natural *image* in T:

```
     in S₀: x with ring vertices i, i+1             in T: the same place around x

            i ------- i+1                                l(i) ----- l(i+1)
             \       /                                      \       /
      y ----- \     / ----- y'                       y ----- \     / ----- y'
               \   /                                          \   /
                 x                                              x
```

**Lemma 1 (images).** *There is a map ℓ from the ring vertices to the vertices of H with this property: write down, for
any x in K, its neighbours in S₀ in clockwise order, and replace every ring vertex i by ℓ(i); the result is the
clockwise list of the neighbours of x in T. Moreover:*

- *(a) if two ring vertices have a common neighbour in K, their images are different;*
- *(b) if i and i+1 follow each other on the ring, ℓ(i) and ℓ(i+1) are different and joined by an edge of H.*

*Proof.* Let O be the infinite region of K. All ring vertices lie in O. Every edge of T at x ∈ K that is not in K runs
into O, because the finite regions of K are regions of T. A *corner* at x is a place in O between two consecutive edges
of K at x; if x has only one edge in K, the corner is all around it.

*Each corner contains an edge of T that is not in K.* This is clear if x has only one edge in K, as its degree is at
least 5. Otherwise let xy and xy′ be the edges at the corner, and suppose there is none between them. Then a region of T
lies in the corner. It is a triangle x y y′, and yy′ is an edge of T between two vertices of K, so an edge of K. So this
region lies in O and its boundary is in K. As O is connected, the region is all of O. Then all regions of K are regions
of T, and T = K. But a neighbour in K of a ring vertex has more edges in S₀, so also in T, than in K. Contradiction.

*Each corner contains an edge of S₀ that is not in K.* Otherwise the triangle of S₀ in the corner would have all its
corners in K without being a finite region of K, against (K3). So the runs around x correspond to the corners at x.

*Matching the edges.* The number of edges at x that are not in K is the same in S₀ and in T, because x has the same
degree in both. If there is at most one corner, all of them lie there. If there are several, S₀ has exactly one in each,
by (K4); T has at least one in each and as many in all, so also exactly one in each. So to each edge from x to a ring
vertex i belongs an edge e(x, i) of T, in such a way that the order around x is kept.

*The outer end of e(x, i) depends on i only.* By (K2) the neighbours x₁, …, x_n of i in K form with i triangles i xⱼ
xⱼ₊₁, and xⱼ xⱼ₊₁ is an edge of K. At xⱼ the edge to i comes next after this edge, on the side of O, and the same holds
at xⱼ₊₁. So in T the edges e(xⱼ, i) and e(xⱼ₊₁, i) are next to this edge, on the same side, and belong to one region of
T. It is a triangle, so they have the same outer end. Call it ℓ(i). It is not in K, because an edge of T between two
vertices of K is in K.

This proves the main statement. As T has no two edges with the same ends, the neighbours of x in T are all different;
this is (a). For (b): the region of S₀ at the ring edge from i to i+1 is a triangle with a third corner x in K. So i and
i+1 follow each other around x, and ℓ(i) and ℓ(i+1) follow each other around x in T. The region between them is a
triangle, so they are joined. ∎

**Two ring vertices may have the same image,** if nothing excludes it. So "ring vertex i" and "its image ℓ(i)" are kept
apart in all proofs.

### 3. Different images, and images that are not adjacent

Let u ≠ w be ring vertices. A *K-path* from u to w is a path in S₀ whose inner vertices, at least one, are all in K. As
K is connected, (K5) gives one between any two ring vertices. It cuts the disc into two *sides*. In T its inner vertices
are the same and its ends are ℓ(u) and ℓ(w). To get a circuit of T we close it by a path R outside K.

```
      S₀:  P cuts the disc                       T:  P and R form the circuit C

      . - - -  y  - - - .                              l(y)  one side
      |                 |
      u -- x1 -- x2 --- w                    l(u) --- x1 --- x2 --- l(w)
      |                 |                      \                    /
      . - - -  y' - - - .                       `--- R, in H ------´
                                                       l(y')  other side, or on R
```

**Lemma 2 (sides).** *Let P be a K-path from u to w, and let R be a path in H from ℓ(u) to ℓ(w); if ℓ(u) = ℓ(w), it is
this vertex alone. Then P, with its ends replaced by their images, and R form a circuit C of T. The two sides of C can
be named after the two sides of P so that*

- *(1) a vertex of K on a side of P lies on the side of C with the same name;*
- *(2) if a ring vertex y lies on a side of P and ℓ(y) is not on R, then ℓ(y) lies on the side of C with the same name.*

*Proof.* The inner vertices of P are in K and R is in H, so C has no repeated vertex. It has at least three edges: this
is clear if ℓ(u) ≠ ℓ(w), and if ℓ(u) = ℓ(w), then P has at least two inner vertices by Lemma 1 (a).

At an inner vertex x of P the two edges of P divide the other edges at x into two groups, one for each side of P. By
Lemma 1 the edges of T at x are divided in the same way by the two edges of C: one group leaves x to the left of C, the
other to its right, and left stays left from one inner vertex to the next. So all edges that leave P to one side go to
one side of C, and those to the other side to the other. This gives the names. An edge of T does not cross C.

(1) Let v ∈ K be on side A of P. As K is connected, there is a path in K from v to an inner vertex of P; stop at the
first vertex x of P. This path stays on side A, so its last edge arrives at x from side A. In T no vertex of it but x
lies on C, as C meets K only in P. So it stays on one side of C, and by its last edge this is A.

(2) By (K5) y has a neighbour x in K. If x is on P, the edge from x to y leaves P to side A, so its image leaves C to
side A. If not, x is on side A, because the edge xy does not cross P, and by (1) x is on side A of C. In both cases ℓ(y)
is on side A of C or on C. If it is on C, it is on R, as ℓ(y) is not in K. ∎

**Lemma 3 (different, not adjacent).** *Let P be a K-path from u to w with d edges. Count on each side of P the vertices
of K, and add 1 if there is an admitted ring vertex, 2 if there are two admitted ring vertices with a common neighbour
in K.*

- *(a) Let 3 ≤ d ≤ 5. A ring vertex is admitted if it has a common neighbour in K with u or with w. If both counts are
  at least 1, and at least 2 if d = 5, then ℓ(u) ≠ ℓ(w).*
- *(b) Let 2 ≤ d ≤ 4. A ring vertex is admitted if its image is known, by Lemma 1 (a) or by (a) here, to be different
  from both ℓ(u) and ℓ(w). If both counts are at least 1, and at least 2 if d = 4, then ℓ(u) and ℓ(w) are not two
  different vertices joined by an edge.*

*Proof.* (a) Suppose ℓ(u) = ℓ(w). Then R is one vertex and C has d edges. An admitted ring vertex has another image
than u or w, by Lemma 1 (a), so its image is not on R. By Lemma 2 everything counted lies strictly on the two sides of
C. The vertices counted on one side are different; for two ring vertices this follows from their common neighbour. So C
is short, against (∗). (b) Suppose ℓ(u) and ℓ(w) are different and joined by an edge, and take this edge as R. Then C
has d + 1 ≤ 5 edges and is short for the same reason. ∎

*Example.* In configuration 21 let u = 2 and w = 6. The path 2, 14, 15, 6 has d = 3 edges. On one side is the ring
vertex
4. It has the common neighbour 14 with 2 and the common neighbour 15 with 6, so it is admitted for (a) and for (b). On
   the other side is the vertex 12 of K. So ℓ(2) and ℓ(6) are different and not adjacent.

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
edges of T with an end in J connect M; choose among them a *tree* (a connected graph without circuits) that connects all
of M. By (ii) and (iii) the sets M of different merged sets are disjoint. In T delete all vertices of K that are in no
J, and all edges at vertices of the sets J that are not in the trees. Then contract the trees, that is, shrink each of
them until it is one vertex. The new graph T′ is planar. Its edges are the edges of H.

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

**Chains and classes.** Let f be a 4-colouring of H that shows the word. A *chain* is a connected piece of the graph
formed by the vertices of H with colours in one pair of the split and the edges of H between them. If i and i+1 are in
one arc, ℓ(i) and ℓ(i+1) are joined by an edge of H, so they are in one chain. So the images of an arc lie in one chain.
The arcs whose images lie in the same chain form a *class*. All its arcs have one type. Ring vertices with the same
image are in one class.

```
      Why two classes do not cross: i and i' are in one class, j and j' in another.

      S₀:         j                           T:   P and the path R in the chain of i and i'
              .-------.                            form a circuit C; the images of j and j' are
           i ---- P ---- i'                        on different sides of it; their chain would
              `-------´                            have to cross C, and it cannot.
                  j'
```

**Lemma 5 (consistency).** *Take a word of S and a split.*

> **(S3)** There is a pattern such that swapping any union of its blocks gives a word of S again.

(If k = 0, a swap only renames colours.)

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
> after whose swap the word extends or is known not to be in S. For if the word were in S, one of these new words would be
> in S.

We write **p ~ q** if the arcs of the ring vertices p and q are in one block, and **p ≁ q** if not. **D(p)** is the
block that contains p.

**Lemma 6 (what lies between).** *Let a pattern be given.*

- *(a) The stretch between two joined change edges is a union of blocks. If the two follow each other, the arc between
  them is a block.*
- *(b) Let p ~ q, and take one of the two stretches between them. If exactly one arc lies there, it is a block.*
- *(c) If three arcs X, Y, Z lie there in this order and Y is not in the block of p, then Y is a block and X ∪ Z is a
  block.*

*Proof.* (a) A block lies on one side of each chord. If the two change edges follow each other, one side is a single
arc. For (b) and (c): no chord separates p from q, so each chord has both ends in the stretch or none. (b) There are two
change edges, and they are joined. Use (a). (c) There are four change edges e₁, e₂, e₃, e₄. If e₁e₂ and e₃e₄ were
joined, no chord would separate Y from p. The only other way without crossing is e₁e₄, e₂e₃. Then Y is cut off by e₂e₃;
X and Z are separated from Y by e₂e₃, from the rest by e₁e₄, and by no chord from each other. ∎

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
- ***Fan:** one change edge e, and the k stretches from e to the change edges 1, 3, 5, …, 2k − 1 steps further.*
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
of m this is not the block of A₁, so 1 < i < m. Some chord separates A₁ from A_i. It separates neither A₁ from A_m nor
A_i from A_j. So A₁ and A_m lie on one side of it and A_i and A_j on the other. But their order is A₁, A_i, A_m, A_j, so
the chord would have to have more than two ends. Contradiction. So no block has arcs both among A₁, …, A_m and among
A_{m+1}, …, A_k. As a block has no arcs of the other type either, A_{m+1} ∪ … ∪ A_k is a union of blocks. ∎

*The same swap in another form.* Take a set U of arcs, and replace the arcs of one type in U by all other arcs of this
type. If U is a union of blocks, so is the new set, because the arcs of a block have one type; and its swap gives the
same word but for the names of the two colours of this type. So a family stays good if some of its sets are replaced in
this way, for one type or for both. Some lists do so. In particular one can take the rest of the ring in place of a
stretch.

### 6. Hubs and walks

A *hub* is a vertex h of K that sees no ring vertex. Its neighbours in cyclic order form a circuit, the *rim*. A ring
vertex y is *shared* by two consecutive rim vertices R, R′ if y R R′ is a region. In configuration 21 the hub is 12, and
2 is shared by 13 and 14, 4 by 14 and 15, …, 10 by 17 and 18, 1 by 18 and 13.

**Lemma 8 (rim).** *Let two different ring vertices u and w each be shared by two consecutive rim vertices of a hub h of
degree at least 5. Then their images are different. If they do not follow each other on the ring, Lemma 3 (b) applies to
them.*

*Proof.* Let R₀, R₁, … be the rim in cyclic order, its length n the degree of h. Let u be shared by R_i and R_{i+1}, and
w by R_j and R_{j+1}, where j is reached from i by g steps, 1 ≤ g ≤ n/2 (else exchange u and w). The indices are read
round the rim.

- *g = 1.* Both see R_{i+1}, so their images are different by Lemma 1 (a). If they do not follow each other on the ring,
  there is another neighbour y of R_{i+1} between them, away from h. Take the path u, R_{i+1}, w. On one side is h, on
  the other y. If y is a ring vertex, it is admitted, as it shares R_{i+1} with both.
- *g = 2.* Take the path u, R_{i+1}, R_{i+2}, w. On one side is h. On the other is y, the third corner of the region at
  the edge R_{i+1}R_{i+2} that does not contain h. R_{i+1} has degree at least 5, so y ≠ u, and likewise y ≠ w. If y is
  a ring vertex, it shares R_{i+1} with u and R_{i+2} with w, so it is admitted for Lemma 3 (a) and (b).
- *g ≥ 3.* Then n ≥ 6. Take the path u, R_{i+1}, h, R_{j+1}, w with 4 edges. On one side are the g − 1 ≥ 2 rim vertices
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

*Proof.* Let P_j be the set of colours possible for x_j. If P_{j−1} has two members, then each of the two colours other
than n_j differs from one of them, so P_j consists of these two colours. This gives (c), and (a) because P_j has two
members after the first free step. (b) Step 1 is not free, so n₁ ≠ α, β and n₁ = γ. So the walks go to β and α, and we
repeat the argument. ∎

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
 5. badadadacac  split ab ∣ cd, tail family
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
is a *six*, or a *pair* of neighbouring fives; and each x_j sees in K only h and its two neighbours on the rim. We write
6 for a six and P for a pair, so 66P6 is a row with m = 5. Let v_j be the ring vertex shared by x_j and x_{j+1}, if
there is one. The vertices x_j, x_{j+1} of a pair share a ring vertex too, but this one is their label. So each x_j sees
exactly one ring vertex n_j, its *label*, besides the shared ones at the ends of its unit: the middle one of the three
that a six sees, or the one that the two fives of a pair share. We write n_j also for its colour.

```
        six:   x_{j-1} --- x_j --- x_{j+1}            pair:   x_{j-1} --- x_j --- x_{j+1} --- x_{j+2}
                      \   / | \   /                                  \   /   \   /     \    /
                       v --n_j-- v'                                    v --- n_j ------- v'      (n_{j+1} = n_j)
```

The rest of K is the *front*. The theorems of sections 8, 10 and 11 have a fixed front and any row.

**The configurations.** K is a hub h of degree m + 1 with the rim s, x₁, …, x_m, where x₁, …, x_m is a row of units, and
three more vertices y₁, y₂, y₃, adjacent to each other. The ring is 1, 2, 3, 4, z, and then the ring vertices of the row
from x₁ to x_m; or 1, 2, 3, 4, 5, z and then these. In the first case y₂ is a five and z is the ring vertex 5 (*first
kind*), in the second y₂ is a six and z = 6 (*second kind*).

```
      x_m ------------ s ------------ x₁           h is joined to s and to all of the row.
         \         /  / \  \         /
          \      /   /   \   \      /              First kind: 4 and z = 5 are joined.
             1 --- y₁ --- y₂ --- z
              \   /  \    / \   /                  Second kind: between 4 and z = 6 stands 5,
               \ /    \  /   \ /                   joined to 4, y₂ and z.
                2 ---- y₃ ---- 4
                  \    |    /
                   `-- 3 --´
```

<!-- BEGIN FRONT 2 -->
| Vertex | Its neighbours in cyclic order |
|---|---|
| h | s, x_m, …, x₁ |
| s | h, x₁, z, y₂, y₁, 1, x_m |
| y₁ | s, y₂, y₃, 2, 1 |
| y₂ (first kind) | s, z, 4, y₃, y₁ |
| y₂ (second kind) | s, z, 5, 4, y₃, y₁ |
| y₃ | y₁, y₂, 4, 3, 2 |
| x_j | h, x_{j+1}, its ring vertices, x_{j−1} |
<!-- END FRONT 2 -->

(In the last line x₀ and x_{m+1} are s. x₁ sees z, and x_m sees 1.) Hence n₁ = z + 1, and n_m = r is the last ring
vertex. *(K1) to (K5) hold:* x_j has one run of ring vertices, so have y₁, y₂ and y₃; s has two runs with one member
each.

**Theorem 2** says: *if m ≥ 4 is odd, or if m = 4 and the row contains a pair, K does not appear in T.*

**The merge.** Let B be the set of ring vertices shared by neighbouring units. A = {1, z} ∪ B is one merged set, {2, 4}
the other. The sets J are:

<!-- BEGIN SETS 2 -->
| Merged | J |
|---|---|
| A | h, s, x₁, …, x_m |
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
| z, 4 | different | both see y₂ | | |
| 1, 4 | different | 1, y₁, y₂, 4 | s | y₃ |
| z, 2 | different | z, y₂, y₁, 2 | s | y₃ |
| v, 2 | different | 2, y₁, s, h, x_j, v | y₂, y₃ | x_{j+1}, 1 |
| v, 4 | different | 4, y₂, s, h, x_{j+1}, v | y₁, y₃ | x_j, z |
<!-- END PATHS 2 -->

**The words.** By (S2) S contains a word with one colour, a, on A, and one colour on {2, 4}; as 2 is next to 1, this is
not a, and we call it b. The labels are b, c or d. The vertex 3 is a or, after renaming, c. If 3 = c we speak of a
*c-word*, if 3 = a of an *a-word*. In the second kind 5 is c or d, and for a-words we rename so that 5 = c. In all
tables below h = a, unless something else is said. Where h = a, the x_j form a walk: x_j differs from n_j and from
x_{j−1}, x₁ also differs from s, and x_m differs from s.

> **Rule.** A c-word extends if the walk from b along n₁, …, n_m is not forced to b: take h = a, s = b, y₃ = a, and for y₁, y₂
> the colours c, d in the order for which y₂ ≠ 5 (in the first kind any order).

**8.1 c-words.** Let κ be a c-word for which the walk from b is forced and returns to b. If this walk avoids c, it
alternates between b and d; then all labels are c and m is even. This word (in the second kind: these two words, 5 = c
and 5 = d) is called W and settled first, in 8.2. Otherwise let i be the first time with x_i = c, and Q the ring vertex
with the label n_i. The labels before Q are c; Q is b or d; x_{i−1} is the other one of b, d, call it β; and i < m,
because the walk ends in b.

*How to read the tables.* For a word take the rows whose column "For" fits it. They have one split. For every pattern
take the row whose condition "If" holds. The set in the column "Swap" is a union of blocks then. After the swap the word
extends with the colours given for h, y₃, y₂, y₁, s and the x_j described in the last column, or it is a word of the
kind named.

<!-- BEGIN CASES K -->
| Case | For | Split | If | Swap | h, y₃, y₂, y₁, s | The x_j |
|---|---|---|---|---|---|---|
| K1 | first kind, or 5 = d | ac ∣ bd | 2 ≁ Q | D(2) | a, a, c, b, d | walk from d, end not d |
| K2 | first kind, or 5 = d | ac ∣ bd | 2 ~ Q | D(z) | a, d, a, c, d | d and b in turn from s to x_{i−1}; x_i = β; walk on, end not d |
| K3 | 5 = c | ab ∣ cd | 3 ~ 5 | {4} | a, d, b, c, d | walk from d, end not d |
| K4 | 5 = c | ab ∣ cd | 3 ≁ 5 | D(3) | a c-word with 5 = d, after the exchange of the names c and d | |
<!-- END CASES K -->

*K1.* The ring vertices 4 and, in the second kind, 5 are b or d after the swap, whether or not they are in D(2), so the
colours fit. The labels before Q are still c, and Q is unchanged. So the new walk from d is the old one with b and d
exchanged up to time i − 1, and there it is at the colour of Q: step i is free. By Lemma 9 (a) some walk ends in a
colour other than d.

*K2.* The stretch Z from z to the ring vertex before Q has only the colours a and c, so it is one arc. Between 2 and Q
lie the arc {3}, the arc Y that consists of 4 (and 5), and Z. If 2 ~ 4, then {3} and Z are blocks by Lemma 6 (b); if
not, {3} ∪ Z is a block by Lemma 6 (c). In both cases D(z) consists of Z and perhaps 3. After the swap z and the
vertices of B before Q are c, and the labels before Q are a. So x_j with j < i sees a and c and is b or d; x_i sees c, Q
and h = a, so it is β, and this is not x_{i−1}, because the alternation now starts with s = d and not with b. From β we
go on along n_{i+1}, …, n_m. If the walk from β were forced to d, compare it with the old walk, which goes from c to b,
forced, along the same labels: by Lemma 9 (b) the ends {b, d} would be the starts {c, β}, which is false. So there is a
walk that does not end in d.

*K3.* Between 3 and 5 lies only 4, so {4} is a block. If the walk from d were forced to d, then by Lemma 9 (b), applied
to the starts b and d, all labels would be c and m would be even. This is the word W, which was excluded.

*K4.* The block D(3) contains neither 5 nor any vertex coloured a or b. After the swap 3 = d and 5 = c. This word is
settled: by the rule, as a word W, or by K1 and K2.

**8.2 The words W.** Let m = 4, all labels c. The rows of units with m = 4 that contain a pair are 6P6, P66, 66P and PP.
For each of them the swaps named in its lines are at single arcs that follow each other on the ring, and there are at
least half as many of them as change edges. So for every pattern one of them is a block, by Lemma 7 (window).

<!-- BEGIN CASES W -->
| Row | Split | Swap | Result |
|---|---|---|---|
| 6P6 | ab ∣ cd | {n₁}, {n₂} or {n₄} | rule |
| 6P6 | ab ∣ cd | {z+2} | h = c, s = b, y as in the rule; x = d, a, b, d |
| 6P6 | ab ∣ cd | {z+4} | h = c, s = b, y as in the rule; x = d, b, a, d |
| P66 or PP | ad ∣ bc | the arc of 2 | rule |
| P66 or PP | ad ∣ bc | the arc of z | h = c, s = b, y₃, y₂, y₁ = a, c, d if 5 = d and d, a, c if not; x = a, d, b, d |
| P66 or PP | ad ∣ bc | {n₁} | rule |
| P66 or PP | ad ∣ bc | {z+2} | h = c, s = b, y as in the rule; x = d, a, b, d |
| 66P | ad ∣ bc | {r−1} | h = c, s = b, y as in the rule; x = d, b, a, d |
| 66P | ad ∣ bc | {r} | rule |
| 66P | ad ∣ bc | {1} | h = c, s = b, y₃, y₂, y₁ = d, c, a if 5 = d and a, d, c if not; x = d, b, d, a |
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
the same type and {3} is the only arc between them. In the next table A0 is asked first.

<!-- BEGIN CASES A -->
| Case | For | Split | If | Swap | h, y₃, y₂, y₁, s | The x_j |
|---|---|---|---|---|---|---|
| A0 | all | ac ∣ bd or ad ∣ bc | 2 ~ 4 | {3} | a c-word | |
| A1 | n₁ = c or n_m = c | ac ∣ bd | 2 ≁ 4 | D(2) | a, c, d, b, c | walk from c, end not c |
| A2 | n₁ = b | ad ∣ bc | 2 ≁ 4 ~ n₁ | {z} | a, c, a, d, b | x₁ = c, walk on, end not b |
| A3 | n₁ = b | ad ∣ bc | 4 ≁ 2 ~ n₁ | {3, z} | a, c, a, d, b | x₁ = c, walk on, end not b |
| A4 | n₁ = b | ad ∣ bc | 2 ≁ 4, n₁ ≁ 2, n₁ ≁ 4 | D(n₁) | an a-word with n₁ = c | |
| A5 | second kind, n₁ = d | ab ∣ cd | 5 ~ n₁ | {z} | a, d, a, c, d | x₁ = c, walk on, end not d |
| A6 | second kind, n₁ = d | ab ∣ cd | 5 ≁ n₁ | D(5) | an a-word with n₁ = c, after the exchange of the names c and d | |
<!-- END CASES A -->

*A0.* {3} is a block by Lemma 6 (b), and no c-word is in S. *A1.* After the swap 2 = d, and 1, 3, 4, 5, z have the
colours they had; so the five colours fit. The labels c have stayed c. If n₁ = c, the first step of the walk from c is
free; if n_m = c, no walk ends in c. *A2.* Under ad ∣ bc the only arc between 4 (or 5) and n₁ is {z}. *A3.* Between 2
and n₁ lie the arcs {3}, {4} (or {4, 5}) and {z}; as 2 ≁ 4, the set {3, z} is a block by Lemma 6 (c). In A2 and A3 the
vertex x₁ sees d, b and h = a. *A5.* The only arc between 5 and n₁ is {z}. Here x₁ sees b, d and a. A walk as wanted in
A2, A3 and A5 exists unless

> (1) the walk from c along n₂, …, n_m is forced to n₁.

*First kind.* Here c and d play the same part, since no vertex 5 fixes c. So A1 also settles the words with n₁ = d or
n_m = d. If n₁ = b and n_m = b, then (1) is false, because a walk does not end in the colour of its last label. So every
a-word is settled, and with 8.1 no word that is constant on the merge is in S, against (S2).

*Second kind.* Let κ be an a-word that is not settled yet. Then n₁ is b or d, (1) holds, and n_m ≠ c by A1; moreover n_m
≠ n₁, because n₁ is the end of the walk. So {n₁, n_m} = {b, d}. Also:

> (2) The walk from c along n₁, …, n_m is not forced to c.

If it were, it would be at n_m at time 1 (the colour other than c and n₁). Then the walks along n₂, …, n_m from n_m and
from c would both be forced, with the ends c and n₁. By Lemma 9 (b) the two ends are the two starts, but n₁ ≠ n_m.

Take ac ∣ bd. By A0 we may assume 2 ≁ 4. All labels stand on the ring between 4 and 1, from n₁ to n_m.

<!-- BEGIN CASES B -->
| Case | If | Swap | h, y₃, y₂, y₁, s | The x_j |
|---|---|---|---|---|
| B1 | n_m ≁ 2, n_m ≁ 4, n_m ≁ n₁ | D(n_m) | an a-word with n₁ = n_m | |
| B2 | n_m ≁ 2, and n_m ~ 4 or n_m ~ n₁ | D(2) | a, c, d, b, c | walk from c, end not c |
| B3 | n_m ~ 2 ~ n₁ | {4} | a, c, b, d, c | walk from c, end not c |
| B4 | n_m ~ 2 ≁ n₁ and n₁ = d | {1} | a, c, d, a, b | the walk of (1) |
| B5 | n_m ~ 2 ≁ n₁ and n₁ = b | {1} ∪ D(2) | a, c, d, a, b | walk from b along n₁, …, n_{m−1}, end not d; x_m = d |
<!-- END CASES B -->

*B1.* The new word is an a-word with n₁ = n_m, so (1) fails for it and it is settled by A1 to A6. *B2.* No label is in
D(2): if n_m ~ 4, all labels up to n_m lie between two members of this block and 2 does not; if n_m ~ n₁, the same holds
for the block of n₁. So the labels are unchanged, and by (2) there is a walk. *B3.* The only vertex of type bd between 2
and n₁ is 4, and 4 ≁ 2; so {4} is a block. The labels are unchanged, and by (2) there is a walk. *B4, B5.* The only arc
between n_m and 2 is {1}, so it is a block. After its swap 1 = c. *B4.* Now n₁ = d, n_m = b. In (1) x_m = n₁ = d; it
sees n_m = b, 1 = c and h = a. And x₁ = c differs from s = b. *B5.* Now n₁ = b and n_m = d, and n_m becomes b, while n₁
is unchanged. The first step from b is free, so by Lemma 9 (a) a walk along n₁, …, n_{m−1} can end in a colour other
than d. Then x_m = d sees b, c and a.

*There is no circle:* A6 and A4 lead to A1 or a c-word, B1 to A1 to A6, and c-words lead only to c-words with 5 = d,
which lead nowhere further. So no word that is constant on the merge is in S, against (S2). This proves Theorem 2. ∎

**The nine configurations.** "K" gives the vertices h; s; y₁, y₂, y₃; x₁, …, x_m, and "Ring" the ring vertices that play
the parts of 1, 2, …, r.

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
larger number), and write Q also for this ring vertex. In both theorems below the last ring vertices are *t, p, u, q,
s*, in this order, after the ring vertices of the row; t and u have the colour a, and p has the colour b when we use Q.
The labels after Q are b.

- **(Q1)** *x_Q is the colour of {c, d} other than n_Q, and from there on the walk alternates between c and d.* For the
  end is not b, and along labels b the walk alternates between the other two colours.
- **(Q2)** *If vertices coloured c or d are swapped and Q is not, and the walk from b is forced after the swap too, then
  the new walk agrees with the old one from x_Q on.* For the swap does not change which labels are c or d, so by Lemma
  10 x_Q is not b again, hence the colour of {c, d} other than n_Q; and the labels after Q are b.
- **(Q3)** *Let I be the stretch between Q and q. For the split ab ∣ cd it is one arc.* It consists of the labels after
  Q (colour b), the shared ring vertices after Q (colour a), and t, p, u (colours a, b, a). So if q ~ Q, then I is a
  block, by Lemma 6 (b).

### 10. A five, a seven and a five on the rim: configuration 105

**The configurations.** K is a hub h of degree m + 3 with the rim f, x₁, …, x_m, g, k, where x₁, …, x_m is a row of
units, and two more vertices y and z. f and k are fives, g is a seven, y a six and z a five. The ring is, in order, o,
the ring vertices of the row, t, p, u, q, s; here o is shared by f and x₁, and t by x_m and g.

```
    x_m ------- g ----------- k ----------- f ------- x₁        h is joined to all of this row
      \       / | \         /   \         /   \      /
       \     /  |  \       /     \       /     \    /
        \   /   |   \     /       \     /       \  /
          t --- p --- u-- y ------- z ----------- o
                       \  | \       |            /
                        \ |  \      |           /
                          q ------- s ---------´
```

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

(Here x₀ is f and x_{m+1} is g.) **Theorem 3** says: *if m ≥ 3 is odd, K does not appear in T.*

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

**The words.** B has the colour a. Then q, s and p are not a, and q ≠ s. Let e be the third colour besides a, q and s.

> **Rule.** Give h the colour a. Then y = e, z = q, k = s, g = q, f = e, and g needs p ≠ q. So the word extends if p ≠ q and
> the walk from e along n₁, …, n_m is not forced to q.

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
x_{Q−1} see no vertex of I. x_Q sees n_Q, h, a vertex of I coloured b and, if it is a six, a vertex of B coloured a; so
it is the colour of {c, d} other than n_Q, as before. After Q the x_j see a label a and shared vertices coloured b, so
they alternate between c and d as before, and end in c ≠ g. Before x_Q we need a walk from f = d along n₁, …, n_{Q−1}
that does not end in the colour of x_Q. The old walk from b along the same labels is forced. If the walk from d is not
forced, it can end in two colours, one of them good. If it is forced, or if Q = 1, then by Lemma 9 (b) these labels are
all c, and the walk from d ends in d if Q − 1 is even and in b if it is odd. Only the end d with x_Q = d is bad. Then
the old walk is at d after Q steps, Q is odd, and it alternates between d and c afterwards. As m is odd, m − Q is even,
and it ends in d (**here m odd is used**). But it ends in c, a contradiction.

*E3.* The only arc between p and q is {u}, so it is a block. After its swap y sees c, b, c, and there are two choices
for f. By Lemma 9 (c) there is a walk from one of them that ends in a colour other than g. *E4.* After the swap p = d,
while q, s and B are kept: state I, with d for e. The word extends by the rule or is of state I. *E5.* As E3; after the
swap u = d. *E6.* After the swap p = c. The vertex s is in the arc of its neighbour q, so it is kept. This is state II.

So no word that is constant on the merge is in S, against (S2). This proves Theorem 3. ∎

<!-- BEGIN MEMBERS 3 -->
| Configuration | Row | h; f; x₁, …, x_m; g; k; y; z | Ring from o on |
|---|---|---|---|
| 105 | 666 | 12; 13; 14, 15, 16; 17; 18; 19; 20 | 1 2 3 4 5 6 7 8 9 10 11 |
<!-- END MEMBERS 3 -->

### 11. A five and an eight side by side on the rim: configuration 396

**The configurations.** K is a hub h of degree m + 2 with the rim f, x₁, …, x_m, g, where x₁, …, x_m is a row of units,
and two more vertices w and z. f is a five, g an eight, w and z are fives. The ring is as in section 10; again o is
shared by f and x₁, and t by x_m and g.

```
    x_m ------- g ------------------- f ------- x₁              h is joined to all of this row
      \       / | \  \              / \       /
       \     /  |  \    \          /   \     /                  g is joined to z and to w
        \   /   |   \      \      /     \   /
          t --- p --- u --- z --- w ------- o
                       \   / \   /        /
                        \ /   \ /        /
                         q --- s -------´
```

<!-- BEGIN FRONT 4 -->
| Vertex | Its neighbours in cyclic order |
|---|---|
| h | f, g, x_m, …, x₁ |
| f | h, x₁, o, w, g |
| g | h, f, w, z, u, p, t, x_m |
| w | g, f, o, s, z |
| z | g, w, s, q, u |
| x_j | h, x_{j+1}, its ring vertices, x_{j−1} |
<!-- END FRONT 4 -->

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
| u, o | not adjacent | u, g, f, o | h | w |
| u, v, for v shared by x_{m−1} and x_m | not adjacent | u, g, x_m, v | h | t |
| u, v, for v shared by x_j and x_{j+1}, j ≤ m−2 | not adjacent | u, g, h, x_j, v | x_{j+1}, x_m | f, w |
<!-- END PATHS 4 -->

**The words.** B has the colour a; q, s and p are not a, and q ≠ s; e is the third colour besides a, q and s.

> **Rule.** Give h the colour a. Then z = e, w = q, g = s, f = e, and g needs p ≠ s. So the word extends if p ≠ s and the walk from e along
> n₁, …, n_m is not forced to s.

<!-- BEGIN STATES 4 -->
| State | p, q, s | e | Walk |
|---|---|---|---|
| I | b, c, d | b | from b, forced to d |
| II | b, b, c | d | from d, forced to c |
| III | b, c, b | d | any, but that from b is not forced to c |
| IV | b, c, b | d | from b, forced to c |
<!-- END STATES 4 -->
<!-- BEGIN CASES 4 -->
| Case | State | Split | If | Swap | h, z, w, g, f | The x_j |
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

*G1.* As E1: after the swap q = d, s = c, and the new walk, if it is forced, ends in d ≠ c. *G2.* As E2, with z in place
of y. Now the bad case is this: x_Q = d after an odd number Q of steps. As m is even, m − Q is odd, and the old walk
ends in c (**here m even is used**). But it ends in d. *G3.* {u} is the only arc between p and q. After the swap z sees
c, b, c. If the walk from c were forced to d, then with the forced walk from d and Lemma 9 (b) the labels would all be
b, and, m being even, the walk from d would end in d; but it ends in c. *G4.* After the swap p = d: a word that extends
by the rule, or of state I. *G5.* After the swap u = d, and z sees d, c, b. There is a walk, because that from b is not
forced to c. *G6.* After the swap p = c, and s, in the arc of its neighbour q, is kept: p = q. The word extends by the
rule or is of state II.

*G7.* After the swap q = d, and p = s = b are kept. If the new walk from b is forced, then by (Q2) it agrees with the
old one from x_Q on and ends in c. Exchange the names c and d, so that q = c again: the walk from b is not forced to c.
This is state III. There is no circle, because G5 and G6 lead only to words that extend or are of state II. *G8.* By
(Q3) I is a block. After its swap z sees b, c. As in E2 all x_j can keep the colours of the old walk from b, which ends
in c ≠ d.

So no word that is constant on the merge is in S, against (S2). This proves Theorem 4. ∎

<!-- BEGIN MEMBERS 4 -->
| Configuration | Row | h; f; x₁, …, x_m; g; w; z | Ring from o on |
|---|---|---|---|
| 396 | 6666 | 14; 15; 16, 17, 18, 19; 20; 21; 22 | 1 2 3 4 5 6 7 8 9 10 11 12 13 |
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
   coloured. "Then 13, 12": colour these vertices in this order, each with any colour that is left; one is always left.
   "Walk from x, end not y": the walk along the row that is named, with the labels at the ring vertices named; if there
   is no such walk, the word is left over. "List": the word is left over;
5. *the list* for the words left over. An entry has a word, a split, and a family of Lemma 7. Each line has the ring
   vertices that are swapped, the new word, and a reason why it is not in S: E with colours of the vertices r+1, r+2, …
   of K, or an earlier entry, up to the names of the colours. An entry marked *helper* is not left over by the rule;
   later entries refer to it.

So no entry of the list is in S. The words that are constant on the merge extend or are entries. This contradicts (S2),
and the configuration does not appear in T.

### 13. Two wheels and two relatives: configurations 12, 38 and 82

**Configuration 12.** The hub 10 is a five; around it lie a five, 11, and four sixes. It is configuration 21 with two
sixes fewer.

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
 3. bacacbcbc  split ab ∣ cd, fan (helper)
      5          bacadbcbc  E bcdcad
      5 6 7      bacadadbc  E acdbcd
      5 6 7 8 9  bacadadad  E adbcbc
      4          bacbcbcbc  E bcdada
 4. babacbcbc  split ad ∣ bc, window (helper)
      2          bdbacbcbc  E bacdad
      3          bacacbcbc  entry 3
 5. babacacac  split ab ∣ cd, window
      9          babacacad  E adcbdc
      5 6 7 8 9  babadbdbd  entry 4
      5          babadacac  E acdcbd
```
<!-- END LIST 12 -->

**Configurations 82 and 38.** Again a hub with a rim: a seven, two fives, and three sixes for 82, two for 38. Behind the
seven and one of the fives there is one more five.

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
 3. cacadababcb  split ab ∣ cd, tail family
      3 5 10         cadacababdb  E adbcbdca
      5 10           cacacababdb  E adbdbdca
      10             cacadababdb  E abdbcdca
      11             cacadababca  entry 2
 4. cabadacabca  split ac ∣ bd, window (helper)
      6 7 8          cabadcacbca  E cdbdbdab
      9              cabadacadca  E cabdbdbd
      1 2 10 11      acbadacabac  E adbdbdcb
 5. cabadacabcb  split ab ∣ cd, tail family
      5 7 10         cabacadabdb  E adbcdbca
      7 10           cabadadabdb  E adbdcbca
      10             cabadacabdb  E adbcbdca
      11             cabadacabca  entry 4
 6. cadadadabad  split ab ∣ cd, tail family (helper)
      3 5 7          cacacacabad  E cadbdbdb
      5 7            cadacacabad  E cadbdbdb
      7              cadadacabad  E adbcbdcb
      8 9 10         cadadadbabd  E abdcbcda
 7. cababababab  split ac ∣ bd, tail family
      3 5 7 9        cadadadadab  E abdbcbcd
      5 7 9          cabadadadab  E dabcbcbd
      7 9            cababadadab  E abdcdbcd
      9              cabababadab  entry 6
      10             cababababcb  E abdcdcda
 8. cabadadabab  split ac ∣ bd, tail family
      3 5 7 9        cadababadab  E abdbcdcd
      5 7 9          cabababadab  entry 6
      7 9            cabadabadab  E dabcbcbd
      9              cabadadadab  E dabcbcbd
      10             cabadadabcb  E abdcbcda
```
<!-- END LIST 82 -->

If 10 = d, the vertices 13 and 14 have the colours b and d in either order, so by Lemma 9 (c) there is always a walk as
wanted.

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
 5. cabababcb  split ac ∣ bd, fan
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
 1. abababac  split ac ∣ bd, fan
      6              ababadac  E dcbcb
      3 4 5          abcdcbac  E dbacb
      5              ababcbac  E cdadb
 2. acabacac  split ab ∣ cd, fan (helper)
      7              acabacbc  E bcdad
      2 3 4 5 6      adbabdac  E cdabd
      6              acabadac  E dcbcb
 3. abcbadad  split ac ∣ bd, tail family (helper)
      4              abcdadad  E dbcbc
      2 4 5 6 8      adcdcbab  E badcd
      2 4 5 6 7 8    adcdcbcb  E badad
      3              ababadad  E dcbcb
 4. abcbcbad  split ac ∣ bd, tail family (helper)
      3              ababcbad  E cdadb
      2 6 8          adcbcdab  E bdacd
      2 8            adcbcbab  E badcd
      2              adcbcbad  E bdadc
 5. abcbcdab  split ac ∣ bd, window (helper)
      8              abcbcdad  E dabcb
      2 3 4 5 6 7 8  adadabcd  E cbdab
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
11. abababab  split ac ∣ bd, fan
      5              ababcbab  entry 10
      5 6 7          ababcdcb  E cdabd
      2 3 4          adcdabab  entry 3
      4              abadabab  entry 2
```
<!-- END LIST 24 -->

*Configuration 27.* A seven, 10; around it 11, 12, 13, three fives, and the six 14; and one more five, 15, behind 13 and
14.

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
 1. acacabcbc  split ab ∣ cd, tail family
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
 4. adacabcbc  split ab ∣ cd, tail family
      8      adacabcac  E cbdabd
      2 4 7  acadabdbc  E bcdadc
      4 7    adadabdbc  E bcdadc
      7      adacabdbc  E bdcadc
 5. abababadc  split ac ∣ bd, tail family (helper)
      5      ababcbadc  E cdadbc
      2 4 8  adadababc  E bcdadc
      2 4    adadabadc  E cbdabc
      4      abadabadc  E cbdabc
 6. abababcac  split ad ∣ bc, tail family (helper)
      5      ababdbcac  E dcacbd
      2 4 9  acacabcab  E bdcacd
      2 4    acacabcac  E dbcabd
      4      abacabcac  E cbdabd
 7. ababcbdbc  split ad ∣ bc, window (helper)
      2      acabcbdbc  E bdacda
      3      abdbcbdbc  E cadadc
      4 5 6  abacbcdbc  E cdabda
 8. adababadc  split ac ∣ bd, tail family (helper)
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
11. ababababc  split ac ∣ bd, tail family
      7      abababcbc  entry 10
      2 4 6  adadadabc  entry 5
      4 6    abadadabc  entry 8
      6      ababadabc  E cdbadc
```
<!-- END LIST 27 -->

*Configuration 48.* The hub 11 is a five, with the rim 12, 13, 14, 15, 16; 17 is a five behind 15 and 16.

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
      2 3 4 5 6 7 8 9 10  bcdcdcdcac  E cdbabad
      2                   bcbababaca  E badcdcb
 2. babacababa  split ac ∣ bd, tail family
      10                  babacababc  E bdcdcad
      3 7 9               badacadada  E acbdbdc
      7 9                 babacadada  E acdbcdb
      9                   babacabada  E adcbdcb
 3. bacabababa  split ad ∣ bc, tail family
      10                  bacabababd  E bcdcdac
      3 5 7 9             babacacaca  E adcbdcb
      5 7 9               bacacacaca  E adbdbcd
      7 9                 bacabacaca  E adbcbcd
      9                   bacababaca  E adbcdcb
 4. bacadababa  split ad ∣ bc, tail family
      10                  bacadababd  E bcdcdac
      3 7 9               babadacaca  E adcbdcb
      7 9                 bacadacaca  E adbcbcd
      9                   bacadabaca  E adbcdcb
 5. bababababa  split ad ∣ bc, tail family
      10                  bababababd  E bcdcdac
      3 5 7 9             bacacacaca  E adbdbcd
      5 7 9               babacacaca  E adcbdcb
      7 9                 bababacaca  E adcdbcd
      9                   babababaca  entry 1
 6. babdbdcabc  split ad ∣ bc, tail family (helper)
      2                   bdbdbdcabc  E dcacbad
      2 3 4 6 8           bdcabacdbc  E acbcbda
      2 3 4 5 6 8         bdcacacdbc  E acbdbda
      2 3 4 5 6 7 8       bdcacabdbc  E acbdcda
 7. bacacababc  split ad ∣ bc, fan (helper)
      8                   bacacabdbc  E acbdcda
      3 4 5 6 7           babdbdcabc  entry 6
      5 6 7               bacabdcabc  E dcbcbad
      7                   bacacacabc  E cdbdbad
 8. bacacababa  split ac ∣ bd, window
      9                   bacacabada  E acbdcdb
      10                  bacacababc  entry 7
      2 3 4 5 6 7 8 9 10  bcacacdcdc  E cabdadb
```
<!-- END LIST 48 -->

*Configuration 350.* An eight, 12; around it lie the three fives 13, 14, 15 on one side, and on the other 16, 17 and 18.
The hub is the five 17, with the rim 12, 16, 19, 20, 18. The first row of the paths is used in later ones: 4 is counted
for the pair 2, 5.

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
11. abcabababab  split ad ∣ bc, tail family
      5 7 9 11     abcacacacac  E cdbddabbd
      7 9 11       abcabacacac  E cdbddabbd
      9 11         abcababacac  E cdbddabcd
      11           abcabababac  E cdbddabcd
      1            dbcabababab  E badcdaccd
12. abcdbadadad  split ac ∣ bd, tail family
      4 5 7 9 11   abcbdababab  E bdacdaccd
      7 9 11       abcdbababab  E bdacdaccd
      9 11         abcdbadabab  E bdaccacbd
      11           abcdbadadab  E bdaccadbc
      1            cbcdbadadad  E dabccabbc
```
<!-- END LIST 350 -->

In the rule 17 has the colour a, and 16, 19, 20, 18 form a walk that starts and ends at 12; "row" means these four.

### 15. An eight with two fives behind it: configurations 383 and 344

**The configurations.** K is a hub h with the rim u, w, f, x₁, …, x_m; u is an eight, w and f are fives, x₁, …, x_m are
sixes. Behind the edge uw lies a five z, and behind the edge uz a five z₂. The ring is, in order, q, the shared ring
vertex of f and x₁, the ring vertices of the row, t, p, g, q₂, y; here t is shared by x_m and u.

<!-- BEGIN FRONT 5 -->
| Vertex | Its neighbours in cyclic order |
|---|---|
| h | f, w, u, x_m, …, x₁ |
| u | h, w, z, z₂, g, p, t, x_m |
| w | h, f, q, z, u |
| f | h, x₁, o, q, w |
| z | u, w, q, y, z₂ |
| z₂ | u, z, y, q₂, g |
| x_j | h, x_{j+1}, its ring vertices, x_{j−1} |
<!-- END FRONT 5 -->

(o is the ring vertex shared by f and x₁.)

<!-- BEGIN MEMBERS 5 -->
| Configuration | Row | h; u; w; f; x₁, …, x_m; z; z₂ | Ring from q on |
|---|---|---|---|
| 383 | 666 | 13; 19; 14; 15; 16, 17, 18; 20; 21 | 1 2 3 4 5 6 7 8 9 10 11 12 |
| 344 | 66 | 15; 11; 14; 17; 18, 16; 13; 12 | 6 7 8 9 10 1 2 3 4 5 |
<!-- END MEMBERS 5 -->

**The merge.** B is the set of ring vertices shared by neighbours among f, x₁, …, x_m, u, so it contains o and t. B ∪
{g} is one merged set, {q, q₂} the other. In numbers, with the lists of neighbours, the sets J, and the pairs that Lemma
8 does not settle (q is shared by w and f):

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

**The words.** B and g have the colour a, and q and q₂ the colour b. The vertex y is a or, after renaming, c; p is b, c
or d. The hub has always the colour a. For words of the first two rows of the next table it is said at once how they
extend.

<!-- BEGIN RULES 5 -->
| Words | h, u, w, z, z₂, f | The x_j |
|---|---|---|
| p ≠ b, y = a | a, b, c, d, c, d or a, b, d, c, d, c | walk from f, end not u |
| p ≠ b, y = c | a, b, c, a, d, d or a, b, d, a, d, c | walk from f, end not u |
| p = b, y = c | a, c, d, a, d, c | walk from f, end not u |
<!-- END RULES 5 -->

In the first two rows f can be chosen from two colours, so by Lemma 9 (c) such a word always extends. A word of the
third row, a *c-word*, extends unless its labels force the walk from c to c. There remain the words with p = b and y =
a, the *a-words*.

<!-- BEGIN CASES 5 -->
| Case | Split | If | Swap | h, u, w, z, z₂, f | The x_j |
|---|---|---|---|---|---|
| D1 | ac ∣ bd | p ≁ q and p ≁ q₂ | D(p) | a word with p ≠ b | |
| D2 | ac ∣ bd | q ~ p ~ q₂ | {y} | a c-word with the same labels | |
| D3 | ac ∣ bd | q ≁ p ~ q₂ | D(p) | a, b, c, d, c, d | walk from f, end not u |
| D4 | ac ∣ bd | q ~ p ≁ q₂ | {g, y} ∪ {q₂} | a, d, c, a, b, d | walk from f, end not u |
<!-- END CASES 5 -->

*D1.* p = d now, while q, q₂ and y are kept. *D2.* {y} is the only arc between q₂ and q. *D3.* Now p = q₂ = d and q = b.
*D4.* Between p and q lie {g}, {q₂}, {y}. By Lemma 6 (c) {q₂} and {g, y} are blocks. After the swap g = y = c and q₂ =
d.

So an a-word with the labels n₁, …, n_m is settled unless one of three things holds: the labels force c to c (D2, if the
c-word is not settled); after the swap in D3, which changes only labels b and d into each other, they force d to b; or
they force d to d (D4). Instead of ac ∣ bd one can take ad ∣ bc, which is the same with the names c and d exchanged. An
a-word is left over only if both ways fail. With two or three labels all this is written out quickly:

<!-- BEGIN LEFT 5 -->
| Configuration | c is forced to c | d to d | d to b | c-words left over | a-words left over |
|---|---|---|---|---|---|
| 383 | bcd, dcb | bdc, cdb | bbc, ccc, cdd | bcd, dcb | bcd, cbd, cdb |
| 344 | bb, dd | bb, cc | bd | bb, dd | bb, cc |
<!-- END LEFT 5 -->

(Of two a-words that differ by the exchange of c and d only one is named.) They are entries of these lists, which are
read as section 12 says.

*Configuration 383.*

<!-- BEGIN LIST 383 -->
```
 1. bacadabababa  split ac ∣ bd, tail family
      12                      bacadabababc  E adcbcdcad
      5 7 9 11                bacabadadada  E dacbcbcdb
      7 9 11                  bacadadadada  E dacbcbcdb
      9 11                    bacadabadada  E acdbcdbdc
      11                      bacadababada  E bacdcdcdb
 2. bacabadababa  split ad ∣ bc, tail family
      12                      bacabadababd  E acdbcbdac
      3 5 9 11                babacadacaca  E badcdcdcb
      5 9 11                  bacacadacaca  E cadbdbdcb
      9 11                    bacabadacaca  E cadbdbdcb
      11                      bacabadabaca  E dacbcbcdb
 3. babacadababa  split ad ∣ bc, tail family
      12                      babacadababd  E acdcbcdac
      3 5 9 11                bacabadacaca  E cadbdbdcb
      5 9 11                  bababadacaca  E badcdcdcb
      9 11                    babacadacaca  E badcdcdcb
      11                      babacadabaca  E badcdcdcb
 4. babacadababc  split ac ∣ bd, fan
      12                      babacadababa  entry 3
      3 4 5 6 7 8 9 10 11     badcacbcdcdc  E cadbdabda
      7 8 9 10 11             babacabcdcdc  E acdcbdbda
      9 10 11                 babacadadcdc  E acdcbcbda
      11                      babacadabadc  E acdcbcdab
 5. badbcbababac  split ad ∣ bc, window (helper)
      10                      badbcbabacac  E bcdcacdab
      11                      badbcbababdc  E badcadcda
      2 3 4 5 6 7 8 9 10 11   bdacbcdcdcdc  E dcababadb
      2 3                     bdabcbababac  E bdacadcad
 6. badacabababc  split ab ∣ cd, window
      12                      badacabababd  E acdbdcdac
      3 4 5 6 7 8 9 10 11 12  bacbdbababad  entry 5
      3                       bacacabababc  E adcdbdcad
```
<!-- END LIST 383 -->

*Configuration 344.* Its row 18, 16 has the labels at 8 and 10; t, p, g, q₂, y, q are 1, 2, 3, 4, 5, 6.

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
 4. acabacadad  split ab ∣ cd, tail family (helper)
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

*The two families of their own* in this list are not among those of Lemma 7. All ring vertices of entry 2 are single
arcs for ac ∣ bd. If 4, 5 or 6 is a block, its swap is in the list. Otherwise 5 is in one block with 1 or 9 only (if 5 ~
3 or 5 ~ 7, then 4 or 6 would be a block). If 5 ~ 1, then 2, 3, 4 lie between them, and since 4 is not a block, {2, 4}
is one, by Lemma 6 (c). If 5 ≁ 1, then {5, 9} is a block and separates 6, 7, 8 from the others, and {2, 4, 10} is a
union of blocks; so {2, 4, 5, 9, 10} is a union of blocks. For entry 3 the arcs are {1}, {2}, {3}, {4}, {5, 6}, {7, 8},
{9}, {10}. If 3 or 4 is a block, its swap is in the list. Otherwise 4 is in one block with {7, 8} or 10, not with 2
(then 3 would be a block). If 4 ~ 10, then {5, 6} and 9 are separated from 1 and 3, so {5, 6, 9} is a union of blocks.
If 4 ~ 7 but not 4 ~ 10, then {5, 6} is a block, and so is {4, 7, 8}; so {4, 5, 6, 7, 8} is a union of blocks.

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
  the swaps is at a union of blocks. For 21 also the picture, the five walks, and the table with all patterns.
- *Theorems 2, 3, 4.* For every row of units with at most 13 ring vertices the configuration is built from the table of
  its front; then (K1) to (K5), the sets J, the paths, and for every word that is constant on the merge and every
  pattern the table of cases: exactly one case holds, the swap is a union of blocks, the colours fit on all of K, a word
  that is named instead is of the kind named, and the references do not run in a circle. Every row of every table is
  used. These are 57 configurations and 106095 pairs of a word and a pattern. With `15` behind the command it does the
  same up to 15 ring vertices (121 configurations, 1497370 pairs, about two minutes). The eleven members named here are
  those of the file, with the numbers given.
- *Section 15:* all words of 383 and 344, and the table of what is left over.
- *Lemmas 6, 7, 9 and 10* for all patterns with up to 14 change edges and up to 7 labels.
- *Verdict without these proofs:* for each of the 21 single Kempe steps with patterns settle every word that is constant
  on the merge, and the checker of Stage 1 finds the configuration D-reducible.

The second program has second ways, by other programs of this repository, and damage tests:

- *Second ways.* The ten lists, line by line, for all patterns and for all divisions of the arcs into classes, with the
  merges tested by Lemma C of L004, and the printed paths; the tables of Theorem 2 and its nine members are cell by cell
  those of the draft L014, which `src/check_two_fronts.py` follows; the members of sections 10, 11 and 15 are built in
  another way; for the 25 members of Theorems 2 to 4 with at most 11 ring vertices single Kempe steps settle every word
  without the tables. For sizes that the theorems leave out (the row 6666 and m = 6 in Theorem 2, m = 4 in Theorem 3, m
  = 3 and 5 in Theorem 4) the tables fail, as they should.
- *Damage.* 11 false changes of the program are noticed. Of 11474 changes of one number, letter, name or sign, or of a
  whole line, in this text 11384 are refused; the other 90 leave a true statement, for instance another vertex that
  counts in Lemma 3, and the reason is given for each.

**Not checked by any program,** so by hand only: (∗) is quoted; the definitions, and that they are RSST's; Lemmas 1 to
10 as general statements; the wording of (S1), (S2) and (S3); the reasons given in the cases; the examples in words; the
two families of their own in section 15 as an argument (that they serve for every pattern is checked); all pictures but
that of 21; Theorems 2, 3 and 4 for more ring vertices. A false change there is accepted.

Result: passed, 2026-12-25.

## Record

**Prior work.** The reducing contraction, and Kempe chains with patterns, are classical (Birkhoff; RSST), and no novelty
is claimed for the lemmas of Part I. That all 633 configurations are reducible is a result of RSST. The public
repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence; its pages name Jeff Patti, with
an AI assistant, as authors) states that many families are reducible for every size from some size on, and reports this
as checked by the Lean kernel. Ten of the 21 belong to families treated there: 12 and 48 to F12, 21 to F21 and F98, 24
to Fan3 and Heptagon, 27 to Heptagon and HexFan, 38 and 344 to HexTail, 82 and 383 to F19, 396 to F21. Whether these
small members are within the range of the statements there was not looked up. 12 and 21 are also wheels with one single
five; for a hub of even degree, so for 21, that repository credits this to Winn (1938), and has a theorem on such wheels
itself (`Wheels.reducible_one`). The other eleven are in none of the 17 families of the note
[outside-families.md](../notes/outside-families.md); that says nothing about other pages there. Nothing of that
repository was built or judged here, and the papers of Birkhoff and Winn were not opened. What is added here are proofs
that can be followed by hand.

**Sources in this repository.** Lemmas 1 to 6 are those of the draft [L021](../notes/draft-L021-one-foundation.md).
Theorem 2 is Theorem T of the draft [L014](../notes/draft-L014-two-fronts-and-tables.md), section 2; Theorems 3 and 4
are Theorems E and G of [L011](../notes/draft-L011-hubs.md). Section 15 is Theorem D of
[L010](../notes/draft-L010-merge-and-walk.md), and the lists of 24, 27, 48, 344 and 383 are from there, written with the
names of the colours that the rules use. In these drafts are the history of the search and what was tried and failed.
Readers besides the writers have gone through L010, L011, L014 and L021, two or three each, and refuted none of these
theorems.

**Different from the drafts,** and so read by nobody but the writer:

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

**Length.** Part I has about 49 thousand characters, Part II 12 and Part III 34, with pictures, tables and lists; the
other proposal has 60 in all. So Part I is meant for one sitting and the other two for a second. Theorems 2, 3 and 4 and
the cases D1 to D4 are proofs in words for tables of cases; the lists have 288 lines together, 19 of them in Part I.

<!-- BEGIN ADOPTION -->
## What adopting this would take

This section and the box at the head go when the file is adopted. The collaborator would have to

1. read the text, or Part I alone, and compare with RSST's paper what is quoted: (2.1), and the words "configuration",
   "free completion" and "appears" in section 2 (nobody here opened the paper for this text);
2. move the file to `lemmas/L023-short-walks.md` (L007 to L022 are names of drafts, and the other proposal asks for
   L022; the program finds any `lemmas/L*-short-walks.md`), put the number into the title, set the status to "checked",
   delete this section and the box, and mend what "Covers", "Status" and "Record" say about adoption and about who has
   read it;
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

None of these steps was tried on a copy.
<!-- END ADOPTION -->
