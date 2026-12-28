# Overview: what the drafts settle, and what could be adopted

**Status:** a collection, not a proof. It is made by `python -m src.make_overview` from the tables of the drafts L007 to L024 with L021b,
and nothing here has been proved or checked again. **Nothing here is counted as coverage.** Coverage is decided in `lemmas/` and is now 7
of 633: configurations 1, 2, 5, 8, 19, 77, 99. **Whether anything is adopted, and in which order, is the collaborator's decision.**
Section 6 is a proposal and nothing more.

A row for each of the 633, with every draft, count and source, is in `results/overview.csv`. Section 7 says how the page is made.

**Credit.** That all 633 are reducible is known (Robertson, Sanders, Seymour and Thomas, RSST, 1997). Fan families were reported earlier,
for every size and as checked by the Lean kernel, by the public repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24,
MIT licence); its page names Jeff Patti, with an AI assistant, as authors. The statements of L016, L017, L019 and L020 are there, and the
reducers of L016 and L017 and of Theorems 0 to 3 of L019 as well; of L022 those on 12 and 363 (Theorem 7) and 326 and 409 (Theorem 12), of
L024 those on 363 and 572 (Theorems 8 and 9), and it names the other members that are there. **The same repository has the wheels of sixes
and fives for every size:** the statements of L009, of Theorem A of L010 and of Theorems 1 and 6 of L022 and of Theorem 1 of L024 are
contained in its theorems `Wheels.reducible_pair`, `reducible_one` and `reducible_six`, which it credits to Franklin (1922), Winn (1938)
and Birkhoff (1913), but for odd hubs, where it knows of no earlier proof of the general statement; the idea of the proofs of L009 and of
Theorem 1 of L022 is there too. For fans of single sizes the repository names earlier hand proofs by Franklin, Winn and Chojnacki, and for
Fan2 with an even hub, which is not a theorem of L019, one by Franklin (see L016 and L019; the papers were not opened). Its proofs were
not built or judged here. The note `notes/outside-families.md` has 17 families there, each reported from a stated size on, with 49 members
among the 633; these are treated here in other drafts too (L010 nine, L011 one). Its section 5 has the wheels.

## 1. The kinds of evidence

- **A, adopted.** A lemma in `lemmas/`. Only this is coverage.
- **B, a proof in words** in a draft: an argument that a person can follow without a long list (some use a few lines of lemmas on parts,
  or one window of swaps). Often it is one theorem for a whole family of any size.
- **C, words and a short list** (L010): a rule in words settles most colourings, a list of 9 to 38 lines the rest. Theorems A and B of
  L010 are families, but only for a hub of even degree. 12 and 38 have a hub of degree 5: they are no members and need their lists.
- **D, a short list:** at most 60 things to check by the column "List" of L012. The stricter column "Word by word" counts every ring
  colouring that a line settles. Two numbers a / b are always List / Word by word, the smallest known of each; they can belong to
  different lists.
- **E, a family by cases:** one theorem for every size, whose cases or tables were found by a program and are checked by programs (L017,
  L020, L019 but for Theorem 1, L022 but for Theorems 1 to 6, L024 but for Theorems 1 to 5; Theorem 0 of L019 is a small exercise). Apart
  from Theorem 0, no person has followed all of one.
- **F, only a candidate:** a complete list in the form of L012, but more than 60 by List, and nothing of the kinds A to E.
- **G, only a certificate for a program:** nothing but the long list of Kempe steps of L007 (`results/merge_chains.csv`, all 633) or L008
  (`results/part_lemmas.csv`, `results/part_lemmas_shorter.csv`). Its lines are counted by other rules.

*In none of these kinds* are the case tables of L014 for 14, 26, 30, 31, 113, 325, 326. They are tables without an argument in words. L014
has them within 60 by its own, kinder count; by List they have 61 to 121. All but 26 have a list within 60 by List elsewhere, so no count
here changes. (In `results/overview.csv` they are in the column of lists with other counts.)

