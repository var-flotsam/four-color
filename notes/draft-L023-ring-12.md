# L023 — Configurations of ring size 12: derivations with at most 60 things to check by List

**Status:** draft (tables and a few hand proofs; the finite steps are checked by computer, see section 8; not adopted; not formalized).
Nothing here is counted as coverage: that is decided in `lemmas/`. "Not found" never means "does not exist".

*Reading.* An earlier form of this text, with the same derivations, was read by one reader besides the writer. That reader followed every
line and count of the 12 derivations and of the 7 candidates with a program written separately, repeated the enumeration behind section 4
and the numbers of section 7 with another, and read the Lemma of section 7 line by line. No derivation and no count was refuted; seven
faults in the text around them were found and mended (section 10). A second reader read this file, but for the corrections listed last
in section 10: all 19 derivations with another separate program, the tables and most numbers of the text with it, the Lemma of section 7
line by line, and **the derivations of 109 and 236 by pencil from beginning to end** (Lemma 6 of L021 was used, not proved again). No
derivation and no count was refuted, and nothing in the ranking. **Read by nobody but the writer:** those last corrections. **Nobody has
gone through the other ten derivations by pencil.**

**What it rests on.** The derivations rest on the draft [L021](draft-L021-one-foundation.md) and its continuation
[L021b](draft-L021b-foundation-for-lists.md), which prove all rules used here, and through them on one statement of Robertson, Sanders,
Seymour and Thomas (RSST), *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997), their (2.1). L004, L007, L008 and (3.3) are not
needed for them. Of the drafts [L012](draft-L012-added-edges.md), [L015](draft-L015-ring-10.md) and
[L018](draft-L018-ring-11-and-shorter.md) only the terms, the form of the files and the ways to count are used, and of
[L010](draft-L010-merge-and-walk.md) the terms. Section 3 has the details. Sections 4 and 7 keep other bases: "safe" there means the tests
C1, C3 and C4 of the adopted L004, and what cannot work rests on the Remark in section 8 of L015. The paper of RSST was not opened.

*Words.* As in L018: reducer, allowed, settled, left over, derivation, helper, M, candidate. K has its ring 1, …, 12. Numbers of
configurations are those of `data/rsst/unavoidable.conf`. Two numbers a / b are always the columns **List** and **Word by word** of L012,
in this order. The limit set for this work is 60 by List.

**Result.** RSST's list has 175 configurations of ring size 12. **12 of them** have a derivation here with at most 60 by List. By Word by
word none is within 60, and none can be with one merge and added edges (section 7).

<!-- BEGIN HEAD -->
| Configuration | Vertices | Merge; added edges | Words / not extending / left over | List | Word by word | Case steps | Table of sides | Long list | Earlier drafts |
|---|---|---|---|---|---|---|---|---|---|
| 92 | 10 | {1, 5, 7, 9, 11}; 2–4 | 162 / 4 / 4 | **51** | 184 |  |  | 209 | L010 Theorem C, L014 Theorem T, L022 Theorem 3 (words) |
| 93 | 10 | {1, 5, 7, 9, 11}; 2–4 | 162 / 4 / 4 | **50** | 184 |  |  | 227 | L010 Theorem C, L014 Theorem T, L022 Theorem 2 (words) |
| 99 | 8 | {1, 3, 5, 7, 9, 11}; none | 122 / 0 / 0 | **24** | 138 |  |  | 137 | adopted (L006) |
| 100 | 8 | {1, 3, 5, 7, 9, 11}; none | 122 / 1 / 1 | **33** | 142 |  |  | 97 | L009 (words) |
| 109 | 9 | {2, 4, 6, 8, 10}; 10–12 | 162 / 7 / 7 | **44** | 190 |  |  | 213 | parts only: L010, L011 |
| 177 | 10 | {1, 5, 7, 9, 11}; 2–4 | 162 / 47 / 11 | **57** | 193 | 1 | yes | 284 |  |
| 236 | 10 | {1, 5, 7, 9, 11}; 2–4 | 162 / 17 / 17 | **58** | 202 | 4 |  | 197 | L012 64 / 208 (candidate); parts only: L010, L011 |
| 383 | 9 | {2, 4, 6, 8, 10}; 1–11 | 162 / 11 / 11 | **38** | 181 |  |  | 196 | L012 38 / 181; L010 Theorem D (words and a list, 59) |
| 390 | 11 | {1, 5, 7, 9, 11}; 2–4 | 162 / 17 / 10 | **52** | 193 |  | yes | 209 | L012 78 / 215 (candidate); parts only: L010, L011 |
| 391 | 11 | {1, 3, 5, 7}, {8, 12}; 8–10 | 162 / 11 / 11 | **60** | 200 |  |  | 302 |  |
| 392 | 11 | {1, 3, 5, 7}; 8–10, 8–12, 10–12 | 216 / 16 / 0 | **48** | 238 |  | yes | 268 | later L024 Theorem 5 (words) |
| 393 | 11 | {1, 7, 9, 11}, {2, 6}; 2–4 | 162 / 11 / 11 | **60** | 200 |  |  | 210 |  |
<!-- END HEAD -->

"Not extending" are the allowed words that no colouring of K continues; "left over" is what the list has to settle, which is less where a
table of sides settles some of them. "Long list" is the smallest number of lines among the lists of L007 and L008, counted by other rules.
"Earlier drafts" is typed by hand; a program checks only that no draft named in `results/overview.csv` is missing there.

- 99 is adopted; 92, 93 and 100 have proofs in words in earlier drafts, and 383 has one in words and a list. For **109, 177, 236, 390,
  391, 392 and 393** this is, as far as the drafts L007 to L022 were searched for these numbers, the first derivation within 60 by List.
  236 and 390 were candidates in L012.
- *Parts of arguments in earlier drafts; none is written out there as a proof.* **236, 390:** for merges without added edges (236: {1, 7,
  9, 11}, {2, 4, 6}; 390: {1, 5, 7, 9, 11}, {2, 4}) L010, section 8, reports that each constant colouring that does not extend falls to a
  single Kempe step, and an argument in words for 236 that was sketched and not finished. L011, section 5, reports arguments by fronts for
  390 with 31 cases and for 236, there with the merge {1, 5, 7, 9, 11} used here, with 19 cases, too many to be read as words. **109:**
  L011, section 5, for another merge: all but one colouring by 7 cases, the last one by three steps. L010, section 8, also reports lists
  for 236 (88 lines) and 109 (140 lines) that a search found; they were not kept, and no checker has read them. **All numbers of cases and
  lines in this item come from searches outside the repository** and are only copied from L010 and L011. L022 (end of section 10) only
  names 177, 391, 392 and 393 among the cases left for later. *Added:* the later draft [L024](draft-L024-hub-takes-the-label.md) has a
  proof in words for the family of 392, for every size, and names tables for those of 177, 391 and 393.
- **Reported outside before:** 99, 100 and 383, see "Credit" at the end of section 9.
- **391 and 393 are exactly at 60**, and 92 / 93 and 391 / 393 are pairs of much alike configurations. A reader who counts by other rules
  may get more. Without case steps in the list, which count one for each result (section 2), 177 and 236 were above 60 (section 9). 177,
  390 and 392 need the rule of L015 that a cell counts one by List.
- For 383 nothing shorter than the list of L012 was found; this one has the same two counts.
- 7 more have complete derivations that are too long, **candidates** (section 5).
- For 13 configurations no merge with added edges, safe or not, can lead to a proof by the rules used here (section 7).
- *Added:* a second search, with places and Rule R of L018, is in **section 11**. It brought 236 to 56 / 201 and, of ring sizes 10 and 11,
  326 to 51 / 106, 368 to 53 / 148 and 567 to 57 / 93. It found nothing new within 60. Sections 1 to 10 are about the first search.

## 1. The method

For each configuration a reducer is given: a merge with added edges that satisfies the conditions of Lemma 8 (or 7) of L021b. If K appears
in a minimal counterexample, some allowed word is in S. The derivation shows for every allowed word that it is not in S, by these rules: a
word that extends is not in S; windows, fans, tail families and case steps (the Kempe rule); Rule P for a part; tables of sides;
symmetries. They are the rules of L018, section 1, and Lemmas 10 and 11 of L021b. Places and Rule R are not used. Every line refers only
to lines before it in its file, or to the library `parts.txt` of its folder, which is to be read first.

There is no new rule. New against L012 is that lists, tables of sides and case steps stand in one derivation, and that all of it was
chosen together with the reducer.

## 2. How to read the files

The derivations are in `results/case_steps_12/`, one file `configuration-NNN.txt` each, with their library
`results/case_steps_12/parts.txt`; the candidates and their own library are in `results/case_steps_12/near/`. The name P5 means the lemma
P5 of the library in the same folder. The form is that of L018, section 3, with one thing more, a **case step as an entry of a list**:

```text
12. abcdacababac  split ab | cd, cases
     if 3 ~ 6: swap D(5)
        E bdcadadcbd: abcdbcababac
     otherwise: swap D(3)
        E cbdbdacccd: abdcacababad
        entry 2: abdcacababac (as abcdadababad)
```

