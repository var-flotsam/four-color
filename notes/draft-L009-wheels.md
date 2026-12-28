# L009 — Wheels whose rim is made of single 6-vertices and pairs of 5-vertices

**Status:** draft (proof written by hand; every finite step checked by computer for all members with ring size
at most 14 and for configurations 8, 19 and 100; read by an independent reader, whose corrections are taken in,
see "Record"; not adopted; not formalized). Nothing here is counted as coverage.

**What this is.** One proof for infinitely many configurations: a vertex together with all its neighbours, where
the neighbours have degrees 5 and 6 and the 5-vertices come in adjacent pairs. The proof merges every second
ring vertex, shows in a few lines that all colourings the merge allows extend into the configuration, with at
most one exception, and removes the exception by one Kempe step. Nothing in it is a table that grows with the
configuration. (The words used here are defined below.)

**What it rests on.** Only adopted statements: from L004 the Setting, the consequences of RSST's (2.1) and (3.3)
stated at the start of its Lemma C, and Lemma C itself (through its parts C0, C1 and C4). No draft is cited. The
section "What is used, exactly" gives the list. RSST is Robertson, Sanders, Seymour and Thomas, *The Four-Colour
Theorem*, J. Combin. Theory Ser. B 70 (1997); the paper was not opened when this draft was written. Its
statements are taken as L004 quotes them. Three of its definitions, *configuration*, *appears* and *minimal
counterexample*, are not written out in L004; they are given below. Automated readers compared them with the
paper on 2026-12-28 (pages 3 to 5 of the authors' copy); no person has, as far as we know. The mirror image is
not in RSST's word *appears*; it comes in because their (2.2) is about all configurations isomorphic to one of
the 633, and an isomorphism may be a reflection (p. 5).

**Relation to the literature.** According to summaries of secondary sources (no paper was opened), Birkhoff
proved in 1913 that a vertex all of whose neighbours have degree 5, and a vertex of even degree all of whose
neighbours have degree 6, cannot occur in a minimal counterexample. For even degree these are two special cases
of the statement below.

**The whole statement was reported outside.** The public repository `github.com/jepatti/four-color` (commit c7883e4
of 2026-12-24, MIT licence; its page names Jeff Patti, with an AI assistant, as authors) has it for every size,
reported as checked by the Lean kernel: `Wheels.reducible_pair` in `lean/Extras/Wheels` for at least one pair, and
`Wheels.reducible_six` for an even number of sixes. It credits the first to Franklin (1922), who proved the case of
one pair for an even hub and said that the odd case could easily be shown, and the second to Birkhoff (1913); it knows
of no earlier proof of the odd case for every order of the units at once. For one pair it also has a proof by hand
with the idea used here: two colours are left at each rim vertex, a circuit can be coloured from such lists unless it
is odd and all lists are equal, and one Kempe step settles that case. Nothing of it was built or judged here, and the
papers were not opened. **No novelty is claimed for L009.** See section 5 of
[outside-families.md](outside-families.md).

## Statement

**Graphs.** Graphs are finite. A *loop* is an edge whose two ends are the same vertex; *parallel* edges are
different edges with the same two ends. A *circuit* is a closed path without repeated vertices. A *plane graph*
is a graph drawn on the sphere, or in the plane, without crossings; a graph is *planar* if it can be drawn so.
The *regions* of a plane graph are the connected pieces that remain when the drawing is taken away. A vertex, an
edge and a region are *incident*, two at a time, if one lies on the boundary of the other. A *triangulation* is
a plane graph without loops in which every region is bounded by three edges.

**Colourings.** Colours are a, b, c, d. A *4-colouring* of a graph gives every vertex one of them, so that the
two ends of every edge have different colours.

**Minimal counterexample.** As in RSST, this is a plane graph without loops that has no 4-colouring and for
which the number of vertices plus the number of edges is as small as possible.

**Configurations.** A *configuration* is a connected plane graph K together with a number for each vertex, the
*degree* prescribed for it. K *appears* in a triangulation T if, for K or its mirror image,

- K is an *induced subgraph* of T: its vertices and edges are vertices and edges of T, and every edge of T
  between two vertices of K belongs to K;
- every finite region of K is a region of T;
- every vertex of K has in T exactly as many edges as its prescribed degree says.

(RSST, p. 4, ask four more things of a configuration: every finite region is a triangle; deleting a vertex
leaves at most two components, and if it leaves two, the prescribed degree is the number of its edges in K plus
2; the prescribed degree is at least 5, equal to the number of edges in K for a vertex not on the boundary of
the infinite region, and larger for the others; the ring size (the number of ring vertices, next section) is at
least 2. The wheels below satisfy this: their finite regions are triangles; deleting one vertex leaves a
connected graph; the hub has d ≥ 5 edges, all in K; a rim vertex has 3 edges in K and prescribed degree 5 or 6;
and the ring size is at least 6.)

Let d ≥ 5. The *wheel* K consists of a vertex h of degree d, the *hub*, and its d neighbours v₁, …, v_d,
numbered in their order around h (indices mod d), the *rim*. The edges of K are the d edges hvᵢ and the d edges
vᵢvᵢ₊₁, and no others. Its finite regions are the d triangles hvᵢvᵢ₊₁. Every rim vertex has prescribed degree 5
(a *five*) or 6 (a *six*).

A *cutting into units* divides the rim into parts, called *units*, each of which is either one six or a *pair*,
that is, two fives vᵢ, vᵢ₊₁ that are neighbours on the rim.

**L009.** Suppose that the rim of the wheel K has a cutting into units and, if d is odd, that not all rim
vertices are sixes. Then K does not appear in a minimal counterexample to the Four Colour Theorem.

**The hypothesis in other words.** Call a longest stretch of consecutive fives on the rim a *run*.

- *There is a six.* A cutting exists exactly if every run has even length, and then there is only one. (The
  sixes are units by themselves, so each run has to be divided into neighbouring pairs, starting from its end. A
  run of four fives, for instance, is two pairs, in one way only.)
- *All rim vertices are fives.* A cutting exists exactly if d is even, and then there are two; either may be
  used. So the rim of d fives is included for d = 6, 8, 10, …

Not covered: rims with a run of odd length (among them all fives with d odd), and all sixes with d odd. The
statement says nothing about whether these can appear in a minimal counterexample.

## The free completion

The free completion S₀ of K is K together with its *ring*, a circuit drawn around K. The *ring vertices* are:

- for each i a vertex sᵢ joined to vᵢ and vᵢ₊₁ (the vertex *shared* by them);
- for each six vᵢ one more vertex mᵢ joined to vᵢ (its *middle*).

The ring is, in this order,

    s₀, [m₁], s₁, [m₂], s₂, …, [m_d], s_d = s₀,

where [mᵢ] is there only if vᵢ is a six. There are no edges other than those of K, the ring edges and the edges
named.

*This is the free completion.* The regions inside the ring are triangles: h vᵢ vᵢ₊₁, vᵢ vᵢ₊₁ sᵢ, and for each vᵢ
the triangle vᵢ sᵢ₋₁ sᵢ (a five) or the triangles vᵢ sᵢ₋₁ mᵢ and vᵢ mᵢ sᵢ (a six). A five has the neighbours h,
vᵢ₋₁, vᵢ₊₁, sᵢ₋₁, sᵢ, which are 5, and a six also has mᵢ. No edge except the ring edges joins two ring vertices.
These are the properties that define the free completion, and RSST say that it is unique.

*Ring size.* r = d + (number of sixes). A six counts 2 in this sum and a pair counts 1 + 1, so

> r = 2 · (number of units).

A unit has at most two rim vertices and d ≥ 5, so there are at least three units and r ≥ 6. (L004 uses r ≥ 6.)
For later use: every triangle inside the ring has a vertex in K, so at most one of its three edges is a ring
edge.

**The sets N and B.** Fix a cutting into units. Let N consist of all middles and of all sᵢ for which vᵢ, vᵢ₊₁
form a pair. Let B consist of the other ring vertices: the sᵢ for which vᵢ and vᵢ₊₁ lie in different units.

**Claim 1.** (a) Around the ring, vertices of B and N alternate. (b) Every rim vertex v is joined to exactly one
vertex of N, which we call n(v). Every vertex of N is n(v) for some v. (c) Every vertex of B is joined to
exactly two rim vertices, vᵢ and vᵢ₊₁ for some i, and they lie in different units.

*Proof.* Walk along the rim from unit to unit. Between two consecutive units there is one vertex of B. While
passing a unit one meets one more ring vertex: a six vᵢ gives sᵢ₋₁ ∈ B, mᵢ ∈ N, sᵢ ∈ B; a pair vᵢ, vᵢ₊₁ gives
sᵢ₋₁ ∈ B, sᵢ ∈ N, sᵢ₊₁ ∈ B. This shows (a). A six has the ring neighbours sᵢ₋₁, mᵢ, sᵢ, and a five of a pair has
two, one in N and one in B. This shows (b). (c) is the definition of B. ∎

## Four facts about the triangulation outside K

Let T be a minimal counterexample in which K appears. What we use of it, as in L004, is:

- *every planar graph without loops that has fewer vertices than T and no more edges has a 4-colouring*, because
  its number of vertices plus edges is smaller. (This is a consequence of the definition and could not replace
  it: the next statement is made by RSST for their definition only);
- by (2.1), T is a triangulation without *short circuits*, that is, without circuits of at most 5 edges that
  have a vertex of T on each side, at least two on each side if the length is 5. It has no loops and no parallel
  edges;
- by (3.3) there is a *projection* φ from S₀ to T, which sends vertices, edges and regions to vertices, edges
  and regions, sends incident objects to incident objects and is the identity on K. Two different vertices have
  the same image only if both are ring vertices, two different edges only if both are ring edges, two different
  regions never;
- a ring vertex goes to a vertex outside K (C0 of L004). At a vertex x of K, φ sends the edges of S₀ at x
  one-to-one onto the edges of T at x (L004, start of Lemma C); in both graphs their number is the prescribed
  degree of x.

H is T with the vertices of K deleted. Number the ring vertices 1, …, r in their order (mod r), and let ℓ(i) =
φ(i), a vertex of H. The map ℓ need not be one-to-one: ℓ(i) = ℓ(j) is possible for i ≠ j. We speak of
*positions* 1, …, r, and regard B and N as sets of positions.

A *ring colouring* gives each position a colour, with different colours at i and i+1. It is written as a word of
r letters. It *extends* if some 4-colouring of S₀ has these colours on the ring. H *shows* a ring colouring κ if
some 4-colouring f of H has f(ℓ(i)) = κ(i) for all i.

**Fact 1.** For every 4-colouring f of H, the map i ↦ f(ℓ(i)) is a ring colouring, and it does not extend.

*Proof.* The positions i and i+1 have a common neighbour in K, so ℓ(i) ≠ ℓ(i+1) (C1 of L004). The image of the
ring edge from i to i+1 is incident with both, so it joins them; both lie outside K, so it is an edge of H.
Hence the colours at i and i+1 differ.

Suppose that a 4-colouring g of S₀ has g(i) = f(ℓ(i)) for all i. Colour T by f on H and by g on K. An edge of T
with both ends in H is an edge of H, and its ends differ. Every other edge of T has an end x in K, so it is the
image of an edge xy of S₀. If y is in K, its ends have the colours g(x) ≠ g(y). If y is a ring vertex, its ends
are x and ℓ(y), with the colours g(x) and f(ℓ(y)) = g(y) ≠ g(x). So T has a 4-colouring, a contradiction. ∎

**Fact 2.** Add to H new vertices z₁, …, z_r and z and the edges zᵢℓ(i), zᵢzᵢ₊₁ and zzᵢ for all i (mod r). The
graph H⁺ obtained is planar.

(L004 derives this from RSST's (3.4), whose proof the paper omits, and (2.1); see "What is relied on" there.
Here is a proof that does not use (3.4).)

*Proof.* Draw S₀ in a round closed disc Δ whose boundary is the ring, and T on the sphere. We build a continuous
map Φ from Δ to the sphere. On vertices Φ = φ, and every edge of S₀ is mapped homeomorphically onto its image
edge. Let t be a triangle of S₀ inside the ring. At most one of its edges is a ring edge, so its three edges
have three different images. These are incident with the region φ(t), so they are its three edges. T has no
loops and no parallel edges, so the closed region φ(t) is a closed disc bounded by these edges, and Φ, already
defined on the boundary of t, maps it homeomorphically onto the boundary of φ(t). A homeomorphism between the
boundaries of two closed discs extends to the discs (map radii to radii). Do this for each t.

The inside of Δ consists of the vertices of K, the open edges that are not ring edges, and the open triangles. φ
sends different ones among these to different ones, so Φ is one-to-one inside Δ. The images are vertices of K,
edges with an end in K, and regions of T, so none of them meets the drawing of H. Now draw inside Δ a slightly
smaller circle, points z₁, …, z_r on it in the order of the ring, short disjoint arcs from zᵢ to the ring vertex
i, the centre z, and the radii from z to the zᵢ. The image of this picture under Φ, together with H, is a
drawing of H⁺ without crossings. ∎

**Fact 3 (the merge).** Suppose no edge of H joins two different vertices among the ℓ(i), i ∈ B. Then H has a
4-colouring f in which all ℓ(i), i ∈ B, have the same colour.

(This is the step "H′ has a 4-colouring" in the proof of Theorem B(c) of L004, for a merge with one block that
contains no two neighbouring positions. In this case the proof is shorter.)

*Proof.* In H⁺ delete all zᵢ with i not in B. Then *contract* the edges zzᵢ and zᵢℓ(i) for all i in B, that is,
make their ends one vertex. What is left is the graph H′ that arises from H when all ℓ(i), i ∈ B, are made into
one vertex: by Claim 1(a), every edge zᵢzᵢ₊₁ has an end that was deleted. (An edge zᵢℓ(i) whose ends have
already become one vertex is deleted.) Deleting and contracting keep a graph planar, so H′ is planar. It has no
loop, by the assumption and because H has none. It has fewer vertices than T, since K was deleted, and no more
edges. So it has a 4-colouring, by the first of the properties of T listed above. Give every vertex of H the
colour of the vertex of H′ it became part of. ∎

**Fact 4 (one Kempe step).** Let ω be the ring colouring with a at all positions of B and b at all positions of
N, and let β be in B. If H shows ω, then H also shows

- (i) a ring colouring that arises from ω when b is changed to d at the positions of some set U ⊂ N that is
  neither empty nor all of N, or
- (ii) the ring colouring that arises from ω when a is changed to c at the position β and nowhere else.

*Proof.* Let f be a 4-colouring of H that shows ω. A *bd-chain* is a connected component of the graph formed by
the vertices of colour b or d and all edges of H between them; an *ac-chain* likewise. If the two colours are
exchanged at all vertices of one chain, the result is again a 4-colouring of H: an edge with both ends in the
chain keeps different colours, and an edge with one end in the chain has at its other end one of the other two
colours.

*Case (i): the vertices ℓ(n), n ∈ N, do not all lie in one bd-chain.* Let W be the bd-chain of one of them.
Exchange b and d in W. At the positions of B nothing changes, since their vertices have colour a. The positions
n ∈ N with ℓ(n) ∈ W change from b to d; they form a set U that is neither empty nor all of N.

*Case (ii): all ℓ(n), n ∈ N, lie in one bd-chain A.* Let D be the ac-chain that contains ℓ(β). We show that
ℓ(β′) is not in D for any other β′ in B. Then exchanging a and c in D changes the position β from a to c and no
other position.

Suppose ℓ(β′) ∈ D, where β′ ∈ B and β′ ≠ β. By Claim 1(a) there are positions n and n′ in N, one on each of the
two ways around the ring from β to β′. So β, n, β′, n′ lie around the ring in this order. Cut the circuit
z₁z₂…z_r of H⁺ into four paths Z₁, Z₂, Z₃, Z₄, following each other in this order, that contain the vertices z
with index β, n, β′, n′ respectively. Consider the five sets

    {z},  Z₁ ∪ D,  Z₂ ∪ A,  Z₃,  Z₄.

They have no common vertices: D and A have colours a, c and b, d. Each is connected; for instance Z₁ is joined
to D by the edge from index β to ℓ(β). And each two of them are joined by an edge of H⁺:

- {z} is joined to every zᵢ;
- Z₁ and Z₂, Z₂ and Z₃, Z₃ and Z₄, Z₄ and Z₁ are joined by edges of the circuit;
- Z₃ is joined to D by the edge from index β′ to ℓ(β′), and Z₄ to A by the edge from index n′ to ℓ(n′).

Contract each set to one vertex and delete the rest. This gives five vertices, any two of them joined: the
complete graph K₅, which is not planar. But H⁺ is planar by Fact 2, and contracting and deleting keep a graph
planar. Contradiction. ∎

*Repeated vertices do no harm here.* If ℓ(β′) = ℓ(β), then ℓ(β′) is in D, and Case (ii) has just shown that this
does not happen. And in Case (i), positions with the same vertex are both in U or both not.

## Lists of two colours on a circuit

**Fact 5.** Let every vertex x of a circuit C have a *list* L(x) of two colours. If C has even length, or if not
all lists are equal, then the vertices can be coloured so that each gets a colour of its list and neighbours get
different colours.

*Proof.* If all lists are equal, C has even length: use the two colours alternately. Otherwise there are
neighbours x, y on C with L(x) ≠ L(y). Give x a colour of L(x) that is not in L(y). Go around C from x in the
direction away from y and give each vertex a colour of its list that differs from the colour just used; one of
its two colours always does. The last vertex is y. It has two coloured neighbours, but the colour of x is not in
L(y), so again only one colour of L(y) is excluded. ∎

(The same argument is used in L006 for configuration 19.)

## Proof

Assume that K appears in the minimal counterexample T.

### Step 1: B may be merged

**Claim 2.** For any two positions u ≠ w in B, ℓ(u) and ℓ(w) are not two different vertices joined by an edge of
T.

*Proof.* This is the conclusion of C4 in L004, applied to a path P from u to w whose inner vertices lie in K. C4
asks that u and w are not neighbours in S₀. That is so, because ring neighbours are never both in B (Claim
1(a)), and only ring edges join ring vertices. The path cuts the disc into two sides, and C4 asks for enough
vertices on *each* side: at least 1 if P has 2 or 3 edges, at least 2 if P has 4 edges. Vertices of K always
count. A ring vertex y counts if it is joined to an inner vertex of P and is known to have an image different
from ℓ(u) and ℓ(w); by C1 this is so if y has a common neighbour in K with u and one with w.

By Claim 1(c), u = sᵢ and w = sⱼ. Let g be the number of steps from i to j, with 1 ≤ g ≤ d − 1. Exchanging u and
w changes g to d − g. So only the following cases have to be looked at.

- *g = 1.* P = sᵢ, vᵢ₊₁, sᵢ₊₁, with 2 edges. The vertex vᵢ₊₁ is a six: a five is in a pair with vᵢ or with vᵢ₊₂,
  and then sᵢ or sᵢ₊₁ is in N. On one side of P lies the hub. On the other side lies the middle mᵢ₊₁; its common
  neighbour with u and with w is vᵢ₊₁.
- *g = 2.* P = sᵢ, vᵢ₊₁, vᵢ₊₂, sᵢ₊₂, with 3 edges. On one side lies the hub. On the other side lies sᵢ₊₁; its
  common neighbour with u is vᵢ₊₁, and with w it is vᵢ₊₂.
- *3 ≤ g ≤ d − 3* (this needs d ≥ 6). P = sᵢ, vᵢ₊₁, h, vⱼ₊₁, sⱼ, with 4 edges. On one side lie the g − 1 ≥ 2 rim
  vertices vᵢ₊₂, …, vⱼ, on the other side the d − g − 1 ≥ 2 rim vertices vⱼ₊₂, …, vᵢ.

The values g = d − 1 and g = d − 2 are the first two cases with u and w exchanged. For d = 5 the values 1, 2, 3 =
d − 2, 4 = d − 1 are all there are. ∎

By Claim 2 and Fact 3, H has a 4-colouring with one colour at all positions of B. Rename the colours so that it
is a. By Fact 1, **H shows a ring colouring that has a at all positions of B, and it does not extend.**

### Step 2: almost all of these colourings extend

Let κ be a ring colouring with a at all positions of B. Every position of N lies between two of B, so κ has b, c
or d there.

**Claim 3.** κ extends, unless d is odd and κ has the same colour at all positions of N.

*Proof.* Give the hub the colour a; it has no ring neighbour. For a rim vertex v the hub excludes a, its ring
neighbours in B exclude a, and its only other ring neighbour n(v) excludes one of b, c, d (Claim 1(b)). So
exactly two colours are left:

> L(v) = {b, c, d} without the colour of n(v).

It remains to colour the circuit v₁v₂…v_d from these lists. By Fact 5 this is possible unless d is odd and all
lists are equal. Every position of N is n(v) for some v, so the lists are all equal only if κ has one colour on
N. ∎

*Even d.* Every κ extends. This contradicts Step 1, and the proof is complete. (Claims 2 and 3 say that the
Corollary in L006 applies to K, with B as the only merged block. So for even d one may cite that Corollary, and
Facts 1 to 4 are not needed.)

### Step 3: the one exception, for odd d

Let d be odd. By Steps 1 and 2, after renaming b, c, d, H shows the colouring ω of Fact 4: a on B, b on N.

*Where the Kempe step is made.* The number of fives is even, so the number of sixes is odd, and there is a six.
By hypothesis not all rim vertices are sixes, so there is a pair. Going around the rim, somewhere a pair and a
six are consecutive units. Let β be the vertex of B between them, g* the six and f* the five joined to β, and f′
the other five of the pair. By Fact 4, H shows one of the following two kinds of colouring. We show that both
extend. This contradicts Fact 1, and the proof is complete.

*Case (i): a on B, d on U, b on the rest of N, where U and N ∖ U are not empty.* This colouring has a on B and
two different colours on N, so it extends by Claim 3. (The lists {b, c} and {c, d} both occur.)

*Case (ii): c at β, a on the rest of B, b on N.* Give the **hub the colour b**. The colours left for the rim
vertices are:

| Rim vertex | Its ring neighbours | Colours left |
|---|---|---|
| g* | β = c, its middle = b, another vertex of B = a | d |
| f* | β = c, the vertex shared with f′ = b | a, d |
| every other rim vertex | one vertex of N = b, one or two of B = a | c, d |

(By Claim 1(c), only g* and f* are joined to β.) Colour g* with d and go along the rim from g* away from f*,
using c, d, c, … alternately. This ends at f′, the other rim neighbour of f*. Colour f* with a. Neighbours on
the rim have different colours, since a is used only once, and every colour is from its list. So the colouring
extends. ∎

**Remark (the exception is real).** For odd d the colouring ω does not extend, so a merge of B without a Kempe
step is not enough. If the hub has the colour a or b, every rim vertex can only have two colours, the same two
for all, and the rim is an odd circuit. If it has c or d, every rim vertex can only have one colour, the same
for all.

**Remark (why all sixes are left out for odd d).** Then every vertex of B lies between two sixes. After a change
from a to c at one of them, a hub of colour b leaves only d for both sixes. For d = 5 and d = 7
`src/test_wheels.py` confirms that the changed colouring does not extend in any way.

## Configuration 100

Numbering as in `data/rsst/unavoidable.conf`: ring 1, …, 12 in order, K = {13, …, 20}. The hub is 13, of degree
d = 7. The rim is 15, 16, 17, 18, 19, 20, 14, with degrees 5, 6, 6, 6, 6, 6, 5. The units are the pair 14, 15
and the five sixes, so r = 2 · 6 = 12.

**The merge.** B = {1, 3, 5, 7, 9, 11} and N = {2, 4, 6, 8, 10, 12}: ring vertex 2 is shared by the pair 14, 15;
ring vertices 4, 6, 8, 10, 12 are the middles of 16, 17, 18, 19, 20.

<!-- BEGIN TABLE -->
| Vertex of K | Degree | Role | Neighbours, in order around it | Its neighbour in N |
|---|---|---|---|---|
| 13 | 7 | hub | 15, 16, 17, 18, 19, 20, 14 | none (no ring neighbour) |
| 14 | 5 | five, pair with 15 | 2, 15, 13, 20, 1 | 2 |
| 15 | 5 | five, pair with 14 | 2, 3, 16, 13, 14 | 2 |
| 16 | 6 | six | 3, 4, 5, 17, 13, 15 | 4 |
| 17 | 6 | six | 5, 6, 7, 18, 13, 16 | 6 |
| 18 | 6 | six | 7, 8, 9, 19, 13, 17 | 8 |
| 19 | 6 | six | 9, 10, 11, 20, 13, 18 | 10 |
| 20 | 6 | six | 14, 13, 19, 11, 12, 1 | 12 |
<!-- END TABLE -->

*The merge is safe.* For each of the 15 pairs in B, C4 of L004 with this path:

<!-- BEGIN TABLE -->
| Pair | Path | Edges | On one side | On the other side |
|---|---|---|---|---|
| 1, 11 | 11, 20, 1 | 2 | hub 13 | ring vertex 12 (C1 with 11 through 20, with 1 through 20) |
| 3, 5 | 3, 16, 5 | 2 | hub 13 | ring vertex 4 (C1 with 3 through 16, with 5 through 16) |
| 5, 7 | 5, 17, 7 | 2 | hub 13 | ring vertex 6 (C1 with 5 through 17, with 7 through 17) |
| 7, 9 | 7, 18, 9 | 2 | hub 13 | ring vertex 8 (C1 with 7 through 18, with 9 through 18) |
| 9, 11 | 9, 19, 11 | 2 | hub 13 | ring vertex 10 (C1 with 9 through 19, with 11 through 19) |
| 1, 3 | 1, 14, 15, 3 | 3 | hub 13 | ring vertex 2 (C1 with 1 through 14, with 3 through 15) |
| 1, 9 | 9, 19, 20, 1 | 3 | hub 13 | ring vertex 11 (C1 with 9 through 19, with 1 through 20) |
| 3, 7 | 3, 16, 17, 7 | 3 | hub 13 | ring vertex 5 (C1 with 3 through 16, with 7 through 17) |
| 5, 9 | 5, 17, 18, 9 | 3 | hub 13 | ring vertex 7 (C1 with 5 through 17, with 9 through 18) |
| 7, 11 | 7, 18, 19, 11 | 3 | hub 13 | ring vertex 9 (C1 with 7 through 18, with 11 through 19) |
| 1, 5 | 1, 14, 13, 17, 5 | 4 | rim vertices 18, 19, 20 | rim vertices 15, 16 |
| 1, 7 | 7, 18, 13, 14, 1 | 4 | rim vertices 15, 16, 17 | rim vertices 19, 20 |
| 3, 9 | 3, 16, 13, 19, 9 | 4 | rim vertices 15, 20, 14 | rim vertices 17, 18 |
| 3, 11 | 11, 20, 13, 16, 3 | 4 | rim vertices 17, 18, 19 | rim vertices 15, 14 |
| 5, 11 | 5, 17, 13, 20, 11 | 4 | rim vertices 15, 16, 14 | rim vertices 18, 19 |
<!-- END TABLE -->

With 2 or 3 edges one vertex is needed on each side, with 4 edges two. So in T no two different vertices among
ℓ(1), ℓ(3), …, ℓ(11) are joined, and H = T − K has a 4-colouring with one colour, say a, at the ring vertices 1,
3, 5, 7, 9, 11.

**What this colouring looks like.** Ring vertices 2, 4, …, 12 have colours among b, c, d. Give vertex 13 the
colour a. Each of the seven vertices 14, …, 20 has exactly one neighbour among 2, 4, …, 12 (last column of the
first table), so exactly two of b, c, d are left for it. By Fact 5 the circuit 15, 16, 17, 18, 19, 20, 14 can be
coloured from these lists, unless all lists are equal, that is, unless 2, 4, …, 12 all have the same colour.

<!-- BEGIN TABLE -->
Colourings constant on the merge, with a on it: 729. Up to renaming colours: 122. Not extended by the rule: 1, namely abababababab.
<!-- END TABLE -->

So after renaming, H shows ω = abababababab: a at the odd ring vertices, b at the even ones. All other
colourings the merge allows extend, and T would have a 4-colouring.

**The Kempe step,** with β = 3, which lies between the five 15 and the six 16. Look at the bd-chains of the
colouring of H.

*Case (i): the images of 2, 4, 6, 8, 10, 12 are not all in one bd-chain.* Exchange b and d in the chain of one
of them. Now some of 2, 4, …, 12 have the colour d and some still b. The lists of two colours are no longer all
equal, and the colouring extends with vertex 13 coloured a. For example, if only ring vertex 2 changes:

<!-- BEGIN TABLE -->
Ring 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12: adababababab. Hub 13: a.

| Rim vertex | 15 | 16 | 17 | 18 | 19 | 20 | 14 |
|---|---|---|---|---|---|---|---|
| Colours still allowed (not a) | b, c | c, d | c, d | c, d | c, d | c, d | b, c |
| Colour chosen | c | d | c | d | c | d | b |
<!-- END TABLE -->

*Case (ii): they are all in one bd-chain.* This chain separates the image of 3 from the images of 1, 5, 7, 9, 11
in the ac-chains (Fact 4). Exchange a and c in the ac-chain of the image of 3. Of the ring vertices only 3
changes, from a to c. The colouring extends with vertex 13 coloured b:

<!-- BEGIN TABLE -->
Ring 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12: abcbabababab. Hub 13: b.

| Rim vertex | 15 | 16 | 17 | 18 | 19 | 20 | 14 |
|---|---|---|---|---|---|---|---|
| Colours on its ring neighbours | 2=b, 3=c | 3=c, 4=b, 5=a | 5=a, 6=b, 7=a | 7=a, 8=b, 9=a | 9=a, 10=b, 11=a | 11=a, 12=b, 1=a | 2=b, 1=a |
| Colours still allowed (not b) | a, d | d | c, d | c, d | c, d | c, d | c, d |
| Colour chosen | a | d | c | d | c | d | c |
<!-- END TABLE -->

In both cases T gets a 4-colouring. So configuration 100 does not appear in a minimal counterexample. ∎

**Size of this proof.** Things to check, once the facts above are known:

<!-- BEGIN TABLE -->
- 15 pairs for the safety of the merge: 5 with 2 edges, 5 with 3 edges, 5 with 4 edges;
- 7 rim vertices, each with exactly one neighbour among 2, 4, 6, 8, 10, 12;
- 7 rim vertices in the last table: the colours left, and the colour chosen (there are 33 edges at
  vertices of K, 14 of them inside K).

Together 29 short checks and no list of ring colourings.

For comparison: the certificate with the same merge in `results/merge_chains/` has 122 extensions,
6 swaps in one Kempe step and the same 15 pairs, 143 lines.
Of its extensions 121 are colourings constant on the merge; the other is abcbabababab,
the result of a swap.
The remaining constant colouring, abababababab, is the one its Kempe step treats.
<!-- END TABLE -->

Here Fact 5 replaces the list of the 121 colourings, and Fact 4 replaces the list of swaps.

## What is used, exactly

| Used | Where | For what |
|---|---|---|
| L004, Setting | Facts 1 to 4 | the outside H, the map ℓ, repeated ring vertices allowed. That H⁺ is planar is derived in L004 from RSST's (3.4); Fact 2 proves it without (3.4) |
| L004, start of Lemma C (from RSST (2.1) and (3.3)) | Facts 1, 2 | T has no loops, no parallel edges; the projection φ; edges at a vertex of K correspond one-to-one |
| L004, C0 | Fact 1 | ring vertices go outside K |
| L004, C1 | Fact 1, Claim 2 | ring vertices with a common neighbour in K have different images |
| L004, C4 (its proof uses C2; C3 is not needed) | Claim 2 | the merge makes no loop |
| L004, Theorem B(c), proof | Fact 3 | proved here for one block, so only the idea is taken |
| L006, Corollary | nowhere necessarily | for even d it can be cited instead of Facts 1 to 4 |
| RSST, the definitions of configuration, "appears" and minimal counterexample | Statement; Four facts | pp. 3 to 5 of the authors' copy; compared by automated readers on 2026-12-28 |
| RSST (2.1) | through L004 | a minimal counterexample is an internally 6-connected triangulation |
| RSST (3.3) | through L004 | a configuration that appears has a projection; RSST call this folklore and omit the proof |
| RSST, uniqueness of the free completion | The free completion | the S₀ described is the one (3.3) speaks about |

**Not used:** RSST's (3.1), that the ring colourings coming from outside form a consistent set; L001; the rules
of L002; contracts; counting relations (Theorem A). Fact 4 takes their place, because only one colouring and one
split of the colours is needed.

**The same with Rule K.** A reader who prefers the language of L002 can replace Fact 4. By (3.1) in the form of
L001, the ring colourings shown by H form a consistent set, and by Fact 1 none of them extends; so they lie in
C′, the largest consistent set that contains no extending colouring. Rule K, whose proof in L002 does not depend
on the configuration there, then says: ω is not in C′ if for every pattern of the split {a, c} | {b, d} some
allowed swap leads to a colouring that extends. All r ring edges are change edges, so a pattern has r/2 + 1
blocks, each inside B or inside N. Either N is divided into two or more blocks, and a swap at one of them gives
Case (i). Or N is one block; then the other r/2 blocks divide the r/2 positions of B, each position is a block
by itself, and a swap at {β} gives Case (ii). This way uses one more statement of RSST, and it still needs Facts
1 to 3. The checker goes through the patterns as well.

## Covers

Would cover, if adopted: RSST configurations **8, 19 and 100** (rims 55666, 556666, 5566666). Configurations 8
and 19 are already covered by L005 and L006, so the lemma would add one configuration, 100. No other of the 633
is a member of the family, and none has a member as a proper part (checked for members of every ring size: the
program looks at every vertex of every configuration together with its neighbours).

## Check

`python -m src.check_wheels` (about 10 seconds) and `python -m src.test_wheels` (about 10 seconds). Results of
2026-12-24:

- **All members with ring size at most 14:** 44 rims up to rotation and reflection (19 with d odd), accepted,
  for every cutting into units and every possible place β (88 proofs). For each one the program recomputes from
  the lists of neighbours: the free completion as described above, compared with the one made by
  `src/free_completion.py`; the units; Claim 1; for each pair in B that C4 holds with the path that is written
  down, by finding its two sides and the vertices counted there (the program writes down the path of Claim 2;
  the checker would also accept another path of the same kind for which C4 holds; and `partition_is_safe`, the
  repository's own test of Lemma C); for all 3^(r/2) colourings of N the lists of Claim 3 and a colouring of S₀
  made by the procedure of Fact 5; for odd d, that ω is the only exception and does not extend at all; for all
  sets U of Case (i) and for Case (ii) the lists and the colouring; and for every non-crossing pattern (up to 429)
  that one of the two cases applies.
- **Configurations 8, 19, 100** in the numbering of the data file: accepted. What stands between the marks
  `BEGIN TABLE` and `END TABLE` in the section on configuration 100 (the tables, the counts and the comparison
  at its end) is compared with what the program computes.
- **Damaged proofs:** `src/test_wheels.py` changes the merge, the units, the paths, the place and the blocks of
  the Kempe step, the lists, the colours and the graph, and tries rims not made of units; all 669 are refused,
  each for the expected reason. It compares the hypothesis in words with all cuttings, for all rims with 5 to 12
  vertices.
- **Fact 4 on random graphs:** 18,712 colourings with abab… on the ring, of random plane graphs drawn around a
  hole (6,626 with repeated ring vertices): Case (i) 18,443 times, Case (ii) 269 times, no failure. In a graph
  that is not planar the program finds a failure, as it should. This is a test, not a proof.
- **Second opinion on the conclusion:** `python -m src.check_wheels closure 12`. For the 27 members with ring
  size at most 12, no colouring constant on B is in the largest consistent set computed by
  `src/reducibility.py`.

**By hand only** (no program checks them): Facts 1 to 5 and Claims 1 to 3 for general d, the statements taken
from L004, and RSST's (2.1) and (3.3). The same holds for the text of this file outside the marks, also in the
section on configuration 100: a wrong number there would not be noticed by the checker. Beyond ring size 14 the
lemma rests on the written proof alone.

## Record

- *Added on 2026-12-25,* after a reader of the draft L022 had found it: the credit to the outside repository under
  "Relation to the literature". Before, the text named only Birkhoff and said that it was not searched whether the
  general statement is known. Statement and proof are unchanged.
- An earlier version of the proof (a report that is not in the repository) cited draft L007 for odd d: Lemma 1,
  Lemma 5 and Theorem 1. They are replaced by Facts 1, 3 and 4. Theorem 1, on all colourings, splits and
  patterns, turned out not to be needed. The proof of Fact 2 follows that of Lemma 2 of the draft, and the
  argument with five sets that of its Lemma 3; both are written out here.
- That report said that a rim with four consecutive fives can be cut in several ways. That is wrong if there is
  a six; only the rims of fives alone have two cuttings.
- All sixes with d odd: the method fails, as the second remark after the proof says. For ring size 10 (d = 5)
  the program finds no colouring constant on B in the largest consistent set, so a longer list of Kempe steps
  does it there; no uniform one was looked for in this draft.
- Runs of odd length: B and N are not defined, and nothing was tried in this draft.
- Before the independent reading, the text defined a minimal counterexample by the property "every planar graph
  without loops with fewer vertices and no more edges has a 4-colouring". This is weaker than RSST's definition,
  and (2.1) does not follow from it. The text also said that in the merge-chains certificate each of the 122
  constant colourings is a line; one of the 122 lines is the result of a swap. Both are corrected; the proof did
  not change. The reader also asked for the definitions of graph terms, "configuration" and "appears" in the
  Statement, and noted that the checker accepts other paths than the one of Claim 2 if C4 holds for them (this
  is now said) and that only the marked passages of the section on configuration 100 are compared with the
  program (the counts at its end were then put between marks). The proof and the statement of L009 are the same
  as before the reading.
- *Later.* The definition of "appears" left out the mirror image, as a reader of the proposal on odd fans noticed for the
  same sentence there. Added. A wheel and its mirror image are treated by the same proof, so nothing else changes.
