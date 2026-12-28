# L018 — The configurations of ring size 11, and shorter derivations for ring sizes 9 and 10

**Status:** draft (hand proofs and tables; the finite steps are checked by computer, see section 9; not adopted; not formalized). Nothing
here is counted as coverage: that is decided in `lemmas/`.

*Reading.* The derivations come from two earlier texts, one on ring size 11 and one on case steps. Each was read by two readers, one after
the other, with programs written separately, and the derivations of 21, 134, 26 and 326 by pencil too (for 134 a rule in words took the
place of going through the words of the five colourings one by one). None refuted a proof, a lemma, a table of sides or a count; they found
false and misleading sentences (section 10). **This file was then read by one more reader**, who followed all derivations of the repository
and those behind the rows without a file with a program written separately. No derivation, lemma, table of sides, count or hand proof was
refuted, but one statement at the head was false, and others were unclear or too strong (section 10). Of the programs that reader read only
`src/check_ring11.py` and `src/ring11_draft.py`. The corrections made after that reading have been read by nobody else.

**What it rests on.** The **draft** [L012](draft-L012-added-edges.md): its Lemma 1 on merges with added edges and the conditions (a), (b),
Rule P, section 2 on parts, shapes and symmetries, its families of swaps (window, fan, tail family), and its two ways to count. The
**draft** [L015](draft-L015-ring-10.md): case steps with their Lemma 1, the rule for counting cells (section 2), the largest consistent set
M with the Remark (section 8). Section 1 of the **draft** [L010](draft-L010-merge-and-walk.md): the rules (S1) and (S3), "constant",
"standard form". Through these it rests on the adopted L004, the **drafts** L007 and L008, and the statements of Robertson, Sanders, Seymour
and Thomas (RSST), *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997), as those drafts quote them. The paper was not opened.

**The derivations may rest on L021 and L021b instead of L004, L007, L008 and (3.3).** The later draft [L021](draft-L021-one-foundation.md)
and its continuation [L021b](draft-L021b-foundation-for-lists.md) prove all rules that the derivations use, the Lemma on sides, Rule R and
turned places included, from (2.1) alone. Of L012 and L015 the terms and the ways to count are then still used, of L010 the terms. No
derivation changes; section 5 of L021b names the passages that would change. Section 7, on what cannot work, keeps its bases.

*Words.* As in L012 and L015: K with its ring 1, …, r, word, S, extends, split, pattern, block, part, shape, S(L), drawable. A *reducer* is
a merge together with its added edges; a word is *allowed* if it is constant on the blocks of the merge and has different colours at the
ends of every added edge. A word is *settled* if a line shows that it is not in S. A *derivation* is a complete set of such lines, the
content of one file. A *helper* is a word on the ring of K that is settled but is not among the words left over. A *five* has degree 5, a
*six* degree 6. Numbers are those of `data/rsst/unavoidable.conf`. "Not found" never means "does not exist".

**What is counted.** The reference counts are the two columns of L012, **List** and **Word by word**; two numbers a / b are always these
two, in this order. The limit that was set for this work is about 60 things to check.

<!-- BEGIN HEAD -->
|  | At most 60 by List | At most 60 by Word by word | Which (List / Word by word) |
|---|---|---|---|
| ring size 11 | 12 | none | 21 (32 / 98), 71 (59 / 145), 72 (50 / 114), 72 (55 / 114), 82 (39 / 104), 105 (33 / 133), 134 (47 / 139), 202 (55 / 121), 349 (34 / 99), 350 (34 / 99), 355 (45 / 111), 368 (60 / 154), 583 (49 / 141) |
| ring size 10, only the derivations of section 5 | 6 | none | 14 (47 / 88), 31 (35 / 82), 325 (57 / 80), 325 (54 / 113), 326 (53 / 107), 329 (59 / 100), 567 (59 / 93) |
| ring size 10, with the tables of L012 to L015 | 14 | 3 | by List: 14 (47), 19 (16), 30 (54), 31 (35), 45 (21), 46 (36), 48 (24), 77 (16), 113 (47), 325 (54), 326 (53), 329 (59), 344 (34), 567 (59); by Word by word: 19 (52), 48 (58), 77 (53) |
<!-- END HEAD -->

The last row takes for each configuration the smallest number in each column, here (45 and 46 of section 6 included) or in the tables of
L012 to L015; the two numbers of one configuration can belong to different derivations.

- **By List 12 of the 81 configurations of ring size 11 have at most 60. By Word by word none has**, and none can have with one merge and
  added edges, because at least 81 words are allowed (Lemma 2 in section 7).
- **Of the 31 configurations of ring size 10, 14 are within 60 by List and three by Word by word: 19, 48 and 77.** These three are not from
  this draft. No derivation here is within 60 by Word by word.
- For 67 more of ring size 11 there is a complete derivation that is too long, a **candidate**. For 116 and 334 there is none; section 7
  says which means cannot give one.
- By List, 134, 202, 368 and 583 have here their first derivation within 60 as far as the tables of L012 to L015 show. (L011 reports for 202
  a search result with 31 cases in 9 states and prints no proof.) 21 and 82 have proofs in words in L010, 71 and 72 in L014, and 105, 349,
  350 and 355 have lists within 60 by List in L012.
- 325 and 326 are within 60 by List for the first time (by its own kinder count L014 has 40 and 49 for them). 14, 31, 329 and 567 were
  already, and are shorter now.
- **26 stays a candidate**, 67 / 78. It is the only configuration of ring size at most 9 without a proof within the limit by List in these
  drafts.
- **622** has here only a candidate with 100 / 156, but it is Fan(7): **the hand proof of the draft [L016](draft-L016-odd-fans.md) (Theorem
  O, for all odd fans) covers it.** That proof has no list, so neither count applies to it.
  (L016 is a draft too; this is not coverage in the sense of `lemmas/`.)
- **Shorter since:** a second search, in section 11 of the later draft [L023](draft-L023-ring-12.md), has shorter derivations with the same
  reducers for three configurations: 326 (51 / 106), 368 (53 / 148), 567 (57 / 93). The tables here keep the older ones.

## 1. The method

For each configuration a reducer is given that satisfies Lemma 1 of L012. So if K appears in a minimal counterexample T, an allowed word is
in S. The derivation shows for every allowed word that it is not in S, by these rules, which may be mixed:

- **(S1)** A word that extends to K is not in S.
- **(S3)** The Kempe rule, used by a window, a fan or a tail family (L012), or by a case step (L015, section 1).
- **Rule P** (L012). If the vertices of K outside a part L can be coloured so that all is proper and the word that then stands on the ring
  of L is not in S(L), the word on the ring of K is not in S.
- **Symmetries** of K, and of a shape in a lemma on that shape (L012, section 2).
- **Tables of sides**, and for ring sizes 9 and 10 also **places** and **Rule R**. These follow now.

A line refers only to lines before it in the same file, or to the library `parts.txt` of the same folder, which is to be read first.

**Sides.** Let H be one vertex of K or two adjacent ones, and let X₁, …, X_m (m ≥ 2) be the sets into which the other vertices fall, with no
edge between them; a side X_i may have several components. The *arc* of X_i consists of the ring neighbours of its vertices. Let a word be
given, and colours for H that differ from those of the ring neighbours of H and, if H has two vertices, from each other. The side X_i is
*continued* if its vertices can be coloured so that all edges at them are proper. It is *refuted* if for some part L inside X_i the vertices
of X_i outside L can be coloured so that all edges between coloured vertices are proper and the word that then stands on the ring of L is
not in S(L).

**Lemma on sides.** *If every side is continued, the word extends. If one side is refuted and all others are continued, the word is not in
S.*

*Proof.* The first is clear, as no edge joins two sides. In the second case colour H as given, the other sides as they are continued, and
X_i outside L as it is refuted. No edge joins two sides, so all edges between coloured vertices and ring positions are proper. Exactly the
vertices of L have no colour, and Rule P applies. ∎ (If two sides are refuted, nothing follows.)

Whether a side is continued or refuted depends only on the letters on its arc and the colours of H, up to renaming. So one table with a row
for each word on the arc serves for all words. L015 has this for one vertex and two sides. A line of such a table is a *cell*.

**Case steps.** The split is always ab | cd, and D(p) is the block of the pattern that contains the position p. "p ~ q" says that p and q
are in one block, "p !~ q" that they are not. The first case whose condition holds applies; "always" and "otherwise" have no condition. The
case swaps the colours in the blocks named, in each block the two of its own pair. If for every pattern the word that results is not in S,
the word is not in S. In L015 a case swaps one or two blocks, here up to four; the proof is the same.

## 2. Places and Rule R

Only the files in `results/case_steps_11/steps/` use this section, and Rule R only those of 11, 26, 33, 325 (57 / 80) and 326.

**Places.** A *place* is a part L of K together with the names of its ring: ring vertices of K, or vertices of K outside L. A lemma on a
shape speaks about every part of a form, wherever it lies; a line on a place speaks about one part of one configuration, so what lies around
it may be used. S(L) is the set of words that the 4-colourings of T without L show on the ring of L. (S1), (S3) and case steps hold for S(L)
as for S (L008).

**Rule R.** *Let L lie in L′ and be smaller, where L′ is K or a place. Let u be a word on the ring of L. A word w on the ring of L′ is*
above *u if there are colours for the vertices of L′ outside L with which everything is proper and which fit both u and w. If every word
above u extends to L′ or is known not to be in S(L′), then u is not in S(L).*

(Every vertex on the ring of L has a neighbour in L, so it lies in L′ or on the ring of L′; therefore "fit" has a meaning.)

*Proof.* Suppose a 4-colouring f of T without L shows u. Leave out also the vertices of L′ outside L. What remains is a 4-colouring of T
without L′, and the word w that it shows on the ring of L′ is in S(L′). The colours of f on L′ outside L show that w is above u. So w is not
one of the words known not to be in S(L′), and by assumption it extends to L′. Then T has a 4-colouring, a contradiction. ∎

Rule R is Rule P read backwards. It is not new: L008, section 10, names it ("going back up from a part") among the things that did not make
its proofs shorter, and L012, section 7, says of 26 that lemmas about a part at its place gave no smaller count there.

**Turning a place.** *If a line shows that u is not in S(L), and σ is a symmetry of K, then u, written on the ring σ(L), is not in S(σ(L)).*
"Qn turned by t₁ t₂ …" means this for the symmetry that takes the position i of the ring of K to tᵢ.

*Proof.* All rules hold for every placing of K in T. The line and all lines before it hold also for the placing that arises if σ is done
first. The place L of that placing is the place σ(L) of the old one. No line before it uses the reducer. ∎

A symmetry of the shape of a place must not be used inside the place unless it comes from a symmetry of K that maps the place to itself,
because what lies around it need not be symmetric. Inside places the derivations use no symmetry at all, and the checker allows none.

## 3. How to read the derivations, and how they are counted

**The files** have one fact in a line. In this text several lines stand in one, with ";" or "," between them; "case -> results" stands for a
case and the lines below it, " / " separates results of one case, and the paths stand in brackets.

- **neighbours, paths, condition (b), words**: as in L012. "[1, 7 merged (C4) | 1, 12, 15, 7 | 13; 16]" is a path in K with the
  vertices that are counted on its two sides. After "words" stand colours of the vertices of K in the order of their numbers; "allows" has
  for each position of the ring the letters that no neighbour in K has, and then come the words that fit, renamed.
