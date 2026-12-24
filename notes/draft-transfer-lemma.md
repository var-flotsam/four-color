# Draft lemma — Forced zeros pass from a sub-configuration to the configuration

**Status: draft; proof reviewed once independently; covers no configuration.**
What it gives in practice, and why that is a dead end for coverage, is in
[cloud-transfer.md](cloud-transfer.md).

**Role.** An infrastructure lemma on top of [L004](../lemmas/L004-counting-relations.md)
(Theorem A). It says that part of the set Z(K) can be read off from Z(L) for
a smaller configuration L inside K. It says nothing about colourings it does
not reach.

**Numbering.** L004 numbers ring positions 0, …, r−1. Here they are numbered
1, …, r and 1, …, q, with r + 1 meaning 1 and q + 1 meaning 1.

## Setting

### Words used

- **Graph.** Finite. Two edges are *parallel* if they have the same two ends;
  a *loop* is an edge whose two ends are equal. A graph is *simple* if it has
  neither. A (proper 4-)*colouring* gives each vertex one of four colours so
  that the two ends of every edge differ. A graph with a loop has none;
  parallel edges make no difference.
- **Induced.** For a set U of vertices of S, the *induced* subgraph S[U] has
  vertex set U and all edges of S with both ends in U. S − U is the induced
  subgraph on the vertices not in U.
- **Planar, faces.** A graph is *planar* if it can be drawn on the sphere
  without crossings (equivalently in the plane). The *faces* of a drawing are
  the connected pieces left when the drawing is removed. A *circuit* is a
  closed path without repeated vertices. A face is a *triangle* if its
  boundary is a circuit with three edges.
- **Contracting** an edge that is not a loop: remove it and make its two ends
  one vertex; all other edges stay, so parallel edges and loops can appear.
  Deleting or contracting an edge of a planar graph leaves a planar graph
  (loops and parallel edges allowed).
- **Free completion of K.** The graph S made of the configuration K, a circuit
  R around it (the *ring*), and the edges between them. What is used of it is
  exactly (S1), (S2) below.
- Ring colouring, NCP(r), *constant on σ*, *labelled plane graph* (H, ℓ),
  *disc-planar*, H⁺, n_H and the matrix B: as in L004. Write B_r for the
  matrix at ring size r. Recall that in (H, ℓ) the map ℓ need not be
  one-to-one and H may have loops and parallel edges. The chosen ring edges
  ε₁, …, ε_q need not be different edges; the proof of Theorem A never
  uses that they are.

### Hypotheses

**(S1)** S is a simple connected graph drawn on the sphere. One face O is
bounded by a circuit R with vertices 1, …, r in this order, r ≥ 3. Every other
face is a triangle.

**(S2)** K is S − {1, …, r}.

**(L1)** U is a non-empty set of vertices of K, and L = S[U] is connected.

**(L2)** Of the faces of L (drawn as part of S), let F be the one that contains
R. (R is connected and has no point in common with L, so it lies in one face.)
Every other face of L is a face of S.

(L2) is the condition "the bounded faces of L are triangles of the host".
In particular every vertex of S outside U, and every edge of S with an end
outside U, lies in F apart from ends in U.

**(L3)** The ring size q of L, defined in Step 1, is at least 3.

Let **A = S − U**: the free completion of K with the vertices of L deleted. A
contains the ring R.

Not used: that K is connected, any lower bound on degrees, RSST's condition
that K or L minus a vertex has at most two components, that K appears in a
triangulation, minimal counterexamples, Kempe chains.

### Ext and Z

Ext(K) is the set of ring colourings of K that extend to a colouring of S.
Ext(L) is the same for L and its free completion S_L (Step 1).

As in L004, vectors y have one entry for each ring colouring *up to renaming
the colours*, and [κ] is the class of κ. Z(K) is the set of ring colourings
κ ∉ Ext(K) for which there is a y with

- B_rᵀ y = 0,
- y ≥ 0 at every class not in Ext(K), and
- y([κ]) ≥ 1.

Such a y is called a *certificate* for κ. Z(L) is defined in the same way with
B_q and Ext(L). Entries may be real or integer (fix one choice for both K and
L); the proof below turns integer certificates into integer certificates.

