# Looking for one proof for a whole family of configurations

**What this is.** The record of a search made on 2026-12-24 for proofs that settle many of the 633
configurations of Robertson, Sanders, Seymour and Thomas (RSST) at once. One such proof was found: the wheels of
the draft L009 (`notes/draft-L009-wheels.md`). Everything else here is computed only, or a failure. Nothing here
is counted as coverage; that is decided in `lemmas/`.

**Where the numbers come from.** From programs written for this search. They are not in the repository, and
unless it is said otherwise their numbers were not computed a second time. "Not found" means that the tests
named below failed. It is never a proof that something does not exist, and it does not mean that a configuration
is irreducible.

## Words used

The terms *configuration*, *free completion*, *ring*, *appears*, *minimal counterexample* (as in RSST: a plane
graph without loops that has no 4-colouring, with the number of vertices plus the number of edges as small as
possible), *merge*, *safe*, *split*, *pattern* and *Kempe step* are defined in the draft L010
(`notes/draft-L010-merge-and-walk.md`, section 1). In addition:

- The *degree* of a vertex is the number of its neighbours; a *five* is a vertex of degree 5, a *six* one of
  degree 6.
- C′ is the largest *consistent* set of ring colourings that do not extend into the configuration: for every
  colouring in it and every split there is a pattern all of whose allowed swaps stay in the set (L001, draft
  L007). The 4-colourings of the rest of a minimal counterexample show only colourings in C′.
- A configuration is *D-reducible* if C′ is empty.
- A *contract* is a set of edges of the free completion that are contracted instead of a merge (L004, Theorem
  B(b)). It has *one edge* here, if nothing else is said.
- A configuration K′ is *contained* in K if K′ appears in K in RSST's sense: its graph is an induced subgraph,
  its finite regions are regions of K, and the degrees agree. Then K′ appears wherever K does. So if K′ does not
  appear in a minimal counterexample, neither does K. (By hand; this uses only that induced subgraphs of induced
  subgraphs are induced.)

**The tests.** A member of a family *passes* if one of these holds:

- **D**: C′ is empty;
- **M**: some merge that passes Lemma C of L004 has no constant colouring in C′;
- **X**: some contract of one edge (or RSST's contract of the member in the list, carried over) allows no
  colouring of C′.

"–" in the tables means that none of the three was found. Contracts of 2 to 4 edges were not searched. So some
of the 633 themselves get "–". The program for C′ was compared with the numbers in `data/rsst/unavoidable.conf`
for the 300 configurations with ring size at most 12 and 11 random ones of ring sizes 13 and 14, without a
difference.

## 1. Fans: a vertex and a run of fives

Fan(d, k) consists of a vertex A of degree d and k consecutive neighbours of A, all of degree 5. For k = d it is
a wheel. For k < d the ring size is d + 1. Results for ring size at most 12:

| d \ k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | – | – | D | D | D | | | | | | |
| 6 | – | – | D | D | D | D | | | | | |
| 7 | – | – | – | D | D | D | D | | | | |
| 8 | – | – | – | – | D | D | D | D | | | |
| 9 | – | – | – | – | – | D | D | D | D | | |
| 10 | – | – | – | – | – | – | D | D | D | D | |
| 11 | – | – | – | – | – | – | – | D | D | D | D |

(Which places are D was computed a second time with `src/free_completion.py` and `src/reducibility.py`. So were
the numbers in the next table up to ring size 12, except the column of rounds, which was not computed again.)

Fan(5, 3) is configuration 1. For d ≥ 6 the shortest run that is D-reducible in the table has d − 3 fives:

| d | Ring | Configuration | Extend | Do not extend | C′ | Rounds until nothing is left |
|---|---|---|---|---|---|---|
| 6 | 7 | 2 | 39 | 52 | empty | 6 |
| 7 | 8 | 24 | 95 | 179 | empty | 6 |
| 8 | 9 | 324 | 235 | 585 | empty | 7 |
| 9 | 10 | 567 | 603 | 1,858 | empty | 8 |
| 10 | 11 | 622 | 1,467 | 5,914 | empty | 7 |
| 11 | 12 | 633 | 3,666 | 18,478 | empty | 9 |
| 12 | 13 | not in the list | 9,114 | 57,316 | empty | 8 |
| 13 | 14 | not in the list | 22,415 | 176,876 | empty | 9 |

No other of the 633 contains a fan with k ≥ d − 3 and k ≥ 3 (tested for d ≤ 11, the largest degree in the 633;
Fan(5, 2) is contained in 148 of them, but it passes no test). A second program found Fan(d, d − 3) D-reducible for
d = 6, …, 17, and Fan(d, d − 4) not D-reducible for d = 6, …, 15. A proof for all d would settle 24, 324, 567, 622
and 633 together, besides 2, which has a proof already. (24 has a proof by hand in the draft L010, and all five have
one found by computer, `results/merge_chains.csv`; what is missing is one argument for all d.) **None was found** in
this search. (Later, 2026-12-25: the draft `notes/draft-L016-odd-fans.md` has one for all even d, that is, for an
odd number d − 3 of fives, with 2, 324 and 622 among them. For all odd d ≥ 11, that is, an even number d − 3 ≥ 8 of
fives, with 633, the draft
`notes/draft-L017-even-fans.md` has one, a proof by 113 cases checked by program. 24 and 567 have lists.) What was tried:

- *A merge alone.* For d = 6, …, 13 no merge that passes Lemma C has only constant colourings that extend.
- *A merge and a uniform list.* The fewest constant colourings that do not extend, among merges with none in C′,
  are 2, 3, 7, 12, 26, 39, 80 for d = 6, …, 12. For odd k there is a merge with a uniform description. Let p, q,
  t be the ring vertices that see only A and the ends of the run, t next to the first five, and x₀, …, x_k the
  others in order. Merge t, p in one block and x₁, x₃, …, x_k in another. The constant colourings that do not
  extend are those in which q has the colour of the odd x's and the even x's are not all equal. Their number is
  3^((k−1)/2) − 1, that is 2, 8, 26, 80 for k = 3, 5, 7, 9, and none is in C′. One argument would have to treat
  a number of colourings that grows like this.
- *The Kempe steps found by computer.* For k = 3 and 5 they are 5 to 7 deep, with different splits at each depth
  and no visible repetition.
- *Lemmas on parts.* Theorem 4 of the draft L008 (two adjacent vertices, one of free degree) needs a condition
  on the colours round the part that the colourings above do not satisfy at the first five (by hand).
- *Induction on d.* Deleting the first five and adding two edges turns the fan for d + 1 into the fan for d in a
  smaller graph. But this gives a colouring in which the deleted vertex may see all four colours. Not pursued.

## 2. One free degree, everything else fixed

Take configurations of the list that are the same except for the degree of one vertex. There are 345 such
families with at least two members in the list (338 with two, 7 with three). They hold 408 of the 633. For each
the members with other degrees of this vertex were built.

- *One degree above the largest member of the list.* For 49 families this member has ring size at most 12; none
  of the 49 passes. For 105 more it has ring size 13; 3 of them pass, in the families {105, 109}, {242, 250} and
  {427, 465}. For the other 191 families the ring size is 14 or more, and nothing was computed.
- *Below the smallest member.* This could be computed for 55 families; in 54 of them all lower members pass.

So in these families the members of the list stand at the upper end, as far as the tests see. No family of this
kind was found that passes for every degree.

## 3. Repeated blocks: a run made longer

Let u, w be consecutive neighbours of a vertex A of K whose common region other than the one with A lies outside
of K. Put a new vertex of degree 5 (or 6) between u and w, joined to A, u and w; the degree of A goes up by one.
Doing this again at the same place gives a family with a longer and longer run of fives (or sixes). 634 such
families have at least two members in the list; 74 have three or more, and these 74 hold 158 configurations. The
largest:

| Members in the list | Members up to ring size 13 |
|---|---|
| 2, 24, 324, 567, 622, 633 (the fans of section 1) | D D D D D D D |
| 4, 26, 327, 570, 623 | X M M M M M |
| 5, 27, 329, 572 | D D D D D D |
| 7, 32, 335, 577 | D M D D D |
| 26, 111, 402, 598 | M D D D D |
| 35, 337, 578, 628 | M D D D |
| 26, 328, 571, 624 | M – D D D |

(The "–" is 328 itself; its contract in RSST's file has not been tried in this test.) In 64 of the 74 families
every member up to ring size 13 passes; these hold 143 configurations of the list (132 up to ring size 13).

*Why this gave no proof.* For each member up to ring size 12 the merge was taken that leaves the fewest constant
colourings not extending, with none in C′. The run is made longer by a five in some families and by a six in the
others. The behaviour of this number along the 74 families:

| Behaviour, up to ring size 12 | Families |
|---|---|
| grows at every step (for the fans 2, 3, 7, 12, 26, 39; for 5, 27, … it is 1, 5, 15, 21, …) | 36 |
| does not grow at every step (for example 1, 0, 1 for 8, 19, 100, and 31, 29 for 18, 81) | 10 |
| some member has no such merge | 17 |
| only one member up to ring size 12 | 11 |

Where the number grows, one argument would have to treat a growing number of colourings; for the fans no such
argument was found. For the other families the numbers show no obstacle, but these families were not studied one by
one. 8, 19 and 100 are wheels of L009, where there is a proof for every length.

(Later, 2026-12-25: the draft `notes/draft-L019-rows-of-fives.md` treats 5, 27, 329, 572 with every longer member at
once, although the number grows: the words that are left over fall into finitely many kinds that do not depend on the
length. It does the same for the families of 8 and 344, of 38 and 583, of 24 and 113, and of 405; only the first of
these has a proof in words, the others have tables that programs have checked. The outside project named there had
reported the statements before.)

*What the count of families above leaves out* (added 2026-12-25). It asks that both neighbours u, w of the new vertex
lie in K. A run may also end at a vertex of the ring; such families are not among the 74. If they are counted too,
there are 144 with at least three members of consecutive hub sizes, and 5, 27, 329, 572 begins with 2.
`notes/outside-families.md`, section 4, has the numbers; the program that counted them is not in the repository.

**Corrected here.** The report of this search said that the number grows in all 74 families, and concluded that no
proof with a bounded number of steps is possible with these merges. A second reader found that false: the table above
was counted again from the stored numbers, and for 8, 19, 100, for 18, 81 and for 14, 51 the second reader computed
them anew. The conclusion does not hold.

## 4. Wheels

Five of the 633 consist of a vertex and all its neighbours: 8, 12, 19, 21 and 100. The rims of 8, 19 and 100 can
be cut into single sixes and pairs of neighbouring fives. That case is the draft L009, which holds for every
degree of the hub. This search found it first; its statement and proof stand there and are not repeated.

**A remark corrected here.** The report of this search said that the cutting of the rim need not be unique,
"e.g. for four consecutive fives". That is wrong for a rim that contains a six: there is then only one cutting,
because each run of fives between two sixes has to be cut into pairs from its first vertex on. Only a rim of
fives alone, with an even number of them, has two cuttings.

In 12 and 21 the rim has one single five, so the ring size is odd and the merge of L009 does not exist. The
report ended with "no lemma for 12, 21". Meanwhile Theorem A of the draft L010 settles, with another merge, the
rims made of one single five and such units for every even degree of the hub; 21 is a member. In 12 the hub has
the odd degree 5. There the same merge leaves some colourings over, and a short list settles them.

An early version of the program for wheels marked every ring vertex seen by two fives as belonging to a pair.
For four consecutive fives that is wrong. The program was corrected and its first output thrown away.

## 5. Sub-configurations

If a proper part of one of the 633 did not appear in a minimal counterexample, one proof would settle every
configuration that contains it. All proper sub-configurations with ring sizes 6 to 12 were tested: 1718
different ones (3, 4, 16, 48, 164, 444, 1039 for ring sizes 6 to 12), each with every merge that passes Lemma C
(3.6 million in all) and every contract of one edge. **None passed.** This says nothing about larger contracts.
Parts with ring size 13 or 14 were not tested. The 633 do not contain each other (`notes/stage2-structure.md`,
section 3).

## 6. Literature, seen in search extracts only

No paper was opened: the network refused the sites. What follows comes from the summaries of two web searches
and may be inaccurate.

- A chapter "Computer-Based Proofs of Four Color Conjecture" (Springer) lists as reducible: a vertex all of
  whose neighbours have degree 5, and a vertex of even degree all of whose neighbours have degree 6 (Birkhoff
  1913, *The reducibility of maps*, Amer. J. Math. 35); a vertex of degree 5 all of whose neighbours have degree
  6 (Winn 1937). These are families with a free degree, or members of one. In agreement with this, the wheel of
  d fives is D-reducible for d = 5, …, 14, and the wheel of d sixes passes test M for d = 5, 6, 7.
- R. Wilson, *The Four-Color Theorem 1852–1976*, Notices AMS: Franklin (1922) found further reducible
  configurations, among them a pentagon next to three pentagons and a hexagon next to four pentagons and two
  hexagons.
- A. Bernhart, *Another reducible edge configuration*: title and one sentence only.
- No statement about a vertex of degree d with d − 3 consecutive fives was found in the extracts. That is no
  evidence that there is none.

## 7. Limits

- Ring sizes reached: 12 for one free degree and its lower members (13 for the member above the largest), 13 for
  repeated blocks, 14 for fans and wheels, 12 for sub-configurations.
- Tests D, M and X only, as described above; "–" is no statement about reducibility.
- The numbers of sections 2, 3 and 5 were computed once, by one set of programs that is not in the repository.
