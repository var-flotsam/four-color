# L015 — The configurations of ring size 10: merges with added edges, parts, and case steps

**Status:** draft (hand proofs and tables; the finite steps are checked by computer, see section 9; not adopted; not
formalized). Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* Three readers, one after the other, with programs written separately. None refuted a proof, a lemma or a
line of a derivation. The first found wrong statements about the counts and about earlier drafts.
The second read the mended text and asked for twelve corrections; among them were one false sentence in the proof of
the Remark in section 8, and a statement on configuration 36 that claimed too much. The third read this file and the
files of the derivations, and found several false sentences in the prose, on symmetries, on the lemmas of L012, on the
lists of L007 and on the triangle of three fives. See "Record" at the end. The corrections made after that have been
read by nobody else.

**What it rests on.** The **draft** [L012](draft-L012-added-edges.md): Lemma 1 on added edges with its conditions (a)
and (b), Rule P, section 2 on symmetries, and its two ways to count. Section 1 of the **draft**
[L010](draft-L010-merge-and-walk.md) with rules (S1) and (S3). Through these it rests on the adopted L004, the
**drafts** L007 and L008, and on the statements of Robertson, Sanders, Seymour and Thomas (RSST), *The Four-Colour
Theorem*, J. Combin. Theory Ser. B 70 (1997), as those drafts quote them. The paper was not opened.

**The derivations may rest on L021 and L021b instead of L004, L007, L008 and (3.3).** The later draft
[L021](draft-L021-one-foundation.md) and its continuation [L021b](draft-L021b-foundation-for-lists.md) prove all rules that
the derivations use, the case steps and the tables of two sides included, from (2.1) alone. Of L012 the terms and the
ways to count are then still used, of L010 the terms. No derivation changes; section 5 of L021b names the passages that
would change. Section 8, on what cannot work, keeps its bases.

*Words used without repeating them.* From L010: minimal counterexample, ring, S, proper, non-crossing, safe, C1, C3
and C4, change edge, split, pattern, block of a pattern, window. From L012: configuration K with ring 1, …, 10, word,
block of a merge, drawable, added edge, part, shape, S(L), symmetry. A *reducer* is a merge together with its added
edges (there may be none). A *five* is a vertex of K of degree 5. *Adopted* means: it stands in `lemmas/`. A
*derivation* is the content of one file in `results/case_steps/`. "Not found" never means "does not exist".

**What is claimed.** RSST's list has 31 configurations of ring size 10. For 30 of them, all but 36, there is a
complete derivation, a hand proof in the form of tables. How many of these are short enough for a reader depends on
the count. The reference counts are the two columns of L012; the limit that was set for this work is about 60 things
to check.

<!-- BEGIN HEAD -->
| Count | At most 60 | Configurations (List / Word by word) |
|---|---|---|
| **List** | **11 of 31** | 14 (53 / 94), 19 (16 / 52), 30 (54 / 107), 31 (43 / 90), 45 (22 / 69), 46 (39 / 77), 48 (24 / 58), 77 (16 / 53), 113 (47 / 89), 329 (60 / 103), 344 (34 / 74) |
| **Word by word** | **3 of 31** | 19, 48, 77 |
| only by a kinder count of this text | 6 | 11 (81 / 121), 29 (95 / 140), 33 (85 / 126), 325 (75 / 86), 326 (69 / 129), 567 (63 / 100) |
<!-- END HEAD -->

As in L012, a derivation with more than 60 by the column List is called a **candidate** and not a result, whatever the
kinder count says. For 36 there is no proof here, and section 8 says what cannot give one.

**Later: L018.** The draft [L018](draft-L018-ring-11-and-shorter.md) has shorter derivations by List for twelve of these configurations (List / Word by word):
11 (70 / 111), 13 (82 / 134), 14 (47 / 88), 28 (80 / 138), 29 (84 / 126), 31 (35 / 82), 33 (72 / 114), 117 (76 / 140), 325 (57 / 80 and 54 / 113), 326 (53 / 107), 329 (59 / 100),
and 567 (59 / 93). With 325, 326 and 567 there are 14 of the 31 within 60 by List. By Word by word there are still only 19 (52), 48 (58) and 77 (53). The tables here do not take this into account.

(The later draft [L019](draft-L019-rows-of-fives.md) treats 113, 329 and 344 as members of families with a hub of any
size, 344 in words and the others by tables that programs have checked. It has no lists, so neither count applies to it.)

## 1. The method

For each of the 30 configurations, all but 36, a reducer with at most three added edges is given that satisfies Lemma
1 of L012. So if K appears in a minimal counterexample, S contains a word that is constant on the blocks of the merge
and has different colours at the ends of every added edge. The proof shows that no such word is in S, by these rules:

- **(S1)** A word that extends to a 4-colouring of K is not in S.
- **(S3)** Let w be in S, and let a split of the four colours into two pairs be given. Then w has a pattern for this
  split such that every word is in S that comes from w by exchanging the two colours of each pair at the positions of
  some of its blocks.
- **Rule P.** Suppose the vertices of K outside a part L can be coloured so that all is proper and the word that then
  stands on the ring of L is not in S(L). Then the word on the ring of K is not in S.
- **Symmetries.** A word is not in S if a symmetry of K carries it to a word that has been shown not to be in S by
  these rules. The same holds for a symmetry of a shape and S(L) (L012, section 2).

**Case steps.** The words are named so that the split is always ab | cd. For a pattern, D(p) is the block that
contains the position p. A case step is a list of cases for one word or several. A case has a condition and one or two
blocks to swap. The conditions are p ~ q (the positions p and q are in one block of the pattern), p !~ q (they are
not), and p = x, p != x (the letter at the position p; this only separates the words of a step for several words). The
cases are read from above, and the first one whose condition holds applies. The last one has no condition, so some
case always applies.

**Lemma 1.** *Let w be a word. Suppose that for every pattern of w for the split ab | cd the word that results from
the case that applies is not in S. Then w is not in S.*

*Proof.* Suppose w is in S and take the pattern that (S3) gives. The case that applies swaps the block D(p), or the
union of the blocks D(p) and D(q) of this pattern, which may be the same block, and may be of different types; each
exchanges the colours of its own pair. By (S3) the result is in S, a contradiction. ∎

The same holds with S(L) in place of S for a part L, because (S1) and (S3) hold for S(L). In a step for several words
the lemma is used for each word by itself. A step refers only to lemmas, parts and steps that stand before it, so
there is no circle. (A window with k swaps is a case step with k cases. For the fans and tail families of L010 a case
would have to swap more than two blocks; Lemma 1 holds for them with the same proof. No step here needs that.)

**Two sides.** Suppose that K without a vertex h falls into two sides with no edge between them. The *arc* of a side
consists of the ring neighbours of the side and of h. Give h a colour that no ring neighbour of h has. A side is
*continued* if its vertices can be coloured to fit the arc and h. It is *refuted* if, after its vertices outside a
part L have been given colours that fit, the ring of L shows a word that is not in S(L).

*If both sides are continued with this colour of h, the word extends. If one is continued and the other refuted, the
word is not in S.* The first is clear. In the second case h, the first side, and the rest of the second side have
colours, and L lies in the second side, so no neighbour of L is without a colour or a position; Rule P applies. ∎ If
both are refuted nothing follows.

Whether a side is continued or refuted depends only on the word on its arc and the colour of h, up to renaming. So a
table with a row for each arc is enough. To settle a word, rename the colours of both rows so that they agree with the
word. Then look for a colour of h that both rows have, and with which at least one of the two sides is continued. A
colour of h that does not occur on the arc of a row stands for every such colour. L012 proves 45, 349 and 350 in words
in this way.

## 2. How to read the files, and what is counted

- **neighbours, paths, condition (b)**: as in L012. A few pairs are asked for by no merge and no added edge; they show
  that two images are different, which the count of another path uses.
- **words**: colours of the vertices of K in the order of their numbers; "allows" lists for the positions 1, …, 10 the
  letters that no neighbour in K has. Below stand the words that extend by them, renamed to fit. **left over**: all
  other words that the reducer allows, in standard form.
- **two sides** (in place of words): h, the two sides with their arcs, and the rows. "with" gives colours of the side
  in the order of the numbers; "by part" is Rule P.
- **part n**: Rule P for a part of K, with the words that it settles. "w as v" means that w, renamed to v, fits the
  colours.
