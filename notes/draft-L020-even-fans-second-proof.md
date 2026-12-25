# L020 — For every even k ≥ 8, a second and shorter proof: a vertex with a path of k fives around it is not in a minimal counterexample

**Status:** draft. The lemmas and Theorem 1 are hand proofs for all even k ≥ 8. The main step, Theorem T, is a **proof
by cases: 34 rows, written out in 264 lines, the same for every k. The cases were found by a search program and are
checked by programs, for all k. They are written out so that they can be followed by hand, but no person has followed
all of them.** Not adopted; not formalized. Nothing here is counted as coverage: that is decided in `lemmas/`.

The statement is that of the draft [L017](draft-L017-even-fans.md). The reducer, the cases and most of the argument
are others. *Which of the two to read:* section 9 recommends this one, and says why, and what speaks for L017.

*Reading.* Two readers besides the writer, one after the other. The first went through an earlier version. Nothing that
the theorem needs was refuted. Lemmas K and S, Theorem 1 with the use of the short ring, and the reducer in an older
form were read by hand; Theorem 1 and the rows were checked for all k with programs written separately. Found were
false side remarks, among them a wrong count, and missing reasons for some words; they are mended (see the Record).

The second reader went through this text and refuted nothing that the theorem needs. By hand: Lemmas 2, P, K, S, A, B,
R and L, all five parts of Theorem 1, the short ring, the end of section 7, and 15 of the 34 rows (1, 2, 4, 5, 8, 9,
10, 11, 13, 14, 15, 19, 20, 31, 34; in row 1 one front was only sampled). By programs of the reader's own: all rows,
all lines of the list and the table of Lemma L for all even k, by another method. Found were one false reason in the
list, a false claim about what the program reads and a wrong count (see the Record). *The other 19 rows have only been
checked by programs.* **What is newer has been read by nobody else:** the corrections after that, the columns of the
list that say what is swapped and which labels result, and the reworded counts.

A *fan* Fan(k), k ≥ 3, is a vertex h, the *hub*, of degree k + 3 with a path v₁, …, v_k of vertices of degree 5
(*fives*) around it. Configuration 633 of the list of Robertson, Sanders, Seymour and Thomas (RSST) is Fan(8).

| What | Statement | Status |
|---|---|---|
| Lemma 2 | S contains a word in which x₃, x₅, …, x_{k−3}, x_k have one colour a, p, q, t others, and x₂ differs from t and x₀ | hand proof, section 2 |
| Lemmas P, K | partners; swapping everything of one type on one side of a chord | hand proofs, section 3 |
| Lemmas S, A, B, R | reasons why a word extends | hand proofs, section 4; A and B are those of L017 |
| Theorem 1 | five kinds of ends with which a word is not in S, whatever the other end is | hand proof, section 5; every case also run by program, for all k |
| Lemma L | what is left of the words of Lemma 2: 33 fronts | hand proof with a table, section 6; compared by program |
| Theorem T | no word of the 34 rows is in S | proof by cases, the same for all k, sections 7 and 8; **found and checked by program, not followed by a person as a whole** |
| **Theorem V** | **for every even k ≥ 8, Fan(k) does not appear in a minimal counterexample** | from the lines above, section 9 |
| k = 4, 6 | the same | **not proved here:** lists in L012 (24) and L013 (567) |

**What it rests on.** Only on the draft [L016](draft-L016-odd-fans.md), and there on section 1 (what a minimal
counterexample, a word and S are, and (S1)), Lemma 1 (the vertices around a fan) and Lemma 3 (consistency for Kempe
swaps) with (∗), the statement (2.1) of RSST that it quotes. These parts hold for every k ≥ 3. What is used of them is
repeated here. The reducer is proved by one contraction, so **L012 and L013 are not needed**; an earlier version used
them. Lemmas A and B are quoted from L017, with the reason in a line each, so L017 need not be open either. To follow
the cases one needs this text and `results/even_fans/second-proof-cases.txt`.

**The case k = 8.** Configuration 633 is D-reducible: by the table of our own checker (`results/stage1.csv`) the swaps
alone, in as many rounds as needed, exclude every word that does not extend. So for k = 8 a proof needs no reducer.
That is a statement by a program with long rounds of swaps, no short proof. Here the reducer of Lemma 2 is used for all
k at once, also for k = 8, because it leaves only 33 fronts and the rows need not treat the others. The second reader's
program found by swaps alone, without the rows and without the reducer, that nothing is left for k = 3, …, 10.

**How long it is.** The reference counts of this project are the two columns of L012, "List" and "Word by word". Both
count the entries of a list for one configuration. Theorem V is one proof for a whole family and has **no list, so it
has no value in either column**, also not for 633. For orientation only, against L017, each line in one unit:

| | L017 | here | factor |
|---|---|---|---|
| what the reducer leaves | table with 72 cells | table with 33 lines | 2.2 |
| fronts with cases of their own, in each row anew | 113 | 51, and the 5 parts of Theorem 1 | 2.0 |
| lines, each with a swap and its result | 476 | 264, and 10 in Theorem 1 | 1.7 |
| the same, a new front that comes twice from one front of a row counted once | 476 | 232, and 10 | 2.0 |
| partners, or pairs of partners, that these lines name | 578 | 384, and 18 in Theorem 1 | 1.4 |
| file with the cases | 668 lines, 46.9 kB, with the 72 cells | 328 lines, 22.9 kB, without the 33 lines | 2.0; 2.0 |

*What a line is.* In both files a line has one swap with its result, and before it all partners that lead to this swap
and this result. So a line is one thing to compute, but the reader has to see for each partner that the line fits it.
That is why both are counted. The last unit is unkind to this draft: here the first and the last change edge of the
tail have names of their own, T1 and T2, and one partner "in the tail" is often named three times.

So by the number of things to look at it is **shorter by a factor of about 1.4 to 2.0, depending on what is counted,
and not by 3 or 4**, as a first count had it that set rows with several fronts against single fronts, and printed lines
against single swaps. For the version that the first reader had (358 lines, 68 fronts) the factor was about 1.5: 1.3 in
lines, 1.7 in fronts. It named some families two or three times, and it had others that nothing leads to; both are left
out now. L017 has none of either kind (tested once, by a program that is not in the repository), so the comparison is
fair. It is still a table of cases, and no proof by some 30 short lemmas.

**Prior work.** *The statement is not new.* The public repository `github.com/jepatti/four-color` (commit c7883e4 of
2026-12-24, MIT licence) states that the "n−3 fan" is reducible for every hub degree n ≥ 6, and reports this as
checked by the Lean kernel (`Fan3.reducible`). That fan is Fan(k) with n = k + 3, for odd and even k. Its page
`docs/fan-n3.html` names Jeff Patti, with an AI assistant, as its authors. For odd n ≥ 11, that is, even k ≥ 8, the
script of the page draws a merge of the hub with x₀, x₃, x₅, …, x_{k−3}, and of x_{k−1} with p; L017 takes its reducer
from there. *That is not the reducer used here.* The one of Lemma 2 was found by a search over reducers; that it is
new is not claimed. For even k ≥ 8 the page reports one finite check on automata with 521 classes of colourings and at
most 8 rounds of swaps. *What was read,* for L016 and L017 and not again for this draft: that page with its script,
the readme and the list of references of the repository. The Lean proof was not built, so its correctness is not
judged here. What this draft adds to L017 is a proof with fewer cases.

## 1. Words, normal words, families

T is a minimal counterexample in which Fan(k) appears. As in L016, h has the neighbours p, q, t, v₁, …, v_k in cyclic
order, v₀ = t and v_{k+1} = p, and the neighbours of vᵢ in cyclic order are

> h, vᵢ₋₁, xᵢ₋₁, xᵢ, vᵢ₊₁, and these five are different.

The *ring* is the circuit p q t x₀ x₁ … x_k. A *word* is a colouring of the ring with the colours a, b, c, d in which
neighbours on the ring differ. It *extends* if h, v₁, …, v_k can be coloured so that neighbours differ. H is T without
h, v₁, …, v_k, and **S** is the set of words that the 4-colourings of H show on the ring. By (S1) of L016 *no word of
S extends*, since T has no 4-colouring. Words that differ by renaming the colours are not distinguished.

**From here on k ≥ 8 is even,** and y₀ = x_k, y₁ = x_{k−1}, y₂ = x_{k−2}. So the ring is y₂ y₁ y₀ p q t x₀ x₁ x₂,
followed by the *tail* x₃ x₄ … x_{k−3}.

```
      y2 ---- y1 ---- y0 ---- p ---- q ---- t ---- x0 ---- x1 ---- x2          the front
       \                                                          /
        x_{k-3} ---- x_{k-4} ----  ...  ---- x5 ---- x4 ---- x3                the tail
           a          label                   a     label     a                in a normal word
```

