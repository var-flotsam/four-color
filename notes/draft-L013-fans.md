# L013 — A vertex with a path of fives around it: one kind of merge for every length, and a list for 567

**Status:** draft (hand proofs; the finite steps are checked by computer, see section 7; not adopted; not formalized).
Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* Three readers, one after the other. The first went through an earlier version and refuted its counts for
two of the lists; they are corrected. The second read the text from which this file was made, with programs written
separately, and refuted no proof, list or count, but found one false sentence and asked for ten more corrections. The
third read this file, again with programs written separately. This reader too refuted no lemma, proof, list or count,
but found one false sentence, one that claimed too much and four smaller faults; see "Record" at the end. The
corrections made after that have been read by nobody else.

**What it rests on.** The adopted L004 (Lemma C with its parts C1, C3, C4) and the **draft**
[L012](draft-L012-added-edges.md): its Lemma 1 on added edges, its Rule P, its lemmas on parts and its way to count.
Through L012 it rests on the drafts L007, L008 and section 1 of L010, and on the statements of Robertson, Sanders,
Seymour and Thomas (RSST) that they quote. The words merge, drawable, added edge, word, S, part, helper are used as in
L012. So is the letter K: it stands for the configuration that is looked at, together with T, the minimal counterexample
in which it appears; in sections 1 to 3 K is the fan Fan(k) defined next. A *reducer* is a merge together with its added
edges (there may be none).

A *fan* Fan(k), k ≥ 3, is a vertex h, the *hub*, of degree k + 3 with a path v₁, …, v_k of fives around it. The
configurations 2, 24, 324, 567, 622 and 633 of RSST are Fan(3), …, Fan(8). (This has nothing to do with the families
of swaps called "fan" in the lists. In the lists k is the number of swaps, everywhere else the number of fives. Lemma
F has nothing to do with Fact F of L007.)

<!-- BEGIN STATUS -->
| What | Statement | Status |
|---|---|---|
| Lemma F | for every k ≥ 3 all ring vertices of Fan(k) have different images, and every proper non-crossing merge is safe | hand proof for all k; every row checked for 3 ≤ k ≤ 12 |
| Theorem U | for every k ≥ 3, S contains one of 2^m explicit words, m = ⌊(k − 1)/2⌋ | hand proof for all k; checked for 3 ≤ k ≤ 12 |
| **567** | not in a minimal counterexample | list with **60** things to check, word by word 96 (section 4) |
| 324 | the same | proved in L012; here a second list, longer (section 5) |
| 26, 622 | the same, by complete lists above the limit | **candidates only** (section 5) |
| 633 | the same, by a machine check only: every word on the ring extends or falls (section 3) | **no proof for a reader here**; no list is kept |
| all fans | reducible for every k | **not proved** (section 3) |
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

It would be enough to show, for all m, that the 2^m words of Theorem U are not in S. **This is not proved here.** What
is known are results of programs, and they do not settle whether some fixed number of rounds is enough for all k.

*Rounds.* For 3 ≤ k ≤ 8 every word on the ring extends or falls by repeated Kempe steps (rounds as in L012, section
7), so S is empty. The words of Theorem U need 4 rounds for k = 3, 2 to 3 for k = 4, 3 to 6 for k = 5, 3 to 4 for k =
6, 3 to 6 for k = 7 and 3 to 6 for k = 8. For k = 9, 10, 11 programs that are not in the repository report the same,
with 3 to 6, 3 to 6 and 3 to 8 rounds; the 8 belongs to the word in which every e is c.

*Two facts*, checked for odd k ≤ 11 only and used nowhere:

- (1) In a word of Theorem U, for the split ab | cd, swapping any non-empty set of arcs of type cd that does not
  contain the arc of p gives a word that extends; the same for ac | bd and the arcs of type bd. So if the word is in
  S, then in the pattern that rule (S3) of L010 gives all arcs of type cd (of type bd) form one block. By planarity
  every arc of the other type is then a block: they can be swapped one by one, in any combination.
- (2) Swapping t alone in ab | cd gives p q t = d c a and labels l₀ = c, l₁, …, l_m between a's. Such a word, with
  labels from b, c, d, extends exactly if l₁ = … = l_m = b and l₀ ≠ c.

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
- **622: candidate.** For 622 there is a list with 106 (word by word 154), `results/added_edges/L013-622.txt`.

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

`python -m src.check_fans` and `python -m src.test_fans` (a few seconds, and less than two minutes). They need `numpy`
for the rounds of section 3. They use the tools of L012 (`src/added_edges.py`, `src/check_added_edges.py`). Results of
2026-12-25:

- **Fans**: that Fan(3), …, Fan(8) are the six configurations of the data file.
- **Lemma F**: the rows of the two tables are read from this text and carried out, with their mirror images, for 3 ≤ k
  ≤ 12: paths, sides, every vertex named, and that all pairs are there. That the folding merge as described is proper,
  drawable and safe, for the same k.
- **Theorem U**: the table is read from this text; for 3 ≤ k ≤ 12 the merge is drawable and safe, and the words left
  over, found by trying all colours for every word allowed, are the words said. The states of (i) to (iv) are
  compared, at every step of every word, with the colours that vᵢ can really have.
- **Section 3**: the rounds for k ≤ 8, the two facts for odd k ≤ 11, and the runs of up to 8 fives.
- **The six lists**: everything that is checked for the lists of L012, see its section 9; that the lists from Theorem
  U have its reducer and its words; and that no smaller number of colourings is enough: there are as many words that
  extend, no two of them by one colouring.
- **This text**: what stands between the marks `BEGIN` and `END`, and the sentences with numbers that `check_draft` in
  `src/check_fans.py` looks for. Of the status table at the head the program computes only the numbers for 567 and the
  range of k; the rest is compared with a copy in the program, so that it cannot be changed unnoticed. Other numbers
  and sentences of the prose are not compared, and a false change there is accepted.
- **Damage**: `src/test_fans.py` changes the lists, the new lemmas and this text, one place at a time; 5399 changes
  are refused, each for a reason expected; 61 more give another right line (a second name for a small family of swaps,
  or another right row of Lemma F), which is shown separately. Changed rows of Lemma F and changed entries of the
  table of Theorem U are carried out for 3 ≤ k ≤ 7 only.
- **Second ways**, also in `src/test_fans.py`: a second program for Lemma C carries out the rows of Lemma F as printed
  for 3 ≤ k ≤ 12, and every changed row for 3 ≤ k ≤ 7; the words of Theorem U are computed in a second way for 3 ≤ k ≤
  12; the rounds only for k = 3, 4, 5 and for runs of 1 to 5 fives. For k = 6, 7, 8 and runs of 6 to 8 fives the
  rounds are computed here in one way only; the third reader reports the same numbers from a program that is not in
  the repository.

**By hand only** (no program checks them): Lemma F and Theorem U for k > 12, that is, the general proofs; the lemma on
new vertices; the conclusion drawn from fact (1); all of section 6 and the reports in section 3 that are said to come
from programs that are not in the repository; and what is taken from L004, L007, L008, L010, L012 and RSST.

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
