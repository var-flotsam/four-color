# L022 — More families with a hub and a row of fives, for every size

**Status:** draft. Theorems 1 to 6 are hand proofs in words for every size. Theorems 12 to 19 are proofs by long tables
that are the same for every size: a search program found them, programs check them, and **no person has followed any of
them.** Theorems 7 to 11 and 20 had tables here too; the later draft [L024](draft-L024-hub-takes-the-label.md) has shorter
ones, which have taken their place. Not adopted; not formalized. Nothing here is counted as coverage: that is decided in
`lemmas/`.

*Reading.* Two readers besides the writer, one after the other. The first went through an earlier form of this text,
with all tables of section 10, and tested every table with programs of their own that read the printed text, on rings up
to 19. No table and no theorem was refuted; the drawings of two reducers, one of them that of Theorem 20, were wrong and
are mended. The second read the present form and refuted no statement, no table and no count either. By hand, for every
m, he read sections 1 to 4 with Lemma N, the proof of Theorem 1, and all 26 lemmas of Theorems 1 to 6: arcs, forbidden
arcs, the lists behind "with", the sentences "it keeps … apart from …" and the sets of labels. The long lists of fronts,
part of the colourings and part of the rows of paths he left to programs of his own, which passed all 23 files. He asked
for seven corrections, the heaviest of them on the credit; they are in the record at the end. **Read by nobody but the
writer:** these last corrections, but for the proof of (P2) and the paragraph on n + 3 labels in section 4,
which a third reader has read (one sentence of that paragraph was mended afterwards, see the end of the record); and the
changes made when L024 took over six tables. ("All 23 files" are those of that time; 17 of them are left.)

A *hub* is a vertex h of any degree N. Round it stand an *end piece*, which is fixed, and a *row* of 2m vertices of
degree 5 (*fives*), which gets longer with N. In the draft [L019](draft-L019-rows-of-fives.md) the row lies between the
end piece and a ring vertex. Here it may also lie between two vertices of the end piece. This gives more families, and
often another hub, or another row at the same hub, gives a much shorter proof for the same configuration.

In the table the degrees of the neighbours of h are given in cyclic order, beginning behind the row and ending before
it; a dot stands for a ring vertex. After the stroke come the degrees of the other vertices of the end piece. The
numbers of the configurations are those of the list of Robertson, Sanders, Seymour and Thomas (RSST).

<!-- BEGIN THEOREMS -->
| Theorem | End piece and hub N: not in a minimal counterexample | Members among the 633 | Lemmas | Kind of proof |
|---|---|---|---|---|
| **1** | 6 6 6 6, N = 4 + 2m, m ≥ 1; 6 5 5 6 6 6 and 6 6 5 5 6 6, N = 6 + 2m; 6 5 5 6 6, N = 5 + 2m | 8, 19 | 0, 0, 0, 1 | **in words**, section 5; wheels, all in the draft L009 as well; reported outside before |
| **2** | 7 6 6 6 / 5 5 5, N = 4 + 2m, m ≥ 1 | 93 | 4 | **in words**, section 6 |
| **3** | 6 7 6 6 / 5 5 5, N = 4 + 2m, m ≥ 1 | 92 | 4 | **in words**, section 6 |
| **4** | 6 5 5 7 6 / 6 6, N = 5 + 2m | 77 | 5 | **in words**, section 6 |
| **5** | 6 5 5 7 6 / 5, N = 5 + 2m | 38 | 6 | **in words**, section 6 |
| **6** | 6 6 5 6 6, N = 5 + 2m | 12 | 6 | **in words**, section 6; a wheel; reported outside before |
| 7 | 6 5 6 · · · / 5 6, N = 6 + 2m | 12, 363 | – | **replaced** by Theorem 8 of [L024](draft-L024-hub-takes-the-label.md), 30 lemmas, for m ≥ 1; m = 0 is configuration 12, Theorem 6 |
| 8 | 7 7 6 6 / 5 6, N = 4 + 2m, m ≥ 1 | 220 | – | **replaced** by Theorem 11 of [L024](draft-L024-hub-takes-the-label.md), 57 lemmas |
| 9 | 5 7 · · · / 5 6 5, N = 5 + 2m | 27, 130 | – | **replaced** by Theorem 12 of [L024](draft-L024-hub-takes-the-label.md), 57 lemmas, for m ≥ 1; m = 0 is configuration 27, Theorem 5 of L019 |
| 10 | 6 6 8 7 / 5 5, N = 4 + 2m, m ≥ 1 | 492 | – | **replaced** by Theorem 13 of [L024](draft-L024-hub-takes-the-label.md), 71 lemmas |
| 11 | 5 6 7 6 6 / 5 6, N = 5 + 2m | 78 | – | **replaced** by Theorem 16 of [L024](draft-L024-hub-takes-the-label.md), 78 lemmas |
| 12 | 5 8 · · · / 5 5 5 5 5, N = 5 + 2m | 326, 409 | 107 | table, section 7 |
| 13 | 6 5 5 · · / 7 7 5, N = 5 + 2m | 117 | 127 | table, section 7 |
| 14 | 6 5 · · 6 6 / 5, N = 6 + 2m | 13, 366 | 128 | table, section 7 |
| 15 | 6 5 · · 6 6 / 5 6, N = 6 + 2m | 17, 385 | 138 | table, section 7 |
| 16 | 6 8 7 5 5 / 5 5, N = 5 + 2m | 424 | 139 | table, section 7 |
| 17 | 5 5 8 · · / 5 5 5 6 5, N = 5 + 2m | 333 | 144 | table, section 7 |
| 18 | 6 6 6 · 5 6 / 5, N = 6 + 2m | 18, 386 | 145 | table, section 7 |
| 19 | 6 7 8 5 5 / 5 5, N = 5 + 2m | 425 | 154 | table, section 7 |
| 20 | 5 8 · · · / 5 5 6 5 6, N = 5 + 2m | 344, 491 | – | **replaced** by Theorem 17 of [L024](draft-L024-hub-takes-the-label.md), 147 lemmas, for m ≥ 1; m = 0 is configuration 344, Theorem 1 of L019 |
<!-- END THEOREMS -->

Each theorem holds **for every m ≥ 0**, or m ≥ 1 where this is said. The exact end pieces are in the tables of sections
5 and 6 and in the files. (Of 363, 130 and 491 the shorter tables begin at m = 1; the one size that is missing there has the
proof named in the row.) In Theorems 9, 11, 12, 16, 17, 19 and 20 fives at an end of the end piece stand next to the
row; if it is one five, the number of fives in a line is odd, and the theorem is about that parity.

**What is worth a reader's time.** Theorems 1 to 6, with sections 1 to 4. All their members had a proof already,
adopted, in words, or by a short list; what is new is one short proof *for every size*. **The honest finding on the
search is that short tables came out only for members that have a short proof already** (section 10). The long tables
here are the only proofs in this project, beyond long lists for a program, for 385, 386 and 409, and those of L024 for 220,
366 and 492; for the other members there was only a list above 60. They are recorded so that they are not lost, not as something to be read.

**What it rests on.** Theorems 1 and 4 to 6 rest on the draft [L021](draft-L021-one-foundation.md) only (Lemmas 1, 3, 4
and 5, with (S1) and what is said there on patterns), and through it on one statement of RSST, their (2.1), there called
(∗). Theorems 2, 3 and 12 to 19 use besides its continuation [L021b](draft-L021b-foundation-for-lists.md): Lemma 8 for
Theorems 2 and 3, Lemma 7 for the long tables. Everything else is proved here. In an earlier form the text rested on
L004 and on the drafts L010, L012 and L013; none of them is needed now. Of L019 the ideas of the Row Lemma and of lines
are taken over, but no statement: they are proved here again, for a row with two ends.

**Counting.** The reference counts of this project are the two columns "List" and "Word by word" of the draft
[L012](draft-L012-added-edges.md). Both count the entries of a list for one configuration. Each theorem here is one
proof for a whole family and has **no list, so it has no value in either column**, also not for its members among the
633. For orientation only, and not to be compared with those columns or with the limit of about 60:

<!-- BEGIN COUNTS WORDS -->
| Theorem | File | s | Hub N | Members among the 633 | Lemmas | Lines | New fronts | Fronts allowed |
|---|---|---|---|---|---|---|---|---|
| 1 | `wheel-6666.txt` | 8 | 6, 8, … | 19 (m = 1) | 0 | 0 | 0 | 14 |
| 1 | `wheel-655666.txt` | 10 | 6, 8, … | 19 (m = 0) | 0 | 0 | 0 | 41 |
| 1 | `wheel-665566.txt` | 10 | 6, 8, … | 19 (m = 0) | 0 | 0 | 0 | 41 |
| 1 | `wheel-65566.txt` | 8 | 5, 7, … | 8 (m = 0) | 1 | 2 | 5 | 14 |
| 2 | `rim-7666.txt` | 10 | 6, 8, … | 93 (m = 1) | 4 | 10 | 22 | 54 |
| 3 | `rim-6766.txt` | 10 | 6, 8, … | 92 (m = 1) | 4 | 10 | 20 | 54 |
| 4 | `rim-65576-two-sixes.txt` | 10 | 5, 7, … | 77 (m = 0) | 5 | 12 | 39 | 41 |
| 5 | `rim-65576-five.txt` | 9 | 5, 7, … | 38 (m = 0) | 6 | 12 | 27 | 27 |
| 6 | `rim-66566.txt` | 9 | 5, 7, … | 12 (m = 0) | 6 | 12 | 19 | 27 |
<!-- END COUNTS WORDS -->

("Lines" are the swaps that are named. "New fronts" are the results that a reader has to look at. "Fronts allowed" are
those that the reducer leaves. The same table for Theorems 12 to 19 is in section 7.)

**Prior work.** The public repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence) states
for 17 families with a row of fives that they are reducible for every size from a stated size on, and reports this as
checked by the Lean kernel. Its pages name Jeff Patti, with an AI assistant, as authors. Its proofs were not built or
judged here; the note [outside-families.md](outside-families.md) says more. **Two of the statements here are among the
17:** Theorem 7 is about F12 (12, 48, 363 there) and Theorem 12 about F326 (326, 333, 409 there); both for one parity of
the hub. Members of other families here belong to some of the 17 as well: 8, 38 and 344 to HexTail, 19 to F19, 13 to
F53, 27 to Heptagon and HexFan, 12 to F12 and 333 to F326. So of the members that had no short proof here, **13, 333,
363 and 409 were reported there earlier.** **Two more are there outside the 17, as theorems on wheels**
(`lean/Extras/Wheels`), again for every size and reported as checked by the Lean kernel. `Wheels.reducible_pair`, on
rims of sixes and pairs of fives in any order with at least one pair, contains **Theorem 1 (a) to (d)**.
`Wheels.reducible_one`, on the same with one more five, so that just one run of fives is odd, contains **Theorem 6**.
For the first that repository names Franklin (1922): he proved the case of one pair for an even hub, and said that the
odd case could easily be shown. For the second it names Winn (1938) for an even hub and calls the odd hub, which is the
one of Theorem 6, its own as far as its authors know. These papers were not opened here. It also describes **the idea of
the proof of Theorem 1**: the hub gets the colour of the merged ring vertices, every vertex of the rim has two colours
left, a circuit can be coloured from such lists unless it is odd and all lists are equal, and one Kempe step settles
that case. No novelty is claimed for Theorems 1 and 6 or for this idea. The remaining statements, Theorems 2 to 5, 8 to
11 and 13 to 20, are neither among the 17 nor wheels; other pages of that repository were not searched for them. The
reducers and tables here were found here; those for F12, F326 and the wheels were not compared with the ones there. The
wheels of Theorem 1 are also in the draft [L009](draft-L009-wheels.md). Merges with Kempe chains are classical
(Birkhoff; RSST).

## 1. The configurations and the words

**The row with two ends.** Let m ≥ 0. The ring is the circuit 1, 2, …, r with r = s + 2m, where s is fixed for the
family. The ring vertices 1, …, s are the *front*. The row consists of the fives f₁, f₂, …, f₂ₘ; the five fᵢ is joined
to h, to the ring vertices s + i − 1 and s + i, and to its neighbours in the row.

- **U** is the neighbour of h *before* the row. It is joined to s and to f₁.
- **V** is the neighbour of h *behind* the row. It is joined to f₂ₘ and to r.

