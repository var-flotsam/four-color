# L013 — A vertex with a path of fives around it: one kind of merge for every length, and a list for 567

**Status:** draft (hand proofs; the finite steps are checked by computer, see section 7; not adopted; not formalized).
Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* Three readers, one after the other. The first went through an earlier version and refuted its counts for
two of the lists; they are corrected. The second read the text from which this file was made, with programs written
separately, and refuted no proof, list or count, but found one false sentence and asked for ten more corrections. The
third read this file, again with programs written separately. This reader too refuted no lemma, proof, list or count,
but found one false sentence, one that claimed too much and four smaller faults; see "Record" at the end. The
corrections made after that have been read by nobody else. Section 8 came later. Two other readers went through the
text from which it was made, the second by hand for all odd k and with a program written separately. They refuted no
lemma; the second found a hole in the proof of (P1) and gave the proof that stands here. A third reader read section 8
as it stands here and followed it for odd k from 3 to 13 with programs written separately. This reader refuted nothing
in it, but found one sentence that reads too wide; see "Record". The corrections made after that have been read by
nobody else.

**Later: L016.** The draft [L016](draft-L016-odd-fans.md) proves for every odd k ≥ 3 that Fan(k) does not appear in
a minimal counterexample, so also for 2, 324 and 622. It uses another reducer than Theorem U. Of section 8 it takes
the Lemmas B1 to B7, (P1), (P2) and Lemma E, with their proofs; **the open families Qx and Qd are no longer needed
for odd k**. For even k ≥ 8, so also for 633, the later draft [L017](draft-L017-even-fans.md) proves the same, again
with another reducer; its main step is a proof by 113 cases that a program has checked. For k = 4 and 6 the lists
for 24 (L012) and 567 (section 4) stay the proofs. The pointers to L016 and L017 here are younger than the readings.

**Later: L018.** The draft [L018](draft-L018-ring-11-and-shorter.md) has shorter derivations for 567 (59 by List, 93 word by word) and for 26 (67
and 78); so the numbers 60 / 96 and 77 / 91 here are no longer the smallest. 26 stays a candidate. For 622 it has a list with 100 / 156, longer
word by word than the one here, and refers to L016 for the proof.

**What it rests on.** The adopted L004 (Lemma C with its parts C1, C3, C4) and the **draft**
[L012](draft-L012-added-edges.md): its Lemma 1 on added edges, its Rule P, its lemmas on parts and its way to count.
Through L012 it rests on the drafts L007, L008 and section 1 of L010, and on the statements of Robertson, Sanders,
Seymour and Thomas (RSST) that they quote. The words merge, drawable, added edge, word, S, part, helper are used as in
L012. So is the letter K: it stands for the configuration that is looked at, together with T, the minimal counterexample
in which it appears; in sections 1 to 3 and 8 K is the fan Fan(k) defined next. A *reducer* is a merge together with
its added edges (there may be none).

A *fan* Fan(k), k ≥ 3, is a vertex h, the *hub*, of degree k + 3 with a path v₁, …, v_k of fives around it. The
configurations 2, 24, 324, 567, 622 and 633 of RSST are Fan(3), …, Fan(8). (This has nothing to do with the families
of swaps called "fan" in the lists. In the lists k is the number of swaps, everywhere else the number of fives. Lemma
F has nothing to do with Fact F of L007.)

<!-- BEGIN STATUS -->
| What | Statement | Status |
|---|---|---|
| Lemma F | for every k ≥ 3 all ring vertices of Fan(k) have different images, and every proper non-crossing merge is safe | hand proof for all k; every row checked for 3 ≤ k ≤ 12 |
| Theorem U | for every k ≥ 3, S contains one of 2^m explicit words, m = ⌊(k − 1)/2⌋ | hand proof for all k; checked for 3 ≤ k ≤ 12 |
| Fact (1) | in a word of Theorem U, for two of the splits, any non-empty swap of arcs of the type of p without that of p gives a word that extends | hand proof for all k (section 8) |
| Theorem B | for every odd k ≥ 3, no word of Theorem U that begins with e₁ = b is in S | hand proof for all odd k (section 8) |
| Chain C | for every odd k ≥ 3, S contains a word of the family Qx or of the family Qd | hand proof for all odd k (section 8); that neither family has a word in S is **not proved**, and by L016 no longer needed |
| **567** | not in a minimal counterexample | list with **60** things to check, word by word 96 (section 4) |
| 324 | the same | proved in L012, and in words in the later draft L016; here a second list, longer (section 5) |
| 26, 622 | the same, by complete lists above the limit | **the lists are candidates only** (section 5); 622 is proved in words in the later draft L016 |
| 633 | the same, by a machine check only: every word on the ring extends or falls (section 3) | **no proof for a reader here**, and no list is kept; proved in the later draft L017, by cases checked by program |
| all fans | reducible for every k | **not proved here** (sections 3 and 8); proved in the later drafts L016 for all odd k and L017 for all even k ≥ 8, and by the lists for 24 and 567 |
<!-- END STATUS -->

**567 is within the limit of about 60 by the first count only.** The limit was set for this work. Counted word by
word, the list has 96 things to check and is far above it.

**How things are counted.** As in L012. The column "List": one for each pair in the table of paths, for each
colouring, for "no word is missing", for each swap, for each part with its colours, for each word settled by a
symmetry, and all lines of the lemmas on parts that are used. "Word by word": one for each word that extends in place
of one for each colouring, and one for each word settled by a part in place of one for each part. For every list in
the table the number of colourings is the smallest possible.

<!-- BEGIN LISTS -->
| Configuration | File | Words | Not extending | Pairs | Colourings | Lines | Lines of lemmas | List | Word by word |
|---|---|---|---|---|---|---|---|---|---|
| 567 | `L013-567.txt` | 54 | 20 | 9 | 5 | 36 | 9 | 60 | 96 |
| 567 | `L013-567-uniform.txt` | 54 | 4 | 12 | 14 | 50 | 6 | 83 | 119 |
| 324 | `L013-324-uniform.txt` | 36 | 4 | 9 | 7 | 43 | 6 | 66 | 94 |
| 26 (candidate) | `L013-026-a.txt` | 27 | 12 | 12 | 4 | 51 | 9 | 77 | 91 |
| 26 (candidate) | `L013-026-b.txt` | 36 | 5 | 9 | 4 | 60 | 6 | 80 | 107 |
| 622 (candidate) | `L013-622.txt` | 81 | 39 | 13 | 6 | 72 | 14 | 106 | 154 |
<!-- END LISTS -->