A family proof has no list, so it has no value in either column. A number in [ ] is a draft's own count of things to check, by its own
rule; these must not be compared with List or Word by word. Those of L010, L011 and Theorem T of L014 can be compared with each other:
L014 has two counts for Theorem T, and shown is the one "By the rule of L011", which it names for this purpose; its main count is lower.
**The kinds overlap and are of different worth. They must not be added up, and no sum of them is coverage.**

## 2. Counts by ring size

Each column is counted for itself: a configuration with a proof in words and a short list is in B and in D. F and G are what is left. "D,
word by word" is the part of D that is within the limit by the stricter column too.

| Ring size | Configurations | A adopted | B words | C words, short list | D List | D, word by word | E family by cases | F only a candidate | G only for a program |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 1 | 1 | – | – | – | – | 1 | – | – |
| 7 | 1 | 1 | 1 | – | – | – | – | – | – |
| 8 | 5 | 2 | 2 | 1 | 3 | 3 | 2 | – | – |
| 9 | 8 | – | 3 | 3 | 6 | 3 | 2 | 1 | – |
| 10 | 31 | 2 | 6 | 4 | 14 | 3 | 5 | 14 | 1 |
| 11 | 81 | – | 9 | 1 | 12 | – | 11 | 55 | 2 |
| 12 | 175 | 1 | 4 | 1 | 12 | – | 10 | 6 | 147 |
| 13 | 194 | – | 3 | – | – | – | 4 | – | 187 |
| 14 | 137 | – | – | – | – | – | – | – | 137 |
| all | 633 | 7 | 28 | 10 | 47 | 9 | 35 | 76 | 474 |

## 3. Every configuration with more than a candidate

All up to ring size 11 (the others are in section 4), and the few above. "Best" is the first of the letters A to E that applies. That is
the order of this page, from words to tables, and no verdict. Bold: at most 60.

