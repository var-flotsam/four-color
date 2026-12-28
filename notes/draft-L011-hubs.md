# L011 — Configurations with a hub: three more theorems in words

**Status:** draft (hand proofs; the finite steps are checked by computer, see section 9; not adopted; not
formalized). Nothing here is counted as coverage: that is decided in `lemmas/`.

*Reading.* One reader went through an earlier version and refuted no proof, but asked for corrections. A second
reader read the whole corrected text, refuted nothing, and asked for 15 more corrections; each was checked again
and all are taken in, see "Record" at the end. The wording of these corrections, and what was changed when the text
was put into this file, have been read by nobody else.

**What it rests on.** Everything the draft [L010](draft-L010-merge-and-walk.md) rests on: the adopted L004 (Lemma
C) and the **draft** L007 (Lemmas 1 and 5 and Theorem 1; no lists occur here), and through them the statements
(2.1) and (3.3) and the definitions of Robertson, Sanders, Seymour and Thomas (RSST), *The Four-Colour Theorem*, J.
Combin. Theory Ser. B 70 (1997). The paper was not opened for this draft; its definitions are quoted from L004,
L007 and L010. All terms, the facts (S1), (S2), (S3), Lemma C with its parts C1, C3, C4, the arc facts and the Walk
Lemma are those of **section 1 of L010**. Nothing else of L010 is used in the proofs. As there, a *minimal
counterexample* is a plane graph without loops that has no 4-colouring and for which the number of vertices plus
the number of edges is as small as possible.

**It may rest on L021 instead.** The later draft [L021](draft-L021-one-foundation.md) proves the facts taken here from
section 1 of L010, but for the Walk Lemma, which is proved there, from (2.1) alone. With it neither L004 nor L007 nor
(3.3) is needed. Sections 2 to 4 would stay word for word; section 5 of L021 names the paragraphs that would change.

**Prior work.** The public repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence)
reported earlier, as checked by the Lean kernel, that certain families of configurations are reducible for every size
from a stated one on. Of the four configurations here 396 belongs to such a family, F21; 105, 107 and 108 are in none
of the 17 families that the note [outside-families.md](outside-families.md) describes. The reducer there for F21 was
not compared with the merge of Theorem G, and its proofs were not built or judged.

| Section | Configurations | Form of the proof | Separate things to check |
|---|---|---|---|
| 2, Theorem E (free parameter: any row with an odd number of vertices) | 105 | words, no list | 22 |
| 3, Theorem F (six rows of five vertices) | 107, 108 | words, no list | 46 for each |
| 4, Theorem G (free parameter: any row with an even number of vertices) | 396 | words, no list | 32 |

These are four configurations, three of them of ring size 13; 107 and 108 have one proof. Theorems E and G hold for
all rows of the parity named. Programs went through their steps for the members up to a certain ring size (section
9); for longer rows they rest on the text alone.

*How things are counted.* As in L010: one for each pair of merged positions or pair across two merged blocks
(safety of the merge), one for each case of a colouring rule, one for each case of a Kempe step and one more if a
new colouring has to be checked there; and one for each further step named in the breakdown, which stands at each
result. The tools of section 1 are not counted. (The first version of this text counted a case only once, its new
colouring included; so it had the numbers 19, 41 and 28.)

The numbers that are computed (colourings up to renaming the colours); the last column is the sum of the breakdown:

<!-- BEGIN TABLE -->
| Configuration | Theorem | Ring | Pairs for safety | Constant colourings | Not extending | Separate things to check |
|---|---|---|---|---|---|---|
| 105 | E | 11 | 10 | 81 | 17 | 22 |
| 107 | F | 13 | 21 | 243 | 89 | 46 |
| 108 | F | 13 | 21 | 243 | 89 | 46 |
| 396 | G | 13 | 15 | 243 | 91 | 32 |
<!-- END TABLE -->

## 1. Setting: hubs, rows, fronts

**Hubs.** Let K be a configuration with its ring. A *hub* is a vertex of K that sees no ring vertex. Its
neighbours, in their order around it, form a circuit, the *rim*.

**Rows.** All configurations here are cut in the same way. Let h be a hub, and let x1, …, x_m be consecutive rim
vertices that form a *row of units*: each unit is a *six* (one vertex of degree 6) or a *pair* (two neighbouring
fives, that is vertices of degree 5), and each x_j has no neighbour in K except h and its two neighbours on the
rim; all its other neighbours are ring vertices. We write a row with 6 for a six and P for a pair, so 66P6 has m =
5 vertices. The rest of K is the *front*. One block of the merge contains all ring vertices that are shared by
neighbouring units, by x1 and the front, or by x_m and the front. Then each x_j sees exactly one ring vertex
outside this block, its *label* n_j: the middle one of the three that a six sees, or the ring vertex that the two
fives of a pair share. We write n_j also for the colour of this vertex; the word n1 … n_m of these colours is the
*label word*. Replacing the row by another row gives another *member* of the same *family*; the front stays.

Let the hub and the block have the colour a. Then the labels are not a, and x_j has to avoid a, n_j and the colour
of the vertex before it on the rim. So a colouring of the x_j is the same as a *walk* along the labels in the sense
of L010, and it starts from the colour of the front vertex before x1. That vertex is called x0 where this is
convenient.

**These are configurations.** Every vertex of a configuration has degree at least 5, the hub too; so a row must not
be too short, and the bound on m stands at each theorem. RSST's other conditions (p. 4 of the authors' copy of the
paper; quoted in L009) hold in the three families: K without one vertex is connected, except for the vertex s in
Theorem F. There K without s has two components, and s has five neighbours in K and degree 7, two more, as is
required. In all members the ring has at least 6 vertices, and two ring vertices are adjacent only if they are
neighbours on the ring.

**Forced walks.** If the walk from α is forced and ends in β, all its steps are determined. For a split that pairs
a with a colour γ, P and Q denote the first and the last label, in the order n1, …, n_m, whose colour is neither a
nor γ. The two labels of a pair are one ring vertex, with two numbers. We write Q also for the number j with Q =
n_j, and for a pair the larger of the two; so the unit of x_Q ends with x_Q, and x1, …, x_{Q−1} see no ring vertex
after Q. In the same way the number of P is the smaller one, and the unit of P begins with it.

**Parity fact.** In a forced walk from b, x_j has the colour b exactly if the number of labels coloured c or d
among n1, …, n_j is even.

*Proof.* If n_j is c or d, then the colours of x_{j−1} and x_j are the two of b, c, d other than n_j, and one of
them is b. If n_j is b, neither is b. So the walk goes to b or leaves it exactly at the labels c, d, and it starts
at b. ∎

It is used so. Take the split ab | cd, so Q is the last label coloured c or d, and let the walk from b be forced
with x_Q ≠ b. A swap of vertices coloured c or d that keeps Q does not change *which* labels are c or d. So if the
walk from b is forced after the swap too, its x_Q is not b either; hence it is again the colour of {c, d} other
than n_Q, and from there on, where all labels are b, the two walks agree. This holds for Q = m too.

**Form of the proofs.** Suppose K appears in a minimal counterexample, and let S be the set of ring colourings of
L010, section 1. The merge is safe, so by (S2) S contains a constant colouring. We show that no constant colouring
is in S, a contradiction. A colouring that extends is not in S by (S1). For each of the others we choose a split;
by (S3) it is enough to name, for every pattern, a union of blocks after whose swap the colouring extends (then we
write *Extends*) or is one that was shown before not to be in S. As in L010, i ~ j says that the positions i and j
are in one block, and i ≁ j that they are not.

## 2. Theorem E: a five, a seven and a five on the rim (105)

*Notation.* K is a hub h of degree d = m + 3 (so m ≥ 2) with the rim f, x1, …, x_m, g, k in this order around h,
and two more vertices y and z. The vertices f and k are fives, g is a seven, x1, …, x_m is a row of units, y is a
six adjacent to g, k and z, and z is a five adjacent to y, k and f. The ring is, in order,

    o, (the ring vertices of the row), t, p, u, q, s

where o is seen by f, x1 and z; t by x_m and g; p by g only; u by g and y; q by y only; s by y and z. The vertex k
sees no ring vertex. B is the set of ring vertices shared by neighbouring units, together with o, t and u.

**Theorem E.** If m is odd, K does not appear in a minimal counterexample.

*Merge.* B is one block. No two of its vertices are neighbours on the ring, and one block is non-crossing.

**Safety.** C4 for every two vertices of B. In brackets stand the vertices counted on the two sides of the path.
Every vertex of B other than u is shared by two neighbours R_i, R_{i+1} of the rim R_0 = f, R_1 = x1, …, R_m = x_m,
R_{m+1} = g, R_{m+2} = k. Let v be shared by R_i, R_{i+1} and v′ by R_j, R_{j+1}, 0 ≤ i < j ≤ m.

- If j − i = 1: v, R_{i+1}, v′ (h; the middle ring vertex of R_{i+1}). Here R_{i+1} is a six.
- If j − i = 2: v, R_{i+1}, R_{i+2}, v′ (h; the ring vertex shared by R_{i+1} and R_{i+2}).
- If j − i ≥ 3: v, R_i, h, R_j, v′ (the rim vertices between R_i and R_j; the other rim vertices). On the first
  side are j − i − 1 of them, on the second m + 2 − (j − i), so at least two on each.