## Statement

Step 1 below defines a map λ from the positions 1, …, q of the ring of L to
vertices of A: λ(j) is the place in S where the j-th ring vertex of L sits. If
g is a colouring of A, then g∘λ, the colours met on walking once round L, is
a ring colouring for L.

> **Lemma.** Assume (S1), (S2), (L1), (L2), (L3). Let κ be a ring colouring of
> K with κ ∉ Ext(K). Suppose there is a colouring g of A with g(i) = κ(i) for
> every ring vertex i of K and g∘λ ∈ Z(L). Then κ ∈ Z(K).

No further restriction is needed. In particular all of these are allowed:

- vertices of L joined to the ring of K, ring vertices of L that lie on the
  ring of K, and even ring edges of L that are ring edges of K;
- λ(j) = λ(j′) for different positions j, j′;
- L = K. If the ring R has no *chord* (an edge of S that joins two ring
  vertices and is not a ring edge), then A = R, λ is the numbering of R itself
  up to the starting point and direction, and the statement is trivial. (S1)
  and (S2) do allow chords. Then A is R together with its chords, and the ring
  of L can be shorter than that of K. Example: ring 1, 2, 3, 4, chord 13, the
  empty triangle 1, 2, 3, and one vertex 5 joined to 1, 3 and 4. For
  L = K = {5} we get q = 3 while r = 4. The lemma holds in this case too, but
  it is not trivial.

## Proof

### Step 1. The ring of L, inside S

Call an edge of S *outgoing* if it has exactly one end in U. We always name it
xa with x ∈ U, a ∉ U, and direct it from x to a. Since S is connected and R is
not empty, there is an outgoing edge.

**Going round L.** Because L is connected, the boundary of its face F is
traced by a single closed walk, which passes through every corner of F exactly
once. (Standard. A *corner* of F at x is the sector of F between two
consecutive edges of L at x. If L is one vertex there is one corner, the whole
turn around x.) Walk so that F is on a fixed side. Every outgoing edge xa lies
in F and so starts in exactly one corner. List the outgoing edges in the order
in which the walk meets them:

    e₁, e₂, …, e_m      (cyclic: e_{m+1} = e₁).

*Every corner contains an outgoing edge.* If L is a single vertex, this is
clear. Otherwise suppose the corner at x contains none. Then its two sides
are edges of L that are consecutive at x in S. Let T be the face of S in that
corner. T is not O, since x is not on R. So T is a triangle; its two edges at
x are different, say xb and xc, and are the two sides of the corner. (So a corner
whose two sides are one and the same edge cannot be without outgoing edges.)
The third edge bc has both ends in U, hence is an edge of L. So all of the boundary of
T belongs to L, and T is a face of L. It has a point in F, so T = F. But F
contains R and T, a face of S, does not. Contradiction.

**Consecutive outgoing edges share a triangle.** For each t let T_t be the
face of S that lies next to e_t on the side toward e_{t+1}. It has a vertex in
U, so it is not O, and it is a triangle. There are two kinds of step.

- *First kind: e_t = xa and e_{t+1} = xb start in the same corner.* They are
  consecutive edges at x, so T_t is the triangle x, a, b. Hence a ≠ b and ab is
  an edge of A.
- *Second kind: e_t = xa is the last outgoing edge of its corner and e_{t+1}
  the first of the next corner.* The walk goes from x to the next corner along
  an edge xx′ of L. The edges xa and xx′ are consecutive at x, so T_t is the
  triangle x, x′, a. Its edge x′a follows x′x at x′, so it is the first
  outgoing edge there: e_{t+1} = x′a. **Both edges end at the same vertex a.**

(If L is a single vertex, all steps are of the first kind: it has no edge
along which to walk.)

*The triangles T₁, …, T_m are different.* Each T_t has exactly two outgoing
edges, e_t and e_{t+1}: a triangle with one or two of its three vertices in U
has exactly two edges that leave U. Going once round the boundary of T_t, we
leave U along one of them and return along the other. So, both being
directed away from U, the triangle is to the right of one and to the left of
the other. Hence among all outgoing edges it lies on the side "toward the
next one" for only one.

