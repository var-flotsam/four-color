# L017 — For every even k ≥ 8: a vertex with a path of k fives around it is not in a minimal counterexample

**Status:** draft. The lemmas are hand proofs for all even k ≥ 8. The main step, Theorem T, is a **proof by cases: 113
rows with 476 swaps, the same for every k. The cases were found by a search program and are checked by programs. They
are written out so that they can be followed by hand, but no person has followed all of them.** Not adopted; not
formalized. Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* Two readers besides the writer went through earlier versions, one after the other. Each read the hand
proofs, and each tested Theorems L and T and every line of the list of cases with programs written separately. Neither
refuted anything that the theorem needs or found a wrong row; both asked for corrections (see the Record). The last
reader also followed the nine examples and 24 further rows from the text and `results/even_fans/cases.txt`, with some
of the colour sets left to a program. *The other 80 rows have only been checked by programs.* **What is newer has been
read by nobody else:** in section 6 the part on long tails, which was written out after an argument of that reader,
the part on partners that a rule names but that are not possible, and the examples of a renaming and of label sets.

*A second proof exists.* The later draft [L020](draft-L020-even-fans-second-proof.md) proves the same theorem with
another reducer and other cases: 34 rows with 264 lines (51 fronts, counted in each row anew), and a theorem in words
on the ends of the ring. **Recommendation: who wants to follow one of the two should read L020,** because it is
shorter, by a factor of about 1.4 to 2.0, depending on what is counted (the 476 swaps here are lines too, and they name
578 partners; those of L020 name 384), and because each of its swaps has one definite result, so that no blocks have to
be found. This draft stays as a second set of cases. Its two readers followed 33 of its 113 rows from the text; L020
has had two readers as well, the first for an earlier version, and 15 of its 34 rows were followed. Nobody has followed
all rows of either. L020 quotes Lemmas A and B from section 4 here; nothing here depends on L020. (This paragraph is
younger than the readings.)

A *fan* Fan(k), k ≥ 3, is a vertex h, the *hub*, of degree k + 3 with a path v₁, …, v_k of vertices of degree 5
(*fives*) around it. The configurations 2, 24, 324, 567, 622 and 633 of the list of Robertson, Sanders, Seymour and
Thomas (RSST) are Fan(3), …, Fan(8). For odd k the draft [L016](draft-L016-odd-fans.md) has a proof.

| What | Statement | Status |
|---|---|---|
| Lemma 2 | S contains a word in which x₀, x₃, x₅, …, x_{k−3} have one colour and p, x_{k−1} another | hand proof, section 2 |
| (P4) | which arcs can be in one block when one chord is known | hand proof, section 3; checked for all patterns with at most 14 arcs |
| Lemmas A, B, R | three reasons why a word extends | hand proofs for all even k ≥ 8, section 4; compared with trying for k = 8, 10, 12 (R: 8 and 10) |
| Theorem L | S contains a word of the 52 cells of a table that name rows | hand proof for all even k ≥ 8, section 5; checked for k = 8, 10, 12 |
| Theorem T | no word of the 113 rows is in S | proof by cases, the same for all k, section 6; **found and checked by program, not followed by a person as a whole** |
| **Theorem V** | **for every even k ≥ 8, Fan(k) does not appear in a minimal counterexample** | from the lines above, section 7 |
| 633 | Fan(8), so not in a minimal counterexample | by Theorem V |
| all fans | the same for every k ≥ 3 | from this draft and three others, section 7 |

**What it rests on.** Only on the draft [L016](draft-L016-odd-fans.md), and there on section 1 (what a minimal
counterexample, a word and S are, and (S1)), Lemma 1 (the vertices around a fan) and Lemma 3 (consistency for Kempe
swaps) with (∗), the statement (2.1) of RSST that it quotes. These parts are stated and proved there for every k ≥ 3,
odd or even; nothing has to be added for even k. What is used of them is repeated here without proof. The reducer is
proved here directly, so **no other draft is needed**; in particular not Lemma F of L013, Lemma 1 of L012 or rule (S3)
of L010, on which an earlier version rested. (They give Lemma 2 and the consistency a second time.)

**How long it is.** The reference counts of this project are the two columns of L012, "List" and "Word by word". Both
count the entries of a list for one configuration. Theorem V is one proof for a whole family and has **no list, so it
has no value in either column**, also not for 633. For orientation only, and not to be compared with these columns:
there are 113 rows, 17 rules and 476 swaps to look at, and 51 of the rows lead only to E. *This is long.* The last
reader estimates about 50 small steps for a row and 5000 to 6000 for the table; that is an estimate from 24 rows and
not a measured time. That a person can go through it in reasonable time is a hope; nobody has gone through all of it.

**Prior work.** *The statement is not new, and the reducer is not new either.* The public repository
`github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence) states that the "n−3 fan" is reducible for
every hub degree n ≥ 6, and reports this as checked by the Lean kernel (`Fan3.reducible`). That fan is Fan(k) with n =
k + 3, for odd and even k. Its page `docs/fan-n3.html` names Jeff Patti, with an AI assistant, as its authors. For odd
n ≥ 11, that is, even k ≥ 8, the script of the page draws the merge of Lemma 2: the hub with x₀, x₃, x₅, …, x_{k−3},
and x_{k−1} with p. **The reducer is taken from there.** The page reports that the proof there is one finite check on
automata, for odd n with 521 classes of colourings and at most 8 rounds of swaps. L016 says more about that page, and
what of the repository was read and what not. The Lean proof was not built, so its correctness is not judged here. The
table below was found without it. What this draft adds is a proof for all even k ≥ 8 whose cases are few enough to be
printed.

## 1. Words, normal words, families

T is a minimal counterexample in which Fan(k) appears. As in L016, h has the neighbours p, q, t, v₁, …, v_k in cyclic
order, v₀ = t and v_{k+1} = p, and the neighbours of vᵢ in cyclic order are

> h, vᵢ₋₁, xᵢ₋₁, xᵢ, vᵢ₊₁, and these five are different.

K is the set of h and all vᵢ. The *ring* is the circuit p q t x₀ x₁ … x_k. A *word* is a colouring of the ring with
the colours a, b, c, d in which neighbours on the ring differ. It *extends* if h, v₁, …, v_k can be coloured so that
neighbours differ. H is T without K, and **S** is the set of words that the 4-colourings of H show on the ring. By
(S1) of L016 *no word of S extends*. With a word S contains every word that arises from it by renaming the colours.

**From here on k ≥ 8 is even.** The other end of the row gets names of its own:

> y₀ = x_k, y₁ = x_{k−1}, y₂ = x_{k−2}.

So the ring is y₂ y₁ y₀ p q t x₀ x₁ x₂, followed by the *tail* x₃ x₄ … x_{k−3}, which has an odd number of vertices
and at least three. After x_{k−3} comes y₂ again.

```
      y2 ---- y1 ---- y0 ---- p ---- q ---- t ---- x0 ---- x1 ---- x2          the front
       \                                                          /
        x_{k-3} ---- x_{k-4} ----  ...  ---- x5 ---- x4 ---- x3                the tail
           a          label                   a     label     a                in a normal word