- **step n**: a case step with its words. Under each case stand all results that occur for its words and all patterns:
  "E" with a colouring of K that fits, or the part, step or lemma that has the result. "(as v)" gives the standard
  form of the result; "(as v, read i₁ i₂ …)" means that the letters at the positions i₁, i₂, … form v, and that this
  reading is a symmetry of K, in a lemma or a part one of the shape. Any such symmetry will do, as section 1 says; it
  need not respect the reducer. Results that do not occur are not listed, but the conditions are still tested in the
  order of the cases. In this text a case and its results can stand on one line, with "->" between them, and the
  neighbours of several vertices, with ";"; in the files each has a line.
- **symmetry** (the section with this name): symmetries of K that also *respect the reducer*. Such a symmetry carries
  blocks of the merge to blocks, and each added edge to an edge between the same two blocks as some added edge (a
  vertex that is not merged is a block by itself). So allowed words go to allowed words. The added edge need not go to
  an added edge: in 11 the edge 1–7 goes to 5–9, and {1, 9} and {5, 7} are blocks. A word left over that is in no part
  and no step is settled if one of the symmetries of this section carries it to a word that is in one.
- **by symmetry**: the same for a single word, with the part or step named, and by any symmetry of K.

<!-- BEGIN READINGS -->
Inside the steps 150 references to a part or a step are read by a symmetry of K. For 37 of them it does not respect
the reducer: 21 in 112, 6 in 326, 8 in the second proof of 326, 2 in 567.
There are 3 lines "by symmetry", one each in 326, the second proof of 326 and 567, and none respects it.
<!-- END READINGS -->

**What is counted.** *The reference counts are the two columns of L012, read for case steps as in L014.* A *result* is
a pair (word of a step, new word), up to the names of the colours.

- **List**: one for each pair in the table of paths, for each colouring, for "no word is missing", for each part with
  its colours, for each result, for each word that is settled only by a symmetry, and for each result (or part) in the
  lemmas used, directly or not.
- **Word by word**: the same, but one for each word that extends in place of one for each colouring, and one for each
  word settled by a part in place of one for each part.
- **Kinder count**: as List, but in place of the results one for each line under a case, here and in the lemmas. Where
  a file prints this count, the parts are among its "lines": 27 lines in 329 are 9 parts and 18 lines under cases. A
  line under a case stands for several patterns, often for several words, and may name several results. It is close to
  the main count of L014, which however counts one for each symmetry and not one for each word that it settles. It is
  printed only besides the other two and decides nothing.

*Two sides.* L012 has no rule for the tables. Here a *cell*, a colour of h in a row, counts one under List: it is one
colouring or one part with its colours. Under Word by word every word that the tables settle counts one. None of the
three is an upper bound for the work: different patterns that give the same word count once.

## 3. All configurations of ring size 10

A star marks those with a non-empty largest consistent set (section 8); they need a reducer in any proof by the rules
(S1) and (S3) for the ring of K. "Earlier" has the smallest entries, by List, in the tables of L012, L013 and L014
(List / Word by word); "L006" means an adopted proof. L010 has proofs of 45, 46, 48 and 344, and L014 one of 45 and 46
in words, counted by other rules. Bold: at most 60.

<!-- BEGIN TABLE -->
| Configuration | Vertices of K | Merge; added edges | Words / left over | List | Word by word | Kinder count | By two sides: List / Word by word (kinder) | Earlier |
|---|---|---|---|---|---|---|---|---|
| 9 | 7 | {4, 6, 8}; 1–3, 1–8, 1–9 | 72 / 38 | 102 | 140 | 80 |  | L014: 154 / 160 |
| 10 | 7 | {1, 9}, {4, 6}; 1–3, 1–6, 6–8 | 72 / 38 | 111 | 150 | 84 |  | L014: 176 / 199 |
| 11 * | 7 | {1, 9}, {2, 4}, {5, 7}; 1–7 | 54 / 10 | 81 | 121 | 60 |  | L014: 108 / 136 |
| 13 | 6 | {1, 9}, {4, 6}; 1–6, 1–7, 2–6 | 72 / 14 | 88 | 142 | 63 |  | L014: 118 / 156 |
| 14 | 6 | {3, 5, 7, 9}; 1–9 | 54 / 5 | **53** | 94 | 38 |  | L014: 61 / 94 |
| 19 | 7 | {1, 3, 5, 7, 9}; none | 41 / 0 | **16** | **52** | 16 |  | L006 |
| 28 | 7 | {1, 3, 9}; 3–5, 3–6, 3–7 | 72 / 15 | 90 | 149 | 64 |  |  |
| 29 * | 7 | {1, 7}, {3, 5}; 1–5, 7–9 | 72 / 28 | 95 | 140 | 59 |  | L014: 147 / 181 |
| 30 | 8 | {1, 5}, {7, 9}; 1–3, 6–10 | 72 / 18 | **54** | 107 | 46 | 69 / 121 (54) | L014: 113 / 160 |
| 31 | 8 | {1, 3, 5, 7}; 7–9 | 54 / 13 | **43** | 90 | 31 | **49** / 88 (41) | L014: 121 / 158 |
| 32 * | 6 | {1, 6, 9}, {3, 5}; none | 54 / 50 | 266 | 279 | 191 |  |  |
| 33 | 6 | {2, 4}, {5, 7, 9}; 1–9 | 54 / 5 | 85 | 126 | 55 |  | L014: 171 / 182 |
| 34 * | 6 | {1, 9}, {5, 7}; 1–7, 2–7, 3–7 | 72 / 12 | 119 | 171 | 87 |  |  |
| 35 * | 6 | {5, 7, 9}; 1–9, 2–9, 3–9 | 72 / 11 | 141 | 200 | 97 |  |  |
| 36 * | 6 | no proof (section 8) |  |  |  |  |  |  |
| 37 | 6 | {1, 3, 5, 9}; 6–8 | 54 / 27 | 129 | 155 | 96 |  |  |
| 45 | 9 | {1, 5, 7, 9}; 1–3 | 54 / 4 | **22** | 69 | 20 | **29** / 69 (27) | L012: 21 / 68 |
| 46 | 9 | {1, 5, 7, 9}; 2–4 | 54 / 4 | **39** | 77 | 33 | **41** / 77 (35) | L012: 36 / 74 |
| 48 | 7 | {2, 4, 6, 8, 10}; none | 41 / 6 | **24** | **58** | 22 |  | L012: 24 / 58 |
| 77 | 8 | {1, 3, 5, 7, 9}; none | 41 / 0 | **16** | **53** | 16 |  | L006 |
| 111 | 6 | {1, 3, 5}, {6, 8, 10}; none | 41 / 11 | 129 | 161 | 92 |  |  |
| 112 * | 6 | {1, 3, 5}; 5–7, 5–8, 5–9 | 72 / 14 | 217 | 273 | 146 |  |  |
| 113 | 7 | {1, 7, 9}, {3, 5}; 2–6 | 54 / 20 | **47** | 89 | 37 |  | L014: 106 / 135 |
| 117 * | 7 | {1, 9}, {3, 5}; 1–5, 1–6, 1–7 | 72 / 14 | 94 | 157 | 62 |  |  |
| 325 | 7 | {1, 3, 9}, {4, 6, 8}; none | 41 / 33 | 75 | 86 | 53 | 72 / 108 (50) | L014: 102 / 109 |
| 326 | 8 | {1, 5, 7}; 2–4, 7–9 | 72 / 36 | 69 | 129 | 45 | 74 / 128 (51) | L014: 74 / 108 |
| 327 * | 6 | {4, 7, 9}; 1–9, 2–9 | 72 / 32 | 140 | 187 | 107 |  |  |
| 328 * | 6 | {4, 6}, {8, 10}; 2–6, 2–7, 2–10 | 72 / 24 | 210 | 254 | 157 |  |  |
| 329 | 7 | {1, 3, 7, 9}; 3–5 | 54 / 21 | **60** | 103 | 51 |  | L014: 137 / 164 |
| 344 | 8 | {1, 3, 7, 9}; 3–5 | 54 / 5 | **34** | 74 | 31 |  | L012: 35 / 75 |
| 567 | 7 | {1, 3, 5}, {7, 10}; none | 54 / 20 | 63 | 100 | 56 |  | L013: 60 / 96 |
<!-- END TABLE -->