D(p) is the block of the pattern that contains the position p; "3 ~ 6" says that 3 and 6 are in one block, "3 !~ 6" that they are not. A
pattern goes to the first case that holds for it, and in the blocks named the two colours of each pair are exchanged. The lines below a
case are **all** words that come out for the patterns of this case. "E g: v, w" says that the colours g of the vertices of K, in the order
of their numbers, fit v and w; "entry n: v (as u, read i₁ i₂ …)" that v is the word of the earlier entry n, after renaming and, if "read"
stands there, after a symmetry of K. The split can be any of the three; in the files of L018 it is always ab | cd. Lemma 11 (a) of L021b
is stated for every split.

**Counting.** As in L018, section 3: a swap of a window, fan or tail family counts one; a case step counts one for each word that comes
out, up to the names of the colours (a word that comes out in two cases counts once); a part with its colours counts one by List, and by
Word by word one for each word that it settles; a cell counts one by List (L015, section 2). The third number in a file with a table of
sides is explained in L018, section 3, and used nowhere.

<!-- BEGIN LIBRARIES -->
Libraries: `results/case_steps_12/parts.txt` 13 shapes, 27 lemmas, 74 lines; `results/case_steps_12/near/parts.txt` 11 shapes, 24 lemmas, 58 lines.
<!-- END LIBRARIES -->

## 3. What the lists rest on

Lemma 12 of L021b says when a file with these lines is a proof: the reducer satisfies the conditions of Lemma 7 or of Lemma 8, and every
line is an instance of Lemma 10 or 11. For the 12 lists the conditions of **both** lemmas hold, so the shorter proof, that of Lemma 8, is
enough. Its sets J (vertices of K, one set for each block and for each unmerged end that needs one):

<!-- BEGIN SETS -->
| Configuration | Merge; added edges | Lists (draft, List) | Sets J of Lemma 8 |
|---|---|---|---|
| 92 | {1, 5, 7, 9, 11}; 2–4 | L023 51 | {1, 5, 7, 9, 11}: 13, 16, 17, 21; 2: 19 |
| 93 | {1, 5, 7, 9, 11}; 2–4 | L023 50 | {1, 5, 7, 9, 11}: 13, 17, 18, 22; 2: 19 |
| 99 | {1, 3, 5, 7, 9, 11}; none | L023 24 | {1, 3, 5, 7, 9, 11}: 13, 15, 17, 19 |
| 100 | {1, 3, 5, 7, 9, 11}; none | L023 33 | {1, 3, 5, 7, 9, 11}: 13, 16, 18, 20 |
| 109 | {2, 4, 6, 8, 10}; 10–12 | L023 44 | {2, 4, 6, 8, 10}: 13, 14, 16, 18, 21 |
| 177 | {1, 5, 7, 9, 11}; 2–4 | L023 57 | {1, 5, 7, 9, 11}: 13, 15, 16, 18; 2: 19, 22 |
| 236 | {1, 5, 7, 9, 11}; 2–4 | L023 58 | {1, 5, 7, 9, 11}: 14, 17, 18, 22; 2: 16, 19 |
| 383 | {2, 4, 6, 8, 10}; 1–11 | L023 38 | {2, 4, 6, 8, 10}: 13, 15, 17, 19; 1: 20, 21 |
| 390 | {1, 5, 7, 9, 11}; 2–4 | L023 52 | {1, 5, 7, 9, 11}: 13, 16, 18, 23; 2: 20 |
| 391 | {1, 3, 5, 7}, {8, 12}; 8–10 | L023 60 | {1, 3, 5, 7}: 13, 15, 21; {8, 12}: 17, 22, 23 |
| 392 | {1, 3, 5, 7}; 8–10, 8–12, 10–12 | L023 48 | {1, 3, 5, 7}: 13, 15, 21; 8: 17, 22; 12: 19, 23 |
| 393 | {1, 7, 9, 11}, {2, 6}; 2–4 | L023 60 | {1, 7, 9, 11}: 13, 18, 23; {2, 6}: 16, 20, 21 |
<!-- END SETS -->

`src/check_foundation_lists.py` (part `lists`, second group) finds the smallest such sets, tests the conditions, and follows every line as
an instance of those lemmas, for all 19 files with 302 rows of paths, the candidates included. The 12 files with at most 60 by List have
181 rows, 9 tests for two unmerged ends, 1918 allowed words, 27 different parts and 5 case steps. The same program follows Lemmas 7, 8 and
9 on 144 random triangulations in which the 12 configurations appear, 70 of them with ring vertices that share an image; these are tests,
not proofs.

## 4. The ranking of all 175

For every configuration a search went through the safe, proper, non-crossing merges with at most four added edges, and kept those that
allow no word of M and need at most 22 pairs. It counted 48,162,486 pairs of a merge and added edges in all. This is not the number of all
such pairs: where the pairs that are needed in any case were already more than 22, a merge or a further edge was dropped before the count;
for two blocks only one of the possible edges between them was taken, and edges that change nothing (between blocks that have neighbours)
were left out. The list gives the smallest number of **allowed words that do not extend** among them. A star: M is not empty.

<!-- BEGIN RANKING -->
**0:** 99; **1:** 100; **4:** 92, 93; **5:** 67, 98; **6:** 236, 383; **7:** 109, 387, 389, 392; **8:** 591, 624, 633;  
**9:** 491; **10:** 362*, 367; **11:** 76, 177, 391, 393; **12:** 22, 81; **13:** 388, 484; **14:** 97, 150, 366*, 390, 577;  
**15:** 63*, 375, 376, 580; **16:** 451, 600; **18:** 423; **19:** 80*, 370, 421; **20:** 153*, 357*, 364, 623*;  
**21:** 358*, 365*; **22:** 418, 575*, 576*, 578, 582*, 598; **23:** 131*, 508*; **24:** 85, 86, 155, 348, 574;  
**26:** 173, 174, 360, 361, 369*, 412*, 433*; **27:** 73*, 74*, 79, 84, 175, 176; **28:** 599*; **29:** 523; **30:** 20*, 422;  
**31:** 359*; **32:** 154, 158; **34:** 94, 406, 429, 462*, 485, 606, 610; **37:** 409; **38:** 127*, 351, 352, 407, 408, 482;  
**39:** 68, 353*, 415*; **40:** 416, 420, 561; **41:** 371*, 372*, 443*; **42:** 66*, 69, 133, 151, 244, 343*; **43:** 611;  
**44:** 147, 243, 430*, 442*, 453, 581; **45:** 156, 157, 247, 248, 560, 592*; **46:** 414, 417; **47:** 556;  
**48:** 345*, 346*, 573; **51:** 129*; **52:** 62*, 89*; **54:** 65, 149*; **66:** 90*; **68:** 251*; **70:** 128*, 465*;  
**74:** 64*; **76:** 179*, 413*, 426*; **77:** 159*; **78:** 140*; **79:** 410*, 463*; **80:** 250*; **81:** 452*; **82:** 148*;  
**84:** 528*; **86:** 347*; **96:** 258*; **99:** 434*; **103:** 557*; **110:** 132*; **120:** 143*, 419*; **122:** 245*, 431*;  
**130:** 75*; **132:** 138*, 144*; **142:** 432*  

**None within the limits:** 137, 139, 141, 142, 145, 146, 246, 354, 356, 411, 428, 435, 579
(all with a star; 82 stars in all).
<!-- END RANKING -->

The reducers behind these numbers are in `results/case_steps_12.csv` (rows "fewest"). For each of them the program of section 8 tests that
it is drawable and safe, that (a) and (b) hold, that it allows no word of M, and the numbers of allowed words and of those that do not
extend. It also writes rows of paths for it, checks these, and shows that no smaller number of rows will do: this number is the column
"pairs". (The search had taken other rows; for 27 configurations it had one or two pairs more.) **That no better reducer exists within the
limits is a result of enumerations only**, of two: the search, and a program that the reader wrote separately, with its own test of
safety, its own M and all choices of added edges. All 162 numbers, the 13 without a reducer and all stars agree. Neither program is in the
repository.

**The limit of 22 pairs matters.** The search was repeated without it (48,219,100 pairs of a merge and added edges). For 164
configurations nothing changes. For 11 there are reducers with fewer words, and all of these need at least 24 pairs:

<!-- BEGIN MORE PAIRS -->
| Configuration | Merge; added edges | Pairs | Not extending | In the ranking |
|---|---|---|---|---|
| 94 | {1, 5, 7}, {8, 12}, {9, 11}; 2–4 | 24 | 17 | 34 |
| 482 | {1, 11}, {2, 10}, {3, 5, 7, 9}; none | 24 | 26 | 38 |
| 485 | {1, 7, 9, 11}, {2, 6}, {3, 5}; none | 24 | 26 | 34 |
| 151 | {1, 7}, {2, 6}, {3, 5}, {10, 12}; 7–9 | 25 | 31 | 42 |
| 89 | {1, 11}, {2, 6}, {3, 5}, {7, 9}; 1–9 | 24 | 38 | 52 |
| 420 | {1, 9}, {3, 5}, {6, 8}, {10, 12}; 2–8 | 26 | 38 | 40 |
| 247 | {1, 9, 11}, {2, 6, 8}, {3, 5}; none | 24 | 42 | 45 |
| 248 | {1, 11}, {2, 8, 10}, {3, 5, 7}; none | 24 | 44 | 45 |
| 90 | {1, 11}, {2, 6}, {3, 5}, {7, 9}; 1–9 | 24 | 50 | 66 |
| 64 | {1, 7}, {3, 5}, {8, 12}, {9, 11}; 1–5 | 24 | 64 | 74 |
| 431 | {1, 6}, {3, 5}, {7, 12}, {8, 10}; none | 24 | 118 | 122 |
<!-- END MORE PAIRS -->

