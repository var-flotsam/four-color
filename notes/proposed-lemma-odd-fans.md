# PROPOSAL — A hub with an odd number of fives, and HexTail with an even hub

<!-- BEGIN BOX -->
> **This is a proposal. Nothing in it is adopted, and nothing in it is counted.** Coverage is decided in `lemmas/` by
> the collaborator and is 7 of 633 now; this file does not change that. It is written so that it can be moved into
> `lemmas/` as it is, without this box. To adopt it the collaborator would have to
>
> 1. read it, and compare the two quoted statements of RSST, (2.1) and (3.3), with the paper (nobody here opened it for
>    this text);
> 2. move the file to `lemmas/L021-odd-fans.md` (L007 to L020 are names of drafts; the program finds any
>    `lemmas/L*-odd-fans.md`), put the number into the title, set the status to "checked", and delete this box and the
>    sentence in brackets under "Covers";
> 3. add a row to the index in `lemmas/README.md`; its last cell has to begin "configurations 324, 344 and 622 (",
>    because 2 and 8 are covered already;
> 4. change `README.md`: coverage from 7 to 10, "Covered so far", and the certificate lines still unread from
>    1,274,780,385 to 1,274,664,727 (`results/stage2_closure.csv`; the line below it, an estimate, was not computed
>    again);
> 5. in `src/make_overview.py` add the number to `ADOPTED`, take steps 1 and 3 out of the list in `steps` (they would
>    bring nothing new, and the program refuses such a step), mend the sentences of its section 6 that name steps by
>    number or this file, and run it; in `src/test_overview.py` leave out the new number where the adopted lemmas are
>    compared with the files in `lemmas/certificates/` (this proof has no such file);
> 6. mend the links to this file in the heads of the drafts L016 and L019, and write the entry in `notes/log.md`.
>
> Steps 2, 3 and 5 but for the sentences were tried on a copy: the programs then pass, and count 10 of 633.
<!-- END BOX -->

**Status:** draft (hand proofs for every size; the finite steps are read from this text and followed by a program, see
"Check"; this arrangement has been read by nobody but its writer; not formalized)

**What it rests on.** The statement (2.1) of Robertson, Sanders, Seymour and Thomas (RSST), *The Four-Colour Theorem*,
J. Combin. Theory Ser. B 70 (1997); for Theorem B also their (3.3), as [L004](../lemmas/L004-counting-relations.md)
quotes both; and the usual facts about curves in the plane. Everything else is proved here.

## Statement

A *graph* has vertices and edges; an edge joins two vertices, which are then *adjacent*, or *neighbours*. The *degree*
of a vertex is the number of edges at it. A *five* is a vertex of degree 5. A *4-colouring* gives each vertex one of the
colours a, b, c, d so that neighbours have different colours. A *plane* graph is drawn in the plane without crossings, a
*planar* graph can be drawn so. A *minimal counterexample* T is a plane graph without *loops* (edges from a vertex to
itself) that has no 4-colouring and has as few vertices plus edges as possible.

**Theorem A.** *Let k ≥ 3 be odd. No minimal counterexample has a vertex h of degree k + 3 with k consecutive neighbours
of degree 5.*

We call this configuration *Fan(k)*, and h its *hub*. (If one of the configurations 2, 324, 622 appears in T in the
sense of RSST, T has such a vertex h.)

**Theorem B.** *Let N ≥ 6 be even. The configuration HexTail with hub N (drawn in section 2) does not appear in a
minimal counterexample.*

## Covers

RSST configuration numbers: 2, 324, 622 (Theorem A, k = 3, 5, 7) and 8, 344 (Theorem B, N = 6, 8).

(While this file is in `notes/` it covers nothing. 2 and 8 are covered already, by L003 and L005.)

## Proof

**The plan,** for both theorems. Suppose the configuration K is in T. Take K out; a circuit of vertices around the hole
remains, the *ring*. Let S be the set of colourings of the ring that come from 4-colourings of the rest.

- *No colouring in S can be continued into K,* or T would have a 4-colouring.
- *S contains a colouring of a special form,* because a smaller graph has a 4-colouring (section 4).
- *S is closed under certain exchanges of colours* (section 5).

We show that such exchanges lead from every colouring of the special form to one that can be continued into K. So there
is no T. Sections 1 to 5 are for both theorems, section 6 is the smallest case in full, section 7 prepares the general
case, sections 8 and 9 are the two proofs.

### 1. What is known about T

A *circuit* is a closed path without repeated vertices. It cuts the plane into two *sides*, an inner and an outer one. A
*region* is a piece into which the whole drawing cuts the plane. RSST's (2.1), with their definition written out, says:

> **(∗)** T is a *triangulation*: every region, the outer one too, is bounded by a circuit of 3 edges. If a circuit of T
> has at most 4 edges, one of its sides contains no vertex. If it has 5 edges, one of its sides contains at most one
> vertex.

- *T has no two edges with the same ends.* They would form a circuit with 2 edges, and one side of it would contain no
  vertex. All edges in that side would join the same two ends (there are no loops) and cut it into regions with 2 edges,
  but every region has 3.
- *A circuit with 3 edges bounds a region.* One side has no vertex, and an edge inside it would be a second edge between
  two vertices of the circuit.
- So the neighbours of a vertex z are all different; two that follow each other in the *cyclic order* around z are
  adjacent, and form a region with z.
- **(Sides)** *Walk along a circuit C. An edge at a vertex z of C that is not in C lies left or right of C in the cyclic
  order around z. It does not cross C. So its other end is on the left or right side of C accordingly, or on C.*

### 2. The two configurations

**Fan(k).** The neighbours of h in cyclic order are p, q, t, v₁, …, v_k, where the vᵢ are fives. Put v₀ = t and
v_{k+1} = p. Here is Fan(5); h is joined to every vertex of the row from t to p, and to q.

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

K is the set of h, v₁, …, v_k, and the ring is p q t x₀ x₁ … x_k. The lists of neighbours in cyclic order are

> h: p, q, t, v₁, …, v_k; vᵢ: h, vᵢ₋₁, xᵢ₋₁, xᵢ, vᵢ₊₁.

Section 3 shows that these xᵢ exist in T and are different.

**HexTail.** Let N = 6 + 2m, m ≥ 0. K consists of the hub h, of x, y, z, w, u, and of the fives f₁, …, f₂ₘ; the ring is
1, 2, …, r with r = 8 + 2m. Here is m = 1, configuration 344. For m = 0, configuration 8, leave out f₁, f₂, 9, 10 and
join u and 8 to 1.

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

