# L024 — Rows of fives: the hub takes the colour that all labels have

**Status:** draft, a continuation of [L022](draft-L022-more-rows-of-fives.md). Theorems 1 to 5 are proofs in words for
every size; Theorems 6 to 19 are proofs by long tables that are the same for every size. A search program found all
tables, programs check them, and **nobody has followed the tables of Theorems 6 to 19 by hand.** Not adopted; not
formalized. Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* Two readers besides the writer, one after the other. The first went through an earlier form of this text:
the hand proofs of sections 1 to 3, and all 28 tables of section 8 with programs of their own that read the printed
text, one of them for rows of any length and one on the configurations with rings up to 20. No theorem and no table
was refuted. **This reader found a hole in the crossing test** and gaps in the credit; both are mended (section 9).
The second read the text as mended: sections 1 to 3 and all 38 lemmas of Theorems 1 to 5 by hand, but the fronts that
always extend, part of the results behind "with" and part of the pairs only by programs of their own; these also went
through Theorems 6 to 19. Nothing was refuted in a theorem, a table, a lemma or a count. **Read by nobody but the
writer:** the corrections after that, listed at the end of section 9. The writer has followed Theorem 1 by hand.

Two things are new against L022:

1. **Case R_L** (section 1), one more case of its Row Lemma. After a swap at an end of the row the hub can take the
   colour that all labels have. L022 names this case at the end of its section 10 as left for later.
2. **Lines that swap blocks of both types at once** (section 2). Lemma 5 of [L021](draft-L021-one-foundation.md)
   allows any union of blocks; L019 and L022 use blocks of one type only.

<!-- BEGIN THEOREMS -->
| Theorem | End piece and hub N: not in a minimal counterexample | Members among the 633 | Lemmas | Kind of proof |
|---|---|---|---|---|
| **1** | 6 6 6, N = 3 + 2m, m ≥ 1 | 8 | 1 | **in words**, section 4; a wheel, also in the draft L009; reported outside before |
| **2** | 6 7 6 / 5 5 5, N = 3 + 2m, m ≥ 1 | 45 | 4 | **in words**, section 4 |
| **3** | 6 8 6 / 5 5 5, N = 3 + 2m, m ≥ 1 | 349 | 8 | **in words**, section 4 |
| **4** | 8 6 6 / 5 5 5, N = 3 + 2m, m ≥ 1 | 350 | 8 | **in words**, section 4 |
| **5** | 8 6 6 / 6 5 6 5 5, N = 3 + 2m, m ≥ 1 | 392 | 17 | **in words**, section 4 |
| 6 | 7 6 6 / 5 7 5 5, N = 3 + 2m, m ≥ 1 | 173 | 21 | table, section 5 |
| 7 | 7 6 6 / 7 5 5 5, N = 3 + 2m, m ≥ 1 | 174 | 22 | table, section 5 |
| 8 | 6 5 6 · · · / 5 6, N = 6 + 2m, m ≥ 1 | 363 | 30 | table, section 5 |
| 9 | 5 5 5 6 · · · / 5, N = 7 + 2m, m ≥ 1 | 572 | 37 | table, section 5 |
| 10 | 7 6 6 / 6 5 6 5, N = 3 + 2m, m ≥ 1 | 94 | 51 | table, section 5 |
| 11 | 7 7 6 6 / 5 6, N = 4 + 2m, m ≥ 1 | 220 | 57 | table, section 5 |
| 12 | 5 7 · · · / 5 6 5, N = 5 + 2m, m ≥ 1 | 130 | 57 | table, section 5 |
| 13 | 6 6 8 7 / 5 5, N = 4 + 2m, m ≥ 1 | 492 | 71 | table, section 5 |
| 14 | 6 5 · · 6 6 / 5, N = 6 + 2m, m ≥ 1 | 366 | 71 | table, section 5 |
| 15 | 6 6 5 · 5 6, N = 6 + 2m, m ≥ 1 | 367 | 72 | table, section 5 |
| 16 | 5 6 7 6 6 / 5 6, N = 5 + 2m | 78 | 78 | table, section 5 |
| 17 | 5 8 · · · / 5 5 6 5 6, N = 5 + 2m, m ≥ 1 | 491 | 147 | table, section 5 |
| 18 | 6 8 7 / 6 5 5, N = 3 + 2m, m ≥ 1 | 485 | 181 | table, section 5 |
| 19 | 6 7 8 / 5 6 5, N = 3 + 2m, m ≥ 1 | 482 | 183 | table, section 5 |
<!-- END THEOREMS -->

The notation is that of L022: the degrees of the neighbours of the hub in cyclic order, beginning behind the row and
ending before it, a dot for a ring vertex, after the stroke the degrees of the other vertices of the end piece; the
row has 2m fives; the numbers of configurations are RSST's. Each theorem holds for **every m ≥ 1**, Theorem 16 for m =
0 as well. In Theorems 9, 12, 16 and 17 fives at an end of the end piece stand next to the row.

**What is worth a reader's time.** Sections 1 and 2, Theorem 1 as the smallest example of case R_L, and Theorem 5.
Configuration 392 had no proof in words before; since the draft [L023](draft-L023-ring-12.md) it has a list with 48
entries by "List". So there are two rather different derivations now, and nothing is said here on which is the easier
one. The members of Theorems 1 to 4 had proofs in words before; what is new there is one short proof for every size.

**The other tables** are recorded so that they are not lost. For **94, 173, 174, 367, 482 and 485** there were only
long lists of steps for a program (L007, L008). For 78, 130, 220, 363, 366, 491, 492 and 572 the table is shorter than
the one known before in this repository, for 572 by two lines only.

**What it rests on.** L021 (Lemmas 1, 3 and 5), its continuation [L021b](draft-L021b-foundation-for-lists.md) (Lemma
7), and of L022 section 1 (rows and words), section 2 (Row Lemma), section 3 (Lemma P on the pairs, Lemma N on a new
vertex) and section 4 (lines and crossing test). All of these are drafts. Theorems 6, 7 and 10 have a new vertex and
need Lemma N. No theorem here uses sets J.

**Counting.** The reference counts of this project are the two columns "List" and "Word by word" of the draft
[L012](draft-L012-added-edges.md). Both count the entries of a list for one configuration. A theorem here is one proof
for a whole family and has **no list, so it has no value in either column**, also not for its members among the 633.
For orientation only, and not to be compared with those columns or with the limit of about 60:

<!-- BEGIN COUNTS WORDS -->
| Theorem | File | s | Hub N | Members among the 633 | Lemmas | Lines | with R_L | both types | New fronts | Fronts allowed |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `wheel-666.txt` | 6 | 5, 7, … | 8 (m = 1) | 1 | 2 | 1 | 0 | 5 | 5 |
| 2 | `rim-676.txt` | 8 | 5, 7, … | 45 (m = 1) | 4 | 11 | 1 | 2 | 22 | 18 |
| 3 | `rim-686.txt` | 9 | 5, 7, … | 349 (m = 1) | 8 | 18 | 2 | 0 | 46 | 27 |
| 4 | `rim-866-350.txt` | 9 | 5, 7, … | 350 (m = 1) | 8 | 16 | 2 | 0 | 38 | 27 |
| 5 | `rim-866-392.txt` | 10 | 5, 7, … | 392 (m = 1) | 17 | 37 | 6 | 1 | 92 | 72 |
<!-- END COUNTS WORDS -->

("Lines" are the swaps that are named. "with R_L": lemmas in which a result needs case R_L or R_L′. "both types":
lines that swap blocks of both types. "New fronts" are the results that a reader has to look at, "fronts allowed"
those that the reducer leaves. The same table for Theorems 6 to 19 is in section 5.)

**Prior work.** The public repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence; its
pages name J. Patti, with an AI assistant, as authors) reported earlier that 17 families with a row of fives are
reducible for every size from a stated size on, as checked by the Lean kernel; see
[outside-families.md](outside-families.md). That was not built or judged here. What is said of it below is taken from
that note and from L022.

- **Theorem 1 is a wheel.** Every neighbour of the hub is a six or a five of the row, and there is nothing else.
  `Wheels.reducible_pair` there, on rims of sixes and pairs of fives in any order with at least one pair, contains it
  for every m. That repository names Franklin (1922), who proved the case of one pair for an even hub and said that
  the odd case, which is the one here, could easily be shown. That paper was not opened here. In this repository the
  draft [L009](draft-L009-wheels.md) has the same family. Configuration 8 also belongs to **HexTail** there. No
  novelty is claimed; the theorem stands here as an example.
- **Theorem 8** is about **F12** (363), **Theorem 9** about **HexFan** (572); both are reported there for every size.
- None of the other theorems here is among the 17 or a wheel, and none of their members belongs to one of the 17.
  Other pages of that repository were not searched for them.
- It is reported there as well that a swap may take blocks of both types at once. So the idea of section 2 is not
  claimed as new either.

The reducers and tables here were found here and were not compared with what is done there. Merges with Kempe chains
are classical (Birkhoff; RSST).

## 1. Case R_L: the hub takes the colour of the labels

Words, fronts, labels, the vertices U before and V behind the row, and the sets P(e) are those of sections 1 and 2 of
L022. In short: the ring positions s, s + 2, …, r = s + 2m have the colour a; those between them carry the labels;
f₂ᵢ₋₁ sees s + 2i − 2 and s + 2i − 1, f₂ᵢ sees s + 2i − 1 and s + 2i; U is joined to s and f₁, V to f₂ₘ and r. P(e) is
the set of pairs (colour of U, colour of V) that occur when the hub in colour e, the end piece and the ring positions
named in their lists are coloured properly and the row is left out.

> **Case R_L.** *Let m ≥ 1, let every label be L, and let s have a colour e with e ≠ a and e ≠ L, while s + 2, …, r
> have the colour a. The word extends if P(L), for this front, contains a pair (x, p) other than (a, e).*
>
> **Case R_L′.** *Let m ≥ 1, let every label be L, and let r have a colour e with e ≠ a and e ≠ L, while s, …, r − 2
> have the colour a. The word extends if P(L), for this front and with e at r, contains a pair (x, p) other than (e,
> a).*

```
      hub L       U ----- f₁ ----- f₂ ----- f₃ ----- ... ----- f₂ₘ ----- V
      colours     x     a or M   e or M   e or M             e or M      p         M: the fourth colour
                    \   /    \   /    \   /    \             /    \    /
      ring            e        L        a        L   ...   L        a
                      s       s+1      s+2      s+3                 r
```

*Proof.* Let M be the fourth colour. Give the hub the colour L, and take the colouring of the end piece that belongs
to (x, p). U sees the hub (L) and s (e), so x is a or M. V sees the hub and r (a), so p is e or M. The five f₁ sees e
and L on the ring and L at the hub, so it can be a or M. Every other five of the row sees a and L on the ring, so it
can be e or M; as neighbours have to differ, f₂, …, f₂ₘ alternate between e and M.

- *x = M.* Give f₁ the colour a. Then f₂ can be e or M, and the choice decides the colour of f₂ₘ. Choose it so that
  f₂ₘ ≠ p.
- *x = a.* Then f₁ = M, so f₂ = e, f₃ = M, …, f₂ₘ = e. This is right if p ≠ e, that is, if p = M.

So only the pair (a, e) fails. R_L′ is the mirror image, which exchanges U with V and the two ends of the row. ∎

