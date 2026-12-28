# PROPOSAL — A hub with an odd number of fives, and HexTail with an even hub

<!-- BEGIN BOX -->
> **This is a proposal. Nothing in it is adopted, and nothing in it is counted.** Coverage is decided in `lemmas/` by
> the collaborator and is 7 of 633 now; this file does not change that. What adopting it would take is said at the end.
<!-- END BOX -->

**Status:** draft (hand proofs for every size; the finite steps are read from this text and followed by a program, see
"Check"; not formalized). Two readers went through the first form of this text and refuted nothing. It was mended and
arranged anew after their reports. A third has gone through the new form and refuted nothing either; what was mended
after that has been read once more. A fourth has gone through the whole text and refuted nothing, and others have
compared what is quoted of RSST with the paper. The corrections after these last readings, see the end of "Record", have
been read by nobody but their writer. **All these readers were automated. No person has read this text yet, as far as we
know.**

**What it rests on.** The statement (2.1) of Robertson, Sanders, Seymour and Thomas (RSST), *The Four-Colour Theorem*,
J. Combin. Theory Ser. B 70 (1997), 2–44, quoted as (∗) in section 1, and the usual facts about curves in the plane.
Everything else in the proofs of the two theorems is proved here. Only the last step of "Covers", from HexTail to the
numbers 8 and 344 of RSST, uses their (3.3) as well, which they state without proof. Page numbers are those printed in
the authors' copy, 1 to 42, not those of the journal.

## Statement

A *graph* has finitely many vertices and edges; an edge joins two vertices, which are then *adjacent*, or *neighbours*.
The *degree* of a vertex is the number of edges at it. A *five* is a vertex of degree 5. A *4-colouring* gives each
vertex one of the colours a, b, c, d so that neighbours have different colours. A *plane* graph is drawn in the plane
without crossings, a *planar* graph can be drawn so. A *minimal counterexample* T is a plane graph without *loops*
(edges from a vertex to itself) that has no 4-colouring and has as few vertices plus edges as possible.

**Theorem A.** *Let k ≥ 3 be odd. No minimal counterexample has a vertex h of degree k + 3 with k consecutive neighbours
of degree 5.*

We call this configuration *Fan(k)*, and h its *hub*.

**Theorem B.** *Let N ≥ 6 be even. No minimal counterexample contains HexTail with hub N, the configuration that section
10 describes by a picture and by lists of neighbours.*

Part I (sections 1 to 9) proves Theorem A and can be read alone. Part II (sections 10 to 14) proves Theorem B with the
tools of Part I.

## Covers

RSST configuration numbers: 2, 324, 622 (Theorem A, k = 3, 5, 7) and 8, 344 (Theorem B, N = 6, 8).

(While this file is in `notes/` it covers nothing. 2 and 8 are covered already, by L003 and L005.)

*Why the theorems say this about RSST's configurations.* The numbers are the places in RSST's file of the 633. In RSST a
configuration K is a connected plane graph, each finite region a triangle, with a degree for each of its vertices, and
with three more conditions (p. 4), which each of the 633 satisfies; (3.3) below is about such K only. It *appears* in T
if it is a part of the drawing of T such that every edge of T between two vertices of K is in K, every finite region of
K is a region of T, and every vertex of K has the given degree in T (p. 5). Their (2.2) is about the 633 and all
configurations *isomorphic* to them, that is, images under a homeomorphism of the sphere (p. 5). This may be a
reflection. So the mirror image of K has to be excluded too, and we say that K appears in T also if its mirror image
does.

- *2, 324, 622.* K is a vertex h of degree k + 3 with k fives v₁, …, v_k, and its finite regions are the triangles
  h vᵢ vᵢ₊₁. If they are regions of T, then vᵢ and vᵢ₊₁ follow each other around h in T. So T has a vertex h as in
  Theorem A.
- *8, 344.* RSST's (3.3) (p. 10) says that when a configuration K appears in T, there is a map from the vertices, edges
  and finite regions of K with its ring to those of T that is the identity on K, keeps incidence, and gives two
  vertices, two edges or two regions the same image only if they are two ring vertices or two ring edges. They call this
  folklore and omit the proof. It follows that no ring vertex falls on a vertex of K, and that around each vertex of K
  the neighbours in T are those in the drawing, in the same order or everywhere in the opposite one
  ([L004](../lemmas/L004-counting-relations.md), section on Lemma C, writes out why). If the mirror image of K appears,
  the same holds for it. So T contains HexTail in the sense of section 10, where T may be replaced by its mirror image.

## Part I. Proof of Theorem A

**The plan.** Suppose that T has such a vertex h. Let K be the set of h and the k fives. Take K out; a circuit of
vertices around the hole remains, the *ring*. Let S be the set of colourings of the ring that come from 4-colourings of
the rest.

- *No colouring in S can be continued into K,* or T would have a 4-colouring.
- *S contains a colouring of a special form,* because a smaller graph has a 4-colouring (section 4).
- *S is closed under certain exchanges of colours* (section 5).

We show that such exchanges lead from every colouring of the special form to one that can be continued into K. So there
is no T. Section 6 is the smallest case in full. Section 7 prepares the general case, section 8 says how it is written,
and section 9 is the proof.

*Letters.* a, b, c, d are always colours. T is always the graph; T1 to T5 in Part II are names of lemmas.

### 1. What is known about T

A *circuit* is a closed path without repeated vertices. It cuts the plane into two *sides*, an inner and an outer one. A
*region* is a piece into which the whole drawing cuts the plane. (RSST draw on the sphere, where no region is the outer
one; this makes no difference.) RSST's (2.1) (p. 4), with their definitions (pp. 3 and 4) written out, says:

> **(∗)** T is a *triangulation*: every region, the outer one too, is bounded by a circuit of 3 edges. If a circuit of T
> has at most 4 edges, one of its sides contains no vertex. If it has 5 edges, one of its sides contains at most one
> vertex.

(The one vertex has to be allowed: around a vertex of degree 5 there is such a circuit.)

- *T has no two edges with the same ends.* They would form a circuit with 2 edges, and one side of it would contain no
  vertex. All edges in that side would join the same two ends (there are no loops) and cut it into regions with 2 edges,
  but every region has 3.
- *A circuit with 3 edges bounds a region.* One side has no vertex, and an edge inside it would be a second edge between
  two vertices of the circuit.
- So the neighbours of a vertex z are all different; two that follow each other in the *cyclic order* around z are
  adjacent, and form a region with z.
- **(Sides)** *Walk along a circuit C. An edge at a vertex z of C that is not in C lies left or right of C in the cyclic
  order around z. It does not cross C. So its other end is on the left or right side of C accordingly, or on C.*

