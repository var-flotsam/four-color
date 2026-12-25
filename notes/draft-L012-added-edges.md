# L012 — Reducibility proofs by a merge with added edges, and lemmas on parts

**Status:** draft (hand proofs; the finite steps are checked by computer, see section 9; not adopted; not
formalized). Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* Three readers, one after the other. The first two went through an earlier version. The first refuted no
proof, but found a false statement among the dead ends (section 7) and asked for corrections. The second read the
corrected text, refuted nothing, and asked for 13 more corrections; each was checked again and all are taken in, see
"Record" at the end. The third read this file, recomputed the lists, the lemmas on parts and the arguments in words with
programs of their own, and refuted no proof, list or lemma, but found wrong and missing statements about the text; they
are mended. The wording of these last changes has been read by nobody else.

**What it rests on.** The adopted L004 (Lemma C, with its parts C1, C3, C4); the **draft** L007 (Lemmas 1, 2 and 5, Fact
F, Theorem 1, and Lemmas 8 and 10 for the lists); the **draft** L008 (Lemma 5, Theorems 1 to 3, section 4); section 1
of the **draft** [L010](draft-L010-merge-and-walk.md), whose definitions are used without repeating them, with its
Lemma T, and for 48 its List Lemma. Through these it rests on two statements, (2.1) and (3.3), of Robertson, Sanders,
Seymour and Thomas (RSST), *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997). The paper was not opened for
this draft; both are used as L004 and L007 quote them. L008 says of itself that four of its insertions have had no
second reader; the second reader of this text has read them since and found no gap. New here is Lemma 1.

**It may rest on L021 and L021b instead of L004, L007, L008 and (3.3).** The later draft
[L021](draft-L021-one-foundation.md) and its continuation [L021b](draft-L021b-foundation-for-lists.md) prove C1, C3, C4,
(S1), (S3), the families of swaps, Lemma 1, Rule P and what section 2 says on parts and symmetries, from (2.1) alone. Of
L010 only the terms are then needed, and for 48 in words its List Lemma, which is proved there. No list and no line of
one changes; section 5 of L021b names the passages that would change.

**What is claimed.** Hand proofs of 18 configurations, each with a list or an argument in words that a reader can go
through. RSST's list has 15 configurations of ring size at most 9: 1 to 8, 12, 24 to 27, 38 and 324. (9, 10 and 11
have ring size 10.) Proofs of 1, 2, 5 and 8 are adopted, 12 has one in L010, and nine more are here: 3, 4, 6, 7, 24, 25,
27, 38 and 324. **For 26 there is only a candidate**: a complete list, checked in every line, but above the limit of
about 60 things to check that was set for this work.
(The later draft [L014](draft-L014-two-fronts-and-tables.md) has a case table for 26 with 53 things to check by a kinder
count of its own. Counted as here it has 94 and 101, more than the list here.)
(The later draft [L019](draft-L019-rows-of-fives.md) treats 24, 27, 38 and 344 as members of families with a hub of any
size, 344 in words and the others by tables that programs have checked. It has no lists, so neither count applies to it.)

The columns "List" and "Word by word" are two ways to count what a reader has to check in the list, "In words" is the
count for the argument in section 4. The column "In L010 or L011" has the counts of those drafts; it was copied by hand.
"Not extending" is the number of words that the list has to settle.

<!-- BEGIN TABLE -->
| Configuration | Ring | Merge | Added edges | Words | Not extending | In words | In L010 or L011 | List | Word by word |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 8 | {1, 5} | 1–3, 5–7 | 24 | 4 |  |  | 20 | 39 |
| 4 | 8 | {1, 3}, {5, 7} | 3–7 | 18 | 6 |  |  | 25 | 35 |
| 24 | 8 | {2, 6} | 2–4, 6–8 | 24 | 6 | 22 | 50 | 20 | 39 |
| 6 | 9 | {2, 4}, {6, 8} | 1–5, 5–9 | 36 | 3 |  |  | 51 | 79 |
| 7 | 9 | {4, 6, 8} | 1–8, 2–8 | 36 | 5 |  |  | 59 | 87 |
| 25 | 9 | {1, 6}, {2, 5} | 6–8 | 36 | 12 |  |  | 33 | 55 |
| 27 | 9 | {1, 3, 5} | 6–9, 7–9 | 36 | 6 |  | 52 | 32 | 61 |
| 38 | 9 | {1, 4, 6, 8} | none | 27 | 5 |  | 33 | 23 | 42 |
| 324 | 9 | {1, 3}, {4, 9}, {5, 8} | none | 27 | 12 |  |  | 38 | 54 |
| 45 | 10 | {1, 5, 7, 9} | 1–3 | 54 | 4 | 22 | 50 | 21 | 68 |
| 46 | 10 | {1, 5, 7, 9} | 2–4 | 54 | 4 |  | 43 | 36 | 74 |
| 48 | 10 | {2, 4, 6, 8, 10} | none | 41 | 6 | 25 | 49 | 24 | 58 |
| 344 | 10 | {1, 3, 7, 9} | 3–5 | 54 | 5 |  | 55 | 35 | 75 |
| 105 | 11 | {1, 3, 5, 7} | 10–7, 7–9 | 108 | 2 |  | 22 (L011, words) | 33 | 133 |
| 349 | 11 | {1, 6, 8, 10}, {2, 5} | none | 81 | 12 | 26 | 64 (candidate) | 45 | 99 |
| 350 | 11 | {1, 6, 8, 10}, {2, 5} | none | 81 | 12 | 26 | 58 | 44 | 99 |
| 355 | 11 | {1, 3, 6, 8} | 8–10 | 108 | 28 |  |  | 47 | 137 |
| 383 | 12 | {2, 4, 6, 8, 10} | 1–11 | 162 | 11 |  | 59 | 38 | 181 |
| 26 (candidate) | 9 | {2, 9}, {3, 5}, {6, 8} | none | 27 | 12 |  |  | 78 | 92 |
| 567 (candidate) | 10 | {1, 3, 5}, {7, 10} | none | 54 | 20 |  |  | 69 | 104 |
| 134 (candidate) | 11 | {1, 5, 7}, {9, 11} | 1–3 | 108 | 24 |  |  | 66 | 150 |
| 236 (candidate) | 12 | {1, 5, 7, 9, 11} | 2–4 | 162 | 17 |  |  | 64 | 208 |
| 390 (candidate) | 12 | {1, 5, 7, 9, 11} | 2–4 | 162 | 17 |  |  | 78 | 215 |
<!-- END TABLE -->

*Words or list.* 24, 45, 48, 349 and 350 are proved in words in section 4, with only the lists of three or six lines
that belong to lemmas on parts, and for 24 two entries with 7 lines. The other proofs are short lists: **they are
tables, not arguments in words.** The lists of 3 and 4 stand in section 5 as examples. All others are in
`results/added_edges/`, one file for each configuration, and nowhere else.

**How things are counted.** In the column "List": one for each pair of ring vertices in the table of paths; one for each
colouring of K that extends words; one for the check that no word is missing; one for each swap; one for each part with
its colours, however many words it settles; one for each word settled by a symmetry; and for each lemma on parts that is
used, directly or by another lemma, all its lines. *This count is kind in three respects.* "No word is missing" is one
thing, but means looking through all the words. A colouring is one thing, but every word printed below it has to be
compared with it. A part with its colours is one thing, but every word below it has to be compared with them.

The column "Word by word" therefore counts one for each word that extends, in place of one for each colouring, and one
for each word settled by a part, in place of one for each part; nothing else changes, and "no word is missing" is still
one thing. By this count only those of 3, 4, 24, 25, 38, 48 and 324 have at most 60. So whether the aim "a readable
proof for every configuration of ring size at most 9" is reached except for 26 depends on the rule. Counted word by
word, 6, 7 and 27 are above 60 as well (79, 87 and 61). The neighbours of each vertex have to be compared with the
configuration once, and the tools of sections 1 and 2 are read once; neither is counted. The numbers are not strictly
comparable with those of L010 and L011, where colouring rules in words are counted, and not colourings.

