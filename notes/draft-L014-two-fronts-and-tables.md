# L014 — Two fronts behind a seven, and case tables for configurations without a hub

**Status:** draft (hand proofs and tables; the finite steps are checked by computer, see section 7; not adopted; not
formalized). Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* Three readers, one after the other. The first went through an earlier version and refuted no proof, but found a
gap (a symmetry was used without a reason) and wrong statements about the text; they were mended. The second read the
mended text with programs written separately, carried out Theorem T by pencil for 70 and 71 and the table of 26 completely,
refuted nothing, and asked for ten corrections. The third read this file and the tables in `results/case_tables/`, again with
separate programs, and refuted no proof and no line of a table; the counting and some wording were wrong, and by the mended
count 11 and 33 are candidates and no longer results. See "Record" at the end. These last changes have been read by nobody else.

**What it rests on.** Section 1 of the **draft** [L010](draft-L010-merge-and-walk.md), whose terms are used without
repeating them: 4-colouring, minimal counterexample T, configuration K, ring 1, …, r, free completion, "appears", the set S
with (S1), (S2), (S3); Lemma C with its parts C1, C3, C4; split, pattern, block, p ~ q, arc facts (i) and (ii); walk, free
and forced, the Walk Lemma (a), (b); window. Sections 3 and 4 use besides Lemma 1 of the **draft**
[L012](draft-L012-added-edges.md) on added edges, with its terms *word* and *drawable*. Through these it rests on the
adopted L004 and the **draft** L007, and on the statements (2.1) and (3.3) of Robertson, Sanders, Seymour and Thomas (RSST),
*The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997), as those drafts quote them. The paper was not opened.

**Theorem T may rest on L021 instead.** The later draft [L021](draft-L021-one-foundation.md) proves the facts that Theorem T takes from
section 1 of L010, but for the Walk Lemma, which is proved there, from (2.1) alone. With it neither L004 nor L007 nor (3.3) is needed for
Theorem T. Section 2 would stay word for word; section 5 of L021 names the paragraphs that would change.

**Sections 3 and 4 may rest on L021 and L021b instead of L004, L007 and (3.3).** The draft
[L021b](draft-L021b-foundation-for-lists.md), which continues L021, proves Lemma 1 of L012 on added edges and the use of symmetries in
section 3 from L021, so from (2.1) alone. Of L012 the terms *word* and *drawable* and the ways to count are then still used, of L010
the terms. No table changes; section 5 of L021b names the passages that would change.

**Later: L018.** The draft [L018](draft-L018-ring-11-and-shorter.md) has shorter derivations by both columns of L012 (List / Word by word) for 11,
13, 14, 26, 29, 31, 33, 115, 325, 326, 329 (59 / 100) and 567 (59 / 93). 14, 31, 325, 326, 329 and 567 are within 60 by List there, none by Word
by word; 26 (67 / 78) is within 60 by neither. For 71 and 72, proved here in words, it has lists with
59 / 145 and 50 / 114. The sentences here on "the shortest" and on what stays a candidate do not take this into account.

*Words.* A *hub* is a vertex of K without a neighbour on the ring. A *six* is a vertex of degree 6, a *five* one of degree 5,
a *seven* one of degree 7. D(p) is the block of the pattern that contains the position p. Words that differ only by the
names of the colours count as one. In the tables a colour is often said to stand "at" a position or a vertex.

**What is claimed.**

- **Theorem T** (section 2, in words, with a free parameter): nine configurations with a hub, 45, 46, 70, 71, 72, 92, 93, 107
  and 108. New among them are **70, 71 and 72**: L011 has for them only candidates with lists of 33, 33 and 56 lines. Of
  the lists only one window is left for each configuration with m = 4: five swaps for 45 and 72, four for 46, 70 and 71.
- **Case tables** (sections 3 and 4) for seven configurations without a hub: 26 of ring size 9 and 14, 30, 31, 113, 325 and
  326 of ring size 10. **They are tables, not arguments in words**, and whether they are short depends on how one counts, see
  below. Nine more, with more than 60 things to check by the main count, are *candidates*, not results.

<!-- BEGIN TABLES -->
| Configuration | Ring | Merge | Added edges | Words | Not extending | Steps | Words with patterns | Things to check |
|---|---|---|---|---|---|---|---|---|
| 26 | 9 | {1, 6, 8}, {3, 5} | none | 27 | 19 | 15 | 185 | 53 |
| 14 | 10 | {3, 5, 7, 9} | 1–3 | 54 | 5 | 6 | 74 | 38 |
| 30 | 10 | {1, 5}, {7, 9} | 1–3, 6–10 | 72 | 18 | 11 | 323 | 53 |
| 31 | 10 | {1, 3, 5, 7} | 1–9 | 54 | 13 | 10 | 277 | 42 |
| 113 | 10 | {1, 7, 9}, {3, 5} | 2–6 | 54 | 20 | 8 | 310 | 47 |
| 325 | 10 | {1, 3, 9}, {4, 6, 8} | none | 41 | 33 | 7 | 269 | 40 |
| 326 | 10 | {1, 3}, {5, 7}, {8, 10} | 1–5 | 54 | 6 | 10 | 109 | 49 |
| 9 (candidate) | 10 | {1, 6}, {2, 4}, {8, 10} | none | 54 | 46 | 15 | 271 | 71 |
| 10 (candidate) | 10 | {1, 9}, {4, 6} | 1–3, 1–4, 4–8 | 72 | 38 | 18 | 381 | 80 |
| 11 (candidate) | 10 | {1, 9}, {2, 4}, {5, 7} | 1–5 | 54 | 10 | 16 | 218 | 67 |
| 13 (candidate) | 10 | {1, 9}, {4, 6} | 1–4, 1–7, 2–4 | 72 | 14 | 18 | 253 | 76 |
| 29 (candidate) | 10 | {1, 7}, {3, 5} | 1–3, 1–9 | 72 | 28 | 13 | 364 | 64 |
| 33 (candidate) | 10 | {1, 5, 7, 9}, {2, 4} | none | 41 | 29 | 14 | 632 | 66 |
| 329 (candidate) | 10 | {1, 9}, {2, 8}, {3, 5} | 2–6 | 54 | 19 | 18 | 261 | 73 |
| 567 (candidate) | 10 | {1, 9}, {3, 5}, {6, 8} | 2–6 | 54 | 6 | 11 | 155 | 64 |
| 115 (candidate) | 11 | {1, 3}, {4, 6, 8}, {9, 11} | none | 81 | 13 | 19 | 359 | 90 |
<!-- END TABLES -->

"Words" is the number of words that the merge and the added edges allow, "Not extending" the number of those that the table
has to settle. "Words with patterns" is the number of pairs of a word of a step and a pattern that a program goes through.

**How things are counted.** *Things to check*, the main count: one for each pair of ring vertices in the table of paths; one
for each colouring that extends words; one for "no word is missing"; one for each symmetry (that it is one); and the *cases*:
one for each line of a step, and one more for each further result that is named in the line; "step 3, 4" names two, as "step 3
or step 4" would, because the reader has to find which of them holds. **This count is kind.** A line stands for several words and
for many patterns; "no word is missing" means looking through all words; a colouring in a line has to be compared with the word,
and is not counted. Lists of swaps, as in L012, are counted there in a stricter way. So the
second table gives four other counts:

- *Word and line*: in place of the cases, one for each word of a step together with each line that is used for this word.
  This is neither of the columns of L012. It is smaller than the main count for 11, 13, 14, 115, 326 and 567, because it counts
  several results in one line once.
- *By the rule of L011*: one for each line and one more for each colouring that is named in it. L011 counts "one for each
  case of a Kempe step and one more if a new colouring has to be checked there"; this is how that rule is read here.
- *List (L012)* and *Word by word (L012)*: the two columns of L012. In place of the cases stands one for each word of a step
  together with each new word that its swaps give, over all patterns; one is added for each word that is settled only by a
  symmetry, whether it extends or is led to a step; the symmetries themselves are not counted. The second column has one for each
  word that extends, by a symmetry or not, in place of one for each colouring; so there only the words that are led to a step by
  a symmetry are added.

<!-- BEGIN COUNTS -->
| Configuration | Things to check | Word and line | By the rule of L011 | List (L012) | Word by word (L012) |
|---|---|---|---|---|---|
| 26 | 53 | 59 | 67 | 94 | 101 |
| 14 | 38 | 36 | 48 | 61 | 94 |
| 30 | 53 | 67 | 73 | 113 | 160 |
| 31 | 42 | 50 | 57 | 121 | 158 |
| 113 | 47 | 73 | 64 | 106 | 135 |
| 325 | 40 | 50 | 46 | 102 | 109 |
| 326 | 49 | 45 | 61 | 74 | 108 |
| 9 (candidate) | 71 | 84 | 88 | 154 | 160 |
| 10 (candidate) | 80 | 85 | 99 | 176 | 199 |
| 11 (candidate) | 67 | 62 | 84 | 108 | 136 |
| 13 (candidate) | 76 | 67 | 98 | 118 | 156 |
| 29 (candidate) | 64 | 77 | 83 | 147 | 181 |
| 33 (candidate) | 66 | 89 | 85 | 171 | 182 |
| 329 (candidate) | 73 | 76 | 93 | 137 | 164 |
| 567 (candidate) | 64 | 57 | 79 | 86 | 114 |
| 115 (candidate) | 90 | 87 | 111 | 153 | 213 |
<!-- END COUNTS -->

**All seven stay within about 60 only by the main count.** By word and line 14, 26, 31, 325 and 326 have at most 60, by the rule
of L011 14, 31 and 325, by the column "List" of L012 none (14 has 61), and by its column "Word by word" none. In particular 26
has 53 things to check by the main count, but 94 (list) and 101 (word by word) counted as in L012, which is *more* than the
78 and 92 of the list for 26 in L012, a candidate there. What the tables here gain is real only for a reader who
takes a question "is p in the same block as q?", asked once for all patterns and several words, as one thing. The line
between results and candidates is a line of the rule as well: 29 and 567 have 64. If a list of steps counted once, 11 and 33
would have 59 and 57 and be within 60; an earlier version counted so without saying it.

## 1. Added edges

Only sections 3 to 5 use them. An *added edge* x–y is drawn, together with a merge, across the disc that is left when K is
taken out. **Lemma 1 of L012** says: if the merge is proper, non-crossing and safe, if it is drawable together with the added
edges, and if the conditions (a) and (b) stated there hold for the images of the ends, then S contains a word that is constant
on every block and has different colours at the two ends of every added edge. Its proof is not repeated here. For Theorem T
there are no added edges, and (S2) is enough.

## 2. Theorem T: a seven with a triangle behind it — 45, 46, 70, 71, 72, 92, 93, 107, 108

*Notation.* K is a hub h of degree m + 1 with the rim s, x₁, …, x_m, and three more vertices y₁, y₂, y₃. The vertex s is a
seven. The vertices y₁, y₂, y₃ are adjacent to each other, and s is adjacent to y₁ and y₂. The vertices y₁ and y₃ are fives;
y₂ is a five (*front of the first kind*) or a six (*front of the second kind*). The rest x₁, …, x_m of the rim is a *row of
units*: it is cut into single sixes and pairs of neighbouring fives. We write 6 for a six and P for a pair, so 66P6 is a row
with m = 5. The ring is, in order,

    1, 2, 3, 4, z, n₁, B, …, B, n_m        with z = 5 (first kind),
    1, 2, 3, 4, 5, z, n₁, B, …, B, n_m     with z = 6 (second kind).

Here y₁ sees 1, 2; y₃ sees 2, 3, 4; y₂ sees 4, z, and in the second kind also 5; s sees z and 1; x₁ sees z; x_m sees 1. B is
the set of ring vertices shared by neighbouring units. Every x_j sees one more ring vertex n_j, its *label*: the middle one of
a six, the shared one of a pair (so the two fives of a pair have the same label vertex). Hence n₁ = z + 1 and n_m = r, the last
ring vertex. We write n_j also for the colour of this vertex. (The first front is that of Theorem C of L010, the second that
of Theorem F of L011.)

**Theorem T.** Let m ≥ 4. If m is odd, or if m = 4 and the row contains a pair, then K does not appear in a minimal
counterexample.

*Merge.* A = {1, z} ∪ B is one block, {2, 4} the other. It is proper, and it is non-crossing, as 2 and 4 lie between z and 1
and no other vertex of A does. **Safety** (C4 inside a block, C3 or C1 across). Two vertices of A are shared by two pairs of
neighbours of the rim R₀ = s, R₁ = x₁, …, R_m = x_m; let u be shared by R_i, R_{i+1}, and w by R_j, R_{j+1}, where j is reached
from i by g ≤ (m + 1)/2 steps round the rim. Take

- u, R_{i+1}, w if g = 1 (counted on the sides: h; the middle ring vertex of the six R_{i+1}, or y₁ if R_{i+1} = s);
- u, R_{i+1}, R_{i+2}, w if g = 2 (h; the ring vertex shared by R_{i+1} and R_{i+2});
- u, R_{i+1}, h, R_{j+1}, w if g ≥ 3 (then m ≥ 5, and at least two rim vertices are on each side).

For the other pairs, in both kinds:

<!-- BEGIN PATHS -->
| Pair | Path | Counted on the two sides |
|---|---|---|
| 2, 4 merged | 2, y₃, 4 | y₁; ring vertex 3 |
| 1, 2 different | common neighbour y₁ | |
| z, 4 different | common neighbour y₂ | |
| 1, 4 different | 1, y₁, y₂, 4 | s; y₃ |
| z, 2 different | z, y₂, y₁, 2 | s; y₃ |
| v, 2 different, for v ∈ B shared by x_j, x_{j+1} | 2, y₁, s, h, x_j, v | y₂, y₃; x_{j+1}, ring vertex 1 |
| v, 4 different, for v ∈ B shared by x_j, x_{j+1} | 4, y₂, s, h, x_{j+1}, v | y₁, y₃; x_j, ring vertex z |
<!-- END PATHS -->

*Constant colourings.* Let A have the colour a and 2 and 4 the colour b. The labels are b, c or d; the vertex 3 is a or, after
renaming, c. If 3 = c we speak of a *c-word*, if 3 = a of an *a-word*. In the second kind 5 is c or d, and for a-words we
rename so that 5 = c. In all tables below h = a, unless something else is said. Where h = a, the x_j form a walk: x_j
differs from n_j and from x_{j−1}, x₁ also differs from s, and x_m differs from s. (Where h = c, in 2.2, the x_j are given one by one.)