The *odd vertices* of the tail are x₃, x₅, …, x_{k−3}. A word is *normal* if they have one colour. It is called the
*tail colour*, and we name it a. The other vertices of the tail, x₄, x₆, …, x_{k−4}, carry the *labels*; there are k/2
− 3 ≥ 1 of them, and none is a. The *front* of a normal word is y₂y₁y₀ pqt x₀x₁x₂, written like `bca bdc acb`. A
*family* is a front in which **p, q and t are not a**, together with a non-empty set of colours from b, c, d, the
*label set*. It consists of the normal words with this front, for all even k ≥ 8, in which exactly these colours occur
as labels. Label sets are written without commas: bd is {b, d}.

Families are taken up to renaming of b, c, d and up to *reflection*. The reflection exchanges p and t and also xᵢ and
x_{k−i}, so that a front is read backwards. This is allowed, because the mirror image of T is a minimal counterexample
too: what is shown for the words of every minimal counterexample holds for the reflected words as well.

## 2. The reducer

What is used of Lemma 1 of L016, for every k ≥ 3: **(a)** no xᵢ is h or a neighbour of h; **(b)** x₀, …, x_k are
different; **(c)** if j ≥ i + 2, xᵢ and xⱼ are not adjacent in T. These are statements about all edges of T, also
those outside the ring.

**Lemma 2.** *Let k ≥ 8 be even. Then S contains a word in which x₃, x₅, …, x_{k−3} and x_k have one colour, say a, in
which p, q and t are not a, and in which x₂ differs from t and from x₀.*

*Proof.* Take T and choose two sets of vertices.

- M consists of h, of v₃, v₅, …, v_{k−3} and v_k, and of x₃, x₅, …, x_{k−3} and x_k.
- N consists of v₁, v₂ and x₂.

By Lemma 1 (a) and (b) these vertices are all different, so M and N have no common vertex. Delete the other fives, v₄,
v₆, …, v_{k−4}, v_{k−2} and v_{k−1}. Of the edges at a five vᵢ of M keep only vᵢh and vᵢxᵢ. Of the edges at v₁ keep
only those to v₂, t and x₀; of the edges at v₂ only those to v₁ and x₂. Contract the edges vᵢh and vᵢxᵢ in M and the
edges v₁v₂ and v₂x₂ in N. They connect M, and they connect N. So M becomes one vertex m and N one vertex n. Deleting
and contracting keep the graph planar.

*It has no loop.* A loop would come from an edge between two vertices of M, or between two vertices of N, that was
neither deleted nor contracted.

- *In M* all edges that are left at the fives are contracted. So it would join two of h, x₃, x₅, …, x_{k−3}, x_k. By
  Lemma 1 (a) h is adjacent to none of the others. By (c) no two of the others are adjacent, because their numbers
  differ by at least 2.
- *In N* it would have an end v₁ or v₂, because T has no loop at x₂. But the only edges left there that are not
  contracted go from v₁ to t and to x₀, and these are not in N: t is a neighbour of h, so t ≠ x₂ by (a), and x₀ ≠ x₂
  by (b).

The new graph has fewer vertices and fewer edges than T and no loop, so it has a 4-colouring. (It may have parallel
edges; they do no harm.) Give every vertex of H the colour it has there, where x₃, x₅, …, x_{k−3}, x_k get the colour
of m, called a, and x₂ gets the colour of n. This is a 4-colouring of H: every edge of H is still there, and its ends
have become different vertices. The edges hp, hq and ht have become edges at m, so p, q and t do not have the colour
a. The edges v₁t and v₁x₀ have become edges at n, so t and x₀ do not have the colour of x₂. ∎

For k = 8, with the two sets marked m and n:

```
      t ---- v1 ---- v2 ---- v3 ---- v4 ---- v5 ---- v6 ---- v7 ---- v8 ---- p        v1 - v2 - x2                      to n
             n       n       m      del      m      del     del      m                 h - v3 - x3, h - v5 - x5, h - v8 - x8   to m
         x0 --- x1 --- x2 --- x3 --- x4 --- x5 --- x6 --- x7 --- x8
                       n      m             m                    m
```

*In the language of L012* this is the merge {x₃, x₅, …, x_{k−3}, x_k} with the added edges q–x_k, t–x₃, t–x₂ and
x₀–x₂. The contraction gives all four, because h can be put into M and because v₁ and v₂ are free: neither is needed
to connect M.

## 3. Swaps on one side of a chord

**Splits and patterns,** as in L016, section 3. A *split* divides the colours into two pairs, the *types*. In this
draft the type with a is called **A** and the other one **N**; "split ab" means A = {a, b}, N = {c, d}. An *arc* is a
longest stretch of consecutive ring vertices with colours of one type. A ring edge between two arcs is a *change
edge*. A *pattern* joins the change edges two by two, without crossings; two joined ones are *partners* and form a
*chord*. A chord separates two arcs if they lie on different sides of it. Two arcs are in one *block* if no chord
separates them; then they have one type.

> **Consistency** (Lemma 3 of L016). Let w be a word of S, and take a split for which both types occur in w. Then
> there is a pattern of w such that exchanging the two colours of a type on any blocks of this type gives a word of S
> again.

**Lemma P.** *Let e and f be partners. Every block lies on one side of the chord ef. On each side there is an even
number of other change edges.*

*Proof.* The chord separates arcs on different sides. Chords do not cross, so every other chord has both its edges on
one side. ∎

So between partners there is an even number of change edges. "By parity" below refers to this.

**Lemma K (one side of a chord).** *Let e and f be partners in the pattern of a word of S, and let X be one of the two
types. Swapping the colours in all arcs of type X on one side of the chord ef gives a word of S again. Swapping on the
other side gives the same word up to renaming. If e₂ and g are another pair of partners, the chords ef and e₂g cut the
ring into three regions: the side of ef away from e₂g, the region between the chords, and the side of e₂g away from
ef. Swapping all arcs of type X in one region gives a word of S too.*

*Proof.* By Lemma P the arcs of type X on one side form a union of blocks, and so do those in a region. Swapping all
arcs of type X on both sides exchanges the two colours of X everywhere, which is a renaming. ∎

So a rule never says "the block of …". It names a partner and a type, and every arc of that type on one side is
swapped. The result is one definite word.

## 4. When a word extends

For a colour s other than those of p, q, t colour the hub with s. The **left set** is the set of colours that v₃ can
get when v₁, v₂, v₃ are coloured properly:

- v₁ avoids s, t, x₀, x₁; v₂ avoids s, x₁, x₂, v₁; v₃ avoids s, x₂, x₃, v₂.

The **right set** is the set of colours that v_{k−2} can get from the other end:

- v_k avoids s, p, y₀, y₁; v_{k−1} avoids s, y₁, y₂, v_k; v_{k−2} avoids s, y₂, x_{k−3}, v_{k−1}.

Between them the fives form the *pairs* (v₄, v₅), …, (v_{k−4}, v_{k−3}), one for each label: the pair (vᵢ, vᵢ₊₁), i
even, sees xᵢ₋₁, the label xᵢ and xᵢ₊₁.

**Lemma S (state).** *Let the pairs from some point on see only a and one label each, and let h have the colour a. If
σ is possible for the five before these pairs, then after them σ is possible or two colours are; if one of their
labels is σ, two colours are possible.*

*Proof.* Both fives of a pair avoid a and its label e. If σ ≠ e, the pair can get the third colour and then σ. If σ =
e, it can get the two colours other than a and e in either order, so two colours are possible after it. Two possible
colours stay two: if neither is e, both stay; if one is e, it leads to both colours other than a and e. ∎

The next two lemmas are Lemmas A and B of L017 (section 4 there), quoted with the same statement. The reason is short.

**Lemma A.** *Let w be normal, a ∉ {p, q, t}, and let the left and the right set for hub a be non-empty. If together
they have at least two colours, or if both are {s} and s is a label, then w extends.*

(By Lemma S. If s is in the left set and s′ ≠ s in the right set, then v_{k−3} can get s or one of two colours, so
also one other than s′ = v_{k−2}. If both sets are {s} and s is a label, two colours are possible at v_{k−3}, and one
is not s.)

**Lemma B.** *Let w be normal, all labels equal to s, s ∉ {p, q, t}, and let some colour of the left set for hub s
differ from some colour of the right set. Then w extends.*

(With hub s the fives between v₃ and v_{k−2} see only a and s, so the colours from v₃ to v_{k−2} may alternate between
the two others. The number of steps, k − 5, is odd, so v₃ and v_{k−2} get different ones, in either order. Here a may
be the colour of p, q or t.)