<!-- BEGIN NUMBERS -->
- **By two sides** 31, 45 and 46 have at most 60 by List (49, 29 and 41). Word by word none has:
  30, 31, 45, 46, 325 and 326 have 121, 88, 69, 77, 108 and 128.
  They use the reducer in the table, only 325 has another one, {1, 6}, {2, 5}, {7, 10} without added edges. For 30, 31, 45, 46, 325 and 326
  the two tables leave 4, 2, 0, 2, 4 and 8 words over.
- **New by List:** 14, 30, 31, 113 and 329 have here their first proof with at most 60 in L012 to L015. 45, 46, 48 and 344 had one
  before, and 19 and 77 are adopted.
- **Longer here** than before, by both columns: 45 (22 / 69 against 21 / 68), 46 (39 / 77 against 36 / 74), 567 (63 / 100 against 60 / 96).
  By List shorter and Word by word longer: 326 (69 / 129 against 74 / 108).
- **All together:** the 11 derivations with at most 60 by List have 388 things to check, Word by word 846, if each lemma
  counts once. The 17 with at most 60 by the kinder count have 827 and 1519 (641 by the kinder count).
- **The library** for everything has 15 shapes and 34 lemmas with 72 lines and 112 results.
- **Pairs that serve only the count of another path:** in 9 the pair 4, 7; in 77 the pair 3, 10; in 325 (two sides) the pairs 2, 4 and 7, 9; in 327 the pair 4, 6.
<!-- END NUMBERS -->

*Old long proofs.* The table does not say that nothing else is known. For each of the 633 configurations there is a
long list of Kempe steps that a program accepts (L007).

<!-- BEGIN OLD -->
By L007's own count of lines, with those that justify the reducer, 19 and 77 have 51 and 52 and so at
most 60, 48 and 344 have 82 and 100, and the other 27 configurations have 128 to 890.
<!-- END OLD -->

These numbers are not those of the table: L007 has one line for each word that extends and one for each swap.

*13 is a matter of the rule by the kinder count.* Six of its words are settled by one symmetry and each counts. With
one for the symmetry instead, as in L014, 13 would have 58. It would have 83 by List and 137 Word by word, and is a
candidate either way.

## 4. The library of lemmas on parts

The lemma Q*n* says: the word given is not in S(L) for any part L of that shape in a minimal counterexample. Vertices
of a shape are A, B, …, the positions of its ring 1, 2, … The proofs stand in `results/case_steps/parts.txt`. In
brackets: the lines of the proof, its results, and the lemmas that it uses.

The names Q*n* and P*n*, those of L012, belong to two lists that overlap.

<!-- BEGIN SAME -->
11 of the 34 say the same as a lemma of L012, for the same shape and the same word:
Q1 = P1, Q4 = P9, Q5 = P10, Q6 = P3, Q7 = P4, Q8 = P5, Q9 = P6, Q11 = P11, Q12 = P12, Q33 = P22, Q34 = P23.
<!-- END SAME -->

The proofs here are written as case steps, and the word may stand there with other names for the colours. The other
lemmas do not stand in L012, though some of their shapes do.

<!-- BEGIN LIBRARY -->
```
shape 1, ring 6, A: 1 2 3 B 6; B: A 3 4 5 6
   Q1 acadbc (2, 4)
shape 2, ring 8, A: 1 2 3 4 B 8; B: A 4 5 6 7 8
   Q2 acacadbc (2, 5)
shape 3, ring 8, A: 1 2 3 4 5 B 8; B: A 5 6 7 8
   Q3 acacadbc (2, 6)
shape 4, ring 7, A: 1 2 3 B C 7; B: A 3 4 5 C; C: A B 5 6 7
   Q4 acacbdb (2, 3); Q5 acbcbad (2, 3, Q4)
shape 5, ring 7, A: 1 2 3 B 7; B: A 3 4 C 7; C: B 4 5 6 7
   Q6 acacbcb (2, 3); Q7 abacadb (2, 2, Q6)
shape 6, ring 8, A: 1 2 3 4 B C 8; B: A 4 5 6 C; C: A B 6 7 8
   Q8 acbdcdad (2, 3); Q9 acbdadcd (2, 3); Q10 acbdbdad (3, 5)
shape 7, ring 9, A: 1 2 3 4 5 B 9; B: A 5 6 C 9; C: B 6 7 8 9
   Q11 acacadadc (2, 6); Q12 ababacadb (2, 2, Q11)
shape 8, ring 9, A: 1 2 3 4 5 B C 9; B: A 5 6 7 C; C: A B 7 8 9
   Q13 acabacbdb (2, 3)
shape 9, ring 7, A: 1 2 3 B C 7; B: A 3 4 D C; C: A B D 6 7; D: B 4 5 6 C
   Q14 acadbcb (2, 4); Q15 acbabad (2, 2); Q16 acbabcd (2, 2, Q14); Q17 abcadad (3, 3, Q15 Q16)
   Q18 acacbdc (3, 5, Q17)
shape 10, ring 9, A: 1 2 3 B C 9; B: A 3 4 5 D C; C: A B D 7 8 9; D: B 5 6 7 C
   Q19 acacbcbdc (2, 6); Q20 ababcbdcb (2, 2, Q19)
shape 11, ring 9, A: 1 2 3 4 B C 9; B: A 4 5 6 D C; C: A B D 8 9; D: B 6 7 8 C
   Q21 acacdbcbc (2, 6); Q22 ababcdbcb (2, 2, Q21); Q23 acacbcdbc (3, 4, Q22); Q24 ababcbcdb (2, 2, Q23)
shape 12, ring 9, A: 1 2 3 4 B C D 9; B: A 4 5 6 C; C: A B 6 7 D; D: A C 7 8 9
   Q25 acabcadcb (2, 3); Q26 acbdcbacd (2, 3, Q25); Q27 acbdcabcd (2, 4, Q25)
shape 13, ring 9, A: 1 2 3 B 9; B: A 3 4 C D 9; C: B 4 5 6 D; D: B C 6 7 8 9
   Q28 acacbdcbc (4, 4); Q29 ababcdacb (2, 2, Q28)
shape 14, ring 9, A: 1 2 3 B 9; B: A 3 4 C 9; C: B 4 5 D 9; D: C 5 E 8 9; E: D 5 6 7 8
   Q30 abcbdadac (1, 1, Q7); Q31 acacdadab (2, 3, Q30); Q32 acbcababd (2, 3, Q31)
shape 15, ring 9, A: 1 2 3 B 9; B: A 3 4 C 9; C: B 4 5 D 9; D: C 5 6 E 9; E: D 6 7 8 9
   Q33 ababcacdb (1, 1, Q7); Q34 ababcadcb (2, 2, Q33)
```
<!-- END LIBRARY -->

The proofs of those that the derivations printed in sections 5 and 6 use. (The second proofs of 30 and 46, which are
not printed here, use Q10, and Q11 and Q12, as well; these stand in `results/case_steps/parts.txt`.)

<!-- BEGIN LEMMAS -->
```
Q1. acadbc
     if 3 !~ 5: swap D(3) -> E da: acbdbc, bcbdbc
     otherwise: swap D(6) -> E bc: acadbd, adadbd
Q6. acacbcb
     if 3 !~ 7: swap D(1) -> E dbd: bcacaca, bcacbca
     otherwise: swap D(2) -> E cda: adacbcb
Q7. abacadb
     always: swap D(3) u D(6) -> E dcb: babdaca -> Q6: babcbca (as cbcbaba, read 6 5 4 3 2 1 7)
Q30. abcbdadac  part C D E, colours A = d, B = a, ring 6 7 8 9 B 4 5 shows adacabd: Q7 (as abacadb)
Q31. acacdadab
     if 2 !~ 5: swap D(4) -> E dcadb: acadcacab, acadcadab
     otherwise: swap D(1) u D(6) -> Q30: bcacdbdba (as abcbdadac)
Q32. acbcababd
     if 2 !~ 9: swap D(2) -> E cabcd: adbcababd, adbdababd
     otherwise: swap D(3) u D(7) -> Q31: acacbabad (as ababcacad)
```
<!-- END LEMMAS -->

*Example.* Q1, two adjacent fives. In acadbc the change edges for ab | cd are 1|2, 2|3, 3|4, 4|5, 5|6 and 6|1, so
every position is an arc by itself. If 3 and 5 are in different blocks, the block of 3 can only be {3} or {3, 1}.
Swapping it gives acbdbc or bcbdbc, and A = d, B = a fits both. If 3 and 5 are in one block, the pair that they form
separates 4 from the others; the block of 6 is {6} or {6, 2}. Swapping it gives acadbd or adadbd, and A = b, B = c
fits both.