**Positions.** Let q be the number of steps of the first kind; this is the
*ring size* of L. The q steps of the first kind cut the cyclic list
e₁, …, e_m into q *runs* of consecutive edges, and inside a run all steps are
of the second kind. Number the runs 1, …, q in cyclic order. By the second
bullet all edges of run j end at one vertex of A. **Call it λ(j).** Between
runs j and j+1 there is a step of the first kind, and its triangle gives an
edge of A joining λ(j) and λ(j+1). **Call it ε_j.**

So (A, λ) with the edges ε_j is a labelled plane graph in the sense of L004.
For a colouring g of A, the ends of ε_j get different colours, so g∘λ is a
ring colouring with q positions.

*Coincidences.* Nothing says that different runs end at different vertices.
If a vertex a of A is met by the walk in two separate runs, then
λ(j) = λ(j′) = a. Nothing says that a is not on R. Both are allowed from here
on, and also ε_j = ε_{j′}.

**The free completion of L.** Let S_L be the graph made of L, a circuit of q
new vertices c₁, …, c_q, and one edge xc_j for every edge xa in run j. This is
RSST's free completion of L when L has one, with every vertex keeping its
number of edges in S: in Step 2 the curve J is drawn; keep L and the parts of
the outgoing edges on L's side of J, and contract every arc of J that
belongs to a step of the second kind. The result is a drawing of S_L with ring
c₁…c_q in which every face on L's side is a triangle and each x ∈ U has as
many edges as in S. RSST call the free completion "the" free completion
because these properties fix it. A reader who prefers may take S_L as the
definition of Ext(L); the proof uses only the following.

> **(1)** Every edge of S with an end in U is either an edge of L or an edge xa
> of exactly one run j, and then a = λ(j) and xc_j is an edge of S_L.

This is immediate from the construction. The labelling matters: the ring of L
has to be numbered c₁, …, c_q as here. Starting elsewhere or going round the
other way is harmless, provided λ and Z(L) are changed together.

### Step 2. A is disc-planar around the hole left by L

We show that (A, λ) is disc-planar, by a drawing that leaves the face O of S
untouched.

**The curve J.** Choose a point p_t in the interior of each outgoing edge e_t.
In each triangle T_t draw an arc from p_t to p_{t+1} through the interior of
T_t. The points are different, the triangles are different, and m ≥ q ≥ 3, so
these m arcs form one closed curve J without self-crossing. J meets the
drawing of S only in p₁, …, p_m. It lies in the faces T_t apart from these
points, so it does not meet the face O or the ring R's vertices or edges. (No
outgoing edge is an edge of R, because R has no vertex in U.)

**L and A are on different sides of J.** By the Jordan curve theorem J has two
sides. L is connected and does not meet J, so it lies on one side; call it the
*inside*. At p_t the two arcs of J leave into T_t and T_{t−1}, which lie on the
two different sides of e_t. So e_t crosses J at p_t, and nowhere else.
Therefore the end λ(j) of each edge of run j lies outside J. Let a be any
vertex of A. S is connected, so there is a path in S from a to U; let xb be its
first outgoing edge, with b ∉ U. The path from a to b stays in A and does not
meet J, and b is outside J. So a is outside J. Thus all of A is outside J. The
face O is outside too: it does not meet J, and it has R on its boundary.

**The drawing of A⁺.** From each run j choose one edge, and let z_j be its
point p_t. Now

1. delete L, the inside parts of all outgoing edges, and the outside parts of
   the outgoing edges that were not chosen;
2. the inside of J is now empty. It is an open disc bounded by J. Put a new
   vertex h in it and join h to z₁, …, z_q without crossings.

The points z₁, …, z_q lie on J in this cyclic order, because the runs are in
this order. So J is now a circuit with the edges z_jz_{j+1}, (the other p_t are
forgotten), and the outside part of the chosen edge of run j is an edge
z_jλ(j). What is drawn is exactly the graph A⁺ of L004: A, the vertices z_j and
h, and the edges z_jλ(j), z_jz_{j+1}, hz_j. So A⁺ is planar, that is, (A, λ) is
disc-planar.