> **Rule.** A c-word extends if the walk from b along n₁, …, n_m is not forced to b: take h = a, s = b, y₃ = a, and for y₁, y₂
> the colours c, d in the order for which y₂ ≠ 5 (in the first kind any order).

### 2.1 c-words

Let κ be a c-word for which the walk from b is forced and returns to b. If this walk avoids c, it alternates between b and d;
then all labels are c and m is even. This word (in the second kind: these two words, 5 = c and 5 = d) is called W and settled
first, in 2.2. Otherwise let i be the first time with x_i = c, and Q the vertex n_i. The labels before Q are c; Q is b or d;
x_{i−1} is the other one of b, d, call it β; and i < m, because the walk ends in b.

<!-- BEGIN CASES K -->
| Case | For | Split | If | Swap | h, y₃, y₂, y₁, s | The x_j |
|---|---|---|---|---|---|---|
| K1 | first kind, or 5 = d | ac \| bd | 2 ≁ Q | D(2) | a, a, c, b, d | walk from d, end not d |
| K2 | first kind, or 5 = d | ac \| bd | 2 ~ Q | D(z) | a, d, a, c, d | d and b in turn from s to x_{i−1}; x_i = β; walk on, end not d |
| K3 | 5 = c | ab \| cd | 3 ~ 5 | {4} | a, d, b, c, d | walk from d, end not d |
| K4 | 5 = c | ab \| cd | 3 ≁ 5 | D(3) | a c-word with 5 = d, after the exchange of the names c and d | |
<!-- END CASES K -->

*K1.* The positions 4 and, in the second kind, 5 are b or d after the swap, whether or not they are in D(2), so the colours
fit. The labels before Q are still c, and Q is unchanged. So the new walk from d is the old one with b and d exchanged up to
time i − 1, and there it is at the colour of Q: step i is free. By the Walk Lemma (a) some walk ends in a colour other than d.

*K2.* The stretch Z from z to the position before Q has only the colours a and c, so it is one arc. Between 2 and Q lie the
arc {3}, the arc Y that consists of 4 (and 5), and Z. If 2 ~ 4, then {3} and Z are blocks by arc fact (i); if not, {3} ∪ Z is a
block by arc fact (ii). In both cases D(z) consists of Z and perhaps 3. After the swap z and the vertices of B before Q are c,
and the labels before Q are a. So x_j with j < i sees a and c and is b or d; x_i sees c, Q and h = a, so it is β, and this is
not x_{i−1}, because the alternation now starts with s = d and not with b. From β we go on along n_{i+1}, …, n_m. If the walk
from β were forced to d, compare it with the old walk, which goes from c to b, forced, along the same labels: by the Walk Lemma
(b) the ends {b, d} would be the starts {c, β}, which is false. So there is a walk that does not end in d.

*K3.* Between 3 and 5 lies only 4, so {4} is a block. If the walk from d were forced to d, then by the Walk Lemma (b), applied
to the starts b and d, all labels would be c and m would be even. This is the word W, which was excluded.

*K4.* The block D(3) contains neither 5 nor any position coloured a or b. After the swap 3 = d and 5 = c. This word is settled:
by the rule, as a word W, or by K1 and K2.

### 2.2 The words W

Let m = 4, all labels c. By the shape of the row one of the following families of swaps is used. For each row of units the
swaps named in its lines are at single arcs that follow each other on the ring, and there are at least half as many of them as
change edges; so for every pattern one of them is a block (a window, L010, section 1).

<!-- BEGIN CASES W -->
| Row | Split | Swap | Result |
|---|---|---|---|
| 6P6 | ab \| cd | {n₁}, {n₂} or {n₄} | rule |
| 6P6 | ab \| cd | {z+2} | h = c, s = b, y as in the rule; x = d, a, b, d |
| 6P6 | ab \| cd | {z+4} | h = c, s = b, y as in the rule; x = d, b, a, d |
| P66 or PP | ad \| bc | the arc of 2 | rule |
| P66 or PP | ad \| bc | the arc of z | h = c, s = b, y₃, y₂, y₁ = a, c, d if 5 = d and d, a, c if not; x = a, d, b, d |
| P66 or PP | ad \| bc | {n₁} | rule |
| P66 or PP | ad \| bc | {z+2} | h = c, s = b, y as in the rule; x = d, a, b, d |
| 66P | ad \| bc | {r−1} | h = c, s = b, y as in the rule; x = d, b, a, d |
| 66P | ad \| bc | {r} | rule |
| 66P | ad \| bc | {1} | h = c, s = b, y₃, y₂, y₁ = d, c, a if 5 = d and a, d, c if not; x = d, b, d, a |
| 66P | ad \| bc | the arc of 2 | rule |
<!-- END CASES W -->

In the table "if 5 = d" speaks of the ring vertex 5 of the second kind; in the first kind the other colours, after "and", are taken.

*Why the rule applies.* In the lines marked "rule" that change one label vertex the walk from b meets a free step. For the row
6P6: with n₁ = d it goes to c, and the next label is c; with n₂ = n₃ = d it is at d at time 1; with n₄ = d it is at d at time 3.
For P66 and PP with n₁ = n₂ = b the first step is free. For 66P with n₃ = n₄ = b the walk is at b at time 2. (This is not so for
every change of one label vertex: for P66 with n₁ = n₂ = d the walk b, c, b, d, b is forced.) The arc of 2 under ad | bc consists
of 2, 3, 4 (and of 5, if 5 = c); swapping it is, after the exchange of the names b and c, the same as changing all labels to b,
and then the first step is free. So no c-word is in S.

### 2.3 a-words

Now 3 = a, and 5 = c in the second kind. In both splits ac | bd and ad | bc the positions 2 and 4 have the same type and {3} is
the only arc between them.

<!-- BEGIN CASES A -->
| Case | For | Split | If | Swap | h, y₃, y₂, y₁, s | The x_j |
|---|---|---|---|---|---|---|
| A0 | all | ac \| bd or ad \| bc | 2 ~ 4 | {3} | a c-word | |
| A1 | n₁ = c or n_m = c | ac \| bd | 2 ≁ 4 | D(2) | a, c, d, b, c | walk from c, end not c |
| A2 | n₁ = b | ad \| bc | 2 ≁ 4 ~ n₁ | {z} | a, c, a, d, b | x₁ = c, walk on, end not b |
| A3 | n₁ = b | ad \| bc | 4 ≁ 2 ~ n₁ | {3, z} | a, c, a, d, b | x₁ = c, walk on, end not b |
| A4 | n₁ = b | ad \| bc | 2 ≁ 4, n₁ ≁ 2, n₁ ≁ 4 | D(n₁) | an a-word with n₁ = c | |
| A5 | second kind, n₁ = d | ab \| cd | 5 ~ n₁ | {z} | a, d, a, c, d | x₁ = c, walk on, end not d |
| A6 | second kind, n₁ = d | ab \| cd | 5 ≁ n₁ | D(5) | an a-word with n₁ = c, after the exchange of the names c and d | |
<!-- END CASES A -->

*A1.* After the swap 2 = d, and 1, 3, 4, 5, z have the colours they had; so the five colours fit. The labels c have stayed c. If
n₁ = c, the first step of the walk from c is free; if n_m = c, no walk ends in c. *A2.* Under ad | bc the only arc between 4 (or
5) and n₁ is {z}. *A3.* Between 2 and n₁ lie the arcs {3}, {4} (or {4, 5}) and {z}; as 2 ≁ 4, the set {3, z} is a block by arc
fact (ii). In A2 and A3 the vertex x₁ sees d, b and h = a. *A5.* Here x₁ sees b, d and a. A walk as wanted in A2, A3 and A5
exists unless