## 5. Three proofs in full

### Configuration 329

The words that extend can be described without the list. Let lᵢ be the letter at position i, and a the letter of 1, 3,
7 and 9. **A word extends exactly if there is a colour h in {l₄, l₅}, not in {l₂, l₈}, such that {l₆, l₁₀} is not the
pair of the two colours other than a and h.** *Proof.* 12 sees 3, 4, 5, whose letters are different, so its colour is
the one other than a, l₄, l₅. The vertex 13 can always have colour a: its neighbours 5, 6, 11, 12, 14 never have it.
Let h be the colour of 11. It is not a, not l₂, and not that of 12; so it is in {l₄, l₅}. Let x, y be the other two
colours besides a. The vertices 14, 15, 16 see h and a, so 15 has one of x, y, and 14 and 16 have the other one; it
must not be l₆ or l₁₀. This is possible unless {l₆, l₁₀} = {x, y}. The vertex 17 sees a, x and y, so it has colour h,
and h ≠ l₈. ∎ The two colourings in the table are the instances with h = l₄ and h = l₅.

<!-- BEGIN FILE 329 -->
```
configuration 329
ring 10
merge {1, 3, 7, 9}
added edges 3-5
neighbours
11: 2 3 12 13 14 15 16 1; 12: 3 4 5 13 11; 13: 12 5 6 14 11; 14: 13 6 7 15 11; 15: 14 7 17 16 11; 16: 15 17 9 10 1 11
17: 15 7 8 9 16
paths
| 1, 3 merged (C4) | 1, 11, 3 | ring 2; 12 |
| 1, 7 merged (C4) | 1, 11, 14, 7 | 12; 15 |
| 1, 9 merged (C4) | 1, 16, 9 | 11; ring 10 |
| 3, 7 merged (C4) | 3, 11, 14, 7 | 12; 15 |
| 3, 9 merged (C4) | 3, 11, 16, 9 | 12; ring 1 |
| 7, 9 merged (C4) | 7, 17, 9 | ring 8; 11 |
| 1, 5 different (C3) | 1, 11, 12, 5 | ring 2; 13 |
| 3, 5 different (C1) | common neighbour 12 | |
| 5, 7 different (C3) | 5, 13, 14, 7 | ring 6; 11 |
| 5, 9 different (C3) | 5, 12, 11, 16, 9 | 13; ring 1 |
words
abcdbda  allows bc bcd cd acd ad ab c bcd bc abc
   cdcdabcdca cdcdabcdcb cdcdabcbca cdcdabcbcb cdcadacdca cdcadacdcb cdcadacbca cdcadacbcb cdcadbcdca
   cdcadbcdcb cdcadbcbca cdcadbcbcb cbcadbcbcb cbcadbcbca cbcdabcbca cbcdabcdcb cbcdabcdca cbcadbcdcb
   cbcadbcdca cbcadacbcb cbcadacbca cbcadacdcb cbcadacdca
abcbdba  allows cd bcd cd acd ad ad c bcd cd acd
   cdcdadcdcd cdcdadcdca cdcdadcbcd cdcdadcbca cdcadacdcd cdcadacbcd cbcadacbcd cbcdadcdcd cbcdadcdca
   cbcadacdcd
left over
   ababcbabad ababcbacab ababcbacac ababcbacad ababcbadad ababcdabab ababcdacab ababcdacac ababcdacad
   ababcdadab abacbcacab abacbcacac abacbcacad abacbdabab abacbdacab abacbdacac abacbdacad abacbdadab
   abacdbacac abacdbadad abacdcacab
steps
part 1. 15 17, colours 11 = c, 12 = d, 13 = b, 14 = d, 16 = a, ring 8 9 16 11 14 7 shows abacdb: Q1
     ababcbabad as babacababd, abacdcacab as bdbacababd
part 2. 12 13 14 15 17, colours 11 = d, 16 = c, ring 3 4 5 6 7 8 9 16 11 shows abcbacacd: Q32
     ababcbacab, ababcbacad, abcabacbcd as bcabcbacad
part 3. 14 15, colours 11 = b, 12 = c, 13 = a, 16 = d, 17 = c, ring 13 6 7 17 16 11 shows abacdb: Q1
     abacbcacac as adabdbabab, abacbcacad as adabdbabac, abacdcadcb as acabdbadbc
part 4. 13 14 15, colours 11 = b, 12 = a, 16 = d, 17 = a, ring 12 5 6 7 17 16 11 shows abacadb: Q7
     ababcdacac as cdcdbacbcb, ababcdacad as cdcdbacbca, abacdbadad as cacdbacbcb, abcbdacdcd as adcdbacbcb
part 5. 13 14, colours 11 = b, 12 = a, 15 = d, 16 = a, 17 = b, ring 12 5 6 7 15 11 shows abacdb: Q1
     ababcdabab as cdcdbacdcd, ababcdadab as cdcdbacacd, abacdbacac as cacdbacdcd
part 6. 12 13, colours 11 = d, 14 = c, 15 = b, 16 = c, 17 = d, ring 3 4 5 6 14 11 shows abcdcd: Q1 (as dcdabc, read 4 5 6 1 2 3)
     ababcdacab, abacbdacac as acabcdabab, abacbdacad as acabcdabad
part 7. 15 17, colours 11 = c, 12 = a, 13 = b, 14 = d, 16 = a, ring 8 9 16 11 14 7 shows abacdb: Q1
     abacbdadab as bdbcdababd
part 8. 14 15, colours 11 = b, 12 = d, 13 = a, 16 = d, 17 = c, ring 13 6 7 17 16 11 shows abacdb: Q1
     abacbcacab as acabcbabac
part 9. 12 13 14, colours 11 = b, 15 = d, 16 = c, 17 = b, ring 3 4 5 6 7 15 11 shows abacadb: Q7
     abacadabab as adabacadad
step 1. acbadabdbd
     if 7 ~ 9: swap D(8) -> E dcbcacd: acbadabcbd
     if 1 !~ 9: swap D(1) u D(6) -> E dcacbac: bcabdbadbd, bcbadbadbd
     if 4 !~ 9: swap D(9) u D(10) -> part 3: bcbadabdac (as abacdcadcb)
     otherwise: swap D(2) u D(10) -> part 2: adbadabdbc (as abcabacbcd)
step 2. abcbdbcdcd
     if 2 !~ 6: swap D(1) u D(2) -> part 4: bacadbcdcd (as abcbdacdcd) -> step 1: bacbdbcdcd (as abcadacdcd)
     otherwise: swap D(8) u D(10) -> E dacacba: abcbdbdcdc
step 3. abacbdabab, acacdcadad
     if 2 !~ 8: swap D(8) -> E dbabcbd: acacdcacac, acacdcacad, acadcdacac, acadcdacad
     if 1 ~ 9: swap D(2) u D(4) -> E dcbcacd: babdadbaba -> part 2: adadcdacad (as ababcbacab)
        part 9: babdbcbaba (as abacadabab)
     otherwise: swap D(1) -> step 2: bcacdcadad (as abcbdbcdcd)
step 4. dcdcbcdada, acabcdabac
     if 4 ~ 7: swap D(5) -> E dcabcbd: acabdcabac -> step 3: dcdcacdada (as ababcbacac)
     if 7 !~ 9: swap D(4) u D(9) -> E badacdb: cdcdbcdaca
     if 6 ~ 10: swap D(7) u D(8) -> E bdacadc: acabcdbabc
     otherwise: swap D(10) -> part 2: dcdcacdadb (as ababcbacad) -> part 6: acabcdabad (as abacbdacad)
count
List: 10 pairs, 2 colourings, 1 (no word is missing), 9 parts, 22 results, 0 words by symmetry, 16 of lemmas: 60
Word by word: 10 pairs, 33 words that extend, 1 (no word is missing), 21 words of parts, 22 results, 0 words by symmetry, 16 of lemmas: 103
kinder count: 10 pairs, 2 colourings, 1 (no word is missing), 27 lines, 0 words by symmetry, 11 lines of lemmas: 51
lemmas Q1 Q6 Q7 Q30 Q31 Q32
```
<!-- END FILE 329 -->

### Configuration 31