At least one of them is a vertex of the end piece. The other may be a ring vertex: then U = s − 1 or V = 1. **If m = 0
there is no row, r = s, and U and V are joined to each other:** in the lists of neighbours "f₁" then means V and "f₂ₘ"
means U. K is the set of h, the end piece and the row.

```
                    h  (joined to U, to the row, to V, and to the rest of the end piece)

        ... U ------ f₁ ------ f₂ ------ f₃ ----- ... ----- f₂ₘ ------ V ...
             \      /  \      /  \      /  \               /  \       /
              \    /    \    /    \    /    \             /    \     /
                s ------ s+1 ----- s+2 ----- s+3 -- ... --      r ---- 1 or a neighbour in the end piece
                a       label       a       label               a
```

**They are configurations in the sense of L021,** that is, they have the properties (K1) to (K5) there, for every m. For
m₀ to m₀ + 3, where m₀ is the smallest m of the theorem, a program checks this. A longer row changes nothing: two more
fives have the same lists as the others; the regions at them are triangles; h only gets a larger degree; and at a vertex
of the end piece the ring neighbours stay where they are. In some families a vertex of the end piece has ring neighbours
in two places (v in Theorem 2, x in Theorem 3). There each place has one ring vertex only, as (K4) asks.

From now on one of our configurations appears in a minimal counterexample T, and we look for a contradiction. As in
L021, ℓ(i) is the image of the ring vertex i in T; two ring vertices may have the same image. **S** is the set of words
(colourings of the ring) that come from the 4-colourings of T without K, and

> **(S1)** no word of S extends to K.

**Fronts and labels.** In all words below the positions s, s + 2, …, r have the colour **a**. The colours of s + 1, s +
3, …, r − 1 are the **labels**. They are b, c or d, and there are m of them. "`bcabababa`, labels b, c" means: this
front, then label, a, label, a, …, and only b and c occur as labels; not both need occur, and there may be none. {b},
{bc}, ∅ are *sets of labels*: only b occurs; b and c both occur; there is no label. "m ≥ 1" and "at least one c" are
added where they are needed.

## 2. The Row Lemma with two ends

For a colour e of the hub let **P(e)** be the set of pairs (x, p) such that the hub in colour e, the end piece and the
ring positions named in their lists can be coloured properly with x at U and p at V. Here the row is left out, and U and
V count as *not* joined to each other. P(e) depends on the front only. It is empty if a ring neighbour of h in the front
has the colour e.

**Row Lemma.** Let w be a word with a at s, s + 2, …, r. It extends in each of these cases:

- **E**: P(a) contains a pair (x, p) with x ≠ p.
- **E\***: P(a) contains a pair (p, p), and p is among the labels.
- **H, hub e**: every label is e (or there is no label), e ≠ a, and P(e) contains a pair (x, p) with x ≠ p.

**R (a swapped beginning).** Let the positions s, s + 2, … have the colour e ≠ a up to the first label L that is neither
a nor e, let the labels before L be a, and let the word go on after L as before: a, label, a, …, a. It extends if P(a),
for the front with e at s, contains a pair (L, p) with p ≠ e.

**R′ (a swapped end).** Let the positions r, r − 2, … have the colour e ≠ a back to the last label L that is neither a
nor e, let the labels behind L be a, and let the word be as before up to L. It extends if P(a), for the front with e at
r, contains a pair (x, L) with x ≠ e.

*Proof.* E and E\*. The hub is a. If m = 0, U and V only have to differ: case E. (E\* needs a label.) Let m ≥ 1. The
fives f₁ and f₂ both see a and the first label, f₃ and f₄ both see a and the second label, and so on. Besides, f₂ₘ sees
p. Call the colour of U, f₂, f₄, … the *state*. It is never a. If the state σ is not the label, the couple can take the
third colour of b, c, d and then σ again: the state stays. If σ is the label, the couple can take the two colours other
than a and σ in either order: *two states are possible*. Two possible states stay two: if the label is neither of them,
both stay; if it is one of them, that one leads to the two colours other than a and the label. At the end f₂ₘ has to
avoid p. In case E the state x ≠ p is kept, or there are two states, and one of them is not p. In case E\* the state p
is kept until the first label p, and from there on there are two states.

H. The hub is e. Every five of the row sees only e and a, on the ring and at h, so the fives can alternate in the two
other colours, beginning with the one that is not x. (x is one of these two: U sees s, which is a, and h.) Then f₂ₘ has
the colour x ≠ p. If m = 0, x ≠ p is all that is needed.

R. The hub is a, and U has the colour L. Up to L the fives see only a and e, so they alternate in the two other colours,
one of which is L. The number of fives before the couple at L is even, so the last of them (or U) has the colour L. The
first five of the couple at L sees a, e, L and takes the fourth colour. The second sees L, that colour and a, and takes
e. So the state behind this couple is e ≠ p, and it goes on as in case E.

R′ is R seen in a mirror, which exchanges U with V and the two ends of the row. ∎

For a row that ends at the ring vertex V = 1 the cases E, E\*, H and R are the Row Lemma of L019. R′ is new, and it is
why the arc of r may be swapped here (section 4).

**How results are written.** "`babcbacada` E cbdbcda" means: the new word has this front, case E holds, and c, b, d, b,
c, d, a are colours of the end piece, in the order of the table of its neighbours. The reader checks that they are
proper with hub a (or the hub that is named), and besides (if U or V is a ring vertex, its colour stands in the front):

- for E: U and V have different colours;
- for E\*: U and V have the same colour, and it is among the labels of the new word;
- for H: U and V have different colours, and every label of the new word is the colour of the hub (or there is no
  label);
- for R: U has the colour L of the *first* label of the other type, and V not the new letter at s;
- for R′: V has the colour L of the *last* label of the other type, and U not the new letter at r. The new letter at r
  is not in the front; it is the colour that the swap puts in place of a.

"Lemma 5 for ∅, {d}": the new word belongs to Lemma 5 of the same theorem if it has these sets of labels. "(b ↔ c)"
means: after this renaming; the sets named are those before it. A result that begins with **W** (for "whole") comes from
a swap of the whole of s, …, r, when this is one arc. To have a there again, the two colours are then exchanged in the
whole word, and the front printed is the one after that.

## 3. The reducer

**What is needed.** Every reducer here gives one colour to the ring vertices of some sets, the *blocks*. One block
contains s, s + 2, …, r, and its colour is called a. Some reducers also give different colours at the two ends of an
*added edge*. We need that S contains a word like this.

- **Theorems 1, 4, 5, 6** have no added edges. Lemma 4 of L021 gives the word: contract, for every block, a connected
  set J of vertices of K that sees every vertex of the block. The tables [SETS] name J.
- **Theorems 2 and 3** have one added edge. Lemma 8 of L021b does this with one more set J for one ring vertex, and with
  an edge of T that is left over.
- **Theorems 12 to 19** use Lemma 7 of L021b, which draws the blocks and added edges anew into the place of K and needs
  no sets J.
- **Lemma N** below is for reducers that also have a new vertex. No theorem with a table here has one now;
  three in L024 do, its Theorems 6, 7 and 10.

Both ways need the same facts on images: (i) ℓ(x) and ℓ(y) are *not adjacent* for x, y in one block (C4); (ii) they are
*different* for x, y in different blocks (C1 or C3); (iv) for an added edge x–y they are different for all vertices of
the block of x and all of the block of y, and if neither end is merged, then for every block one of x, y differs from
all its vertices. Here C1 says that ring vertices with a common neighbour in K, and neighbours on the ring, have
different images. C3 and C4 are Lemma 3 of L021: take a path through K between the two ring vertices and count, on each
side of it, vertices of K and at most two ring vertices. For "different" a path of 3 or 4 edges needs one on each side,
a path of 5 edges two; a ring vertex counts if it has a common neighbour in K with an end of the path. For "not
adjacent" a path of 2 or 3 edges needs one on each side, a path of 4 edges two; a ring vertex counts if its image
differs from those of *both* ends. Two ring vertices on one side need a common neighbour in K.

**Lemma P (the pairs).** *In every family here, and for every m of the theorem, (i), (ii) and (iv) hold.*

*Proof.* *Two vertices of the row,* s + 2i and s + 2j with i < j. If j = i + 1: the path s + 2i, f₂ᵢ₊₁, f₂ᵢ₊₂, s + 2j;
on its sides lie s + 2i + 1, which has a common neighbour with both ends, and h. If j ≥ i + 2: the path s + 2i, f₂ᵢ₊₁,
h, f₂ⱼ, s + 2j; on one side lie f₂ᵢ₊₂ and f₂ᵢ₊₃, on the other two vertices of the end piece.

*All other pairs* are in the table [PATHS] of the family, but for those that C1 settles. A row with s + 2j holds for
every j from 1 to m; where the case j = m or the case m = 0 needs another path, there are two rows. The rows name
vertices of the end piece, the first and the last five, and the fives next to f₂ⱼ, and never the size. That a path is a
path, and on which side a vertex lies, does not change if fives are put into the row elsewhere. A program checks every
row for m₀ to m₀ + 3 with all j, and among these are all positions of j against the two ends of the row. ∎

**Lemma N (a new vertex).** *Let a merge and added edges be given as in Lemma 7 of L021b, and besides k ring vertices
z₁, …, z_k such that no chord between two of them crosses a chord of a block or an added edge, that no block contains
three of them, and that two of them in one block are neighbours on the polygon of this block. Let the number of added
edges plus k be at most r. Then S contains a word as in Lemma 7 in which z₁, …, z_k do not show all four colours.*

*Proof.* (By hand; one reader besides the writer has read it. The draft L013 has a statement of this kind in its section
5, on another foundation.) Follow the proof of Lemma 7. In step 2 the blocks and added edges cut the disc into regions.
By the assumption none of them separates two of the zᵢ, so all lie on the border of one region. Put a new vertex w there
and join it to the points zᵢ. Contract as before; w is contracted with nothing. If two edges at w then go to one vertex,
keep one of them. No edge at w is a loop, since w is a vertex of its own, and for the other edges nothing changes. T has
lost all vertices of K, and these are at least two; only w is new. It has lost at least r + 1 edges and gained at most
r. So the graph is planar, has no loop, fewer vertices and fewer edges than T, and has a 4-colouring. It gives the word
of Lemma 7, and w has a colour that no zᵢ has. ∎

## 4. Lines, and why some line always applies

Splits, arcs, patterns and blocks of a pattern are those of section 4 of L021. A *split* divides the colours into two
pairs. An *arc* is a longest stretch of ring positions with colours of one pair, its *type*; the types alternate. A
*pattern* joins arcs of one type into blocks, so that

- **(P2)** if A, A′ are in one block and B, B′ in another, then around the ring A and A′ do not separate B from B′.

*Proof of (P2).* In L021 a pattern is a set of chords that join change edges and do not cross, and two arcs are in one
block if no chord separates them. So some chord separates A from B. It separates neither A from A′ nor B from B′. So A
and A′ lie on one side of it, and B and B′ on the other. ∎

*From here on a chord joins two arcs of one block,* as in L019: "a chord goes from A to A′" says that A and A′ are in
one block. (The chords of L021, between change edges, do not occur again in this text; those of section 3 join ring vertices in the drawing of the reducer.) So (P2) says that the chords of two
different blocks do not cross.

By Lemma 5 of L021 there is, for a word of S and a split, a pattern such that every swap of blocks gives a word of S
again.

**The arcs of our words.** The pair with a is the *row type*. The arc of s has it, and the arc of r has it. In the lists
of arcs the arc of r is written first, as "r", or "r12" if it goes on over the positions 1 and 2. If there is no label
of the other type, then s, …, r is one arc, and "s" and "r" name the same. **The row** means all arcs of the row type
strictly between those of s and r. (*In L019 the arc of r belonged to the row and was never swapped. Here it is an arc
like others.*) The labels of the other type are arcs by themselves.

**A line** says: *if the block of the arc X meets none of the arcs Y, Z, …, swap it.* If X has the row type, the row is
always among the arcs that must not be met. The block may contain other arcs; all possible sets of them are listed
("with 7": the block contains the arc of 7 as well). If X is of the other type, the block may also contain labels; they
are then exchanged too, and the results listed hold for every set of labels that can come out. So a line, *when it
applies*, gives a word that is not in S. As the word itself was in S, this contradicts the choice of the pattern.