**Where it is used.** A line swaps the block of s with e = the partner of a, and no label is in a swapped block. If
all labels have one colour L of the other type, s is an arc of its own towards the row. So after the swap s has the
colour e, and s + 2, …, r still have a. This is the situation of the case; for r it is R_L′. If other labels occur
too, or if labels are swapped, the case is never used.

**How it is written.** "`bababc` R_L, hub b, dcd" means: the swap gave this front, with the new letter at s; every
label is b; the hub gets b; and d, c, d are colours of the end piece in the order of the table of its neighbours. The
reader checks that they are proper with the hub b, and that (colour of U, colour of V) is **not** (a, new letter at
s). For R_L′ the new letter stands at r; it is not in the front, it is the colour that the swap puts in place of a;
and the pair must not be (new letter at r, a).

*Is anything left out?* The hub can also have the colour a; that is case R or R′ of L022. **For words with one label
colour and m ≥ 2 nothing else is possible.** With the hub M the five f₂ sees L and a and is left with e, and so is f₃;
with the hub e both are left with M. L and a are thus the only colours for the hub. For m = 1 there is no f₃, and some
words extend in another way; that is not used, since the tables do not speak about the size.

## 2. Lines that swap blocks of both types

Lemma 5 of L021 says: for a word of S and a split there is a pattern such that swapping *any union of its blocks*
gives a word of S. The blocks come from connected two-coloured parts of a colouring, and in any of these parts, of
whichever type, the two colours may be exchanged. So a line may name arcs of both types: "swap the blocks of 6 and 7
(both types)". A line names at most three arcs here.

**When a line applies.** The conditions are put for each type separately. A swapped block of the row type (that of a)
must not meet the forbidden arcs of its type, nor the row; a swapped block of the other type must not meet the
forbidden arcs of its type, among which may be all labels of the other type, the first one or the last one. **And a
line is never used if s and r would both be swapped while there is a label of the other type.** This can come about in
two ways: the block of one arc of the line contains both s and r, or the block of one arc of the line contains s and
the block of *another* one contains r. (Without such a label s, …, r is one arc, and swapping it is a W result of
L022.)

**The crossing test** is the one of section 4 of L022 with one more kind of reason. A chord joins two arcs of one
block. If a line does not apply, then

1. there is a chord from one of its arcs to an arc of the same type that must not be met; or
2. there are two chords, one from an arc X of the line to r and one from an arc Y of the line to s, where X and Y have
   the row type and **may be the same arc or two different ones**. If X is the arc of r itself, or Y that of s, that
   chord falls away and the other one is left.

By what was said on when a line applies, these are all reasons. A lemma is proved if, whichever reason is taken for
each line, two chords of different type cross, against (P2). A line that names both r and s is never used while there
is a label of the other type; it is left out of the test. In L022 the second kind is not needed: in every line of its
tables s and r can only be swapped together if a forbidden arc is met as well.

*How many labels.* A reason of the first kind uses at most one arc behind the front, one of the second kind none,
since r and s count as arcs of the front. So the argument of L022 holds as it stands: 0 labels and 1 label of the
other type are tested by themselves, and for two or more it is enough to test n + 3 for n lines.

*An example that needs different X and Y.* Take the front `bababa` with a label b and the split ac ∣ bd. The arcs are
r, 1, 2, 3, 4, 5, 6. Take the lines "swap 2 and 4", "swap 3, not with the first label of the other type", "swap 3, not
with the last one". With one label and the blocks {r, 2}, {4, 6}, {3, label} no line applies: the first would swap
both r and s = 6. So these lines prove nothing. **An earlier form of this text knew the second reason for X = Y only,
and its program accepted them** (section 9).

In the tables of section 5 and in Theorems 1 to 5 it can happen in 191 lines that nothing but the second reason stops
the line, and in 42 of them, in Theorems 8, 10, 12, 14 and 16 to 19, s and r can then lie in two different swapped
blocks.

**In the proofs in words** this is said where it is needed: "or r and s would both be swapped", "Each of these keeps
…" and "and r and s are not both swapped".

**Which results occur.** With blocks of both types not every set of further arcs is possible, because blocks of
different types do not cross. The tables list the sets that occur in some pattern with at most three labels of the
other type. This is enough:

> **Lemma.** *Whatever a line can do to a word with more labels of the other type, it does to one with at most
> three: the swapped front arcs are the same; it is the same whether the first label, the last label and any label
> at all is swapped; and no arc of the row is swapped.*

*Proof.* Let there be more than three labels L₁, …, L_M of the other type, as arcs. If one other than L₁ and L_M is
swapped, keep one such label; there is still a label L_j with 1 < j < M to be removed. The two arcs next to L_j are
arcs of the row strictly between s and r; they are not swapped. Think of the blocks as regions of the disc. Pull the
region of L_j back from the arc L_j, and join the two arcs beside it along the circle. If L_j was a block by itself,
the two arcs were in one block already, and L_j just disappears. If not, the region of L_j stays connected and still
has its other arcs, and the regions of the two arcs beside it become one, or were one. No regions cross, and a region
that was not swapped has been joined to another that was not swapped. So this is a pattern with one label less, and
the swapped blocks have lost only L_j. Repeat. ∎

If labels are swapped, the set of labels that comes out depends on the word. Every set that is possible is listed:
each colour of the other type stays, is exchanged, or both; if the first or the last label is not swapped, at least
one label stays. If s is swapped, then for each colour that the first label can have after the swap case R is needed;
if no label is swapped and all labels have one colour, case R_L does as well. For r it is the same with the last
label, R′ and R_L′.

## 3. Why the theorems follow

**The reducer.** One block contains s, s + 2, …, r, and its colour is called a. By Lemma 7 of L021b, with Lemma N of
L022 if there is a new vertex, S contains a word that is constant on every block, different at the two ends of every
added edge, and such that the ring vertices joined to the new vertex do not show all four colours. The pairs that this
asks for are Lemma P of L022 for two vertices of the row block, and the table [PATHS] of the family for all others.
The rows of this table name the end piece, the first and the last five and the fives next to f₂ⱼ, and never the size;
why this is enough for every m is said in the proof of Lemma P.

**The plan.** Suppose a member appears in a minimal counterexample. The word that the reducer gives has one of the
fronts in the list of fronts, and a at s, s + 2, …, r. By the list it extends, which no word of S does, or it belongs
to a lemma. The lemmas are proved one after the other, and a result "Lemma n" always points to a smaller number: for a
word of the lemma and the pattern of Lemma 5 of L021 some line applies by the crossing test, and its result is a word
that extends or a word of an earlier lemma. So no word of any lemma is in S. ∎

*From m = 1 on.* If the theorem is asked for from m = 1 on only, every word has at least one label, so the empty set
of labels never has to be settled. Four tables of L022 were made for m = 0 as well (its Theorems 7, 9, 14 and 20); a
part of what is gained here for 363, 130, 366 and 491 comes from this. The sizes m = 0 left out of these four are
configurations 12, 27, 13 and 344. The tables for 572 and 367 leave out m = 0 as well, that is 27 once more and 14.
All of these keep the proofs that they have (13 that of Theorem 14 of L022).

## 4. Theorems 1 to 5 in words

In all five U = u and V = v are vertices of the end piece. The figures show the end piece with the first and the last
five of the row; **h is left out: it is joined to every vertex of the first line.** A vertex drawn long, like
`====x====`, is one vertex. Results are written as in section 2 of L022, those with case R_L as in section 1.

*Some printed results cannot occur.* For each line all results are printed that it has for some pattern to which it
applies, without asking whether a line before it applies too. In Lemma 3 of Theorem 5, for example, the second line is
used only if a chord goes from 3 to 5. It separates 4 from 2, so "with 2" does not occur there. A reader may pass over
such a result; it is right, but nothing needs it. By a program, for up to six labels of the other type, these are all:
Theorem 2, Lemma 2: with 6; Theorem 3, Lemma 2: with 6 and with 1, 6; Theorem 3, Lemma 4: with 56 and with 1, 56;
Theorem 3, Lemma 6: no other arc and with 8; Theorem 3, Lemma 8: with 8; Theorem 4, Lemma 2: with 4 and with 4, 8;
Theorem 4, Lemma 4: with 34 and with 34, 8; Theorem 5, Lemma 3: with 2; Theorem 5, Lemma 6: with 6.

### Theorem 1

**Theorem 1.** *Let m ≥ 1. The wheel whose rim consists of three sixes that follow each other and 2m fives does not
appear in a minimal counterexample.* Here s = 6. For m = 1 it is configuration 8.

<!-- BEGIN FIGURE 8 -->
```
  f₂ₘ-----v-------x-------u-------f₁
   \     /|\     /|\     /|\     /
    \   / | \   / | \   / | \   /
     \ /  |  \ /  |  \ /  |  \ /
      r---1---2---3---4---5---6
```
<!-- END FIGURE 8 -->

<!-- BEGIN END 8 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, 3, 4, u |
| u | h, x, 4, 5, 6, f₁ |
| h | v, x, u, f₁, …, f₂ₘ |
<!-- END END 8 -->

**The reducer** gives one colour to all even ring positions.

<!-- BEGIN REDUCER 8 -->
| the reducer gives | at |
|---|---|
| one colour | {2, 4, 6, 8, …, r} |
| different ends | – |
| new vertex joined to | – |
<!-- END REDUCER 8 -->

**The pairs** (section 3 of L022), but for those with a common neighbour in K and neighbours on the ring:

<!-- BEGIN PATHS 8 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 3, 6 | different | x, u | 4 | v |
| 1, s + 2j (j < m) | different | v, h, f₂ⱼ | x | f₂ⱼ₊₁ |
| 2, s + 2j | different | v, h, f₂ⱼ | x | 1 |
| 2, 4 | not adjacent | x | 3 | v |
| 2, 6 | not adjacent | x, u | 3 | v |
| 4, 6 | not adjacent | u | 5 | v |
| 2, s + 2j (j < m) | not adjacent | v, h, f₂ⱼ | x, u | 1, f₂ⱼ₊₁ |
| 2, s + 2j (j = m) | not adjacent | v | x | 1 |
| 4, s + 2j | not adjacent | x, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, 2 |
<!-- END PATHS 8 -->

**The fronts.** Colours are listed in the order v x u.

<!-- BEGIN FRONTS 8 -->
4 fronts always extend: `babaca` E cdb, `bacaba` E cbd, `bacaca` E cbd, `bacada` E cdb.

One front is left; by the set of labels:

- `bababa`: Lemma 1 for {b}; E* cdc for {c}, {bc}, {cd}, {bcd}; E* dcd for {d}, {bd}
<!-- END FRONTS 8 -->

**The lemma.**

<!-- BEGIN LEMMAS 8 -->
**Lemma 1.** `bababa`, all labels b, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 4, 5 and 6. If the block
of 6 meets neither r, 2, 4 nor the row, swap it: `bababc` R_L, hub b, dcd. Otherwise a chord goes from 6 to r, 2, 4 or
the row. It keeps 5 apart from the first label of the other type. Swap the block of 5: `babada` E cdb; with 1 `dabada`
E bdc; with 3 `badada` E dbc; with 1, 3 `dadada` E* bcb. ∎
<!-- END LEMMAS 8 -->