- **left over**: the allowed words that are settled neither by the colourings before nor by cells; the list or the steps settle them. In a
  file without a table of sides these are exactly the allowed words that do not extend, as in L012. **In a file with a table of sides they
  can be fewer**, because cells with a refuted side also settle words that do not extend. So the tables of sections 4 and 6 give both
  numbers: "not extending" depends on K and the reducer only, "left over" also on the cells.
- A path "different (C3)" may join two positions of **one** block of the merge (only in 78 and 202). It says that their images in T differ
  and serves the count of another path. This does not contradict the merge: C3 and C4 of L004 speak about T before anything is merged. Such
  a pair is counted twice. The checker of L012 has no such line.
- **list**: "35. w split ad | bc, k = 3, window: 9 -> v -> E g" says that the swap at the positions 9 gives v, and that v extends by the
  colours g of K; "entry n" names an earlier entry. "part …" is Rule P; it settles the entries below it, and "w as v" means that w renamed
  to v fits.
- **steps**: "Qn in place k. u" settles a word of a place, by a case step, by "part …", or by "R in place j gives A and B", where A, B, …
  are all words above u on the ring of place j (of K, if no place is named), each with its reason. "part n" is Rule P for K, "step n" a case
  step for K. "E g: v" says that the colours g fit v. "Pn on i₁ i₂ …: v" (once, in the file of 28) stands for a result v on the ring of a
  place: the whole place has the shape of Pn, and the letters of v at the positions i₁, i₂, … form the word of Pn.
- **(as v)** gives the word in standard form; **(as v, read i₁ i₂ …)** means that its letters at the positions i₁, i₂, … form v, and that
  this reading is a symmetry (L012, section 2).
- **sides** (only in files): "cut" is H; then each side with its arc and its rows. "b with cda": H has the colour b and the side the colours
  cda. "b by part …": the side is refuted by Rule P. To settle a word, rename the rows to agree with it and look for a colour of H for which
  every side has a cell, at most one of them "by". A colour of H that occurs neither in the row nor in a line before stands for every such
  colour.
- **colourings** (only in the files of 569 and 622, before "sides"): colourings of the whole K with some words that extend by them, in the
  form of "words". The other words are settled by cells or are left over.
- **count**: the numbers for List and Word by word. The twelve files with a table of sides have a third number, "word by word, colourings and
  cells in place of words": as Word by word, but with one for each colouring and each cell in place of one for each word that they settle. It
  is smaller, it is neither of the two reference counts, and nothing here uses it.

**List** has one for each pair in the paths, each colouring in "words", each cell, "no word is missing", each swap (in a case step: each
result, a pair of the word of the step and a new word), each part with its colours, each word settled only by a symmetry, and each line of
the lemmas used, directly or not. **Word by word** has one for each word that extends in place of the colourings, and one for each word
settled by a part or by cells in place of one for each part or cell.

Three points have no rule in L012. (1) That a cell counts one by List is the rule of L015, section 2. Of the results in section 4 only 72,
349 and 350 have cells, and none needs the rule to be within 60 by List: 72 has a second derivation without cells (55 / 114,
`configuration-072-list.txt`), and L012 has 45 / 99 and 44 / 99 for 349 and 350. (2) Rule R counts one for each word above. (3) The lines
"place k" and the shapes are not counted. To find all words above a word is more work than to look at one colouring.

## 4. All configurations of ring size 11

"Words" are the allowed ones, "not extending" those among them that do not extend to K, and "left over" is explained in section 3. **Bold**:
at most 60. A star: the largest consistent set M is not empty (section 7). "Long list" is the smallest number of lines, with justification,
among the lists of L007 and L008, which a program accepts for every configuration; it is counted by other rules. "Earlier drafts" is copied
by hand; empty means that L010 to L016 print nothing for it as far as was seen. "Sides" are those of section 6.

<!-- BEGIN TABLE -->
| Configuration | Vertices | Merge; added edges | Words / not extending / left over | List | Word by word | Long list | Earlier drafts | Sides |
|---|---|---|---|---|---|---|---|---|
| 15 * | 7 | {1, 10}, {4, 6, 8}; 1–3, 1–8 | 108 / 44 / 44 | 366 | 449 | 368 |  | V2 |
| 16 | 8 | {2, 4}, {5, 7}; 1–7, 7–11, 8–10, 8–11 | 144 / 8 / 8 | 178 | 314 | 251 |  | V1 |
| 17 | 7 | {4, 6}, {7, 9}; 1–6, 1–9, 2–6, 9–11 | 144 / 12 / 12 | 120 | 238 | 168 |  |  |
| 18 | 7 | {3, 5, 7, 11}; 7–9 | 108 / 7 / 7 | 173 | 270 | 260 |  |  |
| 21 | 7 | {2, 4, 6, 8, 10}; none | 81 / 5 / 5 | **32** | 98 | 108 | L010, Theorem A (words) |  |
| 39 * | 7 | {1, 3, 10}, {4, 6, 8}; none | 81 / 49 / 29 | 193 | 249 | 185 |  | V3 |
| 40 * | 7 | {1, 7}, {3, 5}, {9, 11}; 1–5 | 108 / 56 / 40 | 839 | 909 | 1384 |  | V2 |
| 41 | 8 | {1, 8, 10}, {2, 4}; 1–5, 1–6 | 108 / 18 / 18 | 125 | 217 | 246 |  | V2 |
| 42 * | 8 | {1, 5}, {6, 8}; 1–3, 8–10, 8–11 | 144 / 30 / 10 | 199 | 325 | 455 |  | V1 |
| 43 * | 8 | {2, 4}, {5, 7}, {8, 10}; 1–7, 7–11 | 108 / 5 / 5 | 196 | 299 | 307 |  | V1 |
| 44 | 8 | {1, 6, 8}; 1–3, 1–4, 8–10 | 144 / 34 / 34 | 187 | 311 | 322 |  | V1 |
| 47 * | 6 | {4, 6, 8, 10}; 1–10, 2–10 | 108 / 11 / 11 | 512 | 606 | 430 |  |  |
| 49 * | 7 | {1, 3, 5, 10}, {6, 8}; none | 81 / 53 / 53 | 408 | 451 | 363 |  |  |
| 50 | 7 | {1, 3, 5, 10}, {7, 9}; none | 81 / 51 / 51 | 429 | 472 | 377 |  |  |
| 51 | 7 | {3, 5, 7, 9, 11}; none | 81 / 11 / 11 | 198 | 265 | 264 |  |  |
| 52 * | 7 | {1, 10}, {2, 4, 6}; 1–7, 1–8 | 108 / 15 / 15 | 151 | 240 | 1586 |  |  |
| 53 | 7 | {1, 3, 5}, {7, 9}; 5–9, 9–11 | 108 / 20 / 20 | 321 | 414 | 299 |  |  |
| 54 * | 7 | {1, 5, 7, 10}; 1–3 | 108 / 88 / 88 | 571 | 620 | 487 |  |  |
| 55 * | 7 | {1, 3, 8, 10}; 3–5, 3–6 | 108 / 39 / 39 | 195 | 281 | 344 |  |  |
| 56 * | 7 | {5, 7, 11}; 2–11, 3–11, 8–10 | 144 / 47 / 47 | 262 | 382 | 416 |  |  |
| 57 | 7 | {4, 6, 8, 10}; 1–10, 2–10 | 108 / 11 / 11 | 175 | 268 | 276 |  |  |
| 58 * | 7 | {1, 6, 10}, {3, 5}; 6–8 | 108 / 38 / 36 | 675 | 732 | 579 |  |  |
| 59 | 7 | {1, 3, 5, 10}, {6, 8}; none | 81 / 35 / 35 | 496 | 540 | 339 |  |  |
| 60 * | 7 | {3, 5}, {7, 11}; 2–11, 5–11, 7–9 | 144 / 20 / 20 | 265 | 388 | 1556 |  |  |
| 61 | 7 | {1, 3, 10}, {5, 7}; 3–7, 3–8 | 108 / 60 / 60 | 252 | 315 | 300 |  |  |
| 70 | 9 | {1, 3, 5, 7}; 8–11, 9–11 | 108 / 13 / 13 | 62 | 148 | 196 | L014, Theorem T (words) | V2 V4 |
| 71 | 9 | {1, 3, 5, 7}; 8–10, 8–11 | 108 / 13 / 13 | **59** | 145 | 194 | L014, Theorem T (words) | V2 V4 |
| 72 | 9 | {1, 6, 8, 10}, {3, 5}; none | 81 / 9 / 4 | **50** | 114 | 153 | L014, Theorem T (words) | V2 V5 |
| 78 | 8 | {3, 5, 7, 9, 11}; none | 81 / 18 / 18 | 65 | 131 | 168 |  |  |
| 82 | 8 | {2, 4, 6, 8, 10}; none | 81 / 17 / 17 | **39** | 104 | 125 | L010, Theorem B (words) |  |
| 105 | 9 | {1, 3, 5, 7}; 7–9, 7–10 | 108 / 2 / 2 | **33** | 133 | 118 | L012 33 / 133; L011 (words, 22 by its own count) |  |
| 114 * | 8 | {1, 8}, {5, 7}; 1–3, 1–4, 8–10 | 144 / 34 / 34 | 193 | 315 | 373 |  | V1 |
| 115 | 9 | {1, 3}, {6, 8}, {9, 11}; 3–5, 3–8 | 108 / 38 / 38 | 80 | 164 | 159 | L014 153 / 213 (90 by its own count) | V1 |
| 116 * | 6 | none found |  |  |  | 610 |  |  |
| 118 | 7 | {1, 3, 5, 10}, {6, 8}; none | 81 / 37 / 37 | 234 | 292 | 280 |  |  |
| 119 * | 7 | {1, 3}, {6, 8}; 3–8, 4–8, 8–10, 8–11 | 144 / 21 / 21 | 184 | 323 | 268 |  |  |
| 120 | 7 | {1, 3, 5, 8, 10}; none | 81 / 17 / 17 | 240 | 310 | 197 |  |  |
| 121 | 7 | {2, 4}, {5, 7, 9, 11}; none | 81 / 11 / 11 | 177 | 248 | 232 |  |  |
| 122 * | 7 | {1, 5, 10}, {2, 4}; 5–7, 5–8 | 108 / 60 / 17 | 223 | 320 | 362 |  |  |
| 123 * | 7 | {2, 4, 6, 8}, {9, 11}; none | 81 / 50 / 50 | 400 | 457 | 353 |  |  |
| 124 * | 7 | {5, 7, 9}; 1–9, 2–9, 3–9, 9–11 | 144 / 33 / 11 | 454 | 599 | 1203 |  |  |
| 125 * | 7 | {4, 6, 8, 10}; 1–10, 2–10 | 108 / 14 / 14 | 200 | 288 | 347 |  |  |
| 126 * | 7 | {1, 6}, {3, 5}, {9, 11}; 6–8 | 108 / 38 / 38 | 720 | 795 | 567 |  |  |
| 130 | 8 | {1, 3, 8, 10}, {5, 7}; none | 81 / 43 / 43 | 76 | 138 | 180 |  |  |
| 134 | 10 | {1, 5, 7, 10}; 1–3 | 108 / 36 / 36 | **47** | 139 | 134 | L012 66 / 150 | V1 |
| 135 * | 7 | {2, 11}, {3, 8, 10}; 3–5, 3–6 | 108 / 38 / 38 | 343 | 433 | 299 |  |  |
| 136 * | 7 | {2, 4, 6, 8}, {9, 11}; none | 81 / 34 / 34 | 158 | 219 | 224 |  |  |
| 202 | 9 | {1, 4, 6, 8, 10}; none | 81 / 41 / 41 | **55** | 121 | 147 |  |  |
| 242 * | 8 | {1, 6, 8, 10}; 1–3, 1–4 | 108 / 36 / 36 | 92 | 180 | 174 |  |  |
| 330 * | 7 | {1, 6}, {2, 5}, {8, 10}; 6–10 | 108 / 66 / 30 | 362 | 440 | 892 |  | V3 |
| 331 | 8 | {1, 3, 10}, {5, 7}; 3–7, 3–8 | 108 / 18 / 18 | 173 | 259 | 285 |  | V2 |
| 332 * | 8 | {1, 3, 8}; 3–5, 3–6, 8–10 | 144 / 40 / 40 | 272 | 399 | 283 |  | V1 |
| 333 | 9 | {1, 3, 6, 8}; 8–10 | 108 / 28 / 28 | 72 | 164 | 218 |  | V1 |
| 334 * | 6 | none found |  |  |  | 1594 |  |  |
| 335 | 7 | {1, 3, 10}, {4, 7}; 3–8 | 108 / 47 / 10 | 229 | 315 | 351 |  |  |
| 336 * | 7 | {1, 10}, {4, 6, 8}; 1–8, 2–8 | 108 / 8 / 8 | 128 | 219 | 1491 |  |  |
| 337 | 7 | {3, 5}, {6, 8, 10}; 1–10, 2–10 | 108 / 11 / 11 | 184 | 280 | 285 |  |  |
| 338 | 7 | {4, 6, 10}; 1–10, 2–10, 6–8 | 144 / 14 / 14 | 388 | 510 | 403 |  |  |
| 339 * | 7 | {3, 5, 7}, {8, 10}; 1–10, 2–10 | 108 / 42 / 42 | 177 | 260 | 1473 |  |  |
| 340 * | 7 | {1, 3, 8, 10}; 3–5, 3–6 | 108 / 39 / 39 | 267 | 357 | 355 |  |  |
| 341 * | 7 | {4, 6, 8, 10}; 1–10, 2–10 | 108 / 10 / 10 | 191 | 268 | 242 |  |  |
| 342 * | 7 | {5, 7, 9, 11}; 2–11, 3–11 | 108 / 5 / 5 | 201 | 310 | 1971 |  |  |
| 349 | 9 | {1, 6, 8, 10}, {2, 5}; none | 81 / 12 / 0 | **34** | 99 | 75 | L012 45 / 99; L010 (64 by its own count) | V3 V5 |
| 350 | 9 | {1, 6, 8, 10}, {2, 5}; none | 81 / 12 / 0 | **34** | 99 | 122 | L012 44 / 99; L010 (58 by its own count) | V3 V4 |
| 355 | 10 | {1, 3}, {4, 6, 8}, {9, 11}; none | 81 / 12 / 12 | **45** | 111 | 132 | L012 47 / 137 | V1 |
| 363 | 8 | {1, 3, 8, 10}; 3–6, 4–6 | 108 / 24 / 24 | 84 | 174 | 177 |  |  |
| 368 * | 8 | {1, 3, 8, 10}; 3–5, 3–6 | 108 / 11 / 11 | **60** | 154 | 162 |  |  |
| 402 | 7 | {1, 3}, {4, 7}, {9, 11}; 3–8 | 108 / 46 / 9 | 184 | 275 | 305 |  |  |
| 403 * | 7 | {4, 6, 8, 10}; 1–10, 2–10 | 108 / 12 / 12 | 253 | 352 | 342 |  |  |
| 404 * | 7 | {4, 6}, {8, 10}; 2–6, 2–7, 2–10, 2–11 | 144 / 56 / 56 | 1044 | 1190 | 1930 |  |  |
| 405 | 8 | {1, 8, 10}; 2–7, 3–6, 3–7, 4–6 | 144 / 56 / 56 | 104 | 224 | 201 |  |  |
| 424 | 8 | {1, 10}, {3, 5}, {6, 8}; 1–8, 2–8 | 108 / 18 / 18 | 107 | 199 | 242 |  |  |
| 425 | 8 | {1, 3, 8, 10}, {4, 7}; none | 81 / 39 / 39 | 169 | 221 | 253 |  |  |
| 427 * | 8 | {3, 5, 7}, {8, 10}; 1–10, 2–10 | 108 / 38 / 20 | 226 | 319 | 307 |  |  |
| 568 | 8 | {1, 3, 10}, {4, 6, 8}; none | 81 / 45 / 45 | 111 | 155 | 134 |  | V3 |
| 569 | 9 | {1, 3, 6, 8}; 8–10 | 108 / 28 / 16 | 91 | 177 | 184 |  | V1 |
| 570 * | 7 | {3, 5}, {6, 8, 10}; 1–10, 2–10 | 108 / 10 / 10 | 287 | 379 | 429 |  |  |
| 571 | 7 | {1, 3, 5, 10}, {7, 9}; none | 81 / 39 / 39 | 299 | 362 | 299 |  |  |
| 572 | 8 | {1, 3, 5, 8, 10}; none | 81 / 27 / 27 | 71 | 139 | 165 |  |  |
| 583 | 9 | {1, 3, 8, 10}; 3–6, 4–6 | 108 / 13 / 13 | **49** | 141 | 151 |  |  |
| 622 | 8 | {1, 3, 5, 10}, {6, 9}; none | 81 / 39 / 18 | 100 | 156 | 115 | L016, Theorem O (words, no count); L013 106 / 154 |  |
<!-- END TABLE -->