*What Theorem U saves.* The lists `L013-567-uniform.txt` and `L013-324-uniform.txt` settle the words of Theorem U. A
reader who accepts Lemma F and Theorem U needs neither their pairs nor their colourings; then only the lines are left:
56 for 567 and 49 for 324. **These two numbers must not be compared with the limit or with the table.** They leave out
the reading of two general proofs, and the rules do not say how to count that. For 324 L012 has 38 (word by word 54),
which is shorter.

## 1. Notation and Lemma F

The ring of Fan(k) has r = k + 4 vertices p, q, t, x₀, x₁, …, x_k in this order, with the numbers 1, 2, 3, 4, …, k +
4. The hub h sees p, q, t and is adjacent to all vᵢ. The five vᵢ sees xᵢ₋₁ and xᵢ and is adjacent to h, vᵢ₋₁ and vᵢ₊₁;
here **v₀ stands for t and v_{k+1} for p**. The reflection exchanges p and t, xᵢ and x_{k−i}, vᵢ and v_{k+1−i}.

**Lemma F.** Let k ≥ 3 and let Fan(k) appear in a minimal counterexample.

1. Any two ring vertices have different images.
2. Two ring vertices that are not neighbours on the ring never have different adjacent images.

So every proper, non-crossing merge is safe. Lemma 1 of L012 applies to it together with any added edges that are
drawable with it: its conditions (a) and (b) hold by (1), because a drawable added edge does not join two vertices of
one block, so all ring vertices compared there are different.

*Proof.* We use Lemma C. The tables name the path and the vertices counted on its two sides. Rows for p follow from
those for t by the reflection. Neighbours on the ring always have different images.

(1) These are C1, and C3 with paths of 3 or 4 edges; so one vertex on each side is enough.

<!-- BEGIN DIFFERENT -->
| Pair | For | Path | Sides |
|---|---|---|---|
| p, t | | common neighbour h | |
| q, x₀ | | q, h, v₁, x₀ | t; p |
| q, xⱼ | j ≥ 1 | q, h, vⱼ, xⱼ | t; p |
| t, x₁ | | common neighbour v₁ | |
| t, xⱼ | j ≥ 2 | t, h, vⱼ, xⱼ | v₁; q |
| xᵢ, xᵢ₊₂ | i ≥ 0 | xᵢ, vᵢ₊₁, vᵢ₊₂, xᵢ₊₂ | xᵢ₊₁; h |
| xᵢ, xⱼ | j ≥ i + 3 | xᵢ, vᵢ₊₁, h, vⱼ, xⱼ | vᵢ₊₂; vᵢ |
<!-- END DIFFERENT -->

A ring vertex counts here if it is a neighbour of an inner vertex of the path and has a common neighbour in K with one
end of the path. This is so for all that are named: p, q and t are neighbours of h and have it in common with q or t,
the first end of the path; xᵢ₊₁ is a neighbour of vᵢ₊₁, which it has in common with xᵢ; in the last row with i = 0, v₀
= t is a neighbour of v₁, which it has in common with x₀. In the last row vᵢ₊₂ lies strictly between vᵢ₊₁ and vⱼ,
because j ≥ i + 3.

(2) This is C4.

<!-- BEGIN MERGED -->
| Pair | For | Path | Sides |
|---|---|---|---|
| p, t | | p, h, t | q; v₁ |
| q, x₀ | | q, h, v₁, x₀ | t; p |
| q, xⱼ | j ≥ 1 | q, h, vⱼ, xⱼ | t; p |
| t, x₁ | | t, v₁, x₁ | x₀; h |
| t, xⱼ | j ≥ 2 | t, h, vⱼ, xⱼ | v₁; q |
| xᵢ, xᵢ₊₂ | i ≥ 0 | xᵢ, vᵢ₊₁, vᵢ₊₂, xᵢ₊₂ | xᵢ₊₁; h |
| xᵢ, xⱼ | j ≥ i + 3 | xᵢ, vᵢ₊₁, h, vⱼ, xⱼ | vᵢ₊₂, xᵢ₊₁; q, t |
<!-- END MERGED -->

A ring vertex counts here if it is adjacent to an inner vertex of the path and its image differs from those of both
ends, by C1 or C3. The first holds for all those named. For the second, by (1) it is enough to look at pairs that are
neighbours on the ring, and these have a common neighbour in K: p, q and q, t have h; t, x₀ have v₁; x_k, p have v_k;
xᵢ, xᵢ₊₁ have vᵢ₊₁. All rows but the last need one on each side. The last path has 4 edges and needs two: vᵢ₊₂ and
xᵢ₊₁ count one each, and q and t count two together, because they have the common neighbour h. ∎

*The folding merge* {1, 3}, {4, r}, {5, r − 1}, … of L012, section 7, is therefore safe for every fan. The blocks {4 +
i, r − i} are to be taken only as long as r − i ≥ 4 + i + 2: for odd k the next two numbers, (r + 3)/2 and (r + 5)/2,
are neighbours on the ring and stay unmerged.

## 2. Theorem U: one reducer for all odd k, one for all even k

**Theorem U.** Let Fan(k) appear in a minimal counterexample T, k ≥ 3, and let S be the set of words that come from
4-colourings of T without K (L012, section 1). Then, up to renaming colours, S contains a word p q t x₀ x₁ … x_k of
the form in the last column, where each of the m letters e is b or c.

<!-- BEGIN UNIFORM -->
| k | Merge | Added edges | Words |
|---|---|---|---|
| 2m + 1 | {x₁, x₃, …, x_k} | q–x₁, t–x₁ | d c b c a, then m times e a |
| 2m + 2 | {t, x₁}, {x₂, x₄, …, x_k} | q–x₂ | d c b d b a, then m times e a |
<!-- END UNIFORM -->

*Proof.* The merges and added edges are drawable. By Lemma F and Lemma 1 of L012, S contains a word that is constant
on the blocks and has different colours at the ends of the added edges. We show that such a word extends unless it is
one of those listed; words in S do not extend.

Let a be the colour of x_k. Then p ≠ a, because p is next to x_k; q ≠ a by the added edge; t ≠ a, for odd k by the
added edge and for even k because x₁ is next to x₂. So **the hub can have colour a**. Then the vᵢ have to be coloured
from the other three colours. We go along the path and call the colour of vᵢ the *state*.