Some swaps change the colour a in a part of the tail only. Then the new word is not normal, and the next lemma is
used. In L017 it is stated for the hub colour a only; here the hub has any colour η.

**Lemma R.** *Let η ∉ {p, q, t} and β ≠ η be colours and j ≥ 2, 2j + 1 ≤ k − 3. Let x₃ = x₅ = … = x_{2j−1} = β, let
x₄, …, x_{2j−2} (the even numbers; none if j = 2) be η, let ℓ = x_{2j} be neither η nor β, and let x_{2j+1} = … =
x_{k−3} = η, with any labels between them. If the left set for hub η contains ℓ and the right set for hub η contains a
colour other than β, then w extends.*

*Proof.* Hub η, v₃ = ℓ. The fives v₄, …, v_{2j−1} see only η and β, so they may alternate between the two other
colours, and v_{2j−1} = ℓ, an even number of steps after v₃. Then v_{2j} avoids η, β, ℓ and gets the fourth colour,
and v_{2j+1} avoids η, ℓ and this one, so it is β. From there on the pairs see η and one label each. By Lemma S, with
η for a and σ = β, at v_{k−3} the colour β is possible or two colours are. So v_{k−3} can differ from a colour other
than β in the right set. ∎

Lemma R is also used reflected, from the right end.

## 5. Theorem 1: one end decides

Let w be normal with a ∉ {p, q, t}. The *type* of the left end is t x₀ x₁ x₂ after renaming t to b and the first new
colour other than a to c. The left and the right set are those for hub a.

**Theorem 1.** *w is not in S if, up to reflection, the type of its left end and some colour s of its right set are as
in one of the lines of this table:*

<!-- BEGIN PARTS -->
| part | type t x₀x₁x₂ | condition | split | ask the partner of | swap |
|---|---|---|---|---|---|
| 1 | b a c b | s = b, or s is a label | ac | t\|x₀ | x₁\|x₂: A; else N |
| 2 | b c b c | s = c, or s is a label | ab | x₀\|x₁ | x₁\|x₂: A; else N |
| 3 | b c d b | s is a label and s ≠ b | ac | t\|x₀ | x₀\|x₁: A; else N |
| 4 | b c d c | s = c | ac | t\|x₀ | x₀\|x₁: A; else N |
| 5 | b c d c | s = d and d is a label | ad | x₀\|x₁ | x₁\|x₂: A; else N |
<!-- END PARTS -->

For all four types the left set is empty, so Lemma A does not help. The other end enters only through the colour s.

*The short ring.* Suppose w ∈ S and s is in the right set. Take a colouring of H that shows w, give h the colour a and
v_{k−2} = s, v_{k−1}, v_k colours that fit; this is what "s is in the right set" says. Put m = k − 3 and let H′ be the
graph T without v₁, …, v_m. It is coloured now. Its ring is the *short ring* h, t, x₀, x₁, …, x_m, v_{m+1}, and the
colours on it are a *short word*; its last letter is s. A short word *extends* if v₁, …, v_m can be coloured; then T
would be 4-coloured. So no short word shown by a 4-colouring of H′ extends.

*Lemma 3 of L016 holds for the short ring.* What its proof uses of a fan is this: the set taken out is connected; the
ring is a circuit of T; every ring vertex has a neighbour in the set; and the union of its vertices with all edges and
regions at them is one side of the ring. Here v₁, …, v_m is a path. The short ring is a circuit: its vertices are
different by Lemma 1, h and t are adjacent, t and x₀, xᵢ₋₁ and xᵢ, x_m and v_{m+1}, and v_{m+1} and h. All of v₁, …,
v_m are adjacent to h, v₁ is to t, vᵢ to xᵢ₋₁ and xᵢ, v_m to v_{m+1}. And the triangles at v₁, …, v_m have as sides
that do not meet these fives just the edges of the short ring, by the lists of neighbours in cyclic order; so the
union is open and connected, does not meet the short ring and has its boundary on it. The rest of the proof speaks
only of the ring, of H′ and of colours. So Lemma K holds for short words too. *This use of Lemma 3 on a smaller disc
is an argument by hand; L016 states the lemma for the ring of the fan only.*

So it is enough to show that the short word u = a t x₀ x₁ x₂ a ℓ₁ a ℓ₂ … a s cannot come from H′, where ℓ₁, ℓ₂, … are
the labels. The pairs after v₃ now end at v_m, which is next to s. So by Lemma S:

> **u extends if v₃ can get a colour σ with σ ≠ s, or a colour that is a label.**

This is used in every part. The change edges of u outside the tail are among h|t, t|x₀, x₀|x₁, x₁|x₂, x₂|x₃, x_m|s and
s|h. In no part is s|h a partner: it is a change edge only if s is of type N. Then just one change edge lies between
it and the edge asked about, h|t in parts 1 and 3 and t|x₀ in part 2. In parts 4 and 5 s is of type A.

*Part 1* (u = a b a c b a … s; split ac, so A = {a, c}, N = {b, d}). Ask for the partner f of t|x₀. If f = x₁|x₂, the
chord cuts off the arc {x₀, x₁}. Swap it: x₀x₁ = c a. Then v₁ = d, v₂ = c, v₃ = d, so σ = d. If s = b, then d ≠ s. If
s is a label, then s ≠ d, or d = s is a label.

Otherwise f is h|t, an edge of the tail or x_m|s; x₂|x₃ is excluded by parity. Swap the N-arcs on the side of t. This
turns t into d, perhaps s and some labels b ↔ d, and nothing else. Now v₁ = b, v₂ = d, v₃ = c, so σ = c. If s was b,
it is now b or d, not c. If s was a label c, it is still c and c is still a label. If s was a label d, it is now d or
b, not c.

*Part 2* (u = a b c b c a … s; split ab, so A = {a, b}, N = {c, d}). Ask for the partner f of x₀|x₁. If f = x₁|x₂,
swap the arc {x₁}: x₁ = a. Then v₁ = d, v₂ = b, v₃ = d, so σ = d. If s is c or b, then d ≠ s; if s = d, it is a label.

Otherwise f is t|x₀, an edge of the tail or x_m|s; x₂|x₃ is excluded by parity. Swap the N-arcs on the side of x₀,
that is, the side without x₁. (For f = t|x₀ this side is {x₀}. Otherwise it also contains t, h and perhaps s and some
labels.) Then x₀ becomes d, perhaps s and some labels c ↔ d, and t, x₁, x₂ stay. Now v₁ = c, v₂ = d, v₃ = b, so σ = b.
If s was c or d, it is now c or d, not b. If s was a label b, it is still b and b is still a label.

*Part 3* (u = a b c d b a … s, s a label, s ≠ b; split ac). Ask for the partner f of t|x₀.

- f = x₀|x₁: swap the arc {x₀}: x₀ = a. The left end is now b a d b, the type of part 1 after renaming c ↔ d, and s is
  still a label. So part 1 settles the new word.
- f = h|t: swap {t}: t = d. Then v₁ = b, v₂ = c, v₃ = d, so σ = d. If s = c, then d ≠ s; if s = d, it is a label.
- f in the tail or f = x_m|s: swap the N-arcs on the side of t. Then t = d and s and some labels b ↔ d; again σ = d.
  If s = c, it stays c, not d. If s = d, it lies on the side of t, between f and h, and becomes b, not d.

(x₂|x₃ is excluded by parity: between it and t|x₀ lies only x₀|x₁.)

*Part 4* (u = a b c d c a … c; split ac). Ask for the partner f of t|x₀.

- f = x₀|x₁: swap {x₀}: x₀ = a. Then v₁ = c, v₂ = b, v₃ = d, so σ = d, not c.
- f = h|t: swap {t}: the left end becomes d c d c, which is part 2 after renaming b ↔ d, with s = c.
- f in the tail: swap the N-arcs on the side of x₁: x₁ = b and some labels b ↔ d. The left end is b c b c with s = c:
  part 2.

(x_m|s is no change edge, since x_m = a and s = c are of type A, and x₁|x₂ is excluded by parity.)

*Part 5* (u = a b c d c a … d, d a label; split ad, so A = {a, d}, N = {b, c}). Ask for the partner f of x₀|x₁.

- f = x₁|x₂: swap {x₁}: x₁ = a. Then v₁ = d, v₂ = b, v₃ = d, so σ = d, and d is a label.
- f = h|t: swap the arc {t, x₀}: t x₀ = c b. The left end c b d c is b c d b after renaming b ↔ c, and s = d is a
  label other than b: part 3.
- f in the tail: swap the N-arcs on the side of x₁ and x₂: x₂ = b and some labels b ↔ c. The left end is b c d b, and
  s = d is still a label: part 3.

(t|x₀ and x_m|s are no change edges, and x₂|x₃ is excluded by parity.) ∎