*In detail, as an example.* After the first swap position 6 has c, all labels are b and all other even positions a.
The hub gets b. Then v, x, u = d, c, d is proper: v sees a, b, a; x sees a, b, a; u sees a, b, c. The pair (U, V) =
(d, d) is not (a, c), so R_L applies. For m = 1 it reads: f₁ sees c and b on the ring and U = d, so it gets a; f₂ sees
b and a, so it can be c or d, and as V is d it gets c. For the second swap: a chord from 6 to r, 2, 4 or the row has 5
on one side and the first label on the other. The block of 5 may contain other labels than the first, which become d;
b stays among the labels, and so E* applies to `dadada` with b at both ends. (That the block of 6 must not meet r need
not be asked: 6 is s here, there is a label b, and a line that would swap both r and s is never used.)

### Theorem 2

**Theorem 2.** *Let m ≥ 1. The configuration with a hub of degree 3 + 2m, round which stand a six v, a vertex x of
degree 7, a six u and 2m fives, with three fives y, z, w behind x, does not appear in a minimal counterexample.* Here
s = 8. For m = 1 it is configuration 45.

<!-- BEGIN FIGURE 45 -->
```
  f₂ₘ-----v-------====x====-------u-------f₁
   \     /|\     /|       |\     /|\     /
    \   / | \   / |       | \   / | \   /
     \ /  |  \ /  |       |  \ /  |  \ /
      r---1---2---y-------z---6---7---8
              |  / \     / \  |
              | /   \   /   \ |
              |/     \ /     \|
              3-------w-------5
               \      |      /
                \     |     /
                 \    |    /
                  ====4====
```
<!-- END FIGURE 45 -->

<!-- BEGIN END 45 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, y, z, 6, u |
| u | h, x, 6, 7, 8, f₁ |
| y | x, 2, 3, w, z |
| z | x, y, w, 5, 6 |
| w | y, 3, 4, 5, z |
| h | v, x, u, f₁, …, f₂ₘ |
<!-- END END 45 -->

**The reducer.**

<!-- BEGIN REDUCER 45 -->
| the reducer gives | at |
|---|---|
| one colour | {2, 6, 8, 10, …, r} |
| different ends | 3–5 |
| new vertex joined to | – |
<!-- END REDUCER 45 -->

**The pairs:**

<!-- BEGIN PATHS 45 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 3, 6 | different | y, x | z | v |
| 3, 8 | different | y, x, u | z | v |
| 1, s + 2j (j < m) | different | v, h, f₂ⱼ | x | f₂ⱼ₊₁ |
| 3, s + 2j | different | y, x, h, f₂ⱼ | u, z | v, 2 |
| 2, 6 | not adjacent | x | y | v |
| 2, 8 | not adjacent | x, u | y | v |
| 6, 8 | not adjacent | u | 7 | v |
| 2, s + 2j (j < m) | not adjacent | v, h, f₂ⱼ | x, u | 1, f₂ⱼ₊₁ |
| 2, s + 2j (j = m) | not adjacent | v | x | 1 |
| 6, s + 2j | not adjacent | x, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, y |
<!-- END PATHS 45 -->

**The fronts.** Colours are listed in the order v x u y z w.

<!-- BEGIN FRONTS 45 -->
16 fronts always extend: `babacaca` E cdbcbd, `babacada` E cdbcbd, `babcdaba` E cbddca, `babcdaca` E cbddca,
`babcdada` E cdbcba, `bacabaca` E cdbbcd, `bacabada` E cdbbcd, `bacadaba` E cbddcb, `bacadaca` E cbddcb,
`bacadada` E dbcdcb, `bacbdaba` E cbddca, `bacbdaca` E cbddca, `bacbdada` E cdbbca, `bacdbaba` E cbddca,
`bacdbaca` E cbddca, `bacdbada` E cdbbca.

The other 2 fronts, by the set of labels:

- `babacaba`: Lemma 4 for {b}, {d}, {bd}; E* cdccbd for {c}, {bc}, {cd}, {bcd}
- `bacababa`: Lemma 3 for {b}; E* cdcbcd for {c}, {bc}, {cd}, {bcd}; Lemma 2 for {d}, {bd}
<!-- END FRONTS 45 -->

**The lemmas.** Lemmas 2 and 4 swap blocks of both types.

<!-- BEGIN LEMMAS 45 -->
**Lemma 1.** `bacacaba`, labels b, d, at least one d. *Proof.* Split ab ∣ cd; the arcs are r12, 3, 4, 5 and 678. If
the block of 4 does not meet the row, swap it: `bacbcaba` E* dcdbda; with r12 `abcbcaba` R′ dcdabd; with 678
`bacbcbab` R dcdbad. Otherwise a chord goes from 4 to the row, or r and s would both be swapped. Each of these keeps 3
apart from 5. Swap the block of 3: `badacaba` E cbdcdb. ∎

**Lemma 2.** `bacababa`, labels b, d, at least one d. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and
8. If the block of 5 meets neither 1, 3, 7 nor a label of the other type, swap it: `bacacaba` Lemma 1. Otherwise, if
the block of 7 meets neither 1, 3 nor 5, swap it: `bacabaca` E cdbbcd. Otherwise, if the block of 4 meets neither r,
2, 8 nor the row, swap it: `bacdbaba` E cbddca; with 6 `bacdbdba` E dbcdca. Otherwise chords go from 5 to 1, 3, 7 or a
label of the other type, and from 7 to 1, 3 or 5, and from 4 to r, 2, 8 or the row. They do not cross if their types
differ, and so they keep 6 and 7 apart from r, 2, 3, 8 and the row. Swap the blocks of 6 and 7 (both types): with 5
`bacacdca` E dcbbad; with 1, 5 `cacacdca` E dcbbad. ∎

**Lemma 3.** `bacababa`, all labels b, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8. If
the block of r meets neither 2, 6 nor the row, swap it: `bacababa` R_L′, hub b, cdcbcd; with 4 `bacdbaba` R_L′, hub b,
cdcbca. Otherwise, if the blocks of 1, 3 and 5 do not meet the last label of the other type, swap them: `cabacaba` E
bdccbd; with 7 `cabacaca` E* bdbcbd. Otherwise chords go from r to 2, 6 or the row (or r and s would both be swapped),
and from 1, 3 or 5 to the last label of the other type. They do not cross if their types differ, and so they keep 1
apart from 3, 5 and 7. Swap the block of 1: `cacababa` E bdcbcd. ∎

**Lemma 4.** `babacaba`, labels b, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 6, 7 and 8. If the
block of 7 meets neither 3 nor 5, swap it: `babacaca` E cdbcbd; with 1 `cabacaca` E* bdbcbd for {b}, {bc}, {bd},
{bcd}; Lemma 3 (b ↔ c) for {c}; Lemma 2 (b ↔ c) for {d}, {cd}. Otherwise a chord goes from 7 to 3 or 5. It keeps 5 and
6 apart from r, 2, 8 and the row. Swap the blocks of 5 and 6 (both types): with 4 `babdbdba` E dbcdac; with 7
`bababdca` E dcbdac; with 1, 7 `cababdca` E dcbdac; with 3, 7 `bacabdca` E dcbbad; with 1, 3, 7 `cacabdca` E dcbbad. ∎
<!-- END LEMMAS 45 -->

### Theorem 3

**Theorem 3.** *Let m ≥ 1. The configuration with a hub of degree 3 + 2m, round which stand a six v, a vertex x of
degree 8, a six u and 2m fives, with three fives y, z, w behind x, does not appear in a minimal counterexample.* Here
s = 9. For m = 1 it is configuration 349.

<!-- BEGIN FIGURE 349 -->
```
  f₂ₘ-----v-------========x========-------u-------f₁
   \     /|\     /|       |       |\     /|\     /
    \   / | \   / |       |       | \   / | \   /
     \ /  |  \ /  |       |       |  \ /  |  \ /
      r---1---2---y-------z-------w---7---8---9
               \  |\     / \     /|  /
                \ | \   /   \   / | /
                 \|  \ /     \ /  |/
                  3---4-------5---6
```
<!-- END FIGURE 349 -->

<!-- BEGIN END 349 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, 1, 2, x |
| x | h, v, 2, y, z, w, 7, u |
| u | h, x, 7, 8, 9, f₁ |
| y | x, 2, 3, 4, z |
| z | x, y, 4, 5, w |
| w | x, z, 5, 6, 7 |
| h | v, x, u, f₁, …, f₂ₘ |
<!-- END END 349 -->

**The reducer.**

<!-- BEGIN REDUCER 349 -->
| the reducer gives | at |
|---|---|
| one colour | {2, 7, 9, 11, …, r} and {3, 6} |
| different ends | – |
| new vertex joined to | – |
<!-- END REDUCER 349 -->

**The pairs:**

<!-- BEGIN PATHS 349 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 2, 6 | different | x, w | y | v |
| 3, 7 | different | y, x | z | v |
| 3, 9 | different | y, x, u | z | v |
| 4, 6 | different | z, w | 5 | v |
| 6, 9 | different | w, x, u | 7 | v |
| 1, s + 2j (j < m) | different | v, h, f₂ⱼ | x | f₂ⱼ₊₁ |
| 3, s + 2j | different | y, x, h, f₂ⱼ | u, z | v, 2 |
| 6, s + 2j | different | w, x, h, f₂ⱼ | u, 7 | v, y |
| 2, 7 | not adjacent | x | y | v |
| 2, 9 | not adjacent | x, u | y | v |
| 3, 6 | not adjacent | y, x, w | z, 4 | v, u |
| 7, 9 | not adjacent | u | 8 | v |
| 2, s + 2j (j < m) | not adjacent | v, h, f₂ⱼ | x, u | 1, f₂ⱼ₊₁ |
| 2, s + 2j (j = m) | not adjacent | v | x | 1 |
| 7, s + 2j | not adjacent | x, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, y |
<!-- END PATHS 349 -->

**The fronts.** Colours are listed in the order v x u y z w.

<!-- BEGIN FRONTS 349 -->
21 fronts always extend: `babacbaca` E dcbdbd, `babacbada` E dcbdbd, `babcabaca` E dcbdbd, `babcabada` E dcbdbd,
`babcdbaba` E cbddac, `babcdbaca` E cbddac, `babcdbada` E dbcdac, `bacabcaba` E cbddcd, `bacabcaca` E cbddcd,
`bacabcada` E dbcdcd, `bacadcaca` E cdbbcb, `bacadcada` E cdbbcb, `bacbacaba` E cbddcd, `bacbacaca` E cbddcd,
`bacbacada` E dbcdcd, `bacbdcaca` E dcbdab, `bacbdcada` E dcbdab, `bacdacaca` E cdbbcb, `bacdacada` E cdbbcb,
`bacdbcaca` E dcbbad, `bacdbcada` E dcbbad.

The other 6 fronts, by the set of labels:

- `babacbaba`: Lemma 1 for {b}, {c}, {bc}; E* dcddbd for {d}, {bd}, {cd}, {bcd}
- `babcababa`: Lemma 2 for {b}, {c}, {bc}; E* dcddbd for {d}, {bd}, {cd}, {bcd}
- `bacadcaba`: Lemma 8 for {b}; E* cdcbcb for {c}, {bc}, {cd}, {bcd}; Lemma 7 for {d}, {bd}
- `bacbdcaba`: Lemma 3 for {b}, {c}, {bc}; E* dcddab for {d}, {bd}, {cd}, {bcd}
- `bacdacaba`: Lemma 6 for {b}; E* cdcbcb for {c}, {bc}, {cd}, {bcd}; Lemma 5 for {d}, {bd}
- `bacdbcaba`: Lemma 4 for {b}, {c}, {bc}; E* dcdbad for {d}, {bd}, {cd}, {bcd}
<!-- END FRONTS 349 -->