<!-- BEGIN END -->
| vertex | neighbours in cyclic order |
|---|---|
| x | h, 3, 4, 5, z, y |
| y | z, w, u, h, x |
| z | x, 5, 6, 7, w, y |
| w | z, 7, 8, u, y |
| u | f₁, h, y, w, 8 |
| h | 1, 2, 3, x, y, u, f₁, …, f₂ₘ |
<!-- END END -->

The list of fᵢ is h, fᵢ₋₁, 7 + i, 8 + i, fᵢ₊₁, where f₀ = u and f₂ₘ₊₁ = 1. For m = 0 the "f₁" in the list of u is the
ring vertex 1, and there are no fᵢ in the list of h.

*When HexTail appears in T,* RSST's (3.3) gives the following (L004, section on Lemma C, writes out why; it needs K to
be a configuration in the sense of RSST, see the end of this section). The vertices of K are different vertices of T.
Every ring number j names a vertex of T that is not in K; we call it j too. Around each vertex of K the neighbours in T,
in cyclic order, are those in its list (if need be, for the mirror image of T). *Two ring numbers could still name the
same vertex;* section 3 excludes this. But two in the list of one vertex of K are different, by section 1.

*HexTail is a configuration for every m:* every vertex of K has at least 5 neighbours, its ring neighbours follow each
other around it, and K stays connected without any one of its vertices. For m = 0 one checks the lists. For larger m
only fives are added, and h gets more neighbours. Without a vertex other than h the remaining fᵢ hang on h; without h
they form a path that begins at u.

### 3. Vertices that are different, and vertices that are not adjacent

All proofs here have one idea: if two vertices were equal or adjacent, there would be a circuit with at most 5 edges and
too many vertices on both sides, against (∗).

```
              h                      Lemma 1 (b): if y1 and y4 were the same vertex,
        /   /   \   \                then y1, g2, h, g4 would be a circuit with 4 edges,
      g1  g2 -g3- g4  g5             with g3 on one side and g1 on the other.
            \     /
            y1 = y4
```

**Lemma 1 (a row of fives).** *Let g₀, g₁, …, g_{n+1} be consecutive neighbours of a vertex h of T, all different, where
n ≥ 1 and g₁, …, g_n are fives. For 0 ≤ i ≤ n let yᵢ be the third vertex of the region at the edge gᵢgᵢ₊₁ that does not
contain h. Then the neighbours of gᵢ in cyclic order, 1 ≤ i ≤ n, are h, gᵢ₋₁, yᵢ₋₁, yᵢ, gᵢ₊₁, and*

- *(a) no yᵢ is h or a neighbour of h;*
- *(b) y₀, …, y_n are different;*
- *(c) if j ≥ i + 2, then yᵢ and yⱼ are not adjacent.*

*Proof.* Around gᵢ the vertices gᵢ₋₁, h, gᵢ₊₁ follow each other, because of the regions h gᵢ₋₁ gᵢ and h gᵢ gᵢ₊₁. There
are two more neighbours. The one next to gᵢ₋₁ is yᵢ₋₁, the one next to gᵢ₊₁ is yᵢ. The five are different.

(a) yᵢ is in the list of some gⱼ, 1 ≤ j ≤ n. So it is not h. If it were a neighbour of h, then h gⱼ yᵢ would be a
circuit with 3 edges, so a region, and yᵢ would be next to h around gⱼ. But the two vertices next to h there are gⱼ₋₁
and gⱼ₊₁.

(b) Suppose yᵢ = yⱼ, i < j.
- *j = i + 1.* Both are in the list of gⱼ, where all are different.
- *j = i + 2.* Then yᵢ is adjacent to gᵢ₊₁ and gᵢ₊₂, so it forms a region with them, and is next to gᵢ₊₂ around gᵢ₊₁.
  But there h and yᵢ₊₁ are next to gᵢ₊₂.
- *j ≥ i + 3.* Then yᵢ, gᵢ₊₁, h, gⱼ is a circuit with 4 edges. By (Sides) at h, gᵢ₊₂ and g₀ are on different sides; by
  (a) they are not on the circuit. This contradicts (∗).

(c) Suppose yᵢ and yⱼ are adjacent.
- *j = i + 2.* Then yᵢ, gᵢ₊₁, gᵢ₊₂, yⱼ is a circuit with 4 edges. By (Sides) at gᵢ₊₁, yᵢ₊₁ and h are on different sides;
  by (a) and (b) they are not on the circuit. This contradicts (∗).
- *j ≥ i + 3.* Then yᵢ, gᵢ₊₁, h, gⱼ, yⱼ is a circuit with 5 edges. On one side are gᵢ₊₂ and yᵢ₊₁ (both between yᵢ and h
  around gᵢ₊₁), on the other g₀ and g_{n+1} (both on the other side of h). By (a) and (b) none is on the circuit, and
  they are different. This contradicts (∗). ∎

**For Fan(k)** take gᵢ = vᵢ, n = k, and xᵢ = yᵢ. So the lists in section 2 are right, and p, q, t, x₀, …, x_k are k + 4
different vertices outside K: p, q, t are neighbours of h, and the xᵢ are not, by (a).

**For HexTail** with m ≥ 1 take gᵢ = fᵢ, so g₀ = u, g_{n+1} = 1, n = 2m; then yᵢ = 8 + i. The rest needs one more lemma.

**Lemma 2 (paths).** *Let P be a path with d edges in the drawing of HexTail, from one ring vertex to another, with all
other vertices of P in K. On each side of P count vertices of K and ring vertices that are neighbours of a vertex of P
in K.*

1. *Let 3 ≤ d ≤ 5, and let the counted ring vertices be known to differ in T from one end of P. If at least one vertex
   is counted on each side, for d = 5 at least two, then the ends of P are different in T.*
2. *Let 2 ≤ d ≤ 4, and let all ring vertices be different in T. If at least one vertex is counted on each side, for
   d = 4 at least two, then the ends of P are not adjacent in T.*

*(Two ring vertices counted on one side have to be different in T.)*

*Proof.* If the ends were equal (1) or adjacent (2), P would become a circuit C of T with d, or d + 1, edges, so at
most 5. Its vertices are those of P in K and the ends. So no counted vertex is on C; in (1) the ends are one vertex,
from which the counted ring vertices differ. The cyclic order around the vertices of P in K is that of the lists. So by
(Sides) the vertices counted on the two sides of P are on the two sides of C. This contradicts (∗). ∎

**Lemma 3.** *If HexTail appears in T, then all ring vertices are different, and no two of 4, 8, 10, 12, …, r are
adjacent.*