The table with the sizes of M stands in `results/case_steps_11.csv`. Files are in the repository for the results and the near misses:

<!-- BEGIN NEAR -->
Ring size 11, 10 near misses with 61 to 100 by List: 70 (62 / 148), 78 (65 / 131), 572 (71 / 139), 333 (72 / 164),
130 (76 / 138), 115 (80 / 164), 363 (84 / 174), 569 (91 / 177), 242 (92 / 180), 622 (100 / 156)
The other 57 candidates of ring size 11 have 104 to 1044 by List, 51 of them more than 150.
<!-- END NEAR -->

**The derivations with more than 100 by List are not in the repository** (1.3 MB). For these the csv has the reducer and both counts, and an
empty last column. A program outside the repository accepted them, and so did the separate program of the last reader. Here only the reducer,
the number of allowed words and the number of those that do not extend are computed again. **For these 57 rows "left over", List and Word by
word are copied:** the program here accepts any other numbers in their place as long as left over ≤ not extending ≤ words < Word by word and
100 < List < Word by word.

## 5. Shorter derivations for ring sizes 9 and 10

One derivation for each configuration that got shorter; for 325 a second one, because each of the two is shorter by one column. More than 60
by List: a candidate.

<!-- BEGIN SHORTER -->
| Configuration | Ring | Merge; added edges | Words / left over | List | Word by word | Shortest in L012 to L015 | Places / uses of Rule R | File |
|---|---|---|---|---|---|---|---|---|
| 26 | 9 | {1, 6, 8}, {3, 5}; none | 27 / 19 | 67 | 78 | L013 77 / 91 | 2 / 1 | `steps/configuration-026.txt` |
| 11 | 10 | {1, 9}, {2, 4}, {5, 7}; 1–7 | 54 / 10 | 70 | 111 | L015 81 / 121 | 2 / 1 | `steps/configuration-011.txt` |
| 13 | 10 | {1, 9}, {4, 6}; 1–6, 1–7, 2–6 | 72 / 14 | 82 | 134 | L015 88 / 142 | 0 / 0 | `steps/configuration-013.txt` |
| 14 | 10 | {3, 5, 7, 9}; 1–9 | 54 / 5 | **47** | 88 | L015 53 / 94 |  | `configuration-014.txt` |
| 28 | 10 | {1, 3}, {6, 8}; 3–5, 3–8, 8–10 | 72 / 14 | 80 | 138 | L015 90 / 149 | 1 / 0 | `steps/configuration-028.txt` |
| 29 | 10 | {1, 7}, {3, 5}; 1–5, 7–9 | 72 / 28 | 84 | 126 | L015 95 / 140 | 0 / 0 | `steps/configuration-029.txt` |
| 31 | 10 | {1, 3, 5, 7}; 7–9 | 54 / 13 | **35** | 82 | L015 43 / 90; L015 49 / 88 |  | `configuration-031.txt` |
| 33 | 10 | {2, 4}, {5, 7, 9}; 1–9 | 54 / 5 | 72 | 114 | L015 85 / 126 | 2 / 2 | `steps/configuration-033.txt` |
| 117 | 10 | {1, 9}, {3, 5}; 1–5, 1–6, 1–7 | 72 / 14 | 76 | 140 | L015 94 / 157 | 0 / 0 | `steps/configuration-117.txt` |
| 325 | 10 | {1, 3, 9}, {4, 6, 8}; none | 41 / 33 | **57** | 80 | L015 72 / 108; L015 75 / 86 | 2 / 2 | `steps/configuration-325.txt` |
| 325 | 10 | {1, 9}, {4, 6}; 1–6, 1–7, 2–6 | 72 / 23 | **54** | 113 | L015 72 / 108; L015 75 / 86 | 0 / 0 | `steps/configuration-325-list.txt` |
| 326 | 10 | {1, 5, 7}; 2–4, 7–9 | 72 / 36 | **53** | 107 | L015 69 / 129; L014 74 / 108 | 1 / 1 | `steps/configuration-326.txt` |
| 329 | 10 | {1, 3, 7, 9}; 3–5 | 54 / 21 | **59** | 100 | L015 60 / 103 |  | `configuration-329.txt` |
| 567 | 10 | {1, 3, 9}, {4, 7}; none | 54 / 20 | **59** | 93 | L013 60 / 96 | 0 / 0 | `steps/configuration-567.txt` |
<!-- END SHORTER -->

<!-- BEGIN COMPARED -->
All 14 are shorter by List than the shortest in L012 to L015. Word by word this is false for 325 (54 / 113 against 86) only.
<!-- END COMPARED -->

Dropped as not shorter by either column: lists for 325 (57 / 93), 326 (60 / 116) and 567 (59 / 93), and a second derivation for 26 with
another reducer (68 / 95).

**What Rule R gives.** For the five derivations with Rule R the same reducers were searched again without it. The best found were 70 / 80
for 26, 72 / 111 for 11, 74 / 115 for 33, 62 / 83 for 325 and 56 / 108 for 326. A program outside the repository accepted them; they are not
in the repository, and no run of its checker on them is on record. So 326 is within 60 by List without Rule R too, and 325 by its other
derivation. Most of the gain does not come from Rule R.

<!-- BEGIN LIBRARIES -->
Libraries: `parts.txt` (results and one table) 14 shapes, 43 lemmas, 102 lines; `near/parts.txt` (near misses) 20 shapes, 54 lemmas, 117 lines; `steps/parts.txt` (case steps) 8 shapes, 16 lemmas, 42 lines.
<!-- END LIBRARIES -->