> (∗) the walk from c along n₂, …, n_m is forced to n₁.

*First kind.* Here c and d play the same part, since no vertex 5 fixes c. So A1 also settles the words with n₁ = d or n_m = d. If
n₁ = b and n_m = b, then (∗) is false, because a walk does not end in the colour of its last label. So every a-word is settled,
and with 2.1 no constant colouring is in S, against (S2).

*Second kind.* Let κ be an a-word that is not settled yet. Then n₁ is b or d, (∗) holds, and n_m ≠ c by A1; moreover n_m ≠ n₁,
because n₁ is the end of the walk. So {n₁, n_m} = {b, d}. Also:

> (∗∗) The walk from c along n₁, …, n_m is not forced to c.

If it were, it would be at n_m at time 1 (the colour other than c and n₁). Then the walks along n₂, …, n_m from n_m and from c
would both be forced, with the ends c and n₁. By the Walk Lemma (b) the two ends are the two starts, but n₁ ≠ n_m.

Take ac | bd. By A0 we may assume 2 ≁ 4. All labels stand on the ring between 4 and 1, from n₁ to n_m.

<!-- BEGIN CASES B -->
| Case | If | Swap | h, y₃, y₂, y₁, s | The x_j |
|---|---|---|---|---|
| B1 | n_m ≁ 2, n_m ≁ 4, n_m ≁ n₁ | D(n_m) | an a-word with n₁ = n_m | |
| B2 | n_m ≁ 2, and n_m ~ 4 or n_m ~ n₁ | D(2) | a, c, d, b, c | walk from c, end not c |
| B3 | n_m ~ 2 ~ n₁ | {4} | a, c, b, d, c | walk from c, end not c |
| B4 | n_m ~ 2 ≁ n₁ and n₁ = d | {1} | a, c, d, a, b | the walk of (∗) |
| B5 | n_m ~ 2 ≁ n₁ and n₁ = b | {1} ∪ D(2) | a, c, d, a, b | walk from b along n₁, …, n_{m−1}, end not d; x_m = d |
<!-- END CASES B -->

*B1.* The new word is an a-word with n₁ = n_m, so (∗) fails for it and it is settled by A1 to A6. *B2.* No label is in D(2): if
n_m ~ 4, all labels up to n_m lie between two positions of this block and 2 does not; if n_m ~ n₁, the same holds for the block of
n₁. So the labels are unchanged, and by (∗∗) there is a walk. *B3.* The only position of type bd between 2 and n₁ is 4, and 4 ≁ 2;
so {4} is a block. The labels are unchanged, and by (∗∗) there is a walk. *B4, B5.* The only arc between n_m and 2 is {1}, so it
is a block. After its swap 1 = c. *B4.* Now n₁ = d, n_m = b. In (∗) x_m = n₁ = d; it sees n_m = b, 1 = c and h = a. And x₁ = c
differs from s = b. *B5.* Now n₁ = b and n_m = d, and n_m becomes b, while n₁ is unchanged. The first step from b is free, so by
the Walk Lemma (a) a walk along n₁, …, n_{m−1} can end in a colour other than d. Then x_m = d sees b, c and a.

So no constant colouring is in S, against (S2). ∎

**The nine configurations.** "K" gives the vertices h; s; y₁, y₂, y₃; x₁, …, x_m, and "Ring" the ring vertices that play the parts
of 1, 2, …, r. The table has every configuration of RSST's list with one of these fronts and m ≥ 4 whose ring has at most 14
vertices, that is, all of them; none has m = 4 and the row 6666.

<!-- BEGIN MEMBERS -->
| Configuration | Kind | Row | K | Ring | Pairs for safety | Things to check | By the rule of L011 |
|---|---|---|---|---|---|---|---|
| 45 | first | 6P6 | 15; 11; 12, 13, 17; 14, 18, 19, 16 | 1 2 3 4 5 6 7 8 9 10 | 15 | 29 | 34 |
| 46 | first | P66 | 15; 11; 12, 13, 17; 14, 18, 19, 16 | 1 2 3 4 5 6 7 8 9 10 | 15 | 30 | 36 |
| 70 | second | 66P | 14; 12; 17, 16, 20; 15, 19, 18, 13 | 1 11 10 9 8 7 6 5 4 3 2 | 15 | 40 | 50 |
| 71 | second | P66 | 14; 12; 16, 17, 20; 13, 18, 19, 15 | 7 8 9 10 11 1 2 3 4 5 6 | 15 | 40 | 50 |
| 72 | second | 6P6 | 16; 12; 13, 14, 18; 15, 19, 20, 17 | 1 2 3 4 5 6 7 8 9 10 11 | 15 | 39 | 48 |
| 92 | first | 66P6 | 17; 13; 15, 14, 19; 18, 21, 22, 20, 16 | 5 4 3 2 1 12 11 10 9 8 7 6 | 21 | 31 | 35 |
| 93 | first | P666 | 17; 13; 14, 15, 19; 16, 20, 22, 21, 18 | 1 2 3 4 5 6 7 8 9 10 11 12 | 21 | 31 | 35 |
| 107 | second | 66P6 | 18; 14; 15, 16, 20; 17, 21, 23, 22, 19 | 1 2 3 4 5 6 7 8 9 10 11 12 13 | 21 | 41 | 48 |
| 108 | second | P666 | 18; 14; 15, 16, 20; 17, 21, 23, 22, 19 | 1 2 3 4 5 6 7 8 9 10 11 12 13 | 21 | 41 | 48 |
<!-- END MEMBERS -->

*The count.* Pairs for safety + 1 rule + 1 for i and W + cases K1, K2 (second kind: K1 to K4) + for m = 4 the words W: 1 window and
one for each line of the table in 2.2, 3 for the row 6P6 and 4 for the others + a-words: first kind A0 to A4 and 1 for "every a-word
is settled"; second kind A0 to A6, 2 for (∗∗) and for who is left, and B1 to B5. *By the rule of L011* there is one more for each new
choice of colours h, y₃, y₂, y₁, s in the tables, the rule itself apart (B2 repeats A1, A3 repeats A2, A5 repeats K2, B5 repeats B4). For
the words W this means the choices that differ, whether they stand in two lines or in one line for 5 = c and for 5 = d: one for 45,
where {z+2} and {z+4} have the same, two for 46 and 72, three for 70 and 71. **This column is to be compared with the counts of
L010 and L011.** There 92 and 93 have 30 and 107 and 108 have 46. So for these four Theorem T is not shorter; it is one argument for
both fronts. For odd m it needs no list and no condition on the row (for m = 4 there is the table of the words W), where Theorem F asked for a
pair that is not x₂x₃, and Theorem C, for m = 5, for some pair. The idea is to look only at the first and the last label of an a-word.

## 3. How to read a case table

The files are `results/case_tables/configuration-NNN.txt`; `src/check_case_tables.py` describes the format. The lists of
neighbours, the table of paths and "condition (b)" are written as in the files of L012 and read as section 1 of L012 says. A
word is *allowed*, or *constant*, if it has one colour on every block and different colours at the two ends of every added edge.