*Proof.* Two ring vertices with a common neighbour in K are different. This settles 1, 2, 3 (at h), 3, 4, 5 (at x), 5,
6, 7 (at z), 7, 8 (at w), and 8, 1 if m = 0 (at u). If m ≥ 1, Lemma 1 (a) shows that 8, 9, …, r are different from 1, 2,
3, and (b) that they are different from each other. The other pairs follow from Lemma 2, part 1, with these paths; here
i = 1, …, 2m.

<!-- BEGIN RING -->
| one of | one of | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1, 2 | 4 | h, x | 3 | u |
| 1, 2 | 5, 6, 7 | h, y, z | x | u |
| 2 | 8 | h, u | w | 1 |
| 3, 4 | 6, 7 | x, z | 5 | h |
| 3, 4, 5 | 8 | x, y, u | w | h |
| 6 | 8 | z, w | 7 | y |
<!-- END RING -->
<!-- BEGIN ARMS -->
| one of | and | path between them | on one side | on the other side |
|---|---|---|---|---|
| 4, 5 | 8 + i | x, h, fᵢ | u | 1, 2 |
| 6, 7 | 8 + i | z, x, h, fᵢ | u, w | 1, 2 |
<!-- END ARMS -->

For example the second row: if 1 and 5 were equal, then 1, h, y, z would be a circuit with 4 edges, with x on one side
and u on the other. Each counted ring vertex is known to differ from one end of the path: in the first table by a common
neighbour in K, in the second (1 and 2) from 8 + i by Lemma 1 (a).

*Not adjacent:* two of 8, 10, …, r by Lemma 1 (c); 4 and the others by Lemma 2, part 2, j = 1, …, m:

<!-- BEGIN BLOCKS -->
| pair | and | path between them | on one side | on the other side |
|---|---|---|---|---|
| 4 | 8 | x, h, u | w, y | 1, 2 |
| 4 | 8 + 2j | x, h, f₂ⱼ | u, y | 1, 2 |
<!-- END BLOCKS -->
∎

**From now on K is Fan(k), k odd, or HexTail.** In both cases the ring vertices are different, and neighbours on the
ring are adjacent, by the regions at K. So the ring is a circuit of T, and every edge of T at a vertex of K goes to a
vertex in its list.

### 4. Words, and a smaller graph

Let H be T without K. A *word* is a colouring of the ring in which neighbours on the ring have different colours. It is
written as a row of letters in the order p q t x₀ x₁ … x_k, or 1 2 … r. It *extends* if the vertices of K can be
coloured too so that neighbours differ. **S** is the set of words that the 4-colourings of H show on the ring. Renaming
the colours leads from words of S to words of S.

> **(S1)** No word of S extends.

For the colouring of H and that of K would together be a 4-colouring of T.

**Lemma 4 (contraction).** *Let M be a set of vertices of K and of the ring that contains h. Suppose the edges of T
within M that have an end in K form a tree that connects all of M, and no two ring vertices in M are adjacent. Then S
contains a word in which all ring vertices in M have one colour a, and every other ring vertex that is a neighbour of a
vertex of K in M has another colour than a.*

(A *tree* is a connected graph without circuits. To *contract* an edge means to shrink it until its ends are one vertex;
the graph stays planar.)

```
      t ------ v1 ------ v2 ------ v3 ------ v4 ------ v5 --- p        Fan(5): M is h and the
              *         out       *         out       *                vertices with a star; h is
          x0*      x1        x2        x3*       x4        x5*         joined to v1, v3, v5
```

*Proof.* Delete the vertices of K that are not in M, and contract all edges of the tree. M becomes one vertex. *There is
no loop:* it would come from an edge within M that was not contracted; such an edge has no end in K, so it joins two
ring vertices in M, and there is none. The new graph is planar and has fewer vertices and fewer edges than T, so it has
a 4-colouring. Let a be the colour of the vertex that M became. Give a to all ring vertices in M, and to the other
vertices of H the colour that they have. This is a 4-colouring of H, because every edge of H is still there, with two
different ends. An edge from a vertex of K in M to a ring vertex outside M is still there too, so that ring vertex does
not have the colour a. ∎

We use it with these sets.

<!-- BEGIN REDUCERS -->
| | M | Tree | |
|---|---|---|---|
| A | h, v₁, vᵢ, x₀, xᵢ | h–v₁, v₁–x₀, h–vᵢ, vᵢ–xᵢ | i = 3, 5, …, k |
| B | h, x, z, u, f₂ⱼ, 4, 8, 8 + 2j | h–x, x–z, x–4, h–u, u–8, h–f₂ⱼ, f₂ⱼ–8 + 2j | j = 1, 2, …, m |
<!-- END REDUCERS -->

That no other edge within M has an end in K is seen from the lists. That no two ring vertices in M are adjacent is Lemma
1 (c) for A (the numbers 0, 3, 5, …, k differ by at least 2), and Lemma 3 for B. So:

> **(S2)** For Fan(k), k odd, S contains a word with **x₀ = x₃ = x₅ = … = x_k = a** and p, q, t ≠ a (they are neighbours
> of h). For HexTail S contains a word with **a at 4, 8, 10, …, r** and not at 1, 2, 3, 5, 6, 7 (they are neighbours of
> h, x or z).

### 5. Exchanging colours

**Splits, arcs, patterns.** A *split* divides the colours into two pairs: ab ∣ cd, ac ∣ bd or ad ∣ bc. Take a word and a
split of which both pairs occur in it.

- An *arc* is a longest stretch of consecutive ring vertices with colours of one pair, its *type*. The types alternate
  around the ring. A ring edge between two arcs is a *change edge*.
- A *pattern* joins the change edges two by two by *chords* that do not cross (the order around the ring is never e, f,
  e′, f′ for two chords e, e′ and f, f′). A chord *separates* two arcs if it has one on each side.
- Two arcs are in one *block* if no chord separates them. A block with only one arc is said to be *alone*.

Example: the word d c b a c b a of p q t x₀ x₁ x₂ x₃, split ad ∣ bc. It has four arcs and four change edges, 1 to 4, and
two patterns.

```
      x3 p | q t | x0 | x1 x2 |            chords 1-2 and 3-4:  blocks {x3 p, x0}, {q t}, {x1 x2}
      a  d | c b | a  | c  b  |            chords 2-3 and 1-4:  blocks {x3 p}, {x0}, {q t, x1 x2}
           1     2    3       4 (= back to the start)
```