**The lemmas.**

<!-- BEGIN LEMMAS 349 -->
**Lemma 1.** `babacbaba`, labels b, c, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 56, 7, 8 and 9. If
the block of 4 meets neither r, 7, 9 nor the row, swap it: `babdcbaba` E cbdcad; with 2 `bdbdcbaba` E cbdcad.
Otherwise a chord goes from 4 to r, 7, 9 or the row. It keeps 1 apart from 56. Swap the block of 1: `cabacbaba` E
bcddbd; with 3 `cacacbaba` E bcddbd; with 8 `cabacbaca` E bcddbd; with 3, 8 `cacacbaca` E bcddbd. ∎

**Lemma 2.** `babcababa`, labels b, c, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 34, 5, 6, 7, 8 and 9. If
the block of 5 meets neither r, 2, 9 nor the row, swap it: `babcdbaba` E cbddac; with 7 `babcdbdba` E dbcdac.
Otherwise a chord goes from 5 to r, 2, 9 or the row. It keeps 34 apart from 8. Swap the block of 34: `bacbababa` E
cbddcd; with 1 `cacbababa` E dbcdcd; with 6 `bacbacaba` E cbddcd; with 1, 6 `cacbacaba` E dbcdcd. ∎

**Lemma 3.** `bacbdcaba`, labels b, c, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 34, 5, 6, 7, 8 and 9. If
the block of 5 meets neither r, 7, 9 nor the row, swap it: `bacbacaba` E cbddcd; with 2 `bdcbacaba` E cbdacd.
Otherwise a chord goes from 5 to r, 7, 9 or the row. It keeps 1 apart from 6. Swap the block of 1: `cacbdcaba` E
bcddab; with 34 `cabcdcaba` E bcddab; with 8 `cacbdcaca` E bcddab; with 34, 8 `cabcdcaca` E bcddab. ∎

**Lemma 4.** `bacdbcaba`, labels b, c, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 56, 7, 8 and 9. If
the block of 4 meets neither r, 2, 9 nor the row, swap it: `bacabcaba` E cbddcd; with 7 `bacabcdba` E dbcdca.
Otherwise a chord goes from 4 to r, 2, 9 or the row. It keeps 3 apart from 8. Swap the block of 3: `babdbcaba` E
cbdcad; with 1 `cabdbcaba` E dbccad; with 56 `babdcbaba` E cbdcad; with 1, 56 `cabdcbaba` E dbccad. ∎

**Lemma 5.** `bacdacaba`, labels b, d, at least one d. *Proof.* Split ab ∣ cd; the arcs are r12, 34, 5, 6 and 789. If
the block of r12 meets neither 5 nor the row, swap it: `abcdacaba` R′ dcdabd. Otherwise a chord goes from r12 to 5 or
the row, or r and s would both be swapped. Each of these keeps 34 apart from the last label of the other type. Swap
the block of 34: `badcacaba` E* dcdbdb; with 6 `badcadaba` E* dcdbdb. ∎

**Lemma 6.** `bacdacaba`, all labels b, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 45, 6, 7, 8 and 9. If
the block of 1 meets neither 3 nor 6, swap it: `cacdacaba` E bdcbcb; with 8 `cacdacaca` E* bdbbcb for {b}, {bc}; Lemma
2 (b, c, d → d, b, c) for {c}. Otherwise, if the blocks of 3 and 6 do not meet the last label of the other type, swap
them: `babdababa` Lemma 2 (c ↔ d) for {b}; E* cdccbc for {bc}; with 1 `cabdababa` E bdccbc; with 8 `babdabaca` E
cdbcbc; with 1, 8 `cabdabaca` E* bdbcbc. Otherwise chords go from 1 to 3 or 6, and from 3 or 6 to the last label of
the other type. They do not cross if their types differ, and so they keep r apart from 2, 7 and the row, and r and s
are not both swapped. Swap the block of r: `bacdacaba` R_L′, hub b, cdcbcb; with 45 `bacadcaba` R_L′, hub b, cdcbcb. ∎

**Lemma 7.** `bacadcaba`, labels b, d, at least one d. *Proof.* Split ab ∣ cd; the arcs are r12, 3, 4, 56 and 789. If
the block of 789 meets neither 4 nor the row, swap it: `bacadcbab` R dcddba. Otherwise a chord goes from 789 to 4 or
the row, or r and s would both be swapped. Each of these keeps 56 apart from the first label of the other type. Swap
the block of 56: `bacacdaba` E* dcdbdb; with 3 `badacdaba` E* dcdbdb. ∎

**Lemma 8.** `bacadcaba`, all labels b, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 45, 6, 7, 8 and 9. If
the blocks of 3 and 6 do not meet the last label of the other type, swap them: `babadbaba` Lemma 1 (c ↔ d) for {b}; E*
cdccbc for {bc}; with 1 `cabadbaba` E bdccbc; with 8 `babadbaca` E cdbcbc; with 1, 8 `cabadbaca` E* bdbcbc. Otherwise,
if the block of 1 meets neither 3 nor 6, swap it: `cacadcaba` E bdcbcb; with 8 `cacadcaca` E* bdbbcb for {b}, {bc};
Lemma 1 (b, c, d → d, b, c) for {c}. Otherwise chords go from 3 or 6 to the last label of the other type, and from 1
to 3 or 6. They do not cross if their types differ, and so they keep r apart from 2, 7 and the row, and r and s are
not both swapped. Swap the block of r: `bacadcaba` R_L′, hub b, cdcbcb; with 45 `bacdacaba` R_L′, hub b, cdcbcb. ∎
<!-- END LEMMAS 349 -->

### Theorem 4

**Theorem 4.** *Let m ≥ 1. The configuration with a hub of degree 3 + 2m, round which stand a vertex v of degree 8,
two sixes x, u and 2m fives, with three fives y, z, w behind v, does not appear in a minimal counterexample.* Here s =
9. For m = 1 it is configuration 350.

<!-- BEGIN FIGURE 350 -->
```
  f₂ₘ-----========v========-------x-------u-------f₁
   \     /|       |       |\     /|\     /|\     /
    \   / |       |       | \   / | \   / | \   /
     \ /  |       |       |  \ /  |  \ /  |  \ /
      r---y-------z-------w---5---6---7---8---9
       \  |\     / \     /|  /
        \ | \   /   \   / | /
         \|  \ /     \ /  |/
          1---2-------3---4
```
<!-- END FIGURE 350 -->

<!-- BEGIN END 350 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, y, z, w, 5, x |
| x | h, v, 5, 6, 7, u |
| u | h, x, 7, 8, 9, f₁ |
| y | v, r, 1, 2, z |
| z | v, y, 2, 3, w |
| w | v, z, 3, 4, 5 |
| h | v, x, u, f₁, …, f₂ₘ |
<!-- END END 350 -->

**The reducer.**

<!-- BEGIN REDUCER 350 -->
| the reducer gives | at |
|---|---|
| one colour | {1, 4} and {5, 7, 9, 11, …, r} |
| different ends | – |
| new vertex joined to | – |
<!-- END REDUCER 350 -->

**The pairs:**

<!-- BEGIN PATHS 350 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1, 5 | different | y, v | z | x |
| 1, 7 | different | y, v, x | z | u |
| 1, 9 | different | y, v, h, f₁ | x, u | f₂ₘ, r |
| 2, 4 | different | z, w | 3 | v |
| 4, 7 | different | w, v, x | 5 | u |
| 4, 9 | different | w, v, x, u | 5, 7 | y, z |
| 6, 9 | different | x, u | 7 | v |
| 1, s + 2j (j < m) | different | y, v, h, f₂ⱼ | x, u | f₂ⱼ₊₁, f₂ₘ |
| 4, s + 2j | different | w, v, h, f₂ⱼ | x, u | y, z |
| 1, 4 | not adjacent | y, v, w | z, 2 | x, u |
| 5, 7 | not adjacent | x | 6 | v |
| 5, 9 | not adjacent | x, u | 6 | v |
| 7, 9 | not adjacent | u | 8 | v |
| 5, s + 2j | not adjacent | v, h, f₂ⱼ | x, u | y, z |
| 7, s + 2j | not adjacent | x, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, y |
<!-- END PATHS 350 -->

**The fronts.** Colours are listed in the order v x u y z w.

<!-- BEGIN FRONTS 350 -->
21 fronts always extend: `bacbabaca` E cdbdbd, `bacbabada` E cdbdbd, `bacbacaba` E cbddbd, `bacbacaca` E cbddbd,
`bacbacada` E cdbdbd, `bacbadaba` E cbddbd, `bacbadaca` E cbddbd, `bcababaca` E cdbdbd, `bcababada` E cdbdbd,
`bcabacaba` E cbddbd, `bcabacaca` E cbddbd, `bcabacada` E cdbdbd, `bcabadaba` E cbddbd, `bcabadaca` E cbddbd,
`bcdbababa` E bcddac, `bcdbabaca` E bcddac, `bcdbabada` E bdcdac, `bcdbacaba` E bdcdac, `bcdbacada` E bdcdac,
`bcdbadaba` E bcddac, `bcdbadaca` E bcddac.

The other 6 fronts, by the set of labels:

- `bacbababa`: Lemma 1 for {b}, {d}, {bd}; E* cdcdbd for {c}, {bc}, {cd}, {bcd}
- `bacbadada`: Lemma 5 for {b}, {bd}; E* cbcdbd for {c}, {bc}, {cd}, {bcd}; Lemma 6 for {d}
- `bcabababa`: Lemma 2 for {b}, {d}, {bd}; E* cdcdbd for {c}, {bc}, {cd}, {bcd}
- `bcabadada`: Lemma 7 for {b}, {bd}; E* cbcdbd for {c}, {bc}, {cd}, {bcd}; Lemma 8 for {d}
- `bcdbacaca`: E* bdbdac for {b}, {bc}, {bd}, {bcd}; Lemma 3 for {c}, {d}, {cd}
- `bcdbadada`: E* bcbdac for {b}, {bc}, {bd}, {bcd}; Lemma 4 for {c}, {d}, {cd}
<!-- END FRONTS 350 -->

**The lemmas.**

<!-- BEGIN LEMMAS 350 -->
**Lemma 1.** `bacbababa`, labels b, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 34, 5, 6, 7, 8 and 9. If
the block of 5 meets neither r, 2, 7, 9 nor the row, swap it: `bacbdbaba` E bcdcda. Otherwise a chord goes from 5 to
r, 2, 7, 9 or the row. It keeps 6 apart from 34. Swap the block of 6: `bacbacaba` E cbddbd; with 1 `cacbacaba` E
cbddbd; with 8 `bacbacaca` E cbddbd; with 1, 8 `cacbacaca` E cbddbd. ∎