The table once more, in the form that the programs read:

<!-- BEGIN ONEEND -->
```
PART 1 | bacb | s=b or s a label | split ac | ask t|x0 | x1|x2 -> A ; else N
PART 2 | bcbc | s=c or s a label | split ab | ask x0|x1 | x1|x2 -> A ; else N
PART 3 | bcdb | s a label, s!=b | split ac | ask t|x0 | x0|x1 -> A ; else N | uses 1
PART 4 | bcdc | s=c | split ac | ask t|x0 | x0|x1 -> A ; else N | uses 2
PART 5 | bcdc | s=d, d a label | split ad | ask x0|x1 | x1|x2 -> A ; else N | uses 3
```
<!-- END ONEEND -->

## 6. Lemma L: what the reducer leaves

**Lemma L.** *Let k ≥ 8 be even and let Fan(k) appear in a minimal counterexample. Then S contains a word of a family
that the table below names, with a row.*

*Proof.* Take the word of Lemma 2. It is normal, y₀ = a, and p, q, t are not a. Name the colours so that t = b and x₂
= c; this is possible, because x₂ differs from t and from its neighbour x₃ = a. Then x₀ is neither b nor c, so it is a
or d, and x₁ is neither c nor x₀.

*The left set,* for hub a, by the four possible x₀x₁:

| x₀x₁ | v₁ | v₂ | left set |
|---|---|---|---|
| a b | c or d | d, so v₁ = c | {b} |
| a d | c | b | {d} |
| d a | c | b or d | {b, d} |
| d b | c | d | {b} |

*The right set,* for hub a: y₁ and y₂ are different, and neither is a, because y₀ = x_{k−3} = a. Let z be the fourth
colour. v_{k−1} avoids a, y₁ and y₂, so it can only be z.

- If y₂ = p, then v_k avoids a, p and y₁, so it is z as well. That is impossible, and the right set is ∅.
- If y₂ ≠ p, then v_k can be y₂, which is none of a, p and y₁. And v_{k−2} avoids a, y₂ and z, so it is y₁: the right
  set is {y₁}.

*Case y₂ = p.* The right end p y₀ y₁ y₂ = p a y₁ p has the type b a c b of part 1. So by Theorem 1, reflected, the
word is not in S if some colour of the left set is p or a label. It is in S. So the left set contains neither p nor a
label. If it is {b}, then p is c or d and the labels are from c, d; if it is {d}, then p is b or c and the labels are
from b, c; if it is {b, d}, then p = c and all labels are c.

*Case y₂ ≠ p.* The word does not extend. So by Lemma A the left set is {y₁}, and y₁ is no label. If the left set is
{b}, then y₁ = b and the labels are from c, d; if it is {d}, then y₁ = d and the labels are from b, c. For {b, d}
nothing is left.

In all cases q is a colour other than a, b and p. Written out, 33 fronts are left:

<!-- BEGIN LEFT -->
```
cba bcb abc : c,d,cd | #1 bca cbc acb b>c c>b
dba bcb abc : c,d,cd | #2 bca cdc acd b>c c>d d>b for c,cd ; B[b|bc] for d
cba bdb abc : c,d,cd | B[bd|bd] for c ; #7 bca cdc acb b>c c>b for d,cd
dba bdb abc : c,d,cd | B[bd|b] for c ; #2 bca cdc acd b>c c>b reflected for d,cd
cba cdb abc : c,d,cd | #11 bca bdc acb b>c c>b
dba cdb abc : c,d,cd | #2 bca cdb acd b>c c>b reflected
cda cdb abc : c,d,cd | #18 bca bcd adb b>d c>b d>c for c ; #15 bca bcd adb b>d c>b d>c for d,cd
cba dcb abc : c,d,cd | #1 bca cbd acb b>c c>b reflected
dba dcb abc : c,d,cd | #11 bca bdc acd b>c c>d d>b
dca dcb abc : c,d,cd | #15 bca bcd adc b>d d>b for c,cd ; #18 bca bcd adc b>d d>b for d
bca bcb adc : b,c,bc | #30 bca dbd abd b>d c>b d>c reflected
bda bcb adc : b,c,bc | #32 bca bdb acd c>d d>c
cda bcb adc : b,c,bc | #34 bca dbd acb b>d c>b d>c
bca bdb adc : b,c,bc | #30 bca dcd abd b>d c>b d>c reflected
bda bdb adc : b,c,bc | #32 bca bcb acd c>d d>c
cda bdb adc : b,c,bc | #34 bca dcd acb b>d c>b d>c
cba cdb adc : b,c,bc | #31 bca bdc adb b>c c>b
bda cdb adc : b,c,bc | #34 bca dcb acd c>d d>c for b,bc ; #34 bca dcb acd b>d c>b d>c reflected for c
cda cdb adc : b,c,bc | #33 bca bcd acb b>d c>b d>c
bda dcb adc : b,c,bc | #2 bca cdb acd c>d d>c
cda dcb adc : b,c,bc | #1 bca cbd acb b>d c>b d>c
cba cdb dac : c | #9 bca bdc dab b>c c>b
cda cdb dac : c | #8 bac dcb acb b>d c>b d>c reflected
cba bcb dbc : c,d,cd | #12 bcd cbc acb b>c c>b reflected
dba bcb dbc : c,d,cd | #3 bca cdc bcd b>c c>d d>b for c,cd ; B[b|bc] for d
cba bdb dbc : c,d,cd | B[b|bd] for c ; #12 bcd cdc acb b>c c>b reflected for d,cd
dba bdb dbc : c,d,cd | #3 bca cbc bcd b>c c>d d>b
cba cdb dbc : c,d,cd | #22 bca bdc dcb b>c c>b
dba cdb dbc : c,d,cd | #23 bca dbc bcd b>c c>d d>b
cda cdb dbc : c,d,cd | #21 bcd cdb adb b>c c>b reflected
cba dcb dbc : c,d,cd | #23 bca dbc dcb b>c c>b
dba dcb dbc : c,d,cd | #19 bca bdc bcd b>c c>d d>b
dca dcb dbc : c,d,cd | #17 bcd cbd abd b>c c>b reflected
```
<!-- END LEFT -->

A line has the front y₂y₁y₀ pqt x₀x₁x₂, the label sets that are left, and what becomes of them. `#7 bca cdc acb b>c
c>b` means: this is a family of row 7 in section 8, with that front, after b is renamed to c and c to b; `reflected`
means that the front is read backwards as well. `B[l|r]` means that the word extends by Lemma B, with the left set l
and the right set r; then it is not in S. So the word is in a family with a row. ∎

These are 95 families; 5 of them extend by Lemma B, and 90 have a row. For example the front `dba bcb abc`, with label
c: d for b, b for c and c for d make it `bca cdc acd`, and the label d. This is a family of row 2.

(By program: of the 672 pairs of a front and a label set that Lemma 2 allows with t = b and x₂ = c just these 95
families are not settled by part 1 of Theorem 1 or by Lemma A.)

## 7. How the rows and the cases are read

**Theorem T.** *For even k ≥ 8 no word of a family listed in section 8 is in S.*

**The rows.** The first line of a row has a front pattern (`*` is any colour, `.` any colour but a), a condition on
the label sets and a split. It is only a heading; the families are written out after `FOR`, a front and its label
sets. Each `FOR` line, a *piece* of the row, names a change edge e. The lines below it say, for the partner f of e,
what to swap:

- `f₁ f₂ … : A` (or `N`): swap all arcs of type A (or N) on one side of the chord ef (Lemma K).
- `f₁ … : ask e₂ : g₁ … -> X region ; …`: ask also for the partner g of e₂, and swap the arcs of type X in the region
  named. In the regions of Lemma K, `beyond-e2` is the side of e₂g away from ef, and `between` the region between the
  chords. To see which vertices these are, go around the ring and mark the four edges e, f, e₂, g: e₂ and g lie on one
  side of ef. The third region, the side of ef away from e₂g, is never swapped.

Edges are named by their ends: p|q, q|t, t|x0, x0|x1, x1|x2, x2|x3, xe|y2 (that is x_{k−3}|x_{k−2}), y2|y1, y1|y0,
y0|p. In the tail, between x₃ and x_{k−3}, T1 is the first change edge, T2 the last one, and *tail* any other. An edge
that a line names may be no change edge for some front of the piece, or no possible partner by parity; then it is
passed over. Every partner that can occur is named in exactly one line.

**The proof** goes along the rows. Every swap gives a word that extends, or to which Theorem 1 applies, or that lies in
a family of an **earlier** row. So no word of the row is in S, by consistency and Lemma K. The rows have 129 families
and 46 first questions. There are 51 pairs of a row and a front in it, with 48 different fronts, because `bca bcd adb`
and `bca bcd adc` stand in rows 15 and 18 and `bca cbd bdb` in rows 20 and 24, each time with other label sets. No
family stands in two rows, and all are needed.