All arcs of a block have one type: between arcs of different type there is an odd number of change edges, so some chord
has exactly one of its edges there. To *swap* a block means to exchange the two colours of its type in all its arcs.
This gives a word again.

**Three facts.** Two arcs A, A′ cut the rest of the ring into two *stretches*.

- **(P1)** *The two arcs next to an arc A are in one block exactly if A is alone.*
- **(P2)** *If A and A′ are in one block, every block of the other type lies in one of the two stretches between them.*
- **(P3)** *If A and A′ are in one block and O, an arc of the same type, is not in it, the block of O lies in one of the
  two stretches.*

*Proof.* (P1) Let e and f be the change edges at the ends of A. If a chord joins e and f, it separates A from all other
arcs, and no chord has exactly one of its edges between the two arcs next to A; so these are in one block. If e is
joined to g ≠ f, this chord separates the two arcs next to A. The arc next to g on the side of A is not A. It is in the
block of A, because a chord that separates the two would cross the chord e, g.
(P2), (P3) Let O be an arc that is not in the block of A and A′. Some chord separates O from A. It does not separate A
from A′. So the part of the ring that it cuts off, with O in it, lies in one stretch. The block of O lies in this part.
∎

**Lemma 5 (consistency).** *Let w be a word of S, and take a split of which both pairs occur in w. Then w has a pattern
for which swapping any blocks of one type gives a word of S again.*

*Proof.* Let φ be a 4-colouring of H that shows w. A *chain* is a connected piece of the graph formed by the vertices of
H with colours of one pair and the edges between them. All vertices of an arc are in one chain. Two arcs are *linked* if
they are in one chain; the arcs of one chain form a *class*.

*(i) K fills one side of the ring.* Let D be the union of the vertices of K and of all edges and regions at them
(without what lies outside K on their boundary). D is open, and connected because K is. A point on the boundary of D is
on a triangle at a vertex of K, but not in D. So it is on a side of such a triangle that does not meet K, or a vertex
outside K, and by the lists these are the edges and vertices of the ring. So D does not meet the ring and its boundary
lies on the ring. Hence D is one whole side of the ring, and no vertex or edge of H is in it.

*(ii) Classes do not cross:* if the arcs A₁, O₁, A₂, O₂ follow in this order around the ring, and A₁, A₂ are linked and
O₁, O₂ are linked, then all four are in one chain. Suppose not. Then there are paths P′ from A₁ to A₂ and Q′ from O₁ to
O₂ in H without a common vertex. Every ring vertex has a neighbour in K, and K is connected. So the ends of P′ are also
joined by a path W through D. P′ and W form a closed curve J without self-crossing. W cuts D into two pieces, with the
end of Q′ in O₁ on the boundary of one and its end in O₂ on the boundary of the other. J does not meet these pieces, and
they lie on different sides of J, because near an inner point of W there are only W and the two pieces. So the ends of
Q′ are on different sides of J. But Q′ does not meet J. This is impossible.

*(iii) The pattern.* Take the arcs of one type, the first. For every class let A₁, …, A_n be its arcs in order around
the ring. For each i join the change edge at the end of Aᵢ to the one at the beginning of Aᵢ₊₁, where A_{n+1} = A₁.
Every change edge is the end or the beginning of exactly one arc of the first type, so it is in exactly one chord.
Chords of one class do not cross, because the stretches from Aᵢ to Aᵢ₊₁ have no arc in common. By (ii) another class
lies in one of these stretches, so its chords do not cross those of the first.
*The blocks of the first type are the classes.* A chord of the same class cuts off a stretch without arcs of the class.
(If n = 1, there is nothing to separate.) A chord of another class cuts off a stretch between two consecutive arcs of
that class, and by (ii) our class lies in it as a whole or not at all. Two different classes are separated: the second
lies between some Aᵢ and Aᵢ₊₁ of the first, and the chord there separates it from the first.
*A block of the second type is a union of classes.* If a chord separates two arcs O, O′ of the second type, then n ≥ 2
and exactly one of them lies between some Aᵢ and Aᵢ₊₁, so by (ii) they are not linked.

*(iv) The swap.* Take blocks of one type, so a union of classes. In all chains that contain one of their arcs exchange
the two colours of the type. This is a 4-colouring of H again: the ends of an edge with two colours of one pair are in
one chain, and otherwise their colours stay in different pairs. On the ring it changes exactly the chosen blocks. So the
new word is in S. ∎

> **How this is used.** To show that a word w is not in S, name a split, and give for *every* pattern of w some blocks
> of one type whose swap gives a word that extends or is known not to be in S. For if w were in S, one of these new
> words would be in S by Lemma 5.

### 6. The smallest case in full: k = 3

This is configuration 2: h has degree 6, and the ring is p q t x₀ x₁ x₂ x₃. (This section is an example. The general
proof does not use it.)

By (S2) S contains a word with x₀ = x₃ = a and p, q, t ≠ a. Name the colours so that p = d and q = c. Then t is b or d,
and x₁, x₂ are two different letters of b, c, d. Of these 12 words 7 extend; the colours of h, v₁, v₂, v₃ are given:

<!-- BEGIN K3-WORDS -->
| Word | h v₁ v₂ v₃ | Word | h v₁ v₂ v₃ |
|---|---|---|---|
| dcbabca | acdb | dcdabca | acdb |
| dcbabda | adcb | dcdabda | bcac |
| dcbacba | – | dcdacba | abdc |
| dcbacda | adbc | dcdacda | – |
| dcbadba | – | dcdadba | bcac |
| dcbadca | – | dcdadca | – |
<!-- END K3-WORDS -->

The other five are not in S either, by the next table. For each word and *every* pattern of its split take the first row
whose condition "When" holds. "x₂ with q" means: the arcs of x₂ and q are in one block. The swap named is a block then,
and the new word extends (the colours of h v₁ v₂ v₃ are given) or stands further down in the table. This proves that
configuration 2 is not in T.