## 1. Added edges

As in section 1 of L010, K is a configuration that appears in a minimal counterexample T, its ring is 1, …, r with r ≥
6, the only edges between ring vertices are the r ring edges, and ring vertices have images in T. S is the set of words
that come from 4-colourings of T without K. A *word* is a ring colouring, up to renaming the colours. A *minimal
counterexample* is RSST's: a plane graph without loops that has no 4-colouring, with as few vertices plus edges as
possible. It has at least five vertices, and it is a triangulation without parallel edges. A consequence is:

> (∗) Every planar graph without loops that has fewer vertices than T has a 4-colouring.

*Proof.* Leave out superfluous parallel edges. A planar graph with m ≥ 3 vertices, no loops and no parallel edges has at
most 3m − 6 edges, and T, a triangulation with n > m vertices, has 3n − 6. So the graph has fewer vertices plus edges
than T. For m ≤ 2 the claim is clear. ∎

After K has been taken out there is an empty disc inside the ring. One may merge ring vertices, as before, and *also
draw new edges across the disc*. An *added edge* x–y joins two ring vertices x, y. A merge and added edges are
*drawable* if, with the ring vertices on a circle, the convex hulls of the blocks and the segments of the added edges
meet at most in ring vertices, and no added edge joins two vertices of one block. Write B(x) for the block of x; it is
{x} if x is not merged.

**Lemma 1.** Let K appear in a minimal counterexample T. Let a proper, non-crossing, safe merge and a set X of added
edges be given, together drawable. Suppose for every x–y in X:

- (a) every vertex of B(x) has an image different from that of every vertex of B(y);
- (b) if neither x nor y is merged, then for every block of the merge one of x, y has an image different from the images
  of all vertices of the block.

Then S contains a word that is constant on every block and has different colours at the two ends of every edge in X.

*Proof.* Let H be T without the vertices of K, and ℓ(i) the image of i in H. By L007, Lemma 2, there is a planar drawing
of H together with new vertices z₁, …, z_r on a circle and the edges zᵢℓ(i), such that the inside of the circle is empty.
In every block β choose a point w_β inside its hull and join it to all zᵢ, i ∈ β, by segments; for every edge x–y in X
draw the segment z_x z_y. By assumption nothing crosses. For a block β let M_β consist of w_β, of the images ℓ(i), i ∈
β, and of all z_j whose ℓ(j) is one of these images. For every other vertex v of H let M_v consist of v and all z_j with
ℓ(j) = v. These sets are connected. They are disjoint, because the images of different blocks are disjoint (the merge is
safe). Contract each of them to one vertex. The result is planar. It contains the graph H′ which comes from H if, for
every block, the images of its vertices are made into one vertex, and besides, for every x–y in X, an edge between the
vertices that ℓ(x) and ℓ(y) have become.

*There is no loop.* An edge of H does not become a loop, because images of two vertices of a block are not different
neighbours (the merge is safe). Let x–y be in X. It becomes a loop only if ℓ(x) = ℓ(y), or if both are among the images
of one block β. The first is excluded by (a). In the second case, if x is merged, β is the block of x, as images of
different blocks are disjoint, and ℓ(y) is among the images of B(x), against (a). In the same way y is not merged. If
neither is merged, (b) excludes it.

The graph H′ with these edges added is planar, has no loop, and has at most as many vertices as H, so fewer than T. By
(∗) it has a 4-colouring. Read on H, this is a 4-colouring of H; the word it shows on the ring is in S, it is constant on
the blocks, and it has different colours at the ends of every edge in X. ∎

**Condition (b) is needed for this construction.** Take the triangulation with these neighbours in cyclic order:

    0: 4 2 8 1 7 6 9 5 3; 1: 7 0 8 3 5 6; 2: 0 4 8; 3: 4 0 5 1 8; 4: 2 0 3 8;
    5: 3 0 9 6 1; 6: 0 7 1 5 9; 7: 0 1 6; 8: 0 2 4 3 1; 9: 5 0 6

Take out 0 and 1. The ring has the images 4, 2, 8, 3, 5, 6, 7, 6, 9, 5, 3. Merge the positions 8 and 11, with the images
6 and 3, which are not adjacent, and add the edge 4–6, with the images 3 and 6. Nothing crosses and (a) holds, but the
added edge becomes a loop. (This is no minimal counterexample; the example does not say that the case occurs in one.)

**What an added edge does.** It makes the set of words that must be refuted smaller. For 4 every merge that passes Lemma
C allows a word that no Kempe argument on the ring can refute (section 11 of L010); with the merge {1, 3}, {5, 7} and the
added edge 3–7 this is no longer so.

**The table of paths.** "Merged" means C4 for two vertices of a block, "different" means C1 or C3 for two vertices whose
images must be different. Pairs of neighbours on the ring have different images anyway and are not listed. A pair shown
different by C3 may be used as "different image" in the counts of a C4 path below it; in 25, 349
and 350 the pair 2, 4 is listed only for this. The section "condition (b)" of a file names, for every added edge with two unmerged ends and every block,
the end whose image differs from the images of all vertices of the block: "1-5 and {2, 4}: 1" says that this is 1. Where
the section is missing, no added edge has two unmerged ends. In all files together there are 10 tests for (b).

## 2. Symmetries and parts

**Symmetry.** A *symmetry* of K is a one-to-one map of the free completion onto itself that maps K to K and the ring to
the ring and carries the cyclic lists of neighbours to each other, all in the same direction or all reversed. A
*placing* is a map that sends the vertices of the free completion to their images in T, with the same condition on the
lists. A symmetry carries words that are not in S to words that are not in S, as far as these are shown by the rules
(S1) and (S3) of L010 and Rule P below. *Reason:* the arguments work for every placing, and a symmetry followed by a
placing is another placing (L008, section 4). The proofs by these rules hold for all placings at once, so they may be
used for a placing and for the symmetry followed by it, although S belongs to one placing. The merge is used only for
that one placing, to find a word in S; so it need not be symmetric. The same holds for the symmetries of a shape and
S(L), which are defined next (L008, Theorem 3).

**Parts.** Let L be a non-empty connected set of vertices of K, not all, with one walk around it in the sense of L008 (a
closed sequence of edges; not the walks of colours in section 1 of L010): the edges that leave L, taken in the order
around L, end at vertices that form a closed walk, the *ring of L*. The vertices of this ring may be ring vertices of K or
vertices of K. S(L) is the set of words that 4-colourings of T without L show on the ring of L. By L008, Theorem 1 and
Lemma 5, (S1) and (S3) hold for S(L) as they do for S. So a word can be refuted for L by the same kind of list. What is
found depends only on the *shape* of L, the lists of neighbours in cyclic order, and holds in every configuration that
contains the shape (L008, Theorem 3). Two lists of lists are the same shape only if all cyclic lists agree in one
direction, or all agree after reversing every one of them.

> **Rule P** (L008, Theorem 2). Let w be a word on the ring of K. Give the vertices of K outside L colours such that
> neighbours among them, and they and their ring neighbours, have different colours. If the word that now stands on the
> ring of L is not in S(L), then w is not in S.

*Reason.* If a 4-colouring of T without K shows w, it and the given colours form a 4-colouring of T without L. ∎ The rule
holds in the same way if K is replaced by a part M that contains L and is not L, with S(M) in place of S. In this form it
is used inside a shape in section 3.

