# L004 — Counting relations for ring colourings, and reducibility by one identity

**Status:** checked (proof written; relations confirmed by computer on 46 free
completions and on test graphs; certificates verified in exact integer
arithmetic; not formalized)

**Role.** An infrastructure lemma and a criterion. It covers no new
configuration (see "Covers").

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
is allowed not to be one-to-one.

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

**(b) With a contract.** Let X be a contract for K in the sense of RSST
(section 3: a sparse set of 1 to 4 edges of the free completion, not ring
edges, with the triad condition when there are 4). Let Con be the set of ring
colourings that extend to a 4-colouring of the free completion with the edges
of X collapsed. Suppose there is an integer vector y with

- Bᵀy = 0;
- y(κ) ≥ 0 for every κ not in Ext; and
- y(κ) ≥ 1 for every κ in Con but not in Ext.

Then K does not appear in a minimal counterexample.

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
the term for κ₀ is ≥ 1. Contradiction. ∎

What is relied on and not re-proved here: for (a), that K appearing in T gives
a disc-planar (H, ℓ), which is RSST's description of how a free completion
projects into T (their section 3); for (b), in addition, the legitimacy of
contracts. This is the same dependence as in the Stage 1 check of
C-reducibility.

**No Kempe chains are used anywhere.** A certificate y is checked by |NCP(r)|
additions and a look at signs. There are no rounds: nothing depends on
anything proved earlier, except the list Ext (and Con).

## Covers

No configuration is added to the coverage count.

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
return (a corner of the feasible region with small total size); I do not know
whether much smaller ones exist. As they stand they are not something a
person can check, which is why nothing is added to the coverage count. The
smallest, for configuration 2 with the contract {(2, 8)}, has 49 non-zero
entries of at most 2 digits and needs 36 sums with 637 terms: no shorter than
the chain proof in L003.

**The Birkhoff diamond.** The solver finds no certificate of type (a), and none
of type (b) for any RSST-admissible contract of up to 4 edges. But if the
smaller graph is instead obtained by deleting the diamond and identifying ring
vertices 2 with 6 and 3 with 5 (in the numbering of `unavoidable.conf`), there
is a certificate with six non-zero entries, all ±1. This is the proof in
Marcotte's essay (his equation (41) and Proposition 4). That identification is
not an RSST contract, so Theorem B(b) does not cover it; Marcotte justifies it
separately (a loop would give a 4-vertex separation). So the diamond has a
proof by a **six-term identity**, shorter than the chain proof in L002, resting
on an argument about the reducer that this repository has not checked.

## Check

`python -m src.check_lemma_L004` (Theorem A), `python -m src.test_reducibility`
(quick) and `python -m src.stage3_identities` (survey). Run 2026-12-07.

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
- **Not checked by computer:** the proof of Theorem A itself, and the step from
  "K appears in T" to disc-planarity.