<!-- BEGIN K3 -->
| Word | Split | When | Swap | New word | Then |
|---|---|---|---|---|---|
| dcbadca | ad ∣ bc | x₂ with q | x₀, x₁ | dcbdaca | acdb |
| dcbadca | ad ∣ bc | otherwise | x₂ | dcbadba | below |
| dcbadba | ab ∣ cd | x₁ with p | x₂, x₃ | dcbadab | acbc |
| dcbadba | ab ∣ cd | otherwise | x₁ | dcbacba | below |
| dcdadca | ac ∣ bd | x₁ with p | x₂, x₃ | dcdadac | abcb |
| dcdadca | ac ∣ bd | x₁ with t | t, x₁ | dcbabca | acdb |
| dcdadca | ac ∣ bd | otherwise | x₁ | dcdabca | acdb |
| dcdacda | ac ∣ bd | x₀ alone | x₀, x₁ | dcdcada | abcb |
| dcdacda | ac ∣ bd | x₀ with q | t | dcbacda | adbc |
| dcdacda | ac ∣ bd | otherwise | x₂ | dcdacba | abdc |
| dcbacba | ad ∣ bc | x₁ with q | x₀ | dcbdcba | below |
| dcbacba | ad ∣ bc | otherwise | q, t | dbcacba | abdc |
| dcbdcba | ac ∣ bd | x₁ alone | x₁ | dcbdaba | acdc |
| dcbdcba | ac ∣ bd | x₁ with q | t, x₀ | dcdbcba | badc |
| dcbdcba | ac ∣ bd | otherwise | x₂ | dcbdcda | below |
| dcbdcda | ad ∣ bc | x₀ alone | x₀ | dcbacda | adbc |
| dcbdcda | ad ∣ bc | otherwise | x₁ | dcbdbda | below |
| dcbdbda | ab ∣ cd | x₁ alone | x₁ | dcbdada | acbc |
| dcbdbda | ab ∣ cd | x₁ with t | x₀ | dcbcbda | adcb |
| dcbdbda | ab ∣ cd | otherwise | x₂ | dcbdbca | acdb |
<!-- END K3 -->

*The first two rows as an example.* The arcs of dcbadca for ad ∣ bc are {x₃, p}, {q, t}, {x₀, x₁}, {x₂}. If x₂ and q are
in one block, {x₀, x₁} lies between them and is alone by (P1). Its swap gives dcbdaca, which extends: h = a, v₁ = c,
v₂ = d, v₃ = b. If not, {x₂} is a block, and its swap gives dcbadba.

### 7. A row of couples

Now the size is any. In the special form of (S2) we cut the ring in two:

| | front | behind it | end piece | its last vertex | couples |
|---|---|---|---|---|---|
| Fan(k) | p q t x₀ x₁ x₂ x₃ | x₄, x₅, …, x_k | v₁, v₂, v₃ | v₃ | v₄v₅, v₆v₇, …, v_{k−1}v_k |
| HexTail | 1 2 3 4 5 6 7 8 | 9, 10, …, r | x, y, z, w, u | u | f₁f₂, f₃f₄, …, f₂ₘ₋₁f₂ₘ |

The front ends with a. Behind it stands *label*, a, *label*, a, …, a, where the labels are b, c or d. There are as many
labels as couples; for k = 3 and for m = 0 there are none. **A word is given by its front and its labels.** The first
letter of the front is always called p; p ≠ a.

If the hub has the colour a, both fives of a couple see a and *their* label and nothing else on the ring, except that
the last five of all also sees the first ring vertex, with the colour p. (If there are no couples, the last vertex of
the end piece sees it.)

```
     last of end piece     v4 ---- v5     v6 ---- v7              h = a
             s   ----      o ----- s  --- o ----- s ---  p        s: the state; it stays if no label is s
                  \       / \     / \    / \     / \
                    a      label      a     label     a
```

**Lemma 6 (couples).** *Take a word of this form. Give the hub the colour a and colour the end piece so that neighbours
differ, where for its last vertex only the neighbours in the hub, the end piece and the front are looked at. Let s be
the colour of its last vertex. The word extends if s ≠ p, or if s = p and some label is p.*

(For HexTail with m = 0 "in the front" leaves out the vertex 1 as a neighbour of u, and for k = 3 the vertex p as a
neighbour of v₃: there s ≠ p is what is needed.)

*Proof.* Call the colour of the last vertex of the end piece, and then of the second five of each couple, the *state*.
Let σ be the state before a couple with label e.
- If σ ≠ e, the first five can take the colour other than a, e, σ, and the second σ. *The state stays.*
- If σ = e, the first five can take either of the two colours other than a and e, and the second the other one. *Two
  states are possible.*

Two possible states stay two: one that is not e stays, and one that is e leads to the two colours other than a and e. At
the end the state has to be different from p. If s ≠ p, then s stays to the end, or at some label there are two states,
and one of the last two is not p. If s = p, the state is p until the first label p, and from there on there are two. ∎

**Lemma 7 (a swapped beginning).** *Take a word of Fan(k) in which x₂, x₃, x₄, … are a, e, a, e, …, a, e, where e ≠ a
and e ≠ p, up to x_k, or up to the vertex before x_{2j}, j ≥ 2; x_{2j} has a colour L other than a and e, and behind it
stands a, label, a, …, a. In the first case let L be the colour other than a, e and p. If with hub a one can colour v₁
and v₂ so that v₂ ≠ L, the word extends.*

*Proof.* Let L′ be the fourth colour, besides a, e and L. v₂ is e or L′, and v₃ sees only a, e and v₂. So v₃ = L is
possible. The fives from v₃ on see on the ring only a and e, as long as the alternation goes. Colour them L, L′, L, …,
so that odd numbers get L. In the first case v_k = L ≠ p, and we are done. In the second v_{2j−1} = L. Then v_{2j} sees
a, e and L and gets L′; v_{2j+1} sees a, L and L′ and gets e. From there on it goes as in Lemma 6 with the state e ≠ p.
∎

**How results are written.** The letters after E and R are colours. The reader checks that they fit the front given.

- `front` **→ E** cbc: Lemma 6 holds with these colours of the end piece, in the order v₁ v₂ v₃, or x y z w u. The last
  letter is not p, *or it is p and a label is p*.
- `front` **→ R** cb: Lemma 7 holds with v₁ v₂ = c b. (Here the front ends with a e.)
- `front` **→ F2:** the new word is in the family F2 below.

**An example with k = 5.** The word d c d a d b a c a of p q t x₀ … x₅ has the front dcdadba and the label x₄ = c. For
ab ∣ cd it has the arcs {p, q, t}, {x₀}, {x₁}, {x₂, x₃}, {x₄}, {x₅}, so 6 change edges and 5 patterns. It is not in S:

<!-- BEGIN K5 -->
| Word | Split | When | Swap | New word | Then |
|---|---|---|---|---|---|
| dcdadbaca | ab ∣ cd | x₂ alone and x₁ with p | x₂, x₃ | dcdadabca | acbcdb |
| dcdadbaca | ab ∣ cd | x₁ with p | x₄ | dcdadbada | abcdbc |
| dcdadbaca | ab ∣ cd | x₁ with x₄ | x₁, x₄ | dcdacbada | abdcbc |
| dcdadbaca | ab ∣ cd | otherwise | x₁ | dcdacbaca | abdcdb |
<!-- END K5 -->