No derivation was searched for with these, so nothing is known about the totals they lead to.

The number of the ranking alone predicts little: 67 and 387 stand high with 5 and 7 words, and the best totals found are 205 and 158,
while 236 is within the limit with a reducer that leaves 17 words. What the words left over need decides. Among those tried,
configurations with few vertices were worse: of the ones with eight vertices only 99, 100 and 98 came below 100.

## 5. All configurations tried, and the candidates

58 of the 162 configurations with a reducer were given a joint search, first the ones with the best estimate and those with many vertices.
"Smallest total of a search" is a number of the search program, **which nothing else has checked** where no file is named; the search
counts words up to symmetry, so a file can differ from it by a little in both directions. Where there is a file, both its counts are
checked. The merge, the added edges and the numbers are in the csv too (rows "tried").

<!-- BEGIN TRIED -->
| Configuration | Vertices | Best merge; added edges | Smallest total of a search (unchecked) | File: List / Word by word | Long list | Earlier drafts, if there is no file |
|---|---|---|---|---|---|---|
| 99 | 8 | {1, 3, 5, 7, 9, 11}; none | 24 | 24 / 138 | 137 |  |
| 100 | 8 | {1, 3, 5, 7, 9, 11}; none | 33 | 33 / 142 | 97 |  |
| 383 | 9 | {2, 4, 6, 8, 10}; 1–11 | 38 | 38 / 181 | 196 |  |
| 109 | 9 | {2, 4, 6, 8, 10}; 10–12 | 44 | 44 / 190 | 213 |  |
| 392 | 11 | {1, 3, 5, 7}; 8–10, 8–12, 10–12 | 48 | 48 / 238 | 268 |  |
| 93 | 10 | {1, 5, 7, 9, 11}; 2–4 | 50 | 50 / 184 | 227 |  |
| 92 | 10 | {1, 5, 7, 9, 11}; 2–4 | 51 | 51 / 184 | 209 |  |
| 390 | 11 | {1, 5, 7, 9, 11}; 2–4 | 52 | 52 / 193 | 209 |  |
| 177 | 10 | {1, 5, 7, 9, 11}; 2–4 | 56 | 57 / 193 | 284 |  |
| 236 | 10 | {1, 5, 7, 9, 11}; 2–4 | 58 | 58 / 202 | 197 |  |
| 391 | 11 | {1, 3, 5, 7}, {8, 12}; 8–10 | 61 | 60 / 200 | 302 |  |
| 393 | 11 | {1, 7, 9, 11}, {2, 6}; 2–4 | 61 | 60 / 200 | 210 |  |
| 491 | 10 | {1, 11}, {3, 5, 7}; 1–8, 2–8, 8–10 | 65 | 65 / 268 | 388 |  |
| 98 | 8 | {1, 9, 11}, {2, 4, 6, 8}; none | 72 | 72 / 178 | 212 |  |
| 69 | 9 | {1, 5, 7, 11}; 1–3, 7–9 | 86 | 86 / 273 | 303 |  |
| 508 | 9 | {1, 3, 9, 11}; 3–5, 3–6, 3–7 | 96 | 96 / 295 | 559 |  |
| 176 | 10 | {1, 6, 8, 11}, {3, 5}; none | 98 | 100 / 229 | 317 |  |
| 376 | 10 | {1, 3, 11}, {4, 6, 8}; 3–9 | 98 | 98 / 233 | 314 |  |
| 375 | 10 | {1, 3}, {4, 6, 8}, {10, 12}; 3–9 | 100 | 100 / 232 | 364 |  |
| 175 | 10 | {1, 11}, {6, 8, 10}; 2–5, 2–10, 3–5 | 101 |  | 351 |  |
| 94 | 10 | {1, 9, 11}, {2, 5, 7}; none | 105 |  | 283 | later L024 Theorem 10 (cases) |
| 389 | 9 | {1, 3, 9, 11}, {5, 7}; 4–8 | 108 |  | 404 |  |
| 388 | 9 | {1, 3, 5, 7, 11}; 7–9 | 111 |  | 303 |  |
| 409 | 10 | {1, 3, 7, 9}; 4–6, 9–11 | 118 |  | 373 | L022 Theorem 12 (cases) |
| 484 | 9 | {1, 3, 9, 11}, {4, 6}; 3–7 | 122 |  | 321 |  |
| 372 | 9 | {1, 7, 9, 11}, {3, 5}; 1–5 | 127 |  | 3942 |  |
| 97 | 8 | {2, 4, 6, 8, 10, 12}; none | 136 |  | 224 | parts only: L011 |
| 371 | 9 | {1, 7, 9, 11}, {3, 5}; 1–5 | 139 |  | 4032 |  |
| 591 | 9 | {1, 9, 11}, {3, 5}, {6, 8}; 2–8 | 143 |  | 391 |  |
| 174 | 10 | {1, 5, 7}, {9, 11}; 2–4, 8–12 | 146 |  | 338 | later L024 Theorem 7 (cases) |
| 173 | 10 | {1, 5, 7, 9}; 2–4, 10–12 | 148 |  | 532 | later L024 Theorem 6 (cases) |
| 387 | 9 | {3, 5, 7}, {8, 12}; 2–12, 8–10 | 158 |  | 381 |  |
| 485 | 9 | {1, 3, 5, 7, 9, 11}; none | 168 |  | 285 | later L024 Theorem 18 (cases) |
| 362 | 8 | {1, 9, 11}, {4, 6, 8}; 2–8 | 175 |  | 4168 |  |
| 523 | 9 | {1, 7, 9, 11}, {4, 6}; 1–3 | 184 |  | 318 |  |
| 633 | 9 | {1, 11}, {4, 6, 8, 10}; 2–10 | 187 |  | 285 | L017 and L020, Theorem V (cases) |
| 22 | 8 | {3, 5, 7}, {8, 10}; 1–7, 1–10, 10–12 | 188 |  | 479 |  |
| 348 | 9 | {2, 5}, {7, 9, 11}; 1–6, 1–11 | 196 |  | 370 |  |
| 67 | 9 | {2, 4}, {5, 7, 9}, {10, 12}; 1–9 | 205 |  | 536 |  |
| 610 | 9 | {3, 5}, {6, 8, 11}; 1–11, 2–11 | 212 |  | 421 |  |
| 561 | 9 | {3, 5}, {6, 8, 10, 12}; 2–12 | 220 |  | 481 |  |
| 574 | 10 | {1, 9}, {2, 4, 6, 8}; 9–11 | 246 |  | 472 |  |
| 606 | 9 | {1, 3, 7, 9, 11}; 4–6 | 257 |  | 511 |  |
| 443 | 10 | {1, 9}, {5, 7}; 1–3, 1–4, 1–7, 9–11 | 280 |  | 487 |  |
| 406 | 9 | {1, 5, 7}, {9, 11}; 2–4, 8–12 | 283 |  | 467 |  |
| 352 | 9 | {1, 3, 6, 8}, {10, 12}; none | 296 |  | 466 |  |
| 150 | 8 | {3, 5, 7, 9, 11}; 1–11 | 298 |  | 382 |  |
| 624 | 8 | {4, 6, 8, 10, 12}; 2–12 | 308 |  | 726 |  |
| 367 | 8 | {3, 5, 7, 9, 11}; 1–11 | 334 |  | 538 | later L024 Theorem 15 (cases) |
| 68 | 9 | {1, 9}, {4, 6}; 1–6, 2–6, 6–8, 9–11 | 408 |  | 704 |  |
| 442 | 10 | {3, 5, 10, 12}, {7, 9}; none | 430 |  | 545 |  |
| 482 | 9 | {1, 3, 5}, {7, 9, 11}; 6–12 | 439 |  | 354 | later L024 Theorem 19 (cases) |
| 131 | 9 | {1, 3, 5}, {10, 12}; 5–7, 5–8, 5–9 | 508 |  | 842 |  |
| 366 | 8 | {4, 6, 8, 12}; 2–12, 8–10 | 516 |  | 673 | L022 Theorem 14 (cases); later L024 Theorem 14 (cases) |
| 408 | 9 | {1, 3, 9}, {6, 8}; 3–5, 9–11 | 542 |  | 691 |  |
| 423 | 8 | {3, 5}, {6, 8, 10, 12}; 2–12 | 580 |  | 587 |  |
| 353 | 9 | {3, 5, 7, 10, 12}; none | 894 |  | 744 |  |
| 76 | 7 |  | nothing found |  | 542 |  |
<!-- END TRIED -->

- **Nothing found within the limits:** 76. Every reducer that was tried for it left a word that windows, fans, tail families and parts
  with at most six vertices did not settle. This says nothing about longer searches.
- *Earlier drafts.* L022 had tables for 491 (Theorem 20), 409 (Theorem 12) and 366 (Theorem 14); that for 491 has given way to a shorter
  one in the later draft L024, which also has tables for 94, 173, 174, 366, 367, 482 and 485. Besides, L017 and L020 have a proof by cases
  for 633 (Theorem V in both), each as a member of a family for every size; none has a count by List. For 98 and 97 L011, section 5,
  reports parts of an argument.
- The search was stopped early where the first total was far above 60. Only the ones near the limit got more time.