```

A word is *normal* if x₃ = x₅ = … = x_{k−3}. This colour is called a. The other vertices of the tail, x₄, x₆, …,
x_{k−4}, carry the *labels*, which are colours b, c or d; there are k/2 − 3 ≥ 1 of them. The *front* of a normal word
is y₂ y₁ y₀ p q t x₀ x₁ x₂, written in three groups, like `bda dcb acb`. A *family* is a front together with a
non-empty set P of colours from b, c, d, the *label set*. It consists of the normal words with this front, for all
even k ≥ 8, in which exactly the colours of P occur as labels. Label sets are written without commas: bd is {b, d}.

*Renaming and reflection.* All families are considered up to renaming the colours b, c, d and up to reflection. The
*reflection* exchanges p and t and also xᵢ and yᵢ and turns the tail round; so a front is read backwards, and the
label set stays. This is allowed: the mirror image of T is a minimal counterexample too, and in it the same fan has
the names p and t exchanged and the row turned round, so that its words are those of S read in the other direction.
Since k is even, x₃, x₅, …, x_{k−3} are carried to each other, and normal words to normal words. So if it is shown
*for every minimal counterexample* that no word of a family is in S, then this holds for the reflected family.

## 2. The reducer

What is used of Lemma 1 of L016, for every k ≥ 3: **(a)** no xᵢ is h or a neighbour of h; **(b)** x₀, …, x_k are
different; **(c)** if j ≥ i + 2, xᵢ and xⱼ are not adjacent in T. Also from there: a circuit of T with 3 edges bounds
a region. These are statements about all edges of T. So they also exclude an edge that runs outside the ring.

**Lemma 2.** *Let k ≥ 8 be even. Then S contains a word in which x₀, x₃, x₅, …, x_{k−3} have one colour, say a, and p
and x_{k−1} have one colour, and this colour and those of q and t are not a.*

*Proof.* Take T and choose two sets of vertices.

- M consists of h, of v₁, v₃, v₅, …, v_{k−3}, and of x₀, x₃, x₅, …, x_{k−3}.
- N consists of p, v_k and x_{k−1}.

By Lemma 1 (a) and (b) these vertices are all different, so M and N have no common vertex. Delete the other fives, v₂,
v₄, …, v_{k−2} and v_{k−1}. Of the edges at v₁ keep only v₁h and v₁x₀; of the edges at vᵢ, i = 3, 5, …, k − 3, keep
only vᵢh and vᵢxᵢ; of the edges at v_k keep only v_kp and v_kx_{k−1}. The edges that were kept connect M, and they
connect N. Contract them, so that M becomes one vertex m and N one vertex n. Deleting and contracting keep the graph
planar.

*It has no loop.* A loop would come from an edge between two vertices of M, or between two vertices of N, that was
neither deleted nor contracted. All edges that are left at the fives are contracted.

- *In M* it would join two of h, x₀, x₃, x₅, …, x_{k−3}. By Lemma 1 (a) h is adjacent to none of the others. By Lemma
  1 (c) no two of the others are adjacent, because their numbers differ by at least 2.
- *In N* it would join p and x_{k−1}. Suppose that they are adjacent, by any edge of T. Then p, v_k, x_{k−1} is a
  circuit with 3 edges, so it bounds a region, and p and x_{k−1} are consecutive neighbours of v_k. But the neighbours
  of v_k are, in cyclic order, h, v_{k−1}, x_{k−1}, x_k, p. Between x_{k−1} and p lies x_k on one side, and h and
  v_{k−1} lie on the other. This is a contradiction.

The new graph has fewer vertices and fewer edges than T and no loop, so it has a 4-colouring. (It may have parallel
edges; they do no harm.) Give every vertex of H the colour it has there, where x₀, x₃, …, x_{k−3} get the colour of m,
called a, and p and x_{k−1} get the colour of n. This is a 4-colouring of H: every edge of H is still there, also if
it joins M and N, and its ends have become different vertices. The edge hp has become an edge between m and n, and hq
and ht have become edges at m. So p, q and t do not have the colour a. ∎

For k = 8 (configuration 633), with the two sets marked m and n:

```
      t ---- v1 ---- v2 ---- v3 ---- v4 ---- v5 ---- v6 ---- v7 ---- v8 ---- p        h - v1 - x0
             m      del      m      del      m      del     del      n       n        h - v3 - x3     all to m
         x0 --- x1 --- x2 --- x3 --- x4 --- x5 --- x6 --- x7 --- x8                   h - v5 - x5
         m                    m             m             n                           p - v8 - x7     to n