**Reading a list.** Under "allows" stand for the positions 1, …, r the letters that are not used by a neighbour in K; a
word extends if each letter is allowed. A line "part (vertices of L), colours (of the other vertices), ring (of L) shows
(word): (lemma)" is Rule P, and below it stand the words w for which it holds. If "as w′" stands after a word, w is
renamed to w′ to fit the colours. An entry with a split is a Kempe step as in L010: each line gives the positions
swapped, the new word, and E with colours of the vertices of K in the order of their numbers (of A, B, … for a shape), or
an earlier entry, with "(as w′)" for its standard form. "(as w′, read i₁ i₂ …)" means: the letters of the new word at the
positions i₁, i₂, … in this order form w′, position k ↦ i_k is a symmetry, and w′ is the word of the entry named, up to
renaming the colours. "Helper" marks words that are not among those that the merge and the added edges allow; they stand
there because later entries refer to them.

## 3. Lemmas on parts

For each shape the neighbours of its vertices A, B, … are given in cyclic order; numbers are positions of its ring. **The
lemma P*n* says: the word given is not in S(L) for any part L of that shape** in a minimal counterexample. There are 35
lemmas for 15 shapes, 76 lines in all, and each is used by a list. The shapes S1, S2, … have nothing to do with the rules
(S1) to (S3), and the names S*n* and P*n* are not those of the library in L008. "Block" means here a block of a pattern,
not of a merge.

*Example.* Shape S1 is two adjacent fives. For P1 and the split ad | bc the pairs 2|3, 3|4, 4|5 and 5|6 are change edges
that follow one another, so the arcs {3}, {4}, {5} form a window: for every pattern one of them is a block.

<!-- BEGIN PARTS -->
```
shape S1, ring 6, A: 1 2 3 B 6; B: A 3 4 5 6
P1. abacdb  split ad | bc, k = 3, window
     3                        abdcdb  E ca
     4                        ababdb  E dc
     5                        abacab  E cd
shape S2, ring 8, A: 1 2 3 4 B 8; B: A 4 5 6 7 8
P2. ababcadb  split ab | cd, k = 2, window
     5                        ababdadb  E dc
     6                        ababcbdb  E ca
shape S3, ring 7, A: 1 2 3 B 7; B: A 3 4 C 7; C: B 4 5 6 7
P3. ababcbc  part B C, colours A = d, ring A 3 4 5 6 7 shows dabcbc: P1 (as bcbadc, read 5 4 3 2 1 6)
P4. abacadb  split ab | cd, k = 2, window
     4                        abadadb  P3 (as dadabab, read 6 5 4 3 2 1 7)
     5                        abacbdb  E cda
shape S4, ring 8, A: 1 2 3 4 B C 8; B: A 4 5 6 C; C: A B 6 7 8
P5. abcdbdad  split ac | bd, k = 3, tail family
     2                        adcdbdad  E bac
     1 7                      cbcdbdcd  E acb
     1                        cbcdbdad  E acb
P6. abcdadbd  split ac | bd, k = 3, tail family
     2                        adcdadbd  E bca
     1 5                      cbcdcdbd  E abc
     1                        cbcdadbd  E abc
shape S5, ring 7, A: 1 2 3 B C 7; B: A 3 4 5 C; C: A B 5 6 7
P7. abacabd  part B C, colours A = c, ring 3 4 5 6 7 A shows acabdc: P1
P8. abcacbd  split ac | bd, k = 2, window
     2                        adcacbd  E bda
     3 4 5                    abacabd  P7
P9. ababcdc  split ac | bd, k = 3, window
     2                        adabcdc  E bda
     3                        abcbcdc  E dab
     4                        abadcdc  E dba
P10. abcbcad  split ac | bd, k = 3, tail family
     2                        adcbcad  P9 (as dadacbc, read 2 1 7 6 5 4 3)
     1 5 6                    cbcbacd  E adb
     1                        cbcbcad  E adb
shape S6, ring 9, A: 1 2 3 4 5 B 9; B: A 5 6 C 9; C: B 6 7 8 9
P11. ababacacb  split ad | bc, k = 4, window
     5                        ababdcacb  E cad
     6                        abababacb  E dcd
     7                        ababacdcb  E cda
     8 9                      ababacabc  E dbd
P12. ababacadb  split ab | cd, k = 2, window
     6                        ababadadb  P11 (as ababacacb)
     7                        ababacbdb  E cda
shape S7, ring 8, A: 1 2 3 4 B 8; B: A 4 5 C 8; C: B 5 6 7 8
P13. abcabcbc  split ac | bd, k = 3, window
     2                        adcabcbc  E bda
     3 4                      abacbcbc  E dad
     5                        abcadcbc  E dba
P14. abcdbdbd  split ac | bd, k = 2, window
     2                        adcdbdbd  E bac
     3                        abadbdbd  E cac
shape S8, ring 8, A: 1 2 3 B 8; B: A 3 4 C 7 8; C: B 4 5 6 7
P15. ababcdab  split ac | bd, k = 4, window
     4                        abadcdab  E dcb
     5                        ababadab  E cdc
     6                        ababcbab  E dcd
     7                        ababcdcb  E cda
shape S9, ring 6, A: 1 2 B C 6; B: A 2 3 4 C; C: A B 4 5 6
P16. abacdc  split ad | bc, k = 3, window
     2                        acacdc  E bda
     3                        abdcdc  E dab
     4                        ababdc  E dca
shape S10, ring 8, A: 1 2 3 B 8; B: A 3 4 C 8; C: B 4 D 7 8; D: C 4 5 6 7
P17. abacdbcb  part A B, colours C = d, D = a, ring 1 2 3 4 C 8 shows abacdb: P1
P18. ababcbcd  split ad | bc, k = 2, window
     2                        acabcbcd  E bcad
     3                        abdbcbcd  P17 (as cbcdabdb, read 5 6 7 8 1 2 3 4)
P19. abacabdb  split ad | bc, k = 4, fan
     6                        abacacdb  E cdab
     6 7 8                    abacacac  E dbdb
     3 4 5                    abdbdbdb  E caca
     5                        abacdbdb  P18 (as dbdbabac, read 5 6 7 8 1 2 3 4)
shape S11, ring 9, A: 1 2 3 4 B C 9; B: A 4 5 6 C; C: A B 6 D 9; D: C 6 7 8 9
P20. abacdbcbc  part C D, colours A = d, B = a, ring A B 6 7 8 9 shows dabcbc: P1 (as bcbadc, read 5 4 3 2 1 6)
P21. abcdabdbd  split ac | bd, k = 3, fan
     2                        adcdabdbd  E bcac
     2 3 4                    adababdbd  E cdac
     2 3 4 5 6 7 8 9          adabcdbdb  P20 (as abacdbcbc)
shape S12, ring 9, A: 1 2 3 B 9; B: A 3 4 C 9; C: B 4 5 D 9; D: C 5 6 E 9; E: D 6 7 8 9
P22. ababcacdb  part C D E, colours A = d, B = c, ring B 4 5 6 7 8 9 shows cbcacdb: P4
P23. ababcadcb  split ab | cd, k = 2, window
     5                        ababdadcb  P22 (as ababcacdb)
     6                        ababcbdcb  E cdada
P24. abacabcbc  part D E, colours A = d, B = b, C = d, ring C 5 6 7 8 9 shows dabcbc: P1 (as bcbadc, read 5 4 3 2 1 6)
P25. abacadbdb  part A B, colours C = d, D = c, E = a, ring 1 2 3 4 C 9 shows abacdb: P1
P26. abacbcadb  split ab | cd, k = 3, fan
     8                        abacbcacb  P24 (as cacbcabab, read 8 7 6 5 4 3 2 1 9)
     5 6 7                    abacadbdb  P25
     7                        abacbcbdb  E cdada
P27. abacbdadb  part A B, colours C = d, D = a, E = c, ring 1 2 3 4 C 9 shows abacdb: P1
P28. abacbdacb  split ab | cd, k = 3, window
     6                        abacbcacb  P24 (as cacbcabab, read 8 7 6 5 4 3 2 1 9)
     7                        abacbdbcb  E cdaca
     8                        abacbdadb  P27
shape S13, ring 8, A: 1 2 3 B C 8; B: A 3 4 5 D C; C: A B D E 8; D: B 5 6 E C; E: C D 6 7 8
P29. abcbcadb  part C D, colours A = d, B = a, E = c, ring 5 6 E 8 A B shows cacbda: P1
P30. abcdacbd  split ac | bd, k = 3, fan
     2 3 4 5 6 7 8            adabcadb  E cdabc
     4 5 6 7 8                abcbcadb  P29
     7 8                      abcdacdb  E dbcda
shape S14, ring 8, A: 1 2 3 B C D 8; B: A 3 4 5 C; C: A B 5 E D; D: A C E 7 8; E: C 5 6 7 D
P31. abacacad  part B C, colours A = c, D = b, E = d, ring 3 4 5 E D A shows acadbc: P1
P32. abcacacb  part C E, colours A = d, B = b, D = a, ring A B 5 6 7 D shows dbcaca: P1 (as cacbda, read 5 4 3 2 1 6)
P33. abcacacd  split ac | bd, k = 2, window
     2                        adcacacd  P32 (as abcacacb)
     3 4 5 6 7                abacacad  P31
shape S15, ring 9, A: 1 2 B C 9; B: A 2 3 4 C; C: A B 4 5 D E 9; D: C 5 6 F E; E: C D F 8 9; F: D 6 7 8 E
P34. abcdbdbcb  part A B, colours C = a, D = c, E = d, F = a, ring 3 4 C 9 1 2 shows cdabab: P1 (as abadcb, read 5 4 3 2 1 6)
P35. abcdbdbdb  split ab | cd, k = 3, fan
     3 4 5 6 7 8              abdcacacb  E cadbad
     6 7 8                    abcdbcacb  E dacadb
     8                        abcdbdbcb  P34
```
<!-- END PARTS -->