A name P1, P2, … holds only inside its folder. `parts.txt` in the main folder also serves the catalogue.

## 6. A catalogue of sides

Take a vertex h of K whose removal cuts off a side. V1, V2 and V3 are the sides that occur most often in ring sizes up to 11; V4 and V5 lead
to short proofs. **V1** is a triangle of three fives. **V2** is a triangle of a six and two fives; the six sees the places 1, 2, 3 of the
arc. **V3** is a chain of three fives. **V4** and **V5** have two sixes and three fives, and one of the fives has no neighbour on the ring.
The shapes, with the vertices A, B, … in the order of the colours in the tables:

<!-- BEGIN SHAPES -->
```
V1: (A of degree 5: places 1 2; h; B C) (B of degree 5: places 2 3 4; A C) (C of degree 5: places 4 5; h; A B)
V2: (A of degree 6: places 1 2 3; h; B C) (B of degree 5: places 3 4 5; A C) (C of degree 5: places 5 6; h; A B)
V3: (A of degree 5: places 1 2 3; h; B) (B of degree 5: places 3 4; h; A C) (C of degree 5: places 4 5 6; h; B)
V4: (A of degree 6: places 1 2 3; h; B C) (B of degree 6: places 3 4 5; A C D) (C of degree 5: no place; h; A B D E)
    (D of degree 5: places 5 6; B C E) (E of degree 5: places 6 7; h; C D)
V5: (A of degree 6: places 1 2 3; h; B C) (B of degree 5: places 3 4; A C D) (C of degree 5: no place; h; A B D E)
    (D of degree 5: places 4 5; B C E) (E of degree 6: places 5 6 7; h; C D)
```
<!-- END SHAPES -->

<!-- BEGIN SIDES -->
| Side | Rows | Colours | By a part | No colouring | Never used | Configurations (twice: two places) |
|---|---|---|---|---|---|---|
| V1 | 14 | 31 | 3 | 21 | 24 | 3, 3, 6, 11, 16, 25, 29, 30, 31, 42, 43, 44, 45, 46, 114, 115, 134, 326, 332, 333, 355, 569 |
| V2 | 41 | 68 | 10 | 85 | 72 | 6, 9, 9, 10, 10, 15, 28, 40, 41, 70, 71, 72, 331 |
| V3 | 41 | 68 | 16 | 79 | 72 | 25, 28, 39, 325, 325, 330, 349, 350, 568 |
| V4 | 5 | 16 | 1 | 2 | 5 | 46, 70, 71, 350 |
| V5 | 5 | 16 | 1 | 2 | 5 | 45, 72, 349 |
<!-- END SIDES -->

Colours, By a part and No colouring together count every line of a side once. Never used says how many of these same lines are never used;
it is not a fourth kind.

In the tables below a row is a word on the arc, and the columns are the colours of h. Letters: colours of A, B, …, with which the side is
continued. "P…": the side is refuted by this lemma of `parts.txt` (the part and its colours stand in `results/case_steps_11/catalogue.txt`).
"–": the side cannot be continued; that it cannot be refuted is **not** claimed. "=": as in the column before, because neither colour is in
the row. "·": h sees the first and the last place of the arc and so never has this colour; the file has these lines, 178 in all, only so
that it is complete. For V4 and V5 only the words with one letter at the places 1, 3, 5, 7 are given.

**V1**
<!-- BEGIN V1 -->
| Arc | a | b | c | d | Arc | a | b | c | d | Arc | a | b | c | d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ababa` | · | – | – | = | `abcab` | · | · | – | – | `abcbd` | · | cda | – | · |
| `ababc` | · | cda | · | cda | `abcac` | · | – | · | cdb | `abcda` | · | dac | dab | cab |
| `abaca` | · | – | – | cdb | `abcad` | · | – | – | · | `abcdb` | · | · | – | – |
| `abacb` | · | · | – | cda | `abcba` | · | cad | – | P1 | `abcdc` | · | P1 | · | cab |
| `abacd` | · | cda | P1 | · | `abcbc` | · | cad | · | cda |  |  |  |  |  |
<!-- END V1 -->

**V2**
<!-- BEGIN V2 -->
| Arc | a | b | c | d | Arc | a | b | c | d | Arc | a | b | c | d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ababab` | · | · | – | = | `abcaba` | · | – | – | – | `abcbcd` | · | – | dab | · |
| `ababac` | · | – | · | cdb | `abcabc` | · | – | · | – | `abcbda` | · | dac | dab | P10 |
| `ababca` | · | – | – | cdb | `abcabd` | · | P1 | – | · | `abcbdb` | · | · | – | – |
| `ababcb` | · | · | – | cda | `abcaca` | · | – | – | – | `abcbdc` | · | – | · | – |
| `ababcd` | · | cda | P1 | · | `abcacb` | · | · | dba | P9 | `abcdab` | · | · | – | – |
| `abacab` | · | · | – | P1 | `abcacd` | · | dba | dba | · | `abcdac` | · | – | · | – |
| `abacac` | · | cbd | · | cdb | `abcada` | · | dbc | – | – | `abcdad` | · | dbc | – | · |
| `abacad` | · | dbc | – | · | `abcadb` | · | · | dba | P9 | `abcdba` | · | dac | – | – |
| `abacba` | · | – | – | – | `abcadc` | · | dba | · | – | `abcdbc` | · | – | · | – |
| `abacbc` | · | cda | · | cda | `abcbab` | · | · | – | – | `abcdbd` | · | dac | – | · |
| `abacbd` | · | cda | – | · | `abcbac` | · | – | · | – | `abcdca` | · | P1 | dab | – |
| `abacda` | · | dbc | – | – | `abcbad` | · | – | – | · | `abcdcb` | · | · | dba | – |
| `abacdb` | · | · | dba | cba | `abcbca` | · | – | dab | P10 | `abcdcd` | · | dba | dab | · |
| `abacdc` | · | cba | · | cba | `abcbcb` | · | · | – | – |  |  |  |  |  |
<!-- END V2 -->

**V3**
<!-- BEGIN V3 -->
| Arc | a | b | c | d | Arc | a | b | c | d | Arc | a | b | c | d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ababab` | · | · | – | = | `abcaba` | · | P1 | dbd | – | `abcbcd` | · | – | – | · |
| `ababac` | · | dcd | · | – | `abcabc` | · | – | · | – | `abcbda` | · | dac | – | – |
| `ababca` | · | dcd | – | – | `abcabd` | · | – | – | · | `abcbdb` | · | · | – | P6 |
| `ababcb` | · | · | P1 | – | `abcaca` | · | – | dbd | – | `abcbdc` | · | – | · | – |
| `ababcd` | · | cda | – | · | `abcacb` | · | · | dbd | – | `abcdab` | · | · | P1 | P1 |
| `abacab` | · | · | dbd | – | `abcacd` | · | – | – | · | `abcdac` | · | – | · | – |
| `abacac` | · | P1 | · | – | `abcada` | · | – | – | – | `abcdad` | · | dac | dab | · |
| `abacad` | · | P6 | – | · | `abcadb` | · | · | – | – | `abcdba` | · | dac | P1 | P1 |
| `abacba` | · | P1 | dbd | – | `abcadc` | · | – | · | – | `abcdbc` | · | – | · | – |
| `abacbc` | · | cda | · | cba | `abcbab` | · | · | dad | – | `abcdbd` | · | dac | dba | · |
| `abacbd` | · | cda | dba | · | `abcbac` | · | dad | · | – | `abcdca` | · | – | dab | – |
| `abacda` | · | – | – | – | `abcbad` | · | dac | – | · | `abcdcb` | · | · | dba | – |
| `abacdb` | · | · | dba | cba | `abcbca` | · | dad | dad | – | `abcdcd` | · | – | dab | · |
| `abacdc` | · | cda | · | cba | `abcbcb` | · | · | dad | – |  |  |  |  |  |
<!-- END V3 -->

**V4** and **V5**
<!-- BEGIN V4 -->
| Arc | a | b | c | d |
|---|---|---|---|---|
| `abababa` | · | cdacd | P1 | = |
| `ababaca` | · | cdabd | dcabd | – |
| `abacaba` | · | cbacd | dbacd | cbadc |
| `abacaca` | · | cdabd | dbadb | cbadb |
| `abacada` | · | cdabc | dbacb | cbacb |
<!-- END V4 -->

<!-- BEGIN V5 -->
| Arc | a | b | c | d |
|---|---|---|---|---|
| `abababa` | · | cdacd | P1 | = |
| `ababaca` | · | cdacd | dcadb | cdacb |
| `abacaba` | · | cbadc | – | cbadc |
| `abacaca` | · | cdabd | dbadb | cbadb |
| `abacada` | · | cbadc | dbadb | cbadb |
<!-- END V5 -->

A table does not depend on the rest of the configuration or on the reducer.

**V4 and V5 in words.** Let a be the letter at the places 1, 3, 5, 7 of the arc, l₂, l₄, l₆ the letters between them, and q ≠ a the colour
of h.

- *V4 (46, 70, 71, 350) can be continued with h = q except if l₂ = l₄ ≠ q and l₆ ≠ q.*
- *V5 (45, 72, 349) can be continued with h = q except if l₂ = l₆ ≠ q and l₄ is q or l₂.*

For 350 and 349 this is the sentence of L012 on the right side, proved there by hand; for all seven places the program goes through all
words and colours. So this side excludes at most two of the three colours q, and only the other side is left to look at: V1 for 45 and 46,
V2 for 70, 71 and 72, V3 for 349 and 350.

**One table for seven configurations.** The files `one-table-NNN.txt` are made in this way, with the cut at h alone and no colouring of the
whole K. They are not always the shortest derivations known (L012 has 21 / 68 for 45 and 36 / 74 for 46).

<!-- BEGIN ONE -->
| Configuration | Ring | Merge; added edges | Words / not extending / left over | Pairs | Cells | List | Word by word |
|---|---|---|---|---|---|---|---|
| 45 | 10 | {1, 5, 7, 9}; 1–3 | 54 / 4 / 0 | 10 | 14 | 28 | 68 |
| 46 | 10 | {1, 5, 7, 9}; 2–4 | 54 / 4 / 2 | 10 | 16 | 38 | 74 |
| 70 | 11 | {1, 3, 5, 7}; 8–11, 9–11 | 108 / 13 / 6 | 14 | 18 | 64 | 148 |
| 71 | 11 | {1, 3, 5, 7}; 8–10, 8–11 | 108 / 13 / 6 | 11 | 18 | 61 | 145 |
| 72 | 11 | {1, 6, 8, 10}, {3, 5}; none | 81 / 9 / 2 | 14 | 18 | 52 | 114 |
| 349 | 11 | {1, 6, 8, 10}, {2, 5}; none | 81 / 12 / 0 | 14 | 16 | 34 | 99 |
| 350 | 11 | {1, 6, 8, 10}, {2, 5}; none | 81 / 12 / 0 | 14 | 16 | 34 | 99 |
<!-- END ONE -->

## 7. What cannot work

**Lemma 2.** *Every proper, non-crossing merge of a ring with 11 vertices, with any added edges drawable with it, allows at least 81 words.*

*Proof.* Take the hulls of the blocks out of the disc. The regions that are left have m₁, …, m_k ring edges on their boundary, and the sum
of the m_j is 11, as there are 11 ring edges. Join each block to one vertex. The boundary of region j becomes a circuit with m_j vertices
(a double edge if m_j = 2; m_j = 1 is impossible, as the merge is proper), the circuits hang together at single vertices like a tree, and
each added edge is a chord of one circuit or repeats an edge. More chords allow fewer colourings, and a circuit of m vertices with as many
non-crossing chords as possible has 4 · 3 · 2^(m−2) colourings with four colours. So there are at least 4 · ∏ 3 · 2^(m_j−2) colourings. For
even m, 3 · 2^(m−2) ≥ 3^(m/2); for odd m, 3 · 2^(m−2) ≥ 2 · 3^((m−1)/2) (true for m = 2 and 3; from m to m + 2 the left side grows by the
factor 4, the right side by 3). As 11 is odd, the number t of odd m_j is odd, and the product is at least 2^t · 3^((11−t)/2) ≥ 2 · 3⁵.
(From t to t + 2 the factor is 4/3.) So there are at least 4 · 2 · 3⁵ = 1944 colourings. An odd ring needs at least three colours, so each
word stands for exactly 24 colourings: at least 81 words. ∎

Word by word counts every allowed word at least once. **So no derivation from one merge with added edges on a ring of 11 vertices can have
at most 60 by Word by word**, safe or not. (The lemma does not speak of reducers with new vertices in the disc.) A program went through all
of them:

<!-- BEGIN FEWEST -->
- Ring size 11: 1585 proper non-crossing merges, 156981 largest sets of added edges; the fewest words are 81, the next number is 108.
- Ring sizes 5, 7 and 9: 3, 9 and 27 words.
- Every safe merge with 81 words allows a word of M for 40, 52, 60, 124, 330, 334, 336, 339, 342 and 404, and for no other configuration of ring size 11.
<!-- END FEWEST -->

**M** is the largest consistent set of words (L015, section 8): no word in M can be settled by (S1), (S3), Rule P and symmetries. So a
reducer that allows a word of M is of no use with these rules. M is not empty for the 37 configurations with a star. *Tests* means: the
merge is safe by C1, C3 and C4 of L004, and (a) and (b) are shown by the same tests or by ring neighbours, as in L015, section 8. These are
sufficient conditions, not necessary ones. **Rule R is not named in the Remark of L015.** So what is said below on 334, 116 and the 81 words
is not claimed for proofs that also use Rule R.

<!-- BEGIN REACH -->
- All 1585 proper non-crossing merges are safe for 334 and for 116; with them go 156981 largest sets of added edges.
- 334: M has 3452 words, and at least 8 of them are always allowed (exactly 8 for {1, 8, 10}, {3, 5, 7} with 1–3, 1–7).
- 116: M has 2020 words; 5978 words have no derivation, and at least 31 of these are always allowed.
<!-- END REACH -->

- **334.** No merge with any number of added edges that passes the tests, together with (S1), (S3), Rule P and symmetries, gives a proof.
  L015, section 8, says the same of configuration 36, which has ring size 10. Nothing is said about other proofs of 334.
- **116.** The words without a derivation are those that **windows, fans, tail families, Rule P and symmetries** cannot settle, with all
  proper parts of K as places for Rule P and any number of helpers. So these means cannot finish a proof of 116 from one reducer that passes
  the tests. This is weaker than for 334: M has only 2020 words, and by its definition every word outside M can be shown not to be in S if
  each pattern may be answered by a swap of its own. The program finds reducers that avoid M, so there are derivations of that kind. None
  was written down, and their length is not known. Case steps are of that kind; whether short ones settle the words is not known.

## 8. Four proofs in full

These are the files of the repository, only joined as section 3 says. Lemmas on parts that they use stand at the end.

### Configuration 134 (ring size 11), 47 / 139

*The words left over.* Let a be the colour of 1, 5, 7, 10, and β, p, s those of 2, 8, 9; z is the colour other than a, p, s. A word is left
over exactly if one of these holds: (1) 2 and 4 have the same colour β, and β = p; (2) 2 and 4 have the same colour β, β = s, and p is the
colour of 6 or of 11; (3) 11 has p, 6 has s, and β = z or 2 and 4 differ. These are 36 of the 108 words. (Compared by program; found by a
reader.)

<!-- BEGIN FILE 134 -->
```
configuration 134; ring 11; merge {1, 5, 7, 10}; added edges 1-3
neighbours 12: 14 5 15 16 17 1 13; 13: 2 18 14 12 1; 14: 5 12 13 18 4; 15: 6 7 19 16 12 5; 16: 17 12 15 19 20;
   17: 11 1 12 16 20 21 10; 18: 13 2 3 4 14; 19: 7 8 20 16 15; 20: 8 21 17 16 19; 21: 20 8 9 10 17