<!-- BEGIN NOT TRIED -->
**Not tried** (104): 20, 62, 63, 64, 65, 66, 73, 74, 75, 79, 80, 81, 84, 85, 86, 89, 90, 127, 128, 129, 132, 133, 138, 140, 143,
144, 147, 148, 149, 151, 153, 154, 155, 156, 157, 158, 159, 179, 243, 244, 245, 247, 248, 250, 251, 258, 343, 345, 346, 347, 351,
357, 358, 359, 360, 361, 364, 365, 369, 370, 407, 410, 412, 413, 414, 415, 416, 417, 418, 419, 420, 421, 422, 426, 429, 430, 431,
432, 433, 434, 451, 452, 453, 462, 463, 465, 528, 556, 557, 560, 573, 575, 576, 577, 578, 580, 581, 582, 592, 598, 599, 600, 611,
623
<!-- END NOT TRIED -->

Nothing is known here about these but the ranking.

**The candidates.** Complete derivations with more than 60 things to check, in `results/case_steps_12/near/`. They are no results.

<!-- BEGIN NEAR -->
| Configuration | Vertices | Merge; added edges | Words / not extending / left over | List | Word by word | Case steps | Table of sides | Long list | Earlier drafts |
|---|---|---|---|---|---|---|---|---|---|
| 491 | 10 | {1, 11}, {3, 5, 7}; 1–8, 2–8, 8–10 | 216 / 9 / 9 | 65 | 268 | 1 |  | 388 | L022 Theorem 20, later replaced by L024 Theorem 17 (cases) |
| 98 | 8 | {1, 9, 11}, {2, 4, 6, 8}; none | 122 / 20 / 20 | 72 | 178 | 5 |  | 212 | parts only: L011 |
| 69 | 9 | {1, 5, 7, 11}; 1–3, 7–9 | 216 / 42 / 10 | 86 | 273 | 5 | yes | 303 |  |
| 508 | 9 | {1, 3, 9, 11}; 3–5, 3–6, 3–7 | 216 / 23 / 23 | 96 | 295 | 8 |  | 559 |  |
| 376 | 10 | {1, 3, 11}, {4, 6, 8}; 3–9 | 162 / 30 / 30 | 98 | 233 | 7 |  | 314 |  |
| 176 | 10 | {1, 6, 8, 11}, {3, 5}; none | 162 / 74 / 29 | 100 | 229 | 3 | yes | 317 |  |
| 375 | 10 | {1, 3}, {4, 6, 8}, {10, 12}; 3–9 | 162 / 30 / 30 | 100 | 232 | 6 |  | 364 |  |
<!-- END NEAR -->

## 6. Two derivations in full

Several lines of a file stand in one here, as in L018: "case -> results", and " / " between results of one case. **99** is the shortest.
All its allowed words extend, so nothing is left over. **236** has four case steps.

### Configuration 99

<!-- BEGIN FILE 99 -->
```
configuration 99; ring 12; merge {1, 3, 5, 7, 9, 11}; added edges none
neighbours 13: 16 17 18 19 14 15; 14: 13 19 20 1 15; 15: 2 3 16 13 14 1; 16: 3 4 5 17 13 15; 17: 5 6 7 18 13 16;
   18: 7 8 9 19 13 17; 19: 9 10 11 20 14 13 18; 20: 11 12 1 14 19
paths [1, 3 merged (C4) | 1, 15, 3 | ring 2; 13] [1, 5 merged (C4) | 1, 15, 16, 5 | ring 3; 13]
   [1, 7 merged (C4) | 1, 14, 13, 17, 7 | 15, 16; 18, 19] [1, 9 merged (C4) | 1, 14, 19, 9 | 13; 20]
   [1, 11 merged (C4) | 1, 20, 11 | 13; ring 12] [3, 5 merged (C4) | 3, 16, 5 | ring 4; 13]
   [3, 7 merged (C4) | 3, 16, 17, 7 | ring 5; 13] [3, 9 merged (C4) | 3, 15, 13, 18, 9 | 16, 17; 14, 19]
   [3, 11 merged (C4) | 3, 15, 13, 19, 11 | 16, 17; 14, 20] [5, 7 merged (C4) | 5, 17, 7 | ring 6; 13]
   [5, 9 merged (C4) | 5, 17, 18, 9 | ring 7; 13] [5, 11 merged (C4) | 5, 16, 13, 19, 11 | 17, 18; 14, 15]
   [7, 9 merged (C4) | 7, 18, 9 | ring 8; 13] [7, 11 merged (C4) | 7, 18, 19, 11 | ring 9; 13]
   [9, 11 merged (C4) | 9, 19, 11 | ring 10; 13]
abcdcdcd  allows a abd ab abc ab abd ab abc ab abd ab abc: abababababab abababababac ababababadab ababababadac abababacabab
   abababacabac abababacadab abababacadac ababadababab ababadababac ababadabadab ababadabadac ababadacabab ababadacabac
   ababadacadab ababadacadac abacabababab abacabababac abacababadab abacababadac abacabacabab abacabacabac adabadabadac
   adabadababab adabadababac abacabacadab abacabacadac adacadacabab adabadacadab adabadacadac adabadacabab adabadacabac
   adacadababac adacadababab adabababadab adabababadac adababababab adababababac adababacadab adababacadac adababacabab
   adababacabac abacadababab abacadababac abacadabadab abacadabadac abacadacabab abacadacabac adacabacadab abacadacadab
   abacadacadac adacabacabab adacababadac adacababadab adacabababac adacabababab
abcbcbdc  allows ad abd ad acd ad abd ad acd ac abc ab abd: adadadadabab adadadacacad adadadacacab adadadacabab adadabadabab
   adadabadacad adadabadacab adadabacabab adadabacacad adadabacacab adacadadacad adacadadacab adacadadabab abacabacacab
   abacabadabab abacabadacab abadabacacab abadadadabab abadadadacab abadadadacad abadadacabab abadadacacab abadadacacad
   adacabadacad adacabadacab adacabadabab abacadacacab abacadacacad abacadadabab abacadadacab abacadadacad
abcbcdcd  allows a abd ad acd ad abd ab abc ab abd ab abc: adadadabadac adadadababab adadababadab adadababadac adadabababab
   adadabababac adadabacadab abadabababac abadadababab abadadababac abadadabadab abadadabadac abadadacadab
abcdbdcd  allows a abd ab abc ac acd ac abc ab abd ab abc: ababacababac ababacacabab ababacacadab ababacacadac abacacababac
   abacacabadab abacacabadac adacacacabab adacacababab adabacababab adabacacabab
abcdbcdc  allows ad abd ab abc ac acd ad abd ab abc ab abd: adabadadabab adacacadabab abacadababad adabacadabab
abcbdbdc  allows ad abd ad acd ac abc ac acd ac abc ab abd: adadacadabab adadacacacad adadacacabab abacacacacab abadacacacab
abcbdcdc  allows ad abd ad acd ac abc ab abd ab abc ab abd: adadacababab
abcdcbdc  allows ad abd ab abc ab abd ad acd ac abc ab abd: adababadabab
left over
count 15 pairs, 8 colourings, 1 (no word is missing), 0 lines: 24; word by word: 138
```
<!-- END FILE 99 -->

### Configuration 236