## 4. Five proofs in words

The merges, the added edges and the tables of paths for these configurations are in `results/added_edges/`, where also the
complete lists of words stand as a second proof. The lemmas are those of section 3, read in one of the two directions.

### Configuration 48 (ring 10)

A five 11 whose neighbours 12, 13, 14, 15, 16 form a circuit (the rim; degrees 5, 6, 6, 7, 6), and one more five 17,
adjacent to 15 and 16. Merged are 2, 4, 6, 8, 10; they have colour a. Every other ring vertex i lies between two of them
and has a colour lᵢ ≠ a. Here 12 and 16 see 1; 13 sees 3; 14 sees 5; 15 sees 7; 17 sees 9; besides, all six see a.

*Words that extend.* Give the hub 11 the colour a. The rim must be coloured from b, c, d such that 12, …, 16 avoid l₁, l₃,
l₅, l₇, l₁; then 17 sees a, l₉ and the two different colours of 15 and 16, so it can be coloured exactly if l₉ is one of
these two.

- *l₁ = l₇ = x, l₉ ≠ x.* Then 15 and 16 have the two colours other than x, so 17 can be coloured. By the List Lemma the rim
  can be coloured unless all its lists are equal, l₁ = l₃ = l₅ = l₇.
- *l₁ = x ≠ y = l₇.* Let z be the third colour.
  - If l₉ = x, colour 15 = x. Let t be a colour other than a, x and l₅; put 14 = 12 = t, give 16 the other one of y, z,
    and 13 a colour other than a, l₃ and t.
  - If l₉ = y, colour 16 = y, 12 = z. If l₃ ≠ x, put 13 = x, 15 = x; then 14 has still a choice. If l₃ = x, put 13 = y,
    colour 14 with x or z, not l₅, and 15 with the other one.
  - If l₉ = z, there are two attempts. The first is 15 = z, 16 = y, 12 = z, with 13, 14 from x, y; this fails only if l₃ =
    l₅ ∈ {x, y}. Then take 15 = x, 16 = z, 12 = y, with 13 from x, z and 14 from y, z; as l₃ = l₅, this works.

So exactly these words are left: (A) l₁ = l₇ = l₉, and (B) l₁ = l₃ = l₅ = l₇ ≠ l₉.

*(A)* Let l₁ = x, and name the other two colours of b, c, d y and z such that l₅ ≠ z. Colour 14 = z, 15 = y, 17 = z, and
13 with x or y, not l₃; call this colour t. This fits. Now the part 11, 12, 16 has the ring 17, 10, 1, 2, 13, 14, 15 with
the word z a x a t z y. For t = x and for t = y this is P10, read in one of its two directions.

*(B)* Let l₁ = x, l₉ = y, and let z be the third colour. Colour 14 = y, 15 = z, 16 = y, 17 = x. Now the part 11, 12, 13 has
the ring 3, 4, 14, 15, 16, 1, 2 with the word x a y z y x a. This is P9, read backwards. ∎

Reader: 10 pairs; 2 for the rule for 17 and the case l₁ = l₇; 4 for the case l₁ ≠ l₇; 2 for (A); 1 for (B);
6 lines of P9 and P10: **25**.

### Configuration 24 (ring 8)

A seven 9, seeing 1, 2, 3, with a path of fives 10, 11, 12, 13 around it; 10 sees 3, 4, 5; 11 sees 5, 6; 12 sees 6, 7; 13
sees 7, 8, 1. Merged are 2 and 6, colour a. The added edges 2–4 and 6–8 give colours ≠ a to 4 and 8 as well, and 1, 3, 5, 7
are neighbours of 2 or 6. **So only 2 and 6 have colour a.**

*Words that extend.* Colour 10 = 13 = a. Then 9 needs a colour q ≠ a other than those of 1 and 3, and 11, 12 are to be
coloured with the two colours other than a, q, avoiding those of 5 and 7. This is possible unless 5 and 7 have the same
colour x ≠ q. If 5 and 7 have different colours, any q will do. If both are x, take q = x, which is possible if neither 1
nor 3 has colour x.

*What is left:* 5 = 7 = x, and 3 = x or 1 = x. By the reflection 1 ↔ 3, 4 ↔ 8, 5 ↔ 7 let 3 = x. Let y be the colour of 4
and z the fourth colour. (8 is y or z, because it is next to 7.)

- *1 ≠ y.* Colour 9 = y, 12 = z, 13 = a. Now the part 10, 11 has the ring 3, 4, 5, 6, 12, 9 with the word x y x a z y: this
  is P1.
- *1 = y.* Then 8 = z, and the word is y a x y x a x z, in standard form abcacbcd. It is settled by the entries 4 and 5 of
  its list (`results/added_edges/configuration-024.txt`), a fan with four and a window with three swaps. Their lines end in
  colourings, in entry 3, which is P1, or in entry 4. One line of the first leads to abcdcbcd; there 2 and 6 have colour b,
  3, 5 and 7 have colour c, and 1 and 4 have different colours, so it is settled by the case 1 ≠ y. There is no circle:
  that case uses P1 alone. ∎

Reader: 5 pairs; 1 for "only 2 and 6 have colour a"; 2 for the rule; 1 for what is left; 1 for the case 1 ≠ y; 1 for the
case 1 = y; 7 lines of its two entries; 1 for entry 3; 3 lines of P1: **22**.

### Configuration 45 (ring 10)