```

*Small k.* In the proof the numbers 0, 3, 5, …, k − 3 have to differ by at least 2, and v_k and v_{k−1} must not be
among v₁, v₃, …, v_{k−3}. This holds for k = 8 with the numbers 0, 3, 5. (It holds for k = 6 as well, with 0 and 3.
The table of section 6 needs at least one label, so k ≥ 8, and for k = 6 nothing is claimed here.)

*In the language of L012* this is the merge {x₀, x₃, x₅, …, x_{k−3}}, {p, x_{k−1}} with the added edges p–x₀ and q–x₀.

## 3. Splits, patterns, swaps

The definitions are those of L016, section 3. A *split* divides the colours into two pairs: ab | cd, ac | bd or ad |
bc. Fix a word and a split for which both pairs occur.

- An *arc* is a longest stretch of consecutive ring vertices with colours of one pair, its *type*. The types alternate
  around the ring. A ring edge between two arcs is a *change edge*.
- A *pattern* joins the change edges two by two; two that are joined form a *chord* and are called *partners*. No two
  chords cross. A chord cuts the ring into two parts and *separates* two arcs if they lie in different parts. Two arcs
  are in one *block* if no chord separates them. All arcs of a block have one type. "The block of x" is the block with
  the arc of x.
- To *swap* a block means to exchange the two colours of its type in all its arcs. The result is again a word.

> **Consistency** (Lemma 3 of L016, used here for one block at a time). Let w be a word of S, and take a split for which both
> pairs occur in w. Then there is a pattern of w such that swapping any one block gives a word of S again.

**How this is used.** To show that no word of a family is in S, it is enough to name a split and to give, for *every*
pattern of every word of the family, one block whose swap leads to a word that extends or lies in a family for which
this is known already.

One fact is used all the time. (L016 has facts (P1) to (P3); they are not needed here.)

**(P4)** *Let the change edges e and f be partners. They cut the ring into two stretches. Every block lies in one of
them. In each stretch the arc next to e and the arc next to f are in one block; or they are the same arc, and then
this arc is a block by itself.*

*Proof.* The chord e, f separates arcs of different stretches, so every block lies in one stretch. Let A and A′ be the
arcs next to e and to f in one stretch. If A = A′, there is no other arc in the stretch. Otherwise all change edges in
the inside of the stretch lie between A and A′. Every chord other than e, f has both its edges in the same stretch,
since chords do not cross. So no chord has exactly one edge between A and A′, that is, none separates them. ∎

*Two consequences.* Between partners there is an even number of change edges. And if A is the only arc of its type in
a stretch, it is a block by itself.

## 4. Three reasons to extend

Fix a normal word, or a word as in Lemma R. For a colour s that is not the colour of p, q or t, colour the hub with s.
The **left set** is the set of colours that v₃ can get when v₁, v₂, v₃ are coloured properly:

- v₁ avoids s, t, x₀, x₁; v₂ avoids s, x₁, x₂, v₁; v₃ avoids s, x₂, x₃, v₂.

The **right set** is the set of colours that v_{k−2} can get from the other end:

- v_k avoids s, p, y₀, y₁; v_{k−1} avoids s, y₁, y₂, v_k; v_{k−2} avoids s, y₂, x_{k−3}, v_{k−1}.

Between v₃ and v_{k−2} the fives form the *pairs* (v₄, v₅), (v₆, v₇), …, (v_{k−4}, v_{k−3}), one for each label. The
pair (v_{i}, v_{i+1}), i even, sees xᵢ₋₁, the label xᵢ and xᵢ₊₁.

**Lemma A.** *Let w be normal, a ∉ {p, q, t}, and let the left and the right set for hub a be non-empty. If together
they have at least two colours, or if both are {s} and s is a label, then w extends.*

*Proof.* With hub a both fives of a pair avoid a and the label e. Let σ be a colour possible for the five before the
pair. If σ ≠ e, the pair can get the third colour (not a, e, σ) and then σ: the colour σ stays possible. If σ = e, the
pair can get the two colours other than a and e in either order: afterwards two colours are possible. If two colours
are possible before a pair, two are possible after it: if neither is e, both stay; if one is e, it leads to both
colours other than a and e.

*First case.* Take s in the left set and s′ ≠ s in the right set. At v_{k−3} either s is possible, or two colours are.
So v_{k−3} can get a colour other than s′, and v_{k−2} gets s′. *Second case.* Because of the label s two colours are
possible at v_{k−3}, and one of them is not s; v_{k−2} gets s. ∎

**Lemma B.** *Let w be normal, all labels equal to s, s ∉ {p, q, t}, and let some colour of the left set for hub s
differ from some colour of the right set. Then w extends.*

*Proof.* With hub s the fives v₃, …, v_{k−2} all avoid a and s, and v₄, …, v_{k−3} see nothing else on the ring. So
the colours from v₃ to v_{k−2} may alternate between the two others. The number of steps, k − 5, is odd, so v₃ and
v_{k−2} get different colours, and either order is possible. ∎

**Lemma R.** *Let j ≥ 2, x₃ = x₅ = … = x_{2j−1} = β ≠ a, x₄ = … = x_{2j−2} = a, let ℓ = x_{2j} be neither a nor β, and
let x_{2j+1} = … = x_{k−3} = a, with labels other than a between them. If a ∉ {p, q, t}, the left set for hub a
contains ℓ and the right set for hub a contains a colour other than β, then w extends.*

*Proof.* Hub a, v₃ = ℓ. The fives v₄, …, v_{2j−1} see only a and β, so they may alternate between the two other
colours, and v_{2j−1} = ℓ, an even number of steps after v₃. Then v_{2j} avoids a, β, ℓ and gets the fourth colour.
v_{2j+1} avoids a, ℓ and this one, so it is β. From there argue as in the first case of Lemma A, with s = β and s′ ≠ β
in the right set. ∎

*Notation.* In `cases.txt` **A[r|l]** means: the word extends by Lemma A, r is the right and l the left set for hub a.
**B[r|l]** is the same for Lemma B, where the hub has the colour of all labels, and **R[r|l]** for Lemma R with hub a.
**E** stands for any of the three. For example A[d|b]: the right set is {d}, the left set {b}.

(By program, for k = 8, 10, 12: a normal word extends *exactly* if Lemma A or Lemma B applies to it. This is not
used.)

## 5. Theorem L: what the reducer leaves

**Theorem L.** *Let k ≥ 8 be even and let Fan(k) appear in a minimal counterexample. Then S contains a normal word
with x₀ = a, y₁ = p = d, q = c, for which this table names a row.*

<!-- BEGIN CELLS -->
| t x1 x2 | y2 y0 = b a | y2 y0 = c a | y2 y0 = b b | y2 y0 = c b | y2 y0 = b c | y2 y0 = c c |
|---|---|---|---|---|---|---|
| b b c | E | E | 54 | E | E | 53, 85, 102 |
| b b d | E | E | 8 | E | E | 7, 100 |
| b c b | 48, 72, 77 | 46, 76 | 91 | 87 | 86 | 90 |
| b c d | E | E | 4, 99, 104 | E | E | 3 |
| b d b | 21 | 25 | 64, 113 | 52, 89, 93 | 51, 88, 92 | 63 |
| b d c | 37, 59 (E if d is a label) | 36, 41 (E if d is a label) | 62 | 96 (E if d is a label) | 95 (E if d is a label) | 61 |
| d b c | E | E | 13 (E for b) | E | E | 14, 101, 103 |
| d b d | 65 (E for b) | 26 (E for b) | 66 (E for b) | 27 (E for b) | 22 (E for b) | 68 |
| d c b | E | E | 5, 39, 78 | E | E | 6 |
| d c d | 49 | 47 | 67 | 28 | 50 | 73, 97 |
| d d b | 35 (E for b, d, bd, cd, bcd) | 79 (E for b, d, bd, cd, bcd) | 9 (E for b) | 31 (E for b, d, bd, cd, bcd) | 29 (E for b, d, bd, cd, bcd) | 10 |
| d d c | 79 (E for b, d, bd, cd, bcd) | 38, 42 (E if d is a label) | 107 (E for b) | 32, 43 (E if d is a label) | 40, 56 (E if d is a label) | 15 |
<!-- END CELLS -->

*How to read it.* The rows give t, x₁, x₂, the columns y₂ and y₀. So the first cell stands for the front
`bda dcb abc`. The numbers are rows of the table in section 6; together they contain all label sets for this front,
but for those for which the cell says E: then the word extends. "E for b" is meant for the label set b, "E if d is a
label" for all label sets with d.

*Proof.* Take the word of Lemma 2. It is normal, with x₀ = a. Name the colours so that p = y₁ = d and q = c; this is
possible, because p and q are neighbours and neither is a. Then t ∈ {b, d}, since t ≠ a and t ≠ q. x₁ and x₂ are
different and not a, being next to x₀ and to x₃. y₂ is next to x_{k−3} and to y₁, so it is b or c. y₀ is next to y₁
and p, so it is a, b or c. These are the 12 rows and 6 columns.

Take hub a. The left set depends on t, x₁, x₂ only, the right set on y₀, y₂ only:

<!-- BEGIN SETS -->
| t x₁x₂ | left | t x₁x₂ | left | t x₁x₂ | left | | y₂y₀ | right |
|---|---|---|---|---|---|---|---|---|
| b bc, b bd | {b} | b dc | {d} | d cb | {c} | | ba, ca, cb, bc | {d} |
| b cb, b db | ∅ | d bc | {b} | d cd | ∅ | | bb, cc | ∅ |
| b cd | {c} | d bd | ∅ | d db, d dc | {d} | | | |
<!-- END SETS -->

If the right set is {d}, the word extends by Lemma A when the left set is {b} or {c}, and when the left set is {d} and
d is a label. In some other cells the words with all labels b extend by Lemma B, as noted there. For all the rest the
cell names rows that contain the family. Whether it names the right ones is seen by comparing fronts. The last part of
`results/even_fans/cases.txt` has a line for each cell. It gives for every label set the reason A or B, or the row
with the renaming. ∎

For example the cell in the row "b c b" and the column "y₂ y₀ = b b" is the front `bdb dcb acb`. Read backwards it is
b c a b c d b d b, and with b and d exchanged d c a d c b d b d, the front of row 91. This row has all seven label
sets.

## 6. Theorem T: the table

**Theorem T.** *For even k ≥ 8 no word of a family of this table is in S.*

**Rules.** The edge between x₁ and x₂ is written x1|x2, and so on; y2|a and x2|a are the edges between the front and
the tail. A *rule* starts with a change edge e and asks for its partner f. The answer names an arc whose block is
swapped, or a second change edge and a second question. "→ x2" means: swap the block of the arc that contains x₂.
*else* means every other partner, those in the tail included. So every rule covers every pattern.

Some rules speak of **T** and **L**. T is the arc that contains x₃. `T|` is the change edge at the end of T that one
reaches when walking from x₃ into the tail, and L is the arc after it. These rules are used only if a has its type
together with b, say, and some label is c or d (and in the same way for the other splits). Then L is the first such
label, a single vertex.

One rule serves for rows with different fronts. So in some rows it names an edge that cannot be the partner. **Such an
edge is passed over,** with the second question behind it if there is one; the other cases stay as they are. There are
two reasons:

- *It is no change edge,* because its two ends have colours of one type. Among the partners named this happens in 18
  rows: in row 92 with y0|p, in row 112 with y1|y0 and t|x0, and in the 16 others with y1|y0.
- *It is a change edge, but an odd number of change edges lies between it and the edge asked about.* By (P4) these two
  cannot be partners. Under the first question this happens in 11 rows: 20, 24, 30, 34, 45, 86, 87, 92, 93, 106, 111.
  For example, rule 2 names y1|y0 as a partner of x1|x2. In row 20, `bab dcb adb` with split ad | bc, y1|y0 is a
  change edge, but between the two lie the change edges y0|p, p|q and t|x0, and these are three.

The edge of the *first* question is a change edge in every row that uses the rule. A *second* question is asked only
after a partner that is possible in the row, and then its edge is a change edge too. In row 92, for example, the
second question of rule 11 would be about y1|y0, which is no change edge there; but it stands behind y0|p, which is
passed over.

<!-- BEGIN RULES -->
```
R1: x1|x2 ~ x0|x1 -> x1 ; else -> x2
R2: x1|x2 ~ y1|y0, t|x0 -> x1 ; else -> x2
R3: T| ~ y1|y0, t|x0, x1|x2 -> x2 ; else -> L
R4: T| ~ t|x0, x1|x2 -> x2 ; else -> L
R5: x0|x1 ~ y1|y0, t|x0 -> x0 ; else -> x1
R6: x1|x2 ~ q|t, x0|x1 -> x1 ; else -> x2
R7: x1|x2 ~ p|q -> t ; t|x0 -> x1 ; else -> x2
R8: x1|x2 ~ p|q -> t ; t|x0 -> x1 ; y1|y0 -> ( t|x0 ~ y0|p -> x1 ; else -> t ) ; else -> x2
R9: x1|x2 ~ y0|p -> t ; t|x0 -> x1 ; y2|y1 -> ( t|x0 ~ y1|y0 -> x1 ; else -> t ) ; else -> x2
R10: x1|x2 ~ q|t -> x0 ; x0|x1 -> x1 ; y1|y0 -> ( x0|x1 ~ y0|p -> x1 ; else -> x0 ) ; else -> x2
R11: x1|x2 ~ q|t, x0|x1 -> x1 ; T| -> x2 ; y0|p -> ( y1|y0 ~ T| -> y0 ; else -> L ) ; else -> L
R12: x0|x1 ~ y0|p -> t ; t|x0 -> x0 ; y2|y1 -> ( t|x0 ~ y1|y0 -> x0 ; else -> t ) ; else -> x1
R13: x1|x2 ~ y0|p, q|t -> x0 ; x0|x1 -> x1 ; y2|y1 -> ( x0|x1 ~ y1|y0 -> x1 ; else -> x0 ) ; else -> x2
R14: x0|x1 ~ x2|a -> x1 ; else -> t
R15: q|t ~ t|x0, x2|a -> t ; else -> q
R16: x1|x2 ~ p|q -> x0 ; x0|x1 -> x1 ; y1|y0 -> ( x0|x1 ~ y0|p -> x1 ; else -> x0 ) ; else -> x2
R17: q|t ~ t|x0 -> t ; x1|x2 -> x0 ; else -> q
```
<!-- END RULES -->

Rule 1 says: if {x₁} is a block, swap it, and if not, swap the block of x₂. (If x1|x2 and x0|x1 are partners, x₁ is a
block by (P4).)

**What the swapped block can be.** By (P4) the partner f tells in which stretch the block lies, and the arcs next to e
and next to f in one stretch are in one block. Every further arc of the same type in the stretch may or may not belong
to it. A second question cuts the stretch once more. For the tail this means:

- *Type without a.* The arcs of this type in the tail are single labels. So some labels may be exchanged with the
  block, and nothing else changes in the tail. The new word is normal. Its label set can be any set that arises from P
  by exchanging the two colours of the type at some of the labels that have them. If the type is cd, say, this means:
  a label b stays. If P contains c but not d, the labels c give c alone (none is exchanged), d alone (all are) or both
  c and d. If P contains c and d, these labels give c alone, d alone or both. For example, P = {b, c} gives bc, bd or
  bcd, and P = {b} gives only b.
- *Type with a*, say ab. If no label is c or d, the whole tail is one arc. If it is swapped, all xᵢ with odd i ≥ 3
  become b and all labels become a: the new word is normal with b in the place of a. If some label is c or d, the
  rules are such that the block contains no arc of the tail or just T; in the second case Lemma R is applied.

**Why one table serves for every k.** For the lemmas and for the table only the front, the label set and, in Lemma R, ℓ
matter. So it is enough to see that a long tail allows no swap that a short one does not allow already. The *part* of
a block *in the front* means the vertices of the front in it. Take a normal word, a split and a pattern, and let n be
the number of labels that have the type without a. Each of them is an arc by itself. If n = 0, the whole tail is one
arc, however long it is.

*Let n ≥ 6. Then the word can be shortened to one with n − 1 such labels so that the rule swaps a block with the same
part in the front, or the swapped block is {L} and nothing changes in the front.* (Hand proof.)

- *Two partners in the tail.* Between x₃ and x_{k−3} there are 2n ≥ 12 change edges, one on each side of each of the n
  labels. Outside there are at most 10, x2|a and y2|a among them. So there are partners e, f that both lie between x₃
  and x_{k−3}. Choose them with as few change edges as possible between them on the way through the tail. Chords do
  not cross, so change edges between them would be joined with each other; by the choice there are none. So e and f are
  the two ends of one arc X.
- *Shortening.* By (P4) X is a block by itself, and the two arcs next to X are in one block. If X is a label xᵢ, take
  out xᵢ and xᵢ₊₁; the two arcs next to X become one. If X has the type with a, it lies between two of the n labels.
  Take out X and the second of them, that is, the one farther from x₃. X begins and ends with vertices of odd number,
  so in both cases an even number of vertices is taken out. What is left is a normal word for a smaller even k ≥ 8,
  since n − 1 ≥ 5 labels remain. (It may have fewer colours as labels. This does not matter here: which edges are
  change edges, which patterns there are and what the rule answers depend only on the front, the split and n.)
- *The blocks.* The chords other than e, f are a pattern of the shorter word. The only arcs that were joined were in
  one block. So every block but {X} stays, with the same part in the front, and it contains one of the n labels
  exactly if it did before.
- *The answer of the rule.* A partner in the front stays the same edge, and a partner in the tail stays in the tail.
  If the rule does not speak of T and L, it therefore names the same arc, which is an arc of the front and not X. If
  it does, note that T is not X, since T begins at x₃ or before. If X is not L either, then T, `T|` and L stay, and
  the answer is the same.
- *X = L.* Then the partner of `T|` is the edge at the other end of L. Rules 3 and 4 answer L, and the block is {L}.
  Rule 11 also answers L, or else x1 after the partner q|t or x0|x1. In this case the block lies in the stretch
  without the tail, so it is the same in the shorter word.

By repeating this, n ≤ 5 is reached. So the parts in the front are those that occur for n ≤ 5, and whether labels are
exchanged with them is the same too. The new label set is always one of the sets described above. If the block
contains T, it contains no other arc of the tail: `T|` is one of the partners, so no other arc of the type with a in
the tail lies in the same stretch as T. (By program: the possible blocks were computed for n = 1 to 6. They are the
same for 3, 4, 5 and 6, and every new label set that is conceivable was tested, section 9.)

**How to read a row.** It gives a front, its label sets, the split and the number of the rule. The number after a
label set is the *level* of this family; the highest level is 21. The last column gives, for every arc the rule may
name, what the swaps of its block lead to: E, or rows. *Such a row contains the new family, renamed or reflected if
necessary, with a lower level.* So the table is proved by induction on the level, for all minimal counterexamples at
once: a word of S in a family of level m would give, by consistency for the split of the row, a word of S that extends
or lies in a family of a level below m. There is no word of the first kind by (S1), and none of the second kind by
induction.

**`results/even_fans/cases.txt` belongs to the proof.** It writes out every swap of every row, one line each. After
the head of the row, which repeats front, label sets with levels, split and rule, the parts of a line are:

1. the arc whose block is swapped;
2. the partners that lead to this swap, for some label set of the row. `T|` is written only if the rule speaks of it;
   `tail` is any other change edge between x₃ and x_{k−3}; `f+g` means f for the first question and g for the second;
3. the vertices of the front in the block, and whether labels are exchanged too ("+ labels" and "labels only": at
   least one; "(+ labels)": perhaps some), or T, or all the tail;
4. the new front;
5. the result: E with its reason, as in section 4, or a row `#n`. If it depends on the **new** label set, each result
   is followed by "for" and these sets. (They are the sets after the swap, in the colours of the new front, before any
   renaming.)