### 2. The configuration Fan(k)

The neighbours of h in cyclic order are p, q, t, v₁, …, v_k, where the vᵢ are fives. Put v₀ = t and v_{k+1} = p. Here is
Fan(5); h is joined to every vertex of the row from t to p, and to q.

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

The next section shows that these xᵢ exist in T and are different.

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
different vertices outside K: p, q, t are neighbours of h, and the xᵢ are not, by (a). Hence:

> **(K)** The ring vertices are different and not in K. Two that follow each other on the ring are adjacent, and form a
> region with a vertex of K. So the ring is a circuit of T. Every edge of T at a vertex of K goes to a vertex in its
> list, and two ring vertices that follow each other in such a list also follow each other on the ring. K is connected,
> and every ring vertex has a neighbour in K.

Sections 4 and 5 use of K and the ring only what (K) says. So they are true for HexTail too, once (K) is proved for it
in section 11.

### 4. Words, and a smaller graph

Let H be T without K. A *word* is a colouring of the ring in which neighbours on the ring have different colours. It is
written as a row of letters, for Fan(k) in the order p q t x₀ x₁ … x_k. It *extends* if the vertices of K can be
coloured too so that neighbours differ. **S** is the set of words that the 4-colourings of H show on the ring. Renaming
the colours leads from words of S to words of S.

> **(S1)** No word of S extends.

For the colouring of H and that of K would together be a 4-colouring of T.

**Lemma 2 (contraction).** *Let M be a set of vertices of K and of the ring that contains h. Suppose that the edges of T
with both ends in M and at least one end in K form a tree that connects all of M, and that no two ring vertices in M are
adjacent. Then S contains a word in which all ring vertices in M have one colour a, and every other ring vertex that is
a neighbour of a vertex of K in M has another colour than a.*

(A *tree* is a connected graph without circuits. To *contract* an edge means to shrink it until its ends are one vertex;
the graph stays planar.)

```
      t ------ v1 ------ v2 ------ v3 ------ v4 ------ v5 --- p        Fan(5): M is h and the
              *         out       *         out       *                vertices with a star; h is
          x0*      x1        x2        x3*       x4        x5*         joined to v1, v3, v5
```

*Proof.* Delete the vertices of K that are not in M, and contract all edges of the tree. M becomes one vertex. *There is
no loop:* it would come from an edge with both ends in M that was not contracted; such an edge has no end in K, so it
joins two ring vertices in M, and there is none. (There may now be several edges with the same ends. They do no harm to
a colouring.) The new graph is planar and has fewer vertices and fewer edges than T, so it has a 4-colouring. Let a be
the colour of the vertex that M became. Give a to all ring vertices in M, and to the other vertices of H the colour that
they have. This is a 4-colouring of H, because every edge of H is still there, with two different ends. An edge from a
vertex of K in M to a ring vertex outside M is still there too, so that ring vertex does not have the colour a. ∎

For Fan(k), k odd, we use it with this set.

<!-- BEGIN REDUCER-A -->
| M | Tree | |
|---|---|---|
| h, v₁, vᵢ, x₀, xᵢ | h–v₁, v₁–x₀, h–vᵢ, vᵢ–xᵢ | i = 3, 5, …, k |
<!-- END REDUCER-A -->

That no other edge with both ends in M has an end in K is seen from the lists. That no two ring vertices in M are
adjacent is Lemma 1 (c), because the numbers 0, 3, 5, …, k differ by at least 2. So:

> **(S2)** For Fan(k), k odd, S contains a word with **x₀ = x₃ = x₅ = … = x_k = a** and p, q, t ≠ a (they are neighbours
> of h).

### 5. Exchanging colours

**Splits, arcs, patterns.** A *split* divides the colours into two pairs: ab ∣ cd, ac ∣ bd or ad ∣ bc. Take a word and a
split of which both pairs occur in it.

- An *arc* is a longest row of consecutive ring vertices with colours of one pair, its *type*. The types alternate
  around the ring. A ring edge between two arcs is a *change edge*.
- A *pattern* joins the change edges two by two by *chords* that do not cross (the order around the ring is never α, β,
  α′, β′ for two chords α, α′ and β, β′). A chord *separates* two arcs if it has one on each side.
- Two arcs are in one *block* if no chord separates them. An arc is *alone* if no other arc is in its block. "x₂ *with*
  q" means: the arcs of x₂ and q are in one block.

Example: the word d c b a c b a of p q t x₀ x₁ x₂ x₃, split ad ∣ bc. It has four arcs and four change edges, 1 to 4, and
two patterns. Mark that x₃ and p are *one* arc: the row of letters is a ring.

```
      x3 p | q t | x0 | x1 x2 |            chords 1-2 and 3-4:  blocks {x3 p, x0}, {q t}, {x1 x2}
      a  d | c b | a  | c  b  |            chords 2-3 and 1-4:  blocks {x3 p}, {x0}, {q t, x1 x2}
           1     2    3       4 (= back to the start)
```

(In general 4, 6, 8, 10 change edges have 2, 5, 14, 42 patterns.) All arcs of a block have one type: between arcs of
different type there is an odd number of change edges, so some chord has exactly one of its edges there. To *swap* a
block means to exchange the two colours of its type in all its arcs, once. This gives a word again.

**Three facts.** Two arcs A, A′ cut the rest of the ring into two *stretches*.

- **(P1)** *The two arcs next to an arc A are in one block exactly if A is alone.*
- **(P2)** *If A and A′ are in one block, every block of the other type lies in one of the two stretches between them.*
- **(P3)** *If A and A′ are in one block and O, an arc of the same type, is not in it, the block of O lies in one of the
  two stretches.*

*Proof.* (P1) Let α and β be the change edges at the two ends of A. *If a chord joins α and β,* it separates A from all
other arcs, so A is alone. On the way over A from the arc before it to the arc after it there are only the change edges
α and β, so no chord separates these two arcs, and they are in one block. *If not,* α is joined to some γ ≠ β. This
chord separates the two arcs next to A: the one at β is on the side of A, the one at α on the other side. And A is not
alone: let U be the arc next to γ on the side of A. U is not A, because γ is not β. Suppose a chord separates A and U.
It has one end on each of the two ways from A to U. One way goes out over α and comes back over γ. These two are taken,
so the end there is on the other side of the chord α, γ. The other end is on the side of A. So the two chords cross, and
this is excluded.
(P2), (P3) Let O be an arc that is not in the block of A and A′. Some chord separates O from A. It
does not separate A from A′. So the part of the ring that it cuts off, with O in it, lies in one stretch. The block of O
lies in this part. ∎

**Lemma 3 (consistency).** *Let w be a word of S, and take a split of which both pairs occur in w. Then w has a pattern
for which swapping any blocks of one type gives a word of S again.*