paths [1, 5 merged (C4) | 1, 12, 5 | 13; 15] [1, 7 merged (C4) | 1, 12, 15, 7 | 13; 16]
   [1, 10 merged (C4) | 1, 17, 10 | 12; ring 11] [5, 7 merged (C4) | 5, 15, 7 | ring 6; 12]
   [5, 10 merged (C4) | 5, 12, 17, 10 | 15; 13] [7, 10 merged (C4) | 7, 15, 12, 17, 10 | 16, 19; 13, 14]
   [1, 3 different (C3) | 1, 13, 18, 3 | ring 2; 12] [3, 5 different (C3) | 3, 18, 14, 5 | ring 4; 12]
   [3, 7 different (C3) | 3, 18, 13, 12, 15, 7 | 14, ring 4; 16, 17]
   [3, 10 different (C3) | 3, 18, 13, 12, 17, 10 | 14, 15; ring 1 and 2]
abccbcdadb  allows d ac abc ab bd abd bd c acd ad abd: dacadadcada dacadadcadb dabadadcada dabadadcadb dabadbdcada dabadbdcadb
   dacadbdcada dacadbdcadb dacbdadcada dacbdadcadb dcabdadcada dcabdadcadb dcbadbdcadb dcbadbdcada dcabdbdcada dcabdbdcadb
   dcbadadcadb dcbadadcada dacbdbdcada dacbdbdcadb
abcbcbdada  allows cd ac abc ab d acd cd bc bcd cd acd: dabadadbcda dacadadcbdc dabadadbcdc dabadadcbda dacadadbcdc dabadadcbdc
   dacadcdcbda dacadcdcbdc dacadcdbcda dacadcdbcdc dabadcdbcda dabadcdbcdc dabadcdcbda dabadcdcbdc dcbadcdcbdc dcbadcdcbda
   dcabdcdcbdc dcabdcdcbda dacbdadcbda dacbdadcbdc dcabdcdbcdc dcabdcdbcda dacbdadbcda dacbdadbcdc dcabdadcbdc dacbdcdcbda
   dacbdcdcbdc dcabdadbcdc dcabdadbcda dacbdcdbcda dacbdcdbcdc dcbadadcbdc
abccdbdaca  allows cd ac abc ab bd abd bd bd bcd cd acd: dabadbdbcdc dacadbdbcdc dcbadbdbcdc dcbadbdbcda dcabdbdbcdc dcabdbdbcda
   dacbdbdbcda dacbdbdbcdc
abcbdcdaba  allows d ac abc ab d acd cd cd bcd bd abd: dcbadcdcbdb dcabdcdcbdb dacbdadcbdb dacbdcdcbdb
abccbcdada  allows d ac abc ab bd abd bd bc bcd bd abd: dacbdadbcdb dcbadbdbcdb dcabdadbcdb dcbadadbcdb dacbdbdcbda dacbdbdcbdb
   dcabdbdbcdb dacbdbdbcdb
left over abcbababcab abcbababcac abcbababcad abcbababdab abcbababdac abcbababdad abcbabacbac abcbabadbad abcbacabcab
   abcbacabcac abcbacabcad abcbacabdab abcbacabdac abcbacabdad abcbacacbab abcbacacbac abcbacacbad abcbacadbad abcbacadcad
   abcbadabcab abcbadabcac abcbadabcad abcbadabdab abcbadabdac abcbadabdad abcbadacbac abcbadacdac abcbadadbab abcbadadbac
   abcbadadbad abcdabacbac abcdabadbad abcdacabcab abcdacadcad abcdadabdab abcdadacdac
part 16 17 20 21, colours 12 = a, 13 = d, 14 = c, 15 = c, 18 = b, 19 = d, ring 11 1 12 15 19 8 9 10 shows abacdacb: P22 (as babcadca, read 2 1 8 7 6 5 4 3)
   1. abcbababcab as bacababacba; 2. abcbacabdab as badabdbacba; 3. abcbadabcab as bacabdbacba
part 14 18, colours 12 = d, 13 = b, 15 = b, 16 = c, 17 = a, 19 = d, 20 = b, 21 = d, ring 2 3 4 5 12 13 shows abacdb: P1
   4. abcbababcac as cabacacabcb; 5. abcbababcad as cabacacabcd; 6. abcbadabcad as cabacdcabcd
part 16 17 20 21, colours 12 = a, 13 = d, 14 = c, 15 = c, 18 = b, 19 = d, ring 11 1 12 15 19 8 9 10 shows abacdadb: P21 (as babdadca, read 2 1 8 7 6 5 4 3)
   7. abcbababdab as bacababadba; 8. abcbacabcab as badabdbadba; 9. abcbadabdab as bacabdbadba; 10. abcdadacdac as bcadbdbadba
part 16 20 21, colours 12 = a, 13 = c, 14 = b, 15 = b, 17 = b, 18 = d, 19 = a, ring 12 15 19 8 9 10 17 shows abacadb: P6
   11. abcbadadbab as dabadcdcada; 12. abcbabadbad as dabadadcadc; 13. abcbacacbab as dacadcdcada;
   14. abcbacacbac as dacadcdcadc; 15. abcbadadbad as dabadcdcadc; 16. abcdacadcad as dbacdadcadc
part 14 18, colours 12 = d, 13 = b, 15 = b, 16 = c, 17 = a, 19 = a, 20 = b, 21 = c, ring 2 3 4 5 12 13 shows abacdb: P1
   17. abcbadadbdc as cabacdcdadb (helper)
part 19 20 21, colours 12 = a, 13 = c, 14 = d, 15 = d, 16 = b, 17 = c, 18 = b, ring 9 10 17 16 15 7 8 shows abcbdbd: P6 (as bdbcbad, read 6 5 4 3 2 1 7)
   18. abcbabacbac as badababdabd; 19. abcbacadbad as bacabcbdabd; 20. abcbadacbac as badabcbdabd;
   21. abcdabacbac as badcbabdabd; 22. abcdacabcab as bdacbabdabd; 23. abcdadabdab as bdcababdabd
part 14 18, colours 12 = d, 13 = b, 15 = a, 16 = b, 17 = a, 19 = d, 20 = c, 21 = d, ring 2 3 4 5 12 13 shows abacdb: P1
   24. abcbacabcac as cabacbcabcb; 25. abcbacabcad as cabacbcabcd; 26. abcbacacbad as cabacbcbacd;
   27. abcbadabcac as cabacdcabcb
part 13 18, colours 12 = c, 14 = a, 15 = b, 16 = d, 17 = b, 19 = a, 20 = c, 21 = a, ring 3 4 14 12 1 2 shows abacdb: P1
   28. abcbacabdac as dbabdadbcda; 29. abcbacabdad as dbabdadbcdc; 30. abcbadabdac as dbabdcdbcda;
   31. abcbadabdad as dbabdcdbcdc