*Words that extend.* A line gives colours for the vertices of K in the order of their numbers, and says which words they fit: "3 ≠
b, d" says that b and d are used at neighbours of the ring vertex 3 or of a vertex merged with it. In the heading two positions
get the names a and b; the names c and d may still be exchanged. If K has a symmetry, a line also settles the images of the words
it fits, since a symmetry carries words that extend to words that extend. So a word that fits no line has to be tried again after
each symmetry. In 14, 8 of the 49 words that extend fit no line; the same happens in 10, 11, 13, 29, 326 and 567. These words are
listed under "by symmetry": "extend, read i₁ i₂ …: w" means that the letters of w at the positions i₁, i₂, … in this order form
a word that fits a line.

*Steps.* A step names one or more words and a split. Its lines are read from above: **the first line whose condition holds is
used**, so "otherwise" means that no condition above it holds. The condition is a question about the pattern, p ~ q or p ≁ q, or
about the colour of a position in the word. (Positions of different type are never in one block; then p ≁ q holds.) Next stands
the union of blocks that is swapped. As D(p) is a block of the pattern at hand, the swap is legal in every case. Then comes the
result: E with colours of the vertices of K that fit the new word, or "step n", which means that the new word, up to the names of
the colours and a symmetry, is one of step n, an earlier one. "Step i, j, …" means that it is in one of these steps. If several
results stand in a line, joined by "or" or as such a list, one of them holds for each word and pattern, and the reader has to find
which. So by (S1) and (S3) no word of the step is in S. A step may treat a word that is not
allowed; it is there because a later step leads to it.

*Symmetry.* A *symmetry* is a one-to-one map σ of the free completion onto itself that takes neighbours to neighbours and the ring
to the ring; on the ring it is a rotation or a reflection. A line "symmetries" gives the images of 1, …, r. For a word w let σ(w) be
the word that has at the position σ(p) the colour of w at p. The set S belongs to one place of K in T and need not go over into
itself under σ, so a reason is needed why a step may end in "step n" up to a symmetry. Let S_σ be the set of the words σ(w) with w in
S; for the identity this is S. Then (S1) and (S3) hold for every S_σ in place of S: σ takes the colourings of K that extend w to
those that extend σ(w), and the splits, patterns, blocks and swaps of w to those of σ(w).

> **Claim.** If w is a word of a step, no image ρ(w) of w under a symmetry ρ lies in any of the sets S_σ.

*Proof.* We go through the steps in their order. The step for w uses only (S1), (S3) and the claim for earlier steps, so it shows
that w itself is in none of the S_σ. If ρ(w) were in S_σ, then w would be in S_σ′, where σ′ is σ followed by the inverse of ρ; this
has just been excluded. ∎ In particular no image of w is in S. (L012, section 2, has the same fact with placings of K in T.)

The proof does not need that the merge goes over into itself. This is used only to find quickly that no allowed word is forgotten:
in all tables here with a symmetry, **K and the merge go over into themselves, and every added edge into an edge between the same
two blocks as some added edge; so allowed words go over into allowed words.** The added edges themselves need not go over into added
edges: in 14 the edge 1–3 goes to 1–9, but 3 and 9 are in one block.

*Conclusion.* All allowed words extend or occur in a step, up to names and symmetry. So S contains no allowed word, against Lemma 1
of L012 (against (S2) if there is no added edge). Hence K does not appear in a minimal counterexample.

*An example.* In configuration 14, step 1 treats the word abacbdbcac with the split ad | bc. If 2 ≁ 10 in the pattern, then swapping
D(10) leaves 2 as it is, and the colours named fit the new word. If 2 ~ 10, the block of 2 and 10 separates 1 from 3, …, 9; then
D(3) ∪ D(9) is swapped.

## 4. Three tables in full: 26, 14 and 325

The other tables stand only in the files.

**Configuration 26** (ring 9). No symmetry and no added edge is used. L012 has a list for it, with another merge, as a candidate.

<!-- BEGIN FILE 26 -->
```
configuration 26
ring 9
status proof
merge {1, 6, 8} {3, 5}
added edges none
symmetries none
neighbours
10: 2 3 11 12 13 14 1
11: 3 4 5 12 10
12: 11 5 6 13 10
13: 12 6 7 8 14 10
14: 13 8 9 1 10
paths
| 1, 3 different (C1) | common neighbour 10 | |
| 1, 5 different (C3) | 1, 10, 11, 5 | ring 2; 12 |
| 3, 6 different (C3) | 3, 11, 12, 6 | ring 4; 10 |
| 3, 8 different (C3) | 3, 10, 13, 8 | 11; 14 |
| 5, 8 different (C3) | 5, 12, 13, 8 | ring 6; 10 |
| 1, 6 merged (C4) | 1, 10, 12, 6 | 11; 13 |
| 1, 8 merged (C4) | 1, 14, 8 | 10; ring 9 |
| 6, 8 merged (C4) | 6, 13, 8 | ring 7; 10 |
| 3, 5 merged (C4) | 3, 11, 5 | ring 4; 10 |
words that extend, 1 = a, 2 = b
E cabdb  if 3 = d; 4 ≠ a; 7 ≠ d; 9 ≠ b
steps
 1. abdcdacab abdcdadab abdcdadac  split ac | bd
    1 ≁ 6        D(6)           E cbabd
    otherwise    D(5)           E cadbd
 2. abcbcabab abcbcadab abcdcabab  split ac | bd
    2 ≁ 9        D(2)           E badcd
    otherwise    D(1)           E adbcd or E abdcd
 3. abcacadab  split ab | cd
    3 ≁ 5        D(5)           E dbcbc
    otherwise    D(4)           step 2
 4. abdadacad  split ac | bd
    1 ≁ 8        D(7)           E cbadb
    otherwise    D(9)           step 3
 5. abdadabac abdadabad  split ad | bc
    1 ≁ 6        D(6)           E dcbcb
    otherwise    D(2)           step 3, 4
 6. abcacacab abcacacad  split ad | bc
    1 ≁ 6        D(1)           E abdbc
    otherwise    D(3) ∪ D(5)    step 5
 7. abcbcacab abcbcacad  split ab | cd
    3 ~ 5        D(4)           step 6
    5 ≁ 9        D(5)           E dacbc
    otherwise    D(7)           E dabcb
 8. abdbdadad  split ac | bd
    5 ≁ 9        D(4)           step 2, 7
    otherwise    D(6) ∪ D(8)    E cabab
 9. abdcdadad  split ad | bc
    always       D(4) ∪ D(5)    E acbcb or step 8
10. abcdcbcac  split ab | cd
    5 ≁ 7        D(3)           E cbadb
    otherwise    D(6)           step 9
11. abcdcdcac  split ad | bc
    5 ~ 7        D(6)           step 9
    7 ≁ 9        D(5) ∪ D(9)    E dacbc
    otherwise    D(8)           E dabab
12. abcbcbcac  split ac | bd
    2 ≁ 4        D(4)           step 10, 11
    otherwise    D(3)           E cdadb
13. abcacacac  split ab | cd
    1 ~ 4        D(3)           E cbdbd
    4 ≁ 8        D(4)           step 8, 12
    4 ≁ 6        D(6) ∪ D(9)    E cbadb
    otherwise    D(7)           step 4
14. abdadacac  split ab | cd
    5 ~ 7        D(6)           E cbadb
    3 ≁ 7        D(7)           step 6, 13
    otherwise    D(5)           E cbdbd
15. abcacabab  split ac | bd
    2 ≁ 9        D(2)           step 5, 14
    otherwise    D(4) ∪ D(8)    E cbdad
count
9 pairs, 1 colouring, 1 (no word is missing), 42 cases: 53
word and line: 59
by the rule of L011: 67
as in L012, list: 94
as in L012, word by word: 101
```
<!-- END FILE 26 -->