Here a is the letter of 1, 3, 5 and 7. **A word extends exactly if there is a colour h ≠ a, l₄ such that {l₂, l₆} is
not the pair of the two colours other than a and h, and such that l₈ ≠ l₁₀ or l₈ = h.** *Proof.* The vertex 18 can
always have colour a, since 8, 9, 10, 15 and 16 never have it (9 because of the added edge). Let h be the colour of
11, and x, y the two others besides a. The vertices 12, 13, 14 see h and a. So 13 has one of x, y, and 12 and 14 have
the other one, which must not be l₂ or l₆. The vertex 17 sees a, x and y, so it has colour h, and h ≠ l₄. The vertices
15 and 16 have x and y in one of the two orders, 15 avoids l₈ and 16 avoids l₁₀. Both orders fail exactly if l₈ = l₁₀
is one of x, y. ∎ For h there are two colours other than a and l₄, and {l₂, l₆} cannot be the forbidden pair for both.
So every word with l₈ ≠ l₁₀ extends.

<!-- BEGIN FILE 31 -->
```
configuration 31
ring 10
merge {1, 3, 5, 7}
added edges 7-9
neighbours
11: 13 14 7 15 16 1 12; 12: 2 3 13 11 1; 13: 3 17 14 11 12; 14: 6 7 11 13 17 5; 15: 8 18 16 11 7; 16: 1 11 15 18 10
17: 13 3 4 5 14; 18: 15 8 9 10 16
paths
| 1, 3 merged (C4) | 1, 12, 3 | ring 2; 11 |
| 1, 5 merged (C4) | 1, 11, 14, 5 | 12; 15 |
| 1, 7 merged (C4) | 1, 11, 7 | 12; 15 |
| 3, 5 merged (C4) | 3, 17, 5 | ring 4; 11 |
| 3, 7 merged (C4) | 3, 12, 11, 7 | 13; 15 |
| 5, 7 merged (C4) | 5, 14, 7 | ring 6; 11 |
| 1, 9 different (C3) | 1, 16, 18, 9 | 11; ring 10 |
| 3, 9 different (C3) | 3, 12, 11, 15, 18, 9 | 13, 14; 16, ring 1 |
| 5, 9 different (C3) | 5, 14, 11, 15, 18, 9 | ring 6 and 7; 12, 13 |
| 7, 9 different (C3) | 7, 15, 18, 9 | ring 8; 11 |
words
abcbcbad  allows cd acd d bcd cd acd d ab abc ac
   dcdcdcdaca dcdcdcdbca dcdcdcdabc dcdcdcdaba dcdcdadaca dcdcdadabc dcdcdadaba dcdcdadbca dcdcdadbac
   dadbdadaba dadbdadabc dadbdadaca dadcdadabc dadbdadbac dadbdadbca dadcdadbac dcdbdcdaca dadcdadbca
   dcdbdcdaba dadcdcdaca dadcdcdaba dadcdcdabc dadcdcdbac dadcdcdbca dadbdcdaba dadbdcdabc dadbdcdaca
   dadbdcdbac dadbdcdbca dcdbdadaca dcdbdadabc dcdbdadaba
abcbbcad  allows d acd d bcd cd acd cd ac abc ab
   dcdcdcdcab dcdcdadcab dcdcdadcba dcdcdadacb dadcdcdacb dadcdcdcab dadcdcdcba dadbdcdacb dadbdcdcab
left over
   ababababcb ababacabcb ababacabdb ababacadbd ababacadcd abacabacbc abacabacdc abacacacbc abacacacdc
   abacacadbd abacacadcd abacadacbc abacadacdc
steps
part 1. 16 18, colours 11 = b, 12 = c, 13 = d, 14 = c, 15 = c, 17 = b, ring 1 11 15 8 9 10 shows abcdcd: Q1 (as dcdabc, read 4 5 6 1 2 3)
     ababababcb as adadadadcd, ababacabdb as adadabadcd, abacabacdc as abadabadcd, abacacacdc as abadadadcd
part 2. 13 17, colours 11 = c, 12 = d, 14 = a, 15 = a, 16 = d, 18 = b, ring 4 5 14 11 12 3 shows abacdb: Q1
     ababacadbd as bababdbcac, ababacadcd as bababdbcdc, abcacdcbdb as acbabdbcdc
part 3. 15 18, colours 11 = c, 12 = b, 13 = a, 14 = b, 16 = a, 17 = c, ring 9 10 16 11 7 8 shows abacdb: Q1
     abacabacbc as dadbdadbab, abacacadcd as dcdadadbab, abacadacbc as dadbdcdbab, abacadacdc as dcdbdadbab
part 4. 15 18, colours 11 = c, 12 = b, 13 = d, 14 = a, 16 = a, 17 = b, ring 9 10 16 11 7 8 shows abacdb: Q1
     abcacdadbd as dacdcbdbab
step 1. acabadbdcd
     if 2 !~ 8: swap D(2) u D(3) -> E dcaccadb: bdbabdadcd, bdbabdbdcd -> part 2: adbabcbdcd (as abcacdcbdb)
     otherwise: swap D(1) -> part 4: bcabadbdcd (as abcacdadbd)
step 2. dcdadabaca
     if 2 !~ 5: swap D(1) -> E abdccdbb: cdcadabaca, cdcadabada
     otherwise: swap D(6) u D(10) -> step 1: dcdadbabcb (as abacadcdbd)
step 3. adadacadcd, acadadadcd
     if 4 !~ 9: swap D(8) -> E cbdbbdca: acadacacdc, acadadacdc, adadacacdc, adadadacdc
     if 6 = c: swap D(5) u D(7) -> E dcbaaccb: adadbcbdcd
     if 6 !~ 10: swap D(6) -> part 3: acadacadcd (as abacabacbc)
     otherwise: swap D(7) -> step 2: acadadbdcd (as abacacdcbc)
step 4. dcdadadbcb
     if 1 ~ 5: swap D(4) -> part 3: dcdbdadbcb (as abacadacbc)
     if 2 !~ 7: swap D(2) u D(3) -> E abdccdba: cdcadadbcb, cdcadadbdb
     otherwise: swap D(8) u D(10) -> step 3: dcdadadaca (as abacacacbc)
count
List: 10 pairs, 2 colourings, 1 (no word is missing), 4 parts, 22 results, 0 words by symmetry, 4 of lemmas: 43
Word by word: 10 pairs, 41 words that extend, 1 (no word is missing), 12 words of parts, 22 results, 0 words by symmetry, 4 of lemmas: 90
kinder count: 10 pairs, 2 colourings, 1 (no word is missing), 16 lines, 0 words by symmetry, 2 lines of lemmas: 31
lemmas Q1
```
<!-- END FILE 31 -->

### Configuration 14