**Lemma 2.** `bcabababa`, labels b, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 12, 3, 4, 5, 6, 7, 8 and 9. If
the block of 3 meets neither r, 7, 9 nor the row, swap it: `bcdbababa` E bcddac; with 5 `bcdbdbaba` E bcddac.
Otherwise a chord goes from 3 to r, 7, 9 or the row. It keeps 12 apart from 6. Swap the block of 12: `cbabababa` E
bcddcd; with 4 `cbacababa` E bcddcd; with 8 `cbababaca` E bcddcd; with 4, 8 `cbacabaca` E bcddcd. ∎

**Lemma 3.** `bcdbacaca`, labels c, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 12, 3, 4, 5, 6, 7, 8 and 9. If
the block of 5 meets neither r, 3, 7, 9 nor the row, swap it: `bcdbdcaca` E cbddba. Otherwise a chord goes from 5 to
r, 3, 7, 9 or the row. It keeps 6 apart from 4. Swap the block of 6: `bcdbabaca` E bcddac; with 12 `cbdbabaca` E
bcddac; with 8 `bcdbababa` E bcddac; with 12, 8 `cbdbababa` E bcddac. ∎

**Lemma 4.** `bcdbadada`, labels c, d, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 34, 5, 6, 7, 8 and 9. If
the block of 2 meets neither r, 7, 9 nor the row, swap it: `badbadada` E dbccbc; with 5 `badbcdada` E dbccba.
Otherwise a chord goes from 2 to r, 7, 9 or the row. It keeps 1 apart from 6. Swap the block of 1: `dcdbadada` E
dbcbac; with 34 `dcbdadada` E dbcbac; with 8 `dcdbadaba` E dbcbac; with 34, 8 `dcbdadaba` E dbcbac. ∎

**Lemma 5.** `bacbadada`, labels b, d, at least one b. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 34 and 56789. If
the block of 56789 meets neither 2 nor the row, swap it: `bacbdadad` R bcbcda. Otherwise a chord goes from 56789 to 2
or the row, or r and s would both be swapped. Each of these keeps 34 apart from the first label of the other type.
Swap the block of 34: `babcadada` E* bcbdcd; with 1 `cabcadada` E* bcbdcd. ∎

**Lemma 6.** `bacbadada`, all labels d, m ≥ 1. *Proof.* Split ab ∣ cd; the arcs are r12, 3, 45, 6, 7, 8 and 9. If the
block of r12 meets neither 45, 7 nor the row, swap it: `abcbadada` R_L′, hub d, cbcdad. Otherwise a chord goes from
r12 to 45, 7 or the row, or r and s would both be swapped. Each of these keeps 3 apart from the last label of the
other type. Swap the block of 3: `badbadada` E dbccbc; with 6 `badbacada` E dbccbc; with 8 `badbadaca` E dcbcbc; with
6, 8 `badbacaca` E* dbdcbc. ∎

**Lemma 7.** `bcabadada`, labels b, d, at least one b. *Proof.* Split ad ∣ bc; the arcs are r, 12, 3, 4 and 56789. If
the block of r meets neither 3 nor the row, swap it: `bcabadada` R′ bcbadc. Otherwise a chord goes from r to 3 or the
row, or r and s would both be swapped. Each of these keeps 12 apart from the last label of the other type. Swap the
block of 12: `cbabadada` E* bcbdcd; with 4 `cbacadada` E* bcbdcd. ∎

**Lemma 8.** `bcabadada`, all labels d, m ≥ 1. *Proof.* Split ab ∣ cd; the arcs are r1, 2, 345, 6, 7, 8 and 9. If the
block of r1 meets neither 345, 7 nor the row, swap it: `acabadada` R_L′, hub d, cbcdbd. Otherwise a chord goes from r1
to 345, 7 or the row, or r and s would both be swapped. Each of these keeps 2 apart from the last label of the other
type. Swap the block of 2: `bdabadada` E dbccbc; with 6 `bdabacada` E dbccbc; with 8 `bdabadaca` E dcbcbc; with 6, 8
`bdabacaca` E* dbdcbc. ∎
<!-- END LEMMAS 350 -->

### Theorem 5

**Theorem 5.** *Let m ≥ 1. The configuration with a hub of degree 3 + 2m, round which stand a vertex v of degree 8,
two sixes x, u and 2m fives, and behind v two sixes y, w with a five z between them and two fives t, q behind z, does
not appear in a minimal counterexample.* Here s = 10. For m = 1 it is configuration 392.

<!-- BEGIN FIGURE 392 -->
```
  f₂ₘ-----========v========-------x-------u-------f₁
   \     /|       |       |\     /|\     /|\     /
    \   / |       |       | \   / | \   / | \   /
     \ /  |       |       |  \ /  |  \ /  |  \ /
      r---y-------z-------w---6---7---8---9---10
      |  /|\     / \     /|\  |
      | / | \   /   \   / | \ |
      |/  |  \ /     \ /  |  \|
      1---2---t-------q---4---5
           \  |       |  /
            \ |       | /
             \|       |/
              ====3====
```
<!-- END FIGURE 392 -->

<!-- BEGIN END 392 -->
| vertex | neighbours in cyclic order |
|---|---|
| v | h, f₂ₘ, r, y, z, w, 6, x |
| x | h, v, 6, 7, 8, u |
| u | h, x, 8, 9, 10, f₁ |
| y | v, r, 1, 2, t, z |
| z | v, y, t, q, w |
| w | v, z, q, 4, 5, 6 |
| t | y, 2, 3, q, z |
| q | z, t, 3, 4, w |
| h | v, x, u, f₁, …, f₂ₘ |
<!-- END END 392 -->

**The reducer.** Only the row block and three added edges between 1, 3 and 5; so 1, 3 and 5 have three different
colours.

<!-- BEGIN REDUCER 392 -->
| the reducer gives | at |
|---|---|
| one colour | {6, 8, 10, 12, …, r} |
| different ends | 1–3, 3–5, 1–5 |
| new vertex joined to | – |
<!-- END REDUCER 392 -->

**The pairs:**

<!-- BEGIN PATHS 392 -->
| pair | images | path between them | on one side | on the other side |
|---|---|---|---|---|
| 1, 3 | different | y, t | 2 | v |
| 1, 5 | different | y, v, w | z | x |
| 1, 6 | different | y, v | z | x |
| 1, 8 | different | y, v, x | z | u |
| 1, 10 | different | y, v, h, f₁ | x, u | f₂ₘ, r |
| 3, 5 | different | q, w | 4 | v |
| 5, 8 | different | w, v, x | 6 | u |
| 5, 10 | different | w, v, x, u | 6, 8 | y, z |
| 7, 10 | different | x, u | 8 | v |
| 1, s + 2j (j < m) | different | y, v, h, f₂ⱼ | x, u | f₂ⱼ₊₁, f₂ₘ |
| 5, s + 2j | different | w, v, h, f₂ⱼ | x, u | y, z |
| 6, 8 | not adjacent | x | 7 | v |
| 6, 10 | not adjacent | x, u | 7 | v |
| 8, 10 | not adjacent | u | 9 | v |
| 6, s + 2j | not adjacent | v, h, f₂ⱼ | x, u | y, z |
| 8, s + 2j | not adjacent | x, h, f₂ⱼ | u, f₂ⱼ₋₁ | v, y |
<!-- END PATHS 392 -->

**The fronts.** Colours are listed in the order v x u y z w t q.

<!-- BEGIN FRONTS 392 -->
62 fronts always extend: `bacadababa` E bcdcacbd, `bacadabaca` E bcdcacbd, `bacadabada` E bdccacbd,
`bacadacaba` E bdccacbd, `bacadacaca` E cbddabbd, `bacadacada` E bdccacbd, `bacadadaba` E bcdcacbd,
`bacadadaca` E bcdcacbd, `bacadadada` E dbccabbd, `bacbdababa` E bcdcacbd, `bacbdabaca` E bcdcacbd,
`bacbdabada` E bdccacbd, `bacbdacaba` E bdccacbd, `bacbdacada` E bdccacbd, `bacbdadaba` E bcdcacbd,
`bacbdadaca` E bcdcacbd, `bacbdadada` E dbccacbd, `bcabcababa` E bcddadbc, `bcabcabaca` E bcddadbc,
`bcabcabada` E bdcdadbc, `bcabcacaba` E bdcdadbc, `bcabcacaca` E cbddadbc, `bcabcacada` E bdcdadbc,
`bcabcadaba` E bcddadbc, `bcabcadaca` E bcddadbc, `bcabdababa` E bcddacbd, `bcabdabaca` E bcddacbd,
`bcabdabada` E bdcdacbd, `bcabdacaba` E bdcdacbd, `bcabdacada` E bdcdacbd, `bcabdadaba` E bcddacbd,
`bcabdadaca` E bcddacbd, `bcacdabaca` E cdbdabbd, `bcacdabada` E cdbdabbd, `bcacdacaba` E cbddabbd,
`bcacdacaca` E cbddabbd, `bcacdacada` E cdbdabbd, `bcacdadaba` E cbddabbd, `bcacdadaca` E cbddabbd,
`bcadcabaca` E cdbdabbc, `bcadcabada` E cdbdabbc, `bcadcacaba` E cbddabbc, `bcadcacaca` E cbddabbc,
`bcadcacada` E cdbdabbc, `bcadcadaba` E cbddabbc, `bcadcadaca` E cbddabbc, `bcdacababa` E bcddadbc,
`bcdacabaca` E bcddadbc, `bcdacabada` E bdcdadbc, `bcdacacaba` E bdcdadbc, `bcdacacaca` E cbddabbc,
`bcdacacada` E bdcdadbc, `bcdacadaba` E bcddadbc, `bcdacadaca` E bcddadbc, `bcdbcababa` E bcddadbc,
`bcdbcabaca` E bcddadbc, `bcdbcabada` E bdcdadbc, `bcdbcacaba` E bdcdadbc, `bcdbcacaca` E cbddadbc,
`bcdbcacada` E bdcdadbc, `bcdbcadaba` E bcddadbc, `bcdbcadaca` E bcddadbc.

The other 10 fronts, by the set of labels:

- `bacbdacaca`: E* bdbcacbd for {b}, {bc}, {bd}, {bcd}; Lemma 1 for {c}; E* dbdcacbd for {d}, {cd}
- `bcabcadada`: E* bcbdadbc for {b}, {bc}, {bd}, {bcd}; E* cbcdadbc for {c}, {cd}; Lemma 4 for {d}
- `bcabdacaca`: E* bdbdacbd for {b}, {bc}, {bd}, {bcd}; Lemma 16 for {c}, {d}, {cd}
- `bcabdadada`: E* bcbdacbd for {b}, {bc}, {bd}, {bcd}; Lemma 17 for {c}, {cd}; Lemma 5 for {d}
- `bcacdababa`: Lemma 7 for {b}, {d}, {bd}; E* cdcdabbd for {c}, {bc}, {cd}, {bcd}
- `bcacdadada`: Lemma 8 for {b}, {d}, {bd}; E* cbcdabbd for {c}, {bc}, {cd}, {bcd}
- `bcadcababa`: Lemma 10 for {b}; E* cdcdabbc for {c}, {bc}, {cd}, {bcd}; Lemma 9 for {d}, {bd}
- `bcadcadada`: Lemma 11 for {b}, {d}, {bd}; E* cbcdabbc for {c}, {bc}, {cd}, {bcd}
- `bcdacadada`: E* bcbdadbc for {b}, {bc}, {bd}, {bcd}; E* cbcdabbc for {c}, {cd}; Lemma 14 for {d}
- `bcdbcadada`: E* bcbdadbc for {b}, {bc}, {bd}, {bcd}; E* cbcdadbc for {c}, {cd}; Lemma 15 for {d}
<!-- END FRONTS 392 -->