**Crossing test.** Suppose that no line of a lemma applies. Then for every line there is a chord from an arc X of the
line to an arc that it must not meet. By (P2) no two of these chords cross if their types differ. **A lemma is proved
if, whichever forbidden arcs are taken, two chords of different type cross.** For this the arcs stand in a circle in the
order r, the front, s, and then in turn a label of the other type and an arc of the row.

*How many labels of the other type?* The numbers 0 and 1 are tested by themselves (0 only if the lemma allows it; then
s, …, r is one arc). For the others n + 3 is enough if the lemma has n lines. Let there be M such labels L₁, …, L_M, and
choose for every line one of its chords so that no two of different type cross. The arc X of a line is never a label of
the other type nor an arc of the row; so each chord has at most one end among the labels L_j and the arcs of the row.
*From M to M + 1, if M ≥ 2:* put a new label and a new arc of the row behind the first arc of the row. L₁ stays the
first label and L_M the last, all chords are still allowed, and no new crossing arises. *From M to M − 1, if M ≥ n + 3:*
among the M − 2 ≥ n + 1 pairs of L_j and the arc behind it, 2 ≤ j ≤ M − 1, there is one at which no chord ends; leave it
out. So if there is a choice without a crossing for some M ≥ 2, there is one for n + 3. In the proofs in words the test
is the sentence "It keeps 3 apart from 1": the chord named before separates 3 from 1, so 3 and 1 are not in one block.

*Example.* Theorem 5, Lemma 1: `bacbacaca`, split ad ∣ bc. If the block of 5 meets r, 7, 9 or the row, then the arc of 6
lies on one side of this chord and the arc 34 on the other; so the block of 6 does not meet 34 and can be swapped.

**The order of the lemmas.** A result "Lemma n" always points to a lemma with a smaller number. So the lemmas are proved
one after the other. In each the claim is that no word with the named front and the named labels is in S.

**The plan of every theorem.** Suppose a member appears in T. By section 3, S contains a word with the front in the list
of *fronts* and with a at s, s + 2, …, r. The list has all fronts that the reducer allows, with the other colours named
b, c, d in the order of their first use. By this list the word extends, against (S1), or it belongs to a lemma, against
the lemmas. ∎

## 5. Theorem 1: four families of wheels

A *wheel* is a hub with all its neighbours, the *rim*, and nothing behind them.

**Theorem 1.** *The wheels with these rims, written behind the row and round to it again, do not appear in a minimal
counterexample, for any m:*

- *(a) 6 6 6 6 and 2m fives, m ≥ 1;*
- *(b) 6 5 5 6 6 6 and 2m fives, m ≥ 0;*
- *(c) 6 6 5 5 6 6 and 2m fives, m ≥ 0;*
- *(d) 6 5 5 6 6 and 2m fives, m ≥ 0.*

Configuration 19 is (a) with m = 1 and (b) and (c) with m = 0; configuration 8 is (d) with m = 0.

**These are special cases of L009,** which treats all wheels whose rim consists of sixes and pairs of fives. They stand
here because the merge alone settles (a), (b) and (c), because the proof is half a page, and because it rests on L021
only. The end piece of (a), with h left out; h is joined to the whole first line:

<!-- BEGIN FIGURE 6666 -->
```
  f₂ₘ-----v-------x-------y-------u-------f₁
   \     /|\     /|\     /|\     /|\     /
    \   / | \   / | \   / | \   / | \   /
     \ /  |  \ /  |  \ /  |  \ /  |  \ /
      r---1---2---3---4---5---6---7---8
```
<!-- END FIGURE 6666 -->

*Proof.* **The merge.** The reducer gives one colour, a, to all even ring positions 2, 4, …, r (s is 8 or 10). There is
only one block, so (ii) asks for nothing, and (i) is Lemma P with the tables in the files. For J take h, all f₂ⱼ and all
vertices of the end piece: a connected set that sees every ring vertex. By Lemma 4 of L021, S contains a word with a at
all even positions.

**What the rim sees.** Every vertex of the rim is joined to exactly one *odd* ring position. The table of the end piece
shows it for sixes (three ring neighbours that follow each other, the outer ones even) and fives there (two that follow
each other); a five of the row is joined to s + i − 1 and s + i, one of which is even. Give the hub the colour a. Then
every rim vertex v has a list of exactly two colours: b, c, d without the colour of its odd position.

**A circuit with lists of two colours** can be coloured from its lists if its length is even, or if two of its lists
differ. *Proof.* If all lists are equal, alternate. Otherwise two neighbours v₁ and v_n on the circuit have different
lists. Give v₁ a colour that is not in the list of v_n, then colour v₂, v₃, …, v_n in turn, each different from the one
before. At v_n the colour of v₁ does no harm. ∎

In (a), (b) and (c) the rim has 4 + 2m or 6 + 2m vertices, so *every* word with a at the even positions extends, against
(S1). In (d) the rim has 5 + 2m vertices. A word is left only if all lists are equal, that is, if all odd positions have
one colour; call it b. This is the word `babababa` with labels b, and the lemma excludes it. The colours are listed in
the order v x y z u.

<!-- BEGIN LEMMAS 65566 -->
**Lemma 1.** `babababa`, labels b. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8. If the block of
2 meets neither r, 4, 6, 8 nor the row, swap it: `bcbababa` H, hub b, dacdc. Otherwise a chord goes from 2 to r, 4, 6,
8 or the row. It keeps 3 apart from 1. Swap the block of 3: `badababa` E dbcdc; with 5 `badadaba` E cbcbd; with 7
`badabada` E cbcdb; with 5, 7 `badadada` E dbcbc. ∎
<!-- END LEMMAS 65566 -->

(U = u and V = v. H, hub b: a rim that sees a at the ring, and in one place c.) This proves the theorem. ∎

The end pieces as they stand in the files:

<!-- BEGIN ENDS 1 -->
*(a)* `wheel-6666.txt`

| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, 3, 4, y |
| y | h, x, 4, 5, 6, u |
| u | h, y, 6, 7, 8, f₁ |
| h | v, x, y, u, f₁, …, f₂ₘ |

*(b)* `wheel-655666.txt`

| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, 3, y |
| y | h, x, 3, 4, z |
| z | h, y, 4, 5, 6, w |
| w | h, z, 6, 7, 8, u |
| u | h, w, 8, 9, 10, f₁ |
| h | v, x, y, z, w, u, f₁, …, f₂ₘ |

*(c)* `wheel-665566.txt`

| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, 3, 4, y |
| y | h, x, 4, 5, z |
| z | h, y, 5, 6, w |
| w | h, z, 6, 7, 8, u |
| u | h, w, 8, 9, 10, f₁ |
| h | v, x, y, z, w, u, f₁, …, f₂ₘ |

*(d)* `wheel-65566.txt`

| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, 3, y |
| y | h, x, 3, 4, z |
| z | h, y, 4, 5, 6, u |
| u | h, z, 6, 7, 8, f₁ |
| h | v, x, y, z, u, f₁, …, f₂ₘ |
<!-- END ENDS 1 -->

## 6. Theorems 2 to 6

In all five U = u and V = v are vertices of the end piece. The figures show the end piece with the first and the last
five of the row; **h is left out: it is joined to every vertex of the first line.** A vertex drawn long, like
`====z====`, is one vertex. The edges between the ring vertices r and 1 and so on are the ring; behind s it goes on
along the row.

### Theorem 2

**Theorem 2.** *Let m ≥ 1. The configuration with a hub of degree 4 + 2m, round which stand a vertex v of degree 7,
three sixes x, y, u and 2m fives, with three fives z, w, t behind v, does not appear in a minimal counterexample.* Here
s = 10. For m = 1 it is configuration 93.

<!-- BEGIN FIGURE 93 -->
```
  f₂ₘ-----====v====-------x-------y-------u-------f₁
   \     /|       |\     /|\     /|\     /|\     /
    \   / |       | \   / | \   / | \   / | \   /
     \ /  |       |  \ /  |  \ /  |  \ /  |  \ /
      r---z-------w---4---5---6---7---8---9---10
      |  / \     / \  |
      | /   \   /   \ |
      |/     \ /     \|
      1-------t-------3
       \      |      /
        \     |     /
         \    |    /
          ====2====
```
<!-- END FIGURE 93 -->

<!-- BEGIN END 93 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, z, w, 4, x |
| x | h, v, 4, 5, 6, y |
| y | h, x, 6, 7, 8, u |
| u | h, y, 8, 9, 10, f₁ |
| z | v, r, 1, t, w |
| w | v, z, t, 3, 4 |
| t | z, 1, 2, 3, w |
| h | v, x, y, u, f₁, …, f₂ₘ |
<!-- END END 93 -->

**The reducer.** For the added edge 1–3: the set of {1} is {t}, and the edge from t to 3 is left over.

<!-- BEGIN REDUCER 93 -->
| the reducer gives | at |
|---|---|
| one colour | {4, 6, 8, 10, 12, …, r} |
| different ends | 1–3 |
| new vertex joined to | – |
<!-- END REDUCER 93 -->

<!-- BEGIN SETS 93 -->
| block | set J |
|---|---|
| {4, 6, 8, 10, 12, …, r} | x, u, h, f₂ⱼ |
| {1} | t |
<!-- END SETS 93 -->

**The pairs** (section 3), but for those with a common neighbour in K and neighbours on the ring:

<!-- BEGIN PATHS 93 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1, 10 | different | z, v, h, f₁ | x, y | f₂ₘ, r |
| 1, 4 | different | z, v | w | x |
| 1, 6 | different | z, v, x | w | y |
| 1, 8 | different | z, v, x, y | w, t | u, h |
| 5, 8 | different | x, y | 6 | v |
| 7, 10 | different | y, u | 8 | v |
| 1, s + 2j (j < m) | different | z, v, h, f₂ⱼ | x, y | f₂ⱼ₊₁, f₂ₘ |
| 4, 10 | not adjacent | v, h, u | x, y | z, w |
| 4, 6 | not adjacent | x | 5 | v |
| 4, 8 | not adjacent | x, y | 5 | v |
| 6, 10 | not adjacent | y, u | 7 | v |
| 6, 8 | not adjacent | y | 7 | v |
| 8, 10 | not adjacent | u | 9 | v |
| 4, s + 2j | not adjacent | v, h, f₂ⱼ | x, y | z, w |
| 6, s + 2j | not adjacent | x, h, f₂ⱼ | y, u | v, z |
| 8, s + 2j | not adjacent | y, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, x |
<!-- END PATHS 93 -->

**The fronts.** Colours are listed in the order v x y u z w t.

<!-- BEGIN FRONTS 93 -->
52 fronts always extend: `bacabababa` E dcdccbd, `bacababaca` E dcdbcbd, `bacababada` E dcdbcbd,
`bacabacaba` E dcbccbd, `bacabacaca` E dcdbcbd, `bacabacada` E dcbccbd, `bacabadaba` E dcbccbd,
`bacabadada` E dcbccbd, `bacacababa` E dbdccbd, `bacacabaca` E dbcbcbd, `bacacabada` E dbcbcbd,
`bacacacaba` E dbdccbd, `bacacacaca` E dbdbcbd, `bacacacada` E dbdbcbd, `bacacadaca` E dbcbcbd,
`bacacadada` E dbcbcbd, `bacadababa` E dbdccbd, `bacadabaca` E dbcbcbd, `bacadabada` E dbcbcbd,
`bacadacaba` E dbdccbd, `bacadacaca` E dbdbcbd, `bacadacada` E dbdbcbd, `bacadadaba` E dcbccbd,
`bacadadaca` E dbcbcbd, `bacadadada` E dbcbcbd, `bcdabababa` E bcdcdca, `bcdababaca` E bdcddca,
`bcdababada` E bcdcdca, `bcdabacaba` E bcbcdca, `bcdabacaca` E bcbddca, `bcdabacada` E bcbcdca,
`bcdabadaba` E bcbcdca, `bcdabadaca` E bcbddca, `bcdabadada` E bcbcdca, `bcdacababa` E bdcddca,
`bcdacabaca` E bdcddca, `bcdacabada` E cbcbdba, `bcdacacaba` E bdbcdca, `bcdacacaca` E bdbddca,
`bcdacacada` E bdbcdca, `bcdacadaba` E bdbcdca, `bcdacadaca` E bdbddca, `bcdacadada` E bdbcdca,
`bcdadababa` E bcdcdca, `bcdadabaca` E cbcbdba, `bcdadabada` E bcdcdca, `bcdadacaba` E bcbcdca,
`bcdadacaca` E bcbddca, `bcdadacada` E bcbcdca, `bcdadadaba` E bcbcdca, `bcdadadaca` E bcbddca,
`bcdadadada` E bcbcdca.