part 16 19, colours 12 = b, 13 = c, 14 = a, 15 = c, 17 = a, 18 = d, 20 = d, 21 = b, ring 17 12 15 7 8 20 shows abcdcd: P1 (as dcdabc, read 4 5 6 1 2 3)
   32. abcbacadcad as dbabdadcadc; 33. abcbadacdac as dbcbdadcadc; 34. abcdabadbad as dabcdadcadc
35. abcbadadbac split ad | bc, k = 3, window: 9 -> abcbadadcac -> E bcdcadabcb; 10 -> abcbadadbdc -> entry 17;
      11 -> abcbadadbab -> entry 11
36. abcbababdac split ac | bd, k = 4, tail family: 2 3 4 5 6 7 8 9 -> adadcdcdbac -> E bcaacdbbac;
      4 6 8 9 -> abcdadadbac -> E cdbbadacbc; 6 8 9 -> abcbadadbac -> entry 35; 8 9 -> abcbabadbac -> E bcddadacbc
37. abcbababdad split ab | cd, k = 3, window: 9 -> abcbababcad -> entry 5; 10 -> abcbababdbd -> E bcddacacda;
      11 -> abcbababdac -> entry 36
count 10 pairs, 5 colourings, 1 (no word is missing), 19 lines, 12 lines of P1, P5, P6, P20, P21, P22: 47; word by word: 139
```
<!-- END FILE 134 -->

### Configuration 21 (ring size 11), 32 / 98

*The words left over, by hand.* Let a be the colour of 2, 4, 6, 8, 10 and l_i that of i. Give 12 the colour a. Then 18 must have the colour
z other than a, l₁, l₁₁, and 13 the colour l₁₁. Go along 14, 15, 16, 17: each needs a colour other than a, than the one before, and than l₃,
l₅, l₇, l₉ in turn, and 17 must not have z. This fails only if no step leaves a choice and the walk ends in z. That happens for (2⁴ − 1)/3 =
5 words. That these do not extend with another colour of 12 is checked by program.

<!-- BEGIN FILE 21 -->
```
configuration 21; ring 11; merge {2, 4, 6, 8, 10}; added edges none
neighbours 12: 14 15 16 17 18 13; 13: 2 14 12 18 1; 14: 2 3 4 15 12 13; 15: 4 5 6 16 12 14; 16: 6 7 8 17 12 15;
   17: 8 9 10 18 12 16; 18: 13 12 17 10 11 1
paths [2, 4 merged (C4) | 2, 14, 4 | ring 3; 12] [2, 6 merged (C4) | 2, 14, 15, 6 | ring 4; 12]
   [2, 8 merged (C4) | 2, 13, 12, 16, 8 | 14, 15; 17, 18] [2, 10 merged (C4) | 2, 13, 18, 10 | 12; ring 1]
   [4, 6 merged (C4) | 4, 15, 6 | ring 5; 12] [4, 8 merged (C4) | 4, 15, 16, 8 | ring 6; 12]
   [4, 10 merged (C4) | 4, 14, 12, 17, 10 | 15, 16; 13, 18] [6, 8 merged (C4) | 6, 16, 8 | ring 7; 12]
   [6, 10 merged (C4) | 6, 16, 17, 10 | ring 8; 12] [8, 10 merged (C4) | 8, 17, 10 | ring 9; 12]
abcbcbc  allows ad ad abd ad acd ad abd ad acd ad abd: adadadadadb adadadadcdb adadadbdadb adadadbdcdb adadcdadadb adadcdadcdb
   adadcdbdadb adadcdbdcdb adbdadadadb adbdadadcdb adbdadbdadb adbdadbdcdb adbdcdadadb adbdcdadcdb adbdcdbdadb adbdcdbdcdb
abcbcdc  allows ad ad abd ad acd ad abd ab abc ab abd: dadadadabab dadadababab dadacadabab dadacababab dabadadabab dabadababab
   dabacadabab dabacababab
abcbdbc  allows ad ad abd ad acd ac abc ac acd ad abd: dadadacadab dadadacacab dadacacadab dadacacacab dabadacadab dabadacacab
   dabacacadab dabacacacab
abcdcbc  allows ad ad abd ab abc ab abd ad acd ad abd: dadabadadab dadabadacab dadababadab dadababacab dababadadab dababadacab
   dabababadab dabababacab
abcdbdc  allows ad ad abd ab abc ac acd ac abc ab abd: dadabadabab dadacacabab dadabacabab dadabacacab dababadabab dababacabab
   dababacacab dabacacabab
abcdcdc  allows ad ad abd ab abc ab abd ab abc ab abd: dadabababab dababababab
abcbdbd  allows ac ad abd ad acd ac abc ac acd ac abc: cadacacacab cadacacadab cadacabacab cadacabadab cadadacacab cadadacadab
   cadadabacab cadadabadab
abcbdcd  allows ac ad abd ad acd ac abc ab abd ab abc: cadacacabab cadacababab cadadacabab cadadababab
abcbcbd  allows ac ad abd ad acd ad abd ad acd ac abc: cadacadacab cadacadadab cadadadacab cadadadadab
abcdbcd  allows ac ad abd ab abc ac acd ad abd ab abc: cadacadabab cabacadabab cadabacadab cadabacabab cadabadadab cadabadabab
abcdcbd  allows ac ad abd ab abc ab abd ad acd ac abc: cababadacab cadabadacab cadababacab cadababadab
left over abababcbdbd ababcbdbabc abcbcbcbdbd abcbdbababd abcbdbdbdbd
part 12 18, colours 13 = b, 14 = a, 15 = b, 16 = a, 17 = b, ring 14 15 16 17 10 11 1 13 shows ababcadb: P3
   1. abababcbdbd as dcdcdcbcaca; 2. ababcbdbabc as dcdcacbcdca
part 17 18, colours 12 = b, 13 = c, 14 = a, 15 = d, 16 = a, ring 9 8 16 12 13 1 11 10 shows ababcdab: P2 (as ababadcb, read 3 2 1 8 7 6 5 4)
   3. abcbcbcbdbd as dbcbcbcbaba
part 12 18, colours 13 = b, 14 = a, 15 = b, 16 = a, 17 = b, ring 16 15 14 13 1 11 10 17 shows ababcadb: P3
   4. abcbdbababd as cdbdadcdcda
part 12 18, colours 13 = b, 14 = a, 15 = b, 16 = a, 17 = b, ring 16 15 14 13 1 11 10 17 shows ababacdb: P2
   5. abcbdbdbdbd as adbdcdcdcdc
count 10 pairs, 11 colourings, 1 (no word is missing), 4 lines, 6 lines of P2, P3: 32; word by word: 98
```
<!-- END FILE 21 -->

### Configuration 326 (ring size 10), 53 / 107

All words are settled with the lemmas P1, P2, P3 below. "Q3", "Q2" and "Q1" are words on the ring of place 1, all of K but 18.

<!-- BEGIN FILE 326 -->
```
configuration 326; ring 10; merge {1, 5, 7}; added edges 2-4, 7-9
neighbours 11: 13 14 15 7 16 17 1 12; 12: 2 3 13 11 1; 13: 3 4 14 11 12; 14: 4 5 15 11 13; 15: 5 6 7 11 14; 16: 8 18 17 11 7;
   17: 1 11 16 18 10; 18: 16 8 9 10 17
paths [1, 5 merged (C4) | 1, 11, 14, 5 | 12; 15] [1, 7 merged (C4) | 1, 11, 7 | 12; 16]
   [5, 7 merged (C4) | 5, 15, 7 | ring 6; 11] [1, 9 different (C3) | 1, 17, 18, 9 | 11; ring 10]
   [2, 4 different (C3) | 2, 12, 13, 4 | ring 3; 11] [2, 5 different (C3) | 2, 12, 11, 14, 5 | 13; 15]
   [2, 7 different (C3) | 2, 12, 11, 7 | 13; 16] [5, 9 different (C3) | 5, 14, 11, 16, 18, 9 | 15, ring 7; 12, 13]
   [7, 9 different (C3) | 7, 16, 18, 9 | ring 8; 11]
condition (b) 2-4 and {1, 5, 7}: 2
abcdbbdc  allows c acd ad ab ac acd cd ad abd ab: cadbcacada cadbcacadb cadbcacaba cdabcdcdba cdabcdcada cadbcacdab cadbcacdba
   cdabcdcaba cadbcdcada cadbcdcadb cadbcdcaba cdabcacdba cdabcacada cadbcdcdab cadbcdcdba cdabcacaba
abcdbdbc  allows cd acd ad ab ac acd c ab abd ad: cadbcacbad cadbcacbda cadbcdcbad cadbcdcbda
abcbcbcd  allows d acd ad ad ad abd d ac abc ab: dcdadadcab dcdadadcba dcdadadaca dcdadadacb dcdadadaba dcdadbdcab dcdadbdcba
   dcdadbdaca dcdadbdacb dcdadbdaba
abcbccbd  allows cd acd ad ad ad abd bd ab abc ac: dcdadadabc dcdadadbca dcdadadbac dcdadbdabc dcdadbdbca dcdadbdbac
left over abacababcb abacababcd abacababdb abacababdc abacabacbc abacabacbd abacabacdb abacabacdc abacabadbc abacabadbd
   abacabadcb abacabadcd abacacabcb abacacabdb abacacadbd abacacadcd abacadabcb abacadabdb abacadadbd abacadadcd abcdabadbd
   abcdabadcd abcdacadbd abcdacadcd abcdadabcb abcdadabcd abcdadabdb abcdadabdc abcdadacbc abcdadacbd abcdadacdb abcdadacdc
   abcdadadbc abcdadadbd abcdadadcb abcdadadcd
part 1. 12 13 14, colours 11 = b, 15 = c, 16 = c, 17 = d, 18 = a, ring 1 2 3 4 5 15 11 shows abacacb: P2 (as cacabab, read 6 5 4 3 2 1 7)
   abacababcb, abacababdb, abacababdc, abacadabcb, abacadabdb
part 2. 13 14 15, colours 11 = d, 12 = a, 16 = a, 17 = c, 18 = b, ring 12 3 4 5 6 7 11 shows abcbdbd: P3 (as bdbcbad, read 6 5 4 3 2 1 7)
   abacababcd as bdbcbdbdca, abacabacbd as bdbcbdbcda
part 3. 12 13 14, colours 11 = d, 15 = a, 16 = c, 17 = a, 18 = b, ring 15 5 4 3 2 1 11 shows abcbdbd: P3 (as bdbcbad, read 6 5 4 3 2 1 7)
   abacabadbc as bdbcbdbadc, abacabadcb as bdbcbdbacd, abacacabcb as bdbcbcbdcd, abacacabdb as bdbcbcbdad
part 4. 13 14 15, colours 11 = b, 12 = c, 16 = d, 17 = c, 18 = a, ring 7 6 5 4 3 12 11 shows abacacb: P2 (as cacabab, read 6 5 4 3 2 1 7)
   abacabacdb, abacadadbd as adacababdb, abacadadcd as adacababcb