| Configuration | Ring | Best | Adopted, or in words | Words and a list; by cases | List | Word by word |
|---|---|---|---|---|---|---|
| 1 | 6 | A | L002 | L019 Theorem 0 |  |  |
| 2 | 7 | A | L003; L016 Theorem O |  |  |  |
| 3 | 8 | D |  |  | **20** (L012) | **39** (L012) |
| 4 | 8 | D |  |  | **25** (L012) | **35** (L012) |
| 5 | 8 | A | L005 | L019 Theorem 4 |  |  |
| 8 | 8 | A | L005; L009; L019 Theorem 1; L022 Theorem 1; L024 Theorem 1 |  |  |  |
| 24 | 8 | B | L012 section 4 [22] | L010 section 6 [50]; L019 Theorem 3 | **20** (L012) | **39** (L012) |
| 6 | 9 | D |  |  | **51** (L012) | 79 (L012) |
| 7 | 9 | D |  |  | **59** (L012) | 87 (L012) |
| 12 | 9 | B | L022 Theorem 6 | L010 section 2 [27] |  |  |
| 25 | 9 | D |  |  | **33** (L012) | **55** (L012) |
| 27 | 9 | C |  | L010 section 6 [52]; L019 Theorem 5 | **32** (L012) | 61 (L012) |
| 38 | 9 | B | L022 Theorem 5 | L010 section 3 [33]; L019 Theorem 2 | **23** (L012) | **42** (L012) |
| 324 | 9 | B | L016 Theorem O |  | **38** (L012) | **54** (L012) |
| 13 | 10 | E |  | L022 Theorem 14 | 82 (L018) | 134 (L018) |
| 14 | 10 | D |  |  | **47** (L018) | 88 (L018) |
| 19 | 10 | A | L006; L009; L022 Theorem 1 |  | **16** (L015) | **52** (L015) |
| 30 | 10 | D |  |  | **54** (L015) | 107 (L015) |
| 31 | 10 | D |  |  | **35** (L018) | 82 (L018) |
| 45 | 10 | B | L012 section 4 [22]; L014 Theorem T [34]; L024 Theorem 2 | L010 Theorem C [50] | **21** (L012) | 68 (L012) |
| 46 | 10 | B | L014 Theorem T [36] | L010 Theorem C [43] | **36** (L012) | 74 (L012) |
| 48 | 10 | B | L012 section 4 [25] | L010 section 6 [49] | **24** (L012) | **58** (L012) |
| 77 | 10 | A | L006; L022 Theorem 4 |  | **16** (L015) | **53** (L015) |
| 113 | 10 | D |  | L019 Theorem 3 | **47** (L015) | 89 (L015) |
| 117 | 10 | E |  | L022 Theorem 13 | 76 (L018) | 140 (L018) |
| 325 | 10 | D |  |  | **54** (L018) | 80 (L018) |
| 326 | 10 | D |  | L022 Theorem 12 | **51** (L023) | 106 (L023) |
| 329 | 10 | D |  | L019 Theorem 4 | **59** (L018) | 100 (L018) |
| 344 | 10 | B | L019 Theorem 1 | L010 Theorem D [55] | **34** (L015) | 74 (L015) |
| 567 | 10 | D |  |  | **57** (L023) | 93 (L023) |
| 17 | 11 | E |  | L022 Theorem 15 | 120 (L018) | 238 (L018) |
| 18 | 11 | E |  | L022 Theorem 18 | 173 (L018) | 270 (L018) |
| 21 | 11 | B | L010 Theorem A [17] |  | **32** (L018) | 98 (L018) |
| 70 | 11 | B | L014 Theorem T [50] |  | 62 (L018) | 148 (L018) |
| 71 | 11 | B | L014 Theorem T [50] |  | **59** (L018) | 145 (L018) |
| 72 | 11 | B | L014 Theorem T [48] |  | **50** (L018) | 114 (L018) |
| 78 | 11 | E |  | L024 Theorem 16 | 65 (L018) | 131 (L018) |
| 82 | 11 | B | L010 Theorem B [28] |  | **39** (L018) | 104 (L018) |
| 105 | 11 | B | L011 Theorem E [22] |  | **33** (L012) | 133 (L012) |
| 130 | 11 | E |  | L024 Theorem 12 | 76 (L018) | 138 (L018) |
| 134 | 11 | D |  |  | **47** (L018) | 139 (L018) |
| 202 | 11 | D |  |  | **55** (L018) | 121 (L018) |
| 333 | 11 | E |  | L022 Theorem 17 | 72 (L018) | 164 (L018) |
| 349 | 11 | B | L012 section 4 [26]; L024 Theorem 3 |  | **34** (L018) | 99 (L018) |
| 350 | 11 | B | L012 section 4 [26]; L024 Theorem 4 | L010 section 7 [58] | **34** (L018) | 99 (L018) |
| 355 | 11 | D |  |  | **45** (L018) | 111 (L018) |
| 363 | 11 | E |  | L024 Theorem 8 | 84 (L018) | 174 (L018) |
| 368 | 11 | D |  |  | **53** (L023) | 148 (L023) |
| 405 | 11 | E |  | L019 Theorem 6 | 104 (L018) | 224 (L018) |
| 424 | 11 | E |  | L022 Theorem 16 | 107 (L018) | 199 (L018) |
| 425 | 11 | E |  | L022 Theorem 19 | 169 (L018) | 221 (L018) |
| 572 | 11 | E |  | L019 Theorem 5; L024 Theorem 9 | 71 (L018) | 139 (L018) |
| 583 | 11 | D |  | L019 Theorem 2 | **49** (L018) | 141 (L018) |
| 622 | 11 | B | L016 Theorem O |  | 100 (L018) | 154 (L013) |
| 92 | 12 | B | L010 Theorem C [30]; L014 Theorem T [35]; L022 Theorem 3 |  | **51** (L023) | 184 (L023) |
| 93 | 12 | B | L010 Theorem C [30]; L014 Theorem T [35]; L022 Theorem 2 |  | **50** (L023) | 184 (L023) |
| 94 | 12 | E |  | L024 Theorem 10 |  |  |
| 99 | 12 | A | L006 |  | **24** (L023) | 138 (L023) |
| 100 | 12 | B | L009 |  | **33** (L023) | 142 (L023) |
| 109 | 12 | D |  |  | **44** (L023) | 190 (L023) |
| 173 | 12 | E |  | L024 Theorem 6 |  |  |
| 174 | 12 | E |  | L024 Theorem 7 |  |  |
| 177 | 12 | D |  |  | **57** (L023) | 193 (L023) |
| 236 | 12 | D |  |  | **56** (L023) | 201 (L023) |
| 366 | 12 | E |  | L022 Theorem 14; L024 Theorem 14 |  |  |
| 367 | 12 | E |  | L024 Theorem 15 |  |  |
| 383 | 12 | C |  | L010 Theorem D [59] | **38** (L012) | 181 (L012) |
| 390 | 12 | D |  |  | **52** (L023) | 193 (L023) |
| 391 | 12 | D |  |  | **60** (L023) | 200 (L023) |
| 392 | 12 | B | L024 Theorem 5 |  | **48** (L023) | 238 (L023) |
| 393 | 12 | D |  |  | **60** (L023) | 200 (L023) |
| 409 | 12 | E |  | L022 Theorem 12 |  |  |
| 482 | 12 | E |  | L024 Theorem 19 |  |  |
| 485 | 12 | E |  | L024 Theorem 18 |  |  |
| 491 | 12 | E |  | L024 Theorem 17 | 65 (L023) | 268 (L023) |
| 633 | 12 | E |  | L017 Theorem V; L020 Theorem V |  |  |
| 107 | 13 | B | L011 Theorem F [46]; L014 Theorem T [48] |  |  |  |
| 108 | 13 | B | L011 Theorem F [46]; L014 Theorem T [48] |  |  |  |
| 220 | 13 | E |  | L024 Theorem 11 |  |  |
| 385 | 13 | E |  | L022 Theorem 15 |  |  |
| 386 | 13 | E |  | L022 Theorem 18 |  |  |
| 396 | 13 | B | L011 Theorem G [32] |  |  |  |
| 492 | 13 | E |  | L024 Theorem 13 |  |  |