The other 2 fronts, by the set of labels:

- `bacabadaca`: Lemma 2 for {b}, {c}, {bc}; E* dcbdcbd for {d}, {bd}, {cd}, {bcd}
- `bacacadaba`: Lemma 4 for {b}, {c}, {bc}; E* dbcdcbd for {d}, {bd}, {cd}, {bcd}
<!-- END FRONTS 93 -->

**The lemmas.**

<!-- BEGIN LEMMAS 93 -->
**Lemma 1.** `bababacada`, labels b, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8.9.10.
If the block of 2 meets neither 4, 8.9.10 nor the row, swap it: `bdbabacada` E bcbccda; with r `bdbabacada` R′
bcbcadc; with 6 `bdbabdcada` E bcbccda; with r, 6 `bdbabdcada` R′ bcbcadc. Otherwise a chord goes from 2 to 4, 8.9.10
or the row. It keeps 3 apart from 1. Swap the block of 3: `bacabacada` E dcbccbd; with 5 `bacacacada` E dbdbcbd; with
7 `bacababada` E dcdbcbd; with 5, 7 `bacacabada` E dbcbcbd. ∎

**Lemma 2.** `bacabadaca`, labels b, c, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 678, 9 and 10.
If the block of 2 meets neither r, 4, 678, 10 nor the row, swap it: `bdcabadaca` E bcbdcda. Otherwise, if the block of
4 meets neither r, 2, 678, 10 nor the row, swap it: `bacdbadaca` E bcbdcad. Otherwise, if the block of 3 meets neither
1, 5 nor 9, swap it: `bababadaca` Lemma 1 (c ↔ d). Otherwise chords go from 2 to r, 4, 678, 10 or the row, and from 4
to r, 2, 678, 10 or the row, and from 3 to 1, 5 or 9. They do not cross if their types differ, and so they keep 5
apart from 1, 3 and 9. Swap the block of 5: `bacacadaca` E dbcbcbd. ∎

**Lemma 3.** `bacdcadaba`, labels b, c, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 678, 9 and 10.
If the block of 2 meets neither r, 678, 10 nor the row, swap it: `bdcdcadaba` E cbcddba; with 4 `bdcacadaba` E
bdbccda. Otherwise a chord goes from 2 to r, 678, 10 or the row. It keeps 5 apart from 1. Swap the block of 5:
`bacdbadaba` E bcbccad; with 3 `babdbadaba` E bcbccad; with 9 `bacdbadaca` E bcbdcad; with 3, 9 `babdbadaca` E
bcbdcad. ∎

**Lemma 4.** `bacacadaba`, labels b, c, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 678, 9 and 10.
If the block of 4 meets neither r, 678, 10 nor the row, swap it: `bacdcadaba` Lemma 3; with 2 `bdcdcadaba` E cbcddba.
Otherwise a chord goes from 4 to r, 678, 10 or the row. It keeps 5 apart from 1 and 3. Swap the block of 5:
`bacabadaba` E dcbccbd; with 9 `bacabadaca` Lemma 2. ∎
<!-- END LEMMAS 93 -->

By the plan of section 4 this proves the theorem. ∎

### Theorem 3

**Theorem 3.** *Let m ≥ 1. The configuration with a hub of degree 4 + 2m, round which stand a six v, a vertex x of
degree 7, two sixes y, u and 2m fives, with three fives z, w, t behind x, does not appear in a minimal counterexample.*
Here s = 10. For m = 1 it is configuration 92.

<!-- BEGIN FIGURE 92 -->
```
  f₂ₘ-----v-------====x====-------y-------u-------f₁
   \     /|\     /|       |\     /|\     /|\     /
    \   / | \   / |       | \   / | \   / | \   /
     \ /  |  \ /  |       |  \ /  |  \ /  |  \ /
      r---1---2---z-------w---6---7---8---9---10
              |  / \     / \  |
              | /   \   /   \ |
              |/     \ /     \|
              3-------t-------5
               \      |      /
                \     |     /
                 \    |    /
                  ====4====
```
<!-- END FIGURE 92 -->

<!-- BEGIN END 92 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, z, w, 6, y |
| y | h, x, 6, 7, 8, u |
| u | h, y, 8, 9, 10, f₁ |
| z | x, 2, 3, t, w |
| w | x, z, t, 5, 6 |
| t | z, 3, 4, 5, w |
| h | v, x, y, u, f₁, …, f₂ₘ |
<!-- END END 92 -->

**The reducer.** For the added edge 3–5: the set of {3} is {t}, and the edge from t to 5 is left over.

<!-- BEGIN REDUCER 92 -->
| the reducer gives | at |
|---|---|
| one colour | {2, 6, 8, 10, 12, …, r} |
| different ends | 3–5 |
| new vertex joined to | – |
<!-- END REDUCER 92 -->

<!-- BEGIN SETS 92 -->
| block | set J |
|---|---|
| {2, 6, 8, 10, 12, …, r} | x, u, h, f₂ⱼ |
| {3} | t |
<!-- END SETS 92 -->

**The pairs** (section 3), but for those with a common neighbour in K and neighbours on the ring:

<!-- BEGIN PATHS 92 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1, 10 | different | v, h, f₁ | x | f₂ₘ |
| 3, 10 | different | z, x, y, u | w, t | v, h |
| 3, 6 | different | z, x | w | v |
| 3, 8 | different | z, x, y | w | v |
| 7, 10 | different | y, u | 8 | v |
| 1, s + 2j (j < m) | different | v, h, f₂ⱼ | x | f₂ⱼ₊₁ |
| 3, s + 2j | different | z, x, h, f₂ⱼ | y, u | v, 2 |
| 2, 10 | not adjacent | v, h, f₁ | x, y | 1, f₂ₘ |
| 2, 6 | not adjacent | x | z | v |
| 2, 8 | not adjacent | x, y | z | v |
| 6, 10 | not adjacent | y, u | 7 | v |
| 6, 8 | not adjacent | y | 7 | v |
| 8, 10 | not adjacent | u | 9 | v |
| 2, s + 2j (j < m) | not adjacent | v, h, f₂ⱼ | x, y | 1, f₂ⱼ₊₁ |
| 2, s + 2j (j = m) | not adjacent | v | x | 1 |
| 6, s + 2j | not adjacent | x, h, f₂ⱼ | y, u | v, z |
| 8, s + 2j | not adjacent | y, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, x |
<!-- END PATHS 92 -->

**The fronts.** Colours are listed in the order v x y u z w t.

<!-- BEGIN FRONTS 92 -->
52 fronts always extend: `babacababa` E cdcdcbd, `babacabaca` E cdcbcbd, `babacabada` E cdcbcbd,
`babacacaba` E cdbdcbd, `babacacaca` E cdbdcbd, `babacadaba` E cdbdcbd, `babacadaca` E cdbdcbd,
`babacadada` E cdcbcbd, `babcdababa` E cbcddca, `babcdabaca` E cbcbdca, `babcdabada` E cbcbdca,
`babcdacaba` E cdbdcba, `babcdacaca` E cbdbdca, `babcdacada` E cbdbdca, `babcdadaba` E cbcddca,
`babcdadaca` E cbcbdca, `babcdadada` E cbcbdca, `bacabababa` E cdcdbcd, `bacababaca` E cdcbbcd,
`bacababada` E cdcbbcd, `bacabacaba` E cdbdbcd, `bacabacaca` E cdbdbcd, `bacabadaba` E cdbdbcd,
`bacabadaca` E cdbdbcd, `bacabadada` E cdcbbcd, `bacadababa` E cbcddcb, `bacadabaca` E cbcbdcb,
`bacadabada` E cbcbdcb, `bacadacaba` E dbdcdcb, `bacadacaca` E cbdbdcb, `bacadacada` E cbdbdcb,
`bacadadaba` E cbcddcb, `bacadadaca` E cbcbdcb, `bacadadada` E cbcbdcb, `bacbdababa` E cbcddca,
`bacbdabaca` E cbcbdca, `bacbdabada` E cbcbdca, `bacbdacaba` E cdbdbca, `bacbdacaca` E cbdbdca,
`bacbdacada` E cbdbdca, `bacbdadaba` E cbcddca, `bacbdadaca` E cbcbdca, `bacbdadada` E cbcbdca,
`bacdbababa` E cbcddca, `bacdbabaca` E cbcbdca, `bacdbabada` E cbcbdca, `bacdbacaba` E cdbdbca,
`bacdbacaca` E cbdbdca, `bacdbacada` E cbdbdca, `bacdbadaba` E cbcddca, `bacdbadaca` E cbcbdca,
`bacdbadada` E cbcbdca.

The other 2 fronts, by the set of labels:

- `babacacada`: Lemma 4 for {b}, {d}, {bd}; E* cdbccbd for {c}, {bc}, {cd}, {bcd}
- `bacabacada`: Lemma 2 for {b}, {d}, {bd}; E* cdbcbcd for {c}, {bc}, {cd}, {bcd}
<!-- END FRONTS 92 -->

**The lemmas.**

<!-- BEGIN LEMMAS 92 -->
**Lemma 1.** `bababacada`, labels b, d, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 4, 5, 678, 9 and 10.
If the block of 4 meets neither r, 678, 10 nor the row, swap it: `babcbacada` E cbdbcda; with 2 `bcbcbacada` E
dbdbacd. Otherwise a chord goes from 4 to r, 678, 10 or the row. It keeps 5 apart from 3. Swap the block of 5:
`babadacada` E dcbcdbc; with 1 `dabadacada` E bcbcdbc; with 9 `babadacaba` E dcbcdbc; with 1, 9 `dabadacaba` E
bcbcdbc. ∎

**Lemma 2.** `bacabacada`, labels b, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8.9.10.
If the block of 2 meets neither r, 4, 6, 8.9.10 nor the row, swap it: `bdcabacada` E cbdbacd. Otherwise, if the block
of 4 meets neither r, 2, 6, 8.9.10 nor the row, swap it: `bacdbacada` E cbdbdca. Otherwise, if the block of 1 meets
neither 3, 5 nor 7, swap it: `cacabacada` E bdbcbcd. Otherwise chords go from 2 to r, 4, 6, 8.9.10 or the row, and
from 4 to r, 2, 6, 8.9.10 or the row, and from 1 to 3, 5 or 7. They do not cross if their types differ, and so they
keep 3 apart from 1, 5, 7 and a label of the other type. Swap the block of 3: `bababacada` Lemma 1. ∎

**Lemma 3.** `bcbadadaca`, labels b, c, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8.9.10.
If the block of 4 meets neither r, 6, 8.9.10 nor the row, swap it: `bcbcdadaca` E dbcbdca; with 2 `babcdadaca` E
cbcbdca. Otherwise a chord goes from 4 to r, 6, 8.9.10 or the row. It keeps 5 apart from 1. Swap the block of 5:
`bcbabadaca` E dbcbacd; with 3 `bcdabadaca` E dbcbadc; with 7 `bcbababaca` E dbcbacd; with 3, 7 `bcdababaca` E
dbcbadc. ∎

**Lemma 4.** `babacacada`, labels b, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8.9.10.
If the block of 2 meets neither r, 6, 8.9.10 nor the row, swap it: `bdbacacada` Lemma 3 (c ↔ d); with 4 `bdbdcacada` E
cbdbcda. Otherwise a chord goes from 2 to r, 6, 8.9.10 or the row. It keeps 1 apart from 3 and 5. Swap the block of 1:
`cabacacada` E bdbccbd; with 7 `cabacabada` E* bdcbcbd for {b}, {bc}, {bd}, {bcd}; Lemma 2 (b ↔ c) for {c}, {d}, {cd}.
∎
<!-- END LEMMAS 92 -->

By the plan of section 4 this proves the theorem. ∎

### Theorem 4

**Theorem 4.** *Let m ≥ 0. The configuration with a hub of degree 5 + 2m, round which stand a six v, two fives x, y, a
vertex z of degree 7, a six u and 2m fives, with two sixes w, t behind x, y, z, does not appear in a minimal
counterexample.* Here s = 10. For m = 0 it is configuration 77.