part 5. 16 18, colours 11 = c, 12 = a, 13 = b, 14 = d, 15 = b, 17 = a, ring 9 10 17 11 7 8 shows abacdb: P1
   abacbcadcd as dcdacadbab
step 1. abacacadcd: if 4 !~ 6: swap D(4) u D(5) u D(7) -> E cdbadadb: abadbcbcdc / E dcacaacb: babdbcbdcd;
      otherwise: swap D(5) -> part 5: abacbcadcd
part 6. 16 18, colours 11 = b, 12 = d, 13 = c, 14 = d, 15 = c, 17 = c, ring 7 11 17 10 9 8 shows abcdcd: P1 (as dcdabc, read 4 5 6 1 2 3)
   abacacadbd as acababadcd
place 1: 11 12 13 14 15 16 17, ring 8 18 10 1 2 3 4 5 6 7
Q1 in place 1. ababcbdbdb  R gives part 6 bcbdbdbaca (as abacacadbd) and step 1 bcbdbdbada (as abacacadcd)
Q2 in place 1. ababcbdbcb: if 8 !~ 10: swap D(8) -> E adcbdcd: ababcadacb, ababcbdacb; otherwise: swap D(9) -> Q1: ababcbdbdb
Q3 in place 1. acacdcacdc: if 4 !~ 8: swap D(4) -> E abcdbdb: acadcdacdc / E abcdbbc: adadcdacdc;
      otherwise: swap D(7) -> Q2: acacdcbcdc (as ababcbdbcb)
part 7. 11 12 13 14 15 16 17, colours 18 = b, ring 8 18 10 1 2 3 4 5 6 7 shows ababcbabcb: Q3
   abacabacbc as bcbabcbaca, abacabacdc as bcbabcbada
part 8. 11 12 13 14 15 16 17, colours 18 = b, ring 8 18 10 1 2 3 4 5 6 7 shows ababcbdbcb: Q2
   abacabadbd as bcbdbcbaca, abacabadcd as bcbdbcbada
part 9. 16 18, colours 11 = b, 12 = d, 13 = a, 14 = c, 15 = d, 17 = c, ring 7 11 17 10 9 8 shows abcdcd: P1 (as dcdabc, read 4 5 6 1 2 3)
   abcdabadbd as acbdacadcd, abcdabadcd
part 10. 12 13, colours 11 = c, 14 = d, 15 = a, 16 = d, 17 = a, 18 = b, ring 2 1 11 14 4 3 shows abcdcd: P1 (as dcdabc, read 4 5 6 1 2 3)
   abcdacadbd as badcbdbcac, abcdacadcd as badcbdbcdc, abcdadabcd as badcbcbadc, abcdadabdc as badcbcbacd,
   abcdadadbc as badcbcbcad, abcdadadbd as badcbcbcac, abcdadadcd as badcbcbcdc
step 2. adbcacadbd: if 2 ~ 4: swap D(3) -> part 3: adacacadbd (as abacacabdb);
      if 4 ~ 10: swap D(1) u D(2) -> E cdbdbbac: bcacacadbd; if 4 !~ 8: swap D(4) -> E dcacbbca: adbdacadbd, adbdadadbd;
      otherwise: swap D(2) u D(10) -> E cdabdbda: acbcacadbc
part 11. 17 18, colours 11 = b, 12 = d, 13 = a, 14 = d, 15 = c, 16 = c, ring 1 11 16 8 9 10 shows abcdcd: P1 (as dcdabc, read 4 5 6 1 2 3)
   abcbcdadbd as acbcbdadcd
step 3. adbcacadcd: if 4 ~ 6: swap D(5) -> part 11: adbcbcadcd (as acbcbdadcd, read 7 6 5 4 3 2 1 10 9 8);
      if 4 !~ 8: swap D(4) -> E dcacbbca: adbdacadcd / part 9: acbdacadcd (as abcdabadbd);
      otherwise: swap D(6) -> E dcabcbca: adbcadadcd
part 12. 13 14, colours 11 = a, 12 = b, 15 = c, 16 = c, 17 = b, 18 = d, ring 3 12 11 15 5 4 shows abacdb: P1
   abcdadacbc as dcabdbdaca, abcdadacdb as dcabdbdabc, abcdadacdc as dcabdbdaba, abcdadadcb as dcabdbdbac
part 13. 12 13, colours 11 = c, 14 = d, 15 = a, 16 = a, 17 = d, 18 = b, ring 2 1 11 14 4 3 shows abcdcd: P1 (as dcdabc, read 4 5 6 1 2 3)
   abcdadacbd as badcbcbdac
count 9 pairs, 4 colourings, 1 (no word is missing), 33 lines, 0 by symmetry, 6 lines of lemmas: 53; word by word: 107; lemmas: P1 P2 P3
```
<!-- END FILE 326 -->

### Configuration 26 (ring size 9), 67 / 78: a candidate

26 has the vertex 10 of degree 7 with the path 11, 12, 13, 14 around it; 13 is a six, the others are fives. Let a be the colour of 1, 6, 8,
b that of 2 and c that of 3 and 5. The allowed words are a b c **x** c a **y** a **z** with x in {a, b, d} and y, z in {b, c, d}: 27 words.

*Such a word extends exactly if x ≠ a, y ≠ c and z ≠ b.* Proof. 10 sees 1, 2 and 3, so it has d. 12 sees 5, 6 and 10 with c, a and d, so it
has b. 11 sees 3 and 5 with c, 10 with d and 12 with b, so it has a; possible exactly if x ≠ a. 13 sees 6 and 8 with a, 10 with d and 12
with b, so it has c; possible exactly if y ≠ c. 14 sees 8 and 1 with a, 10 with d and 13 with c, so it has b; possible exactly if z ≠ b. ∎
So 8 words extend and 19 are left over.

<!-- BEGIN FILE 26 -->
```
configuration 26; ring 9; merge {1, 6, 8} {3, 5}; added edges none
neighbours 10: 2 3 11 12 13 14 1; 11: 3 4 5 12 10; 12: 11 5 6 13 10; 13: 12 6 7 8 14 10; 14: 13 8 9 1 10
paths [1, 6 merged (C4) | 1, 10, 12, 6 | 11; 13] [1, 8 merged (C4) | 1, 14, 8 | 10; ring 9]
   [6, 8 merged (C4) | 6, 13, 8 | ring 7; 10] [3, 5 merged (C4) | 3, 11, 5 | ring 4; 10]
   [1, 3 different (C1) | common neighbour 10] [1, 5 different (C3) | 1, 10, 11, 5 | ring 2; 12]
   [3, 6 different (C3) | 3, 10, 12, 6 | 11; 13] [3, 8 different (C3) | 3, 10, 13, 8 | 11; 14]
   [5, 8 different (C3) | 5, 12, 13, 8 | ring 6; 10]
abcdc  allows bd bcd cd acd ad ab abc ab abd: bcdcdbcbd bcdcdbcba bcdcdbabd bcdcdbaba bcdadbcbd bcdadbcba bcdadbabd bcdadbaba
left over abcacabab abcacabac abcacabad abcacacab abcacacac abcacacad abcacadab abcacadac abcacadad abcbcabab abcbcacab
   abcbcacac abcbcacad abcbcadab abcdcabab abcdcacab abcdcacac abcdcacad abcdcadab
place 1: 10 11 12 14, ring 8 9 1 2 3 4 5 6 13
place 2: 10 12 14, ring 2 3 11 5 6 13 8 9 1
Q1 in place 2. abcbcbcab  R in place 1 gives E cdad cabababcb and E cadd cababdbcb
Q2 in place 2. acdcdcdad: always: swap D(1) u D(2) -> E abb: bdcdcdcac / Q1: bdcdcdcbd (as abcbcbcab)
part 1. 10 12 14, colours 11 = c, 13 = b, ring 2 3 11 5 6 13 8 9 1 shows abcbcbcac: Q2
   abcbcabab as cababcaca, abcbcadab as cababcdca, abcdcabab as cabdbcaca, abcdcadab as cabdbcdca
step 1. abcacadab: if 3 !~ 5: swap D(3) -> E cbdbd: abdacacab, abdacadab; otherwise: swap D(4) -> part 1: abcbcadab
step 2. acbabacad: if 1 !~ 3: swap D(1) -> E adcdc: bcbabacad, bcbabacbd;
      otherwise: swap D(2) -> step 1: adbabacad (as abcacadab)
step 3. acdadadab: if 6 !~ 8: swap D(6) -> E bcacd: acdadbdab, acdbdbdab;
      otherwise: swap D(7) -> step 2: acdadacab (as abcacabad)
step 4. abcacadad: if 3 ~ 5: swap D(4) -> E dabcb: abcbcadad; if 4 ~ 6: swap D(5) -> E dbcbc: abcadadad;
      if 5 ~ 7: swap D(6) -> E dbacb: abcacbdad; otherwise: swap D(7) -> step 3: abcacacad
step 5. acbabacac: if 1 !~ 3: swap D(1) u D(2) u D(7) -> E acdbc: bdbabadad / E acdcd: bdbabadbc;
      otherwise: swap D(2) -> step 4: adbabacac (as abcacadad)
step 6. acdadabad: if 1 !~ 6: swap D(1) -> E acbdc: bcdadabad, bcdbdabad;
      otherwise: swap D(9) -> step 1: acdadabac (as abcacadab)
step 7. acbabacab: always: swap D(2) u D(3) -> E bcdcd: adababdab / step 6: bdababcba (as abcacadac)
step 8. acbababac: always: swap D(1) u D(2) -> E adcdc: bdbababad / step 3: bdabababc (as abcacacad)
part 2. 11 12, colours 10 = b, 13 = d, 14 = c, ring 3 4 5 6 13 10 shows abacdb: P1
   abacadcac as adabacbab
step 9. abcbcacab: if 3 !~ 5: swap D(3) -> E cadbd: abdbcacab, abdbcadab; otherwise: swap D(4) -> step 8: abcacacab
step 10. acdcdadad: if 2 !~ 9: swap D(2) -> step 9: adcdcacad (as abcbcacab) / part 1: adcdcadad (as abcbcabab);
      otherwise: swap D(1) -> E abcbc: bcdcdadad
step 11. abcacbcac: if 3 !~ 7: swap D(3) -> E cbadb: abdacbcac, abdacbcad, abdadbcac, abdadbcad;
      otherwise: swap D(1) u D(8) -> step 10: bacacbcbc (as abcbcacac)
step 12. acbabdbab: always: swap D(2) u D(3) -> part 2: adabacbab (as abacadcac) / step 11: bdabadaba (as abcacbcac)
step 13. acdadadad: if 1 ~ 6: swap D(2) u D(5) -> step 5: adcacadad (as abcacabab);
      if 1 !~ 4: swap D(1) u D(2) u D(5) u D(7) -> E abdbd: bdcacacac / E adbdc: bdcacacbd;
      otherwise: swap D(2) u D(5) u D(6) u D(9) -> E bdacd: adcacbdbc / step 12: adcacbcac (as abcacdcac)
part 3. 11 12, colours 10 = b, 13 = d, 14 = a, ring 3 4 5 6 13 10 shows abacdb: P1
   abcdcacab as cdabacacd, abcdcacad as cdabacacb
step 14. acbcbabad: if 1 !~ 3: swap D(1) -> E adcdc: bcbcababd, bcbcbabad;
      otherwise: swap D(2) -> part 3: adbcbabad (as abcdcacab)