6. after a row, in brackets, the renaming that carries the new front to the front printed for that row: `[as is]`, no
   change; `[b<->d]`, exchange b and d; `[b->d->c->b]`, put d for b, c for d and b for c; `[mirror]`, read the front
   backwards; `[mirror, b<->d]`, do both, in any order. The renaming has to be applied to the label set as well.

"+ labels", "labels only" and "(+ labels)" do not say which label sets can arise; they are those described above under
"Type without a". If a line has only one result and no "for", that result holds for all of them.

An example, from row 82 (`bdc dcb dcb`, split ac | bd, rule 16):

    x0 : p|q, y1|y0+q|t : block {t x0} -> bdc dcd bcb : B[d|c] for b; #80 [as is] for c, d, bc, bd, cd, bcd

The rule asks for the partner of x1|x2. If it is p|q, or if it is y1|y0 and the partner of x0|x1 is q|t, then the
block of x₀ is {t, x₀}. After its swap the word extends by Lemma B if all labels are b, and otherwise it lies in row
80, whose front is this one.

An example with a renaming of three colours, from row 61 (`cba dcb cbc`, split ab | cd, rule 1):

    x2 : q|t : block {p q x2} (+ labels) -> cba cdb cbd : #52 [mirror, b->d->c->b] for b, bc, bd, bcd; #89 [mirror, b->d->c->b] for c; #93 [mirror, b->d->c->b] for d, cd

The new front is c b a c d b c b d. Put d for b, c for d and b for c, all three at once: b d a b c d b d c. Read this
backwards: c d b d c b a d b, that is `cdb dcb adb`, the front of rows 52, 89 and 93. The label sets are renamed in the
same way, but not reflected. For row 52 the sets b, bc, bd, bcd become d, bd, cd, bcd; these are the label sets of
that row. For row 89 c becomes b, and for row 93 d and cd become c and bc.

*To check a row*, first pass over the partners named that are not possible in it. Then go through the possible
partners f of its first question, find the possible blocks by (P4), and compare with the lines that name f. Then test
each E with the sets of section 4. For each `#n` apply the renaming to the new front and to the label sets, compare
with the head of row n, and compare the two levels.