<!-- BEGIN FIGURE 77 -->
```
  f₂ₘ-----v-------x-------y-------====z====-------u-------f₁
   \     /|\     / \     / \     /|       |\     /|\     /
    \   / | \   /   \   /   \   / |       | \   / | \   /
     \ /  |  \ /     \ /     \ /  |       |  \ /  |  \ /
      r---1---2-------w-------t---6-------7---8---9---10
               \     / \     /|  /
                \   /   \   / | /
                 \ /     \ /  |/
                  3-------4---5
```
<!-- END FIGURE 77 -->

<!-- BEGIN END 77 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, w, y |
| y | h, x, w, t, z |
| z | h, y, t, 6, 7, 8, u |
| u | h, z, 8, 9, 10, f₁ |
| w | x, 2, 3, 4, t, y |
| t | y, w, 4, 5, 6, z |
| h | v, x, y, z, u, f₁, …, f₂ₘ |
<!-- END END 77 -->

**The reducer** has three blocks and no added edge.

<!-- BEGIN REDUCER 77 -->
| the reducer gives | at |
|---|---|
| one colour | {1, 7} and {2, 4, 6} and {8, 10, 12, …, r} |
| different ends | – |
| new vertex joined to | – |
<!-- END REDUCER 77 -->

<!-- BEGIN SETS 77 -->
| block | set J |
|---|---|
| {1, 7} | v, x, y, z |
| {2, 4, 6} | w, t |
| {8, 10, 12, …, r} | u, h, f₂ⱼ |
<!-- END SETS 77 -->

**The pairs** (section 3), but for those with a common neighbour in K and neighbours on the ring:

<!-- BEGIN PATHS 77 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1, 10 (m > 0) | different | v, h, f₁ | x | f₂ₘ |
| 1, 4 | different | v, x, w | 2 | y |
| 1, 6 | different | v, h, z | x | u |
| 1, 8 | different | v, h, z | x | u |
| 2, 10 | different | v, h, u | x | 1 |
| 2, 7 | different | v, h, z | x | u |
| 2, 8 | different | v, h, z | x | u |
| 3, 6 | different | w, t | 4 | v |
| 4, 10 | different | t, z, u | 5 | v |
| 4, 7 | different | t, z | 5 | v |
| 4, 8 | different | t, z | 5 | v |
| 6, 10 | different | z, u | 7 | v |
| 7, 10 | different | z, u | 8 | v |
| 1, s + 2j (j < m) | different | v, h, f₂ⱼ | x | f₂ⱼ₊₁ |
| 2, s + 2j | different | v, h, f₂ⱼ | x | 1 |
| 4, s + 2j | different | w, x, h, f₂ⱼ | y, z | v, 2 |
| 6, s + 2j | different | z, h, f₂ⱼ | u | v |
| 7, s + 2j | different | z, h, f₂ⱼ | u | v |
| 1, 7 | not adjacent | v, h, z | x, y | u, 8 |
| 2, 4 | not adjacent | w | 3 | v |
| 2, 6 | not adjacent | w, t | 3 | v |
| 4, 6 | not adjacent | t | 5 | v |
| 8, 10 | not adjacent | u | 9 | v |
| 8, s + 2j | not adjacent | z, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, x |
<!-- END PATHS 77 -->

**The fronts.** Colours are listed in the order v x y z u w t.

<!-- BEGIN FRONTS 77 -->
38 fronts always extend: `bababababa` E cdbcdcd, `babababaca` E cdbcbcd, `babacababa` E cbdcdcb,
`babacabaca` E cbcdbdb, `babacabada` E cbcdbdb, `bacabababa` E dcbdcdc, `bacababaca` E dcbdbdc,
`bacababada` E dcbdbdc, `bacacababa` E dbcdcdb, `bacacabaca` E cbcdbdb, `bacacabada` E cbcdbdb,
`bacadababa` E dbcdcdb, `bacadabaca` E cbcdbdb, `bacadabada` E cbcdbdb, `bcacacbaba` E dbcdcdb,
`bcacacbaca` E dbcdbdb, `bcacacbada` E dbcdbdb, `bcacbcbaba` E dbcdcda, `bcacbcbaca` E dbcdbda,
`bcacbcbada` E dbcdbda, `bcacdcbaba` E dbcdcda, `bcacdcbaca` E dbcdbda, `bcacdcbada` E dbcdbda,
`bcbcacbaba` E dbcdcab, `bcbcacbaca` E dbcdbab, `bcbcacbada` E dbcdbab, `bcbcbcbaba` E dbcdcda,
`bcbcbcbaca` E dbcdbda, `bcbcbcbada` E dbcdbda, `bcbcdcbaba` E dbcdcab, `bcbcdcbaca` E dbcdbab,
`bcbcdcbada` E dbcdbab, `bcdcacbaba` E dbcdcab, `bcdcacbaca` E dbcdbab, `bcdcacbada` E dbcdbab,
`bcdcdcbaba` E dbcdcab, `bcdcdcbaca` E dbcdbab, `bcdcdcbada` E dbcdbab.

The other 3 fronts, by the set of labels:

- `bcdcbcbaba`: H, hub b, dacdcba for ∅, {b}; Lemma 3 for {c}, {d}, {bc}, {bd}, {cd}, {bcd}
- `bcdcbcbaca`: Lemma 4 for every set
- `bcdcbcbada`: H, hub b, dacdcba for ∅, {b}; Lemma 5 for {c}, {d}, {bc}, {bd}, {cd}, {bcd}
<!-- END FRONTS 77 -->

**The lemmas.**

<!-- BEGIN LEMMAS 77 -->
**Lemma 1.** `bacdbdbaba`, labels b, c, at least one c. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 6, 7,
8, 9 and 10. If the blocks of 4 and 6 meet neither r, 2, 8, 10 nor the row, swap them: `bacabababa` E dcbdcdc.
Otherwise a chord goes from 4 or 6 to r, 2, 8, 10 or the row. It keeps 7 apart from 3. Swap the block of 7:
`bacdbdcaba` E cdcbdba; with 1 `cacdbdcaba` E bcdbcba; with 5 `bacdcdcaba` E cdcbdba; with 9 `bacdbdcaca` E cdcbdba;
with 1, 5 `cacdcdcaba` E bcdbcba; with 1, 9 `cacdbdcaca` E bcdbdba; with 5, 9 `bacdcdcaca` E cdcbdba; with 1, 5, 9
`cacdcdcaca` E bcdbdba. ∎

**Lemma 2.** `bcdcbabaca`, labels b, c, d. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8.9.10. If
the blocks of 2 and 4 meet neither r, 6, 8.9.10 nor the row, swap them: `badababaca` E cdbcbcd. Otherwise a chord goes
from 2 or 4 to r, 6, 8.9.10 or the row. It keeps 5 apart from 1. Swap the block of 5: `bcdcdabaca` E dbcdbab; with 3
`bcbcdabaca` E dbcdbab; with 7 `bcdcdadaca` E dbdcbab; with 3, 7 `bcbcdadaca` E dbdcbab. ∎

**Lemma 3.** `bcdcbcbaba`, sets of labels {c}, {d}, {bc}, {bd}, {cd}, {bcd}. *Proof.* Split ac ∣ bd; the arcs are r,
1, 2, 3, 4, 5, 6, 7, 8, 9 and 10. If the block of 2 meets neither r, 4, 6, 8, 10 nor the row, swap it: `badcbcbaba` E*
cdcdcba for {c}, {bc}, {cd}, {bcd}; Lemma 1 (c ↔ d) for {d}, {bd}. Otherwise a chord goes from 2 to r, 4, 6, 8, 10 or
the row. It keeps 3 apart from 1. Swap the block of 3: `bcbcbcbaba` E dbcdcda; with 5 `bcbcdcbaba` E dbcdcab; with 7
`bcbcbcdaba` E dbcbcad; with 9 `bcbcbcbada` E dbcdbda; with 5, 7 `bcbcdcdaba` E dbcbcda; with 5, 9 `bcbcdcbada` E
dbcdbab; with 7, 9 `bcbcbcdada` E dbcbcad; with 5, 7, 9 `bcbcdcdada` E dbcbcda. ∎

**Lemma 4.** `bcdcbcbaca`, labels b, c, d. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8.9.10. If
the block of 2 meets neither r, 4, 6, 8.9.10 nor the row, swap it: `badcbcbaca` E cdcdbba. Otherwise, if the block of
6 meets neither r, 2, 4, 8.9.10 nor the row, swap it: `bcdcbabaca` Lemma 2. Otherwise, if the block of 3 meets neither
1 nor 7, swap it: `bcbcbcbaca` E dbcdbda; with 5 `bcbcdcbaca` E dbcdbab. Otherwise chords go from 2 to r, 4, 6, 8.9.10
or the row, and from 6 to r, 2, 4, 8.9.10 or the row, and from 3 to 1 or 7. They do not cross if their types differ,
and so they keep 5 apart from 1 and 7. Swap the block of 5: `bcdcdcbaca` E dbcdbab; with 3 `bcbcdcbaca` E dbcdbab. ∎

**Lemma 5.** `bcdcbcbada`, sets of labels {c}, {d}, {bc}, {bd}, {cd}, {bcd}. *Proof.* Split ac ∣ bd; the arcs are r,
1, 2, 3, 4, 5, 6, 7, 8, 9 and 10. If the block of 2 meets neither r, 4, 6, 10 nor the row, swap it: `badcbcbada` E
cdcdbba; with 8 `badcbcbcda` E cdcdbba. Otherwise a chord goes from 2 to r, 4, 6, 10 or the row. It keeps 3 apart from
1. Swap the block of 3: `bcbcbcbada` E dbcdbda; with 5 `bcbcdcbada` E dbcdbab; with 7 `bcbcbcdada` E dbcbcad; with 9
`bcbcbcbaba` E dbcdcda; with 5, 7 `bcbcdcdada` E dbcbcda; with 5, 9 `bcbcdcbaba` E dbcdcab; with 7, 9 `bcbcbcdaba` E
dbcbcad; with 5, 7, 9 `bcbcdcdaba` E dbcbcda. ∎
<!-- END LEMMAS 77 -->

By the plan of section 4 this proves the theorem. ∎

### Theorem 5

**Theorem 5.** *Let m ≥ 0. The configuration with a hub of degree 5 + 2m, round which stand a six v, two fives x, y, a
vertex z of degree 7, a six u and 2m fives, with a five w behind y and z, does not appear in a minimal counterexample.*
Here s = 9. For m = 0 it is configuration 38. (As a member of HexTail with an odd hub it is in Theorem 2 of L019; the
table there has 27 lemmas.)

<!-- BEGIN FIGURE 38 -->
```
  f₂ₘ-----v-------x-------y-------====z====-------u-------f₁
   \     /|\     / \     / \     /|       |\     /|\     /
    \   / | \   /   \   /   \   / |       | \   / | \   /
     \ /  |  \ /     \ /     \ /  |       |  \ /  |  \ /
      r---1---2-------3-------w---5-------6---7---8---9
                       \      |  /
                        \     | /
                         \    |/
                          ==4==
```
<!-- END FIGURE 38 -->

<!-- BEGIN END 38 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, 3, y |
| y | h, x, 3, w, z |
| z | h, y, w, 5, 6, 7, u |
| u | h, z, 7, 8, 9, f₁ |
| w | y, 3, 4, 5, z |
| h | v, x, y, z, u, f₁, …, f₂ₘ |
<!-- END END 38 -->

**The reducer** has one block.

<!-- BEGIN REDUCER 38 -->
| the reducer gives | at |
|---|---|
| one colour | {3, 5, 7, 9, 11, …, r} |
| different ends | – |
| new vertex joined to | – |
<!-- END REDUCER 38 -->

<!-- BEGIN SETS 38 -->
| block | set J |
|---|---|
| {3, 5, 7, 9, 11, …, r} | x, z, u, h, f₂ⱼ |
<!-- END SETS 38 -->

**The pairs** (section 3), but for those with a common neighbour in K and neighbours on the ring:

<!-- BEGIN PATHS 38 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 2, 9 | different | v, h, u | x | 1 |
| 6, 9 | different | z, u | 7 | v |
| 2, s + 2j | different | v, h, f₂ⱼ | x | 1 |
| 6, s + 2j | different | z, h, f₂ⱼ | u | v |
| 3, 5 | not adjacent | w | 4 | v |
| 3, 7 | not adjacent | y, z | w | v |
| 3, 9 | not adjacent | x, h, u | y, z | v, 2 |
| 5, 7 | not adjacent | z | 6 | v |
| 5, 9 | not adjacent | z, u | 6 | v |
| 7, 9 | not adjacent | u | 8 | v |
| 3, s + 2j | not adjacent | x, h, f₂ⱼ | y, z | v, 2 |
| 5, s + 2j | not adjacent | z, h, f₂ⱼ | u, 6 | v, x |
| 7, s + 2j | not adjacent | z, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, x |
<!-- END PATHS 38 -->

**The fronts.** Colours are listed in the order v x y z u w.

<!-- BEGIN FRONTS 38 -->
22 fronts always extend: `bcabacaba` E dbcbcd, `bcabacada` E dbcbcd, `bcabadaba` E dbcbcd, `bcabadada` E dbcbcd,
`bcacababa` E dbcdcb, `bcacabaca` E dbcdbb, `bcacabada` E dbcdbb, `bcacacaba` E dbcbcd, `bcacacaca` E dbcdbb,
`bcacacada` E dbcbcd, `bcacadaba` E dbcbcd, `bcacadaca` E dbdcbb, `bcacadada` E dbcbcd, `bcadababa` E dbcdcb,
`bcadabaca` E dbcdbb, `bcadabada` E dbcdbb, `bcadacaba` E dbcdcb, `bcadacaca` E dbcdbb, `bcadacada` E dbcdbb,
`bcadadaba` E dbdbcc, `bcadadaca` E dbdcbb, `bcadadada` E dbdbcc.

The other 5 fronts, by the set of labels:

- `bcabababa`: Lemma 2 for every set
- `bcababaca`: Lemma 3 for every set
- `bcababada`: Lemma 4 for every set
- `bcabacaca`: Lemma 5 for ∅, {b}, {c}, {bc}; E* dbcbdd for {d}, {bd}, {cd}, {bcd}
- `bcabadaca`: Lemma 6 for ∅, {b}, {c}, {bc}; E* dbcbdd for {d}, {bd}, {cd}, {bcd}
<!-- END FRONTS 38 -->

**The lemmas.**

<!-- BEGIN LEMMAS 38 -->
**Lemma 1.** `bacbacaca`, labels b, c. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 34, 5, 6, 7, 8 and 9. If the
block of 5 meets neither r, 7, 9 nor the row, swap it: `bacbdcaca` E cbdbda; with 2 `bdcbdcaca` E cbdbda. Otherwise a
chord goes from 5 to r, 7, 9 or the row. It keeps 6 apart from 34. Swap the block of 6: `bacbabaca` E cdbcbd; with 1
`cacbabaca` E bdbcdd; with 8 `bacbababa` E cdbcdd; with 1, 8 `cacbababa` E bdbcdd. ∎

**Lemma 2.** `bcabababa`, labels b, c, d. *Proof.* Split ac ∣ bd; the arcs are r, 1, 23, 4, 5, 6, 7, 8 and 9. If the
block of 23 meets neither r, 5, 7, 9 nor the row, swap it: `bacbababa` E cdbcdd. Otherwise a chord goes from 23 to r,
5, 7, 9 or the row. It keeps 4 apart from 1. Swap the block of 4: `bcadababa` E dbcdcb; with 6 `bcadadaba` E dbdbcc;
with 8 `bcadabada` E dbcdbb; with 6, 8 `bcadadada` E dbdbcc. ∎

**Lemma 3.** `bcababaca`, labels b, c, d. *Proof.* Split ac ∣ bd; the arcs are r, 1, 23, 4, 5, 6 and 789. If the block
of 23 meets neither r, 789 nor the row, swap it: `bacbabaca` E cdbcbd; with 5 `bacbcbaca` E cdbdba. Otherwise a chord
goes from 23 to r, 789 or the row. It keeps 4 apart from 1. Swap the block of 4: `bcadabaca` E dbcdbb; with 6
`bcadadaca` E dbdcbb. ∎

**Lemma 4.** `bcababada`, labels b, c, d. *Proof.* Split ac ∣ bd; the arcs are r, 1, 23, 4, 5, 6, 7, 8 and 9. If the
block of 23 meets neither r, 7, 9 nor the row, swap it: `bacbabada` E cdbcbd; with 5 `bacbcbada` E cdbdba. Otherwise a
chord goes from 23 to r, 7, 9 or the row. It keeps 6 apart from 1. Swap the block of 6: `bcabadada` E dbcbcd; with 4
`bcadadada` E dbdbcc; with 8 `bcabadaba` E dbcbcd; with 4, 8 `bcadadaba` E dbdbcc. ∎

**Lemma 5.** `bcabacaca`, labels b, c. *Proof.* Split ac ∣ bd; the arcs are r, 1, 23, 4 and 56789. If the block of 23
meets neither r, 56789 nor the row, swap it: `bacbacaca` Lemma 1. Otherwise a chord goes from 23 to r, 56789 or the
row. It keeps 4 apart from 1. Swap the block of 4: `bcadacaca` E dbcdbb. ∎

**Lemma 6.** `bcabadaca`, labels b, c. *Proof.* Split ac ∣ bd; the arcs are r, 1, 23, 4, 5, 6 and 789. If the block of
23 meets neither r, 789 nor the row, swap it: `bacbadaca` E cdbcbd; with 5 `bacbcdaca` E cbdbda. Otherwise a chord
goes from 23 to r, 789 or the row. It keeps 6 apart from 1. Swap the block of 6: `bcababaca` Lemma 3; with 4
`bcadabaca` E dbcdbb. ∎
<!-- END LEMMAS 38 -->

By the plan of section 4 this proves the theorem. ∎

### Theorem 6

**Theorem 6.** *Let m ≥ 0. The configuration with a hub of degree 5 + 2m, round which stand two sixes v, x, a five y,
two sixes z, u and 2m fives, does not appear in a minimal counterexample.* Here s = 9. For m = 0 it is configuration 12.
(This is a wheel as well. L009 does not have it, since a five stands alone, but the outside repository has it, for every
size: `Wheels.reducible_one`, see "Prior work". The letter at r after the swap in Lemma 1 is
b.)

<!-- BEGIN FIGURE 12 -->
```
  f₂ₘ-----v-------x-------y-------z-------u-------f₁
   \     /|\     /|\     / \     /|\     /|\     /
    \   / | \   / | \   /   \   / | \   / | \   /
     \ /  |  \ /  |  \ /     \ /  |  \ /  |  \ /
      r---1---2---3---4-------5---6---7---8---9
```
<!-- END FIGURE 12 -->

<!-- BEGIN END 12 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, 3, 4, y |
| y | h, x, 4, 5, z |
| z | h, y, 5, 6, 7, u |
| u | h, z, 7, 8, 9, f₁ |
| h | v, x, y, z, u, f₁, …, f₂ₘ |
<!-- END END 12 -->

**The reducer** has one block.

<!-- BEGIN REDUCER 12 -->
| the reducer gives | at |
|---|---|
| one colour | {2, 4, 7, 9, 11, …, r} |
| different ends | – |
| new vertex joined to | – |
<!-- END REDUCER 12 -->

<!-- BEGIN SETS 12 -->
| block | set J |
|---|---|
| {2, 4, 7, 9, 11, …, r} | x, u, h, f₂ⱼ |
<!-- END SETS 12 -->

**The pairs** (section 3), but for those with a common neighbour in K and neighbours on the ring:

<!-- BEGIN PATHS 12 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1, 7 | different | v, h, z | x | u |
| 1, 9 (m > 0) | different | v, h, f₁ | x | f₂ₘ |
| 2, 9 | different | v, h, u | x | 1 |
| 1, s + 2j (j < m) | different | v, h, f₂ⱼ | x | f₂ⱼ₊₁ |
| 2, s + 2j | different | v, h, f₂ⱼ | x | 1 |
| 2, 4 | not adjacent | x | 3 | v |
| 2, 7 | not adjacent | v, h, z | x, y | u, 1 |
| 2, 9 (m = 0) | not adjacent | v | x | 1 |
| 2, 9 (m > 0) | not adjacent | v, h, f₁ | x, y | 1, f₂ₘ |
| 4, 7 | not adjacent | y, z | 5 | v |
| 4, 9 | not adjacent | x, h, u | y, z | v, 2 |
| 7, 9 | not adjacent | u | 8 | v |
| 2, s + 2j (j < m) | not adjacent | v, h, f₂ⱼ | x, y | 1, f₂ⱼ₊₁ |
| 2, s + 2j (j = m) | not adjacent | v | x | 1 |
| 4, s + 2j | not adjacent | x, h, f₂ⱼ | y, z | v, 2 |
| 7, s + 2j | not adjacent | z, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, x |
<!-- END PATHS 12 -->

**The fronts.** Colours are listed in the order v x y z u.

<!-- BEGIN FRONTS 12 -->
24 fronts always extend: `bababcaca` E cdcdb, `bababcada` E cdcdb, `babacbaba` E dcbdc, `babacbaca` E cdbdb,
`babacbada` E cdbdb, `babacdaba` E dcdbc, `babacdada` E dcdbc, `bacabcaba` E dbcdc, `bacabcaca` E cbcdb,
`bacabcada` E cbcdb, `bacabdaba` E cbdcd, `bacabdaca` E cbdcb, `bacabdada` E cbdcb, `bacacbaca` E cdbdb,
`bacacbada` E cdbdb, `bacacdaba` E cbdbd, `bacacdaca` E cbdbd, `bacacdada` E dbdbc, `bacadbaba` E cdbcd,
`bacadbaca` E cdbcb, `bacadbada` E cdbcb, `bacadcaba` E cbcbd, `bacadcaca` E cbcbd, `bacadcada` E dbcbc.

The other 3 fronts, by the set of labels:

- `bababcaba`: Lemma 2 for ∅, {b}; E* cdcdc for {c}, {bc}, {cd}, {bcd}; Lemma 1 for {d}, {bd}
- `babacdaca`: Lemma 3 for ∅, {b}, {c}, {bc}; E* dcdbd for {d}, {bd}, {cd}, {bcd}
- `bacacbaba`: Lemma 6 for ∅, {b}, {d}, {bd}; E* cdbdc for {c}, {bc}, {cd}, {bcd}
<!-- END FRONTS 12 -->

**The lemmas.**

<!-- BEGIN LEMMAS 12 -->
**Lemma 1.** `bababcaba`, labels b, d, at least one d. *Proof.* Split ab ∣ cd; the arcs are r12345, 6 and 789. If the
block of r12345 meets neither 789 nor the row, swap it: `ababacaba` R′ dcdbc. Otherwise a chord goes from r12345 to
789 or the row. It keeps 6 apart from the last label of the other type. Swap the block of 6: `bababdaba` E* dcdcd. ∎

**Lemma 2.** `bababcaba`, labels b. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 56, 7, 8 and 9. If the block
of 4 meets neither r, 2, 7, 9 nor the row, swap it: `babdbcaba` H, hub b, dcadc. Otherwise a chord goes from 4 to r,
2, 7, 9 or the row. It keeps 56 apart from 3. Swap the block of 56: `babacbaba` E dcbdc; with 1 `cabacbaba` E bcbdc;
with 8 `babacbaca` E cdbdb; with 1, 8 `cabacbaca` E dcbdb. ∎

**Lemma 3.** `babacdaca`, labels b, c. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 45, 6 and 789. If the block of
45 meets neither r, 2, 789 nor the row, swap it: `babcadaca` E cdbcb. Otherwise a chord goes from 45 to r, 2, 789 or
the row. It keeps 6 apart from 3. Swap the block of 6: `babacbaca` E cdbdb; with 1 `dabacbaca` E cdbdb. ∎

**Lemma 4.** `bcbcababa`, labels b. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 45, 6, 7, 8 and 9. If the block
of 2 meets neither r, 7, 9 nor the row, swap it: `babcababa` E cdbcd; with 45 `babacbaba` E dcbdc. Otherwise a chord
goes from 2 to r, 7, 9 or the row. It keeps 1 apart from 3 and 6. Swap the block of 1: `dcbcababa` E bdbcd; with 8
`dcbcabada` E bdbdc. ∎