<!-- BEGIN FILE 236 -->
```
configuration 236; ring 12; merge {1, 5, 7, 9, 11}; added edges 2-4
neighbours 13: 17 18 14 15 16; 14: 1 15 13 18 21; 15: 16 13 14 1 19; 16: 4 5 17 13 15 19 3; 17: 5 6 7 20 18 13 16;
   18: 14 13 17 20 22 21; 19: 16 15 1 2 3; 20: 7 8 9 22 18 17; 21: 12 1 14 18 22 11; 22: 21 18 20 9 10 11
paths [1, 5 merged (C4) | 1, 15, 16, 5 | 19; 13] [1, 7 merged (C4) | 1, 14, 13, 17, 7 | 15, 16; 18, 20]
   [1, 9 merged (C4) | 1, 21, 22, 9 | 13; ring 11] [1, 11 merged (C4) | 1, 21, 11 | 13; ring 12]
   [5, 7 merged (C4) | 5, 17, 7 | ring 6; 13] [5, 9 merged (C4) | 5, 17, 20, 9 | ring 7; 13]
   [5, 11 merged (C4) | 5, 17, 18, 21, 11 | 20, 22; 13, 14] [7, 9 merged (C4) | 7, 20, 9 | ring 8; 13]
   [7, 11 merged (C4) | 7, 20, 22, 11 | ring 9; 13] [9, 11 merged (C4) | 9, 22, 11 | ring 10; 13]
   [2, 4 different (C3) | 2, 19, 16, 4 | ring 3; 13] [2, 5 different (C3) | 2, 19, 16, 5 | ring 3; 13]
   [2, 7 different (C3) | 2, 19, 16, 17, 7 | ring 3; 13] [2, 9 different (C3) | 2, 19, 16, 17, 20, 9 | ring 7 and 8; 13, 14]
   [2, 11 different (C3) | 2, 19, 15, 14, 21, 11 | 13, 16; ring 1 and 12]
condition (b) 2-4 and {1, 5, 7, 9, 11}: 2
abcdbdbccb  allows ad acd ac abc ac acd ad abd ad acd ad abd: adabadadadad adabadadadab adacadadadab adacadadacad adacadadacab
   adabadadacad adabadadacab adabadabadad acabacabacab acabacabacad adabadabacad acabacabadab acabacabadad adacadabadad
   acabacadacab acabacadacad adacadabacad adacadabacab acabacadadab acabacadadad adacacadadad adacacadadab adacacadacad
   adacacadacab adacacabadad adacacabadab adacacabacad adacacabacab adabacadadad adabacadadab adabacadacad adabacadacab
   adabacabadad acabadabacab acabadabacad adabacabacad acabadabadab acabadabadad acabadadacab acabadadacad acabadadadab
   acabadadadad adcbadadadad adcbadadadab adcbadadacad adcbadadacab adcbadabadad adcbadabadab adcbadabacad adcbadabacab
   adcbacadadad adcbacadadab adcbacadacad adcbacadacab adcbacabadad adcbacabadab adcbacabacad adcbacabacab
abcbcdaaac  allows d bcd cd acd ad abd bd bcd bd abd bd bcd: dcdadadcdbdc dcdadadcdbdb dcdadadbdbdc dcdadadbdbdb dcdadbdcdadc
   dcdadbdcdadb dcdadbdcdbdb dcdadbdbdadc dcdadbdbdadb dcdadbdbdbdc dbcadbdbdbdc dbcadbdbdadb dbcadbdbdadc dbcadbdcdbdb
   dbcadbdcdbdc dbcadbdcdadb dbcadbdcdadc dbcadadbdbdb dbcadadbdbdc dbcadadbdadb dbcadadbdadc dbcadadcdbdb dbcadadcdbdc
   dbcadadcdadb dbcadadcdadc
abcbcdaacb  allows d bcd cd acd ad abd bd bcd cd acd ad abd: dbdadbdbdada dbdcdbdbdada dbdcdbdcdcdb dbdcdbdcdcda dbdadbdcdada
   dbdadbdcdcdb dcdadadcdcda dbdadadbdada dbdadadbdcda dcdadadbdcda dbdadadcdada dbdadadcdcda dcdadbdcdcdb dcdadbdcdada
   dbdcdadcdcdb dbdcdadcdcda dcdadbdbdada dbcadbdbdada dbcadbdcdcdb dbcadbdcdcda dbcadbdcdada dbcadadbdcdb dbcadadbdcda
   dbcadadbdada dbcadadcdcdb dbcadadcdcda dbcadadcdada
abcbcdabac  allows d bcd cd acd ad abd ad acd ad abd bd bcd: dbdadadadbdb dbdadadadbdc dbdadadadadb dbdadadadadc dcdadadadbdc
   dcdadadadbdb dbdcdadadbdb dbcadbdadbdc dbcadbdadadb dbcadbdadadc dbcadadadbdb dbcadadadbdc dbcadadadadb dbcadadadadc
abcbcdaaab  allows d bcd cd acd ad abd bd bcd cd acd cd bcd: dbdcdbdcdcdc dbdcdadcdcdc dbcadbdbdcdc dbcadbdcdcdc dbcadadbdcdc
   dbcadadcdcdc
abcbcdabca  allows d bcd cd acd ad abd ad acd cd bcd bd abd: dbdadadadbda dbdadadadcda dbcadbdcdbda dbcadadcdbda dbcadadadbda
   dbcadadadcdb dbcadadadcda
abcdbcbddb  allows a acd ac abc ac acd ac abc ac acd ac abc: adacacacacac adcbadabacac adcbacacadac adcbacacadab adcbacacacac
   adcbacacacab adcbacabadac adcbacabacac
left over abcdabadadad abcdacababac abcdacabacac abcdacabadab abcdacabadac abcdacabadad abcdacacabab abcdacacacab abcdacacadab
   abcdacacadac abcdacacadad abcdacadadab abcdacadadac abcdacadadad abcdadababad abcdadadacac abcdadadadad
part 13 14 15 16 19, colours 17 = b, 18 = a, 20 = c, 21 = c, 22 = d, ring 5 4 3 2 1 21 18 17 shows abcdacab: P19
   1. abcdabadadad as adcbadababab
part 13 14 15 16 19, colours 17 = d, 18 = a, 20 = c, 21 = c, 22 = b, ring 5 4 3 2 1 21 18 17 shows abcdacad: P20
   2. abcdadababad as adcbabadadab
part 13 14 15 16 19, colours 17 = d, 18 = a, 20 = c, 21 = c, 22 = d, ring 5 4 3 2 1 21 18 17 shows abcdacad: P20
   3. abcdacabadab as adcbacadabad; 4. abcdacabadad as adcbacadabab; 5. abcdacadadab as adcbacababad;
   6. abcdacadadad as adcbacababab; 7. abcdadadadad as adcbabababab
part 13 14 15 16 19, colours 17 = b, 18 = a, 20 = d, 21 = c, 22 = b, ring 5 4 3 2 1 21 18 17 shows abcdacab: P19
   8. abcdacacabab as adcbacacadad; 9. abcdacacacab as adcbacacacad
part 13 14 15 16 19, colours 17 = d, 18 = a, 20 = b, 21 = c, 22 = d, ring 5 4 3 2 1 21 18 17 shows abcdacad: P20
   10. abcdacacadab as adcbacacabad; 11. abcdacacadad as adcbacacabab
12. abcdacababac split ab | cd, cases: if 3 ~ 6: swap D(5) -> E bdcadadcbd: abcdbcababac;
      otherwise: swap D(3) -> E cbdbdacccd: abdcacababad / entry 2: abdcacababac (as abcdadababad)
13. abcdacabacac split ab | cd, k = 4, tail family: 5 -> abcdbcabacac -> E bdcadadcbd; 6 10 12 -> abcdadabadad -> E dbcbcaddcb;
      6 10 -> abcdadabadac -> E dbcbcadddb; 6 -> abcdadabacac -> E dbcbcadddb
14. abcdacadadac split ac | bd, cases: if 2 ~ 10: swap D(11) -> E cbabdadcdb: cbcdacadadca;
      if 4 ~ 10: swap D(3) -> E cbabdadcdb: cbadacadadca;
      otherwise: swap D(10) -> E adcbdcdbbd: abcdacadabac / entry 12: abcdacababac
15. abcdacabadac split ac | bd, cases: if 4 ~ 8: swap D(5) -> E cdbabaddbc: abcdcacbadac;
      if 2 ~ 8: swap D(3) u D(4) -> E cdbdbacdbc: ababcacbadac;
      otherwise: swap D(8) -> E adcbdcdbbd: abcdacadabac / entry 14: abcdacadadac
16. abcdadadacac split ac | bd, cases: if 4 ~ 6: swap D(5) -> E cdbabadcbd: abcdcdadacac;
      if 2 ~ 6: swap D(3) u D(4) -> E cdbdbaccbd: ababcdadacac;
      otherwise: swap D(6) -> E adcbdcdbbd: abcdabadacac / E dbcbcadddb: abcdababacac
17. abcdacacadac split ab | cd, k = 5, tail family: 5 -> abcdbcacadac -> E bdcadadbbc; 6 8 10 12 -> abcdadadacad -> E dbcbcadbcd;
      6 8 10 -> abcdadadacac -> entry 16; 6 8 -> abcdadadadac -> E dbcbcadbdc; 6 -> abcdadacadac -> E dbcbcadbdc
count 15 pairs, 7 colourings, 1 (no word is missing), 29 lines, 6 lines of P19, P20: 58; word by word: 202
```
<!-- END FILE 236 -->

The lemmas P19 and P20 of `results/case_steps_12/parts.txt` that it uses:

<!-- BEGIN LEMMAS -->
```
shape S10, ring 8, A: 1 2 3 B C D 8; B: A 3 4 5 C; C: A B 5 E D; D: A C E 7 8; E: C 5 6 7 D
P19. abcdacab split ad | bc, k = 3, tail family: 2 3 4 5 6 7 8 -> acbadbdc -> E dcabc; 6 8 -> abcdabac -> E dbcbd;
      8 -> abcdacac -> E dbcbd
P20. abcdacad split ac | bd, k = 3, fan: 2 3 4 5 6 7 8 -> adabcacb -> E cdadb; 4 5 6 7 8 -> abcbcacb -> E dabad;
      8 -> abcdacab -> P19
```
<!-- END LEMMAS -->

## 7. What cannot work

**Lemma.** *Every proper, non-crossing merge of a ring with 12 vertices, with any added edges drawable with it, allows at least 122
words.*

*Proof* (by hand; the argument of L018, Lemma 2). Take the hulls of the blocks out of the disc. The regions that are left have m₁, …, m_k
ring edges on their boundary, and the m_j have the sum 12. As there, each m_j is at least 2, and there are at least 4 · ∏ 3 · 2^(m_j−2)
colourings. For even m, 3 · 2^(m−2) ≥ 3^(m/2); for odd m, 3 · 2^(m−2) ≥ 2 · 3^((m−1)/2). The number t of odd m_j is even, because the sum
is. So the product is at least 2^t · 3^((12−t)/2) = 3⁶ · (4/3)^(t/2) ≥ 3⁶ = 729, and there are at least 2916 colourings. A word stands for
at most 24 colourings. So there are at least 2916 / 24 = 121.5 words, that is, at least 122. ∎