<!-- BEGIN ROWS -->
| Row | Front y₂y₁y₀ pqt x₀x₁x₂ | Label sets : level | Split | Rule | Result |
|---|---|---|---|---|---|
| 1 | `bac dcb cbc` | b:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 1 | x1: E; x2: E |
| 2 | `bac dcd cdc` | b:1 bc:1 bd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 3 | `bca dcb cbc` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 1 | x1: E; x2: E |
| 4 | `bca dcb dbd` | c:1 bc:1 cd:1 bcd:1 | ab \| cd | 1 | x1: E; x2: E |
| 5 | `bca dcd bdb` | c:1 bc:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 6 | `bca dcd cdc` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 7 | `bda dcb cbc` | c:2 d:1 bc:2 bd:1 cd:1 bcd:1 | ab \| cd | 1 | x1: E, 30; x2: E |
| 8 | `bda dcb dbd` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 1 | x1: E; x2: E |
| 9 | `bda dcd bdb` | c:2 d:1 bc:2 bd:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E, 29, 31, 32, 40, 43, 56 |
| 10 | `bda dcd cdc` | b:2 c:2 d:1 bc:2 bd:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E, 29, 31, 32, 40, 43, 56 |
| 11 | `bdc dcb dbd` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 1 | x1: E; x2: E |
| 12 | `cab dcd bdb` | c:1 bc:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 13 | `cba dcd bdb` | c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 14 | `cba dcd cdc` | b:1 bc:1 bd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 15 | `cda dcd cdc` | b:2 c:2 d:1 bc:2 bd:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E, 29, 31, 32, 40, 43, 56 |
| 16 | `dab dcd bdb` | c:1 bc:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 17 | `dab dcd cdc` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 18 | `dac dcd bdb` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 19 | `dac dcd cdc` | b:1 bc:1 bd:1 bcd:1 | ad \| bc | 1 | x1: E; x2: E |
| 20 | `bab dcb adb` | c:1 bc:1 cd:1 bcd:1 | ad \| bc | 2 | x1: E; x2: E |
| 21 | `bda dcb adb` | b:2 c:2 d:1 bc:2 bd:1 cd:1 bcd:1 | ad \| bc | 2 | x1: E; x2: E, 36, 37, 41, 59 |
| 22 | `bdc dcd abd` | c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 2 | x1: E; x2: E |
| 23 | `cac dcb acb` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ac \| bd | 2 | x1: E; x2: E |
| 24 | `cac dcb adb` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ad \| bc | 2 | x1: E; x2: E |
| 25 | `cda dcb adb` | b:2 c:2 d:1 bc:2 bd:1 cd:1 bcd:1 | ad \| bc | 2 | x1: E; x2: E, 36, 37, 41, 59 |
| 26 | `cda dcd abd` | c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 2 | x1: E; x2: E |
| 27 | `cdb dcd abd` | c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 2 | x1: E; x2: E |
| 28 | `cdb dcd acd` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ac \| bd | 2 | x1: E; x2: E |
| 29 | `bdc dcd adb` | c:1 bc:1 | ab \| cd | 3 | x2: E; L: E |
| 30 | `cac dcb abd` | c:1 cd:1 | ad \| bc | 3 | x2: E; L: E |
| 31 | `cdb dcd adb` | c:1 bc:1 | ab \| cd | 3 | x2: E; L: E |
| 32 | `cdb dcd adc` | b:1 bc:1 | ac \| bd | 3 | x2: E; L: E |
| 33 | `dac dcb abc` | d:1 cd:1 | ac \| bd | 3 | x2: E; L: E |
| 34 | `dac dcb abd` | c:1 cd:1 | ad \| bc | 3 | x2: E; L: E |
| 35 | `bda dcd adb` | c:1 bc:1 | ab \| cd | 4 | x2: E; L: E |
| 36 | `cba dcb abc` | d:1 cd:1 | ac \| bd | 4 | x2: E; L: E |
| 37 | `cba dcb abd` | c:1 cd:1 | ad \| bc | 4 | x2: E; L: E |
| 38 | `cda dcd adc` | b:1 bc:1 | ac \| bd | 4 | x2: E; L: E |
| 39 | `bdb dcd acb` | b:1 | ab \| cd | 5 | x0: E; x1: E |
| 40 | `bdc dcd adc` | c:1 | ac \| bd | 6 | x1: E; x2: E |
| 41 | `cda dcb adc` | c:1 | ac \| bd | 6 | x1: E; x2: E |
| 42 | `cda dcd adc` | c:1 | ac \| bd | 6 | x1: E; x2: E |
| 43 | `cdb dcd adc` | c:1 | ac \| bd | 6 | x1: E; x2: E |
| 44 | `bab dcb acb` | b:19 c:1 d:19 bc:1 bd:19 cd:1 bcd:1 | ac \| bd | 7 | t: E, 60; x1: E; x2: E, 105, 111 |
| 45 | `bca dcb adb` | c:1 bc:1 cd:1 bcd:1 | ad \| bc | 7 | x1: E; x2: E |
| 46 | `cda dcb acb` | b:2 d:1 bc:2 bd:1 cd:1 bcd:1 | ac \| bd | 7 | t: E; x1: E, 33; x2: E |
| 47 | `cda dcd acd` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ac \| bd | 7 | t: E; x1: E; x2: E |
| 48 | `bda dcb acb` | d:1 bd:1 | ac \| bd | 8 | t: E; x1: E; x2: E |
| 49 | `bda dcd acd` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ac \| bd | 8 | t: E; x1: E; x2: E |
| 50 | `bdc dcd acd` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ac \| bd | 8 | t: E; x1: E; x2: E |
| 51 | `bdc dcb adb` | d:1 bd:1 cd:1 bcd:1 | ad \| bc | 9 | t: E; x1: E; x2: E |
| 52 | `cdb dcb adb` | d:1 bd:1 cd:1 bcd:1 | ad \| bc | 9 | t: E; x1: E; x2: E |
| 53 | `cda dcb cbc` | d:1 bd:1 cd:1 bcd:1 | ab \| cd | 10 | x0: E; x1: E; x2: E |
| 54 | `cda dcb dbd` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 10 | x0: E; x1: E; x2: E |
| 55 | `cdb dcb dbd` | b:1 c:1 d:1 bc:1 bd:1 cd:1 bcd:1 | ab \| cd | 10 | x0: E; x1: E; x2: E |
| 56 | `bdc dcd adc` | b:1 bc:1 | ac \| bd | 11 | y0: E; x1: E; x2: E; L: E |
| 57 | `bdc dcd bdb` | d:1 bd:1 cd:1 bcd:1 | ad \| bc | 13 | x0: E; x1: E; x2: E |
| 58 | `cdb dcd bdb` | d:1 bd:1 cd:1 bcd:1 | ad \| bc | 13 | x0: E; x1: E; x2: E |
| 59 | `bda dcb adc` | b:1 | ab \| cd | 14 | t: E; x1: E |
| 60 | `bca dcd bab` | b:2 d:4 bd:4 | ad \| bc | 1 | x1: 39, 78; x2: E |
| 61 | `cba dcb cbc` | b:2 c:8 d:8 bc:2 bd:2 cd:8 bcd:2 | ab \| cd | 1 | x1: E; x2: E, 51, 52, 88, 89, 92, 93, 95, 96 |
| 62 | `cba dcb dbd` | b:2 c:8 d:8 bc:2 bd:2 cd:8 bcd:2 | ab \| cd | 1 | x1: E; x2: E, 51, 52, 88, 89, 92, 93, 95, 96 |
| 63 | `dba dcb cbc` | b:2 c:8 d:8 bc:2 bd:2 cd:8 bcd:2 | ab \| cd | 1 | x1: 24; x2: E, 51, 52, 88, 89, 92, 93, 95, 96 |
| 64 | `dba dcb dbd` | b:21 c:8 bc:2 bd:21 cd:8 bcd:2 | ab \| cd | 1 | x1: 20, 112; x2: E, 51, 52, 88, 89, 92, 93, 95, 96 |
| 65 | `bda dcd abd` | c:2 d:3 bc:2 bd:3 cd:2 bcd:2 | ab \| cd | 2 | x1: E, 16, 71; x2: E |
| 66 | `bdb dcd abd` | c:2 d:3 bc:2 bd:3 cd:2 bcd:2 | ab \| cd | 2 | x1: E, 16, 71; x2: 13 |
| 67 | `bdb dcd acd` | b:10 c:2 d:10 bc:2 bd:10 cd:2 bcd:2 | ac \| bd | 2 | x1: 18; x2: 4, 5, 39, 78, 99, 104 |
| 68 | `cdc dcd abd` | b:2 c:10 d:10 bc:2 bd:2 cd:10 bcd:2 | ab \| cd | 2 | x1: 17; x2: 14, 101, 103 |
| 69 | `bdc dcd bdb` | c:2 bc:2 | ab \| cd | 3 | x2: E; L: 57 |
| 70 | `cdb dcd bdb` | c:2 bc:2 | ab \| cd | 3 | x2: E; L: 58 |
| 71 | `dab dcd bdb` | d:2 bd:2 | ab \| cd | 3 | x2: E; L: 12, 16 |
| 72 | `bda dcb acb` | c:2 bc:2 cd:2 bcd:2 | ac \| bd | 7 | t: E; x1: E, 34; x2: E, 45 |
| 73 | `cdc dcd acd` | b:2 d:14 bc:2 bd:2 cd:14 bcd:2 | ac \| bd | 8 | t: 3; x1: E, 19, 108; x2: 6 |
| 74 | `bdc dcb dcd` | b:2 c:2 d:2 bc:2 bd:2 cd:2 bcd:2 | ad \| bc | 12 | t: 55; x0: E; x1: 11 |
| 75 | `cdb dcb dcd` | b:2 c:2 d:2 bc:2 bd:2 cd:2 bcd:2 | ad \| bc | 12 | t: 11; x0: E; x1: 55 |
| 76 | `cda dcb acb` | c:2 | ac \| bd | 15 | q: E; t: E, 47 |
| 77 | `bda dcb acb` | b:3 | ab \| cd | 1 | x1: 21; x2: E |
| 78 | `bca dcd bdb` | d:3 bd:3 | ab \| cd | 4 | x2: E; L: 5, 9 |
| 79 | `bda dcd adc` | c:3 bc:3 | ab \| cd | 5 | x0: 31, 70; x1: 49 |
| 80 | `bdc dcd bcb` | c:3 d:3 bc:3 bd:3 cd:3 bcd:3 | ab \| cd | 5 | x0: E; x1: 57, 69 |
| 81 | `cdb dcd bcb` | c:3 d:3 bc:3 bd:3 cd:3 bcd:3 | ab \| cd | 5 | x0: E; x1: 58, 70 |
| 82 | `bdc dcb dcb` | b:3 c:4 d:4 bc:4 bd:4 cd:4 bcd:4 | ac \| bd | 16 | x0: E, 80; x1: E; x2: 74 |
| 83 | `cda dcb cdc` | c:3 | ac \| bd | 17 | q: E; t: 15; x0: 41 |
| 84 | `cdb dcb dcb` | b:4 c:4 d:4 bc:4 bd:4 cd:4 bcd:4 | ac \| bd | 1 | x1: E; x2: E, 75, 81 |
| 85 | `cda dcb cbc` | c:4 | ac \| bd | 6 | x1: 15, 83; x2: E |
| 86 | `bdc dcb acb` | b:5 c:5 d:10 bc:5 bd:10 cd:10 bcd:10 | ad \| bc | 5 | x0: 82; x1: E, 53, 54, 85, 102 |
| 87 | `cdb dcb acb` | b:5 c:5 d:10 bc:5 bd:10 cd:10 bcd:10 | ad \| bc | 5 | x0: 84; x1: E, 53, 54, 85, 102 |
| 88 | `bdc dcb adb` | b:6 | ab \| cd | 1 | x1: 86; x2: E |
| 89 | `cdb dcb adb` | b:6 | ab \| cd | 1 | x1: 87; x2: E |
| 90 | `dca dcb cbc` | b:11 c:6 d:6 bc:11 bd:11 cd:6 bcd:11 | ab \| cd | 1 | x1: 23; x2: E, 86, 87 |
| 91 | `dca dcb dbd` | b:20 c:6 d:20 bc:11 bd:20 cd:6 bcd:11 | ab \| cd | 1 | x1: 44; x2: E, 86, 87 |
| 92 | `bdc dcb adb` | c:6 bc:6 | ab \| cd | 11 | x1: 86; x2: E; L: 51 |
| 93 | `cdb dcb adb` | c:6 bc:6 | ab \| cd | 11 | y0: E; x1: 87; x2: E; L: 52 |
| 94 | `cdc dcb cab` | b:7 bc:7 bd:12 bcd:12 | ac \| bd | 8 | t: 2; x1: 46, 90; x2: 1 |
| 95 | `bdc dcb adc` | b:7 c:7 bc:7 | ad \| bc | 9 | t: 89, 93; x1: E; x2: 88, 92 |
| 96 | `cdb dcb adc` | b:7 c:7 bc:7 | ad \| bc | 9 | t: 88, 92; x1: E; x2: 89, 93 |
| 97 | `cdc dcd acd` | c:7 | ac \| bd | 15 | q: E; t: 3, 90 |
| 98 | `bca dcb cdc` | b:15 c:8 d:15 bc:15 bd:15 cd:15 bcd:15 | ac \| bd | 5 | x0: E; x1: 3, 6, 73, 90, 97 |
| 99 | `bca dcb dbd` | b:9 bd:9 | ad \| bc | 4 | x2: E; L: 4, 62 |
| 100 | `bda dcb cbc` | b:9 | ac \| bd | 4 | x2: E; L: 7, 10, 63, 68 |
| 101 | `cba dcd cdc` | d:9 cd:9 | ac \| bd | 4 | x2: E; L: 14, 15, 53, 61 |
| 102 | `cda dcb cbc` | b:9 bc:9 | ac \| bd | 4 | x2: E; L: 14, 15, 53, 61 |
| 103 | `cdc dcd abc` | c:9 | ac \| bd | 6 | x1: 15, 61; x2: E |
| 104 | `bdb dcb acd` | b:9 | ab \| cd | 14 | t: E; x1: 62 |
| 105 | `bca dcb dad` | b:10 d:10 bd:10 | ab \| cd | 1 | x1: 99, 104; x2: E |
| 106 | `cba dcb cdc` | b:10 c:10 d:10 bc:10 bd:10 cd:10 bcd:10 | ac \| bd | 12 | x0: E; x1: 14, 15, 53, 61, 85, 101, 102, 103 |
| 107 | `bdb dcd adc` | c:11 d:11 bc:11 bd:11 cd:11 bcd:11 | ab \| cd | 5 | x0: E, 31, 58, 70; x1: 67 |
| 108 | `dac dcd cdc` | d:13 cd:13 | ac \| bd | 3 | x2: E; L: 1, 2, 19, 94 |
| 109 | `bca dcb cdb` | b:16 d:16 bd:16 | ad \| bc | 1 | x1: E; x2: 98, 106 |
| 110 | `bca dcb adb` | b:17 d:17 bd:17 | ac \| bd | 5 | x0: 109; x1: E, 48, 49, 77 |
| 111 | `bca dcb dab` | b:18 d:18 bd:18 | ad \| bc | 7 | x1: 110; x2: E |
| 112 | `bab dcb adb` | d:20 bd:20 | ab \| cd | 3 | x2: E; L: 20, 44 |
| 113 | `bdb dcb adb` | b:21 | ab \| cd | 1 | x1: 91; x2: E |
<!-- END ROWS -->