The last column has the colours of h, v₁, …, v₅. In the first row Lemma 7 is at work, with e = b and L = c: v₂ = b,
v₃ = c = L, v₄ = d = L′, v₅ = b = e. In the second the end piece has b, c, d, so s = d = p, but the label is d now: v₄
and v₅ can be b, c or c, b. In the last row s = c = the label, and again there are two states. This is Lemma F9 below
for one word.

### 8. Proof of Theorem A

By (S2) S contains a word with x₀ = x₃ = x₅ = … = x_k = a and p, q, t ≠ a. Name the colours so that p = d and q = c.
There are 12 fronts. For each let Σ be the set of colours that Lemma 6 allows for v₃. (x₁, x₂ ≠ a, because x₀ = x₃ = a.)

<!-- BEGIN FRONTS -->
| Front | Σ | v₁ v₂ v₃ | Extends | Left over |
|---|---|---|---|---|
| dcbabca | {b} | cdb | always |  |
| dcbabda | {b} | dcb | always |  |
| dcbacba | ∅ | – | – | F6, F11 |
| dcbacda | {c} | dbc | always |  |
| dcbadba | ∅ | – | – | F12, F13 |
| dcbadca | {d} | cbd | if a label is d | F14 |
| dcdabca | {b} | cdb | always |  |
| dcdabda | ∅ | – | – | F7 |
| dcdacba | {c} | bdc | always |  |
| dcdacda | ∅ | – | – | F8 |
| dcdadba | {d} | bcd | if a label is d | F9 |
| dcdadca | {d} | cbd | if a label is d | F10 |
<!-- END FRONTS -->

Words of S do not extend. So S contains a word of one of the families F6 to F14 in the next table. F1 to F5 are met on
the way.

<!-- BEGIN FAMILIES -->
| Family | p q t x₀ x₁ x₂ x₃ | Labels | Split | Leads to |
|---|---|---|---|---|
| F1 | dcbdbda | b, c, d | ab ∣ cd |  |
| F2 | dcbdcda | b, c, d | ad ∣ bc | F1 |
| F3 | dcdbdba | b, c, d, at least one d | ad ∣ bc |  |
| F4 | dcdbcba | b, c | ab ∣ cd | F3 |
| F5 | dcbdcba | b, c | ac ∣ bd | F2, F4 |
| F6 | dcbacba | b, c | ad ∣ bc | F5 |
| F7 | dcdabda | b, c, d | ab ∣ cd |  |
| F8 | dcdacda | b, c, d | ac ∣ bd |  |
| F9 | dcdadba | b, c | ab ∣ cd |  |
| F10 | dcdadca | b, c | ac ∣ bd |  |
| F11 | dcbacba | b, c, d, at least one d | ac ∣ bd |  |
| F12 | dcbadba | b, c, d, at least one d | ad ∣ bc |  |
| F13 | dcbadba | b, c | ab ∣ cd | F6, F11, F12 |
| F14 | dcbadca | b, c | ad ∣ bc | F13 |
<!-- END FAMILIES -->

"Labels b, c" means that only these letters occur, not that both do. A few words of F7 and F9 extend; this does no harm.

**Lemmas F1 to F14.** *No word of these families is in S.* The proofs follow the box at the end of section 5. The arcs
are given by the names of their vertices; "…" means that the arc may go on, and the first arc may begin with x_k or
before. **For each pattern take the first case that applies.** "Swap x₁" means: swap the block of x₁. The swap may
change labels (from b to c, say, if they are in the block), but no a at x₃, x₅, …, unless R is swapped. In F4, F9, F10
and F13 *L is the first label of the type without a*, R is the arc of x₂, which ends just before L (or with x_k, if
there is no L), and all arcs of the type without a behind x₁ are single labels.

**Lemma F1.** `dcbdbda`, labels b, c, d; ab ∣ cd; arcs pq · t · x₀ · x₁ · x₂ · x₃…
- (1) **x₁ alone.** Swap x₁: `dcbdada` → E cbc.
- (2) **x₁ with t.** Then x₀ is alone by (P1). Swap x₀: `dcbcbda` → E dcb.
- (3) **Otherwise** the block of x₁ contains an arc behind x₂. By (P2) that of x₂ lies between them: x₂ and perhaps some
  labels. Swap x₂: `dcbdbca` → E cdb. ∎

**Lemma F2.** `dcbdcda`, labels b, c, d; ad ∣ bc; arcs p · qt · x₀ · x₁ · x₂x₃…
- (1) **x₀ alone.** Swap x₀: `dcbacda` → E dbc.
- (2) **Otherwise** x₁ is not with q by (P1), so its block is x₁ and perhaps some labels. Swap x₁: `dcbdbda` → F1. ∎

**Lemma F3.** `dcdbdba`, labels b, c, d, at least one d; ad ∣ bc; arcs p · q · t · x₀ · x₁ · x₂ · x₃…
- (1) **x₁ alone.** Swap x₁: `dcdbaba` → E cdc.
- (2) **x₁ with t.** Then x₀ is alone by (P1). Swap x₀: `dcdcdba` → E bcd; a label is d.
- (3) **Otherwise** the block of x₁ contains an arc behind x₂, perhaps that of p. By (P2) that of x₂ is x₂ and perhaps
  some labels b, c. Swap x₂: `dcdbdca` → E cbd; a label is still d. ∎

**Lemma F4.** `dcdbcba`, labels b, c; ab ∣ cd; arcs pqt · x₀ · x₁ · x₂x₃…
- (1) **x₀ alone.** Swap x₀: `dcdacba` → E bdc.
- (2) **x₀ with R only.** Swap x₀: `dcdacab` → R bd.
- (3) **Otherwise** the block of x₀ contains an arc behind L. x₁ and L lie between x₀ and that arc. So by (P2) their
  blocks consist of x₁ and labels c, which become d. Swap x₁ and L: `dcdbdba` → F3. ∎

**Lemma F5.** `dcbdcba`, labels b, c; ac ∣ bd; arcs p · q · tx₀ · x₁ · x₂ · x₃…
- (1) **x₁ alone.** Swap x₁: `dcbdaba` → E cdc.
- (2) **x₁ with q.** Then t x₀ is alone by (P1). Swap t: `dcdbcba` → F4.
- (3) **Otherwise** the block of x₁ contains an arc behind x₂. By (P2) that of x₂ is x₂ and perhaps some labels b.
  Swap x₂: `dcbdcda` → F2. ∎