**Lemma 5.** `bcacababa`, labels b. *Proof.* Split ab ∣ cd; the arcs are r1, 2, 3, 4 and 56789. If the block of 56789
meets neither 3 nor the row, swap it: `bcbcababa` W, Lemma 4. Otherwise a chord goes from 56789 to 3 or the row. It
keeps 4 apart from 2. Swap the block of 4: `bcadababa` E dbcdc. ∎

**Lemma 6.** `bacacbaba`, labels b, d. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2345, 6, 7, 8 and 9. If the block of
2345 meets neither r, 7, 9 nor the row, swap it: `bcacababa` Lemma 5 for ∅, {b}; E* dbdcd for {d}, {bd}. Otherwise a
chord goes from 2345 to r, 7, 9 or the row. It keeps 6 apart from 1. Swap the block of 6: `bacacdaba` E cbdbd; with 8
`bacacdada` E dbdbc. ∎
<!-- END LEMMAS 12 -->

By the plan of section 4 this proves the theorem. ∎

## 7. Theorems 12 to 19: long tables

**These are proofs by table, and they are long.** A theorem here has 107 to 154 lemmas; each lemma is of the same kind as
those of section 6. **Nobody has followed any of these tables by hand**, neither the writer nor a reader; they were
found by a program and are checked by programs (section 9). For comparison: Theorems 2 to 6 have 4 to 6 lemmas each.

**Theorems 7 to 11 and 20 are not in the table below.** They had 38, 60, 64, 79, 83 and 195 lemmas here. L024 has tables
with 30, 57, 57, 71, 78 and 147, found with one more case of the Row Lemma and with lines for both types; they stand in
`results/row_families/` in place of the longer ones. Theorem 14 keeps its table, because it is the only proof of 13; for
366 alone L024 has a shorter one (71 lemmas).

Both groups are kept for one reason: 17 of their members had, in this project, neither an adopted proof, nor one in words, nor
a list with at most 60 entries by the column "List", nor a table for a whole family in L019. These are 13, 17, 18, 78,
117, 130, 220, 333, 363, 366, 385, 386, 409, 424, 425, 491 and 492. For each but 366 there is exactly one table, here or
in L024. Seven of them, 220, 366, 385, 386, 409, 491 and 492, had only the long lists of steps for a program
(L007, L008).

<!-- BEGIN COUNTS LONG -->
| Theorem | File | s | Hub N | Members among the 633 | Lemmas | Lines | New fronts | Fronts allowed |
|---|---|---|---|---|---|---|---|---|
| 12 | `long-409.txt` | 10 | 5, 7, … | 326 (m = 0), 409 (m = 1) | 107 | 259 | 634 | 72 |
| 13 | `long-117.txt` | 10 | 5, 7, … | 117 (m = 0) | 127 | 289 | 530 | 96 |
| 14 | `long-13-366.txt` | 10 | 6, 8, … | 13 (m = 0), 366 (m = 1) | 128 | 323 | 658 | 72 |
| 15 | `long-17-385.txt` | 11 | 6, 8, … | 17 (m = 0), 385 (m = 1) | 138 | 358 | 750 | 144 |
| 16 | `long-424.txt` | 11 | 5, 7, … | 424 (m = 0) | 139 | 310 | 752 | 81 |
| 17 | `long-333.txt` | 11 | 5, 7, … | 333 (m = 0) | 144 | 352 | 826 | 108 |
| 18 | `long-18-386.txt` | 11 | 6, 8, … | 18 (m = 0), 386 (m = 1) | 145 | 363 | 855 | 108 |
| 19 | `long-425.txt` | 11 | 5, 7, … | 425 (m = 0) | 154 | 357 | 886 | 81 |
| 12 to 19 | 8 files | | | 12 configurations | 1082 | 2611 | 5891 | |
<!-- END COUNTS LONG -->

**Theorems 12 to 19.** *For the end piece in the file, and for every m from the smallest one named there on, the
configuration does not appear in a minimal counterexample.*

*Proof.* As in section 4, with Lemma 7 of L021b; the pairs, fronts and lemmas are in the file. ∎

*Not replaced:* for HexFan with an odd hub (27, 572) L019 has a table with 38 lemmas, and the search here found one with
37. That is no real difference, and L019 keeps its own. (L024 has one with 37 lemmas and two lines less, for 572 only.)

## 8. The files

The tables are in `results/row_families/`, beside those of L019: the four `wheel-` files (Theorem 1), the five `rim-`
files (Theorems 2 to 6) and eight `long-` files, which are named after the members that they were made for. The
form is that of section 8 of L019, with these changes:

| Part | What it is | Difference from L019 |
|---|---|---|
| head | end piece, s, N, r and the smallest m | the smallest m |
| [END] | neighbours of each vertex of the end piece in cyclic order, and those of h; the order is that of the colours in the results | f₂ₘ and r occur; V is the first and U the last vertex named for h before the row |
| [REDUCER] | the blocks, the added edges ("different ends"), the ring neighbours of a new vertex | in place of [CONTRACTION] |
| [PATHS] | for each pair that C1 does not settle the path and the vertices counted on its two sides, "different" by C3 and "not adjacent" by C4 | in place of [RING], [ARMS], [BLOCKS]; only the pairs that are needed |
| [SETS] | the sets J; only for Theorems 1 to 6; f₂ⱼ stands for all j from 1 to m | new |
| [FRONTS] | as there | ∅ is left out where m ≥ 1 |
| [LEMMAS] | as there: "X, not with Y, Z → results" | the arc of r is the first arc and may be swapped; case R′; "last label" is the last label of the other type, L₁ the first |

"All labels d, m ≥ 1" in the files means the set {d}: there is at least one label, and every label is d (section 1 of
L019). "L12" in the files is "Lemma 12" here. The parts of section 6 are copies of these files, and the proofs in words
there are the part [LEMMAS], written out by a program.

## 9. What is checked, and what is not

**By program.** `src/check_more_rows.py`, with small tools from `src/check_row_families.py` and `src/foundation.py`:

- *without a size:* for every lemma, line and set of labels all results are formed again and compared with the printed
  ones, letter by letter; the crossing test for 1, 2, 3 and n + 3 labels of the other type, and for none where the lemma
  allows it; all fronts that the reducer allows;
- *for m₀ to m₀ + 3:* (K1) to (K5); the members among the 633; every row of [PATHS], and that all pairs of (i), (ii) and
  (iv) are there; that nothing crosses, with the new vertex; the sets J;
- that everything between the marks BEGIN and END in this text is what the files say, the proofs in words and the
  figures included; for the table of section 10 with the limits named below;
- in the first lines of the files the end piece, s, N, r, the smallest m and the number of the theorem.

*The table of section 10.* For the 17 rows with a file here: end piece, hub, members, lemmas, lines and theorem. For all
rows: the numbers and their order; that the members without a short proof before are the 17 named in section 7, each in
a row with a file here or in L024; and that the last column names every one of the 17 families of the note
[outside-families.md](outside-families.md) that has a member of the row, no other, and the theorem on wheels where the
row is a wheel. The six rows that name a theorem of L024 are compared with its
files by `src/check_hub_label.py` (end piece; more lemmas here than there); their numbers of lemmas and lines are those of
the tables that stood here. *Not compared:* the other columns of the 41 rows without a file; that the 17 members had no short proof
before (the second reader compared this with the [overview](overview-of-proofs.md) as it was then); and that a family
named without a number is the same family and does not only share members with it.

`src/test_more_rows.py` does it a second way, on the configurations themselves: for all rings up to 17, every word that
the reducer allows extends or is in a lemma; for every word of every lemma and *every* pattern some line applies, and
each line that applies leads to a word that extends or lies in an earlier lemma; for rings up to 21 this is done for
words chosen at random. It tries words for all cases of the Row Lemma and for the lists of Theorem 1, asks the test of
L004 for the merges, draws blocks, edges and the new vertex into the disc, does the crossing test for every
number of labels of the other type from 1 to n + 5, and damages the files and this text; the damage is refused.

**By hand only:** sections 1 to 4, that is, that all this is enough for *every* m; Lemma N; the proof of Theorem 1. The
prose outside the marks is read by no program, but for the list of the 17 members in section 7. That includes the
statements of Theorems 1 to 6 in sections 5 and 6 with their degrees: a false degree there is accepted.

**For Theorems 12 to 19 nobody has seen why the tables work.** That they are tables of this form is checked; an idea
behind them is not known.

## 10. All statements that were found

A search looked at every place in every one of the 633 configurations where a hub has a row of an even number of fives,
possibly none, took the row out and asked for which end pieces there is a reducer and a table without a size. It made 68
tables. They prove the 64 different statements below, shortest first (the other four say the same as one of these, or
less). **Only the 23 with an entry under "Here" can be checked with this repository,** six of them with the shorter tables of L024. The other 41 tables
were checked by the programs of that search and by those of the reader, not by the ones here, and are only named; most
are longer proofs for members that have a shorter one. Numbers 5, 8, 36, 39, 46 and 50 are the families of Theorems 0,
1, 3, 2, 4 and 5 of L019, with tables of their own.

"Without a short proof before" are the members that had neither an adopted proof, nor one in words, nor a list of at
most 60 by "List", nor a family table in L019. "Reported outside" names what the repository
`github.com/jepatti/four-color` has: a family without a number is the family of the row itself; "24 in Fan3" says that
this member also belongs to Fan3; "all, `Wheels…`" is a theorem on wheels that contains the whole family of the row.

