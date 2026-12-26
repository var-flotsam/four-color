# Families with a free hub, reported in an outside repository

**Status:** draft. This note reports what another project states and what was tested of it here. It proves nothing about
any configuration, and nothing here is counted as coverage: that is decided in `lemmas/`. "Not found" never means "does
not exist". It was written before the draft [L019](draft-L019-rows-of-fives.md) and brought up to date with it on
2026-12-25; sections 1 to 3 are as they were, but for the last paragraph of section 3 and the words in section 2 on what was
computed twice.

*Reading.* One reader besides the writer has tested parts of this note and found no error in them: the numbers "reported
there" in the table of section 2, against the pages; the allowed words, the words left over and their fronts for HexTail and
for Heptagon with odd N, with a program of the reader's own; that the table of section 1 has 49 different configurations; and
that the list in section 4 has 20. The reader did not repeat the rest: in the table of section 2 our rounds, the column "with
helpers" and the rows of Fan3, HexFan and Heptagon with even N; the 113 merges; the 144 and 72 families; and that 24 of the
49 members had no proof before.

**Source and credit.** The public repository `github.com/jepatti/four-color` (J. Patti), commit c7883e4 of 2026-12-24,
MIT licence; its readme, `REFERENCES.md`, the pages `docs/families.html`, `fan-n2.html`, `fan-n3.html`, `heptagon.html`,
`hexagon-tail.html`, `hexagon-fan.html`, and in `lean/Families` and `lean/MoreFamilies` the readmes and the parts of the
source that give shapes and contractions. **All 17 families and all their reducers in this note come from there.**
Nothing of it was run or built here, and its proofs were not checked. What it states is called *reported there*.

## 1. What is reported there

A family has a vertex of free degree N, the *hub*, with a run of vertices of degree 5 (*fives*) round it that gets
longer as N grows; everything else is fixed. For 17 families the repository states one theorem each: *no member, for any
N from a stated size on, occurs in a minimal counterexample*, reported as checked by the Lean kernel. The method there:
contract some edges, read the ring as a word of a language that a finite automaton describes for all N at once, sort the
words into finitely many classes, and repair the classes that do not extend by Kempe swaps. A swap there may take
components of both colour pairs at once. Ours take one pair, so the two numbers of rounds may differ.

| Name there | Neighbours of the hub, then what lies behind them | Members among the 633 (N) |
|---|---|---|
| Fan2 (n−2 fan) | N−2 fives in a row | 1 (5) |
| Fan3 (n−3 fan) | N−3 fives | 2, 24, 324, 567, 622, 633 (6 to 11) |
| Heptagon | a seven, N−4 fives; two fives behind the seven | 24, 27, 113, 405 (5 to 8) |
| HexTail | a six, N−4 fives; behind the six a six, and a five that touches it and the first two fives | 8, 38, 344, 583 (6 to 9) |
| HexFan | a six, N−4 fives; a five behind the six | 2, 5, 27, 329, 572 (5 to 9) |
| F53 / F51 | two sixes, N−5 fives; a six and a five behind, the five at the first / second six | 7, 13, 53, 361 / 7, 14, 51, 360 (5 to 8) |
| F7 | a five, two sixes, N−6 fives; a five behind | 7, 37, 338 (6 to 8) |
| F12 | six, five, six, N−6 fives; a six and a five behind | 12, 48, 363 (6 to 8) |
| F19 / F21 | two sixes, N−5 fives; behind them two sixes and a five / three sixes | 19, 82, 383 / 21, 99, 396 (6 to 8) |
| F98 | five, two sixes, N−6 fives; three sixes behind | 21, 98, 395 (6 to 8) |
| F25 | a seven, N−4 fives; four fives behind | 25, 31, 115 (5 to 7) |
| F119 | seven, five, six, N−6 fives; two fives behind | 119, 421, 605 (7 to 9) |
| F324 / F326 / F327 | an eight, N−4 fives; behind the eight three fives / five fives / two fives and a six | 324, 329, 405 / 326, 333, 409 / 327, 340, 430 (5 to 7) |

*Earlier literature, as the repository gives it; none of these papers was opened here.* The n−2 fan for even n: Franklin
1922; Winn 1940 states the n−2 fan as known for every n > 7. The n−3 fan: Franklin 1922 for n = 6, Winn 1938 and
Chojnacki 1942 for n = 7, Chojnacki 1942 for n = 8, 9; for every n it is Conjecture 7.8(b) in the thesis of F. Bernhart
(1974).

## 2. What was tested here

By programs written for this purpose, which are not in the repository. Two things were compared: the numbers for HexFan
with N = 10 agree with those on the page there (22,144 ring colourings, 288, 202, 86, 6 rounds, on the whole ring), and
the steps behind the column "with helpers" were run through a second program. Later a reader's program found the same
allowed words, words left over and fronts left over for HexTail (both parities) and for Heptagon with odd N, at all sizes in
the table. The other numbers were computed once.