**Lemma F6.** `dcbacba`, labels b, c; ad ∣ bc; arcs p · qt · x₀ · x₁x₂ · x₃…
- (1) **q not with x₁.** The block of q is q, t and perhaps some labels. Swap q: `dbcacba` → E bdc.
- (2) **Otherwise** x₀ is alone by (P1). Swap x₀: `dcbdcba` → F5. ∎

**Lemma F7.** `dcdabda`, labels b, c, d; ab ∣ cd; arcs pqt · x₀x₁ · x₂ · x₃…
- (1) **x₀ alone.** Swap x₀: `dcdbada` → E cbc.
- (2) **Otherwise** the block of x₀ contains an arc behind x₂. By (P2) that of x₂ is x₂ and perhaps some labels c, d.
  Swap x₂: `dcdabca` → E cdb. ∎

**Lemma F8.** `dcdacda`, labels b, c, d; ac ∣ bd; arcs p · q · t · x₀x₁ · x₂ · x₃…
- (1) **x₀ alone.** Swap x₀: `dcdcada` → E bcb.
- (2) **x₀ with q.** Then t is alone by (P1). Swap t: `dcbacda` → E dbc.
- (3) **Otherwise** the block of x₀ contains an arc behind x₂. By (P2) that of x₂ is x₂ and perhaps some labels b, d.
  Swap x₂: `dcdacba` → E bdc. ∎

**Lemma F9.** `dcdadba`, labels b, c; ab ∣ cd; arcs pqt · x₀ · x₁ · x₂x₃…
- (1) **x₁ not with p.** The block of x₁ is x₁ and perhaps some labels c. Swap x₁: `dcdacba` → E bdc.
- (2) **R alone.** Swap R: `dcdadab` → R cb.
- (3) **Otherwise** x₁ is with p, so by (P2) R is not with x₀, and its block contains an arc behind R. So there is a
  label c, and by (P2) the block of L consists of labels c, which become d. Swap L: `dcdadba` → E bcd; a label is d. ∎

**Lemma F10.** `dcdadca`, labels b, c; ac ∣ bd; arcs p · q · t · x₀ · x₁ · x₂x₃…
- (1) **x₁ not with p.** The block of x₁ is x₁, perhaps t, and perhaps some labels b. Swap x₁: `dcdabca` → E cdb, or
  `dcbabca` → E cdb.
- (2) **R alone.** Swap R: `dcdadac` → R bc.
- (3) **Otherwise** x₁ is with p, so by (P2) R is not with q or x₀, and its block contains an arc behind R. So there is
  a label b, and by (P2) the block of L consists of labels b, which become d. Swap L: `dcdadca` → E cbd; a label is d. ∎

**Lemma F11.** `dcbacba`, labels b, c, d, at least one d; ac ∣ bd; arcs p · q · t · x₀x₁ · x₂ · x₃…
- (1) **x₂ with t.** Then x₀ x₁ is alone by (P1). Swap x₀: `dcbcaba` → E dcd; a label is d.
- (2) **x₂ not with p.** The block of x₂ is x₂ and perhaps some labels b, d. Swap x₂: `dcbacda` → E dbc.
- (3) **Otherwise** x₂ is with p and not with t. By (P3) the block of t lies between p and x₂, where t is the only arc
  of its type. So it is alone. Swap t: `dcdacba` → E bdc. ∎

**Lemma F12.** `dcbadba`, labels b, c, d, at least one d; ad ∣ bc; arcs p · qt · x₀x₁ · x₂ · x₃…
- (1) **x₂ not with q.** The block of x₂ is x₂ and perhaps some labels b, c. Swap x₂: `dcbadca` → E cbd; a label is
  still d.
- (2) **Otherwise** x₀ x₁ is alone by (P1). Swap x₀: `dcbdaba` → E cdc. ∎

**Lemma F13.** `dcbadba`, labels b, c; ab ∣ cd; arcs pq · tx₀ · x₁ · x₂x₃…
- (1) **x₁ not with p.** The block of x₁ is x₁ and perhaps some labels c, which become d. Swap x₁: `dcbacba` → F6 or
  F11, without or with a label d.
- (2) **R alone.** Swap R: `dcbadab` → R cb.
- (3) **Otherwise** x₁ is with p, so by (P2) R is not with t, and its block contains an arc behind R. So there is a
  label c, and by (P2) the block of L consists of labels c, which become d. Swap L: `dcbadba` → F12. ∎

**Lemma F14.** `dcbadca`, labels b, c; ad ∣ bc; arcs p · qt · x₀x₁ · x₂ · x₃…
- (1) **x₂ not with q.** The block of x₂ is x₂ and perhaps some labels. Swap x₂: `dcbadba` → F13.
- (2) **Otherwise** x₀ x₁ is alone by (P1). Swap x₀: `dcbdaca` → E cdb. ∎

Every lemma leads only to families above it, so there is no circle. S contains a word of one of the families F6 to F14,
and by the lemmas it contains none. This contradiction proves Theorem A. ∎

### 9. Proof of Theorem B

By (S2) S contains a word with a at 4, 8, 10, …, r and not at 1, 2, 3, 5, 6, 7. Name the colours so that the vertices 1
and 2 have b and c; so p = b. Then 3 is b or d, and there are 12 choices for 5, 6, 7. Of these 24 fronts 23 always
extend, by Lemma 6 with these colours of x y z w u; the last letter is never b.

<!-- BEGIN FRONTS-B -->
| Front | x y z w u | Front | x y z w u | Front | x y z w u | Front | x y z w u |
|---|---|---|---|---|---|---|---|
| bcbabcba | cbadc | bcbabcda | cdabc | bcbabdba | cbadc | bcbabdca | cdabc |
| bcbacbca | dbadc | bcbacbda | dcabd | bcbacdba | dbadc | bcbacdca | dbadc |
| bcbadbca | cdabc | bcbadbda | cdabc | bcbadcba | cbadc | bcbadcda | cdabc |
| bcdabcba | cbadc | bcdabcda | cdabc | bcdabdba | cbadc | bcdabdca | cdabc |
| bcdacbca | bdabc | bcdacbda | bdabc | bcdacdca | bdabc | bcdadbca | bdabc |
| bcdadbda | bdabc | bcdadcba | cbadc | bcdadcda | bdabc |  |  |
<!-- END FRONTS-B -->

The front that is left is `bcdacdba` → E bdacb. The last letter is b = p, so by Lemma 6 the word extends if a label is
b. Hence S contains a word with this front and labels c, d only. By Lemma T5 it does not.