*Proof.* Let φ be a 4-colouring of H that shows w. A *chain* is a connected piece of the graph formed by the vertices of
H with colours of one pair and the edges between them. All vertices of an arc are in one chain. Two arcs are *linked* if
they are in one chain; the arcs of one chain form a *class*. The idea is that the classes of one type become the blocks.

*(i) K fills one side of the ring.* Let D consist of the vertices of K, the edges with an end in K without their ends
outside K, and the insides of the regions at vertices of K. D is open, and connected because K is. A point on the
boundary of D is on a triangle at a vertex of K, but not in D. So it is on a side of such a triangle that does not meet
K, or a vertex outside K, and by the lists these are the edges and vertices of the ring. So D does not meet the ring and
its boundary lies on the ring. Hence D is one whole side of the ring, and no vertex or edge of H is in it.

*(ii) Classes do not cross.* Let the arcs A₁, O₁, A₂, O₂ follow in this order around the ring, and let A₁, A₂ be linked
and O₁, O₂ be linked. *Then all four are in one chain.* (So this never happens if the A's and the O's have different
types.) Suppose they are not. There is a path P′ from A₁ to A₂ in the chain of the A's, and a path Q′ from O₁ to O₂ in
that of the O's. These have no common vertex: if the types differ, the colours on them differ; if the types are equal, a
common vertex would make the two chains one. So P′ and Q′ do not meet. Every ring vertex has a neighbour in K, and K is
connected. So the ends of P′ are also joined by a path W through D. P′ and W form a closed curve J without
self-crossing. W cuts D into two pieces, with the end of Q′ in O₁ on the boundary of one and its end in O₂ on the
boundary of the other. J does not meet these pieces, and they lie on different sides of J, because near an inner point
of W there are only W and the two pieces. So the ends of Q′ are on different sides of J. But Q′ does not meet J. This is
impossible.

*(iii) The pattern.* Choose one of the two types and call it the first. For every class of the first type let A₁, …, A_n
be its arcs in order around the ring. For each i draw a chord from the change edge at the end of Aᵢ to the one at the
beginning of Aᵢ₊₁, where A_{n+1} = A₁. (If n = 1, this chord joins the two ends of A₁.) Here is a ring, cut open, with a
class A₁, A₂, A₃ and a class B₁, B₂ of the first type; the O's are the arcs of the second type.

```
  | A1 | O1 | A2 | O2 | B1 | O3 | B2 | O4 | A3 | O5 |        blocks of the first type:   {A1, A2, A3}, {B1, B2}
  1    2    3    4    5    6    7    8    9    10   1        blocks of the second type:  {O1}, {O2, O4}, {O3}, {O5}
       '----'    |    |    '----'    |    |    '----'
                 |    '--------------'    |                  A: chords 2-3, 4-9, 10-1
                 '------------------------'                  B: chords 6-7, 8-5
```

*This is a pattern.* Every change edge is the end or the beginning of exactly one arc of the first type, so it is in
exactly one chord. Chords of one class do not cross, because the stretches from Aᵢ to Aᵢ₊₁ have no arc in common.
Another class of the first type lies in one of these stretches, by (ii) (B₁ and B₂ both between A₂ and A₃). So its
chords do not cross those of the first class.

*The blocks of the first type are the classes.* Two arcs of one class are not separated by a chord of their class, for
behind it there is only a stretch without arcs of the class. They are not separated by a chord of another class either:
behind it there is the stretch between two consecutive arcs of that class, and by (ii) our class lies in it as a whole
or not at all. Two arcs of different classes are separated: the second class lies between some Aᵢ and Aᵢ₊₁ of the first,
and the chord there separates it from the first.

*A block of the second type is a union of classes.* We have to see that two linked arcs O, O′ of the second type are not
separated. If a chord separates them, exactly one of them lies between some Aᵢ and Aᵢ₊₁, and the other lies between
other arcs of the class A₁, …, A_n; so n ≥ 2, and the order is Aᵢ, O, Aᵢ₊₁, O′. By (ii) O and O′ are not linked.

*(iv) The swap.* Take blocks of one type, so a union of classes. In all chains that contain one of their arcs exchange
the two colours of the type. This is a 4-colouring of H again: the ends of an edge with two colours of one pair are in
one chain, and otherwise their colours stay in different pairs. On the ring it changes exactly the chosen blocks. So the
new word is in S. ∎

> **How this is used.** To show that a word w is not in S, name a split, and give for *every* pattern of w some blocks
> of one type whose swap gives a word that extends or is known not to be in S. For if w were in S, one of these new
> words would be in S by Lemma 3.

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
of the word whose condition "When" holds. The swap named is a block then, and the new word extends (the colours of
h v₁ v₂ v₃ are given) or stands further down in the table. This proves that configuration 2 is not in T.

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

Now k is any odd number. In the special form of (S2) we cut the word in two. The *front* is p q t x₀ x₁ x₂ x₃. It ends
with a, and its first three letters, at the neighbours p, q, t of the hub, are not a. Behind it, at x₄, x₅, …, x_k,
stands *label*, a, *label*, a, …, a, where the labels are b, c or d. **A word of this form is given by its front and its
labels.** (Only after the swaps that are marked R below a word does not have this form.)

The fives v₁, v₂, v₃ are the *end piece*. The others form *couples* v₄v₅, v₆v₇, …, v_{k−1}v_k. There are as many labels
as couples; for k = 3 there are none. If the hub has the colour a, both fives of a couple see a and *their* label and
nothing else on the ring, except that the last five of all, v_k, also sees p.

```
     v3        v4 ---- v5     v6 ---- v7              h = a
      s  ----  o ----- s  --- o ----- s ---  p        s: the state; it stays if no label is s
       \      / \     / \    / \     / \
         a      label      a     label     a
```

**Lemma 4 (couples).** *Take a word of this form. Give the hub the colour a, and give v₁, v₂, v₃ colours so that each is
different from the colours of its neighbours, where for v₃ the neighbours v₄ and p are not looked at. Let s be the
colour of v₃. If s ≠ p, the word extends. If s = p and some label is p, it extends too.*

*Proof.* The hub can have the colour a, because none of p, q, t has it. Call the colour of v₃ the *state* at the
beginning, and that of the second five of a couple the state after this couple. If σ is the state before a couple with
label ℓ, the colours of the couple can be these:

- *σ ≠ ℓ:* the first five gets the colour other than a, ℓ, σ, and the second σ. The state stays.
- *σ = ℓ:* the first five gets one of the two colours other than a and ℓ, the second the other one. So each of these two
  colours can be the state after the couple.