## 4. What is missing

- **Ring size at most 9:** all 15 but 26 have something of the kinds A to E. For 26 there is a candidate with 67 / 78. (L014 has a table
  for it with 53 by its own, kinder count, but 94 by List.)
- **No list in the form of L012 at all, up to ring size 11:** 36, 116, 334. L015 (section 8, for 36) and L018 (section 7, for 116 and 334)
  say what their means cannot do there. That does not say that no readable proof exists.
- **Only a candidate, ring size 10** (L015, L018): 9 (102 / 140), 10 (111 / 150), 11 (70 / 111), 28 (80 / 138), 29 (84 / 126), 32 (266 /
  279), 33 (72 / 114), 34 (119 / 171), 35 (141 / 200), 37 (129 / 155), 111 (129 / 161), 112 (217 / 273), 327 (140 / 187), 328 (210 / 254).
- **Only a candidate, ring size 11** (L018): 115 (80 / 164), 242 (92 / 180), 569 (91 / 177). *Counts copied:* 15 (366 / 449), 16 (178 /
  314), 39 (193 / 249), 40 (839 / 909), 41 (125 / 217), 42 (199 / 325), 43 (196 / 299), 44 (187 / 311), 47 (512 / 606), 49 (408 / 451), 50
  (429 / 472), 51 (198 / 265), 52 (151 / 240), 53 (321 / 414), 54 (571 / 620), 55 (195 / 281), 56 (262 / 382), 57 (175 / 268), 58 (675 /
  732), 59 (496 / 540), 60 (265 / 388), 61 (252 / 315), 114 (193 / 315), 118 (234 / 292), 119 (184 / 323), 120 (240 / 310), 121 (177 /
  248), 122 (223 / 320), 123 (400 / 457), 124 (454 / 599), 125 (200 / 288), 126 (720 / 795), 135 (343 / 433), 136 (158 / 219), 330 (362 /
  440), 331 (173 / 259), 332 (272 / 399), 335 (229 / 315), 336 (128 / 219), 337 (184 / 280), 338 (388 / 510), 339 (177 / 260), 340 (267 /
  357), 341 (191 / 268), 342 (201 / 310), 402 (184 / 275), 403 (253 / 352), 404 (1044 / 1190), 427 (226 / 319), 568 (111 / 155), 570 (287
  / 379), 571 (299 / 362).
- **Only a candidate, ring size 12** (L023): 69 (86 / 273), 98 (72 / 178), 176 (100 / 229), 375 (100 / 232), 376 (98 / 233), 508 (96 /
  295).