- (i) *Start.* k odd: v₁ must avoid t and x₀, which are different and not a. So its state is the third colour, s. k
  even: let b be the colour of t and x₁. v₁ and v₂ avoid a and b, so they have the other two colours, in one order or
  the other. If x₀ = a, both orders are possible. Otherwise v₁ avoids x₀, and so v₂ has the colour s := x₀.
- (ii) *One step.* The rest of the path falls into pairs of consecutive fives, each of which sees a and one common
  label e ≠ a (x₂ for v₂, v₃ if k is odd; x₃ for v₃, v₄ if k is even; and so on). If the state before the pair is σ ≠
  e, the pair gets the third colour and then σ: *the state does not change*. If σ = e, the pair gets the two colours
  other than a, e in either order: *the state after it may be either of the two colours other than a and e*.
- (iii) *Two states.* If two states α, β are possible before a pair, then two are possible after it: both, if e is the
  third colour; and if e = α, the state α leads to both colours other than a and α.
- (iv) *End.* The last state must be different from p. If two states are possible at some time, the word extends, by
  (iii). So a word that does not extend has the single state s at the start, no label e is equal to s, and p = s. For
  odd k name s = d, t = b, x₀ = c; q is not a, not p = d and not t = b, so q = c. For even k, s = x₀ = p = d and t =
  x₁ = b; again q = c. The labels are b or c. ∎

*The words listed do not extend:* p, q, t have the colours d, c, b, so the hub must have colour a, and (i) to (iv)
apply. They are constant on the blocks and have different colours at the ends of the added edges, and no two are equal
up to renaming, because p, q, t, x_k have four different colours. So of the words that the merge and the added edges
allow exactly 2^m are left over: two for 2 and 24, four for 324 and 567, eight for 622 and 633.

## 3. What is missing for all fans

It would be enough to show, for all m, that the 2^m words of Theorem U are not in S. **This is not proved here.**
(The later drafts [L016](draft-L016-odd-fans.md), for odd k, and [L017](draft-L017-even-fans.md), for even k ≥ 8,
reach the goal with other reducers, so for the fans nothing is missing any more. Whether the words of Theorem U can
be refuted for all k in a way of their own stays open.) For odd k section 8 proves it for half of the words, those
with e₁ = b, and leads the others to two families, Qx and Qd, that are open. For all even k together only fact (1)
is proved here. (24 and 567, that is k = 4 and 6, have proofs of their own, in L012 and in section 4.) What else is
known are results of programs, and they do not settle whether some fixed number of rounds is enough for all k.

*Rounds.* For 3 ≤ k ≤ 8 every word on the ring extends or falls by repeated Kempe steps (rounds as in L012, section
7), so S is empty. The words of Theorem U need 4 rounds for k = 3, 2 to 3 for k = 4, 3 to 6 for k = 5, 3 to 4 for k =
6, 3 to 6 for k = 7 and 3 to 6 for k = 8. A step may here swap blocks of both types at once, as (S3) of L010 allows;
with blocks of one type only every word still falls for k = 3, 4 and 5, but some words need more rounds: for k = 3 no
word of Theorem U needs more, for k = 4 and for k = 5 one needs 4 rounds and not 3. Programs that are not in the
repository find the same for k = 6 and 7, where some words of Theorem U need more as well (for k = 7 up to 8 rounds
and not 6); for k = 8 this was not computed. With swaps as in (S3), for k = 9, 10, 11 programs that are not in the
repository report the same, with 3 to 6, 3 to 6 and 3 to 8 rounds; the 8 belongs to the word in which every e is c.

*Two facts:*

- (1) In a word of Theorem U, for the split ab | cd, swapping any non-empty set of arcs of type cd that does not
  contain the arc of p gives a word that extends; the same for ac | bd and the arcs of type bd. So if the word is in
  S, then in a pattern as in rule (S3) of L010 all arcs of type cd (of type bd) form one block, and every arc of the
  other type is a block: they can be swapped one by one, in any combination. This is proved for all k in section 8 and
  used there.
- (2) Swapping t alone in ab | cd gives p q t = d c a and labels l₀ = c, l₁, …, l_m between a's. Such a word, with
  labels from b, c, d, extends exactly if l₁ = … = l_m = b and l₀ ≠ c. This is checked for odd k ≤ 11 only and used
  nowhere.

*Induction* on the length by deleting two ring vertices "a e": one attempt by hand did not go through, because a
pattern of the longer word need not come from one of the shorter word. This is no proof that induction is impossible.

*Runs of fives with the hub coloured* (Rule P), checked for 3 ≤ k ≤ 8: no word of Theorem U is refuted *directly* by a
run. For every colour of the hub, every run of consecutive fives and every colouring of the other fives, the word on
the ring of the run is one that no chain of Kempe steps on that ring refutes. Nor does it extend to the run: together
with the colours already given that would extend the word of Theorem U to all of K. For 3 ≤ k ≤ 8 these are 688 cases
(word of Theorem U, run, word on the ring of the run). The words that neither extend nor are refuted are many: for
runs of 1, …, 8 fives 5, 16, 50, 154, 464, 1403, 4223, 12683. Programs that are not in the repository report 37923 for
nine fives, and the same for the words of Theorem U with k = 9. All this says nothing about helper words; the lists
from Theorem U do settle helper words by runs of three fives.

## 4. The list for 567

This list needs neither Lemma F nor Theorem U; Lemma F would show the pairs in its table as well. It is read as in
L012, section 2, and uses the lemmas P1, P3, P4, P22 and P23 of L012, section 3, which have 9 lines together. L012 has
a longer list for the same merge (69, word by word 104).

**Configuration 567** (ring 10). *Merge* {1, 3, 5} and {7, 10}; no added edges. The hub h is 11, and v₁, …, v₆ are 12,
…, 17; the ring numbers are those of section 1.

<!-- BEGIN PATHS 567 -->
| Pair | Path | Counted on the two sides |
|---|---|---|
| 1, 3 merged (C4) | 1, 11, 3 | ring 2; 12 |
| 1, 5 merged (C4) | 1, 11, 12, 5 | ring 3; 13 |
| 3, 5 merged (C4) | 3, 12, 5 | ring 4; 11 |
| 7, 10 merged (C4) | 7, 14, 11, 17, 10 | 15, 16; 12, 13 |
| 1, 7 different (C3) | 1, 11, 14, 7 | 12; 15 |
| 3, 7 different (C3) | 3, 11, 14, 7 | 12; 15 |
| 3, 10 different (C3) | 3, 11, 17, 10 | 12; ring 1 |
| 5, 7 different (C3) | 5, 13, 14, 7 | ring 6; 11 |
| 5, 10 different (C3) | 5, 12, 11, 17, 10 | 13; ring 1 |
<!-- END PATHS 567 -->