step 15. acbdbabab: always: swap D(2) u D(3) -> E bdcdc: adacbabab / step 10: bdadababa (as abcbcacac)
count 9 pairs, 1 colourings, 1 (no word is missing), 53 lines, 0 by symmetry, 3 lines of lemmas: 67; word by word: 78; lemmas: P1
```
<!-- END FILE 26 -->

### The lemmas on parts that the four proofs use

<!-- BEGIN LEMMAS -->
```
Library of 134 and 21 (`parts.txt`):
shape S1, ring 6, A: 1 2 3 B 6; B: A 3 4 5 6
P1. abacdb split ad | bc, k = 3, window: 3 -> abdcdb -> E ca; 4 -> ababdb -> E dc; 5 -> abacab -> E cd
shape S2, ring 8, A: 1 2 3 4 B 8; B: A 4 5 6 7 8
P2. ababacdb split ad | bc, k = 4, tail family: 6 -> abababdb -> E dc; 2 4 5 6 8 -> acacdbdc -> E ba;
      2 3 4 5 6 8 -> acdcdbdc -> E ba; 7 -> ababacab -> E cd
P3. ababcadb split ab | cd, k = 2, window: 5 -> ababdadb -> E dc; 6 -> ababcbdb -> E ca
shape S4, ring 7, A: 1 2 3 B 7; B: A 3 4 C 7; C: B 4 5 6 7
P5. ababcbc part B C, colours A = d, ring A 3 4 5 6 7 shows dabcbc: P1 (as cbcdab, read 4 5 6 1 2 3):
P6. abacadb split ab | cd, k = 2, window: 4 -> abadadb -> P5 (as dadabab, read 6 5 4 3 2 1 7); 5 -> abacbdb -> E cda
shape S9, ring 8, A: 1 2 3 B C D 8; B: A 3 4 5 C; C: A B 5 6 D; D: A C 6 7 8
P20. ababcbdb part B C D, colours A = d, ring 3 4 5 6 7 8 A shows abcbdbd: P6 (as bdbcbad, read 6 5 4 3 2 1 7):
P21. abacbcdb split ad | bc, k = 3, window: 3 -> abdcbcdb -> E cada; 4 5 6 -> ababcbdb -> P20; 7 -> abacbcab -> E cdad
P22. abacbdcb split ab | cd, k = 2, window: 4 -> abadbdcb -> P21 (as abacbcdb); 5 -> abacadcb -> E cdba
Library of 326 and 26 (`steps/parts.txt`):
shape S1, ring 6, A: 1 2 3 B 6; B: A 3 4 5 6
P1. acadbc: if 4 !~ 6: swap D(4) -> E bd: acacbc, adacbc; otherwise: swap D(5) -> E db: acadac
shape S2, ring 7, A: 1 2 3 B 7; B: A 3 4 C 7; C: B 4 5 6 7
P2. bcbcdcd  part B C, colours A = a, ring A 3 4 5 6 7 shows abcdcd: P1 (as dcdabc, read 4 5 6 1 2 3)
P3. abacadb: always: swap D(4) u D(5) -> E dca: abadbcb / P2: babdbda (as dbdbaba, read 6 5 4 3 2 1 7)
```
<!-- END LEMMAS -->

## 9. Searches, programs, and what no program checks

**How the derivations were found** (reports of searches by programs that are not in the repository; no other program has checked these
numbers, and they prove nothing). For ring size 11 all safe non-crossing merges with at most four added edges were formed, 6,271,176 pairs
in all. Kept were those that allow no word of M, with at most 22 pairs in the paths, at most 60 allowed words that do not extend, and with
cells at most 40 left over (for some, 54 among them, these limits were not used). Each allowed word could be settled by a colouring of K,
cells, a part or an entry of a list. The search took about 60 seconds for each configuration and about 100 with larger parts for 20 of them.
What helped was to choose all of this together: 134 went from 64 to 47 by List, 82 from 65 to 39, 202 from 75 to 53, by the search's own
estimate. More time for the older means did not help. For ring sizes 9 and 10 case steps, parts, places and Rule R were chosen together by
random changes. All numbers are the best found, not shortest ones.

*Tried without gain.* Case steps for 21 (by List not shorter than windows and families; only this one was compared). New vertices in the
disc for 26 and the nine configurations with case steps: the estimates were always worse, but these searches were shorter, so this shows
little. A new argument for 26 from Theorem U of L013: 26 is no fan, as one vertex of the path is a six. For 54 and 404, reducers that avoid
M have derivations, but the shortest found have 571 and 1044 things to check by List.

**Programs.** Python 3 and `numpy`.

- `python -m src.check_ring11` (under a minute): every line of every file in `results/case_steps_11/`, both counts of every derivation
  there, that no lemma is without use, and no cell in a derivation (the catalogue has 178 lines that are never used, section 6); every row
  of the csv, but for the 57 rows without a file not "left over", List and Word by word (section 4); that no settled word lies in M; the
  numbers of section 7; and that all that stands between the marks BEGIN and END in this text is as computed, except the column "Earlier
  drafts", which is only compared with a list typed by hand in the program. It tests the sentences on V4 and V5 and the rules for the words
  left over in 21, 134 and 26 in the form of formulas in `src/ring11_limits.py`, and looks for the exact wording of these sentences in this
  text. **That wording and formula say the same is seen by reading only.** The counts in the headings of section 8 are compared too. With
  the word `parts` (about two minutes) it takes all proper parts of 116; without it only those with a ring of at most 9 positions, with the
  same result.
- `python -m src.test_ring11`: the same results in second ways, and changes of files, csv and this text that must be refused, each for an
  expected reason.
- The modules: `src/ring11_sides.py` (tables of sides, catalogue), `src/ring11_places.py` (case steps, places, Rule R),
  `src/ring11_limits.py` (sections 6 to 8, the sentences), `src/ring11_draft.py` (this text). From earlier drafts come
  `src/check_added_edges.py` (paths, (a), (b), words, lists), `src/check_case_steps.py` (patterns) and `src/case_steps_claims.py` (M,
  merges). `src/check_added_edges.py` got two optional arguments for this; what it does for L012 is unchanged.

**By hand only:** the Lemma on sides, Rule R, turning a place, Lemma 2 (its number 81 is confirmed by program), and what is taken from L004,
L007, L008, L010, L012, L015 and RSST.

**What no program in the repository checks:**

- the derivations with more than 100 by List: the csv has only copied counts for them, and "left over" too, and a false number there is
  accepted;
- the column "Earlier drafts", the numbers of the derivations without Rule R and of those dropped in section 5, and all numbers of searches;
- the prose, also where it repeats a number, except between the marks, the five sentences and the headings named above. So a false number in
  the bullets at the head is accepted. In particular nothing checks the arguments in words of section 8 line by line, only what they say in
  the end;
- that a derivation is shortest. Nothing says so.

## 10. Record

**Failures and errors on the way.**

1. A search program took every colouring of K to fit every word, and reported 40 for 72 and 43 for 134. Another counted parts with the same
   colours but different lemmas once. These numbers are void.
2. An early text said that nothing was found for 54 because every set of words left over contained a word without a derivation. **That was
   false**; a reader found it. All its sets have more than 60 words that do not extend, and the programs dropped them without a message.
3. A first program with Rule R reported 48 and 37 for 26 by List. Both are void: Rules P and R together went in a circle, from the ring of K
   to a place and back. The checkers accept references to earlier lines only. (L008, section 10, records the same mistake.)
4. A search took a word and its mirror image as one and reported 55 for 326; written out it had 72 by the rule of L012.
5. A checker accepted a symmetry of the shape inside a place. No derivation had used it; it is refused now.
6. While this file was made: the new checker at first refused 28, because one line form ("P15 on 1 2 …") had been left out. The program for
   116 with all parts at first said that every word has a derivation. It had taken the numbers of vertices of K for positions on rings of
   more than 11 positions; the run with small parts, which gave 5978 words, showed the error. Now both runs give the same words.
7. Two derivations for 13 that a search estimated at 79 by List could not be written in the form of L012, since the paths need that two
   vertices of one block differ. They are not claimed. (The format of this draft allows such a row, see section 3; the two were not tried
   again in it.)

**Corrections of the first readers that were taken in**, each after a test by program, by hand or against the source named: that V2 has a
six, and the degrees of V4 and V5; which counts "within 60" belongs to, for 325 and 326; that "36" is a configuration; Lemma 2 with its
proof by hand; the statement on 116 for every reducer and all parts (repeated by a program written for this file); the name "Lemma on
sides"; that some lines of the catalogue are never used; the remark on L011 and 202; terms without a definition; the rules in words for 21
and 134; the reason in the proof of Rule R; the sentence on symmetries inside a place; the sentence on the order of the lines; the
comparison of the two texts for 325, 326 and 567.

**Not taken in:** a mended argument in words for the second derivation of 26 (68 / 95), and a sentence on the changes that a program outside
the repository had accepted, because neither thing is in this text. The mended argument was not tested here. No correction was found to be
wrong.

**What was wrong in the first version of this file.** A third reader, the first of this file, found the following. Each point was tested again
before the change, those marked (d) by a damaged copy that the programs accepted.

1. **False:** the table at the head said "ring size 10 | 6 | none" under the headings "At most 60 by List" and "At most 60 by Word by word".
   The row counted only the derivations of section 5. With the tables of L012 to L015, and with 45 and 46 in section 6 here, 14
   configurations of ring size 10 are within 60 by List, and 19 (52), 48 (58) and 77 (53) are by Word by word. `notes/cloud-briefs.md` had
   the same mistake. Now the row names what it counts, and a second row, also computed, has all.
2. **Two meanings in one column:** "left over" was said to be as in L012, that is, the allowed words that do not extend. In files with cells
   it is what the cells leave. So 349 and 350 had 81 / 0 although 12 allowed words do not extend, and 72 had 81 / 4 with 9 such words. The
   same holds for 39, 40, 42, 58, 122, 124, 330, 335, 402, 427, 569 and 622, and for the table of section 6. Now both numbers are given, and
   the csv has the new column "not_extending", which is computed for all rows.
3. **Too strong (d):** section 9 said that the program checks every line of the csv and both counts. For the 57 rows without a file it does
   not: 0 left over for 39, and 9999 by Word by word for 54, were accepted. It also said that no cell is without use, which is false for the
   catalogue.
4. **Too strong (d):** section 9 said that the sentences on V4 and V5 and the rules for the words left over are checked. The program tested
   only formulas of its own; altered sentences here were accepted, and so was an altered count in a heading of section 8. Now altered
   wording and altered headings are refused. That a formula says the same as its sentence is still seen by reading only.
5. **Incomplete:** the pointer in L014 left out 329 (there 137 / 164, here 59 / 100) and 567 (there 86 / 114, here 59 / 93).
6. **Unclear:** "the last colourings of 134" at the head; "z is the fourth colour", where β can be p or s; three things in the files that
   section 3 did not explain ("Pn on …", "colourings", the third count); the column "Never used", which overlaps the three before it.
7. **Not said:** that the Remark behind section 7 does not name Rule R; that the format of this draft allows the row that was missing for 13
   (item 7 above); that the derivations without Rule R were accepted by a program outside the repository, not by the one here; and in
   section 9 the limit of 40 words left over after the cells.