- *Counts copied* means: the list is not in the repository, only its two counts are, so it cannot be read or checked from here (one reader
  of L018 had it). That is so for 57 configurations of ring size 11, the ones above and 17, 18, 405, 424, 425, for which section 3 gives
  the copied counts.
- **Ring sizes 12 to 14:** 471 of 506 configurations have only a long list, of at least 224 lines, and at ring size 14 all have. At ring
  size 12 L023 has 12 lists within 60 by List; its section 7 says for 13 configurations what its means cannot do. A second search (section
  11) found none new within the limit. For 457 of the 474 in column G the list itself is not in the repository, only its row in the table.
  (That each is reducible is confirmed apart from this by our own checker, `results/stage1.csv`.)
- **Resting on one kind only:** 70, 107, 108, 396, 622 have a proof in words but neither a short list nor an adopted lemma; 13, 17, 18,
  78, 94, 117, 130, 173, 174, 220, 333, 363, 366, 367, 385, 386, 405, 409, 424, 425, 482, 485, 491, 492, 572, 633 have only a family by
  cases (and for some a candidate).

## 5. What rests on what, and who has read what

L004 is the only adopted lemma that the drafts use as a foundation. "All behind" is computed from the drafts named. (2.1): a minimal
counterexample is an internally 6-connected triangulation; (3.3): a configuration that appears has a projection. Both are statements of
RSST, as L004 quotes them. **No draft opened the paper**, so one comparison of these statements and of the definitions with it serves all.
Readers are counted besides the writer; the column is shortened by hand from the paragraphs "Reading".