**The lemmas.** Case R_L or R_L′ occurs in six of the 17.

<!-- BEGIN LEMMAS 392 -->
**Lemma 1.** `bacbdacaca`, all labels c, m ≥ 1. *Proof.* Split ab ∣ cd; the arcs are r12, 3, 4, 5, 6, 7, 8, 9 and 10.
If the blocks of 3 and 5 do not meet the last label of the other type, swap them: `badbcacaca` E cbddadbc; with 7
`badbcadaca` E bcdcadbc; with 9 `badbcacada` E bdccadbc; with 7, 9 `badbcadada` E* cbcdadbc. Otherwise a chord goes
from 3 or 5 to the last label of the other type. It keeps r12 apart from 6, 8 and the row, and r and s are not both
swapped. Swap the block of r12: `abcbdacaca` R_L′, hub c, dbdcbcad; with 4 `abcadacaca` R_L′, hub c, dbdcacdb. ∎

**Lemma 2.** `bacdcababa`, labels b, d, at least one d. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5, 6, 7,
8, 9 and 10. If the block of 4 meets neither r, 6, 8, 10 nor the row, swap it: `bacacababa` E bcdcaddb; with 2
`bdcacababa` E* dcdcabbd. Otherwise a chord goes from 4 to r, 6, 8, 10 or the row. It keeps 1 and 3 apart from 5. Swap
the blocks of 1 and 3: `cabdcababa` E* dcdbabdc for {d}, {bd}; E* cdcbabdc for {cd}, {bcd}; with 7 `cabdcacaba` E
cbdbabdc; with 9 `cabdcabaca` E cdbbabdc; with 7, 9 `cabdcacaca` E cbdbabdc. ∎

**Lemma 3.** `bacdcadada`, labels b, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 1, 2, 3, 4, 5 and 6.7.8.9.10.
If the block of 3 does not meet 5, swap it: `babdcadada` E dbccabdc; with 1 `cabdcadada` E dbcbabdc. Otherwise a chord
goes from 3 to 5. It keeps 4 apart from r, 6.7.8.9.10 and the row. Swap the block of 4: `bacacadada` E dbccabbd; with
2 `bdcacadada` E dbccabbd. ∎

**Lemma 4.** `bcabcadada`, all labels d, m ≥ 1. *Proof.* Split ab ∣ cd; the arcs are r1, 2, 34, 5, 6, 7, 8, 9 and 10.
If the blocks of 2 and 5 do not meet the last label of the other type, swap them: `bdabdadada` E dbccacbd; with 7
`bdabdacada` E bdccacbd; with 9 `bdabdadaca` E bcdcacbd; with 7, 9 `bdabdacaca` E* dbdcacbd. Otherwise a chord goes
from 2 or 5 to the last label of the other type. It keeps r1 apart from 6, 8 and the row, and r and s are not both
swapped. Swap the block of r1: `acabcadada` R_L′, hub d, cbcdadbc; with 34 `acbacadada` R_L′, hub d, cbcdbdac. ∎

**Lemma 5.** `bcabdadada`, all labels d, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 23, 45, 6, 7, 8, 9 and 10.
If the blocks of 1 and 45 do not meet the last label of the other type, swap them: `dcadbadada` E dbcbacdb; with 7
`dcadbabada` E dcbbacdb; with 9 `dcadbadaba` E dbcbacdb; with 7, 9 `dcadbababa` E* dcdbacdb. Otherwise a chord goes
from 1 or 45 to the last label of the other type. It keeps r apart from 6, 8 and the row, and r and s are not both
swapped. Swap the block of r: `bcabdadada` R_L′, hub d, bcbdacbd; with 23 `bacbdadada` R_L′, hub d, bcbdacbd. ∎

**Lemma 6.** `bcacbababa`, labels b, d, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 12, 3, 45, 6, 7, 8, 9 and 10.
If the block of 12 does not meet 45, swap it: `cbacbababa` E bcddadcb; with 7 `cbacbacaba` E bdcdadcb; with 9
`cbacbabaca` E bcddadcb; with 7, 9 `cbacbacaca` E cbddadcb. Otherwise a chord goes from 12 to 45. It keeps 3 apart
from r, 8, 10 and the row. Swap the block of 3: `bcdcbababa` E bcddcdab; with 6 `bcdcbdbaba` E bcddcaab. ∎

**Lemma 7.** `bcacdababa`, labels b, d, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 234, 5, 6, 7, 8, 9 and 10.
If the block of 5 meets neither 1, 7 nor 9, swap it: `bcacbababa` Lemma 6. Otherwise, if the block of 7 meets neither
1, 5 nor 9, swap it: `bcacdadaba` E cbddabbd. Otherwise, if the block of 6 meets neither r, 234, 8, 10 nor the row,
swap it: `bcacdcbaba` E bdcdcabd. Otherwise chords go from 5 to 1, 7 or 9, and from 7 to 1, 5 or 9, and from 6 to r,
234, 8, 10 or the row. They do not cross if their types differ, and so they keep 234 apart from r, 6, 8, 10 and the
row. Swap the block of 234: `bacadababa` E bcdcacbd. ∎

**Lemma 8.** `bcacdadada`, labels b, d, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 234, 5, 6, 7, 8, 9 and 10.
If the block of 234 meets neither r, 8, 10 nor the row, swap it: `bacadadada` E dbccabbd; with 6 `bacadcdada` E
dbccabbd. Otherwise, if the block of 7 meets neither 1 nor 5, swap it: `bcacdabada` E cdbdabbd; with 9 `bcacdababa`
Lemma 7. Otherwise chords go from 234 to r, 8, 10 or the row, and from 7 to 1 or 5. They do not cross if their types
differ, and so they keep 1 and 6 apart from 234, 5, 8, 10 and the row. Swap the blocks of 1 and 6 (both types):
`dcacdcdada` E dbcbcadb; with 9 `dcacdcdaba` E dbcbcadb. ∎

**Lemma 9.** `bcadcababa`, labels b, d, at least one d. *Proof.* Split ac ∣ bd; the arcs are r, 1, 23, 4, 56, 7, 8, 9
and 10. If the block of 23 meets neither r, 56, 8, 10 nor the row, swap it: `bacdcababa` Lemma 2. Otherwise a chord
goes from 23 to r, 56, 8, 10 or the row. It keeps 1 apart from 4. Swap the block of 1: `dcadcababa` E* dcdbabdc for
{d}, {bd}; Lemma 4 (b ↔ d) for {b}; with 7 `dcadcadaba` E cbdbabdc; with 9 `dcadcabada` E cdbbabdc; with 7, 9
`dcadcadada` E dbcbabdc. ∎

**Lemma 10.** `bcadcababa`, all labels b, m ≥ 1. *Proof.* Split ad ∣ bc; the arcs are r, 12, 34, 5, 6, 7, 8, 9 and 10.
If the blocks of 12 and 5 do not meet the last label of the other type, swap them: `cbadbababa` E bcddaccb; with 7
`cbadbacaba` E bdcdaccb; with 9 `cbadbabaca` E bcddaccb; with 7, 9 `cbadbacaca` E* bdbdaccb. Otherwise a chord goes
from 12 or 5 to the last label of the other type. It keeps r apart from 6, 8 and the row, and r and s are not both
swapped. Swap the block of r: `bcadcababa` R_L′, hub b, cdcadbbc; with 34 `bcdacababa` R_L′, hub b, cdcadbbc. ∎

**Lemma 11.** `bcadcadada`, labels b, d, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 23, 4, 56, 7, 8, 9 and 10.
If the block of 23 meets neither r, 56, 8, 10 nor the row, swap it: `bacdcadada` Lemma 3. Otherwise a chord goes from
23 to r, 56, 8, 10 or the row. It keeps 4 apart from 1. Swap the block of 4: `bcabcadada` E* bcbdadbc for {b}, {bd};
Lemma 4 for {d}; with 7 `bcabcabada` E bdcdadbc; with 9 `bcabcadaba` E bcddadbc; with 7, 9 `bcabcababa` E bcddadbc. ∎

**Lemma 12.** `bcbadacaca`, labels c, d, m ≥ 1. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 4, 5 and 6.7.8.9.10.
If the block of 5 does not meet 1, swap it: `bcbabacaca` E cbddbdac; with 3 `bcdabacaca` E cbddadbc. Otherwise a chord
goes from 5 to 1. It keeps 2 apart from r, 6.7.8.9.10 and the row. Swap the block of 2: `babadacaca` E cbddabcd; with
4 `babcdacaca` E cbddabcd. ∎

**Lemma 13.** `bcbadadada`, labels c, d, at least one c. *Proof.* Split ac ∣ bd; the arcs are r, 1, 2, 3, 4, 5, 6, 7,
8, 9 and 10. If the block of 2 meets neither r, 6, 8, 10 nor the row, swap it: `babadadada` E dbccabdc; with 4
`babcdadada` E* cbcdabcd. Otherwise a chord goes from 2 to r, 6, 8, 10 or the row. It keeps 3 and 5 apart from 1. Swap
the blocks of 3 and 5: `bcdabadada` E* cbcdadbc for {c}, {cd}; E* bcbdadbc for {bc}, {bcd}; with 7 `bcdababada` E
bdcdadbc; with 9 `bcdabadaba` E bcddadbc; with 7, 9 `bcdabababa` E bcddadbc. ∎

**Lemma 14.** `bcdacadada`, all labels d, m ≥ 1. *Proof.* Split ab ∣ cd; the arcs are r1, 23, 4, 5, 6, 7, 8, 9 and 10.
If the block of r1 meets neither 6, 8 nor the row, swap it: `acdacadada` R_L′, hub d, cbcdabbc; with 4 `acdbcadada`
R_L′, hub d, cbcdadbc. Otherwise a chord goes from r1 to 6, 8 or the row, or r and s would both be swapped. Each of
these keeps 23 and 5 apart from the last label of the other type. Swap the blocks of 23 and 5: `bdcadadada` E
dbccabbd; with 7 `bdcadacada` E bdccacbd; with 9 `bdcadadaca` E bcdcacbd; with 7, 9 `bdcadacaca` E* dbdcabbd. ∎

**Lemma 15.** `bcdbcadada`, all labels d, m ≥ 1. *Proof.* Split ab ∣ cd; the arcs are r1, 23, 4, 5, 6, 7, 8, 9 and 10.
If the blocks of 23 and 5 do not meet the last label of the other type, swap them: `bdcbdadada` E dbccacbd; with 7
`bdcbdacada` E bdccacbd; with 9 `bdcbdadaca` E bcdcacbd; with 7, 9 `bdcbdacaca` E* dbdcacbd. Otherwise a chord goes
from 23 or 5 to the last label of the other type. It keeps r1 apart from 6, 8 and the row, and r and s are not both
swapped. Swap the block of r1: `acdbcadada` R_L′, hub d, cbcdadbc; with 4 `acdacadada` R_L′, hub d, cbcdabbc. ∎