*Where the special cases went.* If λ(j) = λ(j′) = a, then z_j and z_{j′} are
two different points of J, each joined to the one vertex a outside J; no
special treatment is needed. If λ(j) lies on R, the edge z_jλ(j) reaches a
vertex of R from the side away from O. If ε_j is a ring edge of K, it is still
an edge of A and nothing changes.

### Step 3. Merging ring vertices of K keeps this true

Let σ ∈ NCP(r). Let **A/σ** be the graph made from A by making all ring vertices
i in one block of σ into one vertex, for every block. All edges are kept, so
parallel edges or loops may appear. Let ρ be the map from the vertices of A to
those of A/σ, and let λ_σ = ρ∘λ. As ring edges take the images of the ε_j.

> **(2)** (A/σ, λ_σ) is disc-planar.

*Proof.* Start from the drawing of A⁺ in Step 2. The face O of S is still a
face of it: nothing was drawn in O. The closed disc made of O and its boundary
circuit R can be deformed to a round disc with the vertices 1, …, r on its
rim (Schoenflies' theorem; here it is used that R is a circuit, so these are r
different points). For each block i₁ < i₂ < … < i_k of σ with k ≥ 2 draw the
straight chords i₁i₂, i₂i₃, …, i_{k−1}i_k.

*These chords do not cross.* Two chords of a round disc with four different
ends cross exactly if their ends alternate on the rim, and chords with a
common end do not cross. Two chords of the same block, i_a i_{a+1} and
i_b i_{b+1} with a < b, do not alternate since i_{a+1} ≤ i_b. Two chords of
different blocks have four different ends; if the ends alternated, there would
be positions a < b < c < d with a, c in one block and b, d in the other, and σ
would be crossing.

So A⁺ together with the chords is planar. The chords of one block form a path
through different vertices, and paths of different blocks have no common
vertex. Contract all chords, one after the other. As the chords together
contain no circuit, none is a loop when its turn comes, so each contraction is
allowed and leaves a planar graph. The result: exactly the ring vertices in a
common block have become one vertex; h and the z_j are untouched; the edge
z_jλ(j) has become z_jρ(λ(j)) = z_jλ_σ(j). This graph is (A/σ)⁺ for the
labelling λ_σ. ∎ (2)

*The special cases.*

- **λ(j) on the ring of K.** Then λ_σ(j) is the merged vertex. The merging is
  done inside O and the hole of L is inside J. These are disjoint regions, so
  neither disturbs the other, even if every λ(j) lies on R.
- **New coincidences.** σ can make λ_σ(j) = λ_σ(j′) although λ(j) ≠ λ(j′). This
  is allowed in Theorem A.
- **Neighbouring positions merged.** If λ_σ(j) = λ_σ(j+1), the image of ε_j is
  a loop. Then A/σ has no colouring and n_{A/σ} = 0. Theorem A still applies
  and gives that n_{A/σ} = B c with c = 0.
- **Other loops and parallel edges.** They are allowed in Theorem A. A loop
  gives n_{A/σ} = 0 again; parallel edges do not change any count.

(If, as in RSST's definition, the only edges of S between ring vertices of K
are the ring edges, no loop ever appears, because σ is proper. The proof does
not need this.)

By (2) and Theorem A of L004, applied with ring size q, there are integers
c_σ(σ′), one for each σ′ ∈ NCP(q), such that for every ring colouring π with q
positions

    (3)   n_{A/σ}(π) = Σ { c_σ(σ′) : σ′ ∈ NCP(q), π constant on σ′ },

where n_{A/σ}(π) is the number of colourings g′ of A/σ with g′∘λ_σ = π.

### Step 4. The certificate for K

By assumption there are g₀, a colouring of A with g₀(i) = κ₀(i) for i = 1, …, r,
and a certificate y for π₀ = g₀∘λ ∈ Z(L). (We write κ₀ for the κ of the
statement.)

**Spreading y over renamings.** A ring colouring that uses exactly 2, 3 or 4
colours has 12, 24 or 24 different renamings (4·3, 4·3·2, 4·3·2·1), and it
uses at least 2. Write |[π]| for this number and define, for every ring
colouring π itself (not up to renaming),

    Y(π) = 24 · y([π]) / |[π]|      (so Y = 2y or Y = y).