- For o and t, that is i = 0 and j = m, always the path t, g, k, f, o (h, x1; y, z).
- For u and t: t, g, u (h; ring vertex p). For u and o: u, y, z, o (k; ring vertex s).
- For u and the vertex v shared by x_{m−1} and x_m: u, g, x_m, v (h; ring vertex t).
- For u and a vertex v shared by x_j and x_{j+1} with j ≤ m − 2: u, g, h, x_j, v (x_{j+1}, x_m; k, y).

*Constant colourings.* B has the colour a. Then q, s and p are not a, because they are neighbours of u, o and t,
and q ≠ s. Let e be the third colour besides a, q and s.

> **Rule.** Give h the colour a. Then y = e, z = q, k = s, g = q, f = e are forced in this order, and g needs p ≠ q.
> So the colouring extends with hub a exactly if **p ≠ q and the walk from e along n1, …, n_m is not forced to q**;
> for x_m is adjacent to g, and Walk Lemma (a) applies.

We name three *states* of a constant colouring that does not extend with hub a: p = e, p = q and p = s. In the
first and the third the walk from e is forced to q. They are treated in this order.

**State p = e.** Rename so that p = b, q = c, s = d, e = b: the walk from b is forced to c. Not all labels are b,
for then its first step would be free; so Q exists, the last label coloured c or d, and the labels after Q are b.
In a forced walk the colours along labels b alternate between c and d; so x_Q is the colour of {c, d} other than
n_Q (for Q = m too, as the end c differs from n_Q). Take ab | cd. The vertices q and s are neighbours of type cd,
so they are in one arc.

- *q ≁ Q.* Swap the block of q. Now q = d and s = c, and p and B are kept; the colouring is constant, e is again b,
  and p ≠ q. Q is kept, and the labels after Q are b. If the new walk from b is not forced, it can end in a colour
  other than d (Walk Lemma (a)). If it is forced, then by the parity fact it agrees with the old one from x_Q on
  and ends in c ≠ d. By the rule: Extends.
- *q ~ Q.* Between Q and q lie the labels after Q (coloured b), the vertices of B after Q (a), and t, p, u (a, b,
  a). All are of type ab, so this is one arc I, and it is a block by arc fact (i). Swap I. Colour h = a, y = a (it
  sees b, c, d), g = d, f = d, and z, k with b and c in either order. The vertices x1, …, x_{Q−1} see no vertex of
  I, so for them nothing has changed. The vertex x_Q sees n_Q, the hub, a vertex of I coloured b and, if it is a
  six, a vertex of B coloured a; so it is the colour of {c, d} other than n_Q, as in the old walk. After Q the x_j
  see a label a and vertices coloured b; so they alternate between c and d as in the old walk, which ends in c ≠ g.

  Before Q we need a walk from f = d along n1, …, n_{Q−1} that does not end in the colour of x_Q. The old walk from
  b along the same labels is forced. If the walk from d is not forced, it can end in two colours, one of them good.
  If it is forced, or if Q = 1, then by Walk Lemma (b) these labels are all c, and the walk from d ends in d if Q −
  1 is even and in b if it is odd. Only the end d with x_Q = d, that is n_Q = c, is bad. Then the old labels are c,
  …, c (Q times), b, …, b with Q odd; the old walk is at b after Q − 1 steps, at d after Q steps, and alternates
  afterwards. It ends in d, because m − Q = m − 1 − (Q − 1) is even (**here m odd is used**). But it ends in c, a
  contradiction. Extends.

**State p = q.** Rename so that p = q = b, s = c, e = d. Take ac | bd. The only arc between p and q is {u}.

- *p ~ q.* Then {u} is a block by arc fact (i). Swap it: u = c. Colour h = a, g = d (it sees a, b, c), y = a (it
  sees c, b, c and is adjacent to g). Then z is b or d, k is b or c, and f is the third colour of b, c, d besides
  those of z and k: (z, k, f) = (b, c, d), (d, b, c) or (d, c, b). So f may be chosen from two colours, and by Walk
  Lemma (c) there is a walk that ends in a colour other than d. Extends.
- *p ≁ q.* Swap the block of p: p = d, while q, s and B are kept. This is a constant colouring with p = e. It
  extends or is of the first state, so it is not in S.

**State p = s.** Rename so that p = b, q = c, s = b, e = d. Take ad | bc. The only arc between p and q is again
{u}.

- *p ~ q.* Swap the block {u}: u = d. Colour h = a, g = c, y = a; (z, k, f) = (c, b, d), (c, d, b) or (d, b, c). By
  Walk Lemma (c) there is a walk that ends in a colour other than c. Extends.
- *p ≁ q.* Swap the block of p: p = c. The vertex s is in the arc of its neighbour q, so it is kept. This is a
  constant colouring with p = q; it extends or is of the second state, so it is not in S. ∎

**Configuration 105** (ring 11): h = 12, f = 13, x1, …, x_3 = 14, 15, 16 (sixes), g = 17, k = 18, y = 19, z = 20; o =
1, t = 7, p = 8, u = 9, q = 10, s = 11; merged {1, 3, 5, 7, 9}, labels at 2, 4, 6. The number m = 3 is odd. The
paths are written out in `results/merge_walk/configuration-105.txt`.

Reader: 10 pairs for safety + 1 rule + 6 cases (two in each state) + 3 new colourings + 1 use of m odd + 1 order of
the states = **22**.

*Even m.* For m even the argument of the first state fails where it is marked, and only for the label words c, …, c
(Q times), b, …, b with Q odd: then m − Q is odd, and the old walk does end in c. The other cases do not use the
parity of m. **If the row consists of pairs only**, then n1 = n2, n3 = n4, …, so Q is even and there is no such
word. So the six cases prove the statement of Theorem E for these rows too; m is even there and the degree of the
hub odd. None of them is among the 633. The programs confirm for the rows with m even and ring size at most 13 that
exactly these words are left over by the first state. This concerns the cases of the text, not the merge: single
Kempe steps remove all constant colourings in each of these 15 members. That is a result of a program, not a proof
in words. A search program that is not in the repository found no argument of the form of section 5 with one step
for the rows 66, 66P, P66, 6P6, 6666 and those of 6 vertices other than PPP; 2 to 4 label words were left over. No
member with m even is among the 633.

## 3. Theorem F: a seven on the rim with a five, a six and a five behind it (107, 108)

*Notation.* K is a hub h of degree d = m + 1 (so m ≥ 4) with the rim s, x1, …, x_m, and three more vertices y1, y2,
y3. The vertex s is a seven, adjacent to y1 and y2; y1 is a five, y2 a six, y3 a five; y1, y2, y3 are adjacent to
each other; x1, …, x_m is a row of units. The ring is, in order, 1, 2, 3, 4, 5, 6 and then the ring vertices of the
row from x1 to x_m. Here s sees 6 and 1; y1 sees 1, 2; y3 sees 2, 3, 4; y2 sees 4, 5, 6; x1 sees 6 and x_m sees 1.
This is the front of Theorem C of L010 with the middle five replaced by a six.

**Theorem F.** Let m = 5 and let the row contain a pair which is not x2x3 (so the row is 6PP, P6P, PP6, 666P, 66P6
or P666). Then K does not appear in a minimal counterexample.

*Merge.* B is the set of ring vertices shared by neighbouring units. A = {1, 6} ∪ B is one block, {2, 4} the other.
No two vertices of a block are neighbours on the ring. The merge is non-crossing: 2 and 4 lie between 1 and 6, and
no other vertex of A does.

**Safety.** Within A (C4): put R_0 = R_{m+1} = s and R_j = x_j. Then 6 is shared by R_0, R_1, and 1 by R_m,
R_{m+1}. Let v be shared by R_i, R_{i+1} and v′ by R_j, R_{j+1}, 0 ≤ i < j ≤ m.

- If j − i ≤ m − 2: the first three paths of Theorem E. For j − i ≥ 3 there are j − i − 1 ≥ 2 rim vertices on one
  side and m − (j − i) ≥ 2 on the other.
- If j − i = m − 1, one of the two is 6 or 1, and the short way passes s: v′, R_m, R_{m+1}, v (h; ring vertex 1) if
  v = 6, and v′, R_0, R_1, v (h; ring vertex 6) if v′ = 1.
- For 6 and 1 the vertex between is the seven s, not a six, and the path is 6, s, 1 (h; y1).

Within {2, 4} (C4) take 2, y3, 4 (y1; ring vertex 3). Across the two blocks:

- 1 and 2 both see y1, and 4 and 6 both see y2 (C1).
- For 1 and 4 take 1, y1, y3, 4 (s; ring vertex 2), and for 6 and 2 take 6, y2, y3, 2 (s; ring vertex 4) (C3).
- For v in B, shared by x_j and x_{j+1}, take 2, y1, s, h, x_j, v (y2, y3; x_{j+1}, ring vertex 1) and 4, y2, s, h,
  x_{j+1}, v (y1, y3; x_j, ring vertex 6) (C3).

*Constant colourings.* A has the colour a, and 2 = 4 = b. Then 3 is a or, after renaming, c; and 5 is neither a nor
b. If 3 = c we speak of a *c-word*; then 5 is c or d. If 3 = a we speak of an *a-word*, renamed so that 5 = c.

> **Rule.** In an a-word each of y1, y2, y3 sees the colours a and b, and they are adjacent to each other; so they would
> need three colours out of c and d. **An a-word never extends**, whatever the colour of the hub.
> A c-word extends if the walk from b along n1, …, n_m is not forced to b: Colour h = a, y3 = a, s = b, and
> y1 and y2 with c and d, y2 different from 5.