**The list of cases belongs to the proof.** `results/even_fans/second-proof-cases.txt` writes out every swap, in 64
pieces, one for each front of a `FOR` line. The head of a piece gives row, front, label sets, split and the edge asked
about. Then each of the 264 lines has

    partners, swap -> new front, labels : reason

- *Partners:* those that lead to this new front. `f+g` means f for the first question and g for the second.
- *Swap:* the type and the arcs that are swapped. `N with p` means all arcs of type N on the side of the chord ef on
  which p lies, `N without p` those on the other side. The side is chosen where the new front is simplest, so it can
  change from line to line; the other side gives the same up to renaming. After a second question it is `between` or
  `beyond-e2`, as in the row.
- *New front:* y₂y₁y₀ pqt x₀x₁x₂ after the swap. `tail c` after it means that all odd vertices of the tail now have the
  colour c, and `tail *` that they no longer have one colour.
- *Labels:* the label sets that the new word can have, for all label sets of the piece and all partners of the line
  together. With `tail *` they are left out: Lemma R asks only for the shape of the tail, and which shape it is follows
  from the partner and the swap.
- *Reason.* If it depends on the label set after the swap, each reason is followed by `for` and these sets. Every
  reason holds for all words of the line, or for all with these sets.

| reason | meaning |
|---|---|
| `A[l\|r]` | extends by Lemma A; l is the left and r the right set, the hub has the tail colour |
| `B[l\|r]` | extends by Lemma B; l and r are the left and right set, the hub has the colour of all labels |
| `R[l\|r] right end, hub = a, beta = b, l = d` | extends by Lemma R read from the right end, with η = a, β = b, ℓ = d; l and r are the left and right set for this hub |
| `Th1.2 left end, s = c` | Theorem 1, part 2, applied to the left end, with s = c in the set of the other end (colours before the renaming to b, c, d) |
| `#3 bca cbc bcd b>d d>b reflected` | in row 3, in the family with this front: reflect the new word and rename b to d and d to b (`same colours`: no renaming) |

(In `results/even_fans/cases.txt`, which belongs to L017, the two sets stand in the other order, the right one first.)

*Two examples.* Row 1, front `bca cbd acb`, labels d or b and d, split ab, asks for the partner of y2|y1.

    p|q, N without p -> bca cbc adb, labels c,bc : A[d|c]
    T2, A without p -> aca cbd acb tail * : R[c|cd] right end, hub = a, beta = b, l = d

*First line.* The partner is p|q and the rule says N, so c and d are exchanged on one side of the chord. On the side
without p, that is, of q, t, x₀, … these are t = d, x₁ = c and the labels d; so t = c, x₁ = d, and the label sets d and
bd become c and bc. Hub a: from the left t x₀ x₁ x₂ = c a d b, so v₁ = b, v₂ = c, v₃ = d; from the right p y₀ y₁ y₂ = c
a c b, so v_{k−1} = d, v_k = b and v_{k−2} = c. The sets {d} and {c} together have two colours: Lemma A.

*Second line.* The partner is the last change edge of the tail, which comes after the last label d, and the rule says
A. On the side away from p lie the last vertices of the tail and y₂. There a and b are exchanged: y₂ = a, the odd
vertices after the last d are b, and the labels between them a. Read from the right end this is Lemma R with η = a, β
= b, ℓ = d: from the right p y₀ y₁ y₂ x_{k−3} = c a c a b, so v_{k−2} can be c or d, and d = ℓ; from the left {c}, a
colour other than b.

**Why this is a proof for every k.** The list names no k. A reader who follows a line follows it for every tail: the
partner is given by its name, and which vertices are swapped depends only on the side on which they lie. What has to
be sure is that the list misses nothing: no partner, no new front and no new label set. For this read a word vertex by
vertex: p q t x₀ x₁ x₂, then the tail a ℓ₁ a ℓ₂ … a, then y₂ y₁ y₀. Fix the front, the label set, the named partners
and the swap. What has been read matters for the rest only through these data:

1. in which region (Lemma K) the last vertex lies, and which of the named edges have been passed;
2. for every region whether the number of other change edges in it is even so far. At the end all are even exactly if
   there is a pattern in which e and f (and e₂ and g) are partners: even numbers are necessary by Lemma P, and if they
   are even, the other change edges of each region can be joined in it two by two without crossings, each to the next;
3. whether no, some or the last change edge of the tail has been passed (for the names T1, tail, T2);
4. which colours have occurred as labels, before and after the swap, and whether the new odd vertices have one colour,
   or the shape of Lemma R, or neither;
5. for every colour of the hub, which colours the last five can have.

There are finitely many such states, whatever the length of the tail. `src/check_even_fans_second.py` lists all that
can be reached, for tails with any number of labels: 778 end states for Theorem 1 and 2091 end states for the rows. At
every end the new word falls under a reason of the list. Lemmas A, B and R apply exactly when item 5 says that the new
word extends; the edges asked about are change edges; every partner that can occur is named; and no line is
superfluous. *This part, that the list is complete, is done by program and not by hand.* The program can have errors.
What speaks for it is the separate check of the rows by explicit words up to k = 18, and of the list of cases up to k =
14, with other code, the programs of the two readers (that of the second for all even k, by the argument that follows),
and the false changes that are refused (section 11).

Two things in this need care. While one reads, one does not know whether a change edge of the tail is the last one. So
one follows both cases, "this is T2" and "another one comes", and gives up the first if another one does come. And item
4 needs the new colour of the last odd vertex: it is known from item 1 and the swap, because all odd vertices had the
colour a.

*The same without states, by hand* (the argument is due to the second reader). A label of type A gives no change edge.
A label of type N gives two, one on each side of it. So how many labels lie somewhere never matters for parity: only on
which side of its label a chord ends in the tail. What a swap does to the front depends on the front, on the named
edges, and on these sides. Whether the tail stays normal, or has the shape of Lemma R, and which label sets result,
depends besides only on the *sets* of labels before, between and after the ends of the chords. For T1 all labels before
it are of type A, and for T2 all labels after it. So there are finitely many cases, the same for every k. To go through
them all is still left to a program.

## 8. The rows