1. **Members.** Each family was built for hubs up to 13 and compared with the 633 as plane graphs with degrees, mirror
   images identified. The members are those of the table, for all 17 families. Together they are 49 configurations.
2. **The contractions are merges with added edges.** In the words of the draft [L012](draft-L012-added-edges.md):
   contracting the edges merges ring vertices, makes others adjacent, and in some families leaves a *small graph* of one
   to three inner vertices. For the 113 cases (17 families, both parities, hub at most 13) the merge is safe by Lemma C
   of L004, the conditions (a) and (b) of Lemma 1 of L012 hold, and the added edges can be drawn. This is a check for
   these sizes, not a proof for every size.
3. **Rounds.** For the first sizes of each family (ring at most 15, for some up to 17) it was computed which allowed
   words do not extend, and that swaps of one colour pair repair them, in how many rounds, if the hub block of the merge
   may never be left except to a word that extends.

Results for the five families with a page of their own (Fan2 is easier still and has only configuration 1). "Left over"
are the allowed words that do not extend. A *front* is the part of a word outside the run. "With helpers" counts the
fronts in a set of words that is closed under the steps used; it was found by a greedy search and is only an upper
bound. The rounds are of one colour pair; the last column has the numbers reported there.

| Family | N | Allowed words | Left over | Fronts left over / with helpers | Rounds | Reported there: classes, rounds |
|---|---|---|---|---|---|---|
| Fan3, even N | 8, 10, 12, 14 | 36, 108, 324, 972 | 16, 46, 130, 370 | 7 / 12 (from N = 10) | 5, 6, 6, 6 | 70, 6 |
| Fan3, odd N | 11, 13 | 216, 648 | 131, 395 | 52 / 109 (N = 13) | 10, 10 | 521, 8 |
| Heptagon, odd N | 7, 9, 11, 13 | 54, 162, 486, 1458 | 26, 74, 206, 578 | 12 / 14 | 3, 4, 4, 4 | 110, 3 |
| Heptagon, even N | 8, 10, 12 | 144, 432, 1296 | 14, 28, 56 | 7 / 209 (N = 10) | 6, 17, some words never | 945, 18 |
| HexTail, even N | 8, 10, 12, 14 | 72, 216, 648, 1944 | 2, 4, 8, 16 | **1 / 5** | 3, 3, 3, 3 | 27, 3 |
| HexTail, odd N | 9, 11, 13, 15 | 108, 324, 972, 2916 | 26, 68, 176, 464 | 13 / 24 (N = 11, 13) | 4, 5, 5, 5 | 104, 4 |
| HexFan, even N | 8, 10, 12, 14 | 96, 288, 864, 2592 | 30, 86, 246, 710 | 12 / 28 (N = 12) | 7, 7, 7, 7 | 183, 6 |
| HexFan, odd N | 7, 9, 11 | 48, 144, 432 | 9, 19, 39 | 5 / 43 (N = 9) | 6, 15, some words never | 236, 11 |

"Some words never" means: not inside this set of words. If the first position of the run may differ, all words of these
sizes fall (Heptagon, N = 10, 12: 7 and 9 rounds; HexFan, N = 9, 11, 13: 6, 8, 8). This contradicts nothing reported
there.

## 3. The reducers of the three families that look best for a proof by hand

Ring numbering: 1, 2, 3 are the ring neighbours of the hub, 1 next to the last five of the run; the numbers go on along
the end piece and then along the run to r, which is next to 1. The ring size is N + 2 for HexTail and N + 3 for
Heptagon.

| Family | Merge | Added edges |
|---|---|---|
| HexTail, even N | {4, 8, 10, …, r} | 2–4, 4–6 |
| Heptagon, odd N | {3, 5, 7}, {8, 10, …, r} | 2–8 |
| HexTail, odd N | {3, 5, 7}, {9, 11, …, r} | 2–9, 3–9 |

*(As it was before L019, which now has proofs for all three.)* For HexTail with even N the words that are left over are
exactly these, for N = 8, 10, 12, 14: positions 1 to 8 are b c d a c d b a, all even positions from 8 on are a, and each
odd position from 9 on is c or d. They need three rounds and four families of helpers. Theorem 1 of L019 is this
argument, for every even N, and Theorems 2 and 3 there treat the other two families with the same reducers.

## 4. What follows for this project

- **Four of the 17 families have proofs in our drafts now.** [L019](draft-L019-rows-of-fives.md): HexTail for every N ≥
  6, Heptagon for every N ≥ 5 but 6, HexFan for every N ≥ 6, and Fan2 for every odd N ≥ 5. HexTail with even N is a
  proof in words, the others are tables that programs have checked. The reducers for HexFan and for Heptagon with even N
  are not those of the outside repository.