*Proof.* Row by row, as said. All swaps are written out in `results/even_fans/cases.txt`. They were found and are
checked by program; no person has gone through all of them. The nine rows that follow are worked out in words. Between
them they use every kind of rule: one question (rows 1, 21, 85), T and L with Lemma R (row 102), a second question
(row 82), a second question about T| (row 93), and the rules 14, 15 and 17, which begin at another edge (rows 59, 97,
83). ∎

In the examples "from the left" gives v₁, v₂, v₃ and "from the right" v_k, v_{k−1}, v_{k−2}, in this order. A change
edge that is not named under a question cannot be the partner, because an odd number of change edges lies between the
two.

<!-- BEGIN EXAMPLES -->
**Row 1**, `bac dcb cbc`, split ab | cd, rule 1. The arcs are {y₂, y₁} together with the end of the tail (an a, and
labels b next to it), {y₀, p, q}, {t}, {x₀}, {x₁}, {x₂}, and then those of the tail. Partner of x1|x2:

- *x0|x1.* Then {x₁} is a block. Its swap gives `bac dcb cac`. Hub a: from the left v₁ = d, v₂ = b, v₃ = d. From the
  right v_k = b, v_{k−1} is c or d, and v_{k−2} is c or d. The sets {d} and {c, d} have two colours together, so the
  word extends by Lemma A.
- *Any other edge.* t|x0 is not possible, since only x0|x1 lies between, and y1|y0 is not possible for the same
  reason: three change edges lie between. So the partner is q|t or an edge of the tail. The block of x₂ lies in the
  stretch that begins with x₂ and goes into the tail. If the partner is q|t, this stretch goes on to q, and by (P4)
  the block contains {y₀, p, q}. It may contain labels c, d. It contains nothing else: the only other arc of this type
  is {x₀}, in the other stretch. The new front is `bac dcb cbd` or, for q|t, `bad cdb cbd`. In both v₁ = d, v₂ = c, v₃
  = b from the left; from the right v_k = b, and v_{k−2} is c or d. So Lemma A applies, for every label set.

**Row 21**, `bda dcb adb`, split ad | bc, rule 2. Here y1|y0 is no change edge, because y₁ = d and y₀ = a; it is
passed over. The front arcs are {y₂}, {y₁, y₀, p}, {q, t}, {x₀, x₁}, {x₂}; of these y₂, {q, t} and x₂ have the type
bc. Partner of x1|x2:

- *t|x0.* {x₀, x₁} is a block. The swap gives `bda dcb dab`. Hub a: from the left c, d, c; from the right b, c, d.
  Lemma A with {c} and {d}.
- *y2|y1.* The stretch begins with x₂, contains the tail and ends with y₂. So x₂ and y₂ are in one block, perhaps with
  labels b, c. The new front is `cda dcb adc`. Hub a: from the left c, b, d; from the right c, b, d. Both sets are
  {d}. If d is a label, Lemma A applies. If not, the word is in row 41 for the label set c: the front is the same. For
  the label sets b and bc it is in row 36: `cda dcb adc` read backwards is c d a b c d a d c, and with b and d
  exchanged c b a d c b a b c. This is the front of row 36, and the label sets become d and cd. Both rows have level
  1, below the level 2 of these label sets here.
- *Any other edge.* This is x2|a or an edge of the tail. The block consists of x₂ and perhaps labels b, c. The new
  front is `bda dcb adc`. Hub a: from the left c, b, d; from the right b, c, d. If d is a label, Lemma A applies. If
  not, the word is in row 59 for the label set b, and for c and bc in row 37, again read backwards with b and d
  exchanged. All these levels are 1.

**Row 102**, `cda dcb cbc`, labels b, or b and c, split ac | bd, rule 4. T consists of x₂, x₃ and what follows up to
the first label b, which is L. The other arcs of the front are {y₂} with the end of the tail, {y₁}, {y₀}, {p}, {q},
{t}, {x₀}, {x₁}. Partner of T|:

- *x1|x2 or t|x0.* The block of x₂ is T, or T with x₀: in the second case T and {x₀} are the arcs next to T| and t|x0.
  After the swap x₃, x₅, … up to L are c, the labels c in this run are a, and the front is `cda dcb cba` or
  `cda dcb aba`. Lemma R with β = c, ℓ = b, hub a: from the left v₁ = d, v₂ = c, and v₃ can be b. From the right v_k =
  c, v_{k−1} = b, v_{k−2} = d, because y₀ is a, y₁ is d and y₂ is c. And d ≠ c. So the word extends.
- *Any other edge.* These are the edges of the tail, y1|y0 and p|q. (y2|y1, y0|p, q|t and x0|x1 have an odd number of
  change edges between them and T|.) The block of L lies in the stretch that begins with L. It contains L, perhaps
  other labels b; also y₁ if the partner is y1|y0; also p, and perhaps y₁, if it is p|q. So at least one label becomes
  d, and the new label set contains d. The new fronts are `cda dcb cbc`, `cba dcb cbc`, `cda bcb cbc`, `cba bcb cbc`.
  The first two are the fronts of rows 53 and 61. The last two, read as they stand but with b and d exchanged, are c b
  a d c d c d c and c d a d c d c d c, the fronts of rows 14 and 15; there the label set contains b after the
  renaming. All levels there are at most 8 < 9.

**Row 85**, `cda dcb cbc`, all labels c, split ac | bd, rule 6. The whole tail with x₂ and y₂ is one arc. The others
are y₁, y₀, p, q, t, x₀, x₁, all single. Partner of x1|x2:

- *x0|x1.* {x₁} is a block. The swap gives `cda dcb cdc`, labels c: row 83, level 3 < 4.
- *q|t.* The stretch has the arcs t, x₀, x₁, so {t, x₁} is a block by (P4). The swap gives `cda dcd cdc`, labels c:
  row 15, level 2.