Being constant on σ′ does not change under renaming. So for every σ′ ∈ NCP(q)

    (4)   Σ { Y(π) : π constant on σ′ } = 24 · Σ { y([π]) : [π] constant on σ′ } = 0,

because B_qᵀ y = 0. Also Y(π) ≥ 0 for π ∉ Ext(L), and Y(π₀) ≥ 1.

**Definition.** For every ring colouring κ of K let

    Y_K(κ) = Σ { Y(g∘λ) : g a colouring of A with g(i) = κ(i) for i = 1, …, r },
    y_K([κ]) = |[κ]| · Y_K(κ).

An empty sum is 0. Renaming the colours in κ renames them in all the g and
does not change Y, so Y_K(κ) depends only on [κ], and y_K is well defined. If
y is an integer vector, so is y_K.

We show that y_K is a certificate for κ₀.

**(i) B_rᵀ y_K = 0.** Let σ ∈ NCP(r). The entry of B_rᵀ y_K at σ is

    Σ { y_K([κ]) : [κ] constant on σ }
      = Σ { Y_K(κ) : κ constant on σ }                               (a)
      = Σ { Y(g∘λ) : g a colouring of A, constant on each block of σ }   (b)
      = Σ { Y(g′∘λ_σ) : g′ a colouring of A/σ }                      (c)
      = Σ_π n_{A/σ}(π) Y(π)                                          (d)
      = Σ_{σ′ ∈ NCP(q)} c_σ(σ′) · Σ { Y(π) : π constant on σ′ }        (e)
      = 0.                                                           (f)

- (a) Each class [κ] has |[κ]| members, all with the same Y_K.
- (b) Every colouring g of A restricts to a ring colouring of K, because A
  contains the ring edges of K; sort the g by this restriction.
- (c) A colouring of A that is constant on each block of σ is the same thing as
  a colouring g′ of A/σ, by g = g′∘ρ: the edges are the same and their ends
  have the same colours. And g∘λ = g′∘ρ∘λ = g′∘λ_σ. If A/σ has a loop, both
  sums are empty.
- (d) Sort the g′ by π = g′∘λ_σ. This is a ring colouring, as λ_σ(j) and
  λ_σ(j+1) are joined by an edge of A/σ.
- (e) Insert (3) and exchange the two sums.
- (f) This is (4).

**(ii) y_K ≥ 0 off Ext(K).** We show:

> **(5)** If g is a colouring of A whose restriction κ to the ring of K is not
> in Ext(K), then g∘λ ∉ Ext(L).

Suppose g∘λ ∈ Ext(L): there is a colouring f of S_L with f(c_j) = g(λ(j)) for
all j. Colour S by f on U and by g on the other vertices. Check every edge of
S. An edge with no end in U is an edge of A, and g is a colouring of A. An edge
with both ends in U is an edge of L, and f is a colouring. An edge xa with
x ∈ U and a ∉ U belongs to some run j, with a = λ(j), by (1); then xc_j is an
edge of S_L, so f(x) ≠ f(c_j) = g(λ(j)) = g(a). So S is coloured, and the
colouring equals κ on the ring. Hence κ ∈ Ext(K), a contradiction.

So if κ ∉ Ext(K), every term Y(g∘λ) of Y_K(κ) has g∘λ ∉ Ext(L), and is ≥ 0.
Hence y_K([κ]) ≥ 0.

**(iii) y_K([κ₀]) ≥ 1.** κ₀ ∉ Ext(K), so by (ii) all terms of Y_K(κ₀) are ≥ 0.
One of them is the term of g₀, which is Y(π₀) ≥ 1. So Y_K(κ₀) ≥ 1, and
y_K([κ₀]) ≥ 12.

By (i), (ii), (iii) y_K is a certificate for κ₀, that is, κ₀ ∈ Z(K). ∎

## Which hypothesis is used where