**Configuration 14** (ring 10), with a symmetry and an added edge.

<!-- BEGIN FILE 14 -->
```
configuration 14
ring 10
status proof
merge {3, 5, 7, 9}
added edges 1-3
symmetries (1 10 9 8 7 6 5 4 3 2)
neighbours
11: 13 14 15 16 1 12
12: 2 3 13 11 1
13: 3 4 5 14 11 12
14: 5 6 7 15 11 13
15: 7 8 9 16 11 14
16: 9 10 1 11 15
paths
| 1, 3 different (C1) | common neighbour 12 | |
| 1, 5 different (C3) | 1, 12, 13, 5 | ring 2; 11 |
| 1, 7 different (C3) | 1, 11, 14, 7 | 12; 15 |
| 1, 9 different (C1) | common neighbour 16 | |
| 3, 5 merged (C4) | 3, 13, 5 | ring 4; 11 |
| 3, 7 merged (C4) | 3, 13, 14, 7 | ring 5; 11 |
| 3, 9 merged (C4) | 3, 13, 11, 16, 9 | 14, 15; 12, ring 1 |
| 5, 7 merged (C4) | 5, 14, 7 | ring 6; 11 |
| 5, 9 merged (C4) | 5, 14, 15, 9 | ring 7; 11 |
| 7, 9 merged (C4) | 7, 15, 9 | ring 8; 11 |
words that extend, 1 = a, 2 = b
E cdabdb  if 3 = c; 4 ≠ a; 6 ≠ b; 8 ≠ d; 10 ≠ b
E cdadbd  if 3 = c; 4 ≠ a; 6 ≠ d; 8 ≠ b; 10 ≠ d
E cdabab  if 3 = c; 4 ≠ a; 6 ≠ b; 8 ≠ a; 10 ≠ b
E cdabad  if 3 = c; 4 ≠ a; 6 ≠ b; 8 ≠ a; 10 ≠ d
E cdbabd  if 3 = c; 4 ≠ b; 6 ≠ a; 8 ≠ b; 10 ≠ d
E cdbadb  if 3 = c; 4 ≠ b; 6 ≠ a; 8 ≠ d; 10 ≠ b
E bcacac  if 3 ≠ a, c; 4 ≠ a; 6 ≠ c; 8 ≠ a; 10 ≠ c
E cdbdbd  if 3 ≠ b, d; 4 ≠ b; 6 ≠ d; 8 ≠ b; 10 ≠ d
steps
 1. abacbdbcac  split ad | bc
    2 ≁ 10       D(10)          E bcdadc
    otherwise    D(3) ∪ D(9)    E dcacab
 2. abacacacad  split ab | cd
    6 ≁ 10       D(6)           E dcbcbc
    4 ≁ 10       D(2) ∪ D(4)    E adcdbc
    otherwise    D(1)           E acdbdc
 3. abcacacacd  split ac | bd
    always       D(8) ∪ D(10)   E adbdbd or step 2
 4. ababcdcabc  split ab | cd
    always       D(5) ∪ D(9)    E adcbcd or step 1
 5. abcacdcbab  split ad | bc
    1 ~ 4        D(3)           step 4
    3 ~ 10       D(1)           E badadc
    otherwise    D(2) ∪ D(5)    E bdcadc
 6. abcbcbcacd abcbcdcacb  split ac | bd
    2 ≁ 4        D(4)           E cdbabd or E cdbadb
    10 ≠ d       D(3)           step 5
    1 ~ 8        D(2) ∪ D(6)    E cbabdb
    1 ≁ 5        D(1)           E badada
    otherwise    D(3) ∪ D(10)   step 5
by symmetry
extend, read 1 10 9 8 7 6 5 4 3 2: abcacacbcb abcacacbcd abcacacdcd abcacbcbcb abcacbcdcd abcbcbcbcd abcbcbcdcd abcdcbcdcd
step 6, read 1 10 9 8 7 6 5 4 3 2: abcacdcbcb abcacdcdcd
count
10 pairs, 8 colourings, 1 (no word is missing), 18 cases, 1 symmetry: 38
word and line: 36
by the rule of L011: 48
as in L012, list: 61
as in L012, word by word: 94
```
<!-- END FILE 14 -->

**Configuration 325** (ring 10), with three symmetries. Only 8 of the 41 allowed words extend; so the symmetries do most of the
work, and the list "by symmetry" is long.

<!-- BEGIN FILE 325 -->
```
configuration 325
ring 10
status proof
merge {1, 3, 9} {4, 6, 8}
added edges none
symmetries (6 7 8 9 10 1 2 3 4 5) (1 10 9 8 7 6 5 4 3 2) (6 5 4 3 2 1 10 9 8 7)
neighbours
11: 13 14 6 15 16 17 1 12
12: 2 3 13 11 1
13: 3 4 14 11 12
14: 4 5 6 11 13
15: 7 8 16 11 6
16: 8 9 17 11 15
17: 9 10 1 11 16
paths
| 1, 4 different (C3) | 1, 12, 13, 4 | ring 2; 11 |
| 1, 6 different (C1) | common neighbour 11 | |
| 1, 8 different (C3) | 1, 11, 15, 8 | 12; 16 |
| 3, 6 different (C3) | 3, 13, 14, 6 | ring 4; 11 |
| 3, 8 different (C3) | 3, 13, 11, 15, 8 | 14; 12 |
| 4, 9 different (C3) | 4, 14, 11, 16, 9 | 15; 12 |
| 6, 9 different (C3) | 6, 15, 16, 9 | ring 7; 11 |
| 1, 3 merged (C4) | 1, 12, 3 | ring 2; 11 |
| 1, 9 merged (C4) | 1, 17, 9 | 11; ring 10 |
| 3, 9 merged (C4) | 3, 13, 11, 16, 9 | 14, 15; 12, 17 |
| 4, 6 merged (C4) | 4, 14, 6 | ring 5; 11 |
| 4, 8 merged (C4) | 4, 14, 11, 16, 8 | 15, ring 6; 12, 13 |
| 6, 8 merged (C4) | 6, 15, 8 | ring 7; 11 |
words that extend, 1 = a, 2 = b
E bcdaadc  if 4 = c; 5 ≠ a; 7 ≠ a; 10 ≠ c
steps
 1. ababcbcbac ababcbcbad ababcbdbac ababcbdbad  split ac | bd
    1 ~ 3        D(2)           E cbdaadb
    3 ≁ 7        D(3)           E cdadadb
    otherwise    D(4)           E cdbaadb
 2. abacacacab  split ad | bc
    4 ~ 6        D(5)           step 1
    6 ≁ 8        D(6)           E cdbddbd
    otherwise    D(7)           step 1
 3. ababdbcbab  split ab | cd
    always       D(7) ∪ D(8)    E adcdcdc or step 2
 4. ababcbacab  split ac | bd
    1 ≁ 3        D(3)           E cdaddbd
    otherwise    D(2)           E cbdadbd
 5. abcbcbabac  split ad | bc
    6 ≁ 8        D(8)           E cdaddbd
    otherwise    D(1) ∪ D(9)    E cadadab
 6. abadadadad abadadbdad abadbdadad abadcdadad  split ab | cd
    1 ≁ 9        D(1)           E adcbcbc or step 4, 5
    otherwise    D(10)          step 1, 3
 7. ababababab ababcbabad  split ac | bd
    4 ~ 6        D(5)           step 6
    6 ≁ 8        D(6)           E bcdacdc or E bcdccdc
    otherwise    D(7)           step 1, 6
by symmetry
step 1, read 6 5 4 3 2 1 10 9 8 7: abacacbcab abacacbcad abacacdcab abacacdcad
step 1, read 6 7 8 9 10 1 2 3 4 5: abacbcacab abacbcacad abacdcacab abacdcacad
step 1, read 1 10 9 8 7 6 5 4 3 2: abacbcbcac abacbcdcac abacdcbcac abacdcdcac
step 2, read 6 7 8 9 10 1 2 3 4 5: ababcbcbab
step 3, read 6 7 8 9 10 1 2 3 4 5: abacacacad
step 6, read 1 10 9 8 7 6 5 4 3 2: ababababac ababcbabac
step 6, read 6 7 8 9 10 1 2 3 4 5: abababcbab abababcbac abababcbad
step 6, read 6 5 4 3 2 1 10 9 8 7: ababcbabab
step 7, read 1 10 9 8 7 6 5 4 3 2: abacacdcac
count
13 pairs, 1 colouring, 1 (no word is missing), 22 cases, 3 symmetries: 40
word and line: 50
by the rule of L011: 46
as in L012, list: 102
as in L012, word by word: 109
```
<!-- END FILE 325 -->