- **Nothing here changes the coverage.** A machine-checked statement of another project is not a proof that a reader can
  follow, and it was not checked here.
- **The n−3 fan (Fan3) is in our drafts too.** Theorem O of the draft [L016](draft-L016-odd-fans.md) treats every even
  N, by hand, and the draft [L017](draft-L017-even-fans.md) every odd N ≥ 11, by cases that programs have checked, both
  with the reducers that are also used there; N = 7 and 9 have lists.
- **The statement of `notes/families.md` has an addition.** Its section 3 counts 74 families with a run that gets longer
  and at least three members. It asks that both neighbours of the new vertex lie in K. Families whose run ends at a ring
  vertex are left out; with them there are 144 with members of consecutive hub sizes. 72 of these 144 have both
  neighbours in K; the other 2 of the 74 are (13, 54, 590) and (112, 404, 631), where a size between two members is
  missing. HexFan begins with 2 and not with 5. The page there lists 153 families; the difference is explained by 3 with
  a size missing and 6 that use configurations outside the 633.
- **A family proof has no list**, so it has no value in the columns List and Word by word of L012. It has to be judged
  by the number of its lemmas and cases.
- **Few new members.** Before L017 and L019, 24 of the 49 members had neither an adopted proof nor, in the drafts of
  this repository, a proof in words or a list of at most 60 by the column "List". L017 has a proof for 633, L019 for
  405, 572 and 583. The other 20 are 13, 37, 51, 53, 98, 115, 119, 326, 327, 333, 338, 340, 360, 361, 363, 395, 409,
  421, 430, 605. (Some of them have longer lists. This was counted before the draft
  [L018](draft-L018-ring-11-and-shorter.md), which has lists within 60 by the first count for 326 and 583, and candidates for
  others.)
- **Not tried for a table:** F53, F51, F7, F12, F19, F25, F324, F326 and F327. What was tried for F21, F98 and F119
  stands in section 10 of L019.
- **If a reducer with a small graph is to be used,** Lemma 1 of L012, or Lemma M of L019, has to be extended first. *By
  hand, not reviewed:* the proof should carry over, because the new vertices lie in the same disc, make no loop, and
  leave the graph smaller than the minimal counterexample. The reducers of section 3 have no small graph.
- **If one of these theorems is published here,** the outside repository has to be named, for the statement and, where
  it is the same, for the reducer. L016, L017 and L019 do so.

## 5. Wheels of sixes and fives, outside the 17 families

*(Added on 2026-12-25, after a reader of the draft [L022](draft-L022-more-rows-of-fives.md) had found that this was
missing. An independent reader has compared this section with the pages of the repository and the five members with the
633, and found it right.)* The same repository has theorems on wheels, a hub with all its neighbours and nothing behind
them, where every neighbour is a six or a five. A *run* is a longest row of fives round the hub. The first four are for
every size of the hub and are reported as checked by the Lean kernel (`lean/Extras/Wheels`; the table is that of
`lean/Extras/README.md`, the remarks on history are from there and from `docs/lemmas.html`).

| Name there | Neighbours of the hub | Credited there to | Here |
|---|---|---|---|
| `Wheels.reducible_pair` | sixes and pairs of fives in any order, at least one pair | Franklin 1922: one pair, even hub; he said that the odd case "could easily" be shown. No earlier proof known there of the odd case for every order | [L009](draft-L009-wheels.md); Theorem 1 of L022; Theorem 1 of [L024](draft-L024-hub-takes-the-label.md) |
| `Wheels.reducible_one` | the same and one more five, so that just one run is odd | Winn 1938 for an even hub; the odd hub is their own as far as they know | even hub: Theorem A of [L010](draft-L010-merge-and-walk.md); odd hub, two sixes on each side of the single five and then a run of 2m fives: Theorem 6 of L022 |
| `Wheels.reducible_six` | an even number of sixes | Birkhoff 1913 | L009 |
| `Wheels.reducible_twoSix` | two sixes between two odd runs | Winn 1938 | – |
| `Wheels.Single.reducible` | three or more sixes, two or more odd runs, at most 14 ring vertices: 54 wheels | – | – |

`lean/Bernhart` has further classes with two or more odd runs, and seven and nine sixes. For one pair and otherwise sixes
(`FCT.Map.no_franklin_wheel`) there is also a proof by hand: merge, give every neighbour of the hub its list of two
colours, colour the circuit unless it is odd and all lists are equal, and settle that case by one Kempe step. That is
the idea of the proofs of L009 and of Theorem 1 of L022.

*Members among the 633.* Exactly five of the 633 are wheels with sixes and fives only (found with a few lines of program,
which are not in the repository): 8, 19 and 100 without an odd run, 12 and 21 with one. So all five are special cases of
the first two theorems. 8, 12, 19 and 21 also belong to families of section 1; 100 does not.

That the theorems there contain ours was seen by comparing the statements. Nothing of them was built or judged here.