Now go along the couples and keep the set P of all states that can be reached. At the beginning P = {s}. *If P has two
states, there are two after the next couple as well:* if ℓ is not in P, both stay; if ℓ is in P, then ℓ leads to the two
colours other than a and ℓ. *If P = {σ}, it stays or gets two states,* and it gets two if ℓ = σ. At the end we need a
state other than p. If s ≠ p, then P = {s} to the end, or it has two states then, and one of them is not p. If s = p, P
is {p} until the first label p, and from there on it has two states. ∎

**Lemma 5 (a swapped beginning).** *Take a word of Fan(k) in which p, q, t are not a and x₂, x₃, x₄, x₅, … are a, e, a,
e, …, where e is a colour other than a and p.*

- *Either this goes on up to x_k; then let g be the colour other than a, e and p.*
- *Or it goes on up to x_{2j−1} = e, where j ≥ 2; then x_{2j} has a colour g other than a and e, and behind it stands a,
  label, a, …, a.*

*If with the colour a for h one can give v₁ and v₂ colours that differ from those of their neighbours (v₃ is not looked
at), and v₂ ≠ g, the word extends.*

*Proof.* Let g′ be the fourth colour, besides a, e and g. v₂ is e or g′, and v₃ sees only a, e and v₂. So v₃ = g is
possible. As long as the alternation goes, the fives see on the ring only a and e. Colour them g, g′, g, …, so that odd
numbers get g. In the first case v_k = g ≠ p, and we are done. In the second v_{2j−1} = g. Then v_{2j} sees a, e and g
and gets g′; v_{2j+1} sees a, g and g′ and gets e. From there on it goes as in Lemma 4 with the state e ≠ p. ∎

*Example,* k = 7: d c d a d a b a b c a, with e = b, g = c and j = 3. v₁ = c, v₂ = b are possible. Then v₃, v₄, v₅ = c,
d, c, further v₆ = d, because it sees b, c, c, a, and v₇ = b, because it sees c, a, d and p = d.

### 8. How to read the proof

**Families and cases.** Section 9 has 14 families of words. For each there is a lemma, and its proof tells for every
pattern which blocks to swap. It is written in short form:

- *The arcs* are given by the names of their vertices; "…" means that the arc may go on, and then follow the arcs
  behind, which are not listed. **The last arc of the list and the first can be one arc,** because the row of letters is
  a ring. For example dcbdcda, ad ∣ bc, in F2 has the list p · qt · x₀ · x₁ · x₂x₃…. For k = 3 this is four arcs and not
  five: x₂, x₃ and p are together. If one of the labels is b or c, there is a change somewhere behind x₃, and they are
  two arcs.
- *The cases.* **For each pattern take the first case that applies.** So in case (3) one knows that (1) and (2) do not
  apply. "x₁ not with p", "x₁ alone" are said of the arcs of these vertices.
- *The swap.* "Swap x₁" means: swap the block of x₁. "Swap x₁ and L" means: swap the block or the blocks that contain x₁
  and L, each one once.
- *"The block of x₁ contains an arc behind x₂"* is a conclusion: x₁ is not alone, and the cases before exclude the
  other arcs of its type in the front. So its partner is further on in the ring, after x₂. Then (P2) says that the block
  of x₂ stays between the two.

**Why k does not matter.** Every case depends only on how the arcs of the front stand to each other and to those behind.
"Perhaps some labels" means that labels in the swapped block change too. *Which ones does not matter:* a changed label
is again a letter that the next lemma allows, and Lemma 4 asks only whether some label is p = d. Where a label d is
needed, the text says why there is one. An a behind the front changes only where the result is marked R.

**How results are written.** The letters after E and R are colours.

- `front` **→ E** cbc: Lemma 4 holds with v₁ v₂ v₃ = c b c. The reader checks, with the front given, that they fit. The
  last letter is not p, *or it is p and a label is p*.
- `front` **→ R** cb (e = b, g = c): Lemma 5 holds with v₁ v₂ = c b and these e and g. (Here the front ends with a e.)
- `front` **→ F2:** the new word is in the family F2.

**An example for all of this,** a word of the family F9 with k = 7: the front dcdadba with the labels b, c, so d c d a d
b a b a c a. For ab ∣ cd it has six arcs, so 5 patterns. Here they all are, with the cases of Lemma F9 below. The last
column has the colours of h, v₁, …, v₇.

<!-- BEGIN K7 -->
| Word | Split | Blocks | Case | Swap | New word | Then |
|---|---|---|---|---|---|---|
| dcdadbabaca | ab ∣ cd | {pqt} {x₀, x₂x₃x₄x₅, x₇} {x₁} {x₆} | F9 (1) | {x₁} | dcdacbabaca | abdcdcdb |
| dcdadbabaca | ab ∣ cd | {pqt} {x₀, x₇} {x₁, x₆} {x₂x₃x₄x₅} | F9 (1) | {x₁, x₆} | dcdacbabada | abdcdcbc |
| dcdadbabaca | ab ∣ cd | {pqt, x₆} {x₀, x₂x₃x₄x₅} {x₁} {x₇} | F9 (1) | {x₁} | dcdacbabaca | abdcdcdb |
| dcdadbabaca | ab ∣ cd | {pqt, x₁, x₆} {x₀} {x₂x₃x₄x₅} {x₇} | F9 (2) | {x₂x₃x₄x₅} | dcdadababca | acbcdcdb |
| dcdadbabaca | ab ∣ cd | {pqt, x₁} {x₀} {x₂x₃x₄x₅, x₇} {x₆} | F9 (3) | {x₆} | dcdadbabada | abcdcdbc |
<!-- END K7 -->

L is x₆ here, the first label that is not b. In rows 1 to 3 the result is `dcdacba` → E bdc: v₁ v₂ v₃ = b d c and s = c.
In row 1 the first label is b, so v₄ v₅ can be d c, and the state stays. The next label is c, the state itself; so v₆ v₇
can be d b or b d, and v₇ ≠ p = d leaves d b. In row 2 the label c is in the block of x₁ and has become d; that does no
harm. Row 4 is Lemma 5 with j = 3, the example given there. In row 5 the front stays as it is and L becomes d. The end
piece b c d has s = d = p, and it extends because a label is d now.

### 9. The proof

By (S2) S contains a word with x₀ = x₃ = x₅ = … = x_k = a and p, q, t ≠ a. Name the colours so that p = d and q = c.
Then t is b or d. x₁ and x₂ are not a, because x₀ = x₃ = a. So there are 12 fronts. For each let Σ be the set of colours
that v₃ can get in Lemma 4.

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