## 5. Candidates, and what was tried and failed

The searches were made by programs that are not in the repository, and the numbers that come from them are not checked here. Where cases of a
table are named, how the search counted a list like "step 3, 4" was not looked up again; by the rule of this text there may be more. **"Not
found" says what a search did not find within its limits; it never says that nothing exists.**

- **Candidates:** 9, 10, 11, 13, 29, 33, 329, 567 (ring 10) and 115 (ring 11). Their tables are complete and checked like the others, but
  they have more than 60 things to check by the main count. An attempt to save one case in 29 by other lines for the same steps
  found nothing; it was made when 29 had 61 by the earlier count, and no shorter tables for 11 and 33 were looked for after the count was mended.
  *Later:* the draft [L015](draft-L015-ring-10.md) has derivations for all eight of ring size 10, with other merges or added edges. Both
  columns of L012 are smaller for them than for the tables here. By List and Word by word they are 102 / 140 for 9, 111 / 150 for 10,
  81 / 121 for 11, 88 / 142 for 13, 95 / 140 for 29, 85 / 126 for 33, 60 / 103 for 329 and 63 / 100 for 567. So of these 329 is within
  60 by List, and none is Word by word. For 567 the list of [L013](draft-L013-fans.md) has 60 / 96, so it is within 60 by List as
  well. The other six stay candidates. (L015 also has a kinder count, close to the main count here but not the same. By it 9 and 10
  have 80 and 84, more than the 71 and 80 here by the main count.)
- *Search for the case tables.* Pairs of a safe merge and a set of added edges (up to three for ring size 10, two for 11, fewer
  above; at most 60000 pairs, drawn at random where there are more) were tried, first with a list of windows, fans and tail families
  (L010), then with case tables. A list was found for 22 of the 24 configurations without a hub of ring size 10, for 32 of the 60 of
  ring size 11, for 3 of the 121 of ring size 12 and for none of the 166 of ring size 13. In ring size 11 the shortest table found is
  that of 115. For 28 the best table had 65 cases and 11 pairs for safety; for 32, 34, 35, 36, 37, 111, 112, 327 and 328 no table with
  at most 70 cases was found. (L015 has long derivations for all of these but 36.)
- *Merges that single Kempe steps close through allowed words only*, without added edges, for configurations without a hub of ring
  size 9 to 13 and merges with at most 120 constant words that do not extend: found for 6, 25, 27, 324 (ring 9), 33, 325 (ring 10) and
  57 (ring 11), and for none of ring size 12 or 13. In all other cases tried words that are not constant, or an added edge, are needed.
- *Configuration 14 in words.* With the merge {1, 3, 5, 7, 9} a colouring rule in one sentence was found, and all words but three (up
  to symmetry) fell by short arguments. The three depend on each other in a circle, and the shortest way in that was found had 24
  lines. The table replaced this attempt. (From memory of the work; no log of it was kept.)
- *New vertices* in place of K, fewer than K has, were allowed in the search, one in every region of the disc. No table that was kept
  needs one; so this is not used and not proved here.
- *Theorem T for other rows.* For even m sections 2.1 and 2.3 still hold, but they settle some words only by leading them to a word W,
  in one or more steps. As long as W is open, these stay open too. For the row 6666 these are, W included, 6 of the 122 constant words
  in the first kind and 22 of 243 in the second. (In the first kind an a-word may be read in two ways, as c and d play the same part;
  if one takes the better way for each word, 3 words are left instead of 6.) For this row the words W are not settled by a window of
  single arcs. For m = 6 and at least one pair there is such a window exactly if the row has two or three pairs; this was computed by a
  program that is not in the repository and is not used. No configuration of the list with one of these fronts has such a row.
- *Fronts with two more ring vertices* (89 and 90, where y₁ and y₂ are both sixes): with the merge {1, 3, 5, 7}, {9, 11}, which is that
  of Theorem T, of the 284 constant colourings 137 do not extend, and single Kempe steps through constant colourings leave 105 of
  them. So the theorem does not carry over to them in this form.
- *A statement with a free parameter for configurations without a hub* was looked for among 5, 14, 76 and 367 (one vertex with one ring
  neighbour, joined to a path of fives and sixes). For 76 no list was found, for 367 a list but no table. So there is no theorem, only
  the table for 14.

## 6. Relation to L010, L011 and L012

- **70, 71, 72**: candidates in L011 (section 5), with lists of 33, 33 and 56 lines and front arguments that leave words over. Theorem T
  gives a proof in words.
- **92, 93** (L010, Theorem C) and **107, 108** (L011, Theorem F) have proofs in words there, which are as short or shorter by the rule
  of L011. **45 and 46** have proofs with short lists in L010 (50 and 43 things to check) and L012 (22 in words for 45, a list with 36
  for 46), all of them by other rules or tools. Nothing there is replaced.
- **26** and **567**: L012 has lists for them as candidates (78 and 69 by its first count, 92 and 104 word by word). Counted in the same
  way the tables here have 94 and 86, 101 and 114, so they are longer. 26 counts as a result here only by the main count.
- **11, 28, 29, 30, 31, 325, 326**: L012 (section 7) found no list for 11 and 29 and only long ones for the others. That stays true for
  its means and its counting. For the seven results here, and for 11 and 33, older certificates of the *machine-checked only* kind stand in
  `results/merge_chains/`. *Later:* L015 has derivations for all of these and for 14 and 113. By List and Word by
  word they are 53 / 94 for 14, 54 / 107 for 30, 43 / 90 for 31, 47 / 89 for 113, 75 / 86 for 325, 69 / 129 for 326, 81 / 121 for 11,
  90 / 149 for 28 and 95 / 140 for 29. So 14, 30, 31 and 113 are within 60 there by List, and none is Word by word.

## 7. Programs