54 words are allowed by the merge; 34 extend, with 5 colourings of 11, …, 17. These words and colourings, the lists of
neighbours and the 20 words left over stand in `results/added_edges/L013-567.txt`, not here. The words left over are
those entries of the list that have no mark "helper".

<!-- BEGIN LIST 567 -->
```
part 16 17, colours 11 = c, 12 = d, 13 = b, 14 = a, 15 = d, ring 8 15 11 1 10 9 shows cdcabd: P1
 1. ababacbcdb
 2. abacadbcdb
 3. abacacbcdb
 4. abacacdcbd  as adacacbcdb
part 16 17, colours 11 = d, 12 = b, 13 = c, 14 = a, 15 = c, ring 10 1 11 15 8 9 shows dadcba: P1
 5. abacabdbad
 6. abacabcbac  as abadabdbad
part 15 16, colours 11 = d, 12 = c, 13 = b, 14 = a, 17 = c, ring 14 7 8 9 17 11 shows adabcd: P1
 7. ababacdabd
 8. abacadcabc  as abadacdabd
part 15 16, colours 11 = c, 12 = b, 13 = d, 14 = a, 17 = d, ring 14 7 8 9 17 11 shows acabdc: P1
 9. abacabcabc
10. abacabdabd  as abadabcabc
part 12 13 14 15 16, colours 11 = c, 17 = d, ring 3 4 5 6 7 8 9 17 11 shows acacdabdc: P23
11. abacacdabc (helper)
12. abacacbadc  as adacacdabc (helper)
part 13 14 15, colours 11 = c, 12 = d, 16 = a, 17 = d, ring 16 8 7 6 5 12 11 shows acabadc: P4
13. abababacbc (helper)
part 14 15 16, colours 11 = c, 12 = d, 13 = a, 17 = b, ring 17 9 8 7 6 13 11 shows bcbdbac: P4
14. ababcbdbcd (helper)
part 16 17, colours 11 = d, 12 = b, 13 = c, 14 = a, 15 = c, ring 8 15 11 1 10 9 shows dcdabc: P1
15. abacadbdcb
part 16 17, colours 11 = d, 12 = c, 13 = b, 14 = a, 15 = c, ring 10 1 11 15 8 9 shows dadcba: P1
16. ababacdbad
part 13 14, colours 11 = c, 12 = d, 15 = b, 16 = d, 17 = b, ring 15 7 6 5 12 11 shows bcbadc: P1
17. abababcacd (helper)
part 13 14, colours 11 = c, 12 = d, 15 = b, 16 = a, 17 = d, ring 15 7 6 5 12 11 shows bcbadc: P1
18. abababcdbc
19. abababcbdc  split ad | bc, k = 4, tail family
     5                        ababdbcbdc  entry 14 (as ababcbdbcd)
     2 4 10                   acacabcbdb  E bdcadac
     2 4                      acacabcbdc  entry 1 (as ababacbcdb)
     4                        abacabcbdc  E cbdadab
20. abababcadc  split ab | cd, k = 2, window
     7                        abababdadc  entry 17 (as abababcacd)
     8                        abababcbdc  entry 19
21. abacacdabd  split ab | cd, k = 3, window
     8 9                      abacacdbad  E cbdbadb
     10                       abacacdabc  entry 11
     4 5 6 7 8 9 10           abadbdcbac  E dcabacb
22. abababcabc  split ac | bd, k = 4, tail family
     7 8                      abababacbc  entry 13
     2 4 6                    adadadcabc  entry 20 (as abababcadc)
     4 6                      abadadcabc  entry 21 (as abacacdabd)
     6                        ababadcabc  entry 7 (as ababacdabd)
23. abababcbac  split ac | bd, k = 4, tail family
     5                        ababcbcbac  E cdadadb
     2 4 8                    adadabcdac  entry 16 (as ababacdbad)
     2 4                      adadabcbac  E bcdadcd
     4                        abadabcbac  entry 5 (as abacabdbad)
24. abababcdac  split ac | bd, k = 4, tail family
     5                        ababcbcdac  E cdadabd
     2 4 8                    adadabcbac  E bcdadcd
     2 4                      adadabcdac  entry 16 (as ababacdbad)
     4                        abadabcdac  E dbcabcb
25. abacacbadb  split ad | bc, k = 4, tail family
     10                       abacacbadc  entry 12
     1 3 5                    dbdcdcbadb  E cabadba
     1 3                      dbdcacbadb  E cbdadba
     1                        dbacacbadb  E cbdadba
count
9 pairs, 5 colourings, 1 (no word is missing), 36 lines, 9 lines of P1, P3, P4, P22, P23: 60
word by word: 96
```
<!-- END LIST 567 -->

## 5. Other lists, and candidates

All stand in `results/added_edges/`, in the format of L012, with complete tables of pairs and colourings, and are
checked in every line. The six lemmas P36 to P41 on a run of four fives, which only the list for 622 uses, are in
`results/added_edges/L013-parts.txt`.

- **From Theorem U**: `results/added_edges/L013-324-uniform.txt` and `results/added_edges/L013-567-uniform.txt`.
- **26: candidate; no list within the limit was found.** The shortest list kept here for 26 has 77 (word by word 91),
  `results/added_edges/L013-026-a.txt`, with the merge of L012; the second 80 (word by word 107),
  `results/added_edges/L013-026-b.txt`, with the merge {3, 5}, {6, 8} and the added edges 1–6 and 2–6. The candidate
  of L012 for 26 has 78 (word by word 92). The variant with 71 that L012 mentions is shorter by the first count, but
  that count leaves out comparing 18 families of swaps with all patterns.
  The later draft [L014](draft-L014-two-fronts-and-tables.md) has a case table for 26 with 53 things to check by a
  kinder count of its own; counted as here it has 94 (word by word 101), so by the rules used here 26 is still open.
- **622: candidate.** For 622 there is a list with 106 (word by word 154), `results/added_edges/L013-622.txt`. As a list it
  stays a candidate. The later draft [L016](draft-L016-odd-fans.md) proves 622 in words, with all odd k at once; that proof has no
  list, so it has no number to compare with 106 or 154.