- *y2|y1 or y0|p.* The block of x₂ is the arc y₂–tail–x₂; in the second case y₀ is next to y0|p and so also in the
  block. The swap makes all labels a and x₃ = … = x_{k−3} = c; the fronts are `ada dcb cba` and `adc dcb cba`. The hub
  gets a, the colour of all labels, which is not in {p, q, t}. From the left v₁ = d, v₂ = c, v₃ is b or d; from the
  right v_{k−2} is b or d as well. So Lemma B applies.

**Row 82**, `bdc dcb dcb`, split ac | bd, rule 16. The arcs of the front are {y₂, y₁}, {y₀}, {p}, {q}, {t, x₀}, {x₁},
{x₂}. Those of type ac are y₀, q, x₁, those of type bd the others. Partner of x1|x2:

- *x0|x1.* {x₁} is a block. The swap gives `bdc dcb dab`. Hub a: from the left c, d, c; from the right b, c, d: Lemma
  A.
- *p|q.* The stretch has the arcs q, {t, x₀}, x₁. The only one of type bd is {t, x₀}, so it is a block. The swap gives
  `bdc dcd bcb`. If all labels are b, give the hub b: from the left a, d, c; from the right a, c, d; Lemma B. If not,
  the word is in row 80, whose front this is, with level 3 < 4.
- *y1|y0.* The stretch has the arcs y₀, p, q, {t, x₀}, x₁, and y₀ and x₁ are in one block. Now ask for the partner of
  x0|x1. It lies in the same stretch, so it is q|t or y0|p. If it is q|t, {t, x₀} is a block again, with the same
  result. If it is y0|p, the chord cuts p, q, {t, x₀} off, so the block of x₁ is {y₀, x₁}. The swap gives
  `bda dcb dab`. Hub a: from the left c, d, c; from the right b, c, d: Lemma A.
- *Any other edge.* This is an edge of the tail or x2|a. The block consists of x₂ and perhaps labels b, d. The new
  front is `bdc dcb dcd`, that of row 74. All label sets are there with level 2 < 3.

**Row 93**, `cdb dcb adb`, labels c, or b and c, split ab | cd, rule 11. The arcs of the front are {y₂, y₁}, {y₀}, {p,
q}, {t, x₀}, {x₁}; T consists of x₂, x₃ and what follows up to the first label c, which is L. Partner of x1|x2:

- *x0|x1.* {x₁} is a block. The swap gives `cdb dcb acb`, row 87, with level 5 < 6 for these label sets.
- *T|.* T is a block. Its swap gives `cdb dcb ada`, and x₃, x₅, … up to L are b. Lemma R with β = b, ℓ = c, hub a:
  from the left v₁ = c, v₂ = b, and v₃ is c or d; from the right c, b, d, and d ≠ b.
- *y0|p.* In the stretch from x₂ through the tail to y₀ the arcs T and {y₀} are in one block. Ask for the partner of
  y1|y0. If it is T|, everything between L and y₁ is cut off, and the block of y₀ consists of y₀ and T. The swap gives
  `cda dcb ada`, and Lemma R applies as before: from the right again c, b, d. If it is another edge f, it lies after
  L, in the tail or at y2|a. Then {y₂, y₁} lies between f and y1|y0, and so on the other side of this chord than L; p,
  q and x₁ are cut off by the first chord. So the block of L consists of labels c, L among them. After the swap the
  front is `cdb dcb adb` as before, but some label is d. This is row 52, level 1.
- *Any other edge.* This is y2|a or an edge of the tail after L. The block of L consists again of labels c only: {y₂,
  y₁}, p, q, x₁ lie in the other stretch. The result is as before, row 52.

**Row 59**, `bda dcb adc`, all labels b, split ab | cd, rule 14. The whole tail with y₂ is one arc. The others are
{y₁}, {y₀}, {p, q}, {t, x₀}, {x₁, x₂}, and there are 6 change edges. Partner of x0|x1:

- *x2|a.* {x₁, x₂} is a block. The swap gives `bda dcb acd`. Hub a: from the left d, b, c; from the right b, c, d:
  Lemma A.
- *q|t.* {t, x₀} is a block. The swap gives `bda dca bdc`. The hub gets b, the colour of all labels: from the left c,
  a, d; from the right v_k = c, v_{k−1} = a, v_{k−2} is c or d. Lemma B with d from the left and c from the right.
- *y1|y0.* The stretch has the arcs y₀, {p, q}, {t, x₀}, so {y₀, t, x₀} is a block by (P4). The swap gives
  `bdb dca bdc`. Hub b: from the left c, a, d; from the right v_{k−2} can be c (v_k = c, v_{k−1} = a). Lemma B again.

**Row 97**, `cdc dcd acd`, all labels c, split ac | bd, rule 15. The whole tail with y₂ is one arc. The others are
{y₁}, {y₀}, {p}, {q}, {t}, {x₀, x₁}, {x₂}, and there are 8 change edges. Partner of q|t:

- *t|x0.* {t} is a block. The swap gives `cdc dcb acd`. Read backwards with b and d exchanged it is b c a d c b c b c,
  row 3; label c, level 1.
- *x2|a.* The stretch has the arcs t, {x₀, x₁}, x₂, so {t, x₂} is a block. The swap gives `cdc dcb acb`. Read
  backwards with b and d exchanged it is d c a d c b c b c, row 90; label c, level 6 < 7.
- *p|q.* {q} is a block. The swap gives `cdc dad acd`. Now q is a, so the hub gets c, the colour of all labels: from
  the left b, a, b; from the right v_{k−2} can be d (v_k = a, v_{k−1} = b, or the other way round). Lemma B.
- *y1|y0.* The stretch has the arcs y₀, p, q, so {y₀, q} is a block. The swap gives `cda dad acd`. Hub c: from the
  left b, a, b; from the right v_k = b, v_{k−1} = a, and v_{k−2} can be d. Lemma B.

**Row 83**, `cda dcb cdc`, all labels c, split ac | bd, rule 17. The whole tail with x₂ and y₂ is one arc, and y₁, y₀,
p, q, t, x₀, x₁ are single. Partner of q|t:

- *t|x0.* {t} is a block. The swap gives `cda dcd cdc`, row 15; label c, level 2 < 3.
- *x1|x2.* The stretch has the arcs t, x₀, x₁, so {x₀} is a block. The swap gives `cda dcb adc`, row 41; label c,
  level 1.
- *p|q.* {q} is a block. The swap gives `cda dab cdc`. The hub gets c: from the left a, b, d; from the right v_k = b,
  v_{k−1} = a, and v_{k−2} can be b. Lemma B.
- *y1|y0.* {y₀, q} is a block. The swap gives `cdc dab cdc`. Hub c: from the left a, b, d; from the right v_{k−2} can
  be b (v_k = b, v_{k−1} = a). Lemma B.
<!-- END EXAMPLES -->

## 7. Theorem V, and all fans

**Theorem V.** *For every even k ≥ 8, Fan(k) does not appear in a minimal counterexample.*

*Proof.* If it did, S would contain a word of a family of the table, by Theorem L. By Theorem T it does not. ∎

For k = 8 this is configuration 633. Until now it had only a machine check here (L013, section 3).

**All fans.** The table needs a label, so it says nothing for k = 4 and k = 6. These have lists. The numbers are the
two counts of L012; "–" means that there is no list, so that neither count applies.

<!-- BEGIN FANS -->
| k | Configurations | Proof | Status | List | Word by word |
|---|---|---|---|---|---|
| 3, 5, 7, … | 2, 324, 622 | [L016](draft-L016-odd-fans.md), Theorem O, for all odd k at once | draft, hand proof | – | – |
| 4 | 24 | [L012](draft-L012-added-edges.md), a list | draft, list checked by program | 20 | 39 |
| 6 | 567 | [L013](draft-L013-fans.md), a list | draft, list checked by program | 60 | 96 |
| 8, 10, 12, … | 633 | Theorem V, for all even k ≥ 8 at once | draft, proof by cases, checked by program | – | – |
<!-- END FANS -->

So *if these four drafts are right, no Fan(k) with k ≥ 3 appears in a minimal counterexample.* **All four are drafts;
none is adopted.** The four proofs are different, and they do not rest on the same things: L016 and this draft rest on
(2.1) of RSST and a little topology of the plane, the lists of 24 and 567 on L012 and all that L012 rests on, for 567
also on Lemma F of L013. The list for 567 is within the aim of about 60 by the first count only; word by word it is
far above it. (2 has a proof of its own in the lemma L003, 24 also one in words in L012, and 24, 324 and 567 have
further lists; see there.) That all these fans are reducible is not new: the repository named at the head reports it
for every k ≥ 3, and for k ≤ 8 it is part of the computation of RSST.

## 8. How it was found, and what failed

All of this is machine data from search programs that are not in the repository, and no program here checks it, but
for the count of the fronts of the table in section 6. **"Not found" is not "does not exist".** A *class* is a front
with a label set, up to renaming and reflection. *Order fixed* means: rounds are computed first for all classes, and a
class may only lead to classes of an earlier round. "Optimal" is the word of the solver for the integer programme
named.

- *Classes.* The reducer leaves 301 classes. With swaps of one block all of them fall, for k = 12 and 14 in at most 11
  rounds.