*c-words with the walk from b forced to b.* Since m is odd, the walk passes c; alternating between b and d it would
end in d. Let i be the first number with x_i = c, and P = n_i. The labels before P are c, P is b or d, and x_{i−1}
is the colour of {b, d} other than P. Note that i < m.

**5 = d.** Take ac | bd; the P just defined is the P of section 1. The positions 4, 5 are neighbours of type bd, so
in one arc. Between 2 and P lie the arcs X = {3}, Y = {4, 5} and Z = {6, …}; Z consists of 6, the vertices of B
before P and the labels before P, coloured a and c.

- *2 ≁ P.* Swap the block D of 2. If 4 is not in D, now 2 = d. If 4 is in D, now 2 = 4 = d and 5 = b. In both cases
  colour h = y3 = a, y2 = c, y1 = b, s = d. The labels before P are c and P is kept. So the new walk from d is the
  old one with b and d exchanged up to x_{i−1}, which now has the colour of P: step i is free. By Walk Lemma (a) a
  walk ends in a colour other than d. Extends.
- *2 ~ P.* If 2 ~ 4, then X is a block by arc fact (i), and Z, the only arc between 4 and P, is a block. If 2 ≁ 4,
  then P and Y are not in one block, and by arc fact (ii) X ∪ Z is a block. So the block of 6 is Z or X ∪ Z. Swap
  it: 6 and the vertices of B before P become c, the labels before P become a, and 3 perhaps a. Colour h = a, y2 =
  a, y3 = d, y1 = c, s = d. The x_j before x_i see c and a, so they alternate between b and d from s = d; x_i
  avoids c, a and P, so it is β, the old colour of x_{i−1}, and this fits. From β we need a walk along n_{i+1}, …,
  n_m that does not end in d. The old walk goes from c along the same labels, forced, to b. If the walk from β is
  not forced, one ends in a colour other than d. If it is forced, then by Walk Lemma (b) the ends are c and β in
  some order; as the walk from c ends in b, β = b and the walk from β ends in c. Extends.

**5 = c.** Take ab | cd. The arcs {3} and {5} are single, and between them lies only {4}.

- *3 ~ 5.* Then {4} is a block. Swap it: 4 = a. Colour h = a, y2 = b, y3 = d, y1 = c, s = d. If the walk from d
  were forced, then with the forced walk from b and Walk Lemma (b), m being odd, the walk from b would end in d;
  but it ends in b. So a walk from d ends in a colour other than d. Extends.
- *3 ≁ 5.* Swap the block of 3: 3 = d, 5 = c, and the colouring is constant. After exchanging the names c and d it
  is a c-word with 5 = d, which is not in S by the case before.

So no c-word is in S.

*a-words.* Take ac | bd.

- *2 ~ 4.* {3} is a block. Swap it: 3 = c. This is a c-word with 5 = c, not in S.
- *2 ≁ 4.* Swap the block of 2: 2 = d, 4 = b, 3 = a; 5 = c and the labels c, of type ac, are kept. Colour h = a, y3 =
  c, y2 = d, y1 = b, s = c. This extends unless the walk from c is forced and returns to c. Such a walk is at c at
  time 0, at time m and perhaps in between, two such times at least 2 apart, and the labels c stand exactly at the
  steps that neither leave c nor reach it. As m = 5, the times are 0, 5 or 0, 2, 5 or 0, 3, 5, and the labels c
  stand exactly at the places {2, 3, 4}, {4} or {2}.

So an a-word is settled unless its labels c stand at places of one of these three kinds. For these take ab | cd.
The first label coloured c or d, P = n_i, exists.

- *5 ~ P.* Between 5 and P lie 6, the vertices of B before P and the labels before P, coloured a and b: one arc Z,
  a block. Swap it. Colour h = a, y2 = a, and y1, y3, s with c and d so that s = y3. The x_j before P alternate
  between c and d, and x_i is the colour of {c, d} other than that of P. This fixes s: it is the colour of x_i if i
  is even and that of P if i is odd; y1 gets the other colour. **Sentence 1:** from x_i there is a walk along the
  remaining labels whose end is not s. Extends.
- *5 ≁ P.* Swap the block of 5: 5 = d, and the colouring is constant. After exchanging the names c and d it is an
  a-word. **Sentence 2:** its labels c do not stand at places of one of the three kinds. So it is settled by the
  first step, with the split ac | bd.

*Proof of the two sentences.* (Found by the first reader. A program follows its cases on the 24 label words that
occur.) The labels c stand exactly at {2, 3, 4}, {4} or {2}; the other labels are b or d. The two labels of a pair
are one ring vertex, so they are equal before and after any swap. Put x0 = s; then x0, …, x_i alternate between c
and d.

*Sentence 1.* If a step after step i is free, the walk can end in two colours by Walk Lemma (a), one of them not s.
So it is enough to find a free step or an end other than s.

- *n1 = d.* Then i = 1, x1 = c, s = d. If n2 = c, step 2 is free. Otherwise the places are {4}. If n2 ≠ n3, step 3
  is free: n2 = b gives x2 = d = n3, and n2 = d gives x2 = b = n3. If n2 = n3, then x3 = c = n4, and step 4 is
  free.
- *n1 = b, n2 = c.* Then x2 = d and s = d. For the places {2, 3, 4} we get x3 = b, x4 = d; if n5 = d, step 5 is
  free, and if n5 = b, the end is c. For {2}: if n3 = d, step 3 is free; if n3 = b, then x3 = c, x4 is the colour
  of {b, d} other than n4, and step 5 is free or ends in c. And c is not s.
- *n1 = n2 = b*, so the places are {4}. If n3 = d, then x3 = c = n4, and step 4 is free. If n3 = b, then P = n4, x4 =
  d and s = d, and step 5 is free or ends in c.
- *n1 = b, n2 = d*, so the places are {4}. This does not occur: the row contains one of the pairs x1x2, x3x4, x4x5;
  but n1 ≠ n2, and n4 = c differs from n3 and n5.

*Sentence 2.* P is not in the block of 5, so it is kept. After the exchange of names the labels c stand where the
label is d after the swap; call these the *new places*. A label b stays b.

- *n1 = d.* Then P = n1 stays d, so 1 is a new place; it is in none of the three kinds.
- *n1 = b, n2 = c.* Then P = n2 stays c, so 2 is not a new place, and only the kind {4} would be left. The pair is
  not x1x2, as n1 ≠ n2. If it is x3x4 or x4x5, then with 4 also 3 or 5 is a new place. So it is not {4}.
- *n1 = n2 = b*, places {4}. Again 2 is not a new place. If n3 = d, then P = n3 stays d, and 3 is a new place. If
  n3 = b, then P = n4 stays c, and 4 is not a new place.
- *n1 = b, n2 = d* does not occur, as before. ∎

**Configurations 107 and 108** (ring 13): h = 18, s = 14, y1 = 15, y2 = 16, y3 = 20; merged {1, 6, 8, 10, 12}, {2,
4}. In 107 the row is 17, 21, 23, 22, 19 = 66P6 (labels at 7, 9, 11, 11, 13). In 108 the row is 17, 21, 23, 22, 19 =
P666 (labels at 7, 7, 9, 11, 13).

Reader, for each of the two: 21 pairs for safety + 2 parts of the rule + 4 cases for c-words + 1 choice of i + 2
cases for a-words + 1 places of c + 2 more cases for a-words + 5 new colourings + 8 cases for the two sentences =
**46**.

*Where the cases stop.* For the two other rows of five vertices, 66666 and 6P66 (its pair is x2x3), the steps for
c-words hold, but the two steps for a-words leave colourings over; a search program that is not in the repository
settled them with a third step, which was not written out. For m = 4 the walk from b may be forced to b without
passing c, with all labels c, and then P does not exist. Again this concerns the cases of the text: by program,
single Kempe steps with this merge leave nothing over in all rows with m ≥ 4 and ring size at most 13, except 6666,
where 5 constant colourings stay. The configurations 70, 71, 72 are the members 66P, P66, 6P6 with m = 4 (section
5).

## 4. Theorem G: a five and an eight next to each other on the rim (396)

*Notation.* K is a hub h of degree d = m + 2 (so m ≥ 3) with the rim f, x1, …, x_m, g in this order around h, so
that g and f are neighbours, and two more vertices w and z. The vertex f is a five, g an eight, x1, …, x_m a row of
units; w and z are fives, w adjacent to f, g, z and z adjacent to g, w. The ring is, in order,

    o, (the ring vertices of the row), t, p, u, q, s

where o is seen by f, x1 and w; t by x_m and g; p by g only; u by g and z; q by z only; s by z and w. B is the set
of ring vertices shared by neighbouring units, together with o, t and u. This is the front of Theorem E with the
seven g and the five k made into one eight, and z, w in place of y, z.

**Theorem G.** If m is even, K does not appear in a minimal counterexample.

*Merge.* B is one block, proper and non-crossing as in Theorem E.

**Safety.** C4 for every two vertices of B. On the rim R_0 = f, R_1 = x1, …, R_m = x_m, R_{m+1} = g the vertices of
B other than u are shared by rim neighbours, and for v and v′ with j − i ≤ m − 1 the first three paths of Theorem E
serve; for j − i ≥ 3 there are now m + 1 − (j − i) ≥ 2 rim vertices on the second side.