A seven 11 which sees 1 and 5; behind it three fives adjacent to each other: 12 (sees 1, 2), 13 (sees 4, 5), 17 (sees 2, 3,
4). On the other side a hub 15 with the rim 11, 14, 18, 19, 16; here 14 sees 5, 6, 7; 18 sees 7, 8; 19 sees 8, 9; 16 sees 9,
10, 1. Merged are 1, 5, 7, 9, colour a. The added edge 1–3 makes the colour of 3 different from a. So all other ring
vertices have colours b, c, d. Let p, q, t be the colours of 6, 8, 10.

*The right side.* Let R be the set of the colours s for 11 such that 14, 15, 16, 18, 19 can be coloured with 15 = a. **R
contains all of b, c, d if p ≠ t; all but q if p = t ≠ q; only q if p = q = t.**

Proof. Let u, v be the colours other than a, q. Then 18, 19 are u, v in some order, 14 avoids a, p, s and the colour of 18,
and 16 avoids a, t, s and the colour of 19.

- *s = q:* the order u, v needs 14 = v, 16 = u, so p ≠ v, t ≠ u; the order v, u needs p ≠ u, t ≠ v. Both fail exactly if p =
  t ≠ q.
- *s = u:* with the order u, v the vertex 14 can take v or q, one of which is not p, and 16 must be q; this works if t ≠ q.
  With the order v, u, 14 must be q, and 16 can take v or q; this works if p ≠ q. Both fail exactly if p = t = q. The same
  holds for s = v.

*The left side, 2 and 4 of different colours.* Then 3 has the third colour, and we colour 17 = a. For every s the vertices
12, 13 can be coloured: 12 avoids a, s and the colour of 2, and 13 avoids a, s and that of 4; if s is the colour of 3, then
12 gets the colour of 4 and 13 that of 2; otherwise one of the two has a choice between two colours. As R is not empty,
**the word extends.**

*2 and 4 both of colour x.* Let y be the colour of 3 and z the fourth. For s = x the colours 12 = y, 13 = z, 17 = a fit. For
s = z the part 12, 13, 17 has the ring 3, 4, 5, 11, 1, 2 with the word y x a z a x: this is P16, read backwards. **So the
word extends or is not in S if x or z is in R.** Otherwise R = {y}, and p = q = t = y. Colour 11 = x, 12 = y, 13 = 14 = 16 =
z, 17 = a. Now the part 15, 18, 19 has the ring 7, 8, 9, 16, 11, 14 with the word a y a z x z, P16 again (these are once
more three fives adjacent to each other). ∎

Reader: 10 pairs; 4 for the right side; 2 for the left side; 3 for the two uses of the lemma and the last case;
3 lines of P16: **22**. No list but these three lines is needed.

### Configurations 349 and 350 (ring 11): one argument

*Notation.* An eight h = 12 which sees 1 and 6; on one side of it three fives, 13 (sees 1, 2, 3), 14 (sees 3, 4), 15 (sees
4, 5, 6); on the other side 16, 17, 18, with 17 adjacent to 16, 18, 19, 20 and h. Merged are {1, 6, 8, 10}, colour a, and
{2, 5}. As 1 and 2 are neighbours, 2 and 5 have another colour, say b. Then (3, 4) is (a, c), (c, a) or (c, d), after
renaming c and d. The labels l₇, l₉, l₁₁ (colours of 7, 9, 11) are b, c or d. In 349, 16 sees 6, 7, 8; 18 sees 10, 11, 1; 19
sees 8, 9; 20 sees 9, 10. In 350, 16 sees 6, 7; 18 sees 10, 11, 1; 19 sees 7, 8; 20 sees 8, 9, 10.

*The left side.* Say that a colour q ∈ {b, c, d} of h is *good* if, for a word whose right side 16, …, 20 can be coloured
with h = q, it follows that the word is not in S. We show:

- *(3, 4) = (a, c): b and c are good.* With h = c the colours 13 = d, 14 = b, 15 = d fit, so the word extends. With h = b
  colour 15 = d. Then the part 13, 14 has the ring 4, 15, 12, 1, 2, 3 with the word c d b a b a: P1, read backwards.
- *(3, 4) = (c, a): b and c are good.* This is the mirror image: exchange 1 ↔ 6, 2 ↔ 5, 3 ↔ 4, 13 ↔ 15. The right side is
  not touched by this.
- *(3, 4) = (c, d): b, c, d are good.* With h = b the colours 13 = d, 14 = a, 15 = c fit. With h = c colour 13 = d. Then the
  part 14, 15 has the ring 5, 6, 12, 13, 3, 4 with the word b a c d c d: P1, read backwards. h = d is the mirror image, with
  c and d exchanged.

*The right side.* Let h = q, and let m, n be the other two colours of b, c, d. **It can be coloured except in these cases:**
for 349, l₇ = l₁₁ ≠ q and l₉ is q or l₇; for 350, l₉ = l₁₁ ≠ q and l₇ ≠ q. (That it cannot be coloured in these cases is
true, but not needed.) In all cases put 17 = a.

- *349.* 16 avoids q and l₇, 18 avoids q and l₁₁, 19 and 20 avoid l₉, all avoid a, and 16 ≠ 19 ≠ 20 ≠ 18. If l₉ = q, then 19,
  20 are m, n in some order and 16, 18 must be n, m in the same order; such an order exists unless l₇ = l₁₁ ≠ q. If l₉ = m,
  there are two attempts. First 19 = q, 20 = n, 18 = m, and 16 is m or n, not l₇; this needs l₁₁ ≠ m. Or 19 = n, 20 = q, 16
  = m, and 18 is m or n, not l₁₁; this needs l₇ ≠ m. Both fail exactly if l₇ = l₁₁ = m = l₉. For l₉ = n exchange m and n.
- *350.* 16 and 19 avoid l₇, 16 and 18 avoid q, 18 avoids l₁₁, 20 avoids l₉, all avoid a, and 16 ≠ 19 ≠ 20 ≠ 18. If l₇ ≠ q,
  take 19 = q and for 16 the colour other than a, q, l₇. Then 18, 20 must be m, n in some order, 18 ≠ l₁₁, 20 ≠ l₉; this
  works unless l₉ = l₁₁ ≠ q. If l₇ = q, first colour 18 with m or n, not l₁₁, and 20 with a colour other than a, l₉ and that
  of 18; then one of m, n is left for 19, and 16 gets the other one.

*Together.* If (3, 4) = (c, d), take h = l₁₁: the right side can be coloured, and the colour is good. If (3, 4) is (a, c) or
(c, a), b and c are good. In both configurations both fail only if l₇ = l₉ = l₁₁ = d. (349: l₇ = l₁₁ is neither b nor c, so
it is d, and l₉ is in {b, d} and in {c, d}. 350: the same for l₉ = l₁₁, and l₇ is neither b nor c.)

*The last words:* all labels are d, and (3, 4) = (a, c) or (c, a). Colour 12 = c, 13 = d, 14 = b, 15 = d, which fits in both
cases.

- *349:* 16 = 18 = b, 20 = c. Then the part 17, 19 has the ring 18, 12, 16, 8, 9, 20 with the word b c b a d c: P1.
- *350:* 18 = 19 = b, 20 = c. Then the part 16, 17 has the ring 20, 18, 12, 6, 7, 19 with the word c b c a d b: P1. ∎

Reader, for each of the two: 14 pairs; 4 for the left side; 2 for the right side; 2 for "Together"; 1 for the last words;
3 lines of P1: **26**.