<!-- BEGIN FILE 14 -->
```
configuration 14
ring 10
merge {3, 5, 7, 9}
added edges 1-9
neighbours
11: 13 14 15 16 1 12; 12: 2 3 13 11 1; 13: 3 4 5 14 11 12; 14: 5 6 7 15 11 13; 15: 7 8 9 16 11 14; 16: 9 10 1 11 15
paths
| 3, 5 merged (C4) | 3, 13, 5 | ring 4; 11 |
| 3, 7 merged (C4) | 3, 13, 14, 7 | ring 5; 11 |
| 3, 9 merged (C4) | 3, 12, 11, 15, 9 | 13, 14; 16, ring 1 |
| 5, 7 merged (C4) | 5, 14, 7 | ring 6; 11 |
| 5, 9 merged (C4) | 5, 14, 15, 9 | ring 7; 11 |
| 7, 9 merged (C4) | 7, 15, 9 | ring 8; 11 |
| 1, 3 different (C1) | common neighbour 12 | |
| 1, 5 different (C3) | 1, 11, 13, 5 | 12; 14 |
| 1, 7 different (C3) | 1, 11, 14, 7 | 12; 15 |
| 1, 9 different (C1) | common neighbour 16 | |
words
abcdcb  allows cd acd ad abd ab abc ab abd ad acd
   dcadacadac dcadacabac dcadabadac dcadababac cdadacadad cdadacabad cdadabadad cdadababad cdabacadad
   cdabacabad dcabacadac dcabacabac dcababadac cdababadad cdabababad
abcdcd  allows c acd ad abd ab abc ab abd ab abc
   cdadacadab cdadacabab cdadabadab cdadababab cdabacadab cdabacabab cdababadab cdabababab
abcbdb  allows cd acd ad abd ad acd ac abc ac acd
   dcadadacac dcadadabac dcadacacac cdadacacad cdadadacad cdadadabad cdabacacad dcabacacac
abcdbc  allows d acd ad abd ab abc ac acd ad abd
   dcadacadab dcadacacab dcadabadab dcadabacab dcabacadab dcabacacab dcababadab
abcbdc  allows d acd ad abd ad acd ac abc ab abd
   dcadadacab dcadadabab dcadacabab dcabacabab
abcdbd  allows c acd ad abd ab abc ac acd ac abc
   cdadacacab cdadabacab cdabacacab
abcbcd  allows c acd ad abd ad acd ad abd ab abc
   cdadadadab cdadadabab
abcbcb  allows cd acd ad abd ad acd ad abd ad acd
   dcadadadac cadadadada
left over
   abcacacacd abcacdcbcb abcacdcdcd abcbcbcacd abcbcdcacb
steps
step 1. abadadadac, acadcbcdad
     if 2 ~ 10: swap D(1) -> E adbdbc: bcadcbcdad
     if 4 ~ 5: swap D(2) -> E dcbabc: adacdbcdad, adacdbdcad, adadcbcdad, adadcbdcad
     if 6 !~ 10: swap D(6) -> E cdbdbd: abacacacac, abacacadac, abadacacac, abadacadac
     if 3 !~ 5: swap D(2) u D(3) -> E adcbcd: babdadadac
     otherwise: swap D(5) u D(6) -> E adcdbc: babdbcacad, babdbcadad
step 2. acbacdcbab, adbabababc
     always: swap D(2) u D(3) -> E acdbdc: bdabcdcaba -> E adcdcd: bcabababac
        step 1: acabababad (as abacacacad), adabdcdbab (as abacbdbcac)
step 3. dbadacabdb
     if 1 ~ 4: swap D(2) u D(3) -> step 2: dabdacabdb (as abcabdbcac)
     if 3 ~ 10: swap D(1) u D(2) -> E adcdcb: cabdacabda, cabdacbada, cabdbcabda, cabdbcbada
     otherwise: swap D(10) -> E acbdcb: dbadacabda, dbadacbada
step 4. adbdbdbabc, adbabcbdbd
     if 2 ~ 10: swap D(1) -> E dacaca: bdbabcbdbd, bdbdbdbabc
     if 1 ~ 8: swap D(2) u D(6) -> E bdadcd: acbcbcbabc, acbdbcbabc
     if 8 ~ 10: swap D(5) u D(7) -> step 3: bdabacadbd (as abcacdcbab)
     if 10 != c: swap D(10) -> E bcdacd: adbabcbdbc, adbabdbdbc
     if 1 ~ 3: swap D(4) u D(10) -> E bcdadc: adbcbcbabd, adbcbdbabd
     otherwise: swap D(3) u D(6) -> step 3: adadbcbabd (as adbabcbdad, read 1 10 9 8 7 6 5 4 3 2)
symmetry
1 10 9 8 7 6 5 4 3 2
count
List: 10 pairs, 8 colourings, 1 (no word is missing), 0 parts, 32 results, 2 words by symmetry, 0 of lemmas: 53
Word by word: 10 pairs, 49 words that extend, 1 (no word is missing), 0 words of parts, 32 results, 2 words by symmetry, 0 of lemmas: 94
kinder count: 10 pairs, 8 colourings, 1 (no word is missing), 17 lines, 2 words by symmetry, 0 lines of lemmas: 38
lemmas none
```
<!-- END FILE 14 -->

## 6. Second proofs by two sides

For six configurations there is a second proof with two short tables, one for each side of a vertex h, and case steps
for a few words left over; for 45 none is left. The rows of a side can be used again where the same side occurs in
another configuration.

**The triangle of three fives.** In 11, 29, 30, 31, 45, 46 and 326 one side consists of three fives adjacent to each
other. (L012 noted it for 45 and 31.) Let its arc be p₁, …, p₅, where h sees p₁ and p₅, one five sees p₁, p₂, one sees
p₂, p₃, p₄ and one p₄, p₅. *Let p₁ and p₅ have colour a and p₃ another one.*

<!-- BEGIN TRIANGLE -->
In 29, 30, 31, 45 and 326 every word that the reducer allows is of this form. In 46 it is not: p₁ and p₅ are merged, but
p₃ has colour a as well in 27 of the 54 words. In 11 none is: p₁ and p₅ have different colours in all 54 words.
<!-- END TRIANGLE -->

So the two statements that follow hold for all words of these five, for those of 46 with p₃ ≠ a, and say nothing on
11.

(i) *If p₂ and p₄ have different colours, the side is continued with each of h = b, c, d.* Proof. Then p₂, p₃, p₄ have
the three colours other than a. Give a to the five that sees them. Of the other two, the first avoids a, the colour s
of h and that of p₂, the second a, s and that of p₄. If s is the colour of p₃, give the first the colour of p₄ and the
second that of p₂. Otherwise s is the colour of p₂ or of p₄. Then one of the two fives has two colours to choose from
and the other one, so they can be coloured differently.

(ii) *If p₂ and p₄ have the same colour x, p₃ has y, and z is the fourth colour, the side is continued with h = x and
refuted with h = z.* Proof. For h = x the five that sees p₂, p₃, p₄ gets a, and the others y and z. For h = z give y
to the five that sees p₄, p₅; it sees x, a and z. The other two, two adjacent fives, then show on their ring a word
that Q1 excludes. ∎

So, if p₁ and p₅ have colour a and p₃ another one, the side can fail only in case (ii) with h = y. The cells of such
arcs in the tables are instances. The second proof of 46 has also the arc abaca, with p₃ = a; its row is computed by
itself.

**The chain of three fives.** In 325 both sides are chains of three fives that see 1, 2, 3 | 3, 4 | 4, 5, 6 and 6, 7,
8 | 8, 9 | 9, 10, 1. (L012, section 4, has the same chain in 349 and 350.) With the merge {1, 6}, {2, 5}, {7, 10} let
a be the colour of 1 and 6, and x that of 2 and 5. If one of 3, 4 has colour a and the other y, the side is continued
with h = y and refuted with h = x, by Q1; with the third colour neither holds. If 3 and 4 have the two colours other
than a and x, the side is continued with h = x and refuted with the other two. (These two statements are checked for
all colours by the program.) Let x′ and y′ be the same for the other side.

*A word of the merge is not settled only if one of 3, 4 and one of 8, 9 have colour a, x = x′ and y ≠ y′.* Proof. If
one side is of the second kind, every colour of h continues or refutes it, and the other side is continued with some
colour. If both are of the first kind, a failure needs y ∉ {x′, y′} and y′ ∉ {x, y}. Then y and y′ are different, and
both are different from x and x′, so only one colour is left for x and x′. ∎ This leaves four words, for which the
file has case steps.

### Configuration 31 by two sides

The neighbours, the reducer and the paths are those of section 5; only the rest of the file is printed.