- For o and t the way is now the short one, through g and f: t, g, f, o (h; w).
- For u and t: t, g, u (h; ring vertex p). For u and o: u, g, f, o (h; w).
- For u and the vertex v shared by x_{m−1} and x_m: u, g, x_m, v (h; ring vertex t).
- For u and a vertex v shared by x_j and x_{j+1} with j ≤ m − 2: u, g, h, x_j, v (x_{j+1}, x_m; f, w).

*Constant colourings.* B has the colour a; q, s and p are not a, and q ≠ s; e is the third colour besides a, q and
s.

> **Rule.** Give h the colour a. Then z = e, w = q, and g avoids a, p, e and q; so g = s, which needs p ≠ s; then f = e.
> So the colouring extends with hub a exactly if **p ≠ s and the walk from e along n1, …, n_m is not forced to s**, for
> x_m is adjacent to g.

We name the states of the constant colourings that do not extend with hub a: p = e and p = q, both with the walk
from e forced to s, and p = s, with any labels. They are treated in this order.

**State p = e.** Rename so that p = b, q = c, s = d, e = b: the walk from b is forced to d. As in Theorem E, Q
exists, the last label coloured c or d; the labels after Q are b, and in the forced walk x_Q is the colour of {c,
d} other than n_Q. Take ab | cd; q and s are in one arc.

- *q ≁ Q.* Swap the block of q: q = d, s = c, and the colouring is constant with e = b and p ≠ s. If the new walk
  from b is not forced, it can end in a colour other than c. If it is forced, then by the parity fact it agrees
  with the old one from x_Q on and ends in d ≠ c. By the rule: Extends.
- *q ~ Q.* As in Theorem E the stretch I between Q and q (the labels b after Q, the vertices of B after Q, and t,
  p, u) is one arc and a block. Swap it. Colour h = a, z = a (it sees b, c, d), g = c, w = b, f = d, and x_Q and
  the x_j after it as in the old walk, which ends in d. Before Q we need a walk from d along n1, …, n_{Q−1} that
  does not end in the colour of x_Q. As in Theorem E only the labels c, …, c (Q times), b, …, b with Q odd are in
  the way. For them the old walk ends in c, since m − Q = m − 1 − (Q − 1) is odd (**here m even is used**); but it
  ends in d. Extends.

**State p = q.** Rename so that p = q = b, s = c, e = d: the walk from d is forced to c. Take ac | bd; the only arc
between p and q is {u}.

- *p ~ q.* {u} is a block. Swap it: u = c. Colour h = a, z = a, g = d (it sees a, b, c), w = b, f = c. If the walk
  from c were forced, then with the forced walk from d and Walk Lemma (b) the labels would all be b, and, m being
  even, the walk from d would end in d; but it ends in c. So a walk from c ends in a colour other than d. Extends.
- *p ≁ q.* Swap the block of p: p = d, and the colouring is constant with p = e; it is not in S by the first state.

**State p = s.** Rename so that p = b, q = c, s = b, e = d. First take ad | bc; the only arc between p and q is
{u}.

- *p ~ q.* {u} is a block. Swap it: u = d. Colour h = a, z = a, g = c, w = d, f = b. This extends unless the walk
  from b is forced to c.
- *p ≁ q.* Swap the block of p: p = c, and s, in the arc of its neighbour q, is kept. This is a constant colouring
  with p = q, not in S by the second state.

So a colouring of this state is settled unless its walk from b is forced to c. For those take ab | cd. Again Q
exists, the last label coloured c or d, and in the forced walk x_Q is the colour of {c, d} other than n_Q.

- *q ≁ Q.* Swap the block of q: q = d, and p = s = b are kept, so this is again a colouring with p = s. If its walk
  from b is forced, then by the parity fact it agrees with the old walk from x_Q on and ends in c. Now exchange the
  names c and d, so that q = c again: the walk from b is not forced to c. So the first step of this state, with the
  split ad | bc, settles the new colouring. There is no circle: that first step uses only colourings that extend or
  have p = q.
- *q ~ Q.* The arc I between Q and q is a block, as before. Swap it. Colour h = a, z = a, g = d, w = c, f = b, and
  all x_j as in the old walk from b, which ends in c. Extends. ∎

**Configuration 396** (ring 13): h = 14, f = 15, x1, …, x_4 = 16, 17, 18, 19 (sixes), g = 20, w = 21, z = 22; o =
1, t = 9, p = 10, u = 11, q = 12, s = 13; merged {1, 3, 5, 7, 9, 11}, labels at 2, 4, 6, 8. The number m = 4 is
even.

Reader: 15 pairs for safety + 1 rule + 8 cases (two in p = e, two in p = q, four in p = s) + 4 new colourings + 1
condition after the first step of p = s + 2 uses of m even + 1 order of the states = **32**.

*Odd m.* For m odd two cases fail, both marked by the parity of m. In the state p = e the label words c, …, c (Q
times), b, …, b with Q odd are left over, and in the state p = q the word b, …, b; other colourings lead to these.
The programs confirm for ring size at most 13 that exactly these words are left over by the cases. A search program
that is not in the repository found no argument of the form of section 5 with one step for the rows of 3 or 5
vertices. The merge does not fail: by program, single Kempe steps remove all constant colourings in each of the 14
members with m odd and ring size at most 13. That is no proof in words.

## 5. Candidates (not results)

*Words used below for results of programs.* A *front argument* has the form of the proofs above: the colours of the
front give finitely many states, treated in a fixed order; in each state one or more splits are used, and for each
split a short distinction by questions "i ~ j?" about positions of the front, P and Q, with one swap in every case.
It is *of one step* if every swap gives a colouring that extends or is of an earlier state. The colourings, or
label words, for which it fails are *left over*. A *helper* is a colouring that is not constant on the merge and is
itself shown not to be in S, because a later step leads to it. C′ is RSST's largest consistent set for K: the
largest set of ring colourings, none of which extends, that has the property (S3).

A second notion of "left over" needs no front: remove constant colourings in rounds, each by *one single Kempe
step* into colourings that extend or were removed before; what stays is left over by single Kempe steps. This
second number is computed by `src/check_hubs.py`. **The numbers of cases, states, lines and helpers below come from
search programs that are not in the repository; they were computed once and are not checked.**

- **70, 71, 72** (ring 11), the front of Theorem F with m = 4. Single Kempe steps leave nothing over for the merges
  {1, 3, 5, 7}, {9, 11} (70), {1, 3, 5, 7}, {8, 10} (71) and {1, 6, 8, 10}, {2, 4} (72). Front arguments leave 7,
  7, 9 colourings over; together with short lists of windows, fans and tail families (33, 33 and 56 lines)
  everything is settled, but the count is above 60. Instead of the lists, single steps with at most 2 helpers each
  also settle them. Theorem T of the later draft [L014](draft-L014-two-fronts-and-tables.md) proves all three in words,
  and 107 and 108 once more.
- **202, 390, 236** (rings 11, 12, 12): all constant colourings that do not extend are settled by front arguments
  of one step, but with 31 cases in 9 states (202, merge {1, 4, 6, 8, 10}), 31 cases in 12 states (390, merge {1,
  5, 7, 9, 11}, {2, 4}) and 19 cases in 8 states (236, merge {1, 5, 7, 9, 11}). These are too many cases to be read
  as words. Single Kempe steps leave nothing over for the three merges.
- **383** (ring 12, in L010 with a list of 27 lines): for the merge {1, 11}, {2, 4, 6, 8, 10} used there a program
  found 10 cases in 2 states without any list; single Kempe steps leave nothing over. With the two restrictions
  that the arguments of sections 2 and 3 obey (every case extends with the hub coloured a or gives a constant
  colouring, and no swap cuts the stretch of the row from P to Q) 6 label words are left over, and no rule in words
  was found for the unrestricted cases.
- **241** (ring 14, two hubs; hub 22 with the row 666), merge {1, 7, 9, 11, 13}, {2, 6}, {3, 5}: single Kempe steps
  leave 2 constant colourings over. Front arguments of one step (41 cases in 13 states) leave 4, and these are
  settled by single Kempe steps with 2 helpers. So a complete argument exists in the terms of the program, the only
  one found at ring size 14, but with far too many cases for a proof in words.
- **109** (ring 12), merge {1, 9}, {2, 4, 6, 8}, {10, 12}: single Kempe steps leave 1 constant colouring over. By
  the search it is abababababab, and it needs three Kempe steps with 6 colourings in all; 7 cases settle the
  others. No list of windows, fans and tail families was found for it.
- **98, 97** (ring 12): with the merges of section 6, 2 colourings are left over by single Kempe steps for each.
  Front arguments left 2 and 3; for 98 one of them, ababacacacdc, was not settled by two steps.

## 6. The configurations with a hub

By program, 140 of the 633 configurations have a hub: 1 of ring size 8, 2 of ring size 9, 7 of ring size 10, 21 of
ring size 11, 54 of ring size 12, 28 of ring size 13, 27 of ring size 14. Of these 17 have two hubs: 77, 105, 109,
202, 236, 241, 317, 390, 391, 392, 393, 400, 508, 518, 551, 554, 565. Nothing lies outside the rim for 8, 12, 19,
21, 100.

The table lists them all (`results/hubs.csv` has more columns). For each hub it gives its number, the degrees of
the rim vertices in the order around the hub, and then every other vertex of K: its degree and the places of its
neighbours on the rim. So "12: 6 6 7 5 5 6, 6 at 3 4, 5 at 4 5" means a hub 12 with six neighbours, a vertex of
degree 6 adjacent to the third and fourth of them, and a five adjacent to the fourth and fifth; "at -" means that
it has no neighbour on the rim.