**How far the argument goes.** The left side is used only through "b and c are good". So the argument proves every
configuration with such a chain of three fives in which the rest has, for every colouring of the merged ring, at least
two possible colours of h among b, c, d. Here the merge must have 1 and 6 in one block (colour a) and 2 and 5 in another
(colour b), and be proper, non-crossing and safe. A search over all 633 configurations (all non-crossing merges on the
other side that pass Lemma C, no added edges) found this with no exception for the adopted 2, and with one exceptional kind
of labels for 349 and 350 only; an exceptional kind is a colouring of the ring outside the chain, up to renaming, that
leaves h fewer than two colours. The same search for the left side of 45 (ring ≤ 12) found no exception for the adopted 1,
one exceptional kind for 45 and 31, and more for the others; for 31 the remaining words need a long list. This is a
statement about these searches, not about what exists. (The first reader ran searches written separately, with
the same result. None of these programs is in the repository.)

## 5. Two lists in full: 3 and 4

**Configuration 3** (ring 8). *Merge* {1, 5}; *added edges* 1–3 and 5–7. The neighbours of the vertices of K:

<!-- BEGIN NEIGHBOURS 3 -->
```
9: 11 5 12 13 1 10
10: 2 14 11 9 1
11: 5 9 10 14 4
12: 6 15 13 9 5
13: 1 9 12 15 8
14: 10 2 3 4 11
15: 12 6 7 8 13
```
<!-- END NEIGHBOURS 3 -->

<!-- BEGIN PATHS 3 -->
| Pair | Path | Counted on the two sides |
|---|---|---|
| 1, 5 merged (C4) | 1, 9, 5 | 10; 12 |
| 1, 3 different (C3) | 1, 10, 14, 3 | ring 2; 9 |
| 1, 7 different (C3) | 1, 13, 15, 7 | 9; ring 8 |
| 3, 5 different (C3) | 3, 14, 11, 5 | ring 4; 9 |
| 5, 7 different (C3) | 5, 12, 15, 7 | ring 6; 9 |
<!-- END PATHS 3 -->

<!-- BEGIN WORDS 3 -->
```
bdccdaa  allows ac bc bcd bd ad bd bcd bc
   abcbabcb abdbabdc abcbabdb abcbabdc abdbadbc abdbadcb abcbadbc abcbadcb abcdabcb abcdabdb
   abcdabdc acbdabcb acdbadcb acbdabdc acbdabdb abcdadbc acdbabcb abcdadcb acdbabdb
bdcdcaa  allows a bc bcd bd a bc bcd bd
   abcdabcd
left over
   abcbacbc abcbacdc abcbadbd abcbadcd
```
<!-- END WORDS 3 -->

<!-- BEGIN LIST 3 -->
```
part 9 13 15, colours 10 = d, 11 = c, 12 = d, 14 = a, ring 5 11 10 1 8 7 6 12 shows acdacdcd: P13
 1. abcbacdc
 2. abcbadcd  as abdbacdc
part 9 13 15, colours 10 = c, 11 = b, 12 = c, 14 = d, ring 5 11 10 1 8 7 6 12 shows abcabcbc: P13
 3. abacabcb (helper)
 4. ababacbc  split ad | bc, k = 3, fan (helper)
     2                        acabacbc  entry 3 (as abacabcb)
     2 3 4                    acdcacbc  E cbdbdaa
     2 3 4 5 6 7 8            acdcdbcb  E bdaacbd
 5. abcbacbc  split ab | cd, k = 3, window
     6                        abcbadbc  E bcdcdaa
     7                        abcbacac  entry 4 (as acacabcb, read 1 8 7 6 5 4 3 2)
     8                        abcbacbd  E bcddcaa
by symmetry
abcbadbd is entry 1 (as adbdabcb, read 1 8 7 6 5 4 3 2)
count
5 pairs, 2 colourings, 1 (no word is missing), 9 lines, 3 lines of P13: 20
word by word: 39
```
<!-- END LIST 3 -->

**Configuration 4** (ring 8). *Merge* {1, 3} and {5, 7}; *added edge* 3–7.

<!-- BEGIN NEIGHBOURS 4 -->
```
9: 2 3 10 11 12 1
10: 3 4 5 11 9
11: 10 5 6 7 12 9
12: 11 7 8 1 9
```
<!-- END NEIGHBOURS 4 -->

<!-- BEGIN PATHS 4 -->
| Pair | Path | Counted on the two sides |
|---|---|---|
| 1, 3 merged (C4) | 1, 9, 3 | ring 2; 10 |
| 5, 7 merged (C4) | 5, 11, 7 | ring 6; 9 |
| 1, 5 different (C3) | 1, 9, 10, 5 | ring 2; 11 |
| 1, 7 different (C1) | common neighbour 12 | |
| 3, 5 different (C1) | common neighbour 10 | |
| 3, 7 different (C3) | 3, 9, 11, 7 | 10; 12 |
<!-- END PATHS 4 -->

<!-- BEGIN WORDS 4 -->
```
cdad  allows ab abd ab abc bc bcd bc abc
   babacbca ababcbcb ababcdcb abacbcbc abacbdbc bdbacbca adabcdcb adabcbcb
dbac  allows ab abc ac acd cd bcd bd abd
   acacdcdb acacdbdb abacdbdb abacdcdb
left over
   ababcacd abacbabc abacbabd abacbcbd abacbdbd abacdadb
```
<!-- END WORDS 4 -->

<!-- BEGIN LIST 4 -->
```
 1. ababcacd  split ac | bd, k = 3, window
     4                        abadcacd  E cbdb
     5 6 7                    ababacad  E dcbc
     8                        ababcacb  E cdbd
 2. abacbacd  split ad | bc, k = 3, window (helper)
     3                        abdcbacd  E cadb
     4 5                      ababcacd  entry 1
     6                        abacbdcd  E cdab
 3. abacbadc  split ab | cd, k = 2, window (helper)
     4                        abadbadc  entry 2 (as abacbacd)
     5 6                      abacabdc  E dbcb
 4. abacbabc  split ac | bd, k = 3, window
     5                        abacdabc  entry 3 (as abacbadc, read 3 2 1 8 7 6 5 4)
     6                        abacbcbc  E cdad
     7                        abacbadc  entry 3
 5. abacbabd  split ab | cd, k = 2, window
     4                        abadbabd  entry 4 (as abacbabc)
     5 6 7                    abacabad  E cbdb
by symmetry
abacbcbd is entry 1 (as bcbcabad, read 7 6 5 4 3 2 1 8)
abacbdbd is entry 1 (as bdbdabac, read 5 6 7 8 1 2 3 4)
abacdadb is entry 1 (as ababdadc, read 3 2 1 8 7 6 5 4)
count
6 pairs, 2 colourings, 1 (no word is missing), 16 lines: 25
word by word: 35
```
<!-- END LIST 4 -->

**The other lists** (`results/added_edges/configuration-NNN.txt`) are read in the same way; the format is described in
`src/check_added_edges.py`. There are 78 families in the lists of the configurations: 32 windows, 20 fans and 26 tail
families. No other kind of family is used here, so nothing has to be compared with patterns. The proofs of L010 for 24, 27,
38, 45, 46, 48, 344, 350 and 383, and its candidate for 349, have more things to check than the column "List" has here, and
more than "In words" where there is such an argument. Against "Word by word" this holds for 24 only: for the other nine that
count is larger than the number in L010. What L010 has rests on less: no added edges and no L008.

## 6. Candidates (not results)

**Later: L018.** The draft [L018](draft-L018-ring-11-and-shorter.md) has shorter lists by both counts (List / Word by word, as here) for 134
(47 / 139), which is therefore no longer only a candidate, for 567 (59 / 93), and for 26 (67 / 78), which stays a candidate. It also has shorter ones for
349 and 350 (34 / 99 each; by List, Word by word the same) and 355 (45 / 111). It proves by hand that on a ring of 11 vertices no merge with added
edges can stay within 60 word by word (its Lemma 2).

**Later: L023.** The draft [L023](draft-L023-ring-12.md) has shorter derivations for two of ring size 12 that are only candidates here: 236 (58 / 202)
and 390 (52 / 193). For 383 it has the same two counts as here.