`python -m src.check_two_fronts` (Theorem T, about a minute), `python -m src.check_case_tables` (the tables, some seconds), and the damage
tests `python -m src.test_two_fronts` (about a minute) and `python -m src.test_case_tables` (somewhat more) were written for this file from the
definitions. They use from the repository the data file, the tests for Lemma C, patterns, walks and colourings (`src/merge_walk.py`,
`src/added_edges.py`, `src/check_added_edges.py`), the largest sets with (S3) (`src/check_merge_walk.py`), and what single Kempe steps
leave (`src/check_hubs.py`).

- **Theorem T.** The tables of section 2 are read from this file, with all their columns, also the column "For". Every member to which
  the theorem applies with ring size at most 14 (first kind) and 15 (second kind) is gone through, 21197 constant colourings. For every
  colouring and every pattern: that exactly one case applies; that the swapped set is a union of blocks; that the colours fit; that the
  walk claimed exists; and that the references to other colourings never run in a circle. The same for all divisions into classes
  that do not cross (L010, section 9), for rings up to 10 and 11. The paths for safety, with only the vertices named counted, for all rows
  with 4 ≤ m ≤ 10. The sentences that `REASONS` in `src/check_two_fronts.py` lists are looked for word for word, and what they say is
  tested where it is used. The column "For" is also compared for words of the first kind before the names c and d are exchanged: a
  case that asks for the ring vertex 5 may not be for them.
- **The nine configurations**: that the lists of neighbours agree with the names given; that no other configuration of the list is a
  member; the pairs and both counts. For 45, 46, 70, 71 and 72 also, without the steps, that no constant word is in the largest set of
  words with (S3) in which no word extends.
- **Every case table**: K against the data file, and that it has no hub; the merge, the added edges, every path, that none is missing for
  the safety and for (a) and (b); every symmetry; that the condition of a line holds exactly for the words that the colours fit; every
  step for every word and pattern; that no line, colouring or reference is without use; the list "by symmetry"; that no word is forgotten;
  all five counts; and, without the steps, that no allowed word is in the largest set with (S3).
- **Section 5**: the numbers for the row 6666 and for 89 and 90.
- **This text**: the tables between marks; the sentences with numbers that `sentences` in `src/check_case_tables.py` lists, and the
  number of swaps in the windows; and the sentences in `RULES` there, which say how the program reads and counts: these are only
  looked for word for word. **Apart from these and from `REASONS` no program reads the prose, so a false change there is not noticed.** The third
  reader made 28 false changes to the prose of the version before this one, and none was refused.
- **Damage.** `test_two_fronts` makes 1453 changes to the tables, the sentences and the program; all are refused. `test_case_tables` makes
  10756 changes, of which 205 give another right line, which a second program written differently confirms; all others are refused. Each
  refusal is for a reason expected. The files of the candidates other than 11 and 33 get only a fifth of the changes. That second program also
  goes through all files once, and single Kempe steps without any table leave no constant word for the small members of Theorem T.

**By hand only** (no program checks them): Theorem T for rows beyond those named (hand proof for all m); Lemma 1 of L012; the facts taken from
L004, L007, L010 and RSST; the proof of the claim on symmetry in section 3; the sentences of section 2 that are not in `REASONS`; the
reading of the counting rules of L011 and L012; section 6 but for the four numbers for 26 and 567; and in section 5 all that comes from the
searches.

## Record

(The numbers in the entries on the first two readers are by the counts of that time.)

- **First reader.** Refuted no proof. A step ended in "step n up to a symmetry" without a reason, although S need not be symmetric; the claim
  in section 3 is the answer. For even m more words than W stay open. The example for 14 did not fit the table. Symmetries were not counted;
  with them 29 has 61 and became a candidate. The column "For" was read by no program, and false reasons passed; more is compared since then.
  Only one, kind, count was printed.
- **Second reader.** Refuted nothing. Ten corrections, each tested again before it was taken in; none was rejected, two were changed:
  (1) the windows for the words W have four or five swaps, not three or four; (2) the count "word and line" was called stricter, but is
  smaller for 13, 14, 326 and 567; (3) it was said that a change of one label vertex to b or d always gives a free step, which is false for P66
  with n₁ = n₂ = d; (4) nothing said that a line of "words that extend" also settles images under a symmetry; (5) it was said that the added
  edges go over into themselves, which is false for 10, 13, 14, 29, 326 and 567 (**changed:** the reader held it to be true for 567, but 2–6
  goes to 2–8); (6) "word and line" was called "word by word", the name of another count in L012 (**changed:** the reader's figures by the
  rules of L012 left out the words settled only by a symmetry, which L012 counts; so 11, 14, 325 and four candidates have more here);
  (7) "row" was used for a row of units and a line of a table; (8) the cases of c-words had names of parts of Lemma C; they are K1 to K4 now;
  (9) names of working files; (10) the counts of 26 in the terms of L012 were missing. Taken in besides: one table of paths for both kinds,
  shorter swaps in 24 lines, and the sentence on positions of different type.
- **When this text was put into the repository** the tables were turned into files and the checkers written anew. Step 7 of 31 had named
  one word twice, as ababababcb and as ababababdb; its counts are smaller now. With the shorter swaps three references are no longer needed
  (one each in 11, 326 and 115). Swaps that give the same word up to names count once in the columns of L012, so these are smaller by one
  or two for 9, 11, 30, 115, 326 and 567. By the rule of L011 Theorem T has one less for the second kind than the second reader counted, as
  A5 repeats the colours of K2. The sides of the paths are named now, as in L012, and the words settled only by a symmetry are listed.
- **Third reader.** Read this file and the tables in the repository. Refuted no proof and no line of a table: Theorem T for the 62 members
  named in section 7, and all 16 tables, were gone through again with programs written separately. Each finding was tested again before it was
  taken in; all were right. (1) "Step 3, 4" was used and not explained, and counted as one result, though the rule gave two for two results.
  Now each step that is named counts. **By this 11 has 67 instead of 59 and 33 has 66 instead of 57: they were called results and are
  candidates**; the main count of all others but 14 rises too (26 from 47 to 53). (2) The column "List" left out the words that extend only
  by a symmetry, though L012 counts one for each word settled by a symmetry. With them 10, 11, 13, 14, 29, 326 and 567 have more (14 has 61
  instead of 53), and the statement that 14 is within 60 by this column was false. (3) "The limit is kept by the main count only" was
  contradicted by the next sentence; it is meant for all together. (4) By the rule of L011 45 has 34 and not 35, since two lines of
  its window use one choice of colours; the program counted lines. (5) It read as if the x_j formed a walk also where h = c. (6) "It needs no
  list" is true for odd m only; "if 5 = d" was not explained for the first kind; P named a pair in a row and also a ring vertex, which is Q
  now. (7) The program accepted "all, n₁ = d" in the column "For" of A5, which is false for the first kind; it refuses this now. (8) False
  changes of the prose were not noticed; some more sentences are compared now, the others are not, and section 7 says so.
- **Errors made before.** The first count of the words that rest on W gave 3 instead of 6 for the first kind, because one of two ways to name c
  and d was overwritten.
- **Limits.** The tables are those found, not shown to be shortest.
- **Later, on the two passages that point to L015** (sections 5 and 6). They said "the others stay candidates", which took in 567, though
  L013 has a list for it with 60 / 96; they called the derivations of L015 shorter without saying by which count; and they left out some
  numbers, all those Word by word in section 6. This is mended. No program compares these passages.