**One more tool: new vertices.** Lemma 1 of L012, with all its assumptions, stays true if one also puts new vertices
into the empty disc, *fewer than K has*, outside the hulls of the blocks and not on added edges, and draws new edges
inside the disc, each from a new vertex to a different new vertex or to a ring vertex, as long as everything is
drawable: hulls of the blocks, added edges and the new edges meet only in common ends. Then S contains a word that is
constant on the blocks, different at the ends of added edges, and can be completed to the new vertices.

*Proof.* In the proof of Lemma 1 draw the new vertices and their edges as well. They are in none of the sets that are
contracted, and these sets are still connected and disjoint; so the result is planar. An edge at a new vertex cannot
become a loop, because its other end is a different new vertex or a vertex made from old ones; the other edges are
treated as before. The graph has at most as many vertices as T without K and the new vertices together, so fewer than
T, and by (∗) of L012 it has a 4-colouring. ∎

This needs no condition on images for the new edges. Nothing here uses it.

## 6. What was tried and failed

All of this is reported by search programs that are not in the repository, and no other program has checked it. They
are searches with random starts: **"not found" is not "does not exist"**, and no list here is shown to be shortest.

- **26.** All 232 non-crossing merges that Lemma C allows (the empty one included) were tried, each with the at most 6
  most promising ways to fill the rest of the disc with added edges and new vertices, 911 sets of words in all; lists
  were looked for with a short search for the best 300 of them and with a longer one for 40. The best lists never used
  a new vertex. More iterations, other seeds and richer families of swaps did not shorten the first list. For the
  second the search reports 78 with richer families, and 73 with lemmas on parts that use what is known outside the
  part; neither list was kept. In the first list the word ababacacb alone costs about 20 of the lines, and no reducer
  was found that avoids it without leaving worse words.
- **567.** Lemmas on parts with up to 6 vertices and rings of more than 9 positions (stopped for lack of time); zigzag
  families and arbitrary families of swaps (no gain); 80 other reducers (the next best had 67 before the colourings
  were counted).
- **622 and 633 from Theorem U** (8 words each): the best lists the search reports have 124 and 177 lines. They were
  not kept.

## 7. Programs

`python -m src.check_fans` and `python -m src.test_fans` (less than half a minute, and less than two minutes). They
need `numpy` for the rounds of section 3. They use the tools of L012 (`src/added_edges.py`,
`src/check_added_edges.py`). Results of 2026-12-25:

- **Fans**: that Fan(3), …, Fan(8) are the six configurations of the data file.
- **Lemma F**: the rows of the two tables are read from this text and carried out, with their mirror images, for 3 ≤ k
  ≤ 12: paths, sides, every vertex named, and that all pairs are there. That the folding merge as described is proper,
  drawable and safe, for the same k.
- **Theorem U**: the table is read from this text; for 3 ≤ k ≤ 12 the merge is drawable and safe, and the words left
  over, found by trying all colours for every word allowed, are the words said. The states of (i) to (iv) are
  compared, at every step of every word, with the colours that vᵢ can really have.
- **Section 3**: the rounds for k ≤ 8, those with swaps of one type for k ≤ 5, fact (2) for odd k ≤ 11, and the runs
  of up to 8 fives.
- **Section 8** (`src/fans_theorem_b.py`): (P1) and (P2) for all 625 patterns with at most 14 arcs; Lemma E for the
  5130 words that have one of its conditions, k = 3, 5, 7, 9; Fact (1) for 3 ≤ k ≤ 13, 5444 swaps; the proofs of
  Theorem B, Chain C and Lemma B7, followed for odd k from 3 to 13 in 273687 pairs of a word and a pattern; Qx for k =
  5, 7, 9 and 11, 90 words, in two layers. The families and the claims "→ E" are read from this text. "Followed"
  means: the case of the text is found, the swap named there is taken, it has to consist of blocks of one type without
  p, and its result has to be what the text says, with these colours for v₁, v₂, v₃ and no others, or a word of the
  family named.
- **The six lists**: everything that is checked for the lists of L012, see its section 9; that the lists from Theorem
  U have its reducer and its words; and that no smaller number of colourings is enough: there are as many words that
  extend, no two of them by one colouring.
- **This text**: what stands between the marks `BEGIN` and `END`, and the sentences with numbers that `check_draft` in
  `src/check_fans.py` looks for. Of the status table at the head the program computes only the numbers for 567 and the
  range of k; the rest is compared with a copy in the program, so that it cannot be changed unnoticed. Other numbers
  and sentences of the prose are not compared, and a false change there is accepted.
- **Damage**: `src/test_fans.py` changes the lists, the new lemmas and this text, one place at a time; 6121 changes
  are refused, each for a reason expected; 63 more give another right line (a second name for a small family of swaps,
  another right row of Lemma F, or labels in the table of section 8 for which the proof holds as well: b, c, d for Qt,
  and b, c for Y), which is shown separately. Changed rows of Lemma F and changed entries of the table of Theorem U
  are carried out for 3 ≤ k ≤ 7 only, changed families and claims of section 8 for k = 3, 5, 7.
- **Second ways**, also in `src/test_fans.py`: a second program for Lemma C carries out the rows of Lemma F as printed
  for 3 ≤ k ≤ 12, and every changed row for 3 ≤ k ≤ 7; the words of Theorem U are computed in a second way for 3 ≤ k ≤
  12; the rounds only for k = 3, 4, 5 and for runs of 1 to 5 fives; for k = 3 and 5 the
  swaps of one type, but not the rounds with them. For k = 6, 7, 8 and runs of 6 to 8 fives the
  rounds are computed here in one way only; the third reader reports the same numbers from a program that is not in
  the repository. For section 8, k ≤ 9: the patterns from non-crossing divisions of the arcs, and for all swaps of one
  block whether the word extends.

**By hand only** (no program checks them): Lemma F and Theorem U for k > 12, and section 8 for k > 13 (Lemma E for k >
9), that is, the general proofs; the lemma on new vertices; all of section 6 and the reports in sections 3 and 8 that
are said to come from programs that are not in the repository; and what is taken from L004, L007, L008, L010, L012 and
RSST.

## 8. Half of the words for every odd k

**That no fan appears in a minimal counterexample is not proved here either.** (It is proved in the later drafts
[L016](draft-L016-odd-fans.md) for odd k and [L017](draft-L017-even-fans.md) for even k ≥ 8. L016 takes over Lemmas
B1 to B7 and does not need Theorem U, Theorem B, Chain C, Qx or Qd.) What is new: for odd k no word of Theorem U
with e₁ = b is in S (Theorem B), and if one with e₁ = c is in S, then so is a word of one of two explicit families
(Chain C). Those two families, Qx and Qd, are open, and for all even k together only Fact (1) is proved here (for k
= 4 and 6 there are the proofs of 24 and 567). Theorem B removes 1 of the 2 words for 2, 2 of 4 for 324 and 4 of 8
for 622. It settles no configuration, so there is no count by the rules of L012. All of it rests on Lemma F, Theorem
U and rule (S3) of L010.

