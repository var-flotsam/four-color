# Briefs for cloud sessions

> **Open (2026-12-28).** The rules below let a cloud session read the public GitHub
> repository when its prompt gives the address. A cloud session wrote that; the
> collaborator has not confirmed it. Until then `CLAUDE.md` stands: the bundle is the source.

Written 2026-12-15; briefs added until 2026-12-18; the rules and the two
prompts below revised 2026-12-23.

**State.** Briefs 1 to 7 have come back and are merged. Patches `brief-8`
(2026-12-21), `brief-9` (2026-12-22) and `brief-10` (2026-12-23) also came back
and are merged; for them the cloud session chose the work itself and no brief
was written. Their notes: `notes/cloud-exact-z-small-rings.md`,
`notes/cloud-ring13-runnable.md`, `notes/cloud-brief-10-integration.md`. No
written brief is open. The ring-13 batch (exact forced-zero sets) is
complete: 194 of 194 configurations, each file accepted by both checkers (156
of them on the workers' machines only), see "Ring 13 as a whole" in
`notes/cloud-witness-ring13.md`. `brief-14` (2026-12-24) adds a draft lemma
(`notes/draft-L007-merge-then-chains.md`), its checker and certificates, and a
negative result (`notes/cloud-transfer.md`); neither is counted as coverage.
`brief-16` (2026-12-24, no brief was written) adds a second draft
(`notes/draft-L008-parts.md`): lemmas about parts of a configuration, a library
of 20 of them and proofs that use it, with a checker (`src/check_part_lemmas.py`).
On 264 configurations of rings 7 to 12 the lines fall by 23 % and the
comparisons by 17 % against the older proofs, but only by 19 % and 15 % against
a control from the same search without lemmas; the large proofs stay large. The
revised proofs were read once more and mended; the last repairs have had no
second reader, and nothing is counted as coverage.
Briefs 1 to 7 are kept below as the record of what was
asked; where they differ from the rules here, the rules here are the current
ones.

`brief-15` (2026-12-24) continues `brief-14`. The merge-and-chain certificates now
reach all ring sizes, 6 to 14: each of the 633 configurations has one that
`src/check_merge_chains.py` accepts. 149 are in `results/merge_chains/`, the other
484 (rings 12 to 14) in `merge-chains-rings-12-14.zip`, which came with the patch. A
search that also tries contracts other than RSST's made many long proofs shorter, but
it brought no further configuration of ring size 6 to 13 down to 128, 200, 300 or
500 lines or fewer. The certificates of ring size 14 from before that search are in
`merge-chains-ring-14-before.zip`, only so that the comparison can be counted again.
The numbers, and what was not searched, are in the draft
(`notes/draft-L007-merge-then-chains.md`). These are certificates, not coverage: all
633 configurations are known to be reducible, and coverage is decided in `lemmas/`.

`brief-17` (2026-12-24, no brief was written) adds two drafts with proofs in words
instead of certificates. `notes/draft-L009-wheels.md` proves a family of wheels, for
every degree of the hub; 8, 19 and 100 are members (`src/check_wheels.py`).
`notes/draft-L010-merge-and-walk.md` treats 14 configurations: 21, 82, 92 and 93 in
words, and 12, 24, 27, 38, 45, 46, 48, 344, 350 and 383 in words plus a list of 9 to
38 lines (`src/check_merge_walk.py`, `results/merge_walk/`). Two of its theorems hold
for every even degree of the hub. `results/merge_walk_ranking.csv` ranks merges for
the 496 configurations of ring size up to 13, as a help for choosing the next ones.
`notes/families.md` records the search for other families, which found no further
proof. `results/part_lemmas_shorter/` has 143 proofs in the form of the draft L008 from a
longer search, 107 of them shorter than before (`src/check_shorter_proofs.py`).
L010 rests on the draft L007 or, by its section 9, on two facts of L009. Each draft
was read by at least one second reader; what was changed after that is named in the
drafts. L009 and L010 are drafts, and nothing in them is counted as coverage.

`brief-18` (2026-12-24, no brief was written) adds the draft `notes/draft-L011-hubs.md`,
with three more theorems in words and no list, on configurations with a *hub* (a vertex of
K that sees no ring vertex). They prove 105 (until then a candidate of L010, with a list
of 55 lines), 107 and 108 together, and 396, the last three of ring size 13. Two of the
theorems hold for every hub degree that is even and large enough; for long rows that rests
on the text alone. `src/check_hubs.py` and `src/test_hubs.py` check the steps.
`results/hubs.csv` lists the 140 configurations with a hub, with the merge that did best
in a scan. The draft also keeps the candidates and the dead ends. It rests on L007 as L010
does, two readers have gone through it, and it is not adopted: nothing in it is counted
as coverage.

`brief-19` (2026-12-24, no brief was written) adds the draft `notes/draft-L012-added-edges.md`,
with hand proofs of 18 configurations, among them nine of ring size at most 9: 3, 4, 6, 7, 24,
25, 27, 38 and 324. New edges may be drawn across the disc along with a merge, and 35 lemmas
on small parts are used again and again. Five of the proofs (24, 45, 48, 349, 350) are in
words, the others are short lists in `results/added_edges/`. For 26, 134, 236, 390 and 567
there are only candidates. The draft prints two counts of what a reader has to check; by the
stricter one only seven of the lists stay within 60. `src/check_added_edges.py` and
`src/test_added_edges.py` check the steps. It rests on L007 as L010 does and also on the
draft L008; two readers have gone through an earlier version and a third through this one, and
it is not adopted: nothing in it is counted as coverage.

`brief-20` (2026-12-25, no brief was written) adds the draft `notes/draft-L013-fans.md` on a
vertex with a path of k fives around it; 2, 24, 324, 567, 622 and 633 are k = 3, ..., 8. For
every k it proves by hand that all proper non-crossing merges are safe, and gives a merge with
added edges that leaves 2^m words, m = (k - 1)/2 rounded down. That these words can be refuted
for every k is not proved. 567, until then a candidate of L012, gets a list with 60 things to
check; word by word it is 96, so it is within the limit by the first count only. For 26 (77,
word by word 91) and 622 (106, word by word 154) there are only candidates, and
for 633 no list is kept.
The lists are `results/added_edges/L013-*.txt`; `src/check_fans.py` and `src/test_fans.py`
check the steps. It rests on L012 and what that rests on; two readers have gone through earlier
versions and a third through the one in the repository, and it is not adopted: nothing in it is
counted as coverage.

`brief-21` (2026-12-25, no brief was written) adds the draft
`notes/draft-L014-two-fronts-and-tables.md`. Its Theorem T proves nine configurations with a
hub in words (45, 46, 70, 71, 72, 92, 93, 107, 108); 70, 71 and 72 were only candidates
before. For seven configurations without a hub (26 of ring size 9 and 14, 30, 31, 113, 325, 326
of ring size 10) it has case tables, and for nine more candidates (11 and 33 among them, which
an earlier version called results), all in `results/case_tables/`. The seven tables stay within
60 things to check only by a kind count; by the two counts of L012 none does.
`src/check_two_fronts.py` and `src/check_case_tables.py` check the steps. The draft rests on
L010 and L012, three readers have gone through it, the last before the latest corrections, and
it is not adopted: nothing in it is counted as coverage.

`brief-22` (2026-12-25, no brief was written) adds the draft `notes/draft-L015-ring-10.md`.
It has a hand proof in tables for 30 of the 31 configurations of ring size 10, all but 36,
in `results/case_steps/`. By the column "List" of L012 eleven of them have at most 60 things
to check (14, 19, 30, 31, 45, 46, 48, 77, 113, 329, 344), by "Word by word" three (19, 48,
77); the other 19 are candidates there (567 has a list in L013 with 60 by "List" and 96 by
"Word by word"). For 36 there is no proof. The draft says what cannot give one with these
rules: merges on the ring of 36 with added edges, if the safety of the merge and the
conditions (a) and (b) of Lemma 1 of L012 are shown by the tests C1, C3 and C4 of Lemma C or
because vertices are neighbours on the ring. Other proofs of 36 are not excluded.
`src/check_case_steps.py` and `src/test_case_steps.py` check the steps. The same brief adds
section 8 to `notes/draft-L013-fans.md`: for a vertex with a path of k fives around it, k
odd, half of the words of Theorem U there are not in S (Theorem B), and the other half leads
to two families of words that are open. No configuration is settled by it.
`src/fans_theorem_b.py` follows the proofs up to k = 13. Two readers have gone through
earlier versions of both texts and a third through those in the repository, before the
latest corrections. Neither is adopted: nothing in them is counted as coverage.

`brief-23` (2026-12-25, no brief was written) adds the draft `notes/draft-L016-odd-fans.md`:
for every odd k >= 3 a vertex with a path of k fives around it is not in a minimal
counterexample. It is a hand proof for the whole family, with 2, 324 and 622 among its
members; 622 was only a candidate before (L013, a list with 106 by "List" and 154 by "Word by
word"). A proof in words has no list, so it has no value in either column of L012. The draft
can be read alone: it quotes one statement of RSST, (2.1), and proves the rest, also the
special cases of Lemma F of L013, Lemma 1 of L012 and rule (S3) of L010 that it needs. The
open families Qx and Qd of L013 are no longer needed for odd k. For all even k together
nothing is proved there (see `brief-24`). The statement (for all k) and the reducer are not new: the public repository
github.com/jepatti/four-color reports a proof checked by Lean, which was not built or read here.
`src/check_odd_fans.py` follows the finite steps for odd k up to 13 (larger k as an option), and
`src/test_odd_fans.py` has second ways and damage tests. Two readers have gone through an
earlier version of the lemmas and a third through the whole draft; the corrections made
after that have been read by nobody else. The programs do not read the prose of the draft, so
a false change there is accepted (section 9). It is not adopted: nothing in it is counted as coverage.

`brief-24` (2026-12-25, no brief was written) adds the draft `notes/draft-L017-even-fans.md`:
for every even k >= 8 a vertex with a path of k fives around it is not in a minimal
counterexample. 633 is the member k = 8; until now it had only a machine check. The lemmas are
hand proofs for all k. The main step is a proof by cases, 113 rows with 476 swaps that are the
same for every k; a search program found them, programs check them, and no person has followed
all of them. The swaps are in `results/even_fans/cases.txt`. This is one proof for a whole
family, so there is no list and no value in either column of L012. The draft uses only section 1
and Lemmas 1 and 3 of L016 and proves its reducer directly. With L016 (odd k) and the lists for
24 (L012: 20 by "List", 39 by "Word by word") and 567 (L013: 60 and 96) every k >= 3 is treated;
all four are drafts. The statement and the reducer are not new, see the paragraph on `brief-23`.
`src/check_even_fans.py` checks the rows for k = 8 to 14 (larger k as an option) and once without
any k; `src/test_even_fans.py` has second ways and damage tests. One reader besides the writer
has gone through an earlier version; the proof of the reducer, the renamings in the list of
swaps, most of the examples and the section on all fans have been read by nobody else. It is not
adopted: nothing in it is counted as coverage.

`brief-25` (2026-12-25, no brief was written) adds the draft
`notes/draft-L018-ring-11-and-shorter.md`. By the column "List" of L012 it has derivations with
at most 60 things to check for 12 of the 81 configurations of ring size 11 (21, 71, 72, 82, 105,
134, 202, 349, 350, 355, 368, 583) and new, shorter ones for six of ring size 10 (14, 31, 325, 326,
329, 567). By "Word by word" none of these is within 60, and for ring size 11 a hand proof shows
that no merge with added edges can be. Together with L012 to L015, 14 of the 31 configurations of
ring size 10 are within 60 by "List" and three (19, 48, 77) by "Word by word"; an earlier version of
this entry said six and none. For 67 more of ring size 11 there are candidates that are too long; only
the ten with at most 100 by "List" are in the repository, in `results/case_steps_11/`, the
others only with reducer and counts in `results/case_steps_11.csv`. For 116 and 334 there is
none, and the draft says which means cannot give one. 26 stays a candidate (67 by "List", 78 by
"Word by word"). 622 is only a candidate there, but L016 proves it by hand with all odd fans.
`src/check_ring11.py` and `src/test_ring11.py` check the steps. Readers have gone through the
two texts from which the draft was made, and one more through the draft itself; the corrections
after that have been read by nobody else. It is not adopted: nothing in it is counted as coverage.

`brief-26` (2026-12-25, no brief was written) adds the draft `notes/draft-L019-rows-of-fives.md`:
four families with a hub of any degree N, a fixed end piece and a row of fives are not in a
minimal counterexample: HexTail for every N >= 6, Heptagon for every N >= 5 but 6, HexFan for
every N >= 6, and Fan2 for every odd N >= 5. Members among the 633 are 1, 5, 8, 24, 27, 38, 113,
329, 344, 405, 572 and 583. Only HexTail with even N (8 and 344) has a proof in words. The other
six theorems are tables of lemmas, the same for every size; a search program found them, programs
check them, and no person has gone through them as a whole. The one for 405 has 171 lemmas. The
tables are in `results/row_families/`. There are no lists, so there is no value in either column of
L012. The draft uses the section on Lemma C of the adopted L004 and section 3 of L016; the merges are
proved safe by one direct contraction. The statements are not new, nor are the reducers of four of the
seven theorems: they are from the public repository github.com/jepatti/four-color, whose proofs were
not built here. `notes/outside-families.md` says what is reported there. `src/check_row_families.py`
checks the tables without a size and the merges for m = 0 to 3; `src/test_row_families.py` has second
ways on the configurations themselves and damage tests. One reader besides the writer has gone
through an earlier version and another through this one, by hand Theorems 0 and 1, the general lemmas
and about half of the tables of Theorems 2 and 3; the corrections after that have been read by nobody
else. It is not adopted: nothing in it is counted as coverage.

`brief-27` (2026-12-25, no brief was written) adds the draft
`notes/draft-L020-even-fans-second-proof.md`: a second proof that for every even k >= 8 a vertex
with a path of k fives around it is not in a minimal counterexample. The statement is that of L017
and is not new, see the paragraph on `brief-23`; the reducer and the cases are others. One theorem
in words says that some ends of the ring are bad whatever the other end is. A hand proof with a
table shows that the reducer leaves 33 fronts. The main step is again a proof by cases, 34 rows,
written out in 264 lines, that are the same for every k (L017: 113 rows and 476 lines; the factor is
1.4 to 2.0, depending on what is counted); a search program found them, programs check them without
a bound on k, and no person has followed all of them. The swaps are in
`results/even_fans/second-proof-cases.txt`. There is no list, so there is no value in either column
of L012. The draft uses only section 1 and Lemmas 1 and 3 of L016; its reducer is proved by one
direct contraction, so L012 and L013 are not needed. The heads of L016 and L017 name it and
recommend it for reading, because it is shorter and every swap has one definite result.
`src/check_even_fans_second.py` checks the cases for all k; `src/test_even_fans_second.py` goes
through explicit words for k = 8 to 14 (18 as an option) with other code and has damage tests. One
reader besides the writer has gone through an earlier version with 358 lines; of its 193 families 64
were repeated or not needed and are left out. A second reader has gone through the text, with all
lemmas, Theorem 1 and 15 of the 34 rows by hand, and refuted nothing that the theorem needs; a false
reason in the list, a wrong count and a false claim about the program were mended, and that has been
read by nobody else. It is not adopted: nothing in it is counted as coverage.

`brief-28` (2026-12-25, no brief was written) adds `notes/proposed-lemma-odd-fans.md`, a text in the
form of the files in `lemmas/` that the collaborator could move there. It has Theorem O of L016 (a hub
with an odd number k >= 3 of fives; 2, 324, 622) and Theorem 1 of L019 (HexTail with an even hub; 8,
344), with one foundation for both, the case k = 3 in full, and without the history of the search.
The statements and the reducers are not new, see the paragraphs on `brief-23` and `brief-26`. The proof
is that of the drafts in another arrangement, with fewer cases in two lemmas; its section "Record" lists what
differs. `src/check_proposed_lemmas.py` reads the lemmas and tables from the text and follows them on
the matrices of the RSST file for the five configurations, for all sizes up to 17 ring vertices, and
with a second proof for every size; `src/test_proposed_lemmas.py` has second ways and damage tests.
Two readers went through its first form and refuted nothing. After their reports one ambiguous case
(two blocks or one), a condition of two lemmas and some explanations were mended, Theorem B was stated by
lists of neighbours, and the text was put in two parts, one for each theorem, with configuration 8 in
full. Nobody but the writer has read that. **It is a proposal: nothing in it is adopted or
counted as coverage.** Its last section says what adopting it would take. The page
`notes/overview-of-proofs.md` names it at steps 1 and 3 of its proposal for an order, and a credit
to Franklin there is mended.

`brief-29` (2026-12-25, no brief was written) adds the draft `notes/draft-L021-one-foundation.md`: six
lemmas that give the drafts L010, L011 and Theorem T of L014 one foundation, RSST's (2.1), in place of
L007, L009, L004 and (3.3). The contraction and the Kempe steps with patterns are classical and no
novelty is claimed. New against our drafts is that two ring vertices may have the same image in the
minimal counterexample; for 70, 93, 107 and 108 this cannot be excluded by (2.1) alone. The three drafts
are not changed but for a pointer each; section 5 of L021 names the paragraphs that would change on
adoption. `src/check_foundation.py` (with `src/foundation.py`) checks the finite steps,
`src/test_foundation.py` damages them. Two readers, the first for an earlier wording, went through the
lemmas and refuted nothing; the corrections made after the second (record at the end of L021) have been
read by nobody but the writer. In the proposal for an order in `notes/overview-of-proofs.md`, steps 4 to
7 now need L021 and no longer L007, L009 or L004. The lemma number proposed in
`notes/proposed-lemma-odd-fans.md` became L022.

It also puts a shorter table for Theorem 3 (Heptagon, odd hub) into the draft L019: 20 lemmas with 42
lines and 67 results in place of 23, 51 and 83. That is about a fifth less (by signs a sixth), and the kind of work is the same.
The old table is `results/row_families/heptagon-odd-first-table.txt`; both are checked. For Theorems 2, 4
and 5 the same search gave nothing that is really less to read, and nothing was replaced. A reader has gone
through 14 of the 20 lemmas of the new table by hand and refuted nothing. Nothing here is adopted or
counted as coverage.

`brief-30` (2026-12-25, no brief was written) adds the draft `notes/draft-L021b-foundation-for-lists.md`,
the continuation of L021: Lemmas 7 to 12 on merges with added edges, parts, Rules P and R, places,
symmetries, case steps and tables of sides. With them every list with at most 60 things to check by the
column List in L012, L015 and L018 (57 files, 36 configurations) and the case tables of L014 rest on L021,
L021b and their own lines, so on RSST's (2.1), and no longer on L004, L007, L008 and (3.3). No list and no
line of one is changed. The statements are those of the earlier drafts, and no novelty is claimed. For 324
and for one of the two reducers of 325 the contraction of L021 has no sets of vertices to work with; a
second lemma, with a drawing, covers them. L012, L014, L015, L018 and L021 are not changed but for
pointers; section 5 of L021b has tables of the passages that would change on adoption, and of those that
can stay. `src/check_foundation_lists.py` (with `src/foundation_lists.py`) checks the finite conditions,
every line of these lists and the quotations of section 5; `src/test_foundation_lists.py` damages them. Two
readers, one after the other, have gone through the proofs and refuted nothing. The eight corrections made
after the first, one of them for a gap in the proof of Lemma 7, were read by the second; the five made after
the second, one of them in section 5 of L021 on the word "safe", have been read by nobody but the writer. In the proposal for an order in
`notes/overview-of-proofs.md`, steps 8 and 9 now need L021b, and no step needs L007 or L008. L012's section
4 (proofs in words) and the draft L013 were not gone through again for this. Nothing here is adopted or
counted as coverage.

It also adds the draft `notes/draft-L022-more-rows-of-fives.md`: families with a hub and a row of fives
that may lie between any two vertices, each for every size, on L021 and L021b. Theorems 1 to 6 are
written out in words with 0 to 6 lemmas each (members 8, 12, 19, 38, 77, 92, 93, all of which had a
proof before). Theorems 7 to 20 are long tables in `results/row_families/` (38 to 195 lemmas, 1601
together) for 17 members that had no short proof, among them 220, 366, 385, 386, 409, 491 and 492, which
had only the long lists for a program. (Six of these tables have since given way to shorter ones of L024,
see `brief-32`; Theorems 12 to 19 are left.) Nobody has followed the long tables. The finding is that short
tables came out only for members that have a short proof already. Two of the families, F12 and F326, and
the members 13, 333, 363 and 409 were reported earlier by the public repository
`github.com/jepatti/four-color`, and so were Theorems 1 and 6 as a whole, as cases of its theorems on wheels
(with the idea of the proof of Theorem 1). The same holds for L009 and for Theorem A of L010; the credit is
in these drafts and in section 5 of `notes/outside-families.md` now. `src/check_more_rows.py` checks the tables without a size and that the
draft has the same text; `src/test_more_rows.py` tries them on the configurations up to ring 17 (at
random up to 21) and damages them. Two readers, the first for an earlier form, refuted nothing; the second
read the general sections and Theorems 1 to 6 by hand. The seven corrections after that have been read by
nobody but the writer. Of the 64 statements that were found, 41 are only named, and no program here checks them.
Tables for further families may follow. In `notes/overview-of-proofs.md` the long tables are the new
step 12. Nothing here is adopted or counted as coverage.

`brief-31` (2026-12-25, no brief was written) adds `notes/proposed-lemma-short-walks.md`, a second
text in the form of the files in `lemmas/`. It has Lemmas 1 to 6 of L021 and proofs of the 21
configurations that L010, L011 and Theorem T of L014 settle, and rests on RSST's (2.1) alone. It has
three parts: the foundation with configuration 21 in full and Theorem T (ten configurations; this
part stands alone), Theorems E and G of L011 (105, 396), and nine configurations with a rule and a
list each. None of the 21 is covered now. If it were adopted, coverage would be 17 with Part I, 28
with all three, and 30 with the proposal of `brief-28` as well. The theorems are those of the drafts
and no novelty is claimed; the credit is in its section "Record", which also lists what differs: one
lemma settles most pairs of the merges, Theorems A and B of L010 give way to a rule and a list for
each of 12, 21, 38 and 82, and some lists are new. `src/check_proposed_walks.py` reads the tables
and lists from the text and follows them for the 21 on the matrices of the RSST file, and for all
rows of units up to 13 ring vertices (tried once up to 15); `src/test_proposed_walks.py` has second
ways and damage tests. The general proofs, and the prose, are read by no program. Two readers have gone through the
first form, one by hand as a student, one with programs of his own to refute it; neither found a
false step. The text was then mended: pictures (one lacked an edge) that the program now compares
with the tables, a table that says which split to take, one meaning for each letter, the credit for
12 and 21, places of the fans and tail families in the lists, and tests for three conditions of the
checker that no test had covered. Its section "Corrected after two readings" has the list. Nobody
but the writer has read the mended form. **It is a proposal: nothing in it is adopted or counted as
coverage.** Its last section says what adopting it would take; only moving the file was tried, on a
copy. The page
`notes/overview-of-proofs.md` names it at its proposal for an order.

`brief-31b` (2026-12-26, no brief was written) mends the two proposals of `brief-28` and `brief-31` and the
drafts they lean on, after two more independent readings. One reader went through sections 1 to 8 and 15
of `notes/proposed-lemma-short-walks.md`; the other through `notes/proposed-lemma-odd-fans.md`, two
passages each of L021b and L022, and section 5 of `notes/outside-families.md`. Neither found a false
theorem, lemma, table entry or line of a list. Each finding was tested before anything was changed. Wrong
were the pictures of Lemma 2 and Lemma 5 in the text on short walks, that of Lemma 2 also in L021, which
showed two vertices on the same side of a circuit that the lemmas put on different sides; a sentence in
the proof of Lemma 4 (there and in L021) that allowed a tree with vertices outside the set that is
contracted; where case B1 leads; a sentence of L022 on the crossing test; and the steps for an adoption of
the text on odd fans, which held only if it is adopted first. The rest are wordings; the mirror image is
now named before Lemma 1 (there and in L021) and in "appears" in the text on odd fans and in L009. The
special word of HexTail there is (S2′) now and no longer (S3). Each text with a record says there what was
mended; nobody but the writer has read these corrections. No table, list or theorem is changed, and
nothing is adopted or counted as coverage. Out of date since: the last sentence of the first paragraph on
`brief-29` above (the proposal on odd fans names no number for a lemma any more), and in
`notes/overview-of-proofs.md` the remarks (of the two proposals the page names the new readers since `brief-32`) that the last corrections of L021b and L022 are unread (Lemma 7, (P2) and
n + 3 have been read since). Out of date in the same way are above: in `brief-28` "Nobody but the writer
has read that", in `brief-31` "Nobody but the writer has read the mended form", and in `brief-30` what is
said of the corrections made last in L021b and L022.

`brief-32` (2026-12-25, no brief was written) adds the draft `notes/draft-L023-ring-12.md`: derivations at
ring size 12 with merges, added edges, tables of sides and case steps, on L021 and L021b. 12 of the 175
configurations of this ring size have one with at most 60 things to check by the column List: 92, 93, 99,
100, 109, 177, 236, 383, 390, 391, 392 and 393. For 109, 177, 236, 390, 391, 392 and 393 it is the first
within the limit in these drafts; 391 and 393 are exactly at 60. None is within 60 by Word by word, and a
hand proof shows that none can be with one merge and added edges. Seven more are candidates (69, 98, 176,
375, 376, 491, 508). For 13 configurations no merge with added edges can lead to a proof by the rules used.
The draft also ranks all 175 by the fewest allowed words that do not extend; that these are the fewest rests
on two enumerations that are not in the repository. 99, 100 and 383 were reported earlier by the public
repository `github.com/jepatti/four-color`, and so were 98, 360, 361, 409, 421, 430 and 633, which have no
short list here. The files are in `results/case_steps_12/` and `results/case_steps_12.csv`;
`src/check_ring12.py` checks them and the text, `src/test_ring12.py` follows them a second way and damages
them, and `src/check_foundation_lists.py` now covers them too. Two readers, the first for an earlier form,
went through all derivations with separate programs and refuted no derivation and no count; the second also
followed those of 109 and 236 by pencil, and nobody has followed the other ten so. The corrections after
that have been read by nobody but the writer. In `notes/overview-of-proofs.md` the seven join
step 9; the order of the steps is the same. A second search at this ring size, with places and Rule R, has
ended since: it shortened 236 and found no other configuration within the limit (see `brief-34`). Nothing
here is adopted or counted as coverage.

It also adds the draft `notes/draft-L024-hub-takes-the-label.md`, a continuation of L022 with two new
means: the hub may take the colour that all labels have (case R_L, with a hand proof), and a line may swap
blocks of both types. Theorems 1 to 5 are in words, each for every size (members 8, 45, 349, 350 and 392,
with 1 to 17 lemmas); for 392 it is the first proof in words. Theorems 6 to 19 are long tables in
`results/row_families/` (21 to 183 lemmas, 1078 together). For 94, 173, 174, 367, 482 and 485 there were
only long lists for a program before; those for 78, 130, 220, 363, 491 and 492 take the place of longer
tables of L022, those for 366 and 572 stand beside older ones. Of the 28 statements that were found nine
are only named, and no program here checks them. The statement of Theorem 1 (a wheel) and the families of
363 (F12) and 572 (HexFan) were reported earlier by `github.com/jepatti/four-color`, and so was the idea of
swapping both types. `src/check_hub_label.py`, on the extended `src/check_more_rows.py`, checks the tables
without a size and the text; `src/test_hub_label.py` tries them on the configurations up to ring 16 (at
random up to 20), compares the crossing test with all patterns and damages everything. Two readers refuted
no theorem and no table. The first, for an earlier form, found a hole in the crossing test, which is mended;
the second read sections 1 to 3 and the lemmas of Theorems 1 to 5 by hand. The small corrections after that
have been read by nobody but the writer, and nobody has followed a long table. In `notes/overview-of-proofs.md` the tables join step 12. Nothing here is adopted or counted as
coverage.

`brief-34` (2026-12-28, no brief was written) adds section 11 to `notes/draft-L023-ring-12.md`: the result
of a second search, with places, Rule R, case steps, parts and tables of sides together. Four derivations
are shorter by List than before: 236 (56 / 201, before 58 / 202), 326 (51 / 106, before 53 / 107), 368 (53 /
148, before 60 / 154) and 567 (57 / 93, before 59 / 93). No configuration is new within 60. The files are in
`results/case_steps_second/`; `notes/draft-L018-ring-11-and-shorter.md` points to them. The section ties
each form of line to Lemma 10 of L021b. `src/check_second_search.py` with `src/second_lists.py` checks the
files and the section, `src/test_second_search.py` follows them a second way and damages them, and
`src/check_foundation_lists.py` covers them as a third group, counted apart. Two readers each went through
the four with separate programs and refuted no line and no count; 567 was followed by pencil, 368 for the
most part, 236 and 326 not. The second reader also read the section and most of the programs. He found that
the section claimed too much: of the 84 configurations of ring sizes 9 to 11 with lists above 60 the search
left out 56, and the checker did not notice a useless row of paths. Both are mended; the corrections have
been read by nobody but the writer. For 17 candidates above 60 the section has only the counts of shorter
derivations: their texts are not in the repository, and nothing here checks them. The same holds for the
totals of the search where it gave no gain. The search failed a test at ring size 12, so these totals do not
show that 60 is out of reach. In `notes/overview-of-proofs.md` the counts of the four are new; the
configurations in each column and the order of the steps are the same. Nothing here is adopted or counted as
coverage. The same branch mends `notes/proposed-lemma-short-walks.md` after a fourth reading, of sections 9
to 14: five wordings, no proof. (An earlier form of this entry called the branch `brief-33`, which is an
older one.)

`brief-34`, continued (2026-12-28), mends the two proposals and the drafts again, before one of the
proposals is adopted. The collaborator has left it to us which comes first. The adoption is to be a commit
of its own on the same branch; it counts when the collaborator merges it, and this mending changes no
coverage. The definitions, (2.1) and (3.3) were compared with page images of RSST's paper (the authors'
copy); (2.1) and (3.3) had been read there for L004 on 2026-12-07, and for the definitions of
"configuration", "appears" and "free completion" no reading was on record. Automated readers did this; no
person has, as far as we know. One compared the two proposals, one the other texts, and a third tried to
refute both. No theorem and no proof fell. What they found: r ≥ 3, "no two edges with the same ends" and
(K3) are not in RSST's definitions but are seen from the lists; the mirror image comes from their word
"isomorphic", not from "appears"; (3.3) does not speak of the order around a vertex. Eight sentences
proposed by the first two were themselves false, ambiguous or misleading, and the third replaced them.
Three more automated readers went through Part I of the text on short walks, its definitions, and the text
on odd fans, and refuted nothing; five small gaps and inexact reasons are mended (the vertex with one edge
in K in Lemma 1, there and in L021; k = 0 at (S3); the reason of case B3; the converse half of (K) in the
text on odd fans; the sense of the lists of 70 and 92). Lemma 1 of the text on short walks needs (K3) no
longer. Two programs said more than they tested. The test of (K3) in `src/foundation.py` and
`src/foundation_lists.py` only counted regions, so that a triangle with vertices inside passed; and
`validate` in `src/rsst_format.py` let through a second component and double edges. Both are mended, with
damage tests, and all 633 pass. On the sub-configurations of the 633 and on those with one degree lowered
the new conditions of `validate` change nothing (tried once, not kept as a test). The corrections to the
adopted lemmas that the comparison asks for are not in this patch; they are for the collaborator to
decide. The corrections made here have been read by nobody but the writer.

## Which kind of session

Say in the first line of a brief which kind it is. The model and the effort
level are chosen for the kind when the session is started.

- **Reasoning**: a new method, a proof, a design, writing a brief, joining
  results. It gets the goal, what has been ruled out and what a finished result
  looks like; how to get there is its own decision.
- **Compute**: long runs of code that is finished. It gets the exact commands
  and changes no code. One session per slice of the work, since a ring-13 step
  fills the memory of a machine.
- **Review**: tries to refute one named claim or change. It must not be the
  session that made it. For a claim that other work rests on, start two reviews
  with the same text and different models: on 2026-12-23 two reviews of
  `notes/cloud-witness-ring13.md` agreed on the main points and each found
  defects that the other missed.

## Rules for every brief

- Start from the current `main` and name the commit in the note. Without
  GitHub access the source is the file `four-color.bundle`, made with
  `git bundle create four-color.bundle main`; unpack it with
  `git clone four-color.bundle four-color`.
- Do not push, open a pull request or comment on GitHub. Reading GitHub is
  allowed only where the prompt of the job gives the address of the repository
  (the ring-13 workers and the reviews clone the public `main`); otherwise the
  bundle is the source, not GitHub. If a hook of the session asks for a push,
  this rule comes first.
- Read `CLAUDE.md` first. A reasoning session also reads `README.md`,
  `lemmas/L004-counting-relations.md` and the top entries of `notes/log.md`; a
  compute or review session reads the notes that its prompt names.
- Never report anything that code has not checked. Say what is exact and what
  is a floating-point solver verdict. "Not found within the time limit" is
  never "does not exist". Keep failures and dead ends on record. Whether a
  configuration is covered is decided in `lemmas/`, not in a note.
- A number in a note comes from a file: keep the log or the record that shows
  it. A number read off a screen, or from a record that a later run replaced,
  cannot be checked afterwards (this happened in brief 10).
- Write an explanation as a finding only if it was measured. Otherwise write
  that it was not measured.
- Python in `src/`; run modules as `python -m src.<name>` from the repository
  root with the packages in `requirements.txt` installed.
- The `.cache/` folder is not in the repository; what it held is computed
  again. Floating-point answers computed again can differ in the last digits,
  and an exact vector file made from them can then be another file that is just
  as exact. "Byte for byte the same" can be expected only from the same cached
  answers.
- `python -m src.stage3_merge_survey other RING ... check=dense` rewrites the
  tracked `results/stage3_merge_survey_r*_other.csv`. After a run that is only
  a test, restore them.
- Other sessions work in parallel on other files. Touch only the files named
  in your brief. Do not edit `notes/log.md`, `README.md` or anything in
  `lemmas/`: your account goes into your own note, and the log entry is written
  when the patch is merged.
- Check the machine's cores and memory first and choose worker counts that fit.
  A container can restart: use commands that can be started again and resume,
  and run nothing heavy beside a ring-13 step (9 to 12 GiB).
- `python -m src.test_reducibility` must still print `ok` if code was changed.
  It needs cache files that a fresh clone lacks (`.cache/sets_r*.npz`).
  `python -m src.stage2_closure` writes them ring by ring; it can be stopped
  after "ring 11 done" (about a minute on four cores), and the test then runs.
  Run to the end it also rewrites `results/stage2_closure.csv`.
- The patches are applied and the light checks are run on a Windows machine.
  Modules in `src/` must import there: no Unix-only import (`fcntl`,
  `resource`) at the top of a module; import it where it is used and do
  without it where it is missing.

Delivery (a compute or review session delivers what its prompt says instead):

- Work on a branch `brief-N` cut from `main` and commit there. End commit
  messages with the `Co-Authored-By` line that your session gives you, so that
  it names the model that did the work.
- One patch file:
  `git format-patch main..brief-N --stdout > brief-N.patch`. It contains
  everything the brief asks for (code, results files, the note) and nothing
  from `.cache/`.
- Check that it applies: `git am` in a fresh clone of the source.
- A patch above 900 kB is sent compressed (`gzip -k brief-N.patch`), with its
  size and SHA-256 in the message: `brief-10.patch` arrived cut off at exactly
  1,000,000 bytes.

## Prompt for a compute worker (ring 13)

Replace SLICE, the configurations and the name of the log. The workers of
2026-12-22 were started with an earlier version of this text. What is new: the
wait ends when a configuration finishes, rows are sent with a hash made from
the file (one digit was once copied wrong), and a hook that asks for a push is
answered in advance.

    You are a compute worker for the Four Color Theorem project. You run
    existing code on these configurations of ring size 13: CONFIGS. You send
    the result rows to the session that started you ("@parent"), which merges
    them with those of other workers. The code is finished and reviewed; the
    value of your work is that the rows arrive complete and unaltered.

    Setup: git clone https://github.com/var-flotsam/four-color (public; clone
    anonymously, read only), branch main. Read notes/cloud-ring13-runnable.md
    first.

    What the verdicts mean
    - "EXACT" comes from the exact checker and is a fact. "Dense complete / not
      complete" is a floating-point verdict.
    - "NO ANSWER" means that this run stopped at a limit. It says nothing about
      whether exact vectors exist; report it as that and no more.

    Limits of the job
    - Do not commit, push, open a pull request or edit tracked files. The run
      itself changes results/stage3_exact_z_r13.csv; leave that uncommitted,
      also if a stop hook asks for a commit or push.
    - If the code fails, report the failure with its log lines; do not patch it.
    - Run nothing heavy beside the batch.

    Steps
    1. Install what is missing of numpy, scipy and python-flint and note the
       versions. `python -m src.stage3_exact_z check 9` should end with "all
       checked rows as stored".
    2. mkdir -p .cache/logs && OMP_NUM_THREADS=4 nohup setsid python -m
       src.stage3_exact_z run 13 CONFIGS memory=12.2 >> .cache/logs/SLICE.log
       2>&1 &
       (one line; 1 to 2 hours per configuration)
    3. The container stops when the session goes idle, so keep this wait running
       in the background (limit 2 hours); it returns when a configuration
       finishes, when the driver exits, or after 115 minutes:
       L=.cache/logs/SLICE.log; n=$(grep -cE "^configuration [0-9]+: " $L); s=0;
       while [ $s -lt 6900 ] && pgrep -f "stage3_exact_z run 13" >/dev/null &&
       [ "$(grep -cE '^configuration [0-9]+: ' $L)" = "$n" ]; do sleep 30;
       s=$((s+30)); done; tail -4 $L
       Start it again until the driver has exited. If the driver is gone early (a
       container restart does this), start the batch command again; it resumes.
    4. For each finished configuration N send "@parent" the output of:
       head -1 results/stage3_exact_z_r13.csv
       grep "^N,13," results/stage3_exact_z_r13.csv
       grep "^N,13," results/stage3_exact_z_r13.csv | tr -d '\r\n' | sha256sum
       Copy it exactly; the receiver compares the hash. If N has no row, send its
       result line from the log.
    5. When the driver has exited, run `python -m src.stage3_exact_z check 13`
       and send "SLICE FINISHED" with the counts (exact / not exact / no
       answer), every line of the log that is not exact or has no answer, the
       last line of the check, seconds and peak memory per configuration from
       .cache/exact_z_r13/*.run.json, the versions, and any restart or kill.
    6. Make one tar of the slice's files in .cache/exact_z_r13/, deliver it to
       the user, send its size and SHA-256 to "@parent", and stop.

## Prompt for a reviewer

Replace what is in capitals. Give the reviewer the claim and the files, not
your own opinion of them.

    Try to refute the following claim and to find defects in the code behind it:
    CLAIM, IN THE WORDS OF THE NOTE. Work alone.

    Setup: git clone https://github.com/var-flotsam/four-color (public,
    anonymous, read only). Read CLAUDE.md, "Rules for every brief" in
    notes/cloud-briefs.md, NOTE, and FUNCTIONS in MODULE.

    Do not commit, push or edit tracked files; scratch scripts go outside the
    repository. Exactness is decided by src/check_exact_z.py only. Experiments
    at ring sizes up to 11 need under 2 GB and minutes; do not run ring 13.
    Compute missing caches where that is cheap, otherwise say what would not run
    and go on by reading.

    Report, in at most 600 words: each finding with its severity (high: a result
    is wrong; medium: a statement others rely on is wrong; low: wording or a
    record), the place, what is wrong, and whether you RAN code (command and
    deciding line of output) or only READ it. Report what you confirmed in one
    line each. "No defect found" is a valid result. End with what you wanted to
    check and could not. Send the report to "@parent".

## Brief 1 — Longer searches for small certificates, ring sizes 10 and 11

`python -m src.stage3_merge_survey search RING [seconds] [top] [full|maximal|zero] [workers] [configurations ...]`
searches, for each configuration that has a real-valued merge certificate, for
an integer certificate with few non-zero entries (`fewest_nonzero` in
`src/stage3_small_identities.py`, entries bounded by `MAX_ENTRY = 12`). On
2026-12-14 it found certificates only for configurations 77 (ring 10), 82 and
105 (ring 11). Nothing was found within 5 minutes for 9, 10, 13, 14, 19, 28,
33, 35, 37, 48, 111, 113, 117, 325, 329, 344, 567 (ring 10) or within 10
minutes for 21, 51, 202, 349, 350 (ring 11). The other 41 ring-11
configurations with a real-valued merge certificate were never tried.

1. Rerun the search for those 22 configurations with a much longer time limit
   (30–60 minutes each). For those still failing, a second pass with a larger
   entry bound (for example 100; make the bound a parameter, do not change the
   default silently). Start with the smallest targets: 48, 344, 14, 28, 329
   at ring 10; 21, 349, 350, 51, 202 at ring 11. Each ring-11 worker needs
   roughly 1–2 GB.
2. If time allows, try the remaining ring-11 configurations, 10 minutes each.
3. Re-check everything found with `python -m src.check_small_identities`.

Files: `src/stage3_merge_survey.py`, `src/stage3_small_identities.py`
(parameters only), `results/stage3_small_identities.csv/.json/.md`, new note
`notes/cloud-cert-search.md`.

Done: `brief-1.patch` with the results and the note, which lists what was run
(commands, limits, bounds, workers, machine size), which configurations got a
certificate (entries, largest entry, witnesses, sums), which did not, and what
failed.

## Brief 2 — Identity generators at ring sizes 10 and 11

`src/stage3_identity_generators.py` (read its docstring) shows that up to ring
size 9 every identity is a combination of chord lifts of four-term
identities: the lifts of the three in `PRIM` (sizes 4, 6, 8) span everything
at sizes 5 and 7 and all but one dimension at 6, 8 and 9, and a four-term
identity of that size fills the gap.

1. Add a ring-9 four-term identity to `PRIM` (for example +abababcac
   −abababcad −abababcbc +abababcbd; verify exactly that it is an identity and
   outside the span of the lifts from 4, 6, 8) and confirm the lifts of the
   four span all 588 identities at ring size 9.
2. Run ring sizes 10 (2,461 colourings, 1,858 identities) and 11 (7,381
   colourings). The dense matrix and full SVD will not fit: build lifts in
   batches and keep an independent subset, stopping once the rank reaches the
   dimension. Exact elimination modulo a large prime is preferred if feasible,
   since it makes the ranks exact. Keep the exact check that every lift
   satisfies Bᵀy = 0.
3. For 10 and 11 report: dimension, rank of lifts from smaller sizes, number
   of new dimensions, and whether four-term identities of that size fill the
   gap (if so add one to `PRIM`; if not, exhibit a shortest new identity).
4. If exact rank is feasible, redo sizes 4–9 exactly and say whether the
   floating-point table is confirmed.

Files: `src/stage3_identity_generators.py`,
`results/stage3_identity_generators.csv`, new note
`notes/cloud-identity-generators.md`.

Done: `brief-2.patch` with module, csv and the note (table for sizes 4–11, what
is exact, run times, memory, failed approaches).

## Brief 3 — Merge survey at ring size 12 (and an estimate for 13)

**Returned 2026-12-16, partial:** 148 of 175 answered, 13 cross-checked, ring 13 not
started. See `notes/cloud-merge-survey-r12.md` and the log.

`src/stage3_merge_survey.py` computes per configuration the forced-zero set Z
(`forced_zero`, one linear programme; mode `zero`) and cross-checks it with an
independent programme (`outside_zero`; mode `other`). Done for all 127
configurations with ring size at most 11; ring sizes 12–14 (506
configurations) have never been run. At ring 11 each programme took about a
minute with `highs-ipm`; simplex stalled for hours and one programme needed
`presolve=False`. Ring 12 has about 22,000 colourings.

1. Measure the ring-12 relation matrix (`relation_matrix(12)` in
   `src/counting.py`) and time `forced_zero` on one or two ring-12
   configurations before launching anything wide. If the dense matrix does
   not fit, add a sparse variant; keep smaller rings unchanged and confirm by
   rerunning ring 8 or 9 against the committed results.
2. Run `zero` for as many ring-12 configurations as is feasible, with a
   per-configuration cache, then `other` for the same ones.
3. Only if ring 12 completes comfortably, estimate ring 13 from one
   configuration. Do not start a multi-day run.

Files: `src/stage3_merge_survey.py`, `src/counting.py` (sparse variant only),
new `results/stage3_merge_survey_r12_*.csv/.json`, new note
`notes/cloud-merge-survey-r12.md`.

Done: `brief-3.patch` with results and the note (how many configurations run,
how many have a merge certificate, need no reducer, have none, agree in the
cross-check; solver failures; run times; machine size; what was not done).

## Brief 4 — Configuration 77's certificate as a combination of lifts

`src/stage3_identity_rewrite.py` builds all generators at a ring size (the
four-term identities of that size plus every chord lift of every four-term
identity of every smaller size) and looks for integer coefficients c with
Σ cᵢ gᵢ = y and small Σ|cᵢ|, then verifies exactly. Brief 5 uses it on
ring sizes 6 and 8 and may change it. Whether the generators span all
identities at ring size 10 is not known.

1. Copy the module to `src/stage3_identity_rewrite_r10.py` and make it work at
   ring size 10 (tens of thousands of generators: sparse, deduplicated, watch
   memory). Test the copy at ring size 6 on `1:merge` first.
2. Settle feasibility with a linear programme for `77:merge`. If infeasible,
   report that and stop. If feasible, look for a sparse integer or
   small-denominator combination (the integer programme; if too slow,
   restrict to generators near the certificate's support, use binary
   indicators on a reduced set, or column generation).
3. Verify the final combination exactly and write it out readably.

Files: `src/stage3_identity_rewrite_r10.py`,
`results/stage3_identity_rewrite_r10.json/.md`, new note
`notes/cloud-rewrite-77.md`. Do not touch
`results/stage3_identity_rewrite.json/.md`.

Done: `brief-4.patch`; the note gives the number of generators, whether a
combination exists, the fewest generators found (proved minimal or not), the
comparison with the 176 sums the certificate needs otherwise, run times,
memory, and failed approaches.

## Brief 5 — The certificates of configurations 1, 5 and 8 as combinations of lifts

Same module as brief 4, at ring sizes 6 and 8 (69 and 2,534 generators):
`python -m src.stage3_identity_rewrite 1:merge 5:merge 8:merge`. This has
never completed. A first version with a linear programme returned
coefficients that were not small fractions (for example 17/90 for `1:merge`);
the committed version uses an integer programme (y scaled by 1, 2 or 6,
coefficients bounded) and was interrupted before producing anything.

1. Get an exactly verified combination for `1:merge` (the Birkhoff diamond,
   6 entries, 12 sums). Then `5:merge` (22 entries) and `8:merge` (28
   entries).
2. Aim for few generators: after a feasible combination exists, minimise the
   number of generators used (binary indicators), within a time limit, and
   say whether the minimum is proved.
3. If no integer combination exists even after scaling, find the exact
   rational one (solve exactly, for example over fractions or modulo primes
   with reconstruction) and report its denominators.

Files: `src/stage3_identity_rewrite.py`,
`results/stage3_identity_rewrite.json/.md`, new note
`notes/cloud-rewrite-158.md`.

Done: `brief-5.patch`; the note gives, per certificate, the number of
generators against the number of sums it replaces, the coefficients, whether
minimal, run times, and failed approaches.

## Brief 6 — Ring size 12: make the merge survey trustworthy (follow-up to brief 3)

**Returned 2026-12-18:** 171 of 175 answered, 145 with a second opinion. See
`notes/cloud-merge-survey-r12-followup.md` and the log.

Read `notes/cloud-merge-survey-r12.md` in full first; it is the account of
brief 3 and this brief starts where it stops. State of ring size 12 (175
configurations), all of it floating point: `zero` answered for 148 (73 with
a safe merge that has a real-valued certificate, 75 with none) and gave no
answer for 27; the cross-check `other` agrees for 13 and is missing for 135;
how well an accepted answer satisfies the equations is not computed anywhere.

Since brief 3, `src/stage3_merge_survey.py` on `main` is a merge of brief 1
(the `search` and `vertex` commands) and brief 3 (the `zero` and `other`
commands), with one local change: the file lock is skipped where `fcntl` does
not exist. **The merged file has not been run on any ring size.**

`.cache/` from brief 3 is probably gone. If `.cache/forced_zero_r12/` and
`.cache/outside_zero_r12/` still exist on the machine, copy them in and say
so in the note; otherwise the 148 answers are recomputed (about 19 hours of
solving in brief 3, one thread each, 1.2 GB per process).

Do the parts in this order and stop after about 24 hours of wall-clock time
whatever has been reached; a partial result with an honest note is fine.
Ring sizes 13 and 14 are **not** part of this brief.

1. **Regression of the merged file (must pass before anything else).** In a
   scratch copy of the results folder, so that no committed file is
   rewritten: ring 9 `zero` (with `sizes` large enough to size every merge,
   as in brief 3) and `other`, compared with the committed
   `results/stage3_merge_survey_r9_*`: identical apart from the time and
   slack columns and the two columns `other` gained. Then, still in the
   scratch copy (the search rewrites `results/stage3_small_identities.*`),
   `python -m src.stage3_merge_survey search 10 300 4 zero 1 77` must again
   find the 12-entry certificate for configuration 77, and
   `python -m src.check_small_identities` must pass. If anything differs,
   find out why, fix it, and report it before going on.

2. **A residual with every Z.** When `forced_zero` accepts an answer, compute
   from the solver's vector y, and store in the per-configuration cache and
   in new csv columns: the largest |(B^T y)_j|, the largest |y|, and the most
   negative y on a non-extending colouring. Do the same for `outside_zero`
   (largest |Bx| on Ext, most negative Bx off Ext, largest |x|). Recompute or
   fill in for all 148. Report the distribution, and list every configuration
   whose residual is not small against the size of its entries. Do not invent
   a pass/fail threshold silently: say which one you used and why.

3. **Second opinions for the 135.** Run `other` on the answered
   configurations that have none, the 74 unchecked "no merge has a
   certificate" verdicts first (433 is the one already checked), then the
   positive ones. In brief 3 `other` was slow or was stopped exactly where
   the set outside Z is large, with most of the time going into the solver's
   starting basis; expect that again and give each programme a fixed limit
   (say 40 minutes) rather than waiting. Record every one that ends without
   an answer. Any disagreement between `zero` and `other` is the most
   important finding of the brief: keep both answers and report it first.

   Where `other` does not answer, a weaker check is enough for a "no merge"
   verdict: that verdict only needs, for each maximal safe merge, **one**
   target colouring outside Z. A programme that maximises u on a handful of
   chosen colourings instead of all of them has the same constraints but may
   behave better. Untested; try it on one configuration (for example 141,
   where Z has 60 members) and use it only if it is clearly faster. State in
   the csv which kind of check each configuration got.

4. **The 27 without an answer** (63, 65, 127, 129, 131, 154, 243, 244, 343,
   345, 346, 413, 416, 417, 418, 419, 420, 428, 429, 430, 451, 452, 523, 573,
   578, 598, 600). Delete their `.failed.json` files if the cache survived.
   Ideas from the cloud note, none tested beyond what it says: a looser
   interior-point tolerance; another solver with a direct interior-point
   method; the pair of capped programmes (Z from below with the multipliers
   capped, the outside from below with x boxed), which settles a
   configuration exactly when the two sets together are all non-extending
   colourings. Work on one or two configurations until something gives an
   accepted 0/1 answer, then run it on the rest. An answer obtained with a
   cap or a box is a lower bound on its side only; label it so. If nothing
   works within a few hours, stop and write down what was tried.

Throughout: one thread per process; the worker count must fit the memory
(about 1.5 GB per process); a solver failure is recorded, never treated as a
verdict; every number in the note comes from a file the code wrote.

Files: `src/stage3_merge_survey.py`,
`results/stage3_merge_survey_r12_zero.csv/.json`,
`results/stage3_merge_survey_r12_other.csv`, new note
`notes/cloud-merge-survey-r12-followup.md`. If part 3 or 4 needs a new
programme, put it in the same module.

Done: `brief-6.patch`, cut from the `main` of the bundle. The note gives:
the regression result; the residual table and any doubtful configuration;
how many of the 148 now have a second opinion, of which kind, and any
disagreement; what became of each of the 27; the updated counts (with
certificate / none / unknown) and how many of each are cross-checked; run
times and machine size; failures and what was not done.

## Brief 7 — Exact checks of the forced-zero sets (ring 9 first, then ring 12)

**Returned 2026-12-21:** ring 9 exact (8 of 8), ring 12 exact (175 of 175; 10 vector
files in the repository). See `notes/cloud-exact-z.md` and the log.

Read `notes/cloud-merge-survey-r12-followup.md` first. Every statement about
the forced-zero set Z of a configuration, at every ring size, is so far a
floating-point solver verdict. The dense two-sided solve of brief 6
(`two_sided` in `src/stage3_merge_survey.py`, cache files
`.cache/outside_zero_r{RING}/N.dense.npz`) returns two floating-point
vectors per configuration, with entries up to about 1e7 and residuals around
1e-8. This brief turns them into exact rational vectors and checks those in
exact arithmetic. A set Z that passes is then a fact, not a verdict.

**What has to be proved, exactly.** B is the 0/1 matrix of
`relation_matrix` (rows: ring colourings, columns: partitions in NCP(r)),
Ext the extending colourings, N the others. For a set Z_0 inside N:

- *Certificate.* A rational y with B^T y = 0, y >= 0 on N, y > 0 on Z_0.
  Then Z_0 is inside Z (L004, Theorem B).
- *Witness.* A rational x with (Bx) = 0 on Ext, (Bx) >= 0 on N, (Bx) > 0 on
  N minus Z_0. Then nothing outside Z_0 is in Z (docstring of
  `outside_zero_attempt`).

Both together give Z = Z_0 exactly. Where Z_0 is all of N (the
configurations that need no reducer) only the certificate is needed.

1. **The checker, written first and kept simple.** A new module
   `src/check_exact_z.py` that reads a certificate and a witness as integer
   vectors with a common denominator each (a file format of your choice,
   described in the module docstring) and checks the conditions above in
   integer arithmetic on B, for a named configuration. It must not import
   the solver module or anything from `stage3_merge_survey` except, if
   needed, the function that lists safe merges; it gets B from
   `src/counting.py` and Ext the same way the survey does. It also
   recomputes from the exact Z, by set comparison, how many safe merges
   have all their target colourings in Z, and compares with the csv. It
   must run on Windows, and on a ring-9 configuration in seconds.
   Test it on deliberately broken input (one entry changed, one sign
   flipped, a colouring moved from one set to the other): it must reject.

2. **The rounding, in a separate module** (`src/stage3_exact_z.py`). Any
   method is allowed, because the checker decides. One that should work:
   - Witness: compute an exact basis K of {x : (Bx) = 0 on Ext and on Z_0}
     (integer matrix, modulo primes with reconstruction or with
     `python-flint`, which is in `requirements.txt`). Fit the floating-point
     x by a combination of the basis, round the coefficients to rationals
     with a modest denominator, and test (Bx) > 0 on the rest exactly. The
     floating-point witness has (Bx) >= 1 there, so there is room to round.
   - Certificate: y restricted to N must be orthogonal to B_N x for every x
     with (Bx) = 0 on Ext, and then the part on Ext can be solved for
     exactly. Round the floating-point y on most of Z_0, solve exactly for
     the remaining entries (choose them among the large ones, so that the
     correction cannot make an entry negative), then solve for the part on
     Ext. The floating-point y is at least 1 on Z_0.
   If rounding fails for a configuration, record how (which condition, by
   how much). That is not evidence against the set.

3. **Ring 9, all 8 configurations; then one each at ring 10 and 11.** Run
   the dense solve (`other RING W check=dense`), round, check. The ring-9
   exact vectors go into the repository (`results/exact_z_r9/`, compressed
   if large) so that the check can be repeated without any solver.

4. **Ring 12**, in this order, as far as about 24 hours of wall-clock time
   go: the 10 that need no reducer (98, 99, 100, 109, 236, 383, 391, 392,
   393, 491); the 7 whose HiGHS residual was above 1e-6 (20, 64, 140, 347,
   357, 414, 581); the 23 answered by the dense solve only; then the rest
   of the 168 with a complete dense answer. If the brief-6 cache is gone,
   the dense solves are run again (one to five minutes each at cap 1e4;
   92, 93, 94, 375, 376, 463 needed cap 1e2). Last, and only if time
   remains: 175, 176, 390 and 244, 428, 429, 452, where the dense answer
   was not complete; an exact certificate and witness would settle them
   regardless of the tolerances that rejected the floating-point answer.

   Measure time and memory on the first configuration before starting many.
   The exact kernel computations are the expensive part (4,213 columns,
   about 22,000 rows); say what they cost.

5. **Results.** `results/stage3_exact_z_r{RING}.csv`: one row per
   configuration tried, with the size of Z, whether certificate and witness
   passed the checker, the denominators and the largest numerator (number
   of digits), a SHA-256 of each stored vector file, the merge counts
   recomputed from the exact Z and whether they equal the csv of the
   survey, and the times. Do not put ring-12 vector files in the patch
   unless all of them together stay under 20 MB compressed; otherwise only
   the 10 that need no reducer, if those fit, and hashes for the rest.

Keep apart in the note: *exactly checked* (passed `check_exact_z`),
*floating point only*, *rounding failed*, *not tried*. Do not call any
configuration "covered" or "reducible by a lemma": coverage is decided in
`lemmas/`, not here. Any exact result that contradicts a stored Z is the
most important finding: keep both and report it first.

Files: new `src/check_exact_z.py`, new `src/stage3_exact_z.py`, new
`results/stage3_exact_z_r*.csv`, new `results/exact_z_r9/` (and ring-12
vectors as said above), new note `notes/cloud-exact-z.md`. Change
`src/stage3_merge_survey.py` only if a defect has to be fixed, and say so.

Done: `brief-7.patch`, cut from the `main` of the bundle. The note gives:
the method that worked and those that did not; per ring size how many sets
are now exact, how many failed in rounding, how many were not tried; any
contradiction; sizes of the exact vectors; run times, memory, machine size;
the command that repeats the ring-9 check from the stored files.