<!-- BEGIN STATEMENTS -->
| No. | End piece | Hub N | Members | Lemmas | Lines | Here | Members without a short proof before | Reported outside |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 5 5 6 6 6 | 6 + 2m, m ≥ 0 | 19 | 0 | 0 | Theorem 1 (b), `wheel-655666.txt` | – | all, `Wheels.reducible_pair`; 19 in F19 |
| 2 | 6 6 5 5 6 6 | 6 + 2m, m ≥ 0 | 19 | 0 | 0 | Theorem 1 (c), `wheel-665566.txt` | – | all, `Wheels.reducible_pair`; 19 in F19 |
| 3 | 6 6 6 6 | 4 + 2m, m ≥ 1 | 19 | 0 | 0 | Theorem 1 (a), `wheel-6666.txt` | – | all, `Wheels.reducible_pair`; 19 in F19 |
| 4 | 6 5 5 6 6 | 5 + 2m, m ≥ 0 | 8 | 1 | 2 | Theorem 1 (d), `wheel-65566.txt` | – | all, `Wheels.reducible_pair`; 8 in HexTail |
| 5 | 5 5 · · · / 5 | 5 + 2m, m ≥ 0 | 1 | 3 | 6 | – | – | Fan2 |
| 6 | 7 6 6 6 / 5 5 5 | 4 + 2m, m ≥ 1 | 93 | 4 | 10 | Theorem 2, `rim-7666.txt` | – | – |
| 7 | 6 7 6 6 / 5 5 5 | 4 + 2m, m ≥ 1 | 92 | 4 | 10 | Theorem 3, `rim-6766.txt` | – | – |
| 8 | 5 5 6 · · · / 5 6 | 6 + 2m, m ≥ 0 | 8, 344 | 5 | 10 | – | – | HexTail |
| 9 | 6 5 5 7 6 / 6 6 | 5 + 2m, m ≥ 0 | 77 | 5 | 12 | Theorem 4, `rim-65576-two-sixes.txt` | – | – |
| 10 | 6 5 5 7 6 / 5 | 5 + 2m, m ≥ 0 | 38 | 6 | 12 | Theorem 5, `rim-65576-five.txt` | – | 38 in HexTail |
| 11 | 6 6 5 5 7 / 5 | 5 + 2m, m ≥ 0 | 38 | 6 | 12 | – | – | 38 in HexTail |
| 12 | 6 6 5 6 6 | 5 + 2m, m ≥ 0 | 12 | 6 | 12 | Theorem 6, `rim-66566.txt` | – | all, `Wheels.reducible_one`; 12 in F12 |
| 13 | 6 6 5 5 7 / 6 6 | 5 + 2m, m ≥ 0 | 77 | 6 | 15 | – | – | – |
| 14 | 5 5 8 6 6 / 5 5 | 5 + 2m, m ≥ 0 | 344 | 7 | 17 | – | – | 344 in HexTail |
| 15 | 6 6 5 5 8 / 5 5 | 5 + 2m, m ≥ 0 | 344 | 7 | 18 | – | – | 344 in HexTail |
| 16 | 6 5 5 · · / 6 6 | 5 + 2m, m ≥ 0 | 8 | 8 | 18 | – | – | 8 in HexTail |
| 17 | 5 5 7 6 6 / 5 | 5 + 2m, m ≥ 0 | 38 | 9 | 18 | – | – | 38 in HexTail |
| 18 | 6 7 5 5 6 / 5 5 5 | 5 + 2m, m ≥ 0 | 46 | 9 | 24 | – | – | – |
| 19 | 6 5 5 8 6 / 5 5 | 5 + 2m, m ≥ 0 | 344 | 10 | 21 | – | – | 344 in HexTail |
| 20 | 6 5 5 · · / 6 7 5 | 5 + 2m, m ≥ 0 | 38 | 10 | 21 | – | – | 38 in HexTail |
| 21 | 5 5 6 · · / 6 6 | 5 + 2m, m ≥ 0 | 8 | 13 | 26 | – | – | 8 in HexTail |
| 22 | 7 5 5 6 6 / 5 5 5 | 5 + 2m, m ≥ 0 | 46 | 14 | 44 | – | – | – |
| 23 | 5 5 7 6 6 / 6 6 | 5 + 2m, m ≥ 0 | 77 | 15 | 38 | – | – | – |
| 24 | 6 5 5 · · / 6 8 5 5 | 5 + 2m, m ≥ 0 | 344 | 16 | 33 | – | – | 344 in HexTail |
| 25 | 6 5 5 6 · · · / 6 5 6 | 7 + 2m, m ≥ 0 | 77 | 16 | 33 | – | – | – |
| 26 | 5 5 5 · · · | 6 + 2m, m ≥ 0 | 2, 324, 622 | 16 | 33 | – | – | Fan3; 2 in HexFan; 324 in F324 |
| 27 | 6 5 5 5 · · · / 6 5 | 7 + 2m, m ≥ 0 | 38 | 16 | 34 | – | – | 38 in HexTail |
| 28 | 5 5 6 · · · / 5 7 5 | 6 + 2m, m ≥ 0 | 38 | 16 | 36 | – | – | 38 in HexTail |
| 29 | 6 5 · · · / 5 | 5 + 2m, m ≥ 0 | 2 | 17 | 36 | – | – | 2 in Fan3, HexFan |
| 30 | 6 5 6 · · · / 5 5 | 6 + 2m, m ≥ 0 | 8 | 17 | 36 | – | – | 8 in HexTail |
| 31 | 7 6 5 5 6 / 5 5 5 | 5 + 2m, m ≥ 0 | 45 | 19 | 38 | – | – | – |
| 32 | 5 5 · · · / 6 5 5 5 | 5 + 2m, m ≥ 0 | 3 | 20 | 42 | – | – | – |
| 33 | 6 6 6 · · · / 6 5 5 | 6 + 2m, m ≥ 0 | 19 | 20 | 44 | – | – | 19 in F19 |
| 34 | 6 5 5 · · · / 7 5 6 6 | 6 + 2m, m ≥ 0 | 77 | 20 | 47 | – | – | – |
| 35 | 6 5 5 · · / 6 7 5 5 5 | 5 + 2m, m ≥ 0 | 46 | 23 | 48 | – | – | – |
| 36 | 5 7 · · · / 5 5 | 5 + 2m, m ≥ 0 | 24, 113 | 23 | 50 | – | – | Heptagon; 24 in Fan3 |
| 37 | 7 5 · · · / 5 5 | 5 + 2m, m ≥ 0 | 24 | 24 | 54 | – | – | 24 in Fan3, Heptagon |
| 38 | 6 5 5 · · · / 7 5 5 | 6 + 2m, m ≥ 0 | 38 | 26 | 63 | – | – | 38 in HexTail |
| 39 | 5 5 5 6 · · · / 5 6 | 7 + 2m, m ≥ 0 | 38, 583 | 27 | 55 | – | – | HexTail |
| 40 | 7 5 6 · · · / 5 5 5 | 6 + 2m, m ≥ 0 | 38 | 28 | 64 | – | – | 38 in HexTail |
| 41 | 5 5 7 · · · / 5 6 5 5 5 | 6 + 2m, m ≥ 0 | 45 | 29 | 60 | – | – | – |
| 42 | 6 5 7 · · · / 5 5 5 5 5 | 6 + 2m, m ≥ 0 | 46 | 29 | 65 | – | – | – |
| 43 | 6 6 6 · · · / 5 5 6 | 6 + 2m, m ≥ 0 | 19 | 29 | 67 | – | – | 19 in F19 |
| 44 | 6 5 7 · · · / 5 5 5 | 6 + 2m, m ≥ 0 | 38 | 30 | 62 | – | – | 38 in HexTail |
| 45 | 5 5 6 · · · / 5 7 5 5 5 | 6 + 2m, m ≥ 0 | 46 | 30 | 65 | – | – | – |
| 46 | 5 5 6 · · · / 5 | 6 + 2m, m ≥ 0 | 5, 329 | 31 | 66 | – | – | HexFan; 329 in F324 |
| 47 | 7 5 6 · · · / 6 5 5 6 | 6 + 2m, m ≥ 0 | 77 | 32 | 75 | – | – | – |
| 48 | 6 5 5 · · / 7 6 5 5 5 | 5 + 2m, m ≥ 0 | 45 | 32 | 75 | – | – | – |
| 49 | 5 6 6 · · · / 5 6 6 | 6 + 2m, m ≥ 0 | 19, 383 | 34 | 79 | – | – | F19 |
| 50 | 5 5 5 6 · · · / 5 | 7 + 2m, m ≥ 0 | 27, 572 | 37 | 75 | – | – | HexFan; 27 in Heptagon |
| 51 | 6 5 6 · · · / 5 6 | 6 + 2m, m ≥ 0 | 12, 363 | 38 | 81 | L024, Theorem 8 | 363 | F12 |
| 52 | 7 7 6 6 / 5 6 | 4 + 2m, m ≥ 1 | 220 | 60 | 131 | L024, Theorem 11 | 220 | – |
| 53 | 5 7 · · · / 5 6 5 | 5 + 2m, m ≥ 0 | 27, 130 | 64 | 144 | L024, Theorem 12 | 130 | 27 in Heptagon, HexFan |
| 54 | 6 6 8 7 / 5 5 | 4 + 2m, m ≥ 1 | 492 | 79 | 169 | L024, Theorem 13 | 492 | – |
| 55 | 5 6 7 6 6 / 5 6 | 5 + 2m, m ≥ 0 | 78 | 83 | 182 | L024, Theorem 16 | 78 | – |
| 56 | 5 8 · · · / 5 5 5 5 5 | 5 + 2m, m ≥ 0 | 326, 409 | 107 | 259 | Theorem 12, `long-409.txt` | 409 | F326 |
| 57 | 6 5 5 · · / 7 7 5 | 5 + 2m, m ≥ 0 | 117 | 127 | 289 | Theorem 13, `long-117.txt` | 117 | – |
| 58 | 6 5 · · 6 6 / 5 | 6 + 2m, m ≥ 0 | 13, 366 | 128 | 323 | Theorem 14, `long-13-366.txt` | 13, 366 | 13 in F53 |
| 59 | 6 5 · · 6 6 / 5 6 | 6 + 2m, m ≥ 0 | 17, 385 | 138 | 358 | Theorem 15, `long-17-385.txt` | 17, 385 | – |
| 60 | 6 8 7 5 5 / 5 5 | 5 + 2m, m ≥ 0 | 424 | 139 | 310 | Theorem 16, `long-424.txt` | 424 | – |
| 61 | 5 5 8 · · / 5 5 5 6 5 | 5 + 2m, m ≥ 0 | 333 | 144 | 352 | Theorem 17, `long-333.txt` | 333 | 333 in F326 |
| 62 | 6 6 6 · 5 6 / 5 | 6 + 2m, m ≥ 0 | 18, 386 | 145 | 363 | Theorem 18, `long-18-386.txt` | 18, 386 | – |
| 63 | 6 7 8 5 5 / 5 5 | 5 + 2m, m ≥ 0 | 425 | 154 | 357 | Theorem 19, `long-425.txt` | 425 | – |
| 64 | 5 8 · · · / 5 5 6 5 6 | 5 + 2m, m ≥ 0 | 344, 491 | 195 | 460 | L024, Theorem 17 | 491 | 344 in HexTail |
<!-- END STATEMENTS -->

**The finding.** *All 50 statements with at most 37 lemmas are about members that have a short proof already* (572 had
only a list above 60 and the table with 38 lemmas in L019). The first member without one, 363, comes at 38 lemmas, the
next at 60. So the method gives nice proofs where nice proofs exist, now for every size, and long ones where only long
lists were known. None of the numbers was shown to be smallest, and "not found" never means "does not exist".

**What was not settled.** There are 10225 pairs of an end piece and a parity. The search was run for 925 of them, and
for 158 it ended with a set of steps in sight; the statements above are what was made of these. For the others it found
no reducer, or was not run, for lack of time: all fronts with s ≥ 13, nearly all with s = 12, and most with s = 11. "No
reducer" speaks about the rules of the search only, and it is no evidence against a family: it also occurred next to
families that the outside repository reports as reducible.

**A further case.** After a swap at s or at r the search knew only a hub of colour a. If all labels are one colour L, the
hub can also be L. Seventeen of the pairs without a reducer have one with this case; among their members are 94, 173, 174,
177, 391, 392 and 393. The draft [L024](draft-L024-hub-takes-the-label.md) proves the case and has a table for each of
the seventeen. No table here uses it.

## Record

- *Errors on the way.* (1) The first version of the search counted some fronts as settled that never can be, when it
  shortened a set of steps; the program that makes the tables noticed it, and those results were not used. (2) The new
  vertices of two reducers, that of the table of Theorem 20 which stood here and number 32 of section 10, were joined to ring vertices that cannot be reached
  in the drawing; the reader found it. Now the drawing is tested. (3) The case with hub L was forgotten, and a sentence
  said that no rule of this kind settles more; that was wrong. (4) The first version named 363 and 409 as new without
  credit, and 572 as new although L019 has it. (5) Two pairs of counts mixed two different lists (325, 622).
- *Second reader, 2026-12-25, of the present form.* No theorem, lemma, row, path, set J, member or count was refuted.
  *Seven corrections* were asked for; each was tested, each was right, and all were made. (1) The credit: the text said
  of the statements other than Theorems 7 and 12 that they "are not among the 17", which is true and misleads, since the
  outside repository has Theorems 1 and 6 among its theorems on wheels, with the idea of the proof of Theorem 1. It also
  said that L009 says what is known of the wheels; L009 named only Birkhoff. (2) (P2) was cited as Lemma 6 of L021. It
  is not stated there; now it is proved in section 4. (3) "Chord" was used in two senses. (4) That n + 3 labels are
  enough had half a reason, and the case without such labels was not mentioned. (5) Two programs spoke of a Lemma A and
  a Lemma B that this text does not have. (6) Section 9 did not say which columns are not compared, and false changes
  there were accepted. Most are compared now, and what is not is named. With this it came out that the last column of
  row 26 left out 2 in HexFan as well. (7) "All labels d, m ≥ 1" was not explained, a sentence on a search that was
  going on would have gone out of date, and rows 26, 36, 46 and 50 did not name the other families of some members.
- *Changed for this file.* The foundation is L021 and L021b. The files have only the pairs that Lemmas 4, 7 and 8 ask
  for; one row turned out not to be needed. The end pieces are written beginning behind the row, so some stand here as
  mirror images of the form in which they were found. The checks here were written anew; they gave the same numbers of
  lemmas, lines and results as the programs of the search.
- *Six tables replaced, 2026-12-25.* The files for 78, 130, 220, 363, 491 and 492 are those of L024 now. The numbers in
  section 10 are those of the tables that stood here before, and so is what the readers said of them. Section 3 then said that
  four theorems of L024 use Lemma N. A reader of L024 found that they are three; a program compares it now.
- *Later.* An independent reader went through two passages of section 4, the proof of (P2) and the paragraph on n + 3
  labels. Both are right, but for one sentence of the second: it said that behind the front each chord has at most one
  end. This is false for lines at the arc of r, since that arc and the row are both behind the front. What the count
  needs is said now. The remark at the head on the number of the proposal on odd fans was out of date and is gone.
