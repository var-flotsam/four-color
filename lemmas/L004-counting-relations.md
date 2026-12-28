# L004 — Counting relations for ring colourings, and reducibility by one identity

**Status:** checked (proof written; relations confirmed by computer on 46 free
completions and on test graphs; certificates verified in exact integer
arithmetic; not formalized)

**Role.** An infrastructure lemma and a criterion (Theorems A and B, Lemma C).
It covers no configuration by itself; L005 uses it to cover configurations 5
and 8 (see "Covers").

**Where it comes from.** The relations in Theorem A are the *Birkhoff–Lewis
equations*:
G. D. Birkhoff and D. C. Lewis, *Chromatic polynomials*, Trans. Amer. Math.
Soc. 60 (1946), 355–451; D. W. Hall and D. C. Lewis, *Coloring six-rings*,
Trans. Amer. Math. Soc. 64 (1948), 184–191; W. T. Tutte, *On the
Birkhoff–Lewis equations*, Discrete Math. 92 (1991), 417–425. I took the
references and the general picture from D. Marcotte's essay *On the
Birkhoff-Lewis Equations* (University of Waterloo), which also proves the
Birkhoff diamond reducible with one such equation and a contraction
(Proposition 4 there). I have not read the original papers. The statement and
proof below are my own, written for exactly the form the code uses, so they
do not depend on those sources. What I did not find in the literature is a
systematic test of the RSST configurations; that is what `src/stage3_identities.py`
does.

## Setting

- **Colours.** Four colours. A *ring colouring* is a map κ from the positions
  0, 1, …, r−1 of a cycle to the colours with κ(i) ≠ κ(i+1) for all i (indices
  mod r).
- **Partitions.** A *partition* σ of the positions is a way of splitting them
  into non-empty *blocks*. σ is *non-crossing* if there are no positions
  a < b < c < d with a, c in one block and b, d in another block. σ is *proper*
  if no block contains two neighbouring positions i, i+1 (mod r). NCP(r) is the
  set of partitions that are both.
- κ is *constant on* σ if κ takes one value on each block of σ.
- **Labelled plane graph.** A finite graph H (loops and parallel edges
  allowed) with a map ℓ from the positions 0, …, r−1 to the vertices of H, and
  for each i a chosen edge εᵢ of H joining ℓ(i) and ℓ(i+1), the *ring edges*.
  The map ℓ need not be one-to-one. We call (H, ℓ) *disc-planar* if the
  following graph H⁺ is planar: add to H new vertices z₀, …, z_{r−1} and a new
  vertex h (the *hub*), and the edges zᵢℓ(i), zᵢzᵢ₊₁ and hzᵢ for all i.

  Meaning: H can be drawn in the plane with a disc removed, so that the
  vertices ℓ(0), …, ℓ(r−1) appear in this order around the hole. The hub and
  the zᵢ sit in the hole.
- **Counts.** For a ring colouring κ, n_H(κ) is the number of proper
  4-colourings f of H with f(ℓ(i)) = κ(i) for every i.

How this arises. Let a configuration K appear in a triangulation T, and let H
be T with the vertices of K deleted. The ring of K's free completion maps to a
closed walk in H around the hole left by K; let ℓ(i) be its i-th vertex. Then
(H, ℓ) is disc-planar. The walk may visit a vertex of T twice, which is why ℓ
is allowed not to be one-to-one. That (H, ℓ) is disc-planar is not part of the
definition of "appears". For a minimal counterexample T it follows from RSST's
(3.4) and (2.1); see "What is relied on" after Lemma C.

## Theorem A (counting relations)

Let (H, ℓ) be disc-planar. Then there are integers c(σ), one for each
σ ∈ NCP(r), such that for every ring colouring κ

    n_H(κ) = Σ { c(σ) : σ ∈ NCP(r), κ constant on σ }.

In matrix form: n_H = B c, where B is the 0/1 matrix with rows indexed by ring
colourings, columns by NCP(r), and B[κ, σ] = 1 exactly when κ is constant on σ.

Since n_H(κ) does not change when the colours are renamed, it is enough to
keep one row for each ring colouring up to renaming. That is the matrix
`relation_matrix(r)` in `src/counting.py`.

### Proof

By induction on the number of edges of H that are not ring edges.

*Deletion and contraction.* Let e = uv be an edge that is not a ring edge.

- If e is a loop, H has no proper colouring, so n_H = 0, and c = 0 works.
- Otherwise let H − e be H with e removed, and H / e be H with u and v merged
  into one vertex (e disappears; other edges between u and v become loops;
  ℓ and the ring edges are carried along). A proper colouring of H − e either
  gives u and v different colours, and is then exactly a proper colouring of
  H, or gives them the same colour, and is then exactly a proper colouring of
  H / e. The colours at the positions are the same on both sides of this
  correspondence. Hence

      n_H(κ) = n_{H−e}(κ) − n_{H/e}(κ)   for every κ.

Both H − e and H / e are disc-planar: deleting or contracting an edge of a
planar graph leaves it planar, and e is an edge of H⁺ that touches none of the
added vertices. Both have fewer non-ring edges. If the theorem holds for them
with coefficients c′ and c″, it holds for H with c = c′ − c″.