<!-- BEGIN ROWS -->
```
ROW 1 | bca cb* acb | all | ab
  FOR bca cbc acb:d,bd | bca cbd acb:bd,d ; ask y2|y1
    T2 : A
    p|q t|x0 x1|x2 tail y1|y0 : N
  FOR bca cbc acb:b | bca cbd acb:b ; ask y2|y1
    x1|x2 : A
    p|q t|x0 y1|y0 : N
ROW 2 | bca cd* acd | all | ab
  FOR bca cdb acd:bd,d | bca cdc acd:bd,d ; ask T2
    y2|y1 y0|p : A
    x0|x1 tail T1 : N
  FOR bca cdb acd:b ; ask x0|x1
    q|t y1|y0 : A
    x2|x3 : N
ROW 3 | bca c*c bcd | all | ab
  FOR bca cbc bcd:bd,d | bca cdc bcd:bd,d ; ask T2
    y2|y1 y0|p : A
    q|t tail T1 : N
    x0|x1 : ask t|x0 : y2|y1 y0|p -> A between ; q|t -> N between
  FOR bca cbc bcd:b ; ask y2|y1
    t|x0 x2|x3 : A
    p|q y1|y0 : N
ROW 4 | bcb dcd cdb | no d | ab
  FOR bcb dcd cdb:bc,c ; ask y0|p
    T2 y1|y0 : A
    x1|x2 tail : N
ROW 5 | bcb dcd bdc | no d | ab
  FOR bcb dcd bdc:bc,c ; ask T2
    x0|x1 y0|p : A
    tail T1 y2|y1 : ask y1|y0 : x0|x1 y0|p -> A beyond-e2 ; tail T1 y2|y1 -> N between
ROW 6 | bca c** *a* | all | ab
  FOR bca cbd bad:bd | bca cdb dab:d,bd ; ask y2|y1
    T2 : A
    p|q q|t t|x0 x0|x1 x2|x3 tail y1|y0 : N
  FOR bca cbd bad:b ; ask x2|x3
    y2|y1 y0|p : A
    q|t x1|x2 : N
ROW 7 | bca cdc a** | all | ab
  FOR bca cdc acb:d,bd ; ask T2
    y2|y1 y0|p : A
    x0|x1 tail T1 : N
ROW 8 | bac d** ac* | has b or c | ac
  FOR bac dcb acb:b ; ask t|x0
    x1|x2 : A
    q|t tail T1 xe|y2 y0|p : N
ROW 9 | bca bdc da* | all | ac
  FOR bca bdc dab:b ; ask y2|y1
    y0|p : A
    t|x0 x1|x2 tail T1 xe|y2 : N
ROW 10 | bac dbc *c* | has b or c | ac
  FOR bac dbc bcb:b ; ask x0|x1
    x1|x2 : A
    t|x0 tail T1 xe|y2 y0|p : N
ROW 11 | bca bdc ac* | all | ac
  FOR bca bdc acb:b,bd,d | bca bdc acd:d,bd,b ; ask y2|y1
    y0|p : A
    x1|x2 tail T1 xe|y2 : N
ROW 12 | bcd c*c a** | all | ab
  FOR bcd cbc acb:bd,d | bcd cdc acb:d,bd ; ask T1
    x1|x2 : A
    p|q t|x0 tail T2 : N
  FOR bcd cbc acb:b ; ask y2|y1
    x1|x2 : A
    p|q t|x0 : N
ROW 13 | bcd cdb c** | all | ad
  FOR bcd cdb cdb:bd,b,d ; ask x1|x2
    x0|x1 : A
    p|q x2|x3 tail T2 : N
    y1|y0 : ask p|q : q|t -> A between ; y0|p -> N between
ROW 14 | bcd c** cb* | all | ab
  FOR bcd cbd cbd:d,bd,b ; ask x0|x1
    x1|x2 : A
    q|t tail T1 y2|y1 : N
ROW 15 | bca **d a** | has c | ac
  FOR bca bcd adb:bc,c | bca bcd adc:c,bc ; ask y0|p
    y2|y1 : A
    p|q t|x0 x1|x2 x2|x3 tail T2 : N
ROW 16 | bca cbc bcb | all | ac
  FOR bca cbc bcb:d,b,bd ; ask x0|x1
    x1|x2 : A
    p|q t|x0 tail T1 xe|y2 : N
ROW 17 | bcd c** ab* | all | ac
  FOR bcd cbd abd:b,d,bd ; ask x0|x1
    t|x0 : A
    x2|x3 tail T2 y2|y1 y0|p : N
ROW 18 | bca bcd ad* | all | ab
  FOR bca bcd adb:b | bca bcd adc:b ; ask y2|y1
    t|x0 x1|x2 x2|x3 : A
    y1|y0 : N
ROW 19 | bca bdc b*d | all | ab
  FOR bca bdc bcd:bd,d ; ask T2
    y2|y1 : A
    p|q tail T1 : N
    x0|x1 : ask p|q : y1|y0 -> A between ; t|x0 -> N between
  FOR bca bdc bcd:b ; ask y2|y1
    t|x0 x2|x3 : A
    y1|y0 : N
ROW 20 | bca cbd b.b | no d | ab
  FOR bca cbd bdb:b ; ask y0|p
    t|x0 x1|x2 : A
    p|q y1|y0 : ask y2|y1 : t|x0 x1|x2 -> A beyond-e2 ; p|q y1|y0 -> N between
ROW 21 | bcd c** ad* | all | ac
  FOR bcd cdb adb:b,d,bd ; ask t|x0
    x0|x1 : A
    p|q tail T1 xe|y2 y1|y0 : N
ROW 22 | bca bdc dcb | no c | ab
  FOR bca bdc dcb:d,bd ; ask T2
    y2|y1 : A
    p|q tail T1 : N
  FOR bca bdc dcb:b ; ask y2|y1
    x1|x2 : A
    y1|y0 : N
ROW 23 | bca *bc .c* | all | ac
  FOR bca dbc bcb:b,d,bd | bca dbc dcd:bd,b,d ; ask y2|y1
    y0|p : A
    x1|x2 : N
    t|x0 tail T1 xe|y2 : ask x1|x2 : x0|x1 -> A beyond-e2 ; q|t x2|x3 tail T2 -> N between
  FOR bca dbc bcd:d,b,bd | bca dbc dcb:d,bd,b ; ask y0|p
    y2|y1 : A
    q|t x2|x3 tail T2 : N
    x0|x1 : ask x1|x2 : y2|y1 -> A between ; x2|x3 tail T2 -> N between
ROW 24 | bca *bd *d* | all | ab
  FOR bca cbd bdb:bd,d | bca dbd bdb:d,bd ; ask T1
    t|x0 x1|x2 : A
    p|q tail T2 y1|y0 : N
  FOR bca dbd bdb:b ; ask y2|y1
    t|x0 x1|x2 : A
    p|q y1|y0 : N
ROW 25 | bcb cdb a*c | all | ab
  FOR bcb cdb adc:c,bc ; ask T2
    y2|y1 y0|p : A
    x0|x1 tail T1 : N
  FOR bcb cdb adc:b ; ask x0|x1
    q|t y1|y0 : A
    x2|x3 : N
ROW 26 | bcb dbc adb | all | ab
  FOR bcb dbc adb:c,bc,b ; ask y1|y0
    y0|p : A
    q|t x0|x1 tail T1 y2|y1 : N
ROW 27 | bcb dcb a*c | all | ab
  FOR bcb dcb adc:c,b,bc ; ask y1|y0
    y0|p : A
    x0|x1 tail T1 y2|y1 : N
ROW 28 | bca d** cb* | all | ab
  FOR bca dbd cbd:bd,b,d | bca dcd cbd:b,bd,d ; ask x1|x2
    x0|x1 : A
    p|q x2|x3 tail T2 : N
    y1|y0 : ask x0|x1 : q|t -> N beyond-e2 ; y0|p -> A between
ROW 29 | bca d** cd* | all | ad
  FOR bca dcb cdb:d,bd,b ; ask x1|x2
    x0|x1 : A
    x2|x3 tail T2 y1|y0 : N
ROW 30 | bca d** ab* | all | ac
  FOR bca dbd abd:b,d,bd | bca dcd abd:bd,b,d ; ask x0|x1
    t|x0 : A
    p|q x2|x3 tail T2 y2|y1 : N
ROW 31 | bca bdc adb | all | ad
  FOR bca bdc adb:b,bc,c ; ask y1|y0
    y0|p : A
    q|t x1|x2 tail T1 xe|y2 : N
ROW 32 | bca b*b acd | no c | ab
  FOR bca bcb acd:d,bd | bca bdb acd:bd,d ; ask T2
    y2|y1 : A
    p|q x0|x1 tail T1 : N
  FOR bca bcb acd:b | bca bdb acd:b ; ask y2|y1
    x2|x3 : A
    q|t y1|y0 : N
ROW 33 | bca bcd acb | all | ab
  FOR bca bcd acb:bd,d ; ask y2|y1
    T2 : A
    t|x0 x1|x2 tail y1|y0 : N
  FOR bca bcd acb:b ; ask x1|x2
    y2|y1 : A
    p|q x0|x1 : N
ROW 34 | bca d** ac* | all | ac
  FOR bca dbd acb:d,b,bd | bca dcb acd:b,bd | bca dcd acb:b,bd,d ; ask y0|p
    p|q x2|x3 tail T2 : N
    t|x0 y2|y1 : ask x1|x2 : t|x0 y2|y1 -> A between ; p|q x2|x3 tail T2 -> N between
```
<!-- END ROWS -->

*What each line leads to, for all even k ≥ 8.* A, B, R: extends by this lemma; Th1: Theorem 1; #n: a family of row n.
The details are in the list of cases.