The merge comes from a scan by a program that is not in the repository. It went through the merges that pass Lemma
C and have at most 250 constant colourings that do not extend. The merge printed is one with the fewest colourings
left over by single Kempe steps, and for 105, 107, 108 and 396 the merge of sections 2 to 4. That it is safe and
how many it leaves over is computed again by `src/check_hubs.py`; that no other merge does better is a result of
the scan only. 37 have a merge that leaves nothing over, 14 one that leaves 1 to 5, 86 one that leaves more, 3
none: for these three (307, 314, 517) no merge within the bound was found. Of those that leave nothing over none
has ring size 14; with ring size 13 these are 107, 108, 396, 400. **"Leaves nothing over" is a result of a program,
not a proof in words.** The last column says where a proof stands; a draft is not coverage.

<!-- BEGIN HUBS -->
| Configuration | Ring | Hub: degrees on the rim, other vertices | Merge | Left over | Proof |
|---|---|---|---|---|---|
| 8 | 8 | 9: 5 6 6 6 5 | {1, 3, 5, 7} | 0 | L005 (adopted) |
| 12 | 9 | 10: 6 6 6 6 5 | {1, 7} {4, 6} | 0 | draft L010 |
| 38 | 9 | 10: 6 6 7 5 5, 5 at 3 4 | {1, 4, 6, 8} | 0 | draft L010 |
| 19 | 10 | 11: 5 6 6 6 6 5 | {1, 3, 5, 7, 9} | 0 | L006 (adopted) |
| 45 | 10 | 15: 6 7 6 5 5, 5 at 2, 5 at 2, 5 at - | {1, 5, 7, 9} {2, 4} | 0 | draft L010 |
| 46 | 10 | 15: 6 7 5 5 6, 5 at 2, 5 at 2, 5 at - | {1, 5, 7, 9} {2, 4} | 0 | draft L010 |
| 48 | 10 | 11: 6 6 7 6 5, 5 at 3 4 | {4, 6} {8, 10} | 0 | draft L010 |
| 77 | 10 | 11: 6 7 5 5 6, 6 at 2 3, 6 at 3 4; 16: 5 5 7 6 6, 6 at 1 2, 6 at 2 3 | {1, 3, 5, 7, 9} | 0 | L006 (adopted) |
| 117 | 10 | 11: 5 6 7 7 5, 5 at 3 4 | {1, 3, 5, 7, 9} | 5 | - |
| 344 | 10 | 15: 5 5 6 6 8, 5 at 5, 5 at 1 5 | {1, 3, 7, 9} | 0 | draft L010 |
| 21 | 11 | 12: 6 6 6 6 6 5 | {1, 4, 6, 8, 10} | 0 | draft L010 |
| 70 | 11 | 14: 6 7 5 5 6, 6 at 2, 5 at 2, 5 at - | {1, 3, 5, 7} {9, 11} | 0 | - |
| 71 | 11 | 14: 6 7 5 5 6, 5 at 2, 6 at 2, 5 at - | {1, 3, 5, 7} {8, 10} | 0 | - |
| 72 | 11 | 16: 6 7 6 5 5, 5 at 2, 6 at 2, 5 at - | {1, 6, 8, 10} {2, 4} | 0 | - |
| 78 | 11 | 16: 5 6 7 6 6, 5 at 2, 6 at 2 3 | {3, 5, 7, 9} | 0 | - |
| 82 | 11 | 12: 6 6 6 7 5 5, 5 at 4 5 | {2, 4, 6, 8} {9, 11} | 0 | draft L010 |
| 105 | 11 | 12: 6 6 7 5 5 6, 6 at 3 4, 5 at 4 5; 18: 5 6 7 6 5, 6 at 1 2, 6 at 2, 6 at 2 3 | {1, 3, 5, 7, 9} | 0 | L011, Theorem E |
| 134 | 11 | 16: 7 7 6 5 5, 5 at 2, 5 at 2, 5 at -, 5 at 1 5 | {1, 5, 7} {2, 4} {8, 10} | 0 | - |
| 135 | 11 | 12: 6 7 7 6 5, 5 at 2 3 | {2, 4, 6, 8, 10} | 11 | - |
| 136 | 11 | 12: 6 6 7 7 5, 5 at 3 4 | {1, 10} {2, 4, 6} {7, 9} | 12 | - |
| 202 | 11 | 12: 7 7 5 5 6, 5 at 1 5, 6 at 2 3, 6 at 3 4; 17: 5 5 7 6 6, 6 at 1 2, 7 at 2 3, 5 at - | {1, 4, 6, 8, 10} | 0 | - |
| 242 | 11 | 12: 7 7 7 5 5, 5 at 1 2, 5 at 3 4 | {1, 6, 8, 10} | 0 | - |
| 349 | 11 | 17: 6 8 6 5 5, 5 at 2, 5 at 2, 5 at 2 | {1, 6, 8, 10} {2, 5} | 0 | - |
| 350 | 11 | 17: 6 8 5 5 6, 5 at 2, 5 at 2, 5 at 2 | {1, 6, 8, 10} {2, 5} | 0 | draft L010 |
| 355 | 11 | 15: 6 8 5 5 6, 5 at 2 3, 5 at 2, 5 at 2, 5 at - | {1, 3, 6, 8} {9, 11} | 0 | - |
| 363 | 11 | 16: 6 5 6 6 8, 5 at 5, 5 at 1 5 | {1, 3, 5, 10} | 0 | - |
| 368 | 11 | 16: 5 5 6 6 8, 5 at 5, 6 at 1 5 | {1, 8, 10} {3, 5, 7} | 4 | - |
| 424 | 11 | 16: 7 5 5 6 8, 5 at 5, 5 at 1 5 | {1, 3, 8, 10} {4, 7} | 8 | - |
| 425 | 11 | 16: 7 6 5 5 8, 5 at 5, 5 at 1 5 | {1, 3, 8, 10} {4, 7} | 8 | - |
| 427 | 11 | 15: 5 5 6 7 8, 5 at 1 5, 5 at 4 5 | {1, 3, 5, 8, 10} | 11 | - |
| 583 | 11 | 17: 5 5 6 6 9, 5 at 5, 5 at 5, 5 at 1 5 | {1, 3, 5, 7, 10} | 0 | - |
| 89 | 12 | 15: 6 7 5 5 6, 6 at 2, 6 at 2, 5 at - | {1, 11} {2, 5, 7, 9} | 30 | - |
| 90 | 12 | 15: 6 7 6 5 5, 6 at 2, 6 at 2, 5 at - | {1, 3, 5, 7, 9, 11} | 16 | - |
| 92 | 12 | 17: 6 7 6 5 5 6, 5 at 2, 5 at 2, 5 at - | {1, 5, 7, 9, 11} {2, 4} | 0 | draft L010 |
| 93 | 12 | 17: 6 7 5 5 6 6, 5 at 2, 5 at 2, 5 at - | {1, 5, 7, 9, 11} {2, 4} | 0 | draft L010 |
| 94 | 12 | 15: 6 7 5 5 6, 5 at 2, 6 at 2, 5 at -, 6 at - | {1, 9, 11} {2, 5, 7} | 10 | - |
| 97 | 12 | 13: 6 6 6 7 6 5, 5 at 4 5 | {2, 4, 6, 8, 10, 12} | 2 | - |
| 98 | 12 | 13: 6 6 6 6 7 5, 5 at 4 5 | {1, 9, 11} {2, 4, 6, 8} | 2 | - |
| 99 | 12 | 13: 6 6 6 7 5 6, 5 at 4 5 | {1, 3, 5, 7, 9, 11} | 0 | L006 (adopted) |
| 100 | 12 | 13: 5 6 6 6 6 6 5 | {1, 3, 5, 7, 9, 11} | 0 | draft L009 |
| 109 | 12 | 13: 6 6 6 7 5 6, 5 at 5 6, 6 at 4 5; 14: 6 6 7 6 5, 6 at 1 2, 6 at 2, 6 at 2 3 | {2, 4, 6, 8} {10, 12} | 0 | - |
| 173 | 12 | 15: 6 7 5 5 6, 7 at 2, 5 at 2, 5 at -, 5 at - | {1, 3, 5, 7} {8, 12} | 10 | - |
| 174 | 12 | 15: 6 7 5 5 6, 5 at 2, 7 at 2, 5 at -, 5 at - | {1, 3, 5, 7} {8, 12} | 10 | - |
| 175 | 12 | 17: 6 7 7 5 5, 5 at 2, 6 at 2, 5 at -, 5 at 3 4 | {1, 6, 8, 10} {2, 4} | 11 | - |
| 176 | 12 | 17: 7 7 6 5 5, 5 at 2, 6 at 2, 5 at -, 5 at 1 5 | {1, 6, 9, 11} {2, 4} | 8 | - |
| 177 | 12 | 17: 6 7 6 5 5, 5 at 2, 7 at 2, 5 at -, 5 at - | {1, 7, 9, 11} {4, 6} | 2 | - |
| 179 | 12 | 13: 5 6 6 7 7 5, 5 at 4 5 | {1, 3, 5, 7, 9, 11} | 14 | - |
| 236 | 12 | 13: 7 6 5 5 7, 5 at 4 5, 6 at 1 2, 6 at 2 3, 6 at 2; 18: 5 5 7 6 6 6, 5 at 1 2, 7 at 2 3, 5 at - | {1, 3, 5, 7} {8, 12} {9, 11} | 0 | - |
| 250 | 12 | 13: 6 7 7 7 5, 5 at 1 2, 5 at 3 4 | {1, 5, 7, 9, 11} {2, 4} | 19 | - |
| 251 | 12 | 13: 7 7 7 5 6, 5 at 1 2, 5 at 3 4 | {1, 3, 5, 7, 9, 11} | 14 | - |
| 258 | 12 | 16: 7 5 6 7 7, 5 at 1 5, 5 at 4 5 | {1, 7, 9, 11} {2, 4, 6} | 16 | - |
| 371 | 12 | 18: 6 8 6 5 5, 5 at 2, 6 at 2, 5 at 2 | {1, 7, 9, 11} {2, 6} {3, 5} | 3 | - |
| 372 | 12 | 18: 6 8 5 5 6, 5 at 2, 6 at 2, 5 at 2 | {1, 7, 9, 11} {2, 6} {3, 5} | 3 | - |
| 375 | 12 | 16: 6 8 5 5 6, 5 at 2 3, 6 at 2, 5 at 2, 5 at - | {1, 3, 6, 8} {10, 12} | 3 | - |
| 376 | 12 | 16: 6 8 5 5 6, 5 at 2 3, 5 at 2, 6 at 2, 5 at - | {1, 3, 6, 8} {9, 11} | 3 | - |
| 383 | 12 | 13: 6 6 6 8 5 5, 5 at 4 5, 5 at 4 | {1, 11} {2, 4, 6, 8, 10} | 0 | draft L010 |
| 387 | 12 | 15: 5 5 6 6 8, 6 at 4 5, 6 at 5, 5 at - | {1, 3, 5, 7} {9, 11} | 10 | - |
| 388 | 12 | 15: 6 5 5 6 8, 6 at 4 5, 6 at 5, 5 at - | {1, 3, 5, 7, 9, 11} | 9 | - |
| 389 | 12 | 17: 5 5 6 6 8, 6 at 5, 6 at 1 5, 5 at - | {1, 3, 9, 11} {5, 7} | 5 | - |
| 390 | 12 | 17: 5 5 8 6 6, 5 at 3, 5 at 3, 6 at 2 3, 5 at -, 6 at 1 2; 18: 6 8 5 5 6, 5 at 2, 5 at 2, 6 at 2 3, 5 at -, 6 at 3 4 | {1, 5, 7, 9, 11} {2, 4} | 0 | - |
| 391 | 12 | 15: 6 8 5 5 6, 6 at 2, 5 at 2, 5 at 2, 6 at -, 5 at -; 18: 5 8 6 6 5, 5 at 2, 5 at 2, 6 at 2, 5 at -, 6 at - | {1, 7, 9, 11} {2, 6} | 6 | - |
| 392 | 12 | 15: 6 8 5 5 6, 6 at 2, 5 at 2, 6 at 2, 5 at -, 5 at -; 18: 6 8 6 5 5, 5 at 2, 5 at 2, 6 at 2, 5 at -, 6 at - | {1, 3, 5, 7} {8, 12} {9, 11} | 0 | - |
| 393 | 12 | 15: 6 8 5 5 6, 5 at 2, 5 at 2, 6 at 2, 5 at -, 6 at -; 18: 6 8 5 5 6, 5 at 2, 5 at 2, 6 at 2, 5 at -, 6 at - | {1, 7, 9, 11} {2, 6} | 6 | - |
| 442 | 12 | 16: 6 8 7 5 5, 5 at 2 3, 5 at 2, 5 at 2, 5 at - | {1, 3, 5, 7, 9} {10, 12} | 23 | - |
| 443 | 12 | 16: 5 8 7 6 5, 5 at 2 3, 5 at 2, 5 at 2, 5 at - | {1, 3, 5, 7, 9} {10, 12} | 23 | - |
| 451 | 12 | 17: 7 5 6 6 8, 5 at 5, 5 at 1 5 | {1, 3, 5, 9, 11} {6, 8} | 8 | - |
| 452 | 12 | 17: 7 6 6 5 8, 5 at 5, 5 at 1 5 | {1, 3, 5} {6, 8, 10, 12} | 8 | - |
| 453 | 12 | 17: 7 6 5 6 8, 5 at 5, 5 at 1 5 | {1, 3, 5, 11} {6, 8, 10} | 10 | - |
| 462 | 12 | 17: 7 5 5 6 8, 5 at 5, 6 at 1 5 | {1, 3, 9, 11} {4, 8} {5, 7} | 20 | - |
| 463 | 12 | 17: 7 6 5 5 8, 5 at 5, 6 at 1 5 | {1, 3, 9, 11} {4, 8} {5, 7} | 20 | - |
| 465 | 12 | 16: 6 5 6 7 8, 5 at 1 5, 5 at 4 5 | {1, 3, 5, 7, 9, 11} | 20 | - |
| 482 | 12 | 15: 5 5 6 7 8, 5 at 4 5, 6 at 5, 5 at - | {1, 11} {2, 10} {3, 5, 7, 9} | 13 | - |
| 484 | 12 | 17: 5 5 6 6 8, 5 at 5, 7 at 1 5, 5 at - | {1, 9, 11} {2, 4, 6, 8} | 11 | - |
| 485 | 12 | 17: 7 5 5 6 8, 6 at 5, 5 at 1 5, 5 at - | {1, 7, 9, 11} {2, 6} {3, 5} | 11 | - |
| 491 | 12 | 15: 6 6 5 5 8, 5 at 4 5, 7 at 5, 5 at -, 5 at - | {1, 11} {2, 8} {3, 5, 7} | 2 | - |
| 508 | 12 | 16: 7 6 5 5 8, 5 at 1 5, 6 at 4 5, 6 at 3 4; 17: 5 5 6 6 8, 5 at 5, 7 at 1 5, 6 at 1 2 | {1, 3, 9, 11} {4, 8} {5, 7} | 15 | - |
| 523 | 12 | 13: 8 7 7 5 5, 5 at 1 2, 5 at 3 4, 5 at 1 | {1, 7, 9, 11} {2, 4, 6} | 10 | - |
| 528 | 12 | 16: 5 5 7 7 8, 5 at 1 5, 5 at 4 5, 5 at 3 4 | {1, 3, 5, 11} {6, 8, 10} | 18 | - |
| 560 | 12 | 17: 8 5 5 6 8, 5 at 5, 5 at 1 5, 5 at 1 2 | {1, 3, 5, 11} {6, 8, 10} | 24 | - |
| 561 | 12 | 17: 8 6 5 5 8, 5 at 5, 5 at 1 5, 5 at 1 2 | {1, 3, 5, 9, 11} {6, 8} | 23 | - |
| 591 | 12 | 18: 6 5 5 6 9, 5 at 5, 5 at 5, 6 at 1 5 | {1, 3, 9, 11} {4, 6, 8} | 19 | - |
| 592 | 12 | 18: 5 5 6 6 9, 5 at 5, 6 at 5, 5 at 1 5 | {1, 3, 9, 11} {4, 8} {5, 7} | 20 | - |
| 606 | 12 | 18: 7 6 5 5 9, 5 at 5, 5 at 5, 5 at 1 5 | {1, 3, 7, 9, 11} {4, 6} | 23 | - |
| 610 | 12 | 17: 7 5 5 6 9, 5 at 5, 5 at 1 5, 5 at 4 5 | {1, 3, 5} {6, 8, 10, 12} | 22 | - |
| 611 | 12 | 17: 7 6 5 5 9, 5 at 5, 5 at 1 5, 5 at 4 5 | {1, 3, 5, 11} {6, 8, 10} | 15 | - |
| 107 | 13 | 18: 6 7 6 6 5 5, 5 at 2, 6 at 2, 5 at - | {1, 6, 8, 10, 12} {2, 4} | 0 | L011, Theorem F |
| 108 | 13 | 18: 6 7 5 5 6 6, 5 at 2, 6 at 2, 5 at - | {1, 6, 8, 10, 12} {2, 4} | 0 | L011, Theorem F |
| 214 | 13 | 16: 6 7 5 5 6, 5 at 2, 7 at 2, 6 at -, 5 at - | {1, 9} {2, 5, 7} {11, 13} | 115 | - |
| 218 | 13 | 14: 6 6 6 7 7 5, 5 at 4 5 | {1, 4, 6, 8, 10, 12} | 29 | - |
| 220 | 13 | 14: 5 6 6 7 7 5, 6 at 4 5, 5 at 5 | {1, 3, 5, 7, 9} {11, 13} | 18 | - |
| 285 | 13 | 18: 7 7 6 5 7, 5 at 5, 6 at 1 5, 5 at 1 2 | {1, 3} {4, 6} {7, 9, 11, 13} | 42 | - |
| 395 | 13 | 14: 6 6 6 6 8 5, 5 at 4 5, 5 at 5 | {1, 9, 11} {2, 4, 6, 8} | 7 | - |
| 396 | 13 | 14: 6 6 6 8 5 6, 5 at 4 5, 5 at 4 | {1, 3, 5, 7, 9, 11} | 0 | L011, Theorem G |
| 397 | 13 | 14: 6 6 6 8 5 5, 6 at 4 5, 5 at 4 | {2, 4, 6, 8} {9, 13} {10, 12} | 1 | - |
| 400 | 13 | 18: 5 5 8 6 6, 5 at 3, 6 at 3, 6 at 2 3, 5 at -, 6 at 1 2; 19: 6 8 5 5 6, 5 at 2, 6 at 2, 6 at 2 3, 5 at -, 6 at 3 4 | {1, 6, 8, 10, 12} {2, 4} | 0 | - |
| 492 | 13 | 14: 5 6 6 8 7 5, 5 at 4 5, 5 at 4 | {1, 3, 5, 7, 9} {10, 13} | 10 | - |
| 512 | 13 | 18: 7 6 5 6 8, 6 at 5, 5 at 1 5, 5 at - | {1, 3, 5, 7, 9, 12} | 36 | - |
| 514 | 13 | 16: 6 5 5 7 8, 6 at 4 5, 6 at 5, 5 at -, 5 at - | {1, 3, 5, 7} {8, 10} {11, 13} | 35 | - |
| 515 | 13 | 16: 6 6 5 5 8, 7 at 4 5, 5 at 5, 6 at -, 5 at - | {1, 3, 5, 7} {8, 10, 12} | 20 | - |
| 518 | 13 | 18: 5 5 8 6 6, 5 at 3, 5 at 3, 7 at 2 3, 5 at -, 6 at 1 2, 5 at -; 19: 7 8 5 5 6, 5 at 2, 5 at 2, 6 at 2 3, 5 at -, 6 at 3 4, 5 at 1 5 | {1, 5, 7, 9, 12} {2, 4} | 4 | - |
| 530 | 13 | 14: 8 7 7 5 6, 5 at 1 2, 5 at 3 4, 5 at 1 | {1, 3, 5, 10, 12} {6, 9} | 12 | - |
| 537 | 13 | 18: 7 5 6 7 8, 5 at 5, 5 at 1 5, 5 at 3 4 | {1, 10, 12} {2, 9} {3, 5} {6, 8} | 56 | - |
| 538 | 13 | 18: 7 7 6 5 8, 5 at 5, 5 at 1 5, 5 at 1 2 | {1, 3, 5} {7, 9, 11, 13} | 61 | - |
| 539 | 13 | 18: 7 7 5 6 8, 5 at 5, 5 at 1 5, 5 at 1 2 | {1, 12} {2, 7, 9, 11} {3, 5} | 57 | - |
| 540 | 13 | 18: 7 5 5 7 8, 5 at 5, 6 at 1 5, 5 at 4 5 | {1, 3, 12} {4, 6, 8, 11} | 84 | - |
| 545 | 13 | 18: 7 5 5 6 8, 5 at 5, 7 at 1 5, 5 at - | {1, 12} {2, 11} {4, 6, 8, 10} | 64 | - |
| 551 | 13 | 17: 7 6 5 5 8, 5 at 1 5, 7 at 4 5, 6 at 3 4, 5 at -; 18: 5 5 6 7 8, 5 at 5, 7 at 1 5, 6 at 1 2, 5 at 3 4 | {1, 3, 5, 7, 9, 12} | 29 | - |
| 565 | 13 | 16: 5 5 6 8 8, 5 at 4 5, 6 at 5, 5 at 4, 6 at -; 18: 8 5 6 6 8, 5 at 5, 5 at 1 5, 5 at -, 6 at 1 | {1, 3, 10, 12} {4, 7, 9} | 13 | - |
| 566 | 13 | 14: 8 7 8 5 5, 5 at 1 2, 5 at 3 4, 5 at 1, 5 at 3 | {2, 4, 6} {7, 9, 11, 13} | 50 | - |
| 595 | 13 | 18: 6 9 5 5 6, 5 at 2, 5 at 2 3, 6 at 2, 5 at 2, 5 at - | {1, 3} {4, 11, 13} {5, 7, 9} | 32 | - |
| 596 | 13 | 19: 5 5 6 6 9, 5 at 5, 6 at 5, 6 at 1 5 | {1, 10, 12} {2, 4} {5, 7, 9} | 38 | - |
| 616 | 13 | 18: 7 6 5 6 9, 5 at 5, 5 at 1 5, 5 at 4 5 | {1, 3, 5, 12} {7, 11} {8, 10} | 56 | - |
| 617 | 13 | 19: 7 6 5 5 9, 5 at 5, 6 at 5, 5 at 1 5 | {1, 3} {4, 8} {5, 7} {9, 13} {10, 12} | 60 | - |
| 238 | 14 | 19: 6 7 6 6 5 5 5, 5 at 2, 6 at 2, 5 at - | {1, 6, 8, 13} {2, 4} {9, 12} | 22 | - |
| 239 | 14 | 17: 6 7 6 5 5, 6 at 2, 7 at 2, 6 at -, 5 at -, 5 at - | {1, 3, 5, 7} {8, 14} {9, 11, 13} | 29 | - |
| 240 | 14 | 20: 5 7 7 6 6 5, 5 at 2, 6 at 2, 6 at 2 3 | {1, 9, 11, 13} {2, 8} {3, 5, 7} | 18 | - |
| 241 | 14 | 15: 5 6 6 7 6 5 5, 6 at 4 5, 6 at 5 6, 6 at 5; 22: 5 7 7 6 6 6, 5 at 1 2, 5 at 2, 6 at 2, 6 at 2 3 | {1, 7, 9, 11, 13} {2, 6} {3, 5} | 2 | - |
| 307 | 14 | 17: 7 7 5 5 6, 5 at 2, 7 at 2, 6 at -, 5 at 1 5, 5 at - | none scanned | - | - |
| 308 | 14 | 17: 5 5 6 7 7, 7 at 4 5, 6 at 5, 6 at -, 5 at - | {1, 7, 11, 13} {2, 4, 6} {8, 10} | 101 | - |
| 309 | 14 | 17: 7 7 5 5 6, 6 at 1 2, 7 at 2, 6 at 2, 5 at - | {1, 3, 5, 7} {8, 14} {9, 11, 13} | 87 | - |
| 310 | 14 | 17: 6 5 5 7 7, 7 at 4 5, 6 at 5, 6 at -, 5 at - | {1, 7, 11, 13} {2, 4, 6} {8, 10} | 94 | - |
| 311 | 14 | 17: 7 7 6 5 5, 6 at 1 2, 7 at 2, 6 at 2, 5 at - | {1, 3, 5, 7, 9, 11, 13} | 69 | - |
| 312 | 14 | 17: 7 6 5 6 7, 7 at 4 5, 6 at 4, 5 at -, 5 at 1 2 | {1, 11, 13} {2, 10} {3, 5, 7, 9} | 96 | - |
| 313 | 14 | 19: 5 6 7 6 6 5 5, 5 at 2, 7 at 2 3, 5 at - | {1, 9} {2, 4, 6, 8} {10, 12, 14} | 39 | - |
| 314 | 14 | 17: 7 7 5 5 6, 6 at 1 2, 6 at 2, 7 at 2, 5 at -, 5 at - | none scanned | - | - |
| 315 | 14 | 17: 5 6 7 6 5, 7 at 2 3, 7 at 3, 6 at 3, 5 at 2, 5 at - | {1, 3, 5, 7, 9, 11, 13} | 47 | - |
| 316 | 14 | 18: 6 5 5 6 7 7, 7 at 1 6, 5 at 1, 5 at 4 5, 5 at - | {1, 11, 13} {2, 8, 10} {3, 5, 7} | 55 | - |
| 317 | 14 | 15: 6 6 7 7 5 6 5, 6 at 3 4, 5 at 4 5, 5 at 5 6, 5 at 4; 21: 6 7 7 5 5, 5 at 1 2, 6 at 2, 6 at 2, 7 at 2 3, 6 at 3, 5 at 3 | {2, 4, 6, 12, 14} {7, 11} {8, 10} | 14 | - |
| 322 | 14 | 20: 5 7 7 6 5, 5 at 2, 7 at 2, 7 at 2 3, 5 at - | {1, 11, 13} {2, 10} {3, 5, 7, 9} | 89 | - |
| 323 | 14 | 18: 7 7 7 5 5, 5 at 2 3, 7 at 1 2, 6 at 2, 5 at - | {1, 3, 5, 7, 9, 11, 13} | 86 | - |
| 401 | 14 | 17: 5 5 6 6 6 8, 6 at 5 6, 6 at 6, 5 at - | {1, 3, 5, 7, 9} {10, 14} {11, 13} | 28 | - |
| 516 | 14 | 20: 6 8 6 5 5, 5 at 2, 5 at 2, 7 at 2, 6 at -, 5 at - | {1, 9, 11, 13} {2, 8} {3, 5, 7} | 74 | - |
| 517 | 14 | 20: 6 8 5 5 6, 5 at 2, 5 at 2, 7 at 2, 6 at -, 5 at - | none scanned | - | - |
| 519 | 14 | 17: 6 5 5 6 8, 7 at 4 5, 6 at 5, 6 at -, 5 at - | {1, 3, 5, 7, 13} {8, 12} {9, 11} | 64 | - |
| 549 | 14 | 18: 8 6 5 7 7, 5 at 1 5, 6 at 4 5, 5 at 1, 5 at 4 | {1, 5, 7, 9, 11, 13} {2, 4} | 103 | - |
| 550 | 14 | 18: 7 5 5 6 8, 5 at 1 5, 7 at 4 5, 6 at 4, 5 at - | {1, 11, 13} {2, 10} {3, 5, 7, 9} | 121 | - |
| 552 | 14 | 17: 5 5 6 7 8, 7 at 4 5, 6 at 5, 5 at -, 5 at 3 4 | {1, 13} {2, 12} {3, 5, 9, 11} {6, 8} | 151 | - |
| 553 | 14 | 18: 8 5 5 7 7, 5 at 1 5, 6 at 4 5, 6 at 1, 5 at 4, 5 at 1 | {1, 11, 13} {2, 6} {3, 5} {7, 10} | 85 | - |
| 554 | 14 | 15: 6 6 7 8 5 6 5, 5 at 3 4, 5 at 4 5, 5 at 5 6; 21: 6 7 8 5 5, 5 at 1 2, 6 at 2, 6 at 2, 7 at 2 3, 5 at 3 | {2, 4, 6, 8, 10, 12, 14} | 41 | - |
| 555 | 14 | 18: 7 5 5 7 8, 5 at 1 5, 7 at 4 5, 5 at 5, 5 at - | {1, 3} {4, 6, 8, 10, 12, 14} | 90 | - |
<!-- END HUBS -->