| Draft | Names | All drafts behind | RSST | Remark | Readers, and what is unread |
|---|---|---|---|---|---|
| L007 | L004 | none | (2.1) (3.3) |  | Two for the first version, one for the new parts, others for the certificates. Later additions (ring size 14, numbers) are not reviewed. |
| L008 | L007 | L007 | (2.1) (3.3) |  | Three, then once more, then a further one for the repairs. Four insertions were left unread; by L012 its second reader has read them since. |
| L009 | L004 | none | (2.1) (3.3) | definitions of RSST from memory | One. The definitions of RSST, given from memory, have to be compared with the paper. |
| L010 | L004, L007 | L007 | (2.1) (3.3) | definitions of RSST from memory | One for an earlier version, a second for the whole text. The proofs for odd d after Theorems A and B are newer; the wording of the corrections is unread. Section 9 is by the second reader. |
| L010, by its section 9 | L004, L009 | L009 | (2.1) (3.3) | the proofs of section 9 are by hand and checked by no program | see above |
| L010, by L021 | L021 | L021 | (2.1) | sections 2 to 7 of L010 stay word for word | see above |
| L011 | L004, L007, L010 | L007, L010 | (2.1) (3.3) | section 1 of L010 only | One for an earlier version, a second for the whole text. The wording of the corrections is unread. |
| L011, by L021 | L021, L010 | L010, L021 | (2.1) | of L010 the terms and the Walk Lemma | see above |
| L012 | L004, L007, L008, L010 | L007, L008, L010 | (2.1) (3.3) | Lemma 1 (added edges) is new there | Three: two for earlier versions, the third for the file. Last changes of wording unread. |
| L012, by L021b | L021b, L021, L010 | L010, L021, L021b | (2.1) | of L010 the terms, and the List Lemma for 48 in words | see above |
| L013 | L004, L012, L007, L008, L010 | L007, L008, L010, L012 | (2.1) (3.3) |  | Three; for section 8 two others and then a third. Corrections after that unread. |
| L014, Theorem T | L004, L010, L007 | L007, L010 | (2.1) (3.3) | section 1 of L010 only | Three; the second did Theorem T for 70 and 71 and the table of 26 by pencil; the mended counts are unread. |
| L014, Theorem T, by L021 | L021, L010 | L010, L021 | (2.1) | of L010 the terms and the Walk Lemma | see above |
| L014, tables | L004, L010, L012, L007 | L007, L008, L010, L012 | (2.1) (3.3) |  | see above |
| L014, tables, by L021b | L021b, L021, L012, L010 | L010, L012, L021, L021b | (2.1) | of L012 the terms and the ways to count, of L010 the terms | see above |
| L015 | L004, L012, L010, L007, L008 | L007, L008, L010, L012 | (2.1) (3.3) |  | Three, with programs of their own. Later corrections unread. |
| L015, by L021b | L021b, L021, L012, L010 | L010, L012, L021, L021b | (2.1) | the derivations, not section 8; of L012 the terms and the ways to count, of L010 the terms | see above |
| L016 | none | none | (2.1) |  | Two for the source of sections 4 to 6 and 8, a third for the whole text. Unread since: the reason under (∗) for no parallel edges, a remark on even k, names in section 3. |
| L017 | L016 | L016 | (2.1) | section 1, Lemmas 1 and 3 of L016 | Two, for earlier versions. 33 of 113 rows were followed from the text, with some of the colour sets left to a program, 80 by programs only. Newer and unread: long tails and impossible partners in section 6. |
| L018 | L004, L012, L015, L010, L007, L008 | L007, L008, L010, L012, L015 | (2.1) (3.3) |  | Two for the derivations, one for the file. Later corrections unread. |
| L018, by L021b | L021b, L021, L012, L015, L010 | L010, L012, L015, L021, L021b | (2.1) | the derivations, not section 7; of L012 and L015 the terms and the ways to count, of L010 the terms | see above |
| L019 | L004, L016 | L016 | (2.1) (3.3) | section 3 of L016; C0, C1, C2 of L004 | Two, and a third for the shorter table of Theorem 3 only. Theorems 0 and 1 all by hand by the second. By hand by nobody: Lemmas 13 to 27 of Theorem 2, 6 of the 20 lemmas of Theorem 3, the tables of Theorems 4 to 6. |
| L020 | L016 | L016 | (2.1) | section 1, Lemmas 1 and 3 of L016 | Two, the first for an earlier version. The second read all lemmas and Theorem 1 by hand and followed 15 of 34 rows, 19 by programs only. The corrections after that are unread. |
| L021 | none | none | (2.1) | one foundation for L010, L011 and Theorem T of L014 | Two, line by line, the first for an earlier wording. The corrections after the second are unread. |
| L021b | L021 | L021 | (2.1) | continues L021 for the lists of L012, L015 and L018 and the case tables of L014 | Two, line by line, with programs of their own for the lists within 60; the second read the proof of Lemma 7 as mended and followed three lists by pencil. The five corrections after that are unread. |
| L022, Theorems 1 and 4 to 6 | L021 | L021 | (2.1) |  | Two, the first for an earlier form. The second read the general sections and Theorems 1 to 6 with all their lemmas by hand, and left the long lists of fronts and part of the colourings and paths to programs of his own. The seven corrections after that are unread. What L024 changed there is unread as well. The tables of Theorems 12 to 19 have been followed by nobody. |
| L022, Theorems 2, 3 and 12 to 19 | L021b, L021 | L021, L021b | (2.1) | Lemmas 7 and 8 of L021b | see above |
| L023, by L021b | L021b, L021, L012, L015, L018, L010 | L010, L012, L015, L018, L021, L021b | (2.1) | the derivations; of L012, L015 and L018 the terms, the form of the files and the ways to count, of L010 the terms. Sections 4 and 7 keep L004 and section 8 of L015 | Two, the first for an earlier form, both with separate programs for all derivations; the second followed 109 and 236 by pencil, nobody the other ten. The corrections after that are unread. Of the four lists of section 11 two readers each, with programs; 567 also by pencil, and 368 but for most of its paths and the words that extend. The corrections of section 11 are unread. |
| L024 | L021b, L021, L022 | L021, L021b, L022 | (2.1) | the rows, Row Lemma, Lemma P, Lemma N on a new vertex, lines and crossing test of L022; Lemma 7 of L021b | Two, the first for an earlier form; the hole that this reader found in the crossing test is mended. The second read sections 1 to 3 and all lemmas of Theorems 1 to 5 by hand, but left the fronts that always extend, and part of the repeated results and pairs, to programs. The corrections after that are unread. The tables of Theorems 6 to 19 have been followed by nobody. |

## 6. A proposal for the order of adoption