"Labels b, c" means that only these letters occur, not that both do. (The words of F4, F7 and F9 in which all labels are
b do extend, with the colour b for h, namely with v₁ v₂ v₃ = a d c for F4 and c a c for F7 and F9, and then d, c, d, c,
…. This does no harm: the lemmas are true for them too.)

**Lemmas F1 to F14.** *No word of these families is in S.* The proofs follow the box at the end of section 5 and are
written as section 8 says. In F4, F9, F10 and F13 *L is the first label of the type without a*. There the arc of x₂ ends
just before L, or with x_k if there is no L, and all arcs of the type without a behind x₁ are single labels.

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
- (2) **x₁ with t.** Then x₀ is alone by (P1). Swap x₀: `dcdcdba` → E bcd; a label is d, because no label has changed.
- (3) **Otherwise** the block of x₁ contains an arc behind x₂, perhaps that of p. By (P2) that of x₂ is x₂ and perhaps
  some labels b, c. Swap x₂: `dcdbdca` → E cbd; a label is still d, because d has the other type. ∎

**Lemma F4.** `dcdbcba`, labels b, c; ab ∣ cd; arcs pqt · x₀ · x₁ · x₂x₃…
- (1) **x₀ alone.** Swap x₀: `dcdacba` → E bdc.
- (2) **x₀ with x₂ only.** Swap x₀: `dcdacab` → R bd (e = b, g = c).
- (3) **Otherwise** the block of x₀ contains an arc behind L. x₁ and L lie between x₀ and that arc. So by (P2) their
  blocks consist of x₁ and labels c, which become d. (Often x₁ and L are in one block. It is swapped once.) Swap x₁ and
  L: `dcdbdba` → F3; the label L is d now. ∎

**Lemma F5.** `dcbdcba`, labels b, c; ac ∣ bd; arcs p · q · tx₀ · x₁ · x₂ · x₃…
- (1) **x₁ alone.** Swap x₁: `dcbdaba` → E cdc.
- (2) **x₁ with q.** Then t x₀ is alone by (P1). Swap t: `dcdbcba` → F4.
- (3) **Otherwise** the block of x₁ contains an arc behind x₂. By (P2) that of x₂ is x₂ and perhaps some labels b. Swap
  x₂: `dcbdcda` → F2. ∎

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
- (2) **x₂ alone.** Swap x₂: `dcdadab` → R cb (e = b, g = c).
- (3) **Otherwise** x₁ is with p, so by (P2) x₂ is not with x₀. As it is not alone, its block contains an arc behind its
  own. So there is a label c, L, between the two, and by (P2) the block of L consists of labels c, which become d. Swap
  L: `dcdadba` → E bcd; a label is d. ∎

**Lemma F10.** `dcdadca`, labels b, c; ac ∣ bd; arcs p · q · t · x₀ · x₁ · x₂x₃…
- (1) **x₁ not with p.** The block of x₁ is x₁, perhaps t, and perhaps some labels b. Swap x₁: `dcdabca` → E cdb, or, if
  t is in the block, `dcbabca` → E cdb.
- (2) **x₂ alone.** Swap x₂: `dcdadac` → R bc (e = c, g = b).
- (3) **Otherwise** x₁ is with p, so by (P2) x₂ is not with q or x₀. As it is not alone, its block contains an arc
  behind its own. So there is a label b, L, between the two, and by (P2) the block of L consists of labels b, which
  become d. Swap L: `dcdadca` → E cbd; a label is d. ∎

**Lemma F11.** `dcbacba`, labels b, c, d, at least one d; ac ∣ bd; arcs p · q · t · x₀x₁ · x₂ · x₃…
- (1) **x₂ with t.** Then x₀ x₁ is alone by (P1). Swap x₀: `dcbcaba` → E dcd; a label is d, because no label has
  changed.
- (2) **x₂ not with p.** The block of x₂ is x₂ and perhaps some labels b, d. Swap x₂: `dcbacda` → E dbc.
- (3) **Otherwise** x₂ is with p and not with t. By (P3) the block of t lies between p and x₂, where t is the only arc
  of its type. So it is alone. Swap t: `dcdacba` → E bdc. ∎

**Lemma F12.** `dcbadba`, labels b, c, d, at least one d; ad ∣ bc; arcs p · qt · x₀x₁ · x₂ · x₃…
- (1) **x₂ not with q.** The block of x₂ is x₂ and perhaps some labels b, c. Swap x₂: `dcbadca` → E cbd; a label is
  still d, because d has the other type.
- (2) **Otherwise** x₀ x₁ is alone by (P1). Swap x₀: `dcbdaba` → E cdc. ∎

**Lemma F13.** `dcbadba`, labels b, c; ab ∣ cd; arcs pq · tx₀ · x₁ · x₂x₃…
- (1) **x₁ not with p.** The block of x₁ is x₁ and perhaps some labels c, which become d. Swap x₁: `dcbacba` → F6 or
  F11, without or with a label d.
- (2) **x₂ alone.** Swap x₂: `dcbadab` → R cb (e = b, g = c).
- (3) **Otherwise** x₁ is with p, so by (P2) x₂ is not with t. As it is not alone, its block contains an arc behind its
  own. So there is a label c, L, between the two, and by (P2) the block of L consists of labels c, which become d. Swap
  L: `dcbadba` → F12. ∎

**Lemma F14.** `dcbadca`, labels b, c; ad ∣ bc; arcs p · qt · x₀x₁ · x₂ · x₃…
- (1) **x₂ not with q.** The block of x₂ is x₂ and perhaps some labels. Swap x₂: `dcbadba` → F13.
- (2) **Otherwise** x₀ x₁ is alone by (P1). Swap x₀: `dcbdaca` → E cdb. ∎

Every lemma leads only to families above it, so there is no circle. S contains a word of one of the families F6 to F14,
and by the lemmas it contains none. This contradiction proves Theorem A. ∎

## Part II. Proof of Theorem B

### 10. The configuration HexTail

Let N = 6 + 2m, m ≥ 0. K consists of the hub h, of x, y, z, w, u, and of the fives f₁, …, f₂ₘ; the ring is 1, 2, …, r
with r = 8 + 2m. Here is m = 1, configuration 344. For m = 0, configuration 8, leave out f₁, f₂, 9, 10 and join u and 8
to 1.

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

**T *contains* HexTail with hub N** if T has different vertices with the names of the vertices of K, and every ring
number names a vertex of T that is not one of these, such that around each vertex of K the neighbours in T, in cyclic
order, are those in its list, for T or for its mirror image. This is all that is used. *Two ring numbers could still
name the same vertex;* the next section excludes this. But two in the list of one vertex of K are different, by section
1.

(Theorem B is about these lists, for every N. For N = 6 and 8 they are configurations of RSST, see "Covers".)

### 11. The ring of HexTail