*Base case.* Suppose every edge of H is a ring edge. Let σ be the partition of
the positions in which i and j lie in one block exactly when ℓ(i) = ℓ(j).

- σ is non-crossing. Suppose a < b < c < d with ℓ(a) = ℓ(c) = x and
  ℓ(b) = ℓ(d) = y ≠ x. In H⁺ the cycle z_a … z_b … z_c … z_d … z_a together with
  the hub is a wheel with four spokes (after suppressing the other zᵢ). The
  vertex x is joined to z_a and z_c, which are not consecutive on the rim, so in
  any plane drawing x lies on the side of the rim away from the hub. So does y,
  joined to z_b and z_d. But on that side the path z_a x z_c separates z_b from
  z_d, so the path z_b y z_d must cross it. This contradicts planarity.
- If σ is not proper, some ℓ(i) = ℓ(i+1), so the ring edge εᵢ is a loop and
  n_H = 0. Take c = 0.
- If σ is proper: let t be the number of vertices of H that are not of the
  form ℓ(i). They have no edges, so each can take any of the 4 colours. A
  colouring f with f(ℓ(i)) = κ(i) for all i exists only if κ is constant on σ.
  If it is, f is determined on the vertices ℓ(i), and it is proper, because the
  only edges are ring edges and κ(i) ≠ κ(i+1). So n_H(κ) = 4ᵗ if κ is constant
  on σ and 0 otherwise. Take c(σ) = 4ᵗ and all other coefficients 0. ∎

Remarks.

1. The proof works for any number of colours λ in place of 4 (with λᵗ in the
   base case).
2. The number of partitions in NCP(r) is 1, 3, 6, 15, 36, 91, 232, 603, 1585
   for r = 3, …, 11 (the Riordan numbers), and B has full column rank for r ≤ 10
   (computed, modulo a large prime). The number of ring colourings up to
   renaming is 1, 4, 10, 31, 91, 274, 820, 2461, 7381. So for r = 6 the vector
   n_H has 31 entries but only 15 degrees of freedom: it satisfies 16
   independent linear relations. For r = 10 it is 1,858 relations on 2,461
   entries.
3. For r = 4 there is one relation,
   n(abab) − n(abac) − n(abcb) + n(abcd) = 0,
   which is Marcotte's equation (1), K₁ − K₂ − K₃ + 2K₄ = 0, after dividing each
   Kᵢ by the number of renamings (24, 24, 24, 12).

## Theorem B (reducibility by one identity)

Let K be a configuration with ring size r, and let Ext be the set of ring
colourings that extend to a 4-colouring of the free completion of K.

**(a) Alone.** Suppose there is a vector y, one integer for each ring colouring
up to renaming, with

- Bᵀy = 0, that is: for every σ ∈ NCP(r), the entries of y at the colourings
  constant on σ add up to 0; and
- y(κ) ≥ 1 for every κ not in Ext.

Then K does not appear in a minimal counterexample.

**(b) With a contract.** Let X be a sparse set of 1 to 4 edges of the free
completion, not ring edges, with a triad when there are 4 (RSST, p. 6, 10 and
11 of the authors' copy). (Their word *contract*, p. 9, asks also that no
colouring in the set C′(K) of L001 extends with X collapsed, which is not needed
here; it does not include the bound 4 or the triad.) Let Con be the set of ring
colourings that extend to a 4-colouring of the free completion with the edges
of X collapsed. Suppose there is an integer vector y with

- Bᵀy = 0;
- y(κ) ≥ 0 for every κ not in Ext; and
- y(κ) ≥ 1 for every κ in Con but not in Ext.

Then K does not appear in a minimal counterexample.

**(c) Merging ring vertices.** Let τ ∈ NCP(r) have at least one block with
more than one position, and let Con be the set of ring colourings that are
constant on τ. Suppose that τ is *safe* for K, meaning: whenever K appears in
a minimal counterexample T, and H and ℓ are as in the Setting,

- if i and j are in the same block of τ, then ℓ(i) and ℓ(j) are not two
  different vertices joined by an edge of H; and
- if i and j are in two different blocks of τ that both have more than one
  position, then ℓ(i) ≠ ℓ(j).

Suppose there is an integer vector y with the same three properties as in
(b). Then K does not appear in a minimal counterexample.

Lemma C below gives a condition, checkable on the free completion alone, under
which τ is safe.

### Proof

Let T be a minimal counterexample in which K appears, H = T minus the vertices
of K, and n = n_H as above (one entry per ring colouring up to renaming; this
is legitimate because n_H is unchanged by renaming). By Theorem A, n = B c, so
y · n = (Bᵀy) · c = 0.

All entries of n are ≥ 0. If κ ∈ Ext had n(κ) > 0, a colouring of H and a
colouring of K agreeing with κ on the ring would combine to a 4-colouring of
T. So n = 0 on Ext, and

    0 = y · n = Σ { y(κ) n(κ) : κ ∉ Ext }.

(a) H has fewer vertices than T, so it has a 4-colouring; that colouring
induces some ring colouring κ₀ with n(κ₀) ≥ 1, and κ₀ ∉ Ext. Every term of the
sum is ≥ 0 and the term for κ₀ is ≥ 1. Contradiction.