Word by word counts every allowed word at least once. **So no derivation from one merge with added edges on a ring of 12 vertices has at
most 60 by Word by word**; the smallest possible value is above 122, as the pairs count too. A program went through all 4213 proper
non-crossing merges, each with all largest sets of added edges (sets to which no edge can be added), 794,520 pairs of a merge and such a
set: the fewest words are 122, for example for {1, 3, 5, 7, 9, 11}, and the next number is 162. (One of the 4213 has no block at all; the
other 4212 have 777,724 of these pairs.)

**Thirteen configurations out of reach.** No word of M can be settled by words that extend, the Kempe rule, Rule P and symmetries (L015,
section 8, Remark), so a reducer that allows a word of M is of no use with these rules. For 137, 139, 141, 142, 145, 146, 246, 354, 356,
411, 428, 435, 579 a program went through the same 794,520 pairs, **without asking whether they are safe**:

<!-- BEGIN CERTAIN -->
- 137: M has 6959 words, and at least 4 of them are always allowed (4 for {1, 3, 5, 7, 9} with 1–10, 1–11).
- 139: M has 10342 words, and at least 8 of them are always allowed (8 for {3, 5, 7, 9}, {10, 12} with 1–3, 1–9, 1–10).
- 141: M has 10343 words, and at least 12 of them are always allowed (12 for {1, 3, 11}, {4, 6}, {8, 10} with 3–6, 3–7, 3–8, 3–10).
- 142: M has 7621 words, and at least 9 of them are always allowed (9 for {1, 11}, {2, 4, 6, 8, 10} with 1–10).
- 145: M has 10996 words, and at least 4 of them are always allowed (4 for {1, 6, 11}, {3, 5} with 1–3, 1–5, 6–8, 6–9, 6–10).
- 146: M has 8785 words, and at least 3 of them are always allowed (3 for {1, 3, 9, 11}, {4, 6} with 3–6, 3–7, 3–8).
- 246: M has 8833 words, and at least 3 of them are always allowed (3 for {1, 3, 5, 9, 11} with 5–7, 5–8).
- 354: M has 5281 words, and at least 2 of them are always allowed (2 for {2, 4}, {5, 7, 10, 12} with 1–4, 1–5, 7–9).
- 356: M has 8808 words, and at least 6 of them are always allowed (6 for {2, 4, 6, 9, 11} with 1–11, 6–8).
- 411: M has 10778 words, and at least 16 of them are always allowed (16 for {1, 3, 11}, {4, 6} with 3–6, 3–7, 3–8, 3–9, 3–10).
- 428: M has 8453 words, and at least 6 of them are always allowed (6 for {1, 11}, {5, 7, 9} with 1–5, 1–9, 1–10, 2–5, 3–5).
- 435: M has 9406 words, and at least 4 of them are always allowed (4 for {4, 8, 10, 12}, {5, 7} with 1–4, 2–4, 4–7).
- 579: M has 7746 words, and at least 6 of them are always allowed (6 for {1, 3, 5, 11} with 5–7, 5–8, 5–9, 5–10).
<!-- END CERTAIN -->

More added edges allow fewer words, so this holds for all sets of added edges. Hence for these 13 no merge with added edges gives a proof
by the rules above, whatever its length. Nothing is said about other proofs: about reducers with new vertices in the disc, or about Rule
R, which the Remark does not name.

For the other 69 configurations with a star there are reducers that avoid M, so nothing of this kind is said.

## 8. Programs, and what no program checks

Python 3 and `numpy`.

- `python -m src.check_ring12` (one to two minutes): every line of every file in `results/case_steps_12/`, both counts of every
  derivation, and that no lemma and no cell is without use; every row of `results/case_steps_12.csv` but for the column "search_total";
  that no word that is settled, that a lemma is about or that a reducer allows lies in M; the Lemma of section 7 by all merges, and 137 as
  the first of the 13 configurations; and that all that stands between the marks BEGIN and END here (SETS excepted), the sentences with
  the main numbers (at the head also which are the first within 60, which are exactly at 60, and the 13 without a merge), and the members
  in "Credit", 100 as a wheel included, are as computed. For the other 12 of section 7 it tests only that the merge named allows as many
  words of M as is said. With the word `reach` (about four minutes) it goes through all merges for all 13.
- `python -m src.test_ring12` (about four minutes): the second way. All derivations and lemmas are followed by the program of
  `src/test_ring11.py`, which shares no code with the checker; the rows of paths, those that were written for the ranking included, by the
  tools of `src/foundation_lists.py`; the numbers of the csv and M by a third small program. Then it changes single places of the files,
  the csv and this text; each change must be refused, or the second way must accept it as well. Results of 2026-12-26: 8004 changes
  refused, 13 accepted by both. With the word `largest` it computes M for all 175 by the third program; this takes about an hour and
  **has not been run**: M was compared for 20, 354 and all shapes of the libraries.
- `python -m src.check_foundation_lists` and `python -m src.test_foundation_lists`: section 3. For the files here the second makes 1998
  changes; all are refused but three, which are true (a row for 177 that serves only the count of another path, the other end of 8–12 for
  392, and another colour outside a part for 93).
- The modules: `src/ring12_lists.py` (case steps in a list), `src/ring12_limits.py` (csv, pairs, section 7), `src/ring12_draft.py` (this
  text). From earlier drafts come `src/check_added_edges.py`, `src/ring11_sides.py`, `src/ring11_places.py` and
  `src/case_steps_claims.py`.

**By hand only:** the Lemma of section 7 (its number 122 is confirmed by program); that more added edges allow fewer words; and what is
taken from L021, L021b, L004, L015 and RSST.

**What no program in the repository checks:** the column "Smallest total of a search" and all numbers of searches at the head and in
sections 4, 5 and 9; that the reducers of section 4 are the best within the limits; what the column "Earlier drafts" says beyond the names
of the drafts; the prose. That a derivation is shortest is not claimed anywhere.

## 9. How the search went, and credit

*Limits.* Merges with at most four added edges, at most 22 pairs, at most 500 words that do not extend; tried were reducers with at most
60 such words, and with cells at most 40 left over. Parts had at most six vertices and rings of at most 10. Cuts of one vertex or two
adjacent ones. Case steps only for words of K that earlier solutions or their swaps had named, with at most six words that come out and at
most three entries used, and one or two blocks in a swap. About 65 seconds for a first search and two to four minutes for each longer one.

*What helped.* Case steps in the list of K: 236 went from 63 to 58, 177 from 61 to 56, 98 from 94 to 72, 175 from 111 to 101, 94 from 116
to 105, and 69, 388, 508, 375, 389, 176 and 97 by two to five (totals of the search, before and after for the same reducer; for 98 the
best total before was 92, with {2, 4, 6, 8, 12} and 8–10, which case steps brought to 90 only). They did not help 391, 393, 491 and 376.
390 went from 54 to 52 in the same run, but its derivation has no case step: there a table of sides for another cut helped, found by the
longer search. Case steps were tried for these seventeen only; for the others with a total above 110 a gain of this size does not reach
the limit.

*What did not help.* More time without case steps (391, 393, 177, 236, 491: no change). Parts with up to nine vertices for 391 (no better
total; one program was stopped by lack of memory). Parts with up to seven vertices, and case steps in the lemmas, for 98. For 491, 98 and
69 the enumeration was repeated with up to nine added edges and 26 pairs; the best estimates were those of reducers already known. Places
and Rule R of L018 were not tried in this search.

**Credit.** The fan and HexTail families were reported before, for all sizes and as checked by a proof assistant, by the public repository
`github.com/jepatti/four-color` (J. Patti, commit c7883e4 of 2026-12-24, MIT licence); see L016 and L019. The same holds for the other
families that [outside-families.md](outside-families.md) lists from it. Of the configurations with a derivation within 60 here, 383 (F19)
and 99 (F21) are members of its families. **100** is a wheel and a special case of its theorem `Wheels.reducible_pair` (sixes and pairs of
fives round the hub in any order, at least one pair); for one pair and an even hub that repository names Franklin (1922), who said that
the odd case, which is the one of 100, could easily be shown. Of the others of ring size 12 it has 98 (F98), here a candidate, 409 (F326),
633 (Fan3), 360 (F51), 361 (F53), 421 (F119) and 430 (F327). For the other configurations here no earlier report there is known to the
writer; only the 17 families and the wheels were compared, not other pages. Nothing of it was used, run or checked here, and the reducers
were not compared.

## 10. Record

**Failures and errors on the way.**

1. Twice more than one compute process of this work ran at once, against the rule set for it: two copies of the enumeration for about a
   minute, and the program that writes texts beside a search for some minutes.
2. The separate checker of the search at first refused correct texts (the sign between two blocks; a pair inside one block that has two
   rows). Both were faults of the checker.
3. A first version of the derivations was refused, because an older program for writing had been copied.
4. A first routine for M needed too much memory for ring size 12 and was killed; so the full test had not been done when the first
   derivations were called checked. It was rewritten, and done.
5. The program for section 7 at first took the number of a configuration for the ring size and was killed for the same reason.
6. An early text credited the gain for 390 to case steps, which its derivation does not contain.
7. Damage tests showed three things that the separate checker did not look at: whether the lists of a shape form a disc, the single
   numbers in the line "count" (only the sums), and a missing line "row" at the start of a side. None had hidden an error.
8. The joint search failed for a while because a file that one of its parts still read had been deleted; no number came from these runs.

**What the reader found in the first complete version,** none of it in a derivation or a count; each was tested, and each was right.