**Lemma 16.** `bcabdacaca`, labels c, d, m ≥ 1. *Proof.* Split ab ∣ cd; the arcs are r1, 2, 34, 5, 6, 7, 8, 9 and 10.
If the block of 34 meets neither r1, 6, 8, 10 nor the row, swap it: `bcbadacaca` Lemma 12. Otherwise a chord goes from
34 to r1, 6, 8, 10 or the row. It keeps 2 apart from 5. Swap the block of 2: `bdabdacaca` Lemma 4 (c ↔ d) for {c}; E*
dbdcacbd for {d}, {cd}; with 7 `bdabdadaca` E bcdcacbd; with 9 `bdabdacada` E bdccacbd; with 7, 9 `bdabdadada` E
dbccacbd. ∎

**Lemma 17.** `bcabdadada`, labels c, d, at least one c. *Proof.* Split ab ∣ cd; the arcs are r1, 2, 34, 5, 6, 7, 8, 9
and 10. If the block of 34 meets neither r1, 6, 8, 10 nor the row, swap it: `bcbadadada` Lemma 13. Otherwise a chord
goes from 34 to r1, 6, 8, 10 or the row. It keeps 5 apart from 2. Swap the block of 5: `bcabcadada` E* cbcdadbc for
{c}, {cd}; Lemma 4 for {d}; with 7 `bcabcacada` E bdcdadbc; with 9 `bcabcadaca` E bcddadbc; with 7, 9 `bcabcacaca` E
cbddadbc. ∎
<!-- END LEMMAS 392 -->

## 5. Theorems 6 to 19: long tables

**These are proofs by table, and they are long:** 21 to 183 lemmas of the same kind as those of section 4. **Nobody
has followed any of them by hand,** neither the writer nor a reader.

They are here because their members had, when the search was made, neither an adopted proof, nor one in words, nor a
list with at most 60 entries by the column "List". For each such member the shortest table known to us in this form
stands in the repository now, here or in L022. The drafts named in section 8 say what each had before. 177, 391 and
393 would have belonged to them; since L023 they have lists of at most 60, and their tables (20 to 22 lemmas) are
named in section 8 only.

<!-- BEGIN COUNTS LONG -->
| Theorem | File | s | Hub N | Members among the 633 | Lemmas | Lines | with R_L | both types | New fronts | Fronts allowed |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | `long-173.txt` | 10 | 5, 7, … | 173 (m = 1) | 21 | 53 | 6 | 4 | 149 | 90 |
| 7 | `long-174.txt` | 10 | 5, 7, … | 174 (m = 1) | 22 | 55 | 8 | 3 | 148 | 90 |
| 8 | `long-363.txt` | 9 | 8, 10, … | 363 (m = 1) | 30 | 63 | 0 | 5 | 115 | 36 |
| 9 | `long-572.txt` | 9 | 9, 11, … | 572 (m = 1) | 37 | 73 | 1 | 3 | 139 | 36 |
| 10 | `long-94.txt` | 10 | 5, 7, … | 94 (m = 1) | 51 | 127 | 9 | 12 | 262 | 90 |
| 11 | `long-220.txt` | 11 | 6, 8, … | 220 (m = 1) | 57 | 125 | 0 | 3 | 317 | 81 |
| 12 | `long-130.txt` | 9 | 7, 9, … | 130 (m = 1) | 57 | 138 | 1 | 16 | 235 | 36 |
| 13 | `long-492.txt` | 11 | 6, 8, … | 492 (m = 1) | 71 | 155 | 2 | 9 | 389 | 81 |
| 14 | `long-366.txt` | 10 | 8, 10, … | 366 (m = 1) | 71 | 176 | 2 | 16 | 381 | 72 |
| 15 | `long-367.txt` | 10 | 8, 10, … | 367 (m = 1) | 72 | 184 | 3 | 15 | 390 | 54 |
| 16 | `long-78.txt` | 11 | 5, 7, … | 78 (m = 0) | 78 | 178 | 4 | 8 | 446 | 81 |
| 17 | `long-491.txt` | 10 | 7, 9, … | 491 (m = 1) | 147 | 331 | 6 | 35 | 722 | 72 |
| 18 | `long-485.txt` | 10 | 5, 7, … | 485 (m = 1) | 181 | 477 | 20 | 54 | 976 | 54 |
| 19 | `long-482.txt` | 10 | 5, 7, … | 482 (m = 1) | 183 | 486 | 26 | 50 | 995 | 54 |
| 6 to 19 | 14 files | | | 14 configurations | 1078 | 2621 | 88 | 233 | 5664 | |
<!-- END COUNTS LONG -->

**Theorems 6 to 19.** *For the end piece in the file, and for every m from the smallest one named there on, the
configuration does not appear in a minimal counterexample.*

*Proof.* As in section 3; the reducer, the pairs and the lemmas are in the file. ∎

*The new vertices.* In Theorem 6 it is joined to 1, 2, 3 and 4, in Theorem 7 to 2, 3, 4 and 5, in Theorem 10 to 1, 4,
5 and 6. A program tests the assumptions of Lemma N: no added edge and no chord of a block separates two of the four,
no block contains three of them, and the bound on the number of edges holds.

*Instead of tables of L022.* The files for 363, 220, 130, 492, 78 and 491 (Theorems 8, 11, 12, 13, 16 and 17) stand in
place of those of its Theorems 7 to 11 and 20, which had 38, 60, 64, 79, 83 and 195 lemmas. For 366 its Theorem 14,
with 128, stays as well, since it is the only proof of 13.

*On 572.* L019 has a table for the whole family as its Theorem 5, with 38 lemmas, L022 names one with 37 lemmas and 75
lines, and Theorem 9 has 37 lemmas and 73 lines. This is no real gain. A search made at the same time, for tables
whose lemmas hold for several fronts at once, found one with 14 lemmas for this family; counted as here, one front for
each lemma, these are 34. It is not in this repository.

## 6. The files

The tables are in `results/row_families/`: `wheel-666.txt` and the four `rim-` files `rim-676.txt`, `rim-686.txt`,
`rim-866-350.txt` and `rim-866-392.txt` for Theorems 1 to 5, and fourteen `long-` files, named after their members.
The form is that of section 8 of L022, without [SETS], and [SHORT] stands in place of [FRONTS] and [LEMMAS]: only the
lines, without results.

One row of [SHORT] is one lemma: number, front, sets of labels, split and lines. For example `3. bacdcadada [b d bd]
ad|bc: 3 not 5; 4 not r 6` is Lemma 3 of Theorem 5: labels b, d; first line: the block of 3, not with 5; second line:
the block of 4, not with r or the arc that begins at 6. An arc is named by its first position, that of r by r. "any",
"L1" and "LM" are all labels of the other type, the first and the last; "-" would be the empty set of labels. Before
"not" arcs of both types may stand; each forbidden arc concerns the swapped arcs of its own type, and that r and s
must not both be swapped is understood.

The fronts and all results are left out only to save space; the files would be several times as long. The checker
forms them again. For Theorems 1 to 5 they stand in section 4, and

    python -m src.check_hub_label show 482

prints the file of any member in full, in the form of L022.

## 7. What is checked, and what is not

**By program.** `src/check_hub_label.py`, which uses `src/check_more_rows.py`, the program of L022, extended by
sections 1 and 2:

- *without a size:* for every lemma, line and set of labels all results are formed, and each extends by a case of the
  Row Lemma or lies in an earlier lemma (for Theorems 1 to 5 they are compared with the text here, letter by letter);
  the crossing test with both kinds of reasons for 1, 2, 3 and n + 3 labels of the other type, and for none where the
  lemma allows it; all fronts that the reducer allows;
- *for m₀ to m₀ + 3:* (K1) to (K5); the members among the 633; every row of [PATHS], and that all pairs are there; the
  drawing with the new vertex;
- everything between the marks BEGIN and END in this text, the proofs in words and the figures included; for the table
  of section 8 with the limits named there; the rows of L022 that name a theorem here, and its sentence
  on the new vertices.

`src/test_hub_label.py` does it a second way:

- *On the configurations themselves,* with nothing of the Row Lemma: for rings up to 16 every word that a reducer
  allows extends or is in a lemma, and for every word of every lemma and *every* pattern some line applies, and each
  line that applies leads to a word that extends or lies in an earlier lemma (2397173 pairs of a word and a pattern);
  for rings up to 20 the same with words chosen at random.
- *Case R_L:* 20480 random words with one label colour, with another colour at s or r, are tried on the configurations
  for m = 1, 2, 3. 1492 extend by R_L or R_L′ and not by R or R′. For m = 2 and 3 none extends without one of the
  cases, as the remark at the end of section 1 says. The row alone is tried for 2 to 12 fives.
- *The crossing test* against the patterns: the false example of section 2 is refused; every lemma with 0, or 1 to 4,
  labels of the other type is right by both; for 19743 random lists of lines, 11357 of them false, both give the same
  answer.
- *Three labels are enough:* for the 202 lines with both types in lemmas with labels of the other type a fourth label
  brings no new result.
- *The sentences* "Otherwise a chord goes …" and "It keeps … apart from …" of all lemmas are read from the text and
  asked of every pattern with 0, or 1 to 3, labels. The list in section 4 of results that cannot occur is computed and
  compared, for up to 6 labels.
- *Merges:* the test of L004 for three sizes; blocks, edges and new vertex are drawn into the disc for eight sizes.
- *Damage* to files, lines, this text and the rows of L022 is refused. Two removed arcs and one changed arc were
  accepted (a line may name an arc more than it needs); on the configurations these three damaged lemmas are right as
  well.

**By hand only:** sections 1 to 3, that is, that all this is enough for *every* m; and what is taken from L021, L021b
and L022. The prose outside the marks is read by no program; this includes the statements of Theorems 1 to 5 with
their degrees, the numbers 191 and 42 in section 2, and all of section 9.

**For Theorems 6 to 19 nobody has seen why the tables work.** That they are tables of this form is checked; an idea
behind them is not known.

## 8. All 28 statements that were found

L022 names 17 families for which its search found a reducer only with the hub in the colour of all labels. **All 17
have a table now:** numbers 1 to 16 and 19 below. The other eleven came from a second search (section 9).