## 7. Odd hub degree, odd runs of fives, several hubs

- **Odd hub degree.** Theorem E needs m odd, that is d = m + 3 even; Theorem F needs m = 5, d = 6; Theorem G needs
  m even, d = m + 2 even. So in all three families found here the degree of the hub is even. For the other parity
  the cases break at the same place as those of Theorem A of L010: a walk that alternates between two colours ends
  in the wrong one. The one exception with a proof is Theorem E for rows made of pairs only, where d is odd (end of
  section 2). The families and merges do not break: for odd d too, single Kempe steps remove everything in the
  members of the families of Theorems E and G with ring size at most 13, but no argument in words was found.
- **Runs of fives of odd length.** In the fronts above f and k (Theorem E) and y1 and y3 (Theorem F) are single
  fives outside the row. A row with a run of three fives cannot be cut into units, so the method does not reach it.
  No front with an odd run of fives inside the row was found for which the argument closes.
- **Several hubs.** The arguments found use one hub each: hub 12 for 105, hub 22 for 241. For 390 and 400 the front
  arguments with either hub gave the same numbers of cases. No argument that uses two hubs at once was found, and
  none was looked for systematically.

## 8. What was tried and failed

"Not found" is never "does not exist". The searches named here are not in the repository.

- **Merges at ring size 14.** For the 27 configurations of ring size 14 with a hub no merge was found whose
  constant colourings are all removed by single Kempe steps. The nearest is 241 (2 left over), then 317 (14), 240
  (18) and 238 (22). The scan only looked at merges that pass Lemma C, with the bound of section 6, and at single
  steps.