<!-- BEGIN RESULTS -->
| row | partners (/ second partners) | results |
|---|---|---|
| 1 | T2 | R |
| 1 | p\|q t\|x0 x1\|x2 tail y1\|y0 | A |
| 1 | x1\|x2 | B |
| 1 | p\|q t\|x0 y1\|y0 | A |
| 2 | y2\|y1 y0\|p | R |
| 2 | x0\|x1 tail T1 | A, Th1 |
| 2 | q\|t y1\|y0 | B |
| 2 | x2\|x3 | A |
| 3 | y2\|y1 y0\|p | R |
| 3 | q\|t tail T1 | A |
| 3 | x0\|x1 / y2\|y1 y0\|p | R |
| 3 | x0\|x1 / q\|t | A |
| 3 | t\|x0 x2\|x3 | B |
| 3 | p\|q y1\|y0 | A |
| 4 | T2 y1\|y0 | A, R |
| 4 | x1\|x2 tail | Th1 |
| 5 | x0\|x1 y0\|p | R |
| 5 | tail T1 y2\|y1 / x0\|x1 y0\|p | A |
| 5 | tail T1 y2\|y1 / tail T1 y2\|y1 | Th1 |
| 6 | T2 | R |
| 6 | p\|q q\|t t\|x0 x0\|x1 x2\|x3 tail y1\|y0 | A |
| 6 | y2\|y1 y0\|p | B |
| 6 | q\|t x1\|x2 | A |
| 7 | y2\|y1 y0\|p | R |
| 7 | x0\|x1 tail T1 | A |
| 8 | x1\|x2 | A |
| 8 | q\|t tail T1 xe\|y2 y0\|p | A |
| 9 | y0\|p | A |
| 9 | t\|x0 x1\|x2 tail T1 xe\|y2 | A |
| 10 | x1\|x2 | A |
| 10 | t\|x0 tail T1 xe\|y2 y0\|p | A |
| 11 | y0\|p | A |
| 11 | x1\|x2 tail T1 xe\|y2 | #1, #2 |
| 12 | x1\|x2 | R |
| 12 | p\|q t\|x0 tail T2 | A |
| 12 | x1\|x2 | B |
| 12 | p\|q t\|x0 | A |
| 13 | x0\|x1 | A |
| 13 | p\|q x2\|x3 tail T2 | B, Th1, #4 |
| 13 | y1\|y0 / q\|t | A |
| 13 | y1\|y0 / y0\|p | B, #4 |
| 14 | x1\|x2 | A |
| 14 | q\|t tail T1 y2\|y1 | B, Th1, #5 |
| 15 | y2\|y1 | #6 |
| 15 | p\|q t\|x0 x1\|x2 x2\|x3 tail T2 | A, Th1 |
| 16 | x1\|x2 | A |
| 16 | p\|q t\|x0 tail T1 xe\|y2 | B, #3, #12 |
| 17 | t\|x0 | #14 |
| 17 | x2\|x3 tail T2 y2\|y1 y0\|p | A, Th1 |
| 18 | t\|x0 x1\|x2 x2\|x3 | B |
| 18 | y1\|y0 | #11 |
| 19 | y2\|y1 | R |
| 19 | p\|q tail T1 | Th1, #17 |
| 19 | x0\|x1 / y1\|y0 | R |
| 19 | x0\|x1 / t\|x0 | #17 |
| 19 | t\|x0 x2\|x3 | B |
| 19 | y1\|y0 | #17 |
| 20 | t\|x0 x1\|x2 | B |
| 20 | p\|q y1\|y0 / t\|x0 x1\|x2 | B |
| 20 | p\|q y1\|y0 / p\|q y1\|y0 | #16 |
| 21 | x0\|x1 | #13 |
| 21 | p\|q tail T1 xe\|y2 y1\|y0 | A, Th1, #20 |
| 22 | y2\|y1 | R |
| 22 | p\|q tail T1 | Th1, #21 |
| 22 | x1\|x2 | B |
| 22 | y1\|y0 | #21 |
| 23 | y0\|p | Th1, #10 |
| 23 | x1\|x2 | #19, #22 |
| 23 | t\|x0 tail T1 xe\|y2 / x0\|x1 | A |
| 23 | t\|x0 tail T1 xe\|y2 / q\|t x2\|x3 tail T2 | #19, #22 |
| 23 | y2\|y1 | A |
| 23 | q\|t x2\|x3 tail T2 | #19, #22 |
| 23 | x0\|x1 / y2\|y1 | A |
| 23 | x0\|x1 / x2\|x3 tail T2 | #19, #22 |
| 24 | t\|x0 x1\|x2 | R |
| 24 | p\|q tail T2 y1\|y0 | Th1, #16, #23 |
| 24 | t\|x0 x1\|x2 | B |
| 24 | p\|q y1\|y0 | #16, #23 |
| 25 | y2\|y1 y0\|p | R |
| 25 | x0\|x1 tail T1 | Th1, #23 |
| 25 | q\|t y1\|y0 | B |
| 25 | x2\|x3 | #23 |
| 26 | y0\|p | A |
| 26 | q\|t x0\|x1 tail T1 y2\|y1 | Th1, #20, #23, #24 |
| 27 | y0\|p | A |
| 27 | x0\|x1 tail T1 y2\|y1 | Th1, #23, #25 |
| 28 | x0\|x1 | A |
| 28 | p\|q x2\|x3 tail T2 | B, Th1, #27 |
| 28 | y1\|y0 / q\|t | #27 |
| 28 | y1\|y0 / y0\|p | Th1 |
| 29 | x0\|x1 | A |
| 29 | x2\|x3 tail T2 y1\|y0 | Th1, #26 |
| 30 | t\|x0 | #28 |
| 30 | p\|q x2\|x3 tail T2 y2\|y1 | A, Th1 |
| 31 | y0\|p | #29 |
| 31 | q\|t x1\|x2 tail T1 xe\|y2 | A, Th1, #18 |
| 32 | y2\|y1 | R |
| 32 | p\|q x0\|x1 tail T1 | B, Th1, #30 |
| 32 | x2\|x3 | B |
| 32 | q\|t y1\|y0 | #30 |
| 33 | T2 | R |
| 33 | t\|x0 x1\|x2 tail y1\|y0 | Th1, #15, #31 |
| 33 | y2\|y1 | B |
| 33 | p\|q x0\|x1 | #18, #31 |
| 34 | p\|q x2\|x3 tail T2 | #32, #33 |
| 34 | t\|x0 y2\|y1 / t\|x0 y2\|y1 | A |
| 34 | t\|x0 y2\|y1 / p\|q x2\|x3 tail T2 | #32, #33 |
<!-- END RESULTS -->

## 9. The result, and which proof to read

**Theorem V.** *For every even k ≥ 8, Fan(k) does not appear in a minimal counterexample.*

*Proof.* If it did, S would contain a word of a family with a row, by Lemma L. By Theorem T it does not. ∎

For k = 8 this is configuration 633. That it is reducible is known; it is even D-reducible (see the head). The rows
need a label, so nothing is said for k = 4 and 6 (24 and 567, with lists in L012 and L013). The table of all fans is in
section 7 of L017.

**Recommendation: read this proof, and keep L017 as a second, independent set of cases.** The reasons:

- *It is shorter,* by a factor of about 1.4 to 2.0 in what a reader has to look at (see the head).
- *A swap has one definite result.* The rules of L017 swap the block of an arc, and the reader first has to find by
  (P4) which other arcs can be in it. Here all arcs of one type on one side of a chord are swapped.
- *More of it is argued in words.* Theorem 1 settles whole classes of words, and Lemma L leaves 33 fronts by a short
  proof.

*What speaks for L017:* two readers went through it, and 33 of its 113 rows were followed from the text by a person,
with some of the colour sets left to a program; here two readers went through the text, one of them through an earlier
version, and 15 of the 34 rows were followed. So by reading the two are now about equal, and nobody has followed all
rows of either. Its reducer is that of the outside repository. And it needs Lemma 3 of L016 only for the ring of the
fan, not for a short ring.

*How far the two are independent.* The reducers, the rows and the programs are different. Both rest on section 1 and
Lemmas 1 and 3 of L016 and on Lemmas A and B. An error there would hit both.

## 10. How it was found, and what did not work

All of this comes from search programs that are not in the repository, and no program here checks it. **"Not found" is
not "does not exist".** The search counted classes (a front and a label set, k = 12) and asked which ones a candidate
row settles, given the classes settled before. The rows are chosen by annealing (random improvement), so **every
number of rows below is an upper bound**; none shows that a reducer or a kind of row needs that many.

- *Shorter by Theorem 1.* Without it, but with rows whose front leaves one end free (conditions on the set of the
  other end instead of letters), the best tables found for the reducer of Lemma 2 had 24 to 27 rows with 61 to 66
  rules. But those rows covered hundreds of families each and their rules had many cases (one table, printed in full,
  had 842 results to look at, by the notes of the search). A first version of Theorem 1 had two more kinds of ends, b
  a b c with s = b, and b c d c with s = b, a label. For these no rule of the kind above was found (one question, or a
  second question at a named edge, 1 to 3 labels), so they were dropped. With them the table had 28 rows; without them
  it has 34. *Only a short rule is missing:* by a program of the reader, Kempe consistency in several rounds excludes
  all words with these ends on the short ring for m = 5 and 7. Longer ones were not tried.
- *Swaps on one side of a chord* (Lemma K) instead of "the block of x". With them every swap has one definite result,
  and one rule serves for all words of a piece. L017 uses single blocks; the two were not compared with the same
  search.
- *Uniform lemmas with free letters.* Rows with free letters in the front and one rule for all their words: the best
  found had 126 and 152 rows in two runs (by the notes of the search).
- *Other reducers.* All reducers without new vertices in the universe x₃ = x₅ = … = x_{k−3} were ranked by the classes
  they leave after the first version of Theorem 1 (19 different sets of classes). For the reducer of Lemma 2, with 58
  classes, the best table found had 38 rows of single fronts; for the next sets (56, 76 and 116 classes) 70, 75 and
  52, and for one more 92. Tables for reducers from another search (merges and edges at both ends) had from 52 to 117
  rows. The reducer of L016, Lemma 2 (its form for even k, where only x_k is free) had 70 such rows, the reducer of
  L017 52; with rows that leave one end free, 46 and 39 against 27. Reducers with h merged into a block at the other
  end, new vertices, or two reducers used together were not compared by rows.