<!-- BEGIN STATEMENTS -->
| No. | End piece | Hub N | Members | Lemmas | Lines | R_L | both | Here | Before | Reported outside |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 6 6 6 6 | 5 + 2m, m ≥ 1 | 100 | 1 | 2 | 1 | 0 | – | words (L009); 33 / 142 (L023) | all, `Wheels.reducible_pair` |
| 2 | 6 6 6 | 3 + 2m, m ≥ 1 | 8 | 1 | 2 | 1 | 0 | Theorem 1, `wheel-666.txt` | adopted (L005); words (L009, L019, L022) | all, `Wheels.reducible_pair`; 8 in HexTail |
| 3 | 6 7 6 / 5 5 5 | 3 + 2m, m ≥ 1 | 45 | 4 | 11 | 1 | 2 | Theorem 2, `rim-676.txt` | words (L012, L014); 21 / 68 (L012) | – |
| 4 | 7 6 6 / 5 5 5 | 3 + 2m, m ≥ 1 | 46 | 8 | 16 | 1 | 0 | – | words (L014); 36 / 74 (L012) | – |
| 5 | 8 6 6 / 5 5 5 | 3 + 2m, m ≥ 1 | 350 | 8 | 16 | 2 | 0 | Theorem 4, `rim-866-350.txt` | words (L012); 34 / 99 (L018) | – |
| 6 | 6 8 6 / 5 5 5 | 3 + 2m, m ≥ 1 | 349 | 8 | 18 | 2 | 0 | Theorem 3, `rim-686.txt` | words (L012); 34 / 99 (L018) | – |
| 7 | 6 7 6 / 5 6 5 | 3 + 2m, m ≥ 1 | 72 | 15 | 32 | 2 | 2 | – | words (L014); 50 / 114 (L018) | – |
| 8 | 7 6 6 / 6 5 5 | 3 + 2m, m ≥ 1 | 71 | 15 | 34 | 2 | 1 | – | words (L014); 59 / 145 (L018) | – |
| 9 | 8 6 6 / 6 5 6 5 5 | 3 + 2m, m ≥ 1 | 392 | 17 | 37 | 6 | 1 | Theorem 5, `rim-866-392.txt` | 48 / 238 (L023) | – |
| 10 | 6 8 6 / 5 5 6 5 6 | 3 + 2m, m ≥ 1 | 392 | 18 | 44 | 6 | 5 | – | 48 / 238 (L023) | – |
| 11 | 7 6 6 / 5 6 5 | 3 + 2m, m ≥ 1 | 70 | 19 | 41 | 3 | 0 | – | words (L014); 62 / 148 (L018) | – |
| 12 | 8 6 6 / 6 5 5 6 5 | 3 + 2m, m ≥ 1 | 393 | 20 | 48 | 7 | 6 | – | 60 / 200 (L023) | – |
| 13 | 8 6 6 / 5 5 6 5 6 | 3 + 2m, m ≥ 1 | 391 | 20 | 51 | 7 | 4 | – | 60 / 200 (L023) | – |
| 14 | 7 6 6 / 5 7 5 5 | 3 + 2m, m ≥ 1 | 173 | 21 | 53 | 6 | 4 | Theorem 6, `long-173.txt` | long lists only, 720 and 532 | – |
| 15 | 7 6 6 / 7 5 5 5 | 3 + 2m, m ≥ 1 | 174 | 22 | 55 | 8 | 3 | Theorem 7, `long-174.txt` | long lists only, 569 and 338 | – |
| 16 | 6 7 6 / 5 7 5 5 | 3 + 2m, m ≥ 1 | 177 | 22 | 56 | 6 | 7 | – | 57 / 193 (L023) | – |
| 17 | 6 5 6 · · · / 5 6 | 6 + 2m, m ≥ 1 | 363 | 30 | 63 | 0 | 5 | Theorem 8, `long-363.txt` | 84 / 174 (L018); L022, 38 lemmas | F12 |
| 18 | 5 5 5 6 · · · / 5 | 7 + 2m, m ≥ 1 | 572 | 37 | 73 | 1 | 3 | Theorem 9, `long-572.txt` | 71 / 139 (L018); L019, 38 lemmas; L022, 37 lemmas | HexFan |
| 19 | 7 6 6 / 6 5 6 5 | 3 + 2m, m ≥ 1 | 94 | 51 | 127 | 9 | 12 | Theorem 10, `long-94.txt` | long lists only, 465 and 283 | – |
| 20 | 7 7 6 6 / 5 6 | 4 + 2m, m ≥ 1 | 220 | 57 | 125 | 0 | 3 | Theorem 11, `long-220.txt` | L022, 60 lemmas; before it long lists only, 997 and none | – |
| 21 | 5 7 · · · / 5 6 5 | 5 + 2m, m ≥ 1 | 130 | 57 | 138 | 1 | 16 | Theorem 12, `long-130.txt` | 76 / 138 (L018); L022, 64 lemmas | – |
| 22 | 6 6 8 7 / 5 5 | 4 + 2m, m ≥ 1 | 492 | 71 | 155 | 2 | 9 | Theorem 13, `long-492.txt` | L022, 79 lemmas; before it long lists only, 977 and none | – |
| 23 | 6 5 · · 6 6 / 5 | 6 + 2m, m ≥ 1 | 366 | 71 | 176 | 2 | 16 | Theorem 14, `long-366.txt` | L022, 128 lemmas; before it long lists only, 783 and 673 | – |
| 24 | 6 6 5 · 5 6 | 6 + 2m, m ≥ 1 | 367 | 72 | 184 | 3 | 15 | Theorem 15, `long-367.txt` | long lists only, 547 and 538 | – |
| 25 | 5 6 7 6 6 / 5 6 | 5 + 2m, m ≥ 0 | 78 | 78 | 178 | 4 | 8 | Theorem 16, `long-78.txt` | 65 / 131 (L018); L022, 83 lemmas | – |
| 26 | 5 8 · · · / 5 5 6 5 6 | 5 + 2m, m ≥ 1 | 491 | 147 | 331 | 6 | 35 | Theorem 17, `long-491.txt` | 65 / 268 (L023); L022, 195 lemmas | – |
| 27 | 6 8 7 / 6 5 5 | 3 + 2m, m ≥ 1 | 485 | 181 | 477 | 20 | 54 | Theorem 18, `long-485.txt` | long lists only, 434 and 285 | – |
| 28 | 6 7 8 / 5 6 5 | 3 + 2m, m ≥ 1 | 482 | 183 | 486 | 26 | 50 | Theorem 19, `long-482.txt` | long lists only, 544 and 354 | – |
<!-- END STATEMENTS -->

"R_L" is the number of lemmas that use R_L or R_L′, "both" the number of lines with both types. "Before" says what the
members had in this repository before this draft: the drafts with a proof in words, "List / Word by word" of a draft
with a list, the lemmas of a table for the family. **"Long lists only"** means that there was nothing of the kind,
only the lists of steps for a program of L007 and L008; the two numbers are their lines, counted by other rules.
Proofs in words that need a list besides are not named; L010 has such proofs for 45, 46 and 350.

**Only the 19 rows with an entry under "Here" can be checked with this repository.** The other nine tables were
checked by the programs of the search and by those of the reader, not by the ones here, and are only named, because
their members have a proof in words or a list of at most 60. For 46 the table has 8 lemmas, one less than the table
for this member that L022 names as number 18 of its section 10; this is no clear gain, and 46 has proofs in words. For
392 number 10 is another place of the hub and the row in the same configuration.

*Compared by program:* in the rows with a file all but the column "Before"; in all rows the numbers and their order,
the last column with the note on the outside families, and under "Before" the counts of lists, of long lists and of
tables of L022, and that the drafts named after "words" are all those with a proof in words, by the
[overview](overview-of-proofs.md). *Not compared:* the counts in the nine rows without a file; that nothing else is
missing under "Before".

## 9. The search, and what failed

- **Families.** End pieces and safe merges are those of the search for L022. For the 17 families it was run again with
  the new case. Without R_L it finds no reducer for any of them, with or without lines of both types.
- **The second search.** For every configuration without an adopted proof, one in words or a list within 60 every
  place as a member with at least one pair of fives in the row was tried, for fronts of length s ≤ 10 and from this
  member on only: 361 cases. A first estimate was passed by 16 cases with swaps of one type and by 19 with both types.
  Theorems 11, 13 and 16, with s = 11, are the only ones with a longer front that were tried. *Where no table is given
  this is not a proof, and "nothing found" says nothing about what exists.*
- **R_L or both types?** For the 17 families R_L is needed by the search. The other tables use it in few lemmas or not
  at all; there the gain comes from the lines with both types and from a search that counts real lemmas. The two were
  compared only for 363 (39 lemmas with one type, 30 with both) and for 572 (37 either way).
- **All numbers of lemmas and lines are upper bounds.** For 572 the search found nothing below 41 lemmas until the
  older table with 37 was given to it as a start; for 220 the same step led from 66 to 57. So it does not find the
  best sets by itself. For each case only the best few reducers got a long search.
- **No table found.** For 409 (the family of Theorem 12 of L022) and for two places of 405 reducers passed the
  estimate, but the search for lemmas ended without a table in the time given, 250 to 300 seconds each. Fronts of
  length 11 and 12 were not tried but for the three named; so the other long tables of L022 (117, 17 and 385, 424,
  333, 18 and 386, 425) were not looked at with the new tools.

**Errors on record.**

1. **The crossing test had a hole.** In the first complete form the second kind of reason of section 2 was asked for
   with X = Y only. The reader found it and built the example given there, which the program accepted. In 42 lines of
   eight tables the case left out is a real one, so their proofs had a gap. Text, program and printed sentences were
   changed; no table had to be, since with the full test every lemma still passes. The damage test had not shown the
   hole. The test against all patterns was written for it.
2. In 191 lines, those 42 among them, only an introduction said that s and r must not both be swapped. The sentences
   say so themselves now.
3. **A wrong table was made and refused.** For 367 the search once printed a table with 72 lemmas in which the checker
   found 447 errors: swaps of three blocks were missing from its lists, and lines with three arcs were taken for lines
   that do not apply. The search was corrected; the table of Theorem 15 is a later one, which has 72 lemmas by chance
   as well.
4. An early table for number 10 had 4 errors, since search and checker did not mean the same when one block contains
   both s and r. Section 2 has the condition that both use now. With this change the hole of 1 came in.
5. The first form of the search accepted sets of lemmas and found afterwards that some had no lines with at most three
   arcs.
6. The credit was incomplete: that numbers 1 and 2 of section 8 are wheels, reported before for every size, was not
   said; and for several members "nothing before" stood where there were long lists.
7. A test of case R_L asked for more different fronts of length 6 than there are, and never ended; it was stopped.
8. *Made for this file.* The foundation is L021 and L021b. The end pieces, reducers and lemmas are those of the
   search; rows of paths that are not needed were looked for, and none was found. The checks were written anew, on the
   programs of L022, and gave the same numbers of lemmas and lines. The first version of the short files was refused,
   because sets of labels stood in another order than the one that the reading asks for.

**What the second reader found, 2026-12-26.** Nothing in a theorem, a table, a lemma, a count or the credit was refuted.
Programs of this reader's own, which share no code with those here, gave the same numbers: for rings up to 16 the 38383
words and 2397173 pairs of section 7, for rings up to 18 118209 words and 17804930 pairs, and the 191 and 42 lines of
section 2. Not checked by this reader: the search and its numbers, the nine tables without a file, the outside
repository. Each remark was tested, each was right, and all are taken up:

1. L022 said, since this draft, that four theorems here have a new vertex. They are three (6, 7 and 10).
2. In row 2 of section 8 Theorem 1 of L019 was missing under "Before". While this was tested it was seen that rows 3 to 5
   leave out proofs of L010 in words with a list, and that no program looked for missing names. Both are said now, and the
   drafts with a proof in words are compared.
3. In Theorem 1 the arc r among those that 6 must not meet is not needed. The table is unchanged; a remark says so. With
   r removed the lemma passes the checks as well.
4. In two lemmas of Theorem 5 results are printed that cannot occur. A program found more, in Theorems 2 to 4 as well;
   section 4 lists them.
5. Section 3 named the sizes m = 0 left out for four tables only.

*On record from this reading:* of 846 changes to the tables this reader's checker accepted 88, 14 of them in rows of
paths, for which it shows less than the program here; the lemmas of all 88 are right on the configurations. The program
here accepted 4 of 27 damaged copies, all four with a change in the prose outside the marks, which it does not read.