**For the row of fives,** if m ≥ 1, take gᵢ = fᵢ in Lemma 1, so g₀ = u, g_{n+1} = 1, n = 2m; then yᵢ = 8 + i. The rest
needs one more lemma.

**Lemma 6 (paths).** *Let P be a path with d edges in the drawing of HexTail, from one ring vertex to another, with all
other vertices of P in K. On each side of P count vertices, in K or on the ring, that are neighbours of a vertex of P in
K.*

1. *Let 3 ≤ d ≤ 5, and let the counted ring vertices be known to differ in T from one end of P. If at least one vertex
   is counted on each side, for d = 5 at least two, then the ends of P are different in T.*
2. *Let 2 ≤ d ≤ 4, and let all ring vertices be different in T. If at least one vertex is counted on each side, for
   d = 4 at least two, then the ends of P are not adjacent in T.*

*(Two ring vertices counted on one side have to be different in T.)*

*Proof.* If the ends were equal (1) or adjacent (2), P would become a circuit C of T with d, or d + 1, edges, so at
most 5. Its vertices are those of P in K and the ends. So no counted vertex is on C; in (1) the ends are one vertex,
from which the counted ring vertices differ. Every counted vertex is joined by an edge to a vertex of P in K, and the
cyclic order around that vertex is that of its list. So by (Sides) the vertices counted on the two sides of P are on the
two sides of C. This contradicts (∗). ∎

**Lemma 7.** *If T contains HexTail, then all ring vertices are different, and no two of 4, 8, 10, 12, …, r are
adjacent.*

*Proof.* Two ring vertices with a common neighbour in K are different. This settles 1, 2, 3 (at h), 3, 4, 5 (at x), 5,
6, 7 (at z), 7, 8 (at w), and 8, 1 if m = 0 (at u). If m ≥ 1, Lemma 1 (a) shows that 8, 9, …, r are different from 1, 2,
3, and (b) that they are different from each other. The other pairs follow from Lemma 6, part 1, with these paths; here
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
neighbour in K, in the second (1 and 2) from 8 + i by Lemma 1 (a). *No pair is left out.* Among the 28 pairs of 1, …, 8
there are 11 with a common neighbour for m = 0, and the first table has the 17 others (for m ≥ 1 the pair 1, 8 is
settled by Lemma 1). The pairs of 4, 5, 6, 7 with 9, …, r are the second table, and those of 1, 2, 3 and of 8, …, r with
9, …, r are settled by Lemma 1.

*Not adjacent:* two of 8, 10, …, r by Lemma 1 (c); 4 and the others by Lemma 6, part 2, j = 1, …, m:

<!-- BEGIN BLOCKS -->
| pair | and | path between them | on one side | on the other side |
|---|---|---|---|---|
| 4 | 8 | x, h, u | w, y | 1, 2 |
| 4 | 8 + 2j | x, h, f₂ⱼ | u, y | 1, 2 |
<!-- END BLOCKS -->
∎

**So (K) of section 3 is true for HexTail:** the ring vertices are different; two that follow each other on the ring
follow each other in the list of a vertex of K, and the other way round; K is connected. Hence (S1), Lemma 2 and Lemma 3
hold. Words are written in the order 1 2 … r.

### 12. Words of the special form

We use Lemma 2 with this set.

<!-- BEGIN REDUCER-B -->
| M | Tree | |
|---|---|---|
| h, x, z, u, f₂ⱼ, 4, 8, 8 + 2j | h–x, x–z, x–4, h–u, u–8, h–f₂ⱼ, f₂ⱼ–8 + 2j | j = 1, 2, …, m |
<!-- END REDUCER-B -->

That no other edge with both ends in M has an end in K is seen from the lists, and no two ring vertices in M are
adjacent by Lemma 7. So:

> **(S2′)** S contains a word with **a at 4, 8, 10, …, r** and not at 1, 2, 3, 5, 6, 7 (they are neighbours of h, x or
> z).

**The row of couples** is as in section 7, with these names:

| | front | first letter, called p | behind the front | end piece | its last vertex | couples |
|---|---|---|---|---|---|---|
| Fan(k) | p q t x₀ x₁ x₂ x₃ | p | x₄, x₅, …, x_k | v₁, v₂, v₃ | v₃ | v₄v₅, …, v_{k−1}v_k |
| HexTail | 1 2 3 4 5 6 7 8 | 1 | 9, 10, …, r | x, y, z, w, u | u | f₁f₂, …, f₂ₘ₋₁f₂ₘ |

Again the front ends with a, and its first three letters, at the neighbours 1, 2, 3 of the hub, are not a. **Lemma 4 is
true for HexTail with these names, with the same proof:** both fives of a couple see a and their label and nothing else
on the ring, and the last five also sees the vertex 1. For u the neighbours f₁ and 1 are not looked at. Lemma 5 is not
needed here. After E stand the colours of x y z w u.

Take a word as in (S2′), and name the colours so that the vertices 1 and 2 have b and c; so p = b. Then 3 is b or d, and
there are 12 choices for 5, 6, 7. Of these 24 fronts 23 always extend, by Lemma 4 with these colours of x y z w u; the
last letter is never b.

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

The front that is left is `bcdacdba` → E bdacb. The last letter is b = p, so by Lemma 4 the word extends if a label is
b. Hence S contains a word with this front and labels c, d only. By Lemma T5 below it does not.

### 13. The smallest case in full: configuration 8

For m = 0 there are no labels. The table above leaves only the word bcdacdba. It is not in S, by the next table. It has
*every* pattern of five words, 2 + 5 + 5 + 2 + 5 = 19. The blocks are in braces. The new word extends (the colours of h
x y z w u are given) or stands further down. So this table proves Theorem B for N = 6. The column "Case" names the case
of the general proof in section 14, which does not use this section.