**Lemmas T1 to T5.** *No word with the front and the labels named is in S.* They are read like the lemmas of section 8.

**Lemma T1.** `bcbdcdba`, labels c, d; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 8…
- (1) **4 alone.** Swap 4: `bcbacdba` → E dbadc.
- (2) **Otherwise** the block of 4 contains an arc behind 5. By (P2) the block of 1 does not contain 5: it is 123,
  perhaps 7, and perhaps some labels c. Swap 1: `cbcdcdba` → E bdacb, or `cbcdcdca` → E bcadb. ∎

**Lemma T2.** `bcdbadba`, labels c, d; ab ∣ cd; arcs 1 · 23 · 45 · 6 · 78…
- (1) **2 not with 6.** The block of 2 is 23 and perhaps some labels. Swap 2: `bdcbadba` → E dbcdc.
- (2) **Otherwise** 45 is alone by (P1). Swap 4: `bcdabdba` → E cbadc. ∎

**Lemma T3.** `bcdbcbda`, labels b, c, d; ab ∣ cd; arcs 1 · 23 · 4 · 5 · 6 · 7 · 8…
- (1) **2 not with 5.** The block of 2 is 23, perhaps 7, and perhaps some labels. Swap 2: `bdcbcbda` → E dcabd, or
  `bdcbcbca` → E dbadc.
- (2) **Otherwise** 4 is alone by (P1). Swap 4: `bcdacbda` → E bdabc. ∎

**Lemma T4.** `bcdbcdba`, labels c, d; ac ∣ bd; arcs 1 · 2 · 34 · 5 · 67 · 8…
- (1) **5 with 2.** Then 34 is alone by (P1). Swap 3: `bcbdcdba` → T1.
- (2) **5 alone.** Swap 5: `bcdbadba` → T2.
- (3) **Otherwise** the block of 5 contains an arc behind 67. By (P2) the block of 6 is 67 and perhaps some labels d,
  which become b. Swap 6: `bcdbcbda` → T3. ∎

**Lemma T5.** `bcdacdba`, labels c, d; ab ∣ cd; arcs 1 · 23 · 4 · 56 · 78…
- (1) **2 not with 5.** The block of 2 is 23 and perhaps some labels. Swap 2: `bdcacdba` → E dbadc.
- (2) **Otherwise** 4 is alone by (P1). Swap 4: `bcdbcdba` → T4. ∎

This contradiction proves Theorem B. ∎

## Check

How to run it: `python -m src.check_proposed_lemmas` (about 15 seconds) and `python -m src.test_proposed_lemmas` (about
a minute). Both find this file in `notes/` or, once it is moved, in `lemmas/`.

**For each configuration under "Covers"** the first program finds in the file of RSST that it is the member of the
family named here. On the matrix of that file it then confirms: the merge of (S2) is safe by Lemma C of L004; every word
that (S2) allows extends (all colours tried) or is in a family; for every word of every family of that size and *every*
pattern the case of the text leads to a word that extends or is in a family above. Apart from this proof, the checker of
Stage 1 finds each of the five D-reducible.

**Read from this text** are the tables between the marks, the picture of HexTail, the statements of the two theorems,
and of the 19 lemmas F and T all but the reasons: front, labels, split, arcs, the condition of each case, the swap, and
the results.

- *Up to 17 ring vertices* (k ≤ 13, N ≤ 14): the lemmas are followed for every word and pattern, 523132 pairs, and every
  case and every result occurs; also the circuits of Lemma 1, the paths of Lemma 3, and the sets M. (P1) to (P3) and
  step (iii) of Lemma 5 are tried for all patterns with up to 14 arcs.
- *For every size at once:* a second proof of the 19 lemmas, by the crossing test of the draft
  [L019](../notes/draft-L019-rows-of-fives.md), section 5. The program finds the swaps for it by itself, and they are
  not always those of this text. That this test is enough is a hand proof in that draft.
- *Second ways* (second program): the families and results are those of the drafts named below; the lemmas hold if all
  swaps are tried, with patterns made in another way; Lemmas 6 and 7 against trying all colours, for every front and up
  to three couples.
- *Damage* (second program): 11 false changes of the program are refused, and of this text 1012 false changes of the
  lemmas, 1573 of the tables and 84 of the statements, numbers and picture; 14 changes that leave the text true are
  accepted and listed there.

**Not checked by any program,** so by hand only: (∗) and (3.3) are quoted; Lemmas 1 to 7 as general statements; the
reasons given in the cases; everything for larger sizes but the crossing test. A false change there is accepted.

Result: passed, 2026-12-25.

## Record

**Prior work.** *Neither the statements nor the two reducers (the sets M) are claimed as new.* The public repository
`github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence; its pages name Jeff Patti, with an AI
assistant, as authors) states that Fan(k) for every k ≥ 3 (as "n−3 fan", n = k + 3) and HexTail for every N ≥ 6 are
reducible, and reports this as checked by the Lean kernel. The name HexTail and the reducer of Theorem B are taken from
there. The reducer of Theorem A was found here by a search; for k ≥ 5 it is the one that the page there draws. Those
Lean proofs were not built or judged here. The page also names hand proofs for single fans, by Franklin (k = 3), Winn
and Chojnacki (k = 4), and Chojnacki (k = 5, 6), and a conjecture of Bernhart (1974) for every k; these papers were not
opened. What is added here is a proof for all odd k, and for all even N, that can be followed by hand.

**Sources in this repository.** Theorem A is Theorem O of the draft [L016](../notes/draft-L016-odd-fans.md), Theorem B
is Theorem 1 of the draft [L019](../notes/draft-L019-rows-of-fives.md). F1, …, F14 are D4, Z, V2, V1, X1, X0, G1, G2,
G3, G4, H1, H2, H3, H4 there. Three readers besides the writer have gone through L016 or its source, two through L019,
and refuted neither theorem. The history of the search is in the drafts.

**New in this text,** and read by nobody but its writer: Lemma 1 serves both theorems; Lemma 4 is said once, and in
Theorem A no edge has to be deleted; Lemma 7 replaces four colourings written out; in F4 two cases are one, and neither
F4 nor F9 needs a colouring with hub b any more (the damage test showed that these cases can be left out); in Lemma 3,
row 6 and 8, y is counted and not h, because h is no neighbour of the path; in row 4 and 8 + 2j, y and not w.

**Length.** Both are proofs in words for whole families. They have no list, so no value in the columns "List" and "Word
by word" of the draft L012.