**The decision is the collaborator's.** The rule of the proposal: first what is in words, short, and rests on least; tables that no person
has gone through last. "New" are the configurations that neither an adopted lemma nor a step before has. "Needs" are the drafts that no
step before has, which would have to be read and adopted first.

| Step | What | New | Needs | Length | Why here |
|---|---|---|---|---|---|
| 1 | **L016, Theorem O**: all odd fans | 324, 622 | none | 14 lemmas; 33 thousand characters | rests on least: one statement of RSST and no other text; two readers for its source, a third for all |
| 2 | **L009**: wheels of sixes and pairs of fives | 100 | none | one Kempe step; 26 thousand characters | no draft behind it, and a short text; one reader |
| 3 | **L019, Theorem 1**: HexTail, even hub | 344 | none | 5 lemmas with 11 lines; 28 thousand characters | 7 of these thousand are the theorem itself, the rest are general sections that step 10 needs too; the second reader of L019 did all of it by hand |
| 4 | **L010 in words**: Theorems A, B, C without lists | 21, 82, 92, 93 | L021 | 17 to 30 things to check, by its own count; L021: 6 lemmas, 24 thousand characters | with L021 in place of L004, L007 and (3.3). **L021 is the foundation of steps 4 to 9,** so it has to be read first; two readers, the second for the present wording |
| 5 | **L010 with short lists** | 12, 24, 27, 38, 45, 46, 48, 350, 383 | none | 27 to 59 things to check, by its own count | the same foundation; the lists are tables |
| 6 | **L014, Theorem T**: a seven with a triangle behind it | 70, 71, 72, 107, 108 | none | 34 to 50 things to check, by the rule of L011 | one argument for 9 configurations. By this count it is shorter than L010 for 45, 46, and *not* shorter than L010 and L011 for 92, 93, 107, 108 |
| 7 | **L011, Theorems E, F, G** | 105, 396 | none | 22 to 46 things to check, by its own count | F is needed only if Theorem T is not taken |
| 8 | **L012**: section 4 in words, and lists within 60 word by word | 3, 4, 25, 349 | L021b | 22 to 26 things to check, by its own count; L021b: 6 lemmas, 29 thousand characters | the first step with added edges and parts. L021b, the continuation of L021, stands in place of L004, L007, L008 and (3.3); two readers. Neither proved the arguments in words of L012 again |
| 9 | **Lists within 60 by List only**: L012, L015, L018, L023 | 6, 7, 14, 30, 31, 109, 113, 134, 177, 202, 236, 325, 326, 329, 355, 368, 390, 391, 392, 393, 567, 583 | none | up to 60 by List, more word by word | the same foundation; whether List is enough has to be decided first. 109, 177, 236, 368, 390, 391, 392, 393, 567 come from L023 (368 and 567 from its section 11, which also has shorter lists for 236 and 326); of the lists of L023 readers followed 109, 567 and the older one of 236 by pencil, and 368 but for 12 of its 14 paths and the 97 words that extend, nobody the others; they can stand apart |
| 10 | **L020**, and **L019, Theorems 2 to 5** | 572, 633 | none | L020: 34 rows, 264 lines; L019: 116 lemmas with 243 lines | they rest on little (L016, L004), but no person has gone through all the cases; L020 rather than L017, because it has fewer cases (476 lines there) |
| 11 | **L019, Theorem 6** | 405 | none | 171 lemmas with 366 lines | very long for one configuration |
| 12 | **L022, Theorems 12 to 19**, and **L024, Theorems 6 to 19** | 13, 17, 18, 78, 94, 117, 130, 173, 174, 220, 333, 363, 366, 367, 385, 386, 409, 424, 425, 482, 485, 491, 492 | none | L022: 1082 lemmas with 2611 lines; L024: 1078 lemmas with 2621 lines | the only tables for these; nobody has followed one, not even the writer. They can be left aside until somebody finds shorter ones |