- *The two ends separately.* For the reducer here, 62 of 66 rows of an earlier table had the same right end y₂y₁y₀ = b
  c a; the ends are coupled only through p and the label set. Theorem 1 is what came out of this: when one end is bad
  and the other offers a suitable colour s, the right end does not matter at all.
- *Short rings* h, t, x₀, …, x_m, v_{m+1}: all their words were closed by program for m ≤ 7 (for m = 7: 7381 words,
  1148 extend, 4373 stay open). Only the five rules of Theorem 1 are used here.
- *Not optimal.* The rows are the best of several annealing runs over a pool of candidate rows; the cost was the
  number of rows plus a share of the number of rules. A longer run gave another table, also with 34 rows, of which 7
  differ, at a slightly lower cost (111.60 against 112.10). It is not used. The search did not count families that are
  treated twice or not needed; they were taken out afterwards. (Where a family stood in two rows, keeping the later
  one was tried for 11 pairs of rows; it broke the order or saved nothing.) Fewer rows or swaps are not excluded.

## 11. Programs

`python -m src.check_even_fans_second` and `python -m src.test_even_fans_second`.

**What is read from this text, and what is not.** Read and compared are what stands between the marks `BEGIN` and
`END`, the two examples of section 7 (they have to be lines of the list of cases), and that the files named exist.
Every line of the list of cases is read. Of the numbers in the text those are compared that stand in the sentences and
table cells listed under `SENTENCES` in the program, each in its place: the counts of rows, questions, fronts,
families, pieces, lines, partners and end states, and the factors computed from them, and by the test program the
number of false changes. Other numbers are not read, such as those of sections 9 and 10 and of the Record. *Everything
else is not read:* the proofs of the lemmas and of Theorem 1, the two small tables and the cases in the proof of Lemma
L, and the explanations in section 7. **So a false change of the prose is accepted;** the second reader made four, and
all four passed.

Results of 2026-12-25:

- **Lemma 2** (`src/check_even_fans_second.py`), for even k from 8 to 40, on the lists of neighbours: M and N are
  connected by the edges that are contracted and have no common vertex; what is left has no loop, if ring vertices with
  numbers that differ by at least 2 are not adjacent; the edges from m to p, q, t and from n to t, x₀ are there. Lemma
  1 of L016 and the topology are not checked.
- **Theorem 1 and Theorem T, all even k ≥ 8,** by the finite system of states of section 7, for both sides of every
  chord. The list of cases, the table of results and the table of Lemma L have to be exactly what is computed. No
  family stands in two rows, and every family is reached from Lemma L.
- **Lemma L**: the left and right sets, and for all 672 pairs of a front and a label set that the two cases of the
  proof leave just what Theorem 1, part 1, and Lemma A leave.
- **Second ways** (`src/test_even_fans_second.py`), by explicit words, with code that shares nothing with the above,
  also not the reading of this text. "Extends" along the path of fives against trying all colours, for random words.
  Theorem 1: every short word with 1 to 7 labels, every partner, both sides. Lemmas A, B and R against "extends" for
  all words with k = 8 and 10; a normal word extends *exactly* if Lemma A or Lemma B applies (this is not used). Every
  word that Lemma 2 allows for k = 8, 10, 12, 14, and every front in all colours with every label set. Theorem T: every
  word of every family for k = 8, 10, 12, 14 with every partner and second partner, for k = 8 and 10 also with every
  pattern. The list of cases: every swap of these words, made as the line says, has a line with its new front and label
  set, *every* reason that the line gives for this word is true (the sets, the conditions of the lemma, the renaming
  and the earlier row are computed again), and no partner, no label set and no reason in it is superfluous. With the
  option 18 the rows were also gone through for k = 16 and 18, and nothing wrong was found.
- **The merge of Lemma 2 with its four added edges** is drawable and safe by the tests used for L012 and L013, for k =
  8 to 20. So Lemma 2 follows from these drafts too.
- **Damage** (`src/test_even_fans_second.py`): 564 of 570 changes of the program, the rows, Theorem 1, the tables, the
  list of cases and the numbers in the text are refused: every swap letter, every other split, another first question
  for every piece, one partner moved to the neighbouring line, every row put before each row that it uses, label sets
  left out, every other entry in the lines of Theorem 1, random changes in every part of a line of the list of cases
  and in two tables, the false reason that the second reader found, and every number in the sentences that are
  compared. The other 6 are true statements by the check of explicit words for k = 8, 10, 12: five times a partner may
  stand in the neighbouring line as well, and part 3 of Theorem 1 is also true with only a part of its condition.

**By hand only:** Lemmas P, K, S and R as general statements, Lemma 2 but for the finite steps named, the use of Lemma
3 on the short ring, and that the five data of section 7 are enough. What is taken from L016, and (2.1) of RSST.
Section 10 and what is said of the outside repository are reports.

## Record

- The reducer and the rows were found by the searches of section 10, not by thought.
- **Found by the first reader, in the earlier version,** each tested before it was mended. (1) *False:* a count of the
  fronts and label sets that the reducer allows, 3024 for 4032 (in all colours), because the program had left out x₁ =
  a. (2) 39 of the swaps led to words that extend but are not normal, and the text gave no reason for them; now Lemma R
  does. (3) *False:* the side that is swapped in part 2 of Theorem 1 when t|x₀ is the partner. (4) *False:* s|h was
  named as a partner in parts 1 to 3. (5) *False:* the claim that the proof is three times shorter than that of L017,
  with four times fewer swaps; the units were different. (6) An earlier reservation for k ≥ 20 was dropped, since the
  check without k covers all k.
- **Found while this draft was made.** (1) *A gap:* "normal" included a ∉ {p, q, t}, and Lemma B was stated for normal
  words, but the list of cases uses it for words in which q has the tail colour, for example `bcb cac bcb` in row 1.
  The proof of the lemma does not need the condition. "Normal" now means what it means in L017, and the condition
  stands where it is needed. The older programs did not show this, because they had copied the lemma without the
  condition. (2) Of the 193 families of the 34 rows 38 were a family already settled in an earlier place, under the
  same or another name, and 26 of the 155 others were not needed. They are taken out; 129 families are left, with 255
  lines for 358 and 51 fronts for 68 (counted in each row anew). Nothing was added, so every swap here is one of those
  that were checked before.
- **Found by the second reader,** each tested before it was mended. (1) *A false reason in the list of cases:* row 7,
  partner y0|p, gave Lemma R from the left end and from the right end. From the left end it holds only if exactly one
  label is not b; for k = 10 and the labels d, d it does not. The reason from the right end holds for every tail, so
  the row was right. The program printed for each tail the first end that serves, and the word check was content if one
  reason of a line was true. Now one reason has to serve for all tails of a line, and the word check asks that every
  reason is true. (2) *False:* section 11 said that the numbers are "read and compared". The program only looked
  whether each number stood somewhere in the text, and accepted "128 families" in section 7. Now the sentences are
  compared. (3) *False:* "129 families with 51 fronts". There are 48 different fronts; 51 counts pairs of a row and a
  front. (4) The 255 "swaps" were lines, and they name 384 partners. The factor of 1.8 to 2.0 against L017 was given
  without this; counted by partners it is 1.4. (5) Nothing was said of the D-reducibility of 633. (6) The list did not
  say what is swapped, nor which label sets result, and `beyond-e` was explained but never used. It says both now. Nine
  lines that stood for different swaps with the same result had to be split, so there are 264 lines for 255; no swap is
  new. (7) Section 7 left two small points to the reader: that the last change edge of the tail has to be guessed while
  one reads, and where the new colour of the last odd vertex comes from. Both are there now, with that reader's
  argument without states. That reader's stricter program, which asks for every reason, refuses the old list only at
  row 7 and accepts the new one, run without the two new columns, which it does not know.
- **New in this version:** Lemma 2 by one contraction, where Lemma F of L013 and Lemma 1 of L012 were used before;
  Lemma L with its table, which was a step by program only; the argument why Lemma 3 of L016 holds on the short ring,
  written out.
- **Faults of the programs, found while they were written.** The check without k first demanded a label before ℓ in
  Lemma R; for j = 2 there is none. It first did not test that the edge asked about is a change edge, and then accepted
  9 false changes of Theorem 1 for which there was nothing to run; the damage test showed it. The word check first
  mixed up two pieces of one row, and in its present form first compared label sets with repeated letters, so that it
  refused a true line of row 13.