- **No usable merge.** For 371, 372, 452, 462, 463, 545, 596, 617 every merge that passes Lemma C has a constant
  colouring in C′ (`results/merge_walk_ranking.csv`), so no Kempe argument that starts from such a merge can work
  there. A search found the same for 309, 311 and 312 of ring size 14; this was not computed again.
- **A shorter argument for 107 and 108.** 8 cases in three states settle 107 and 108 separately, but not the other
  rows of Theorem F. The version of section 3 was preferred, because it is one argument for the family.
- **Front arguments with the two restrictions** named at 383 in section 5 leave 4 to 9 label words over for 70, 71,
  72, 45, 46. Without them 70 is settled by 21 cases in 3 states, but several cases then need a hub colour other
  than a and have no rule in words.
- **Deeper steps.** For 109 the last colouring needs three steps. The search for lists of windows, fans and tail
  families found none for it, and none for two words of 241.
- **Rows that are not configurations.** An earlier version also claimed Theorem F for m = 3 and counted rows of one
  vertex (Theorem E) and of two vertices (Theorem G). There the hub has degree 4, so these are not configurations,
  and they were dropped.

## 9. Programs

`python -m src.check_hubs` and `python -m src.test_hubs` (about three minutes each on a free machine). They are
pure Python; `numpy` is used only for the largest consistent set (through `src/reducibility.py`). The files read
are `results/merge_walk/configuration-105.txt`, `-107.txt`, `-108.txt` and `-396.txt` (merge and the path for each
pair, in the format of L010, without a list), and `results/hubs.csv`. The steps of the theorems are in
`src/merge_walk_hubs.py`. Results of 2026-12-24:

- **Theorems E, F, G**, step by step: E for all 30 rows with m odd and ring size at most 15; G for all 29 rows with
  m even and ring size at most 15, and for 666666 (ring size 17); F for its six rows. The program builds the free
  completion from the notation of the text. It confirms the ring order and what each x_j sees, the degree of the
  hub, RSST's conditions as section 1 names them, and that the only edges between ring vertices are those of the
  ring; every safety path with the vertices counted on its sides as in the text, and safety once more with the
  repository's own test of Lemma C; the rule in both directions, with the forced colours of the front; the three
  states and their renaming; for every colouring that does not extend and every pattern the case that applies, the
  claim that a set is one block, the new colouring as described, and that a swap which should lead to an earlier
  state does so. For a walk that is forced again after a swap it confirms that Q is kept and the colours from x_Q
  on are the same; for the three choices of (z, k, f), that each works exactly if the walk allows it, and that
  there are no other choices; that a-words never extend. Nothing is left over.
- **The two sentences of Theorem F**, case by case, on the 24 label words, for all exchanges of labels c and d that
  a swap could make; and the three kinds of places of the labels c.
- **Where the cases stop**: E for the 15 rows with m even and ring size at most 13, G for the 14 rows with m odd:
  the words for which a case fails are exactly those named at the end of sections 2 and 4, and none for rows made
  of pairs only in E. F for 66666 and 6P66 (only a-words are left over) and for the rows of four vertices (the
  c-words for which a case fails have all labels c).
- **The same for all divisions into classes** (L010, section 9) in place of the patterns: E and G up to ring size
  11 and G for the row of 396; F for its six rows. The same words are left over.
- **Structure and safety alone** for all rows of up to 9 vertices in the three families.
- **The parity fact** for up to 9 labels, and its use for every exchange of labels c and d before Q.
- **The four configurations**: that they are the members named, with the numbers of the vertices given; that the
  files have exactly the paths of the text; and, without the arguments in words, that single Kempe steps remove all
  constant colourings and that no constant colouring is in the largest consistent set. Among the 633 the members of
  the families are 105 (E), 70, 71, 72, 107, 108 (F) and 396 (G).
- **The hubs**: the table of section 6 with all its columns but the last, the merges named in section 5 with what
  they leave over, and what the merges of the families leave over for the other rows with ring size at most 13.
- **This text**: the two tables between the marks `BEGIN` and `END`; the hypotheses and the bounds on m, the place
  where the parity is used, the rules and their conditions, the renaming in each state, the splits, the headings of
  the cases, the colours of the front and the triples (z, k, f), the safety paths with their brackets, the numbers,
  merges, labels and rows of the four configurations, the sums at "Reader", and the numbers in section 6.
- **Damage**: `src/test_hubs.py` changes the files, the table, this text, the formulas and the functions, one place
  at a time; each change is refused, for a reason expected (2248 refusals). It also computes in a second way what
  single Kempe steps leave over for 33 of the merges, some extensions, and the test whether two configurations are
  the same.

**By hand only** (no program checks them): the general proofs beyond the sizes above; the statements taken from
L004, L007, L010 and RSST; the reasons, that is all sentences between the formulas, among them the proof of the two
sentences of Theorem F as it is worded here (its cases are followed by a program separately); the counts "things to
check" other than the pairs and the sums; the last column of the table of hubs, apart from the four rows of this
draft; and what is said in sections 2, 3, 4, 5, 7 and 8 to come from programs that are not in the repository.

## Record

- **Found by the first reader.** The totals for 105 and 396 did not match their own breakdowns (21 and 30 instead
  of 19 and 28 by the count used then). Rows were counted for which the hub has degree 4. The reason was missing
  why x_Q is again the colour of {c, d} other than n_Q when Q = m; the parity fact is the answer. The text said
  that the *merges* fail for the other parity, where only the cases do. In the table of hubs ten merges printed as
  best did not attain the number printed. That a-words never extend was said for the hub colour a only. No program
  compared the text with the checkers. The proof of the two sentences of Theorem F is this reader's; before that
  they were only tested.
- **Second reading, 15 corrections**, each checked again by hand before it was taken in; none was rejected. The
  definition of a minimal counterexample was cited in a weaker form that is only a consequence of RSST's. The word
  "label word" was not defined. The safety paths within A of Theorem F were cited and not written out, and the two
  kinds that pass s were missing. The status was out of date. The other eleven are: which ring vertices are shared
  by the row and the front; Q as a number for a pair; the form of the proofs; RSST's conditions for the members;
  two on the indices of the rim paths; what x_Q sees in the first state of Theorem E; the proof for rows made of
  pairs only, which is that reader's; the colour of s before Sentence 1; the definitions at the head of section 5;
  and the remark on odd d in section 7 that follows from the rows of pairs.
- **Errors made and corrected before.** The first safety paths of Theorem E, through R_{i+1}, h, R_j and with a
  wrong x in u, g, h, x_j, v, were rejected by the check. A run of the search with a wrong bound on the number of
  words reported "0 cases" for rows of six or seven sixes; that means "not computed", and it is not used.
- **When this text was put into the repository** the count was changed to the rule of L010, and the checkers were
  written anew. New in the text are the exact words left over for m odd in Theorem G, the name v′ in the paths and
  the order of some colours. A first version of the checks named a merge for 70 and 71 in the numbering of the
  family instead of that of the data file; it was refused as not safe. And a wrong triple (z, k, f) in the state p =
  s of Theorem E went unnoticed at first when f = d, because there the walk from f never ends well; now the program
  compares the triples with all colourings of the front that fit.