<!-- BEGIN K8 -->
| Word | Split | Blocks | Case | Swap | New word | Then |
|---|---|---|---|---|---|---|
| bcdacdba | ab ∣ cd | {781, 4} {23} {56} | T5 (1) | {23} | bdcacdba | adbadc |
| bcdacdba | ab ∣ cd | {781} {23, 56} {4} | T5 (2) | {4} | bcdbcdba | below |
| bcdbcdba | ac ∣ bd | {1} {2, 5, 8} {34} {67} | T4 (1) | {34} | bcbdcdba | below |
| bcdbcdba | ac ∣ bd | {1, 67} {2, 5} {34} {8} | T4 (1) | {34} | bcbdcdba | below |
| bcdbcdba | ac ∣ bd | {1} {2, 8} {34, 67} {5} | T4 (2) | {5} | bcdbadba | below |
| bcdbcdba | ac ∣ bd | {1, 34, 67} {2} {5} {8} | T4 (2) | {5} | bcdbadba | below |
| bcdbcdba | ac ∣ bd | {1, 34} {2} {5, 8} {67} | T4 (3) | {67} | bcdbcbda | below |
| bcbdcdba | ad ∣ bc | {123, 5} {4} {6, 8} {7} | T1 (1) | {4} | bcbacdba | adbadc |
| bcbdcdba | ad ∣ bc | {123, 5, 7} {4} {6} {8} | T1 (1) | {4} | bcbacdba | adbadc |
| bcbdcdba | ad ∣ bc | {123} {4, 6, 8} {5} {7} | T1 (2) | {123} | cbcdcdba | abdacb |
| bcbdcdba | ad ∣ bc | {123} {4, 8} {5, 7} {6} | T1 (2) | {123} | cbcdcdba | abdacb |
| bcbdcdba | ad ∣ bc | {123, 7} {4, 6} {5} {8} | T1 (2) | {123, 7} | cbcdcdca | abcadb |
| bcdbadba | ab ∣ cd | {781, 45} {23} {6} | T2 (1) | {23} | bdcbadba | adbcdc |
| bcdbadba | ab ∣ cd | {781} {23, 6} {45} | T2 (2) | {45} | bcdabdba | acbadc |
| bcdbcbda | ab ∣ cd | {81, 4, 6} {23} {5} {7} | T3 (1) | {23} | bdcbcbda | adcabd |
| bcdbcbda | ab ∣ cd | {81, 4} {23} {5, 7} {6} | T3 (1) | {23} | bdcbcbda | adcabd |
| bcdbcbda | ab ∣ cd | {81} {23, 7} {4, 6} {5} | T3 (1) | {23, 7} | bdcbcbca | adbadc |
| bcdbcbda | ab ∣ cd | {81, 6} {23, 5} {4} {7} | T3 (2) | {4} | bcdacbda | abdabc |
| bcdbcbda | ab ∣ cd | {81} {23, 5, 7} {4} {6} | T3 (2) | {4} | bcdacbda | abdabc |
<!-- END K8 -->

*The first row as an example.* The arcs of bcdacdba for ab ∣ cd are 781, 23, 4, 56. For the pattern with 781 and 4 in
one block, 23 is alone. Its swap gives bdcacdba, and it extends: x = d sees 3 = c, 4 = a, 5 = c, z = a, y = b and h = a,
and so on around y, z, w and u with their lists.

### 14. The general case

**Lemmas T1 to T5.** *No word with the front and the labels named is in S.* They are read as section 8 says. Here p = b
is the first letter of the word.

**Lemma T1.** `bcbdcdba`, labels c, d; ad ∣ bc; arcs 123 · 4 · 5 · 6 · 7 · 8…
- (1) **4 alone.** Swap 4: `bcbacdba` → E dbadc.
- (2) **Otherwise** the block of 4 contains an arc behind 5. By (P2) the block of 1 does not contain 5: it is 123,
  perhaps 7, and perhaps some labels c. Swap 1: `cbcdcdba` → E bdacb, or, if 7 is in the block, `cbcdcdca` → E bcadb.
  Mark that the first letter is c now. So p = c, and the last letter b is not p. ∎

**Lemma T2.** `bcdbadba`, labels c, d; ab ∣ cd; arcs 1 · 23 · 45 · 6 · 78…
- (1) **2 not with 6.** The block of 2 is 23 and perhaps some labels. Swap 2: `bdcbadba` → E dbcdc.
- (2) **Otherwise** 45 is alone by (P1). Swap 4: `bcdabdba` → E cbadc. ∎

**Lemma T3.** `bcdbcbda`, labels b, c, d; ab ∣ cd; arcs 1 · 23 · 4 · 5 · 6 · 7 · 8…
- (1) **2 not with 5.** The block of 2 is 23, perhaps 7, and perhaps some labels. Swap 2: `bdcbcbda` → E dcabd, or, if 7
  is in the block, `bdcbcbca` → E dbadc.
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
family named here. On the matrix of that file it then confirms: the merge of (S2) or (S2′) is safe by Lemma C of L004;
every word that they allow extends (all colours tried) or is in a family; for every word of every family of that size
and *every* pattern the case of the text leads to a word that extends or is in a family above. Apart from this proof,
the checker of Stage 1 finds each of the five D-reducible.

**Read from this text** are the tables between the marks, the picture of HexTail, the two theorems word by word, and of
the 19 lemmas F and T all but the reasons: front, labels, split, arcs, the condition of each case, the swap, and the
results.

- *Up to 17 ring vertices* (k ≤ 13, N ≤ 14): the lemmas are followed for every word and pattern, 523132 pairs, and every
  case and every result occurs; also the circuits of Lemma 1, the paths of Lemma 7, and the sets M. Of the words of the
  families only those of F4, F7 and F9 with all labels b extend. (P1) to (P3) and step (iii) of Lemma 3 are tried for
  all patterns with up to 14 arcs.
- *For every size at once:* a second proof of the 19 lemmas, by the crossing test of the draft
  [L019](../notes/draft-L019-rows-of-fives.md), section 5. The program finds the swaps for it by itself, and they are
  not always those of this text. That this test is enough is a hand proof in that draft.
- *Second ways* (second program): the families and results are those of the drafts named below; the lemmas hold if all
  swaps are tried, with patterns made in another way; Lemmas 4 and 5 against trying all colours, for every front and up
  to three couples.
- *Damage* (second program): 12 false changes of the program are refused, and of this text 1006 false changes of the
  lemmas, 2388 of the tables and 86 of the statements, numbers and picture; 12 changes that leave the text true are
  accepted and listed there.

**Not checked by any program,** so by hand only: (∗) and (3.3) are quoted; the paragraph under "Covers" on RSST's words
(automated readers compared these with page images of the paper, pages 3 to 5 and 8 to 11 of the authors' copy, on
2026-12-28; no person has, as far as we know); the definitions; Lemmas 1 to 7 as general statements; the wording of (K),
(S1), (S2) and (S2′); the reasons given in the cases and in the examples; all pictures but that of HexTail; everything
for larger sizes but the crossing test. A false change there is accepted.

Result: passed, 2026-12-28.

## Record