**Are L016 and Theorem 1 of L019 the strongest?** L016: yes, by what it rests on (neither L004 nor (3.3); so do L017 and L020 through it,
and steps 4 to 9 with L021 and L021b) and by its readers. Theorem 1 of L019: only after L016. Its Lemma K is Lemma 3 of L016, and it
brings only 344. **L009 is as strong as Theorem 1:** it needs no draft and is shorter than both, but it has had one reader, gives
definitions of RSST from memory, and brings only 100; it can stand anywhere among the three. **For steps 1 and 3 there is one text in the
form of a lemma,** `notes/proposed-lemma-odd-fans.md`, on one foundation (a proposal, not adopted; two readers of its first form, a third
of the mended one). **For what steps 4 to 7 bring there is another,** `notes/proposed-lemma-short-walks.md` (a proposal, not adopted; two
readers of its first form, a third of sections 1 to 8 and 15 of the mended one, a fourth of sections 9 to 14, with the lists partly by
program only; the last corrections are unread): the 20 configurations of these steps, and 344 of step 3, in three parts, the first of
which stands alone.

- *Before any step:* compare (2.1), (3.3) and the definitions with the paper of RSST, once for all. And let someone read the passages that
  are unread since the last corrections (section 5).
- *What L021 and L021b change.* Steps 4 to 9 rest on (2.1), L021 and, for 8 and 9, L021b, besides the drafts named there; so does step 12.
  **So no step needs L007 or L008,** and (3.3) is needed only at 2, 3, 10 and 11, through L004. L013, which is in no step, still names
  L007 and L008. Without the two texts the ways of section 5 remain: section 9 of L010 for steps 4 and 5, L007 for 6 and 7, L007 and L008
  for 8 and 9. The steps, their order and what they bring are as before. Section 5 of L021 and of L021b names the passages that would
  change.
- *A choice at step 9.* By the strict column all the new lists here are above 60. If only that column counts, step 9 brings nothing.
- *L022, Theorems 1 to 6* are in no step, since after step 5 they bring nothing new. They are families in words, with at most 6 lemmas
  each. Theorems 5 and 6 need only L021 and could take the place of the lists for 38 and 12 at step 5; Theorems 2 and 3 are other proofs
  for 93 and 92. A second reader has gone through them by hand. Theorems 1 and 6 are wheels that were reported outside before. *L024,
  Theorems 1 to 5*, families in words with 1 to 17 lemmas, on L021, L021b and L022, bring nothing new either. For 392 Theorem 5 is the
  only proof in words, and could take the place of the list at step 9.
- *L013, L017 and the case tables of L014* are in no step: L013's best list for 567 is longer than that of L018, L017 proves the theorem
  of L020 with more cases (both have had two readers), and the tables of L014 are longer by List than the lists of steps 8 and 9 or, for
  26, than the candidate in L018.

## 7. How this page is made

`src/make_overview.py` reads the tables of the drafts, the csv files in `results/` and the index in `lemmas/README.md`; `python -m
src.make_overview check` fails if this page or `results/overview.csv` is out of date, and `python -m src.test_overview` damages tables and
compares the counts with the files of the lists. Typed by hand, in `results/overview_by_hand.csv`: the members of L009, L016, L017 and
L020, and the table of section 5 but for what is computed in it. Each has a quotation that has to stand in the section of the draft that
is named, and what it names has to occur in the quotation; that the remarks say the same is seen by reading only. The prose of this page
stands in the program: its numbers are mostly computed, its judgements are not. The proofs of the drafts are checked by their own
programs, not by this one.

*Corrected after one reading of the first version* (which confirmed its counts, dependencies and readers). (1) For Theorem T of L014 it
had the lower of two counts, so that this looked shorter for 107 and 108. (2) It did not say that no program checks section 9 of L010. (3)
It passed over the case tables of L014. (4) It called L009 "the shortest text", which it is not, and Theorem 1 of L019 "very short" at 28
thousand characters. (5) It left out earlier hand proofs for fans, and that some colour sets of L017 were left to a program. *Not taken
over:* that 12 is a member of Theorem A of L010; that asks for an even degree of the hub, and 12 has degree 5. *Later:* L023 is in, at
step 9; Franklin is credited for Fan2 with an even hub, no theorem of L019; steps 4 to 7 rest on L021, and 8 and 9 on L021b too; the
credit covers all drafts; L022 is in, with step 12, and L024 in the same step; the wheels of the outside repository are credited.