*Patterns.* Split and pattern as in L010, section 1. An *arc* is a longest stretch of ring vertices with colours of
one pair of the split; its *type* is that pair. Blocks are unions of arcs of one type. All swaps below are of one
block or of two blocks of one type, never of a block with p. In each proof a word w of S is taken and **one** pattern
as in (S3), all of whose swaps are in S.

- **(P1)** *The two arcs next to an arc A are in one block exactly if A is a block by itself.* Proof. Let e and f be
  the change edges at the ends of A. If the pattern pairs e with f, this pair separates A from all other arcs; and no
  pair has exactly one of its edges between the two arcs next to A, so these are in one block. If it pairs e with g ≠
  f, this pair separates the two arcs next to A. The arc next to g on the side of A is not A, because g ≠ f, and it is
  in the block of A, because a pair that separates the two would cross the pair e, g. ∎
- **(P2)** *If a block contains the arcs A and A′, every block of the other type lies on one side of them*, that is,
  in one of the two stretches between them. Proof. Let O and O′ be arcs of the other type in different stretches. No
  pair separates A from A′, so every pair has both or none of its edges in the stretch with O. Between A and O the
  number of change edges is odd, so one of them is paired with one between O and A′. This pair separates O from O′. ∎

**Lemma E.** Let k be odd, and let w be a word with p, q, t ≠ a and x₃ = x₅ = … = x_k = a. Give the hub the colour a,
and let Σ be the set of colours that v₃ has in the proper colourings of h, v₁, v₂, v₃ (for k = 3 without regard to p).
The word extends if |Σ| ≥ 2, or if Σ has a colour other than p, or if Σ = {s} and one of the labels x₄, x₆, …, x_{k−1}
is s.

*Proof.* v₄ and v₅ see a and x₄, v₆ and v₇ see a and x₆, and so on, as in (ii) of Theorem U. By (iii) two states stay
two, and one of them is not p. If a label is equal to the only state, there are two afterwards. A state s ≠ p stays to
the end, if it does not become two. ∎

A word of this form is written as its *front* p q t x₀ x₁ x₂ x₃ and its *tail* τ = x₄ a x₆ a … a, which is empty for k
= 3; τ′ is a tail with other labels. "→ E (y₁, y₂, y₃)" means: with hub a the only colours for v₁, v₂, v₃ are these,
and with Σ = {y₃} the word extends by Lemma E, because y₃ ≠ p unless something else is said.

**Fact (1).** *Let w be a word of Theorem U, k ≥ 3 odd or even. For ab | cd, swapping any non-empty set of cd-arcs
that does not contain the arc of p gives a word that extends; so does, for ac | bd, any such set of bd-arcs.*

*Proof, k odd.* No x_i with odd i is changed. The state after v₁ is the colour other than a, t, x₀. For ab | cd the
arcs are {p, q}, {x₀} and the labels c. If x₀ is swapped, the state is c; a label c that is left gives two states, and
without one the state c ≠ d = p stays. If not, the state is d, and some swapped label is d. For ac | bd the arcs are
{p}, {t} and the labels b. If t is swapped, the state is b; a label b that is left gives two states, and without one b
≠ p stays. If not, the state is d, and some swapped label is d.

*k even*, w = d c b d b a e₁ a … e_m a. With hub a the state after v₂ is x₀, as in (i) of Theorem U. For ab | cd the
arcs are {p, q}, {x₀} and the labels c, and the proof is the same, with the states c and d. For ac | bd the arcs are
{p}, {t, x₀, x₁} and the labels b. If {t, x₀, x₁} is swapped, the word begins with d c d b d; then v₁ = c and v₂ = b,
and it goes on as before with the state b. If not, the state is d, and some swapped label is d. ∎

So if w is in S and all swaps of a pattern are in S, all cd-arcs (bd-arcs) are in the block of p, and by (P2) every
arc of the other type is a block by itself.

**Theorem B.** *Let k ≥ 3 be odd and let Fan(k) appear in a minimal counterexample. Then no word* d c b c a b a τ
*with labels b and c is in S. So S contains a word* d c b c a c a τ.

The proof goes through seven families. For the others see Chain C.

<!-- BEGIN FAMILIES -->
| Family | p q t x₀ x₁ x₂ x₃ | Labels | Split | Uses | Result |
|---|---|---|---|---|---|
| D4 | d c b d b d a | b, c, d | ab \| cd |  | not in S (Lemma B1) |
| Z | d c b d c d a | b, c, d | ad \| bc | D4 | not in S (Lemma B2) |
| V2 | d c d b d b a | b, c, d, at least one d | ad \| bc |  | not in S (Lemma B3) |
| V1 | d c d b c b a | b, c | ab \| cd | V2 | not in S (Lemma B4) |
| X1 | d c b d c b a | b, c | ac \| bd | V1, Z | not in S (Lemma B5) |
| X0 | d c b a c b a | b, c | ad \| bc | X1 | not in S (Lemma B6) |
| Wb | d c b c a b a | b, c | ac \| bd | X0 | not in S (Theorem B) |
| Wc | d c b c a c a | b, c | ab \| cd | Q | leads to Q (Step 1) |
| Q | d c b c b c a | b, c | ac \| bd | Qt, Qx | leads to Qt or Qx (Step 2) |
| Qt | d c d c b c a | b, c | ab \| cd | Qd | leads to Qd (Step 3) |
| Qx | d c b c d c a | b, c, d, at least one d |  |  | **open** |
| Qd | d c d c b d a | b, c, d |  |  | **open** |
| Y | d c d a b d a | b, c, d | ab \| cd |  | not in S (Lemma B7) |
<!-- END FAMILIES -->

**Lemma B1 (D4).** Arcs: {p, q}, {t}, {x₀}, {x₁}, {x₂}, then the tail with x₃. If {x₁} is a block, swap it:
`d c b d a d a τ` → E (c, b, c). If its block contains {t}, then {x₀} is a block by (P2): `d c b c b d a τ` → E (d, c,
b). Otherwise its block contains an ab-arc after x₂, and by (P2) the block of {x₂} consists of x₂ and perhaps some
labels: `d c b d b c a τ′` → E (c, d, b). ∎