<!-- BEGIN SIDES 31 -->
```
two sides
h 11
side 12 13 14 17, arc 1 2 3 4 5 6 7
row abababa
   h = c with dbdc
row ababaca
   h = b by part 12 13, colours 11 = b, 14 = d, 17 = c, ring 1 2 3 17 14 11 shows abacdb: Q1
   h = c with dbdc
   h = d by part 13 17, colours 11 = d, 12 = c, 14 = b, ring 11 12 3 4 5 14 shows dcabab: Q1 (as babdca, read 4 5 6 1 2 3)
row abacaba
   h = b with cdcb
   h = d with cbcd
row abacaca
   h = b with dcdb
row abacada
   h = b with cdcb
   h = d with cbcd
side 15 16 18, arc 7 8 9 10 1
row abcba
   h = b with cda
   h = d by part 15 18, colours 11 = d, 16 = c, ring 10 9 8 7 11 16 shows bcbadc: Q1 (as abacdb)
row abcda
   h = b with dca
   h = c with dba
   h = d with cba
left over
   abacacacbc abacacadbd
steps
part 1. 16 18, colours 11 = b, 12 = d, 13 = c, 14 = d, 15 = c, 17 = b, ring 1 11 15 8 9 10 shows abcdcd: Q1 (as dcdabc, read 4 5 6 1 2 3)
     abacabacbc as acadacadcd, abacadacbc as acadabadcd
part 2. 15 18, colours 11 = c, 12 = b, 13 = d, 14 = a, 16 = a, 17 = b, ring 9 10 16 11 7 8 shows abacdb: Q1
     abcacdadbd as dacdcbdbab
part 3. 13 17, colours 11 = c, 12 = d, 14 = a, 15 = a, 16 = d, 18 = b, ring 4 5 14 11 12 3 shows abacdb: Q1
     abcacdcbdb as acbabdbcdc
step 1. acabadbdcd
     if 2 !~ 8: swap D(1) u D(2) -> E dcaccadb: bdbabdadcd, bdbabdbdcd -> part 3: bdabacadcd (as abcacdcbdb)
     otherwise: swap D(3) u D(7) -> part 2: acbabdadcd (as abcacdadbd)
step 2. abacacdcbc
     if 1 !~ 5: swap D(5) -> E cdbaabdd: abacbcdcac, abacbcdcbc
     otherwise: swap D(4) -> step 1: abadacdcbc (as abacadcdbd)
step 3. acadadadcd
     if 4 !~ 8: swap D(8) -> E cbdbbdca: acadacacdc, acadadacdc, adadacacdc, adadadacdc
     if 6 !~ 8: swap D(2) u D(4) -> part 1: adacadacdc (as abacabacbc)
     otherwise: swap D(7) -> step 2: acadadbdcd (as abacacdcbc)
step 4. abacacadbd
     if 1 ~ 5: swap D(4) -> part 1: abadacadbd (as abacadacbc)
     if 1 !~ 7: swap D(5) u D(7) -> E cdbaabdc: abacbcbdad, abacbcbdbd
     otherwise: swap D(8) u D(10) -> step 3: abacacacbc
count
List: 10 pairs, 14 cells, 1 (no word is missing), 3 parts, 17 results, 0 words by symmetry, 4 of lemmas: 49
Word by word: 10 pairs, 52 words that the tables settle, 1 (no word is missing), 4 words of parts, 17 results, 0 words by symmetry, 4 of lemmas: 88
kinder count: 10 pairs, 14 cells, 1 (no word is missing), 14 lines, 0 words by symmetry, 2 lines of lemmas: 41
lemmas Q1
```
<!-- END SIDES 31 -->

## 7. Candidates

<!-- BEGIN CANDIDATES -->
19 configurations have a derivation with more than 60 things to check by List, given as List / Word by word:
9 (102 / 140), 10 (111 / 150), 11 (81 / 121), 13 (88 / 142), 28 (90 / 149), 29 (95 / 140), 32 (266 / 279), 33 (85 / 126), 34 (119 / 171), 35 (141 / 200), 37 (129 / 155), 111 (129 / 161), 112 (217 / 273), 117 (94 / 157), 325 (75 / 86), 326 (69 / 129), 327 (140 / 187), 328 (210 / 254), 567 (63 / 100).
By the kinder count, which decides nothing, 11, 29, 33, 325, 326 and 567 of them have at most 60, and 13, 28 and 117
have 63, 64 and 62; all others have 80 or more.
<!-- END CANDIDATES -->

Their derivations are complete and checked in the same way. They are tables that a reader could go through, but too
long by the standard set for this work.

## 8. Configuration 36, and what was tried and failed

**The largest consistent set.** M is the largest set of words of which none extends to K, and such that for every word
of M and every split there is a pattern all of whose swaps lead to words of M. (The union of two sets with this
property has it, so there is a largest one.) K is *D-reducible* if M is empty. M_L is defined in the same way for a
part L and its ring.

**Remark.** *No word of M can be settled by (S1), (S3), Rule P and symmetries, in any number of steps.* So a reducer
can lead to a proof by these rules only if it allows no word of M.

*Proof.* A step with (S3) refutes a word only if, for some split, every pattern has a swap that has been refuted
before. So the first word of M that is refuted is not refuted by (S3), nor by (S1), nor by a symmetry, since
symmetries carry M to itself. For a part without smaller parts the same argument shows that no word of M_L is refuted.
By induction on the size of the part it remains to show for Rule P: *if w is in M and f colours the vertices of K
outside L to fit w, then the word u that stands on the ring of L is in M_L.* Let N be the set of all words u that
arise in this way from words of M. None of them extends to L, because then w would extend to K. We show that N has the
second property of M_L; then N lies in M_L.

Let such a u and a split be given, and take a pattern of w all of whose swaps lead to M. Between the ring of K and L
the plane is filled with triangles. In every triangle with two vertices of one pair of colours and one of the other
draw a curve that joins the midpoints of its two edges with ends of different pairs. These curves meet every change
edge of the two rings once. (If an edge belongs to both rings, the curve is only its midpoint.) Outside the ring of K
join their ends by curves as the pattern says. The curves that start at the change edges of the ring of L also end
there, and do not cross: they are a pattern of u.

There may also be closed curves that do not reach the ring of L. Some lie between the two rings, others run also
through pairs of the pattern outside the ring of K. All are left out: the regions on both sides of such a curve are
exchanged together or not at all. An edge that it crosses stays proper, because its ends have colours of different
pairs before and after. Positions that no pair of the pattern separates are joined outside the ring of K, so they lie
in one region; hence each region still meets the ring of K in a union of blocks.

Now take some blocks of the pattern of u, and exchange the colours of each pair in the regions that belong to them.
Edges inside a region stay proper, and edges between two regions join different pairs. On the ring of K the change is
a swap of some blocks of the pattern of w, so the new word there is in M, and the new colouring of K outside L fits
it. So the swapped u is in N. ∎ (Hand proof. `python -m src.test_case_steps` tests the italic statement for all parts
of 36 with one walk around them and a ring of 6 to 10 positions (38 parts, 27774 cases); none of these rings visits a
vertex twice, so that case rests on the hand proof alone.)

**Configuration 36.**
<!-- BEGIN REACH -->
M has 672 words. There are 603 non-crossing merges, the empty one included, that are safe by the tests C1, C3 and
C4 of L004. For each of them all largest sets of added edges were formed that are drawable with it, do not cross and have (a) and (b)
by the same tests, 31462 sets in all. **None excludes all words of M. At least 2 words of M are always allowed**, and
exactly 2 for {1, 7, 9}, {2, 4, 6} with 1–6. Fewer edges allow more words.
<!-- END REACH -->

*What this excludes.* A proof whose words in S come from Lemma 1 of L012 on the ring of K, with safety, (a) and (b)
shown by C1, C3, C4 or because the vertices are neighbours on the ring, and which then uses only (S1), (S3), Rule P
and symmetries. This holds with any number of added edges, and also for several such reducers together: each of them
allows a word of M, and S = M contradicts none of these rules.

*What it does not exclude.* Reducers with new vertices; a merge that is safe for another reason; a merge on the ring
of a part; a proof that distinguishes which ring vertices have the same image; the counting relations of L004. **It
does not say that 36 has no readable proof.**

<!-- BEGIN SIZES -->
*Sizes of M:* 1074 for 11, 1008 for 29, 365 for 32, 747 for 34, 284 for 35, 672 for 36, 284 for 112, 284 for 117, 284 for 327 and 570 for 328. For the other 21 it is empty.
<!-- END SIZES -->

**The searches.** Everything from here to the end of this section is reported by search programs that are not in the
repository. No other program has checked it, and it is no evidence that something does not exist.

- *Reducers.* For each configuration all safe non-crossing merges with at most three added edges and at most 20 pairs
  were combined with up to three new vertices in the empty faces, 22,664,854 reducers in all. Lemma 1 of L012 does not
  speak of new vertices, so reducers with new vertices give no proof here. The shortest derivation found had none,
  except for 36, where the search estimated 223 things to check with one new vertex. That is no proof, and the number
  is by the older, kinder count named below; its List and Word by word were not computed.
- *Ranking.* The 1500 reducers that looked best got a short search for a derivation, 200 a longer one, 24 and then 8
  long ones. For the best 5 steps were joined to steps for several words. The time limit was about 5 minutes for each
  configuration, and up to 25 minutes more for 9, 10, 28, 29, 33 and 117.
- *Which derivation is kept.* The choice was made by an older, kinder count. Shorter ones by today's kinder count were
  seen for 9 (68 and not 80), 37 (93 and not 96) and 325 (52 and not 53). They are not kept, and nobody has read them.
  No search was made for the columns List or Word by word.