1. The number of largest sets of added edges was given as 3,135,034. The loop also counted sets that can still be enlarged, for example
   1–11 alone with {1, 3, 5, 7, 9}, where 1–10 or 9–11 fits. The number is 794,520; more was tried than needed, so the result stood.
2. For 100 the outside repository was not named. In mending this it was seen that 98 and 409 had also been reported outside.
3. L022 had not been searched, and the proofs of 633 and the parts of arguments for 236 and 390 were not named; nor were those for 109,
   and that the proof of 383 in L010 needs a list.
4. The number 48,162,486 was called that of all safe pairs, and that fewer words are possible with more than 22 pairs was not said.
5. For 98 the totals before and after case steps belonged to two reducers.
6. A sentence on one checker stood behind another, as if it were about that one.
7. That the ranking is best was only a report of the search.

**Made for this file.** The derivations are unchanged. New are that they rest on L021 and L021b from the outset, the numbers of pairs in
section 4 (the earlier list of reducers had its own rows of paths, 27 of them with one or two pairs more than are needed; it is not kept),
and the programs of section 8. Errors on the way: the csv at first had no row for 76, and the second count of the largest sets of added
edges at first gave 79,177, because a region was taken to have as many corners as ring edges; both were found by the comparisons and
mended.

**What the second reader found, 2026-12-26,** none of it in a derivation, a count or the ranking; each was tested, and each was right.

1. L021b still spoke of the 36 configurations of column D of the overview, and of its table of sets J as if it had every list within 60.
2. Section 8 gave 7980 changes refused by the damage test. The draft L024 had added entries under "Earlier drafts", and with these it was
   7987. The number depends on the text and grows with it.
3. An earlier form said of the numbers taken from L010 and L011 that they come from searches outside the repository and that no checker
   has read the lists. This had been lost.
4. Four false changes of main sentences were accepted: which are exactly at 60, which are the first within 60, the number 13 at the head,
   and the credit for 100. All four are refused now. Other prose is still read by no program; six more false changes there were accepted.
5. The 4213 merges of section 7 count the one without a block.
6. Three things of the older record were missing. *An earlier damage test* made 400 changes; the two checkers of that time refused 370 and
   350, and 29 were accepted by both: lines in another order, one change that changed nothing, and four numbers that give another true
   line. *The first reader's checker* accepted 14 of 1500 changes: 13 name another vertex on the right side of a path, and one another
   position in a case step; **this one was not followed up.** *A first full run* of the older checks stopped at an option that could not
   write its output; the option was given up.
7. "Nobody has gone through the derivations by pencil" no longer holds for 109 and 236.

*What this reader did not check:* that the ranking is best within its limits, that no smaller number of pairs will do, that the sets J are
the smallest, and the unchecked numbers of searches. For 48,162,486 the log that is left lacks the configurations 236, 383 and 390, so this
sum could not be confirmed; 48,219,100 is the sum in its log. Of 25 damaged derivations and libraries 24 were refused by the program here
and by the reader's; the one accepted by both is true (in entry 14 of 236 a block may be named by another of its positions).

## 11. A second search: four shorter derivations

*Added later, 2026-12-28.* A second search used places and Rule R of L018 together with parts, case steps and tables of sides, for some
configurations of ring size 12 and some of ring sizes 9 to 11. It gave four derivations within 60 that are shorter by List than the known
ones. **No configuration is new within 60.** That a derivation is shortest is not claimed, and nothing here is coverage. The other
sections are left as they were; the table at the head and section 6 have 236 as the first search found it.

**What was not tried.** At ring sizes 9 to 11 it tried 35 configurations. **It did not try 56 of the 84 there whose shortest list is above
60;** these 56 have ring size 11 and at least 104 by List. Nor did it try 25 whose list is within 60, among them some near the limit: 7
(59), 30 (54), 325 (54), 6 (51), 72 (50); nor 12, 36, 116 and 334, which have no list of this form. For ring size 12 see "What was tried
without gain".

<!-- BEGIN SECOND -->
| Configuration | Ring | Merge; added edges | List | Word by word | Before | Places (lines on them) | Rule R | Rule R into a larger place | Case steps in the list | Case steps on a place |
|---|---|---|---|---|---|---|---|---|---|---|
| 236 | 12 | {1, 5, 7, 9, 11}; 2–4 | **56** | 201 | 58 / 202 | 1 (2) | 1 |  | 1 |  |
| 326 | 10 | {1, 5, 7}; 2–4, 7–9 | **51** | 106 | 53 / 107 | 1 (3) | 1 |  | 2 |  |
| 368 | 11 | {1, 3, 8, 10}; 3–5, 3–6 | **53** | 148 | 60 / 154 | 3 (4) |  | 1 | 1 | 1 |
| 567 | 10 | {1, 3, 9}, {4, 7}; none | **57** | 93 | 59 / 93 | 1 (3) |  |  | 2 |  |
<!-- END SECOND -->

"Before" is the shortest derivation of this draft (236) or of [L018](draft-L018-ring-11-and-shorter.md) (the other three), with the same
reducer. **236** went from 58 to 56, **326** went from 53 to 51, **368** went from 60 to 53, **567** went from 59 to 57. Only for 368 is the
gain more than two. By Word by word 567 stays the same. 326 also has a proof for a whole family by tables, Theorem 12 of
[L022](draft-L022-more-rows-of-fives.md).

**Reading.** One reader for 236 and one for the other three followed every line and both counts with a program written separately. A third
did so for all four, with another program that uses nothing of this repository, and read this section and most of its programs. No line
and no count of the four was refuted. *By pencil:* the third reader followed 567 from beginning to end, but that its 34 extending words
and the 20 left over are pairwise different he left to his program; 368 was followed but for 12 of its 14 paths and the 97 words that
extend. **Nobody has followed 236 or 326 by pencil.** What the third reader found is listed at the end. **The corrections made after that
have been read by nobody but the writer.**

**The files.** `results/case_steps_second/configuration-236.txt` and so on, in the form of section 2. The two searches had a library each;
here `results/case_steps_second/parts.txt` has 4 shapes with 6 lemmas and 14 lines for all four. For this two lemmas of 236 got new
numbers, and nothing else was changed.

**The forms, and why they are right.** Case steps as entries of the list are those of section 2. New is that places stand in the section
"list", between the entries, that a line on a place can be a window, fan or tail family or a case step of any split (in the files of L018 it
is a case step of ab | cd, a part or Rule R), and that places and Rule R are used at ring size 12. "Bad", "bad
at μ", "above" and the cases (E), (K), (P), (T), (R) are those of Lemma 10 of [L021b](draft-L021b-foundation-for-lists.md); S₀ is K with
its ring.

- `place n: L, ring …` names a part L of K and the vertices around it in order. They may be ring vertices or vertices of K. This is a shape
  Σₙ with a placing μₙ in S₀: position i goes to the i-th name. In 236 the place is K without one vertex, 20, and its ring again has 12
  positions.
- `Qm in place n. w …` says: w is bad at μₙ. A later line on the same place may use it. The proof is one of the next three.
- *Swaps or cases on the ring of the place.* This is (K) for the shape Σₙ, with (E) for the words behind "E", whose colours are those of the
  vertices of L in the order of their numbers. That a window, fan or tail family serves every pattern is Lemma 6 of L021; for cases see
  Lemma 11 (a). All three splits occur.
- `part …: Pk` *on a place.* This is (P) with Σₙ for Σ: the lemma holds at every placing.
- `R gives … and …` is (R) with S₀ for Σ. The words named are *all* words above w on the ring of K; each extends or is an earlier entry.
- `R in place j gives … and …` is (R) with Σⱼ for Σ. The part of place n must lie in that of place j; the words named are all words above w
  on the ring of place j, and each extends to Σⱼ or is an earlier line on place j. L018 states Rule R for any larger piece, and so does
  (R); its files for 26, 33 and 325 use it so already.
- `part …: Qm` in the list is (P) with S₀ for Σ and a word that is bad at μₙ. So the part and its ring must be those of the place.
- *No symmetry on a place.* A symmetry of Σₙ would change μₙ, and the line says something about μₙ only. Only a symmetry of the whole of
  S₀ could be used, by (T); none is used here. Colours may be renamed everywhere.

*The one use of a larger place,* Q3 of 368: place 2 is place 3 without 14. The word abacababdab gives the ring vertices 5 and 7 the colour a
and 14 the colour b. The ring vertex 6 is a neighbour of all three and on the ring of place 3 only, so it is c or d. These are the two words
named, and each extends to place 3.

**Counts.** As in L018: a line on a place counts like a line on the ring of K, that is, one for each swap, for each result of a case step and
for each word above with Rule R, and one for a part.

**The conditions of Lemma 8 of L021b.** The sets J, as in section 3:

<!-- BEGIN SETS SECOND -->
| Configuration | Merge; added edges | Lists (draft, List) | Sets J of Lemma 8 |
|---|---|---|---|
| 236 | {1, 5, 7, 9, 11}; 2–4 | L023 56 | {1, 5, 7, 9, 11}: 14, 17, 18, 22; 2: 16, 19 |
| 326 | {1, 5, 7}; 2–4, 7–9 | L023 51 | {1, 5, 7}: 11, 14, 16, 18; 2: 12, 13 |
| 368 | {1, 3, 8, 10}; 3–5, 3–6 | L023 53 | {1, 3, 8, 10}: 12, 14, 16, 19 |
| 567 | {1, 3, 9}, {4, 7}; none | L023 57 | {1, 3, 9}: 11, 16; {4, 7}: 12, 13, 14 |
<!-- END SETS SECOND -->