- *Number of fronts, swaps of one block.* With the order fixed the least cost (10 for a front, 1 for a class) is
  reached with 98 fronts and 462 classes, for k = 12 and for k = 14. This is not the least possible number: the table
  of section 6 prints 90 different fronts, which are 84 up to renaming and reflection (478 families). It was found
  with a free order and another cost. Whether fewer than 84 are possible is not known. (The numbers 90 and 84 are
  checked by program, unlike the rest of this section.)
- *Blocks of both types swapped at once.* With the order fixed the optimum has 81 fronts and 407 classes. With a free
  order a solution with 78 fronts and 396 classes was found; the solver was stopped before it could say whether it is
  the best. Such swaps are not used, so that Lemma 3 of L016 is enough.
- *Other reducers with x₃ = x₅ = … = x_{k−3}*, k = 12, swaps of both types: all ways to fill the disc with merges and
  added edges, also with new vertices, each joined to all corners of one face and to nothing else. Those for which all
  classes left do fall leave 16 different sets of classes, 10 of them without a new vertex. With the order fixed the
  reducer used here needs the fewest fronts (81), the next one 86, the others 128 to 204. Larger pieces with new
  vertices joined to each other were not tried.
- *Words with other fixed vertices*, k = 12, whole classes. For x₂ = x₄ = … = x_{k−2} no reducer without new vertices
  was found that leaves only classes that fall. For x₄ = x₆ = … = x_{k−4} there are such reducers; the fewest rounds
  among them are 33 with swaps of one type and 22 with both. They were not followed.
- *Without Lemma R*, that is, if every swap has to keep the word normal, the search with small rules (at most 4
  questions in a row and 10 answers) left 94 of the 301 classes open.
- *The table is not known to be the shortest.* It is the optimum of one integer programme (4 for a row, 1 for every
  answer of its rule, 8 for a rule) over the fronts of an earlier solution and a fixed pool of small rules. A run with
  8 more fronts was stopped without a better table and without a proof that there is none. No proof by about 30 lemmas
  in the style of L016 was found.
- *Small k.* The least systems for k = 8 or 10 alone have more fronts, 198 and 120 against 98. So the table was looked
  for with k = 12.
- *Errors on the way* (from memory, no logs were kept). A first search for rules used ranks for which small rules do
  not suffice and reported "infeasible"; with ranks computed for small rules it worked. Two rows of an earlier table
  used an extension that none of Lemmas A, B, R explains; since then only these lemmas count.

## 9. Programs

`python -m src.check_even_fans` and `python -m src.test_even_fans`. Both take a larger k as an option
(`python -m src.check_even_fans 18`).

**What is read from this text, and what is not.** Read and compared are the tables between the marks `BEGIN` and
`END`; in the examples only the new fronts, which have to be those of all swaps of the row; the numbers of rows,
rules, families, swaps, tests, patterns, pairs and false changes; and that the files named exist. Every line of
`results/even_fans/cases.txt` is read. *Everything else is not read:* the proofs of Lemmas 2, A, B, R, of (P4) and of
Theorem L, the colourings in the examples, and the explanations in section 6. They stand in the program as a copy made
by hand. **So a false change of the prose is accepted.** The last reader tried this: of 29 false changes, two were
accepted, "odd" changed to "even" in Lemma B and x_{k−1} to x_{k−2} in the set N of Lemma 2. (Of section 6 outside
the marks, the numbers of rows in which a named partner is passed over are read.)

Results of 2026-12-25:

- **Lemma 2**, for even k from 8 to 30, on the lists of neighbours: M and N are connected by the edges that are kept
  and have no common vertex; every five is in one of them or deleted; the numbers of the xᵢ in M differ by at least 2;
  p and x_{k−1} are not consecutive around v_k. Lemma 1 of L016 and the topology are not checked.
- **Section 3**: (P4), and (P1) and (P2) of L016, for all 625 patterns with at most 14 arcs.
- **Section 4**: "extends" is computed along the path of fives, for k = 8 compared with trying all colours on the
  graph. Lemmas A and B against "extends" for all normal words with k = 8, 10, 12, Lemma R for all words with its
  conditions and k = 8, 10.
- **Theorem L**: the table SETS; the 72 cells for all label sets; and every word that the merge and the edges allow,
  for k = 8, 10, 12: what does not extend has a row.
- **The rules**: for every row, that the edge of the first question is a change edge, and that of a second question if
  it is reached; which of the partners named are no change edge, and which are excluded by parity.
- **Theorem T**: for every row, every word and every pattern of the split the rule is followed as printed. The result
  has to extend by one of Lemmas A, B, R, and also by "extends", or to be in a printed row with a lower level. k = 8,
  10, 12, 14: 2667094 pairs of a word and a pattern. The last column and `results/even_fans/cases.txt` have to be
  exactly what occurs for k = 12: 476 swaps, their partners, new label sets, results and renamings; for k = 14 the
  same swaps, partners, label sets and results are found. With the option 18 nothing wrong was found either: 163582718
  pairs for even k from 8 to 18.
- **Without k**: for tails with 1 to 6 labels of the type without a the blocks that can occur are computed. They are
  the same for 3, 4, 5 and 6. For each of them *every* new label set that is conceivable, and for Lemma R every
  possible ℓ, is tested with the sets of section 4 alone, and the levels: 4395 tests.
- **Second ways** (`src/test_even_fans.py`), k = 8, 10, 12: with "extends" of `src/check_odd_fans.py` and patterns
  made from divisions of the arcs, the plain statement without the rules: for every family and its split every pattern
  has a block whose swap gives a word that extends or lies in a family of lower level. `cases.txt` is gone through as
  a reader would, line by line, with a second program: the new front from the block, the sets of the reason, the
  renaming, all label sets that can arise, and that the level of the row named is below the highest one of the
  row in question. The merge of Lemma 2 with its two added edges is drawable and
  safe by the tests used for L012 and L013, so Lemma 2 follows from these drafts too; it is the merge that the page of
  the outside repository draws, compared with a copy by hand of what the script of the page does. The table FANS is
  compared with the tables of L012 and L013.
- **Damage** (`src/test_even_fans.py`): 9 false changes of the program and 420 false changes of the tables and examples
  of this text and of `results/even_fans/cases.txt` are refused. They are chosen at random with a fixed start, all in
  places that are read. 167 of them are refused by the tests of Theorems L and T alone; the others only because
  something printed is no longer what was computed. So a change that is refused need not make a statement false: a
  level that is too high would be harmless.

**By hand only:** everything for k beyond the values named, that is, the general proof: Lemmas 2, A, B, R, (P4),
Theorem L, and that one table serves for every k (section 6; the hand proof there leads every tail to one with at most
5 labels of the type without a, and the check without k covers 1 to 6). What is taken from L016, and (2.1) of RSST.
Section 8, and what is said of the outside repository, but for its merge, are reports.

## Record

- The reducer is that of the outside repository. The table was found by the searches of section 8, not by thought.
- **Errors and faults of earlier versions**, all mended, most of them found by the second reader. None concerned the
  theorem, a lemma or a row. (1) The head called Theorem T a hand proof; it is a proof by cases, found and checked by
  program. (2) The numbers 98 and 81 of section 8 were called optimal without saying "for one fixed order"; the table
  itself has 84 fronts up to renaming and reflection. (3) For the words with x₄ = x₆ = … = x_{k−4} the number 33 was
  said of one reducer; it is the least over all found there. (4) It was not said which limits the search with new
  vertices had. (5) `cases.txt` showed neither the partners nor which label set leads to which row, nor the renaming.
  (6) It was not said that a rule may name a partner that is no change edge. (7) In row 1 the arc {x₀} was not
  mentioned.
- **Faults found by the third reader** (the second besides the writer), all in explanations, none in the theorem, a
  lemma, a row or `cases.txt`. Each was tested before it was mended. (1) *A false sentence:* section 6 said "The edges
  that a rule asks about are change edges in every row that uses it". In row 92 the second question of rule 11 is
  about y1|y0, which is no change edge there. It did no harm, because that question is not reached. (2) Section 6 did
  not say that a named partner may also be excluded by parity; this stopped the reader in row 20. (3) It was written
  that the table has 84 fronts. It prints 90, and 84 is the number up to renaming and reflection. (4) The reason why
  one table serves for every k was too short for long tails; it is now a full argument. (5) There was no example of a
  renaming of three colours, and the label sets behind "(+ labels)" were left to the reader. While (1) was tested one
  more false statement came up: that the partner that is no change edge is "always" y1|y0, "in row 92 also" y0|p. In
  row 92 the only one is y0|p.
- **New in the version before this one:** Lemma 2 is proved by one contraction, with the argument that p and x_{k−1}
  are not adjacent, so that L010, L012 and L013 are not needed; (P4) had the name P3 before, and L016 uses (P3) for
  another fact; the renamings and the lines for the cells in `cases.txt`; the examples for rows 21, 82, 93, 59, 97 and
  83; the table of all fans.
- **Faults of the programs, found while they were written.** The second program that goes through `cases.txt` first
  looked for the label that Lemma A needs among the old label sets of the row; row 29, where it arises by the swap,
  showed that this was wrong. It now computes all new label sets that can arise. The new wording of the table at the
  head of L013 made one damage test in `src/test_fans.py` fail, because it looked for the old words; the test and the
  number of changes given in L013 were adapted.