These lists are complete and checked line by line in the same way as those above, but they have more than about 60 things to
check. By the standard set for this work they are candidates, not results. The numbers are the two counts.

- **26** (78, word by word 92), ring 9. By the first count this is the only configuration of ring size at most 9 for which no
  proof within the limit is known here. The draft [L013](draft-L013-fans.md) has a list with 77 (word by word 91), also only
  a candidate.
- **567** (69, word by word 104), ring 10. It has one five more in its path than 324. The draft
  [L013](draft-L013-fans.md) has a shorter list for the same merge, with 60 (word by word 96). By the first count that is within
  the limit, word by word it is not. (With another merge the later draft [L015](draft-L015-ring-10.md) has 63 and 100.)
- **134** (66, word by word 150), ring 11. It came up in the search described at the end of section 4.
- **236** (64, word by word 208) and **390** (78, word by word 215), ring 12. L010 (section 8) left them with 58 constant
  colourings that do not extend; here the merge {1, 5, 7, 9, 11} with the added edge 2–4 leaves 17.

## 7. What was tried and failed

The searches were made by programs that are not in the repository. All are local searches with random starts: **"not
found" is not "does not exist"**. Only the first table and what is said of 4 in section 1 were computed again here.

- **The folding merge for the fans.** The configurations 2, 24, 324, 567, 622 and 633, called fans here, are a vertex h with
  a path of fives around it (this has nothing to do with the families of swaps of that name). No uniform argument was found
  for them here. (L013 has since a merge with added edges for every length of the path, which leaves 2^m words for
  a path of k fives, m = ⌊(k − 1)/2⌋, and a hand proof that every proper non-crossing merge is safe for all fans, the folding merge included. That those words can always be refuted is not proved there either; for odd k its section 8 refutes half of them. The still later draft
  [L016](draft-L016-odd-fans.md) proves with another reducer that for every odd k no such configuration is in a minimal counterexample, so also 2, 324 and
  622, and the draft [L017](draft-L017-even-fans.md) the same for every even k ≥ 8, so also for 633, by 113 cases that a program has
  checked. With the lists for 24 (here) and 567 (L013) these are all k ≥ 3.) A natural merge folds the path together: {1, 3}, {4, r}, {5, r − 1}, … The table shows how far Kempe steps on
  the ring go with it. "Settled within the list" counts the words left over that can be settled if only words left over are
  allowed on the way; "with helpers" allows every word of the ring; "rounds" is the largest number of rounds a word then
  needs (a word falls in round n if for one split every pattern has a swap to a word that extends or fell before round n).

<!-- BEGIN FOLDING -->
| Configuration | Ring | Folding merge | Safe by Lemma C | Words left over | Settled within the list | Settled with helpers | Rounds with helpers |
|---|---|---|---|---|---|---|---|
| 2 | 7 | {1, 3}, {4, 7} | yes | 3 | 3 | 3 | 1 |
| 24 | 8 | {1, 3}, {4, 8}, {5, 7} | yes | 11 | 6 | 11 | 6 |
| 324 | 9 | {1, 3}, {4, 9}, {5, 8} | yes | 12 | 10 | 12 | 4 |
| 567 | 10 | {1, 3}, {4, 10}, {5, 9}, {6, 8} | yes | 32 | 7 | 32 | 7 |
| 622 | 11 | {1, 3}, {4, 11}, {5, 10}, {6, 9} | yes | 39 | 22 | 39 | 5 |
| 633 | 12 | {1, 3}, {4, 12}, {5, 11}, {6, 10}, {7, 9} | yes | 99 | 24 | 99 | 8 |
<!-- END FOLDING -->

  **Withdrawn:** an earlier version said that for 567 and 622 many of the words "are not settled by any chain of Kempe steps
  on the ring", so that the merge "cannot be used there", and that two rounds are enough for 324. All this was false. The
  program behind it had allowed only words left over on the way, which is the column "within the list". With helpers all
  words of all six fall. So Kempe steps do not exclude this merge for any of them, and it is safe by Lemma C. Whether it
  gives a *short* list was not decided.
- For 24 the argument in section 4 uses that only two ring vertices have the merged colour. With more fives in the path the
  lists of the middle fives are no longer all in the other three colours, and no replacement was found. For 622 the shortest
  list found has 44 lines for a merge that leaves 37 words, too long with the rest; for 633 no list was looked for. (L013 has a list for 622 with 106 things to check, word by word 154, a candidate; the
  later draft [L016](draft-L016-odd-fans.md) proves 622 in words, without a list, and [L017](draft-L017-even-fans.md) proves 633, also without a list.)
- **Configuration 26.** The best merges with added edges found (called *reducers* below) have 5 to 12 words that do not
  extend, but these lie deep: every derivation found passes through many helpers. Tried: all non-crossing merges with added
  edges that pass Lemma C, also with one new vertex in the disc; contracts of RSST's kind; families of swaps that must be
  compared with all patterns (with 18 such families the count falls to 71, word by word 98, not counting the comparisons;
  this second list is not in the repository); lemmas on all parts. Allowing a lemma to speak about a part at its place in K,
  using what K has outside, gave no smaller count in the searches made.
- **One argument for all chains of three fives, or for all triples of fives behind a vertex, was looked for and not found.**
  See the end of section 4: the half about the fives is one argument, but in the searches the other half held without
  exception only rarely. For 28 and 325 (ring 10), where only two kinds of labels are exceptional, the lists found have 67
  and more swaps.
- **30, 31, 326, 333 and 569** came up in this search; the lists found give counts of 75 to 88, too many. For 16, 42, 44,
  69, 92, 93, 114, 115, 332, 408 and 574 with these reducers the lists found have 96 to 586 swaps, and for 11, 29, 43 and
  442 none was found. (92 and 93 have proofs in words in L010.) (Later, for ring size 10: the draft
  [L015](draft-L015-ring-10.md) has case steps for 11, 28, 29, 30, 31, 325 and 326. By the two counts here they have, in
  this order, 81 / 121, 90 / 149, 95 / 140, 54 / 107, 43 / 90, 75 / 86 and 69 / 129, so 30 and 31 are within 60 by the first
  count, and none is word by word.)
- **Contracts instead of merges with added edges.** All contracts tried were special cases of the drawings of section 1, with
  more words to check. For 3 the program was too slow and was stopped; for 25 and 324 it was not finished.
- **Configuration 12** with a lemma on parts: 29 things to check, against 27 in L010, which stays the better proof.
- One could also add new vertices in the disc, fewer than K has, with an argument like that of Lemma 1. This is not used.
  L013, section 5, has the proof.

## 8. Relation to L010 and L011

L010 has proofs of 12, 21, 24, 27, 38, 45, 46, 48, 82, 92, 93, 344, 350 and 383; L011 has 105, 107, 108 and 396. Nothing there
is replaced: for the configurations that occur twice there are now two proofs. For 105 the proof of L011 is in words, with
22 things to check by its own count, and the list here is a second proof. 349 was a candidate in L010 (64); the argument in
section 4 brings it below the limit. For 3 L010 has a checked list of 42 lines for another merge, which it calls a candidate
and did not write up. 4, 6, 7, 25, 324 and 355 have no other proof in L010 or L011. (324 has a proof in words in the later draft
[L016](draft-L016-odd-fans.md), with all fans for odd k; it has no list, so neither count applies to it.)

**Later: L014.** The draft [L014](draft-L014-two-fronts-and-tables.md) proves 45, 46, 70, 71, 72, 92, 93, 107 and 108 by one
argument in words. It also has case tables for some configurations that sections 6 and 7 name as candidates or as too long.
Its own count is kinder than the two here, so both are given; "List" is the first count of this draft.