| Hypothesis | Used for |
|---|---|
| S connected | an outgoing edge exists; all of A lies outside J |
| every face of S other than O is a triangle | consecutive outgoing edges share a triangle (Step 1); J runs through these triangles |
| S simple | a convenience: it makes "the edge ab" unambiguous and S_L simple; all 633 adjacency lists in `unavoidable.conf` have no loop and no repeated neighbour (checked) |
| R is a circuit bounding the face O | r different points on the rim of a disc, so the merging can be drawn in O (Step 3) |
| U contains no ring vertex of K | O and J stay apart; all ring edges of K are in A |
| L induced | an edge with both ends in U is in L (Step 1, and (5)) |
| L connected | one closed walk round F; L is on one side of J |
| (L2) | all outgoing edges are met by that one walk, so there is one hole |
| q ≥ 3 | J has at least three points; ring colourings of size q make sense |
| σ non-crossing | the chords in O do not cross |
| σ proper | not needed in Steps 3 and 4 (it holds for all σ ∈ NCP(r)) |
| κ₀ ∉ Ext(K) | the signs in (ii) and (iii) |
| Theorem A of L004 | equation (3) only |

**Without (L2)** (L has a bounded face with further vertices of K in it) the
part A has pieces in several faces of L. Theorem A, which is about one hole,
then does not apply as it stands. The lemma is not claimed for such L.

## What the lemma does not say

- It gives only an inclusion: the colourings reached from sub-configurations
  lie in Z(K). A colouring that is not reached may or may not be in Z(K).
- If g∘λ ∉ Z(L) for every g, nothing follows.
- Z(L) has to be known. A list of Z(L) from a linear-programming solver is a
  floating-point verdict, and then so is what is deduced from it about Z(K).
  With an exact integer certificate y for L, y_K is an exact integer
  certificate for K by the formula in Step 4, and it can be checked on its own.
- It does not make any configuration reducible. For that, Theorem B of L004 and
  a target set are needed.

## What is relied on and not proved here

1. Theorem A of L004.
2. Standard facts about drawings: the Jordan curve theorem and Schoenflies'
   theorem; the face boundary of a connected plane graph is one closed walk
   that visits each corner of the face once; deleting and contracting edges
   keeps a graph planar.
3. That S_L is RSST's free completion of L: the reason given in Step 1 uses
   their statement that the free completion is unique. The proof itself uses
   only (1), so this matters only for comparing with data computed from
   another construction of the free completion (see the next section, second
   item).

## Computer checks (a cross-check, not part of the proof)

- *The identity (i), step (5) and the signs in (ii) and (iii)*, in exact
  integers on random small graphs: `python -m src.test_transfer_lemma`. The
  graphs may have chords of the ring and low degrees; every chord gives a σ
  for which A/σ has a loop. The program says in its first lines what it does
  not test.
- *Steps 1 to 3* (a scratch script, not in the repository). For all 46
  configurations with ring size 6 to 10 and all 1,426 of their proper
  sub-configurations L that meet RSST's conditions, the runs and λ were built
  as in Step 1. They form one cyclic list, every ε_j is an edge of A, and the
  runs agree with the free completion of L from `src/free_completion.py` up to
  the starting point. For each L up to 40 random σ ∈ NCP(r) were taken (56,721
  graphs (A/σ)⁺ in all); the drawing made in Steps 2 and 3 was written down as
  the cyclic order of edges at each vertex, and Euler's formula V − E + F = 2
  held every time. The smallest q was 5. In 1,414 pairs λ meets the ring of K.
  In 9 pairs λ is not one-to-one, for example configuration 77 with
  L = {11, 13, 14, 15, 16, 17, 18}: λ = 8, 9, 10, 1, 12, 1, 2, 3, 4, 5, 6, 7,
  where ring vertex 1 is met twice and the edge {1, 12} is ε_j for two
  positions. No loop occurred here, as expected (see the end of Step 3). The
  reviewer's own code gave the same 46, 1,426, 1,414, 9 and smallest q, but
  the check with Euler's formula was not repeated.
- *The identity (i) and the inclusion on RSST's configurations* (scratch
  scripts, not in the repository). For the same 46 configurations and all such
  sub-configurations with q ≤ r (1,356 pairs), B_rᵀ y_K = 0 held modulo the
  prime 1000003 for three random vectors y with B_qᵀ y = 0. No colouring
  reached by the lemma was outside the exact set Z(K); the sets Z(L) used there
  are floating point.