- *Far from the limit* are 32, 34, 35, 37, 111, 112, 327 and 328, besides 36. For 37 and 111 the set M is empty and
  excludes nothing; why nothing short was found there is not known. For the others the reducers have to avoid M. M is
  not empty for 11, 29 and 117 either, so this alone does not make a proof long.
- *28 by two sides*: the shortest derivation found had an estimated 81 things to check, by the same older, kinder
  count. List and Word by word were not computed.

## 9. Programs

`python -m src.check_case_steps` and `python -m src.test_case_steps` need `numpy` for the largest consistent sets. The
first takes a few seconds, the second about three minutes. From the repository they use the data file, the discs,
symmetries and patterns of L012 (`src/added_edges.py`), its tests of paths and of (a) and (b)
(`src/check_added_edges.py`, `src/merge_walk.py`), and the largest consistent set (`src/reducibility.py`). The claims
of sections 6 and 8 are in `src/case_steps_claims.py`, the comparison with this text in `src/case_steps_draft.py`.

- **Every file**: K against the data file; the merge and the added edges drawable; every path, that no pair is missing
  for the safety and for (a) and (b), and that no pair is superfluous; every word that is said to extend, and that
  these words and those left over are all; both tables of a proof by two sides, that the sides are sides, and that
  exactly the words left over are not settled; every part (one walk, its shape, colours, word); every step for every
  word and every pattern, and that the printed results are exactly those that occur; that every reference goes to
  something earlier; every symmetry; that no word is settled twice, no part, step or lemma is without use; all counts.
- **Without the steps**: no word settled and no word that a reducer allows is in the largest consistent set of its
  ring; the same for the lemmas.
- **Section 5**: the two rules for the words that extend, for all words of 329 and 31.
- **Sections 2 to 4**: which references are read by a symmetry that does not respect the reducer; the numbers of L007;
  which lemmas stand in L012 as well.
- **Section 6**: which configurations have a triangle as a side, and in how many of their words p₁, p₃ and p₅ have the
  colours assumed; (i) and (ii), and the statements on the chain, for all colours of the arcs; the four words of 325.
- **Section 8**: the numbers for 36, and the sizes of M.
- **This text**: what stands between the marks `BEGIN` and `END` is compared with the files or with what is computed;
  also the column "Earlier", with the tables of L012, L013 and L014. **No program reads the rest of the prose**, so a
  false change there is not noticed. The numbers of changes below are compared by the damage test only.
- **Damage**: `src/test_case_steps.py` changes the files and this text, one place at a time.
<!-- BEGIN DAMAGE -->
  20944 changes are refused, each for a reason expected; 530 more change nothing that matters, and the second way accepts
  them as well.
<!-- END DAMAGE -->
- **Second ways**, in the same file and without the tools above: patterns from non-crossing divisions of the arcs
  instead of pairs of change edges; with them every step of every file, all results and all counts; Lemma C for all
  pairs of all 31 configurations, and the numbers for 36; which lemmas stand in L012, and which symmetries of K respect
  the reducer; the italic statement in the proof of the Remark, for 36.

**By hand only** (no program checks them): Lemma 1 and the argument on two sides; the reasons in sections 5 and 6 (the
statements are computed); the Remark; what the statement on 36 excludes; and what is taken from L004, L007, L008,
L010, L012 and RSST. The second reader went through 14, 329 with its six lemmas, and both proofs of 31 by pencil,
counts included; all other derivations have been read by programs only.

**Limits.** The derivations are those found, not shown to be shortest. The case steps for several words are tables; a
reader has to go through the patterns. Two-sided proofs were looked for only where a vertex h separates K into two
sides.

## Record

- **Mistakes in the searches.** (1) An older search program of this project that fills faces with new vertices removed
  the wrong fillings. Earlier remarks that new vertices do not help rest on an incomplete search; results without new
  vertices are not touched. (2) The first search was ten times slower than necessary and was stopped. (3) Several runs
  were lost to programming errors, among them a pool of lemmas in which a worse derivation hid a better one; no number
  from them is used. (4) The first form of a two-sided proof for 29 used a reducer that allows words of M, so it could
  not be finished. (5) The search stopped with an arithmetic error for 19 and 77, where no word is left. (6) A test of
  the claims of section 6 ran without end and was rewritten. (7) A program for shortening kept the later and not the
  better of two derivations. (8) Two searches were cut off by an interruption and run again. (9) For short times three
  compute processes ran at once, one more than intended.
- **First reader.** (10) The numbers of L014 had been copied from its first version. So it was false that 11 and 33
  have a draft proof within the limit there. (11) All words settled by symmetries counted 1 together. With one for
  each word, as in L012, the kinder count of 13 rises from 58 to 63. (12) It was said that the kinder count is the
  column List of L012 for steps with one word, which is false. (13) It was said that the symmetries preserve the added
  edges; for 11, 14, 29, 9 and 328 this holds only up to blocks. (14) "Few reducers can work at all" said more than
  the searches show.
- **Second reader.** Refuted no proof, lemma or derivation, and gave twelve corrections. Each was tested before it was
  taken in. **None was rejected; two were changed.** (1) to (3) *Counts.* The two columns of L012 come first now; the
  text had put its kinder count first, by which 17 are within 60, and had called another number "the honest upper
  number", which is none. The numbers of L012 to L014 stand in the table, also where the derivation here is longer.
  *Changed:* the reader kept a count for two-sided proofs that takes cells under Word by word; it is left out, since
  every word counts there. (4) The three words with a line "by symmetry" were counted among the lines and not among
  the words settled by a symmetry; no sum changes. (5) One sentence in the proof of the Remark was false: it said that
  all closed curves lie between the two rings and meet no change edge. The proof has the reader's repair. (6) "For 36
  no merge with added edges can work at all" is replaced by the statement above. (7) Lemma 1 did not say that some
  case applies, gave a wrong reason why there is no circle, and called fans and tail families special cases of steps
  with one or two blocks. (8) It was not said how two rows are put together. (9) The rule on symmetries named only K,
  but the proofs of seven lemmas use symmetries of shapes. (10) Sources of terms. (11) The status. (12) In step 7 of
  32 one word had been settled before by part 5. *Changed:* the reader left it as harmless; it is taken out here, with
  the results that only it had, and the counts of 32 fall from 270 / 283 to 266 / 279.
- **When this text was put into the repository** the derivations became files, the lemmas P1 to P34 of the version
  that was read became Q1 to Q34, the count lines were written anew with List first, and the checker was written anew.
  All counts but those of 32 came out as the second reader had them. The rules in section 5 for the words that extend
  come from the second reader. By the older use of the word, 11, 29, 33, 325, 326 and 567 were results; by List,
  and Word by word as well, they are candidates.
- **Third reader**, of this file and all files of the derivations. Refuted no derivation, lemma, table or count. Each
  finding was tested again before the text was changed; all were right. *False sentences:* (1) Section 4 said that the
  lemmas Q*n* are others than the P*n* of L012, also where the shape is the same. 11 of the 34 are the same. (2)
  Section 3 called the lists of L007 "far longer than the limit for the configurations here". For 19 and 77 they are
  within it by the count of L007, and for 48 not far above. (3) Section 6 said that the merge and the added edge p₁–p₃
  give the colours assumed for the triangle in all seven configurations. In 46 the added edge is another one and p₃
  can have colour a, and in 11 p₁ and p₅ are not merged and always differ. (4) Section 2 defined the symmetries in
  "(as v, read …)" as those that respect the reducer, and said that only the three lines "by symmetry" need not. 37
  references inside steps do not either. No proof is touched, since any symmetry of K will do. *Too much or too little
  said:* (5) The proofs of Q10, Q11 and Q12 were missing among "those that sections 5 and 6 use". (6) The estimates
  223 and 81 of the search named no count. (7) The kinder count did not say that its lines contain the parts. (8) 28,
  with 64, was left out of those close to 60 by the kinder count, and the six that are within it were not named there.
  (9) Section 1 promised a reducer for each configuration, also for 36. (10) Section 6 did not say that nothing is
  left over in 45, and the table in section 3 not that the second proof of 325 has another reducer. (11)
  `notes/cloud-briefs.md` claimed for 36 more than section 8 does, and the pointers in L012 and L014 gave some counts
  by List only. What is said now on (1) to (4), (8) and (10) is computed and compared. The reader also made 46 changes
  on copies of this file, of L013 and of the derivations: all 19 in the derivations were refused, false changes in the
  prose outside the marks were not.