| Configuration | Own count of L014 | List | Word by word |
|---|---|---|---|
| 26 | 53 | 94 | 101 |
| 30 | 53 | 113 | 160 |
| 31 | 42 | 121 | 158 |
| 325 | 40 | 102 | 109 |
| 326 | 49 | 74 | 108 |
| 11 (candidate) | 67 | 108 | 136 |
| 29 (candidate) | 64 | 147 | 181 |
| 115 (candidate) | 90 | 153 | 213 |
| 567 (candidate) | 64 | 86 | 114 |

By the first count of this draft none of them is within the limit of about 60.

**Older proofs by lists.** Older lists for all six stand in `results/merge_chains/` and `results/part_lemmas/`, and for
all but 355 they are printed in `notes/merge-chains-proofs.md` and `notes/part-lemmas-proofs.md`. The second kind rests
on the drafts L007 and L008. With the lines for the merge or contract it has 48 lines for 4, 100 for 6, 106 for 7, 50
for 25, 59 for 324 and 141 for 355. (A longer search, in `results/part_lemmas_shorter/`, has 84 for 6, 97 for 7, 54 for
324 and 132 for 355.) Lines are counted there by other rules, so these numbers cannot be compared with those of the
table in the head.

## 9. Programs

`python -m src.check_added_edges` and `python -m src.test_added_edges` (a few seconds, and one to two minutes). They need
`numpy` for the table of section 7 and the sentence on 4 (through `src/reducibility.py`). The tools are in `src/added_edges.py`, the arguments of section
4 in `src/added_edges_words.py`, the tables and this text in `src/added_edges_draft.py`. They were written anew from the
definitions; from the rest of the repository come the data file, the tests for Lemma C (`src/merge_walk.py`,
`src/stage3_small_identities.py`) and the Kempe orbits. Results of 2026-12-24:

- **Lemmas on parts**: that the lists of a shape fit together, with one walk around it that passes the positions in order;
  every line of every lemma; every family against every pattern, and that a family called window, fan or tail family is one.
- **Every file**: the lists of neighbours against the data file; the merge proper, non-crossing, and drawable with the added
  edges; every path with only the vertices named counted on its two sides; that all pairs for the safety and for (a) and (b)
  are there, and once more the safety with the repository's own test of Lemma C; every word that is said to extend; **that
  these words and those left over are all words**, and that those left over do not extend; every part (one walk, its shape
  read in one direction, colours, word); every swap; every symmetry; that the words left over are entries or settled by a
  symmetry; the marks "helper"; both counts.
- **The five arguments of section 4**, for every labelling: the colourings, the parts with their rings and words, and the main
  conditions are taken from this text and carried out as they stand here; the rules are compared with all colourings, both
  ways; the numbers for the reader, their sums, the pairs and the lines of lemmas.
- **The table of section 7**; the sentence on 4 in section 1 for all 90 merges that pass Lemma C; the example for (b).
- **This text**: what stands between the marks `BEGIN` and `END`, and those sentences with numbers outside the marks
  that `check_draft` in `src/added_edges_draft.py` looks for: how many proofs there are and which of ring size at most
  9, which stay within 60 word by word, the numbers of shapes, lemmas, lines, tests for (b) and families, the merges and
  added edges of 3 and 4 in section 5, and in section 6 the two counts and the 17 for 236 and 390. **Other numbers and
  sentences of the prose are not compared**, for example the arcs in the example of section 3, the 58 in section 6, the
  numbers taken from L010, L011 and the older proofs in section 8, and in section 4 the merges, added edges, degrees and
  neighbours and the names of the lemmas (the programs take these from the data file or have their own copy, and test
  that).
- **Damage**: `src/test_added_edges.py` changes the files, this text, and formulas in text and program at once, one place at a time;
  11732 changes are refused, each for a reason expected; 74 more give another right line, which is shown separately (a
  second colouring that fits, or a second name for a small family). It also computes readings, walks, blocks, families, words
  and rounds in a second way, and that no word of an entry or a lemma is in the largest consistent set of its ring.

**By hand only** (no program checks them): the proof of (∗) and of Lemma 1; that L008 may be used for parts and
symmetries as section 2 says; Lemma C and what is taken from L004, L007, L008, L010 and RSST; in section 4 the reasons,
that is the sentences between the formulas, and the numbers for the reader other than the pairs, the lines, and for 24
entry 3; the column "In L010 or L011"; and in sections 4 (end) and 7 all that is said to come from programs that are not
in the repository.

## Record

- **Errors made and corrected before the first reading.** Condition (b) of Lemma 1 was missing at first; an added edge between
  two unmerged vertices could then become a loop. All reducers were computed again with it. The first program that walks
  around a part did not test its starting edge and gave wrong shapes; found by comparing with L008's walk. The first count
  forgot words settled by symmetry. In a greedy grouping of words by parts a rounding bonus made the program stop early; seen
  because it reported that no grouping exists where single words had one. In section 4 the word abcdcbcd on the way for 24 was
  first put into the wrong case.
- **Found by the first reader**: the false statement on the folding merge (section 7); that the count is kind in three
  respects and not in one, so that both counts are printed now; that no list said which end of an added edge serves for (b);
  and gaps in the first checker (most columns of the table and the kinds of the families were not compared).
- **Second reading, 13 corrections**, each checked again before it was taken in; none was rejected, and none changes a merge, a
  list or an argument. Rule P and the symmetry rule were stated for K alone, but section 3 uses both inside shapes; L008
  proves the wider form. A part was not said to be non-empty and connected, nor that shapes have to agree in one direction.
  "Symmetry", "placing", "reducer" and "exceptional kind of labels" were not defined; the last definition was compared with
  the program of the search. The end of section 4 did not say which vertices are merged. The text rested on an older version
  of section 1 of L010 that lacked two assumptions (r ≥ 6, and no edges between ring vertices but the ring edges). In 349 no
  colour was named for 18 in the second attempt. Several sentences said "there is none" where "none was found" is meant. The
  others are clearer wording: which graph is meant in the proof of Lemma 1, the double use of "S1", "block" and "fan", that
  there is no circle in 24, out-of-date references, and the status of the insertions in L008.
- **When this text was put into the repository** the checkers were written anew. All counts came out the same. In four lines
  of the lemmas on parts the mark "(as …)" was missing (in P12, P21, P23 and P33); it is added. That the folding merges pass
  Lemma C was left open before and is computed now. The first run of the damage test found a fault in the
  new checker: for a part with no words at the start of a list it stopped with a program error and did not refuse. One
  sentence of the test itself was wrong: a walk around a part may have a single position.
- **Third reading**, of this file. No proof, list, lemma or table row was refuted. Each finding was tested again before
  the text was changed. (1) Section 9 said that the numbers named in the head and in sections 3, 5 and 6 are compared.
  That was false: a copy with "14 configurations of ring size at most 9", "ten more are here", or a wrong merge for 3 in
  the prose of section 5 was accepted. These places are compared now, and section 9 says what is not. (2) Section 5
  counted 349 among the proofs of L010, where it is a candidate, and said that those of L010 have more to check "by the
  counts in the table"; for the count word by word that is false for nine of the ten. A sentence in L010 that points
  here said the same and is mended too. (3) Section 8 said that 4, 6, 7, 25, 324 and 355 have no other proof "in these
  drafts" and was silent on the older proofs by lists, which all six have. (4) In 24 the number for the reader left out
  entry 3, a part with its colours, which the list counts; it is 22 and not 21. (5) In 48 (A) the letters y and z were
  used without saying what they are: a sentence on this was lost when the text was put into this file. (6) The new
  comparisons add nine changes to the damage test (11723 before). Row 633 of the table in section 7 was not reached by
  the third reader's program; it rests on the program here.
- **Limits.** Lists and arguments are those found, not shown to be shortest.