**Prior work.** *Neither the statements nor the two reducers (the sets M) are claimed as new.* The public repository
`github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence; its pages name Jeff Patti, with an AI
assistant, as authors) states that Fan(k) for every k ≥ 3 (as "n−3 fan", n = k + 3) and HexTail for every N ≥ 6 are
reducible, and reports this as checked by the Lean kernel. Its page on the fans calls the result for all n "believed to
be a new result", and says that n = 6, 7 and 9 are checked there one at a time and the other n by one finite check. The
name HexTail and the reducer of Theorem B are taken from there. The reducer of Theorem A was found here by a search; for
k ≥ 5 it is the one that the page there draws. Those Lean proofs were not built or judged here. The page also names hand
proofs for single fans, by Franklin (k = 3), Winn and Chojnacki (k = 4), and Chojnacki (k = 5, 6), and a conjecture of
Bernhart (1974) for every k; these papers were not opened. What is added here is a proof for all odd k, and for all even
N, that can be followed by hand.

**Sources in this repository.** Theorem A is Theorem O of the draft [L016](../notes/draft-L016-odd-fans.md), Theorem B
is Theorem 1 of the draft [L019](../notes/draft-L019-rows-of-fives.md). F1, …, F14 are D4, Z, V2, V1, X1, X0, G1, G2,
G3, G4, H1, H2, H3, H4 there. Three readers besides the writer have gone through L016 or its source, two through L019,
and refuted neither theorem. The history of the search is in the drafts.

**Different from the drafts:** one Lemma 1 serves both theorems; the contraction (Lemma 2) is said once, and in Theorem
A no edge has to be deleted; Lemma 5 replaces four colourings written out; in F4 two cases are one, and neither F4 nor
F9 needs a colouring with the colour b for h any more; in Lemma 7, row 6 and 8, y is counted and not h, because h is no
neighbour of the path; in row 4 and 8 + 2j, y and not w.

**Two readers of the first form** (commit bdccc74) went through every proof and every case by hand, and followed the
lemmas with programs of their own, written from the text alone, one of them up to 17 ring vertices. Neither found a
false step in a proof. One read as a student, from this text alone as far as possible: that was enough for Theorem A, but
Theorem B needed L004. Mended after their reports:

- *Lemma F4 (3):* "swap x₁ and L" could be read as two swaps, one after the other. If both are in one block, the second
  undoes the first. That happens in 27 of the 63 pairs of a word and a pattern of this case for k = 5, 7, 9.
- *Lemmas 4 and 5* did not say that the ring neighbours of the hub are not a. It was true wherever they are used.
- *Lists of arcs:* that the last arc and the first can be one was said in half a sentence only.
- *Families:* it was said that a few words of F7 and F9 extend; F4 had been left out.
- *Lemma 6* could be read as counting any vertex of K. Only neighbours of the path were counted, and are.
- *Theorem B* was stated with words of RSST that were not explained. It is stated by lists of neighbours now, and what
  is needed for RSST's words is under "Covers". For the fans that paragraph had no reason.

New since then, and read besides the writer by the third and the fourth reader: the order in two parts; section 8 with
its table for k = 7 (instead of one for k = 5); section 13 with its table; the picture in Lemma 3; the proofs of (P1),
Lemma 3 (ii) and (iii), and Lemma 4 in more words; the statement of Theorem B and the paragraph under "Covers"; the
names of Lemmas 2 to 7.

**A third reader,** independent of the first two, went through this form: by hand section 1, Lemmas 1 to 7, the 14
lemmas F and the 5 lemmas T with every case, and the tables RING, ARMS and BLOCKS; with programs of his own the other
tables, the lemmas F for k up to 11, and the lemmas T for m up to 3. He found no false step and no false entry. Wrong,
or not said, and mended: "appears" under "Covers" left out the mirror image; the steps for an adoption held only if this
file is adopted before the proposal on short walks, and left out some links; the word constant on the set M of Theorem B
was called (S3), which is the name of the Kempe step in that proposal, and is (S2′) now. The number (S2) and
those of the lemmas still have other meanings there, so they have to be cited with the file.

**A fourth reader, and a comparison with the paper,** 2026-12-28. The fourth, automated like the others, went through
the whole text by hand and with separate programs, the lemmas F for k up to 11 and the lemmas T for m up to 3, and found
no false step, case, table entry or colouring. Another compared (2.1), (3.3) and the definitions with page images of the
paper, and one more tried to refute that comparison. Until then nobody had opened the paper for this text; "appears" was
said from memory. *They agree with the paper* but for the mirror image, which comes from "isomorphic" there, as is said
under "Covers" now. What was mended:

- *(K)* did not say that two ring vertices that follow each other in the list of a vertex of K follow each other on the
  ring, though step (i) of Lemma 3 uses it. It is seen from the lists of Fan(k) and of HexTail.
- *Said wrongly:* what RSST's (3.3) says. That the order around a vertex is kept is a consequence of it, and it may be
  reversed.
- *Wording* in Lemma 5 and in the example for the list of arcs in section 8.

*Not checked by them:* the proofs of (2.1) and (3.3), which the paper does not give in full.

**Length.** Both are proofs in words for whole families. They have no list, so no value in the columns "List" and "Word
by word" of the draft L012.

<!-- BEGIN ADOPTION -->
## What adopting this would take

This section and the box at the head go when the file is adopted. The collaborator would have to

1. read the text, and compare what is quoted of RSST with the paper: (2.1) (p. 4), (3.3) (p. 10), and the words
   "configuration" (p. 4) and "appears" (p. 5) under "Covers" (automated readers did this on 2026-12-28; no person has,
   as far as we know);
2. move the file to `lemmas/L…-odd-fans.md` with the next number that no lemma and no draft in `notes/` has (the
   program finds any `lemmas/L*-odd-fans.md`), put the number into the title, set the status to "checked", delete this section, the box,
   and the sentence in brackets under "Covers", and mend what "Status" and "Record" say about who has read it;
3. add a row to the index in `lemmas/README.md`; its last cell has to begin "configurations 324, 344 and 622 (",
   because 2 and 8 are covered already;
4. change `README.md`: coverage from 7 to 10, "Covered so far", and the certificate lines still unread from
   1,274,780,385 to 1,274,664,727 (`results/stage2_closure.csv`; the line below it, an estimate, was not computed
   again). (Steps 3 and 4 are for the case that this file is adopted before the proposal on short walks. If Part III of
   that one is adopted already, 344 is covered too, and only 324 and 622 are new; the numbers for every order are in the
   last section of that proposal);
5. in `src/make_overview.py` add the number to `ADOPTED`, take steps 1 and 3 out of the list in `steps` (they would
   bring nothing new, and the program refuses such a step), mend the sentences of its section 6 that name steps by
   number or this file, and run it; in `src/test_overview.py` leave out the new number where the adopted lemmas are
   compared with the files in `lemmas/certificates/` (this proof has no such file);
6. mend the links to this file in the drafts L016, L019 and L021 and in the proposal on short walks, and write the entry in
   `notes/log.md`.

Steps 2, 3 and 5 but for the sentences were tried on a copy: the programs then pass, and count 10 of 633.
<!-- END ADOPTION -->