**Lemma B2 (Z).** Arcs: the arc that ends with p, {q, t}, {x₀}, {x₁}, then the ad-arc that begins with x₂ and so on.
(If no label is b or c, this is the arc of p; that changes nothing.) If {x₀} is a block: `d c b a c d a τ` → E (d, b,
c). Otherwise {q, t} and {x₁} are in different blocks by (P1). The block of {x₁} consists of x₁ and perhaps some
labels; its swap gives a word of D4. ∎

**Lemma B3 (V2).** Arcs: the arc that ends with p, {q}, {t}, {x₀}, {x₁}, {x₂}, the ad-arc that begins with x₃ (it is
the arc of p if all labels are d). If {x₁} is a block: `d c d b a b a τ` → E (c, d, c). If its block contains {t},
then {x₀} is a block: `d c d c d b a τ` → E (b, c, d), and a label is d. Otherwise it contains an ad-arc after x₂,
perhaps that of p, and the block of {x₂} consists of x₂ and perhaps some labels: `d c d b d c a τ′` → E (c, b, d), and
a label is d, since b and c are swapped only. ∎

**Lemma B4 (V1).** If all labels are b, the word extends with hub b: v₁ = a, v₂ = d, and then c, d, …, c, with v_k = c
≠ p. Otherwise let x_{2j+2} be the first label c. Arcs: {p, q, t}, {x₀}, {x₁}, R = {x₂, …, x_{2j+1}}, {x_{2j+2}}, and
so on. If {x₀} is a block: `d c d a c b a τ` → E (b, d, c). Otherwise its block B has another ab-arc, and all of these
come after x₁.

- *(α) R is not in B.* By (P1) {x₁} is not a block, and by (P2) its block consists of x₁ and at least one label c. Its
  swap gives a word of V2.
- *(β) B contains R and one more arc.* By (P1) {x₁} is a block, and by (P2) the block of {x_{2j+2}} consists of labels
  c. Swapping both gives a word of V2.
- *(γ) B consists of x₀ and R.* After its swap p q t x₀ x₁ = d c d a c, x₂, …, x_{2j+1} = a, b, …, a, b, and x_{2j+2}
  = c. With hub a: v₁ = b, v₂ = d, then v₃, …, v_{2j+1} are c, d, …, c, and v_{2j+2} = d, v_{2j+3} = b. From there the
  labels are b or c between a's, and the state b ≠ p gives an extension as in Lemma E. ∎

**Lemma B5 (X1).** Arcs: {p}, {q}, {t, x₀}, {x₁}, {x₂}, the ac-arc that begins with x₃, and so on. If {x₁} is a block:
`d c b d a b a τ` → E (c, d, c). If its block contains {q}, then {t, x₀} is a block, and its swap gives a word of V1.
Otherwise the block of {x₂} consists of x₂ and perhaps some labels, and its swap gives a word of Z. ∎

**Lemma B6 (X0).** Arcs: {x_k, p}, {q, t}, {x₀}, {x₁, x₂}, and then single vertices. If the block of {q, t} does not
contain {x₁, x₂}, it consists of q, t and perhaps some labels: `d b c a c b a τ′` → E (b, d, c). Otherwise {x₀} is a
block, and its swap gives a word of X1. ∎

*Proof of Theorem B.* For ac | bd the arc {x₀, x₁} is a block by Fact (1). Its swap gives a word of X0, which is not
in S. The last sentence follows with Theorem U. ∎

**Chain C.** *Let k ≥ 3 be odd and let a word of Theorem U be in S. Then a word of Qx or a word of Qd is in S.*

- **Step 1 (Wc).** By Theorem B the word is in Wc. For ab | cd the arc {x₁} is a block by Fact (1), and its swap gives
  a word of Q.
- **Step 2 (Q).** Arcs: {p}, {q}, {t}, {x₀}, {x₁}, R = {x₂, …} up to the first label b, or to x_k if there is none. If
  {x₀} is a block: `d c b a b c a τ` → E (c, d, b). If its block B contains {q}, then {t} is a block, and its swap
  gives a word of Qt. Otherwise there are three cases as in Lemma B4. (α) R is not in B: the block of {x₁} consists of
  x₁ and at least one label b, and its swap gives a word of Qx. (β) B contains R and one more arc: {x₁} is a block,
  and its swap with that of the first label b gives a word of Qx. (γ) B consists of x₀ and R = {x₂, …, x_{2j+1}}:
  after its swap x₀ = a, x₁ = b, and x₂, …, x_{2j+1} = a, c, …, a, c. With hub a take v₁ = d, v₂ = c, v₃ = b; then v₃,
  …, v_{2j+1} are b, d, …, b. If 2j + 1 = k, then v_k = b ≠ p. Otherwise v_{2j+2} = d and v_{2j+3} = c ≠ p, and the
  rest is as in Lemma E.
- **Step 3 (Qt).** Arcs: {p, q, t, x₀}, {x₁}, {x₂}, and so on. If {x₁} is a block: `d c d c a c a τ` → E (b, d, b).
  Otherwise its block contains an ab-arc after x₂, and the block of {x₂} consists of x₂ and perhaps some labels; its
  swap gives a word of Qd. ∎

**What is open.** If for every odd k no word of Qx and no word of Qd is in S, no fan with odd k appears in a minimal
counterexample. **Neither is proved for all odd k.** (Neither is needed any more: the later draft
[L016](draft-L016-odd-fans.md) proves the conclusion without these families. Whether they meet S for large k stays unproved.) For k = 3 there is no word of Qx, and for k ≤ 7 all words of both
are settled by the rounds of section 3. The program settles Qx for k = 5, 7, 9 and 11, always in two layers: for ac |
bd every pattern of the word has a swap that extends, or that one Kempe step settles. Programs that are not in the
repository report the same for k = 13 and 15, and that all words of Qd fall for k ≤ 11; there the word with all labels
c needs 4, 6, 5, 7, 7 rounds for k = 3, 5, 7, 9, 11.

**Lemma B7 (Y).** This family is not used here (L016 uses it, under the name G1); it was looked at as a helper for Qd, and the proof is by the second
reader. Arcs: {p, q, t}, {x₀, x₁}, {x₂}, and so on. If {x₀, x₁} is a block: `d c d b a d a τ` → E (c, b, c). Otherwise
its block contains an ab-arc after x₂, and the block of {x₂} consists of x₂ and perhaps some labels:
`d c d a b c a τ′` → E (c, d, b). ∎ In a word of Qd, for ac | bd, {t} alone gives `d c b c b d a τ` → E (d, c, b). So
{t} is no block in a pattern all of whose swaps are in S. Neither closes Qd.