`src/check_foundation_lists.py` counts the 4 files of this section apart: 47 rows of paths, 2 tests for two unmerged ends, 396 allowed words,
and 19 different parts for Rule P, each line an instance of Lemma 10 or 11. Lemmas 7 to 9 were also tested on 48 random triangulations, 24
of them with ring vertices that share an image; these are tests, not proofs.

**Seventeen shorter candidates that are not here.** For these the second search also found derivations that are shorter by List, all above
60. **Their texts are not in the repository, and nothing here checks the last column;** it is copied by hand. The column "Known" is compared
with the overview. Programs outside accepted the texts, a reader's program among them. The derivation of 242 with 79 / 169 was found after
that reading; no person but the writer has read it.

<!-- BEGIN ONLY COPIED -->
| Configuration | Ring | Merge; added edges | Known: List / Word by word | Second search |
|---|---|---|---|---|
| 78 | 11 | {3, 5, 7, 9, 11}; none | 65 / 131 | 64 / 131 |
| 333 | 11 | {1, 3, 6, 8}; 8–10 | 72 / 164 | 68 / 160 |
| 363 | 11 | {1, 3, 8, 10}; 3–6, 4–6 | 84 / 174 | 72 / 163 |
| 115 | 11 | {1, 3}, {6, 8}, {9, 11}; 3–5, 3–8 | 80 / 164 | 77 / 160 |
| 28 | 10 | {1, 3, 9}; 3–5, 3–6, 3–7 | 80 / 138 | 79 / 138 |
| 242 | 11 | {1, 6, 8, 10}; 1–3, 1–4 (second: {1, 6, 8, 10}, {3, 5}; none) | 92 / 180 | 79 / 169; 84 / 145 |
| 569 | 11 | {1, 3, 6, 8}; 8–10 | 91 / 177 | 84 / 170 |
| 9 | 10 | {4, 6, 8}; 1–3, 1–8, 1–9 | 102 / 140 | 93 / 130 |
| 10 | 10 | {1, 9}, {4, 6}; 1–3, 1–6, 6–8 | 111 / 150 | 97 / 138 |
| 34 | 10 | {1, 9}, {5, 7}; 1–7, 2–7, 3–7 | 119 / 171 | 103 / 160 |
| 37 | 10 | {1, 3, 5, 9}; 6–8 | 129 / 155 | 111 / 144 |
| 327 | 10 | {4, 7, 9}; 1–9, 2–9 | 140 / 187 | 115 / 165 |
| 111 | 10 | {1, 3, 5}, {6, 8, 10}; none | 129 / 161 | 128 / 159 |
| 35 | 10 | {5, 7, 9}; 1–9, 2–9, 3–9 | 141 / 200 | 129 / 190 |
| 112 | 10 | {1, 3, 5}; 5–7, 5–8, 5–9 | 217 / 273 | 199 / 259 |
| 328 | 10 | {4, 6}, {8, 10}; 2–6, 2–7, 2–10 | 210 / 254 | 204 / 245 |
| 32 | 10 | {1, 6, 9}, {3, 5}; none | 266 / 279 | 238 / 253 |
<!-- END ONLY COPIED -->

By Word by word 28 and 78 only equal the known number. The reducer of 28 is that of [L015](draft-L015-ring-10.md), not the one of L018. In 9
and 569 some words go back to the table of sides; how such a word counts is a rule made for the second search, not one of
these drafts.

**What was tried without gain.** The numbers are totals of a search program, which **nothing here checks**; they can be too low.

<!-- BEGIN NOT IMPROVED -->
| Configuration | First search | Its text | Second search |
|---|---|---|---|
| 177 | 56 | 57 / 193 | 55 |
| 391 | 61 | 60 / 200 | 61 |
| 393 | 61 | 60 / 200 | 65 |
| 491 | 65 | 65 / 268 | 66 |
| 98 | 72 | 72 / 178 | 72 |
| 69 | 86 | 86 / 273 | 84 |
| 508 | 96 | 96 / 295 | 102 |
| 176 | 98 | 100 / 229 | 98 |
| 376 | 98 | 98 / 233 | 99 |
| 375 | 100 | 100 / 232 | 99 |
| 175 | 101 |  | 102 |
| 94 | 105 |  | 106 |
| 389 | 108 |  | 108 |
| 409 | 118 |  | 110 |
| 388 | 111 |  | 112 |
| 592 | not tried |  | 156 |
| 407 | not tried |  | 196 |
| 360 | not tried |  | 287 |
| 451 | not tried |  | 489 |
| 600 | not tried |  | 654 |
| 577 | not tried |  | 853 |
<!-- END NOT IMPROVED -->

- 177 stays at 57 / 193: the 55 leaves out one pair of the paths and one line for a word that goes back to the table. Totals above those of
  the first search mean only that the older derivation was not found again.
- 69, 375 and 409 have a smaller total, still far above 60; no text was written.
- The last six had a cheap search only. For 84 of the 104 configurations not tried in section 5, these six included, there are estimates,
  for the other 20 not even these. None was searched to the end.
- At ring sizes 9 to 11 the best totals without gain were: 583 49, 71 59, 329 59, 70 62, 26 67, 11 71, 572 71, 33 72, 117 81, 130 76, 13 83,
  29 85; for 11, 13, 29 and 117 this is worse than what L018 has. For 202 (52, known 55), 622 (89) and 568 (110) the totals are smaller than
  the known counts, but there is no text, and in the total for 202 pairs are missing that a text needs.

**Failures on record.**

1. The search used at ring size 12 failed a test: for 326 it found 58, where L018 has 53, and for 33 it found 80 at best, where L018 has 72. It was
   then improved, and gave 51 and 72, but only for ring sizes 9 to 11. **So a total above 60 in the last table does not show that 60 is out
   of reach.** For most configurations only the best known reducer was searched.
2. The first runs let a result on a place that contradicts its surroundings count as settled. Checkers refuse such a line. The run that gave
   236 came after this was mended.
3. 177 was first given as 56 / 193. Two programs of the writer accepted it, because both had the same fault in counting; a reader found it.
4. The first search for 242 had not used the best known reducer; this too was found by a reader.
5. An integer program, tried on five configurations, improved nothing.
6. The symmetries of K were handled wrongly twice at ring sizes 10 and 11: with them the totals for 326 were too low for any text, and
   without them those for 11, 13 and 29 were far too high. Each was run again in the other way.
7. For a short time three compute processes ran at once, against the rule of two. One queue of searches was lost without a message, and wide
   searches planned for 115, 130, 333, 363 and 572 were not made.

**Programs.** `python -m src.check_second_search` (with `src/second_lists.py`) checks every line of the four files and both counts; that
no row of paths, lemma, helper, place or line on a place is without use, and that no part settles only words that parts before it settle;
that no settled word lies in M; the table of the four, what is said above on what was not tried and on the gains, and the sentence on the
four in L018. Of the 17 candidates it compares the ring size and the column "Known", and that the reducer (for 242 the first one) stands
in a table of L015 or L018; of the last table the first two counts. The table of the sets J is checked by `src/check_foundation_lists.py`.
**Read by no program** are the rest of the prose, the account of Q3 of 368 and the number of changes below among it, and the numbers named
above as unchecked.

`python -m src.test_second_search` follows the files by the program of `src/test_ring11.py`, which shares no code with the checker, and
the paths by the tools of `src/foundation_lists.py`, and changes single places of the files and of this section: 2048 changes on
2026-12-28, all refused, 14 of them aimed at the lines on places and refused by both ways. Two of them add something true but useless, a
row of paths and a part printed twice; the second way does not look for this and accepts them. `src/test_foundation_lists.py` makes 657
changes for these files; all are refused.

**What the third reader found, 2026-12-28,** none of it in a derivation, a line or a count; each was tested, and each was right.

1. The second search was said to have covered "those of ring sizes 9 to 11 that had a list above or near the limit". This was false: 56 of
   the 84 above the limit were not tried, nor were 6, 7, 30, 72 and 325 near it.
2. The checker was said to test "that nothing in them is without use". It accepted a true but useless row of paths in 326, and a part
   printed twice. It refuses both now; the four files have nothing of the kind.
3. It was said to check all tables of this section but for the numbers named as unchecked. The columns "Ring" and "Merge; added edges" of
   the 17 candidates were read by no program, and the table of the sets J is read by another one. The printed values were right; the two
   columns are compared now, but for the second reducer of 242.
4. The overview said that 368 had been followed by pencil, without the exceptions, and named 326 as if it were new there.
5. `notes/cloud-briefs.md` gave this work the number of an earlier branch.
6. False forms of three true statements in the prose were accepted: the number of changes in the test, "Only for 368 is the gain more than
   two", and the account of Q3 of 368. The second is compared now, the other two are not.

*What this reader did not check:* Lemmas 1 to 12 of L021 and L021b, the searches and every total without a text, the texts of the 17
candidates, and the new programs line by line. Of his 1555 random changes of one sign in the files both programs refused 1531 and accepted
15, all true lines; 9 were accepted by his only, 8 of them in the word "configuration" and one a row C1 that his program does not ask for.