(b) RSST show (the argument for their Theorem (3.7), using the conditions on
contracts) that T with the image of X collapsed is a loopless planar graph
with fewer vertices than T. So it has a 4-colouring. Restricted to H, this is
a colouring of H whose ring colouring κ₀ extends over K with X collapsed, so
κ₀ ∈ Con, and n(κ₀) ≥ 1. As before κ₀ ∉ Ext. Every term of the sum is ≥ 0 and
the term for κ₀ is ≥ 1. Contradiction.

(c) Let H′ be H with ℓ(i) and ℓ(j) made into one vertex whenever i and j are
in one block of τ.

*H′ has no loop.* By the second condition, the vertices ℓ(i) for i in one
merged block are different from those for another merged block. So the sets
of vertices that become one vertex are exactly the sets {ℓ(i) : i ∈ block},
one for each block. An edge of H would become a loop only if it joined two
different vertices of one such set, which the first condition excludes.

*H′ is planar.* Take a plane drawing of the graph H⁺ of the Setting; there is
one because (H, ℓ) is disc-planar, and here RSST's (3.4) is used. The hub
h with the circuit z₀ z₁ … z_{r−1} is a wheel, and a wheel can be drawn in
the plane in only one way (it is 3-connected; Whitney's theorem), so the
edges hzᵢ leave h in the order z₀, z₁, …, z_{r−1}. Delete h. In the region
where h was, for each block i₁ < i₂ < … < i_k of τ with k ≥ 2, draw new edges
z_{i₁}z_{i₂}, …, z_{i_{k−1}}z_{i_k}, each one along the two deleted edges
through the place of h. Because τ is non-crossing, these edges can be drawn
without crossing each other. In the resulting planar graph contract every
edge zᵢℓ(i) and every new edge (a new edge whose two ends have become the
same vertex is simply deleted), and delete the edges zᵢzᵢ₊₁. Contracting and
deleting edges keeps a graph planar, and what is left is H′ (possibly with
some extra parallel edges, which do not matter).

H′ has fewer vertices than T and no more edges, so whichever of the two is
used to measure "minimal", H′ has a 4-colouring. Read on H, this is a
colouring of H that gives the same colour to ℓ(i) and ℓ(j) whenever i, j are
in one block: its ring colouring κ₀ is in Con, and n(κ₀) ≥ 1. The argument
ends as in (b). ∎

### Lemma C (when is τ safe?)

**What is used about T** (read in RSST, *The Four-Colour Theorem*, section 2,
on 2026-12-07). RSST call a circuit C of a triangulation T a *short circuit*
if it has at most 5 edges, each of the two open discs bounded by C contains a
vertex of T, and each contains at least two if C has exactly 5 edges. T is
*internally 6-connected* if it has no short circuit, and their (2.1) says:
every minimal counterexample is an internally 6-connected triangulation.

Two consequences. T has no loop (it is a graph to be coloured). T has no
parallel edges: two edges with the same ends would form a circuit of length
2, and since every region of T is a triangle neither disc bounded by it is a
single region, so both contain a vertex and the circuit is short.

**What is used about "K appears in T"** (RSST, section 2, p. 5, and section 3,
p. 10 of the authors' copy). Let S be the free
completion of K, drawn in a disc with the ring on its boundary. RSST define a
*projection* of S into T as a map φ of the vertices, edges and finite regions
of S to the vertices, edges and regions of T such that

- two different vertices have the same image only if both are ring vertices;
  two different edges only if both are ring edges; two different regions
  never;
- if two of these objects are incident in S, their images are incident in T;

and their (3.3) says that when K appears in T there is such a φ that is the
identity on K (they call the theorem folklore and omit its proof).

Consequence used below: *at each vertex x of K, φ sends the edges of S at x
one-to-one onto the edges of T at x, keeping their order around x.* Indeed x
has the same number of edges in S and in T (that is part of "appears"), no
edge at x is a ring edge, so the edges at x go to different edges at x, and
likewise the regions at x go to different regions at x. Two edges that are
next to each other at x in S lie on a common region, so their images do too.
The order could only be kept or reversed, and it is reversed at all vertices
of K or at none, because the two regions on an edge between two vertices of K
go to the two regions on the same edge. We draw T so that it is kept.

On ring vertices φ need not be one-to-one. The labelling of the Setting is
ℓ(i) = φ(ring vertex i + 1).

Throughout, u and w are two different ring vertices, and a *K-path* from u to
w is a path P = u, x₁, …, x_{d−1}, w in S with d ≥ 2 edges whose inner
vertices x₁, …, x_{d−1} all lie in K. Such a path cuts the disc of S into two
*sides*; each side contains the ring vertices strictly between u and w in one
of the two directions.

**C0 (images of edges).** A ring vertex y goes to a vertex outside K, because
φ(y) = φ(x) = x for a vertex x of K is excluded by the first property of a
projection. So if x ∈ K and y is a ring vertex joined to x, the edge φ(xy)
has the two different ends x and φ(y).

**C1 (easy distinctness).** If ring vertices y ≠ y′ have a common neighbour x
in K, then φ(y) ≠ φ(y′). This includes every two ring vertices that are
neighbours on the ring.

*Proof.* The edges xy and xy′ are not ring edges, so they go to two different
edges of T at x. By C0 their other ends are φ(y) and φ(y′). T has no parallel
edges, so φ(y) ≠ φ(y′). For ring neighbours y, y′: the finite region of S on
the ring edge yy′ is a triangle y y′ x, and x is not a ring vertex because
the ring is a circuit of length at least 6 with no other edges between its
vertices. So x is a common neighbour in K. (The program also confirms that
every ring edge of every one of the 633 free completions lies on such a
triangle.) ∎

**C2 (sides are respected).** Let P be a K-path from u to w, and let C be a
circuit of T that consists of φ(P) and, if φ(u) ≠ φ(w), one more edge e of T
from φ(u) to φ(w). (If φ(u) = φ(w), C is φ(P) itself.) Then:

1. every vertex of K that is not on P lies strictly on one side of C, and two
   such vertices on different sides of P in S lie on different sides of C;
2. if a ring vertex y is a neighbour in S of an inner vertex xᵢ of P, and φ(y)
   is not φ(u) or φ(w), then φ(y) lies strictly on the side of C that
   contains the vertices of K on y's side of P.

*Proof.* C really is a circuit: the inner vertices of P are in K and are fixed
by φ, the ends go to vertices outside K, every edge of P has an end in K and
goes to an edge with the corresponding ends (C0), and e, joining two vertices
outside K, is not the image of an edge of P.

At an inner vertex xᵢ, C arrives by the image of one edge of P and leaves by
the image of the next. These two edges split the other edges at xᵢ into two
groups, and since φ keeps the order of the edges around xᵢ, the two groups
are the edges of S at xᵢ on one side of P and those on the other. In T, the
two groups leave xᵢ into the two different sides of C. Following P from u to
w, "left" stays the same side of C from one inner vertex to the next. So
there is a side C_A of C that receives every edge leaving an inner vertex of
P into side A of P, and the other side C_B receives those leaving into side
B. An edge of T does not cross C, so its other end is on that side of C or on
C itself.

For 2: φ(y) is the other end of such an edge. It is not an inner vertex of P
(those are in K) and not φ(u) or φ(w) by assumption, so it is not on C.

For 1: let v be a vertex of K not on P, say on side A, and let Q be the set
of vertices of K that can be reached from v inside K without touching P.
Because K is connected and P contains a vertex of K, some vertex q of Q is a
neighbour of an inner vertex xᵢ; the edge xᵢq lies on side A. No vertex of Q
is on C (the vertices of C are the inner vertices of P and two vertices
outside K). So q is strictly in C_A, and so is all of Q, being connected and
disjoint from C. ∎

**C3 (distinctness by a short circuit).** Let P be a K-path from u to w with
d edges, 3 ≤ d ≤ 5. On each side of P count the vertices of K; add one if
that side has a ring vertex y that is a neighbour of an inner vertex of P and
satisfies C1 with u or with w; add two instead of one if it has two such ring
vertices that satisfy C1 with each other. If both counts are at least 1 (for
d ≤ 4) or at least 2 (for d = 5), then φ(u) ≠ φ(w).

*Proof.* Suppose φ(u) = φ(w). Then C = φ(P) is a circuit of length d. By C2,
the counted vertices of K lie strictly on the matching sides of C; and for
a counted ring vertex y, φ(y) ≠ φ(u) = φ(w) by C1, so φ(y) also lies strictly
on its side. It is not a vertex of K, and two counted ring vertices have
different images by C1. So the counts are numbers of different vertices of T
strictly on the two sides of C, and C is a short circuit. ∎

Write D(y, y′) if C1 or C3 shows φ(y) ≠ φ(y′). (C3 uses only C1, and C4
below uses D, so nothing is used before it is proved.)

**C4 (no outside edge).** Let u, w not be neighbours in S, and let P be a
K-path from u to w with d edges, 2 ≤ d ≤ 4. On each side of P count the
vertices of K; add one if that side has a ring vertex y that is a neighbour of
an inner vertex of P with D(y, u) and D(y, w); add two instead of one if it
has two such ring vertices that satisfy C1 with each other. If both counts
are at least 1 (for d ≤ 3) or at least 2 (for d = 4), then φ(u) and φ(w) are
not two different vertices joined by an edge of T.

*Proof.* Suppose φ(u) ≠ φ(w) and e is an edge of T joining them. Then
C = φ(P) + e is a circuit of length d + 1 ≤ 5, and as in C3 the counted
vertices are different vertices of T strictly on the matching sides. So C is
a short circuit. ∎

**Lemma C.** τ is safe for K if every two positions in one block of τ satisfy
the hypothesis of C4, and every two positions in different blocks with more
than one position satisfy D.

This is what `partition_is_safe` in `src/stage3_small_identities.py` tests.
It is a sufficient condition and rejects some merges that may well be safe.

*Example: the Birkhoff diamond* (ring 1…6; K = {7, 8, 9, 10}; 7 is joined to
1, 2, 8, 9, 10; 8 to 2, 3, 4, 7, 9; 9 to 4, 5, 7, 8, 10; 10 to 5, 6, 1, 7,
9) and τ = {2, 6}, {3, 5}. For 2 and 6 take P = 2, 7, 10, 6 (d = 3): one side
holds ring vertex 1, a neighbour of 7 and of both 2 and 6; the other side
holds 8 and 9. For 3 and 5 take P = 3, 8, 9, 5: one side holds ring vertex 4,
a neighbour of 8 and of both 3 and 5; the other holds 7 and 10. Pairs across
the two blocks: 2, 3 and 5, 6 are neighbours; 2 and 5 are distinct by C3 with
P = 2, 7, 9, 5 (8 on one side, 10 on the other); 3 and 6 by C3 with
P = 3, 8, 9, 10, 6 (d = 4; ring vertex 4, a neighbour of 8 and of 3, on one
side, 7 on the other). So τ is safe.

### What is relied on

Theorem A is proved here in full, for every disc-planar (H, ℓ). Theorem B
speaks of a minimal counterexample T, and rests on statements of RSST that are
not re-proved here (page numbers are those of the authors' copy):

- for (a), (b) and (c): (2.1), p. 4, and (3.3), p. 10, as quoted at the start
  of Lemma C (they give the map ℓ, and that colourings of H and of K which
  agree on the ring fit together); and that (H, ℓ) is disc-planar, which
  follows from (3.4), p. 10 and 11, and (2.1), as shown below;
- for (b), in addition, the legitimacy of contracts. This is the same
  dependence as in the Stage 1 check of C-reducibility.

Part (c) does not use contracts. It uses disc-planarity twice: to apply
Theorem A, and to draw H′ in the plane. The second use remains when no identity
is needed (L006). Lemma C uses (2.1) and (3.3) only.

RSST omit the proofs of (3.3) and (3.4). For (2.1) they refer to the literature
and to their own (6.5).

*Why (H, ℓ) is disc-planar.* Let fᵢ be the image under φ of the ring edge that
joins the positions i and i+1. By (3.4), H is connected, and f₀, f₁, …, f_{r−1}
are, in this order, the edges of a closed walk v₀, f₀, v₁, f₁, …, f_{r−1}, v₀
once along the boundary of one region of H, the region that contained K. This
speaks of the ring edges only. For the vertices one more step is needed: vᵢ = ℓ(i)
for every i. By C1, ℓ(i) ≠ ℓ(i+1), so these two are the ends of fᵢ. If
fᵢ₋₁ ≠ fᵢ, these two edges have only one common end, because T has no parallel
edges (from (2.1), see the start of Lemma C); both vᵢ and ℓ(i) are a common end,
so vᵢ = ℓ(i). There is such an i, because the walk passes an edge at most twice
and r ≥ 3. From vᵢ = ℓ(i) follows vᵢ₊₁ = ℓ(i+1), since both are the other end of
fᵢ; and so on around the ring. (The proof of C1 assumes more: that the ring is a
circuit of length r ≥ 6 with no other edges between its vertices. This holds for
all 633 configurations.) So ℓ(0), …, ℓ(r−1) lie in this order on the
boundary of one region. This region is an open disc, because H is connected.
Draw in it a circle close to its boundary, with z₀, …, z_{r−1} on the circle, each
zᵢ joined to the walk at its i-th place, and h inside the circle. This is a drawing of
H⁺. ∎

One can do without (3.4): two drafts prove the planarity of H⁺ from (3.3) and
(2.1). They are Lemma 2 of `notes/draft-L007-merge-then-chains.md`, for
configurations with r ≥ 6 whose ring is an induced circuit (all 633), and Fact 2
of `notes/draft-L009-wheels.md`, for the wheels treated there. They are drafts and
not adopted; so the reference here is to (3.4).

*Record.* The reference to (3.4) and the argument above were added on 2026-12-28,
after a comparison with page images of the paper by automated readers. Before, the
text named for (a) and (b) only "RSST's description of how a free completion projects
into T (their section 3)", and for (c) only (2.1) and (3.3). No person has made this
comparison, as far as we know, and the argument is checked by reading only. No
theorem and no certificate was changed.

**No Kempe chains are used anywhere.** A certificate y is checked by |NCP(r)|
additions and a look at signs. There are no rounds: nothing depends on
anything proved earlier, except the list Ext (and Con).

## Covers

This lemma adds no configuration to the coverage count itself. L005 applies
it to configurations 5 and 8.

**Survey** (`src/stage3_identities.py` → `results/stage3_identities.csv`), all
127 configurations with ring size at most 11. A certificate counts only if it
passed the exact integer check.

| Ring size | Configurations | (a) alone | (b) RSST's own contract | (b) a contract found by search | None found |
|---|---|---|---|---|---|
| 6 | 1 | 0 | – | 0 | 1 |
| 7 | 1 | 0 | – | 1 | 0 |
| 8 | 5 | 1 | 0 | 2 | 2 |
| 9 | 8 | 3 | 0 | 2 | 3 |
| 10 | 31 | 5 | 1 | 2 | 23 |
| 11 | 81 | 9 | 4 | not searched | 68 |
| **all** | **127** | **18** | **5** | **7** | **97** |

- Of the 78 D-reducible configurations in this range, 25 have a certificate (18
  alone). Of the 49 C-reducible ones, 5 have one, each with the contract RSST
  list.
- The search for other contracts was cut short: up to 4 edges at ring size 6,
  3 at ring size 7, 2 at ring sizes 8 and 9, 1 at ring size 10, none at 11. So
  "none found" understates what type (b) can do.
- "None found" for type (a) means the linear-programming solver reported that
  no certificate exists. That is a floating-point verdict, not a proof. For
  16 of these cases (all eleven with ring size at most 9, and configurations
  9, 16, 28, 39 and 113) a second computation produced an explicit vector
  n ≥ 0 that satisfies all relations and vanishes on Ext, which is what
  non-existence means. Those vectors are floating-point too.
- One contract case (configuration 39) stayed undecided.

**The certificates are large.** A type (a) certificate is non-zero on almost
every ring colouring. The largest entry has 2 to 3 digits at ring sizes 7 and
8, 5 to 8 digits at ring size 9, 18 to 27 digits at ring size 10, and 68 to
100 digits at ring size 11. These are the certificates the solver happened to
return (a corner of the feasible region with small total size). Much smaller
ones exist for the small configurations once the reducer is chosen well: see
"Smallest certificates found" below. The
smallest, for configuration 2 with the contract {(2, 8)}, has 49 non-zero
entries of at most 2 digits and needs 36 sums with 637 terms: no shorter than
the chain proof in L003.

**Smallest certificates found** (`src/stage3_small_identities.py` →
`results/stage3_small_identities.csv`, `.json`, `.md`), all 15 configurations
with ring size at most 9. The search minimises the number of non-zero entries
(entries bounded by 12 in absolute value; time limits of 1 to 5 minutes per
reducer). Reducers tried: none (a), RSST-admissible contracts (b) of up to 4
edges at ring sizes 6 and 7, 3 at ring size 8 and 2 at ring size 9, and every
merge (c) that passes Lemma C. "Entries" are the non-zero entries of y;
"witnesses" are the colourings for which an extension into the configuration
has to be exhibited (those with a negative entry, and those the reducer allows
that extend).

| Config. | Ring | (c) merge: entries / witnesses | (b) contract: entries / witnesses | (a) no reducer |
|---|---|---|---|---|
| 1 | 6 | 6 / 6 | none | none |
| 2 | 7 | 19 / 14 | 21 / 16 | none |
| 3 | 8 | none | none | none |
| 4 | 8 | none | none | none |
| 5 | 8 | 22 / 22 | 109 / 44 | none |
| 8 | 8 | 28 / 25 | 56 / 52 | 231 / 104 |
| 24 | 8 | 47 / 27 | 80 / 40 | none |
| 6 | 9 | none | none | none |
| 7 | 9 | 206 / 103 | exists, not found | none |
| 12 | 9 | 39 / 42 | 234 / 181 | exists, not found |
| 25 | 9 | none | none | none |
| 26 | 9 | 200 / 99 | none | none |
| 27 | 9 | 114 / 52 | 313 / 136 | none |
| 38 | 9 | 31 / 36 | 226 / 157 | exists, not found |
| 324 | 9 | 178 / 89 | 254 / 161 | exists, not found |

*Ring sizes 10 and 11, merges only* (`python -m src.stage3_merge_survey
search`, run 2026-12-14; same search, same bound of 12 on the entries). At
ring size 10, for each of the 18 configurations that have a real-valued merge
certificate, the up to four merges with the fewest colourings to dispose of
were tried for 5 minutes each (67 searches). At ring size 11 only seven of
the 48 such configurations were tried (21, 51, 82, 105, 202, 349, 350: the
ones with the fewest colourings to dispose of), one merge each, 10 minutes
each.

| Config. | Ring | Merge | Entries | Largest | Witnesses | Sums / terms | Lower bound on entries |
|---|---|---|---|---|---|---|---|
| 77 | 10 | 1~3~5 6~10 7~9 | 12 | 1 | 44 | 176 / 620 | 5 |
| 19 | 10 | 1~3~5 6~10 7~9 | 66 | 3 | 60 | 362 / 3,032 | 10 |
| 82 | 11 | 2~4~6~8 9~11 | 58 | 1 | 96 | 662 / 6,042 | 19 |
| 105 | 11 | 1~3~5~7 9~11 | 78 | 1 | 110 | 908 / 6,492 | 18 |

All four were re-checked from scratch by `src/check_small_identities.py`.
None is known to be smallest (the searches hit their time limits). The one
for configuration 19 comes from a longer search on 2026-12-15 (30 minutes,
entries up to 100; see `notes/cloud-cert-search.md`). That run also tried the
other 16 configurations at ring size 10 and 21, 51, 202, 349, 350 at ring
size 11 for 30 minutes each with entries up to 12 and again up to 100, and
the 41 remaining ring-11 configurations with a merge certificate for 10
minutes each, always with one merge per configuration: nothing was found.
That is a failure to find one, not a proof that none exists. Configurations
19 and 77 are already covered by [L006](L006-merge-alone.md) with a different
merge, 41 extensions and no identity, so their certificates here are not an
improvement.
The certificates of 19, 82 and 105 need several hundred sums each: longer than a
person would want to check by hand.

- "None" is the linear-programming solver's verdict that no certificate exists
  for any reducer of that kind that was tried: floating point, not a proof.
  "Exists, not found" means a real-valued certificate exists but the search
  found no integer one with entries up to 12 in its time.
- The numbers are proved smallest (by the solver, for entries up to 12) at
  ring sizes 6 and 7, over all safe merges, and for configuration 5 for its
  reducer. Elsewhere they are the best found within the time limit.
- All 20 certificates were re-checked from scratch by
  `src/check_small_identities.py`.
- The choice of reducer decides the size: merging ring vertices gives the
  smallest certificate in every case where a merge and a contract both work.
- Four of the fifteen (3, 4, 6, 25) have no certificate with any reducer tried.
- No two configurations of the same ring size share an identity, even after
  rotating or reflecting the ring (`src/stage3_shared_identities.py`, ring
  sizes 8 and 9; solver verdicts). Each identity found is specific to one
  configuration.

**Which configurations have a merge certificate at all** (`python -m
src.stage3_merge_survey zero RING` → `results/stage3_merge_survey_r{RING}_zero.csv`,
`.json`), all 127 configurations with ring size at most 11 and every merge
that passes Lemma C. This asks only whether a *real-valued* certificate
exists; an integer one of readable size is a further question (next table).

*How it is decided.* For a configuration K let Z be the set of non-extending
ring colourings κ for which some y has Bᵀy = 0, y ≥ 0 off Ext and y(κ) ≥ 1
(Theorem B with target {κ}: "the count of κ is forced to be zero"). If y₁
does this for κ₁ and y₂ for κ₂, then y₁ + y₂ does it for both; and a
certificate for a set of colourings does it for each of them. So a merge τ
admits a certificate exactly if all non-extending colourings constant on τ
lie in Z. One linear programme per configuration finds Z, and every merge is
then decided by comparing two sets. Two further remarks follow from the
definition. If τ′ refines τ (merges less), the colourings constant on τ are
among those constant on τ′; so the certificates with the smallest targets
belong to the *coarsest* safe merges. And Z contains every non-extending
colouring exactly if type (a) works with no reducer.

| Ring size | Configurations | Some safe merge has a certificate | of these, no reducer needed | D-reducible | C-reducible | No merge has one |
|---|---|---|---|---|---|---|
| 6 | 1 | 1 | 0 | 1 of 1 | – | 0 |
| 7 | 1 | 1 | 0 | 1 of 1 | – | 0 |
| 8 | 5 | 3 | 1 | 3 of 4 | 0 of 1 | 2 |
| 9 | 8 | 6 | 3 | 5 of 7 | 1 of 1 | 2 |
| 10 | 31 | 18 | 5 | 16 of 21 | 2 of 10 | 13 |
| 11 | 81 | 48 | 9 | 35 of 44 | 13 of 37 | 33 |
| **all** | **127** | **77** | **18** | **61 of 78** | **16 of 49** | **50** |

- Merging ring vertices raises the number of configurations with an identity
  certificate from 30 (types (a) and (b), first table) to 77 of 127. Every
  configuration that has a certificate with a contract also has one with a
  merge.
- No merge has a certificate for: 3, 4 (ring size 8); 6, 25 (9); 11, 29, 30,
  31, 32, 34, 36, 45, 46, 112, 326, 327, 328 (10); 15, 16, 39, 40, 42, 43, 44,
  47, 52, 54, 58, 60, 114, 115, 116, 120, 123, 124, 126, 134, 330, 332, 333,
  334, 336, 339, 342, 355, 403, 404, 425, 427, 569 (11).
- These are solver verdicts in floating point, in both directions. Three
  cross-checks were made. (1) At ring sizes 8 and 9 the answer for every
  single merge equals that of a separate linear programme per merge (the
  `survey` mode, with and without pruning); at ring size 10 that slower run
  was stopped after 15 of the 31 configurations, all in agreement. (2) The
  "no reducer needed" column equals the "(a) alone" column of the first
  table, which came from different code, at every ring size. (3) A second
  linear programme (`other` mode, `outside_zero`) looks for a vector x over
  NCP(r) with Bx = 0 on Ext and Bx ≥ 0 elsewhere; wherever Bx > 0 no
  certificate can be positive, so such an x shows colourings to be *outside*
  Z. For all 127 configurations with ring size at most 11 the two answers
  split the non-extending colourings exactly: no colouring in both, none in
  neither (`results/stage3_merge_survey_r{RING}_other.csv`, ring sizes 6 to
  11; ring size 11 finished 2026-12-14). One solver problem is on record:
  for configuration 350 the second programme failed with "Solve error" until
  the solver's presolve step was switched off, and for one ring-11
  configuration the solver first wrongly reported "unbounded"; the code now
  retries with other settings and reports a failure instead of an answer if
  all of them fail.
- Not done at ring size 11: the size of the smallest real certificate per
  merge (the linear programmes take minutes each). Small integer certificates
  were searched for 7 of the 48 configurations only; see "Smallest
  certificates found" above.
- Three configurations need no identity at all: for 19, 77 (ring size 10) and
  99 (ring size 12) there is a safe merge all of whose constant colourings
  extend (y = 0 in Theorem B(c)). They are written out in
  [L006](L006-merge-alone.md).

Configurations 5 and 8 are written out as complete proofs in
[L005](L005-ring-8-by-identity.md). Configurations 12, 24 and 38 have
certificates of 31 to 47 entries and could be written out the same way.

**The Birkhoff diamond, in full.** The solver finds no certificate of type
(a), and none of type (b) for any RSST-admissible contract of up to 4 edges.
With type (c) and τ = {2, 6}, {3, 5} there is one with six non-zero entries.
This is the proof in Marcotte's essay (his equation (41) and Proposition 4),
written out here so that it can be compared with the chain proof in L002.

Ring colourings are written as six letters, the colours of ring vertices
1, …, 6, up to renaming. The diamond is K = {7, 8, 9, 10} as in the example
after Lemma C.

*The identity.* For every disc-planar (H, ℓ) with r = 6,

    n(ababab) + n(ababcd) + n(abcdab) = n(ababcb) + n(abacab) + n(abcbad).

By Theorem A it is enough to check that, for each of the 15 partitions σ in
NCP(6), the colourings constant on σ appear equally often on both sides. The
first line is σ with nothing merged; the others name the blocks of σ.

| σ | left side | right side |
|---|---|---|
| nothing merged | ababab, ababcd, abcdab | ababcb, abacab, abcbad |
| {4,6} | ababab | ababcb |
| {3,5} | ababab | abacab |
| {2,4} | ababab, ababcd | ababcb, abcbad |
| {2,4,6} | ababab | ababcb |
| {2,6} | ababab, abcdab | ababcb, abacab |
| {2,6} {3,5} | ababab | abacab |
| {1,3} | ababab, ababcd | ababcb, abacab |
| {1,3} {4,6} | ababab | ababcb |
| {1,3,5} | ababab | abacab |
| {1,5} | ababab, abcdab | abacab, abcbad |
| {1,5} {2,4} | ababab | abcbad |
| {3,6}, {2,5}, {1,4} | none | none |

*The three colourings on the right extend into the diamond* (colours of 7,
8, 9, 10): ababcb by c, d, a, d; abacab by c, d, b, d; abcbad by c, a, d, b.
So in a minimal counterexample the right side is 0, hence so is every term on
the left; in particular n(ababab) = 0.

*The reducer.* τ = {2, 6}, {3, 5} is safe (example after Lemma C). The ring
colourings constant on τ are ababab, abacab, abcacb, abcbcb and abcdcb. The
last three also extend into the diamond: abcacb by c, d, b, d; abcbcb by
c, d, a, d; abcdcb by c, a, b, d. So n is 0 on all five, but by Theorem B(c)
one of them has n ≥ 1. Contradiction: the diamond is reducible.

Size: 6 extension checks, one identity checked by 12 short comparisons, and
the safety of τ (four short circuits). The chain proof in L002 has 16
extension lines and 22 swap lines. The result itself is not new coverage:
configuration 1 is already covered by L002.

## Check

`python -m src.check_lemma_L004` (Theorem A), `python -m src.test_reducibility`
(quick), `python -m src.stage3_identities` (survey),
`python -m src.check_small_identities` (smallest certificates) and
`python -m src.check_lemma_C` (Lemma C). Run 2026-12-07. The merge survey
(`python -m src.stage3_merge_survey zero RING`, then `other RING` for the
second opinion) was run 2026-12-09; its cross-checks are listed with its
table under "Covers".

- **Theorem A on real graphs.** For all 46 configurations with ring size at most
  10, the vector of extension counts of the free completion (which is a
  disc-planar graph filling the ring) equals B c for an integer vector c. The
  same holds for the 12 of them that have an RSST contract, with the contract
  collapsed. (`python -m src.check_lemma_L004`)
- **Control.** A ring with two crossing chords added is not disc-planar, and its
  count vector is not in the column space of B (ring sizes 5 to 9). With
  non-crossing chords it is.
- **Theorem B.** Every certificate reported is re-checked in exact integer
  arithmetic by `check_certificate`: Bᵀy = 0 and the sign conditions.
- **Lemma C, tested on real triangulations.** `python -m src.check_lemma_C 11 4000`
  built 4,142 internally 6-connected triangulations with 12 to 28 vertices
  (random flips and vertex insertions, short circuits excluded by brute
  force) and found 357,193 appearances of 126 of the 127 configurations with
  ring size at most 11. Among them were 91,163 pairs of non-neighbouring ring
  vertices that are adjacent in the triangulation and 134 pairs of ring
  vertices that coincide. No pair that the program calls safe was adjacent
  (8.4 million such promises tested) and no pair it calls distinct coincided
  (12 million). A random test, so evidence and not proof. An independent
  review the same day reported that deliberately weakening the thresholds
  (one vertex per side for 5-circuits, or longer paths) makes this test fail
  thousands of times, but that weakening the rules for counting ring
  vertices does not; those rules rest on the proof alone.
- **Lemma C, reviewed.** The proof and the code were read by an independent
  reviewer (a second AI session with no access to my reasoning) asked to find
  errors. It found none; three gaps in the wording were fixed (C0 and the
  ring-neighbour case of C1; the wheel argument for planarity; "fewer
  vertices and no more edges").
- **Not checked by computer:** the proofs of Theorem A, Theorem B and Lemma C
  themselves, and the step from "K appears in T" to disc-planarity.