*Tried without success* (programs that are not in the repository; no evidence that something does not exist).

- Induction by merging the ring vertices with label b is **invalid**: patterns of the smaller ring are not planar for
  the larger one. Deleting two ring vertices "a e" was not pursued.
- Reducers with up to 4 or 5 new vertices at the front, for fronts of length 2 and 3, were not found. A first version
  reported some, but it had merged adjacent vertices.
- Weights and other quantities that should fall with every step: each fails for some words.
- For the words that begin with i ≥ 2 labels c and then have b, the first two steps go through for k ≤ 11, but one
  branch needs more rounds for larger i.
- For Qd and ac | bd it was claimed that the block of {t} always gives an extension when it does not contain p. That
  is false for k = 3 already in 1 case, and in 7, 49, 351, 2577 cases for k = 5, 7, 9, 11. That split alone, with the
  helpers above, does not refute Qd from k = 7 on.
- For even k nothing uniform was found with the words of Theorem U. (The later draft [L017](draft-L017-even-fans.md)
  uses another reducer.) There neither half of the words stays at a constant number of rounds up to k = 10, unlike
  e₁ = b for odd k, where 5 rounds are enough up to k = 11.

## Record

- **Errors made and corrected before the second reading.** (1) A first list for 567 had 66 things, because helper
  words were printed instead of the mirror images that were wanted, and five words were then settled by symmetry. The
  mirror images save six things. The list in L012 also settles five words by symmetry; whether it can be shortened in
  the same way was not tried. (2) It was believed that in the word d c a c a … c a the arcs of t and x_k must lie in
  one block for the split ab | cd. A program refuted this, already for k = 3. (3) The first version said that the
  lists from Theorem U have 65 things for 567 and 57 for 324 by the rules of L012, and that 567 is close to the limit
  by both counts. That was wrong: it counted rows of Lemma F where the rules count pairs, and left out the colourings.
  The first reader found it. A checker had printed "over 60" for both lists, but only its last line was kept. (4) The
  same version gave 93 for 622, which counted Lemma F as nothing. (5) For odd k it let the folding merge run on to a
  block of two ring neighbours.
- **Second reading, 11 corrections.** Each was tested before it was taken in, and none was rejected. (1) One sentence
  was false: the numbers 5, 16, 50, … were given for all words that no chain refutes, but they leave out those that
  extend: for one five 10 words are not refuted, and 5 of them extend. (2) 633 was called settled without saying that
  only a machine check is behind it. (3) In two lines of lemmas on parts the mark "(as …)" was missing: in P23, where
  L012 had mended it, and in P41; the checker here refuses P41 without it. (4) For new vertices it was not said that
  they lie outside the hulls and off the added edges, and that new edges stay in the disc and join different vertices.
  (5) It was not said why the 2^m words are allowed and different. (6) Fact (1) did not exclude the empty set of arcs,
  for which it is false. (7) to (11) were wording: a vertex counted in Lemma F, why (a) and (b) hold, what S is, the
  rule for counting (now that of L012), and what the 71 for 26 leaves out.
- **Changed when this text was put into the repository.** The lemmas have the names of L012. L012 proves P3 with a
  part and P1, which costs one line more in the lists from Theorem U, so these have 66 and 83 and not 65 and 82. The
  convention for v₀ and v_{k+1} replaces a case in Lemma F. Counts by other rules for these two lists (71 and 61, 65
  and 58) are left out, because the rules do not say how to count a general proof. The checker was written anew. Its
  first version had the mirror images of the fives wrong and refused right rows. The damage test found two more
  faults: a vertex that does not exist ended the check with a program error and not with a refusal, and the second
  program for Lemma C took the hub for an end of a path.
- **Third reading, 6 corrections.** Each was tested before it was taken in, and none was rejected. (1) One sentence of
  section 3 was false: "Such a word may also extend to the run", said of the words on the ring of a run around a word
  of Theorem U. It had come in with the first correction of the second reading. None of them extends, for the reason
  now given. The checker did not notice, because its test let a word that extends count as not refuted; it now asks
  that the word neither extends nor falls. (2) Section 5 said "no list within the limit" and "the best list" for 26.
  The searches show only that none was found, and this text itself reports shorter ones that were not kept. (3) In the
  table at the head the statements for 26, 622 and 633 were missing. (4) Section 7 did not say that the changed rows
  of Lemma F are carried out only for k ≤ 7, and the rounds computed in a second way only for k ≤ 5 and runs of up to
  5 fives. (5) K and "reducer" were used without a definition. (6) L012 said of the merges here that they leave "few
  words"; their number 2^m grows with k. The reader also reports 46 changes made on copies, of which
  `src/check_fans.py` accepted 36. Most of them made prose false that is not compared, among them "not proved" changed
  to "proved" in the table at the head; that table now stands between marks and is compared.
- **Section 8 was added later**, from a text that two readers had gone through. The second reader's seven corrections
  were each tested before they were taken in; none was rejected, one was shortened. (1) The proof of (P1) was given
  for arcs of one type only and cited a duality for the other. Taken in is the reader's shorter proof, with the
  patterns of L010; the longer one, with another definition of a pattern, is left out. The reason for (P2) is new
  here. (2) In Step 2, case (γ), Lemma E was named for a word with x₃ = c, to which it does not apply; the colours are
  now written out. (3) The first sentence on the form of the words was not true of all words used. (4) In Lemmas B2
  and B3 an arc can be that of p. (5) References to working files. (6) A heading said "proved" above rows that are
  open. (7) Two hand proofs by the reader: Lemma B7, and the swap of {t} in Qd. Fact (1) was used nowhere before and
  had only been checked for odd k ≤ 11. An earlier version of the text claimed something false on the block of {t};
  see the end of section 8.
- **Third reader of section 8**, on the file in the repository. Refuted no lemma and no proof. Both findings were
  tested again before the text was changed, and both were right. (1) "For even k only Fact (1) is proved" stood in
  sections 3 and 8. It is meant for all even k together; for k = 4 and 6 there are proofs of 24 and 567. (2) The
  sentence in section 3 that some words need more rounds with swaps of one type was checked by no program in the
  repository, and did not say so. It is computed now for k ≤ 5, and the text says what comes from other programs.
