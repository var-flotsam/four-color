# L021b — The foundation, continued: merges with added edges, parts, and case steps

**Status:** draft (Lemmas 7 to 12 are hand proofs; the finite conditions are checked by program, see section 6; not
adopted; not formalized). Nothing here is counted as coverage: that is decided in `lemmas/`.

**Reading.** Two readers besides the writer, one after the other, went through the proofs line by line and checked the
lists with at most 60 things to check with programs of their own. No lemma, no finite condition and no line of a list
was refuted. The first asked for eight corrections, one of them for a gap in the proof of Lemma 7. The second read the
present proofs, that correction included, and followed three lists by pencil, those of 25, 113 and 325 (57 by List). He
asked for five more corrections. All are in the record at the end; the last five have been read by nobody but the
writer, except the one on Lemma 7, which a later reader has read.

**What it rests on.** The draft [L021](draft-L021-one-foundation.md), whose lemmas are numbered 1 to 6 and are
continued here, and through it one statement of Robertson, Sanders, Seymour and Thomas (RSST), their (2.1), there
called (∗): a minimal counterexample T is a triangulation without short circuits. Used are the setting and Lemma 1 of
L021 with (S1), C1, C3 and C4 (Lemma 3), patterns with Lemmas 5 and 6, and two facts on plane graphs: a circuit has
two sides, and deleting and contracting edges keeps a drawing plane. L004, L007, L008 and RSST's (3.3) are not used.

**What it is for.** The short lists of the drafts [L012](draft-L012-added-edges.md), [L015](draft-L015-ring-10.md) and
[L018](draft-L018-ring-11-and-shorter.md) and the case tables of [L014](draft-L014-two-fronts-and-tables.md) are lists
of words with a reason for each. The reasons are rules that those drafts take from each other and from L007, L008,
L010. Here each rule is proved from L021. So **a list rests on L021, this text, and its own lines.** No line of a list
changes.

*What the lists use,* in full (List is the first of the two ways to count of L012; "within 60" means at most 60 by
List):

| Fact | Now taken from | Here |
|---|---|---|
| a merge with added edges gives a word of S | L012, Lemma 1, with L007, Lemma 2 (an extended drawing) | Lemma 7; a second way, Lemma 8 |
| images: C1, C3, C4 | L004 with (3.3) | L021, Lemmas 1 and 3, unchanged |
| a word that extends is not in S; Kempe steps on the ring of K | L010 (S1), (S3), from L007 | L021, (S1) and Lemma 5, unchanged |
| the same for S(L), L a part | L008, Lemmas 1 to 5, Theorem 1 | Lemma 9 |
| a lemma on a shape holds wherever the shape lies | L008, Theorem 3 | Lemma 9 and the word "placing" |
| Rule P; readings; symmetries; the Claim in section 3 of L014 | L008, Theorem 2 and section 4; L012, section 2 | Lemma 10 (P) and its corollary |
| Rule R, places, turned places | L018, section 2 | Lemma 10 (R), (T) |
| case steps | L015, Lemma 1 | Lemma 11 (a) |
| windows, fans, tail families | L007, Lemmas 8 and 10; L010, Lemma T | L021, Lemma 6, unchanged; used by Lemma 11 (a) |
| tables of sides, "two sides" | L015, section 1; L018, section 1 | Lemma 11 (b) |
| end of the proof | L012, Lemma 1 | Lemma 12 |

As in L021, T is a fixed minimal counterexample, K a configuration that appears in T, S₀ its free completion with ring
1, …, r, ℓ(i) the image of the ring vertex i, H the graph T without K. **Two ring vertices may have the same image;**
no proof below assumes the contrary.

## 1. Merges with added edges

An *added edge* x–y is a pair of ring vertices for which we want a word with different colours at x and y. The *block*
of x is the block of the merge that contains x, or {x} if there is none. We say that two ring vertices *differ* if C1
or C3 shows that their images are different (L021, Lemmas 1 and 3). Neighbours on the ring differ by C1.

**Lemma 7 (drawing in the hole).** *Let a merge and at most r added edges be given such that*

- *(i) any two ring vertices of one block satisfy C4;*
- *(ii) any two ring vertices of different blocks of the merge differ;*
- *(iii) draw the ring as a circle, and join by chords any two vertices of one block and the two ends of every added
  edge: chords cross only if they belong to one block, and no added edge joins two vertices of one block;*
- *(iv) for every added edge x–y, each vertex of the block of x differs from each vertex of the block of y; and if
  neither x nor y is merged, then for every block of the merge one of x, y differs from all its vertices.*

*Then S contains a word that is constant on every block and has different colours at the two ends of every added
edge.*

*Proof.* The idea: shrink K to one point; round this point the edges leave in the order 1, …, r; so there we may draw
what we like.

```
     T with K             K shrunk to h          the disc round h, drawn anew (configuration 324,
                                                 blocks {1, 3}, {4, 9}, {5, 8}; the ring is 1 ... 9)
    l(1)   l(2)           l(1)   l(2)
       \ K /                 \   /                       .-- 2 --.
    ---K-K-K---           ---- h ----                    1 --w-- 3
       / K \                 /   \                       9 --w-- 4
    l(4)   l(3)           l(4)   l(3)                    8 --w-- 5
                                                          `7---6'
```

*Step 1: K shrunk.* Choose a tree of edges of K that connects all its vertices. In S₀ and in T delete the edges of K
that are not in the tree, and contract the edges of the tree one after the other, in the same order in both. If xz is
contracted, the edges at the new vertex are, in cyclic order, those at x from xz on, then those at z from zx on. By
Lemma 1 of L021 the lists at the vertices of K in T come from those in S₀ if i is replaced by ℓ(i), and this stays so
in every step. At the end K is one vertex h. In S₀ it lies alone in the disc, all its edges go to the ring and do not
cross. So round h come first all edges to 1, then all to 2, and so on; each ring vertex has at least one, by (K5).
Hence T has become a plane graph that consists of H and h, and round h come edges to ℓ(1), then to ℓ(2), …, then to
ℓ(r). Keep one of them for each i.

*Step 2: the new drawing.* Take a small disc round h that these r edges enter in points z₁, …, z_r, in this order on
its circle, and take out what is inside. In every block β choose a point w_β in the polygon with the corners z_i, i ∈
β, and join it to these z_i; for every added edge draw the chord z_x z_y. By (iii) nothing crosses. Now contract the
edges z_iℓ(i). The result G is planar. It consists of H, of a vertex w_β for every block, joined to the ℓ(i) with i ∈
β, and of an edge between ℓ(x) and ℓ(y) for every x–y.

*Step 3: the merge.* Ring vertices of one block may have the same image; then several edges join w_β to it. Keep one
of them and delete the others. Now the edges at w_β go to different vertices. Contract them all, for every β. So the
images of each block become one vertex, and by (ii) different blocks give different vertices.

*There is no loop.* No edge at a w_β becomes one: these edges form a star, and by (ii) the stars of different blocks
have no vertex in common. (If two edges from w_β to one vertex were kept, the second would become a loop when the
first is contracted.) An edge of H becomes a loop only if it joins two images of one block; (i) excludes this. An
added edge x–y becomes a loop only if ℓ(x) = ℓ(y), which (iv) excludes, or if ℓ(x) and ℓ(y) are both images of one
block β. Let this be so. If x is merged, β is the block of x by (ii), and then ℓ(y) is the image of a vertex of the
block of x, against (iv). The same holds for y. If neither is merged, (iv) excludes it.

*There are fewer vertices than in T and not more edges:* the vertices of K are gone. At least r + 1 edges are gone
with them, one to each ring vertex and one inside K, and at most r are new. So the graph has a 4-colouring. Give each
vertex of H the colour of the vertex that it has become part of. As all edges of H are still there, this is a
4-colouring of H, and the word that it shows has the two properties. ∎

*The form with images.* Of (i), (ii) and (iv) the proof uses only what they say about images: two images of one block
are never different and adjacent; images of different blocks of the merge are different; and in (iv) the images that
"differ" are different. So the lemma holds if just this is known, in whatever way. That there are at most r added
edges is then no condition either: an added edge between neighbours on the ring can be left out, since their images
are adjacent in H, and so can a second copy of an edge; and at most r − 3 chords between ring vertices that are not
neighbours can be drawn in a circle without a crossing.

In this form it is Lemma 1 of L012, with (a) and (b) there for (iv). Lemma 7 as stated above asks for more, namely for
reasons by C1, C3 and C4, because these are what the lists give. L012 has an example that the second half of (iv) is
needed for this construction. New is only the proof.

**A second way, without a drawing.** For nearly all lists a contraction inside T is enough, as in Lemma 4 of L021. The
added edges are then edges of T that are left over. This is the idea of Lemma 2 of the draft
[L020](draft-L020-even-fans-second-proof.md), where a second set N and some undeleted edges at the hub give the
inequalities.

**Lemma 8 (contraction that keeps edges).** *Let a merge and added edges be given. Call all blocks* carriers*, and
besides, if you like, some unmerged ring vertices x, as blocks {x}. Suppose*

- *(i) any two ring vertices of one block satisfy C4;*
- *(ii) any two ring vertices of different carriers differ;*
- *(iii) each carrier β has a non-empty connected set J of vertices of K that contains a neighbour of every ring
  vertex of β; the sets of different carriers have no vertex in common;*
- *(iv) for every added edge x–y each vertex of the block of x differs from each vertex of the block of y; and S₀ has
  an edge from the set J of one of the two blocks to a vertex of the other block or of its set J.*

*Then S contains a word as in Lemma 7.*

*Proof.* For a carrier β let M be its set J together with the images of its ring vertices. By (ii) and (iii) the sets
M of different carriers have no common vertex. In T delete the vertices of K that are in no J. The edges with one
end in J and the other in M connect M; choose a tree of such edges with exactly the vertices of M, and delete all other
edges that have an end in J and both ends in M. All further edges stay. Contract the trees.

*There is no loop.* It would come from an edge that is left, is in no tree, and has both ends in one M. Then it has no
end in K, so it joins two images of ring vertices of one block. This is excluded by (i).

The graph has fewer vertices and fewer edges than T, so it has a 4-colouring. As before this gives a 4-colouring of H
whose word is constant on the blocks. For an added edge let the edge in (iv) go from J, the set of the block β of x,
say, to z. If z is in the set J of the block of y, it is not in M, as the sets M have no common vertex. If z is a ring
vertex of the block of y, then ℓ(z) is not in M by the first half of (iv). In both cases the edge of T that belongs to
it has only one end in M. So it was not deleted, and its two ends got different colours: the colour of x and the
colour of y. ∎

*Example.* Configuration 6, merge {2, 4}, {6, 8}, added edges 1–5 and 5–9. The carriers are the two blocks, with the
sets 15 and 16, and the ring vertex 5 with the set {10, 14}. Three trees are contracted, 11, 12 and 13 are deleted.

```
      2 --- 15 --- 4         6 --- 16 --- 8         5 --- 10 --- 14          left over:  10 -- 1  gives 1–5,
                                                                                          14 -- 9  gives 5–9
```

**For which reducers is this enough?** The table has every reducer (merge with added edges) of a list with at most 60
by List in L012, L015 and L018, with the smallest sets J. (The later lists of ring size 12 have a table of their own,
in section 3 of [L023](draft-L023-ring-12.md).) No pair is asked for that the printed table of paths does not have.
The unmerged carriers are 5 in 6, 9 in 27, 6 in 30, 2 in 46, 8 in 71, 2 in 113, 2 in 326, 1 in 383, 6 in 583.

<!-- BEGIN SETS -->
| Configuration | Merge; added edges | Lists (draft, List) | Sets J of Lemma 8 |
|---|---|---|---|
| 3 | {1, 5}; 1–3, 5–7 | L012 20 | {1, 5}: 9, 10, 12, 14, 15 |
| 4 | {1, 3}, {5, 7}; 3–7 | L012 25 | {1, 3}: 9; {5, 7}: 11 |
| 6 | {2, 4}, {6, 8}; 1–5, 5–9 | L012 51 | {2, 4}: 15; {6, 8}: 16; 5: 10, 14 |
| 7 | {4, 6, 8}; 1–8, 2–8 | L012 59 | {4, 6, 8}: 10, 11, 13 |
| 14 | {3, 5, 7, 9}; 1–9 | L015 53, L018 47 | {3, 5, 7, 9}: 11, 13, 15 |
| 19 | {1, 3, 5, 7, 9}; none | L015 16 | {1, 3, 5, 7, 9}: 11, 12, 14, 16 |
| 21 | {2, 4, 6, 8, 10}; none | L018 32 | {2, 4, 6, 8, 10}: 12, 13, 15, 17 |
| 24 | {2, 6}; 2–4, 6–8 | L012 20 | {2, 6}: 9, 10, 11, 13 |
| 25 | {1, 6}, {2, 5}; 6–8 | L012 33 | {1, 6}: 10, 14, 16; {2, 5}: 11, 12, 13 |
| 27 | {1, 3, 5}; 6–9, 7–9 | L012 32 | {1, 3, 5}: 10, 11; 9: 14, 15 |
| 30 | {1, 5}, {7, 9}; 1–3, 6–10 | L015 54 | {1, 5}: 11, 12, 16; {7, 9}: 18; 6: 14, 15 |
| 31 | {1, 3, 5, 7}; 7–9 | L015 43, L015 49, L018 35 | {1, 3, 5, 7}: 11, 12, 14, 15, 18 |
| 38 | {1, 4, 6, 8}; none | L012 23 | {1, 4, 6, 8}: 11, 14, 15 |
| 45 | {1, 5, 7, 9}; 1–3 | L012 21, L015 22, L015 29, L018 28 | {1, 5, 7, 9}: 11, 12, 14, 16, 17 |
| 46 | {1, 5, 7, 9}; 2–4 | L012 36, L015 39, L015 41, L018 38 | {1, 5, 7, 9}: 11, 15, 19; 2: 17 |
| 48 | {2, 4, 6, 8, 10}; none | L012 24, L015 24 | {2, 4, 6, 8, 10}: 11, 13, 15, 16 |
| 71 | {1, 3, 5, 7}; 8–10, 8–11 | L018 59 | {1, 3, 5, 7}: 12, 14, 19; 8: 16, 17 |
| 72 | {1, 6, 8, 10}, {3, 5}; none | L018 55, L018 50, L018 52 | {1, 6, 8, 10}: 12, 15, 17; {3, 5}: 14, 18 |
| 77 | {1, 3, 5, 7, 9}; none | L015 16 | {1, 3, 5, 7, 9}: 11, 13, 15, 17 |
| 82 | {2, 4, 6, 8, 10}; none | L018 39 | {2, 4, 6, 8, 10}: 12, 14, 16, 18 |
| 105 | {1, 3, 5, 7}; 7–9, 7–10 | L012 33, L018 33 | {1, 3, 5, 7}: 12, 13, 15, 17, 19 |
| 113 | {1, 7, 9}, {3, 5}; 2–6 | L015 47 | {1, 7, 9}: 15, 16; {3, 5}: 12; 2: 11, 13 |
| 134 | {1, 5, 7, 10}; 1–3 | L018 47 | {1, 5, 7, 10}: 12, 13, 15, 17, 18 |
| 202 | {1, 4, 6, 8, 10}; none | L018 55 | {1, 4, 6, 8, 10}: 14, 15, 16, 19 |
| 324 | {1, 3}, {4, 9}, {5, 8}; none | L012 38 | **none exist** |
| 325 | {1, 3, 9}, {4, 6, 8}; none | L018 57 | **none exist** |
| 325 | {1, 9}, {4, 6}; 1–6, 1–7, 2–6 | L018 54 | {1, 9}: 11, 15, 16; {4, 6}: 12, 13, 14 |
| 326 | {1, 5, 7}; 2–4, 7–9 | L018 53 | {1, 5, 7}: 11, 14, 16, 18; 2: 12, 13 |
| 329 | {1, 3, 7, 9}; 3–5 | L015 60, L018 59 | {1, 3, 7, 9}: 11, 12, 14, 16 |
| 344 | {1, 3, 7, 9}; 3–5 | L012 35, L015 34 | {1, 3, 7, 9}: 11, 12, 15, 18 |
| 349 | {1, 6, 8, 10}, {2, 5}; none | L012 45, L018 34, L018 34 | {1, 6, 8, 10}: 12, 16, 18; {2, 5}: 13, 14, 15 |
| 350 | {1, 6, 8, 10}, {2, 5}; none | L012 44, L018 34, L018 34 | {1, 6, 8, 10}: 12, 17, 20; {2, 5}: 13, 14, 15 |
| 355 | {1, 3}, {4, 6, 8}, {9, 11}; none | L018 45 | {1, 3}: 13; {4, 6, 8}: 16, 20; {9, 11}: 21 |
| 355 | {1, 3, 6, 8}; 8–10 | L012 47 | {1, 3, 6, 8}: 12, 13, 16, 17, 21 |
| 368 | {1, 3, 8, 10}; 3–5, 3–6 | L018 60 | {1, 3, 8, 10}: 12, 14, 16, 19 |
| 383 | {2, 4, 6, 8, 10}; 1–11 | L012 38 | {2, 4, 6, 8, 10}: 13, 15, 17, 19; 1: 20, 21 |
| 567 | {1, 3, 9}, {4, 7}; none | L018 59 | {1, 3, 9}: 11, 16; {4, 7}: 12, 13, 14 |
| 583 | {1, 3, 8, 10}; 3–6, 4–6 | L018 49 | {1, 3, 8, 10}: 12, 17, 20; 6: 13, 14 |
<!-- END SETS -->

**Lemma 8 fails for two of them.** That no sets J exist was found by trying all sets, and it can be seen by hand:

- *324.* The vertex 10 is adjacent to all others, and these form the path 11, 12, 13, 14, 15. Of the ring 4 sees only
  11 and 9 only 15, so the set of {4, 9} contains 11 and 15. Now 5 sees 11, 12 and 8 sees 14, 15, so the set of {5, 8}
  contains 12 and 14. So 11 and 15 can be connected only through 10. But 1 sees only 10 and 15, and nothing is left
  for {1, 3}.
- *325 with {1, 3, 9}, {4, 6, 8}.* Without 11, K falls into 12, 13, 14 and 15, 16, 17. The ring vertices 3 and 4 have
  neighbours only in the first piece, 8 and 9 only in the second. So both sets would need 11.

*What can be done.* Lemma 7 covers both, so no list is lost. For 325 the other list (54 by List) has sets J. For 324
no other list within 60 is in the drafts; the draft L013 has one with sets J and 66 by List, and the draft
[L016](draft-L016-odd-fans.md) proves 324 in words without a list. **So Lemma 7 alone carries all lists. Lemma 8 is
not needed; it is simpler, and carries all configurations of the table but 324.**

## 2. Shapes and placings

A lemma on a part says something about a piece of K wherever this piece occurs. So we need a drawing of the piece
alone, and a word for "occurs".

**Shapes.** A *shape* Σ is a plane drawing in a disc. Its boundary is a circuit of q ≥ 3 *positions* 1, …, q, the
*ring* of Σ. Inside lies a non-empty connected set L of *vertices*. There are no loops and no two edges with the same
ends, two positions are adjacent only if they follow each other on the ring, and all regions inside are triangles. So
each position has a neighbour in L: the region at the ring edge from i to i+1 is a triangle, and its third corner is
in L. (Were it a position, it would be next to both i and i+1 on the ring. Then q = 3, the region is bounded by the
whole ring and fills the disc, and there is no room for L.) A shape is given by the cyclic lists of the neighbours of
its vertices, as in the libraries of the drafts.

**Placings.** Let Σ be a shape, and let the target be T or another shape. A *placing* λ of Σ sends the vertices of Σ
to different vertices of the target, and the positions of Σ to vertices or positions of the target that are not images
of vertices of Σ, so that this holds: if in the cyclic list of any vertex x of Σ every entry is replaced by its image,
the result is the cyclic list of λ(x) in the target, either for all x in the same direction or for all x reversed.
**Two positions may have the same image.**

- *S₀ is a shape,* by (K1), (K2), (K3) and (K5). **Lemma 1 of L021 says: the identity on K together with ℓ is a
  placing of S₀ in T.**
- A placing of Σ′ in Σ followed by a placing of Σ is a placing of Σ′.
- A *symmetry* of Σ is a placing of Σ in itself that takes positions to positions, one-to-one.

*Example.* Three fives A, B, C in a row (shape S7 of L012) and their placing in configuration 3: A, B, C ↦ 9, 13, 15,
positions 1, …, 8 ↦ 5, 11, 10, 1, 8, 7, 6, 12. Positions can go to ring vertices of K or to vertices of K.

```
     shape S7, ring 8                                  in configuration 3 (ring 1 ... 8, K = 9 ... 15)

     3 ---- 4 ---- 5 ---- 6        A: 1 2 3 4 B 8      10 ---- 1 ---- 8 ---- 7        9: 5 11 10 1 13 12
     | \  /  \   /  \   / |        B: A 4 5 C 8         | \  /  \   /  \   / |       13: 9 1 8 15 12
     2 - A --- B ---- C   |        C: B 5 6 7 8         11 - 9 -- 13 --- 15  |       15: 13 8 7 6 12
     | /  \    |    /  \  |                             | /  \    |    /  \  |
     1 ------- 8 -------- 7                             5 ------- 12 ------- 6
```

(The outer lines on the right are edges of S₀ too.) In L008, section 1, a part of configuration 5 has the ring vertex
1 at two positions of its ring. This is allowed here. In the lists with at most 60 it does not occur; but different
ring vertices of K may still have one image in T.

**Words of a placing.** Let λ be a placing of Σ in T, and let H_λ be T without the vertices λ(x), x ∈ L. A 4-colouring
f of H_λ *shows* the word that gives the position i the colour f(λ(i)). S(λ) is the set of the words shown. As in L021
a *word* has different colours at neighbours on the ring, and it *extends* if it is part of a 4-colouring of Σ. For S₀
and the placing by ℓ this is the set S of L021. What the drafts call S(L) is S(λ) for the placing of the shape of L.

**Lemma 9 (what holds for K holds for every placing).** *Let λ be a placing of a shape Σ in T.*

- *(a) λ(i) and λ(i+1) are different and joined by an edge of H_λ; so everything that is shown is a word. Two
  positions with a common neighbour in L have different images.*
- *(b) No word of S(λ) extends.*
- *(c) For a word of S(λ) and a split there is a pattern such that swapping any union of its blocks gives a word of
  S(λ).*

*Proof.* We may assume that the lists are not reversed; else take the mirror image of T.

(a) The neighbours of λ(x) in T are different, as T has no two edges with the same ends; this is the second statement.
The ring edge from i to i+1 is on a triangle with a corner x in L. So i and i+1 follow each other in the list of x,
and their images in that of λ(x). The region of T between the two edges is a triangle. So the images are joined, and
they are not in λ(L).

(b) If f shows a word and g colours Σ with the same letters at the positions, colour T by f on H_λ and give λ(x) the
colour g(x). By the lists every edge at λ(x) goes to some λ(y), y ∈ L, or to some λ(i) with i in the list of x. So
neighbours differ, and T has a 4-colouring. Contradiction.

(c) *Sides.* Let P be a path in Σ from a position i to another position j, with at least one inner vertex and all
inner vertices in L. It exists, since L is connected and each position has a neighbour in L. It cuts the disc of Σ
into two sides. Let R be a path in H_λ from λ(i) to λ(j), or this one vertex if λ(i) = λ(j). Then P, carried to T by
λ, and R form a circuit C of T: it has at least three edges, since if λ(i) = λ(j) then P has two inner vertices by
(a). *The sides of C can be named after those of P so that each position m on a side of P, with λ(m) not on R, has its
image on the side of C with the same name.* For by the lists the two edges of P at an inner vertex divide the other
edges there in the same way in Σ and in T, and left stays left from one inner vertex to the next; this gives the
names. The position m has a neighbour in L, so there is a path from m through L that ends as soon as it meets an inner
vertex of P. In Σ it stays on the side of m and arrives from there. In T no vertex of it but the last and perhaps λ(m)
can be on C, and λ(m) is not on R. So it stays on one side of C, and its last edge says which.

*The rest* is the proof of Lemma 5 of L021, with "position" for "ring vertex", λ for ℓ, H_λ for H and L for K. It uses
the ring only through (a) and through what was just shown. Step 1: suppose i, j, i′, j′ follow each other on the ring,
the images of i and i′ are in one chain and those of j and j′ in another. Take P from i to i′ and R in the first
chain. Then the images of j and j′ are on different sides of C, and their chain does not meet C. Contradiction. Steps
2 and 3 speak only of arcs, classes and colours. Positions with the same image are in one chain, so in one class. ∎

**So Lemma 9 needs no condition on images.** It also holds if the positions of the ring of L share images, or if a
ring vertex of K stands at two positions.

**Bad words.** A word on the ring of Σ is *bad* if it is in no S(λ), whatever the placing λ of Σ in T. More generally
let μ be a placing of Σ in S₀; this is what L018 calls a *place*. A word on the ring of Σ is *bad at μ* if it is not
in S(λ∘μ), whatever the placing λ of S₀ in T; here λ∘μ is μ followed by λ. A bad word is bad at every μ. If Σ is S₀
and μ is the identity, "bad at μ" is "bad".

- **A lemma P*n* or Q*n* of a library says: the word is bad for the shape.**
- **A line of a list for K says: the word is bad for S₀.**
- **A line "in place k" says: the word is bad at the placing μ that the place describes.**

## 3. The rules

**Lemma 10.** *Let μ be a placing of a shape Σ in S₀ and w a word on the ring of Σ. Then w is bad at μ in each of
these cases.*

- *(E) w extends.*
- *(K) There is a split such that for every pattern some union of blocks has this property: after its swap the word is
  bad at μ.*
- *(P) There are a placing ν of a shape Σ′ in Σ and colours for the vertices of Σ that are not images under ν, if
  there are any, such that neighbours among these vertices and positions of Σ have different colours, and the word u
  that now stands on the ring of Σ′ is bad at μ∘ν. (The position j gets in u the colour of ν(j).)*
- *(T) μ = σ∘μ′ with a symmetry σ of S₀, and w is bad at μ′.*

*And this goes from a larger piece to a smaller one:*

- *(R) Let ν be a placing of Σ′ in Σ, and u a word on the ring of Σ′. A word w on the ring of Σ is* above *u if there
  are colours for the vertices of Σ that are not images under ν such that all is proper as in (P) and u stands on the
  ring of Σ′. If every word above u extends or is bad at μ, then u is bad at μ∘ν.*

*(E), (K) and (P) hold as well with "bad" for "bad at μ" everywhere.*

*Proof.* Let λ be a placing of S₀ in T, and let κ = λ∘μ, a placing of Σ in T. (For the last sentence let κ be any
placing of Σ in T.) Suppose w is in S(κ).

(E) contradicts Lemma 9 (b). (K) Take the pattern of Lemma 9 (c). The swapped word is in S(κ), but it is bad. (T) λ∘σ
is also a placing of S₀ in T, and w is in S((λ∘σ)∘μ′), against the assumption.

(P) A 4-colouring f of H_κ shows w. Give κ(x) the colour of x for the vertices x of Σ that are not images under ν.
This is a 4-colouring of T without the vertices of κ∘ν: an edge at κ(x) goes to some κ(y) or to κ(i) for a position i
in the list of x, and there the colours differ. It shows u. So u is in S(κ∘ν), a contradiction.

(R) Suppose a 4-colouring f of T without the vertices of κ∘ν shows u. Leave out the other vertices of κ too. What
remains is a 4-colouring of H_κ; let w be its word. The colours of f at the κ(x) left out show that w is above u. But
w is in S(κ), so it neither extends nor is bad. Contradiction. ∎

```
        (P)  from Σ down to Σ'                              (R)  from Σ' up to Σ

     w on the ring of Σ,  colours g between          u on the ring of Σ';  all w that fit u with some g
       .---------------------.                         .---------------------.
       |  g    .-------.     |                         |  g ?  .-------.     |
     w |     u |  Σ'   |  g  | w                     w?|     u |  Σ'   | g ? | w?
       |       `-------´     |                         |       `-------´     |
       `---------------------´                         `---------------------´
     u is bad, so w is bad                           all these w extend or are bad, so u is bad
```

**Corollary (readings and symmetries).** *Let σ be a symmetry of Σ, and let u be a bad word for Σ. Then every word w
with w(σ(i)) = u(i) for all positions i is bad.* This is (P) with ν = σ; no vertex is left to be coloured. In the
files: "(as u, read i₁ i₂ …)" says that the letters of w at the positions i₁, i₂, … form u, so σ(k) = i_k. The reducer
plays no role here: it is used only once, for the placing by ℓ, and "bad" speaks of all placings. So a symmetry need
not respect the reducer.

*Symmetries in L014.* There a symmetry is defined by less: a one-to-one map of S₀ onto itself that takes neighbours to
neighbours and the ring to the ring. For the 633 configurations this is the same. Two neighbours of a vertex x of K
are adjacent only if they follow each other in the list of x (checked by program for all 633; that those who follow
each other are adjacent is clear). So adjacency alone determines the list of x up to its direction, and such a map σ
carries the list of x to that of σ(x), perhaps reversed. If x and y are neighbours in K, and a, x, b follow each other
in the list of y, then b, y, a do so in that of x; so if σ keeps the direction at x, it keeps it at y. As K is
connected, σ is a placing. With this the Claim in section 3 of L014 is the corollary.

*At a place this is not allowed.* If u is only bad *at μ*, a symmetry of Σ must not be used, because μ∘σ is another
place. Only (T) may be used.

*Renaming the colours* changes nothing: a renamed 4-colouring is a 4-colouring. So words are taken up to renaming
everywhere.

**Lemma 11 (case steps and tables of sides).**

- *(a) Let a split be given and a list of cases, each with a condition on the pattern or on a letter of w and with one
  or more blocks to swap; the last case has no condition. If for every pattern the first case that applies leads to a
  word that is bad at μ, then w is bad at μ.*
- *(b) Let C be one vertex of S₀, or two adjacent ones, and let the other vertices of K fall into sets X₁, …, X_m,*
  sides*, with no edge between two of them. Give C colours that fit w, two different ones if C has two vertices. Call
  X_j* continued *if its vertices can be coloured to fit w and C. Call it* refuted *if there is a placing ν of some Σ′
  whose vertices go into X_j, such that the other vertices of X_j can be coloured to fit, and the word on the ring of
  Σ′ is bad. If all sides are continued, w extends. If one is refuted and all others are continued, w is bad.*

*Proof.* (a) This is Lemma 10 (K). The swaps of a window, a fan or a tail family serve every pattern by Lemma 6 of
L021, so they are a case step too. (b) No edge joins two sides. So the colours of C and of the sides fit together:
they are a 4-colouring of S₀, or the colours that Lemma 10 (P) asks for. ∎ (If two sides are refuted, nothing
follows.)

Whether a side is continued or refuted depends only on the letters at its ring neighbours and on the colours of C, up
to renaming. So a table with one row for each word on this *arc* serves for all words. "Two sides" in L015 is the case
of one vertex and m = 2.

**Lemma 12 (the end of a proof).** *Suppose a merge with added edges satisfies Lemma 7 or Lemma 8, and every word that
is constant on its blocks and has different colours at the ends of its added edges is bad for S₀. Then K does not
appear in a minimal counterexample.*

*Proof.* Otherwise S, which is S(λ) for the placing λ by ℓ, contains such a word by Lemma 7 or 8. ∎

## 4. How to read a list with these lemmas

- **paths**: the rows for (i), (ii) and the first half of (iv) of Lemma 7. Neighbours on the ring need no row. A row
  may serve only the count of another path. **condition (b)**: the second half of (iv).
- **words**, **colourings** (only in the files of 569 and 622): (E). **left over, list, steps**: every word is bad by
  Lemma 10 or 11, each line by lines before it, so there is no circle.
- **part (vertices), colours (…), ring (…) shows u: P*n***: Lemma 10 (P). *To check:* the named vertices with the ring
  in this order have the lists of the shape of P*n*; if "read i₁ i₂ …" is added, the position k of the shape goes to
  the i_k-th entry of the ring. The lists show this completely. That L has only one walk around it, that its ring is
  the ring of T, and so on, need not be shown: *all that is asked of a part is that a shape is placed there.*
- **place k**: a part of K with its own shape, in the drafts only described by the vertices and the ring. **Q*n*
  turned by t₁ t₂ …**: (T), for the symmetry σ of S₀ that takes the position i of the ring of K to tᵢ. If Q*n* is
  about the placing μ′, the line is about σ∘μ′: each name in the ring and each vertex of the place is replaced by its
  image under σ. (The tᵢ determine σ: the triangle at the ring edge from i to i+1 gives the image of its third corner,
  and from there the lists give the rest, as K is connected.) **R gives …**: (R); the words named have to be all words
  above.
- **P*n* on i₁ i₂ …: v** (only in the file of 28): (P), where the shape of P*n* is placed on the whole place, so that
  no vertex is left to be coloured; its position k goes to i_k. The letters of v at i₁, i₂, … form the word of P*n*.
- **cut, side, row; h =**: Lemma 11 (b).
- **(as u, read i₁ i₂ …)**, and the lines under **by symmetry** that name an entry, a part or a step: the corollary,
  for one word.
- **symmetry** (L015), **symmetries** (L014): they list symmetries of K. A word left over that stands in no line is
  bad if one of them carries it to a word that is bad: the corollary again.
- **extend, read i₁ i₂ …: w** (L014, under "by symmetry"): (E). The letters of w at i₁, i₂, … form a word that
  extends, and a symmetry carries the colouring over.
- **helper**: a word that the reducer does not allow; it stands there because a later line refers to it.

## 5. What would change on adoption

A passage is named by some of its words, in quotation marks. L012 keeps the statement and the number of its Lemma 1,
so that every "Lemma 1 of L012" elsewhere can stay; only its proof is replaced. Until then L012, L014, L015 and L018
have a pointer to this text each.

*Passages that change:*

<!-- BEGIN CHANGE -->
| Draft | Passage | Instead |
|---|---|---|
| L012 | top: "**What it rests on.** The adopted L004" | L021 and this text; for the terms section 1 of L010; for 48 in words also the List Lemma of L010, which is proved there and uses nothing else |
| L012 | section 1, the paragraph before (∗), "Every planar graph without loops that has fewer vertices than T", and its proof | the setting of L021, section 1 |
| L012 | section 1, the proof of Lemma 1: "By L007, Lemma 2, there is a planar drawing", up to "By (∗) it has a 4-colouring" | Lemma 7 in the form with images, the paragraph behind its proof. The conditions (a), (b) are the same there, so all files stay |
| L012 | section 2: the reason in "**Symmetry.**", "with one walk around it in the sense of L008", and the source in "**Rule P** (L008, Theorem 2)" | section 2 here, Lemma 9, Lemma 10 (P) and its corollary. The statement of Rule P stays |
| L012 | section 5, last sentence: "What L010 has rests on less: no added edges and no L008." | "What L010 has rests on less: no added edges and no lemmas on parts." |
| L012 | section 9: "that L008 may be used for parts and symmetries as section 2 says; Lemma C and what is taken from L004, L007, L008, L010 and RSST" | what is taken from L021, this text, and the List Lemma of L010 |
| L014 | top: "Sections 3 and 4 use besides Lemma 1 of the **draft** [L012]" | Theorem T: L021 and the Walk Lemma of L010, as section 5 of L021 says. Sections 3 and 4: L021 and this text |
| L014 | section 3: "a reason is needed why a step may end" and "**Claim.** If w is a word of a step" | the corollary in section 3, with the paragraph *Symmetries in L014* there |
| L014 | section 3, conclusion: "against (S2) if there is no added edge" | Lemma 7 in this case too: (S2) in L021 asks for sets J, and for the table of 325 there are none |
| L014 | section 7: "Lemma 1 of L012; the facts taken from L004, L007, L010 and RSST" | what is taken from L021, this text, and the Walk Lemma of L010 |
| L015 | top: "Lemma 1 on added edges with its conditions (a) and (b), Rule P, section 2 on symmetries" | L021 and this text for the derivations; L012 for the ways to count; for section 8 see below |
| L015 | section 1: the proofs of "Suppose that for every pattern of w for the split ab" and "*If both sides are continued with this colour of h" | Lemma 11; the statements are the same |
| L015 | section 9: "what is taken from L004, L007, L008, L010, L012 and RSST" | what is taken from L021 and this text, and for section 8 from L004 |
| L018 | top: "its Lemma 1 on merges with added edges and the conditions (a), (b), Rule P" | L021 and this text for the derivations; L012 and L015 for the ways to count; for section 7 see below |
| L018 | section 1: the proof of the "**Lemma on sides.**" | Lemma 11 (b); the statement is the same |
| L018 | section 2, Places: "(S1), (S3) and case steps hold for S(L) as for S (L008)" | Lemma 9 and Lemma 11 (a) |
| L018 | section 2: the proofs of "**Rule R.**" and "**Turning a place.**" | Lemma 10 (R) and (T); the statements are the same |
| L018 | section 3: "C3 and C4 of L004 speak about T before anything is merged" | C3 and C4 (L021, Lemma 3) |
| L018 | section 9: "what is taken from L004, L007, L008, L010, L012, L015 and RSST" | what is taken from L021 and this text, and for section 7 from L004 and L015 |
<!-- END CHANGE -->

*Passages that name L004, L007, L008 or Lemma 1 of L012 and can stay:*

<!-- BEGIN STAY -->
| Draft | Passage | Why |
|---|---|---|
| L012 | "**It may rest on L021 and L021b instead of" | the pointer to this text; it becomes the paragraph "What it rests on" |
| L014 | "**Theorem T may rest on L021 instead.**", "**Sections 3 and 4 may rest on L021 and L021b instead of" | the pointers, in the same way |
| L015 | "**The derivations may rest on L021 and L021b instead of" | the pointer, in the same way |
| L018 | "**The derivations may rest on L021 and L021b instead of" | the pointer, in the same way |
| L012 | "are not those of the library in L008", "The second kind rests on the drafts L007 and L008" | on names, and on older proofs |
| L014 | "**Lemma 1 of L012** says", "So S contains no allowed word, against Lemma 1 of L012" | the statement stays in L012 |
| L015 | "a reducer with at most three added edges is given that satisfies Lemma 1 of L012" | the statement stays in L012 |
| L015 | "on the lists of L007 and on the triangle of three fives", "a long list of Kempe steps that a program accepts (L007)", "By L007's own count of lines", "L007 has one line for each word", "the numbers of L007" | on older lists |
| L015 | section 8: "safe by the tests C1, C3 and C4 of L004", "words in S come from Lemma 1 of L012", "the counting relations of L004", "Lemma 1 of L012 does not speak of new vertices" | see below |
| L018 | "that satisfies Lemma 1 of L012" | the statement stays in L012 |
| L018 | "It is not new: L008, section 10", "among the lists of L007 and L008" | on earlier texts |
| L018 | section 7: "merge is safe by C1, C3 and C4 of L004" | see below |
<!-- END STAY -->

- **Section 8 of L015 and section 7 of L018 keep their bases.** They say what cannot work with certain tests, namely
  those of L004. Lemma 3 of L021 admits more ring vertices for the counts than L004, so it is another test, and these
  sections do not speak about it. The Remark in section 8 of L015 has its own proof there.
- **"Proper", "non-crossing" and "safe" keep the meaning that they have in section 1 of L010.** Lemma 1 of L012 uses
  these words. The sets J of L021 are a further condition of (S2) only, and no part of "safe". If they were made a part
  of it, Lemma 1 of L012 would say nothing about 324 (38 by List) and about 325 with {1, 3, 9}, {4, 6, 8} (57 by List,
  and the case table of L014), for which there are no sets J (section 1). Section 5 of L021 says the same.
- *Sections 3 and 4 of L012 stay word for word,* and section 5 but for its last sentence. Of other drafts section 4
  uses only the List Lemma of L010, for 48. *Theorem T of L014* is not touched by this text: it needs L021 and the
  Walk Lemma of L010.
- *L021 itself* says in section 5 (item L014) and at the end of section 10 that merges with added edges are not
  covered there; both places point to this text.
- L008 is then not needed for these lists, nor is L007. So no step of the order proposed in the
  [overview](overview-of-proofs.md) needs them. The draft L013, which is in no step, also uses Lemma 1 of L012; its
  text was not gone through. Other statements of the drafts (long lists, largest consistent sets, searches) are not
  touched and rest on what they rested on.

## 6. What is checked by program

`python -m src.check_foundation_lists` (some seconds; its tools are in `src/foundation_lists.py`), results of
2026-12-25. It was written from the texts and shares no code with the check programs of L012, L014, L015 and L018;
only the generator of random triangulations is that of L021. The files of the lists are read as they are.

*Part `lists`,* for all 125 files with a complete list or case table, candidates of L013, L014, L015 and L018
included:

- (K1) to (K5) for the 633 free completions, and that each is a shape in the sense of section 2; and the fact on
  neighbours in *Symmetries in L014* (section 3).
- *Symmetries.* The 26 printed symmetries of the case tables of L014 and of the sections "symmetry" of L015 (20 files)
  are placings.
- *Reducers.* All 1398 rows of paths, each with only the vertices counted that it names; that the rows cover (i), (ii)
  and (iv) of Lemma 7; the tests for two unmerged ends; (iii). For Lemma 8 the smallest sets J, all sets tried.
- *Lists.* The allowed words are found anew, and for each of them a chain of lines is followed: every colouring; every
  swap and every case for **all patterns**, so Lemma 6 of L021 is not needed for this; every part as a placing, vertex
  by vertex; every place with its shape; Rule R with all words above; tables of sides by writing down the full
  colouring for every word. The libraries with all their lines and shapes.

**The lists with at most 60 by List** in L012, L015 and L018 are 57 files for the 36 configurations that column D of
the [overview](overview-of-proofs.md) had before L023 (the case tables of L014 have 61 or more by List). They have 621
rows, 19 tests for two unmerged ends, 3682 allowed words and 125 different parts, a part being a set of vertices in a
configuration (152 if a part counts again for each order in which its ring is read). **For none of them does a
condition of Lemma 7, 9, 10 or 11 fail.** Lemma 8 fails for 324 and for one of the two reducers of 325 (section 1),
and among the candidates only for the same reducer of 325.

*One more list has 60 by List,* and is not among the 57: `results/added_edges/L013-567.txt`, from the draft L013, for
567 with the merge {1, 3, 5}, {7, 10} and no added edges. It is among the 125 files and passes the same checks. Lemma
8 applies to it with the sets {1, 3, 5}: 11, 12 and {7, 10}: 15, 16, 17.

The number in the column List is copied from the files, not counted again. Cells of a table that no allowed word needs
are not looked at.

*Part `real`* follows Lemmas 7, 8 and 9 on 480 random triangulations in which these configurations appear, 233 of them
with ring vertices that share an image: the order of the edges round h, the contractions, and for 3316 placed parts,
911 of them with a shared image, the lists, the classes, a pattern and swaps. Step 3 of Lemma 7 is followed edge by
edge in the 198 cases in which the images satisfy the conditions. In 9 of them two ring vertices of a block share an
image; there a loop arises if all edges at w_β are kept, and none if one is kept for each image. *These are tests, not
proofs.*

*Part `passages`* compares section 5 with the four drafts: every quotation stands there, and every paragraph before
the record that names L004, L007, L008, (3.3) or Lemma 1 of L012, or (∗) of L012, is in one of the two tables. What
should stand there instead is not checked, and a passage that uses an old base without its name can be missing.

*Parts `credit` and `text`* compare with what was computed: the tables SETS and CREDIT; the names of files; the number
of configurations in the credit; in section 1 the unmerged carriers and the count of the other list for 325; and of this
section the numbers of files, rows, tests, allowed words, parts and symmetries in the part `lists`, and the five of the
part `real`. **Other numbers in the prose are compared with nothing.**

`python -m src.test_foundation_lists` (9114 tests, under a minute) makes one change at a time: in rows of paths, added
edges, colours, letters, rings, names of lemmas, cases, swaps, Rule R, turned places, lines by symmetry, tables of
sides, sets J, shapes, quotations, tables and numbers. Of the changes in a list, a set J or a shape all are refused but
12, and these 12 changes are true: 10 rows that serve only the count of another path, which the program finds again, and
two tests with unmerged ends where the other end will do as well. Nine quotations can be left out, as their paragraphs
name no old base or have another quotation. It also asks that sets with two walks around them are refused, and that the
part of configuration 5 whose ring names a vertex twice is accepted. *Some conditions are tested by themselves,* since
no change of a file shows them: that in C4 a ring vertex differs from both ends; that two ring vertices count as two
only with a common neighbour; that a fact at one place is not used at another; that a reading is a symmetry.

*What this check does not see:* the parts "left over" of the files (`src/check_added_edges.py` and its sisters compare
them), and a false letter in a cell of a table of sides that no allowed word needs.

*Later: L023.* The draft [L023](draft-L023-ring-12.md) has lists for ring size 12 that rest on this text from the outset. The two programs
follow and damage them too, counted apart; their numbers are in L023, not here.

*By hand only:* the general statements of Lemmas 7 to 12, the two paragraphs on 324 and 325, the direction of the
lists in *Symmetries in L014*, the table at the top, and the last columns of the tables in section 5. No program reads
the prose, apart from the tables of section 1 and of the prior work, the quotations in section 5 and the numbers named
under `text`. A false change in a statement, in a proof or in another number is accepted.

*Not treated.* The arguments in words of L012 (section 4) and the claims in words of L015 (section 6) were not checked
again; they use the same rules. The List column was taken as it stands. L013 with its extra vertices in the hole
(section 5 there) would need Lemma 7 with such vertices.

## Prior work

Reducers with added edges and Kempe chains are classical (Birkhoff; RSST). The statements are those of L008, L012,
L015 and L018; Rule R is named in L008. The second set in Lemma 8 is from L020. New is that everything rests on L021,
by one idea: a part of K is treated as K itself, through placings. No novelty is claimed beyond that.

The public repository `github.com/jepatti/four-color` (commit c7883e4 of 2026-12-24, MIT licence) reported earlier
that many families are reducible for every size, checked by the Lean kernel. **19 of the 36 configurations belong to
families treated there:**

<!-- BEGIN CREDIT -->
| Configuration | Family there |
|---|---|
| 7 | F53, F51, F7 |
| 14 | F51 |
| 19 | F19 |
| 21 | F21, F98 |
| 24 | Fan3, Heptagon |
| 25 | F25 |
| 27 | Heptagon, HexFan |
| 31 | F25 |
| 38 | HexTail |
| 48 | F12 |
| 82 | F19 |
| 113 | Heptagon |
| 324 | Fan3, F324 |
| 326 | F326 |
| 329 | HexFan, F324 |
| 344 | HexTail |
| 383 | F19 |
| 567 | Fan3 |
| 583 | HexTail |
| 3, 4, 6, 30, 45, 46, 71, 72, 77, 105, 134, 202, 325, 349, 350, 355, 368 | in none of the 17 families of the note |
<!-- END CREDIT -->

The names are those of that repository; the note [outside-families.md](outside-families.md) describes the families.
Each theorem there is stated from some size on; whether the smallest of these members are within that range was not
looked up. Its reducers were not compared with those of the table in section 1, and its proofs were not built or
judged. That the others are in none of the 17 families of the note says nothing about other pages of that repository.

## Record

- *What failed.* The plan was to use the contraction of Lemma 8 for all lists. It fails for 324 and for one reducer of
  325, so Lemma 7 was written. A first plan for Lemma 9, to repeat the walks around a part of L008, was dropped: with
  shapes and placings the walk is not needed.
- *Errors of the programs on the way.* A function that renames colours stopped at words with four colours. The test
  program at first accepted seven kinds of changes without looking; now it asks for exactly the 12 that are true.
- *Corrections after the reading.* (1) Step 3 of Lemma 7 contracted all edges at w_β, also when two of them go to one
  vertex; then the second becomes a loop. Now one is kept. (2) Section 5 said that section 5 of L012 stays word for
  word; its last sentence does not. (3) Section 5 said that all four drafts would rest on L021 and this text alone;
  the List Lemma, the Walk Lemma, section 8 of L015 and section 7 of L018 were forgotten. (4) Passages were missing in
  the table there; now a program looks for paragraphs that name an old base. Passages without such a name can still be
  missing; one of this kind, (S2) in the conclusion of section 3 of L014, was found by hand while mending. (5) The
  Claim of L014 was called "the same corollary" without a word on its other definition of a symmetry. (6) "152
  different parts" counted a part again for each order of its ring. (7) The list for 567 of L013 was left out without
  a word. (8) Small points: the two colours of C in Lemma 11 (b), the case q = 3 of shapes, and terms of the files
  that section 4 did not explain.
- *Second reader, 2026-12-25.* Nothing was refuted. By pencil: Lemmas 7 to 12 with their corollary and *Symmetries in
  L014*, and every line of three lists. By programs of his own: the 57 reducers, the 621 rows, that the 3682 allowed
  words lie outside the largest consistent set, the same for the 188 lemmas on parts, and the table SETS. Not
  repeated: the single lines of the other 54 lists, lists above 60, and the case tables of L014. *Five corrections*
  were asked for; each was tested, each was right, and all were made. (1) Section 5 of L021 asked for the sets J where
  L010 says what "safe" is, and Lemma 1 of L012, which is kept, uses this word: with both changes its condition would
  fail for 324 and for a reducer of 325. (2) Lemma 7 was called Lemma 1 of L012 "with the same conditions". Lemma 1
  asks for facts on images only, and has no bound on the number of added edges. (3) Nine weakened copies of the
  checker passed all tests: one vertex in place of two on a side of a long path (C3 and C4); a ring vertex that
  differs from one end only; two ring vertices without a common neighbour; a missing word in Rule R; a fact from
  another place, twice; a reading that is no symmetry; an edge between two sides. No result changes by any of them.
  Each of the nine copies fails the tests now. (4) Section 6 said in one place that its numbers are compared and in
  another that some are. (5) Section 4 did not say what "turned by" means.
- *Taken into the repository, 2026-12-25.* Lemmas, proofs and tables of section 1 are as the reader and the
  corrections left them; new are the pointers, the credit, and the names of the programs. The last sentence of a
  paragraph at the head of L014, that nothing changes for its sections 3 and 4, was replaced by its pointer; so it is
  no longer in the table of section 5.
- *Later.* An independent reader went through two passages of section 1, step 3 of the proof of Lemma 7 and "The form
  with images", and found both right. One wording is mended: the blocks whose images are different are those of the
  merge (elsewhere in that section the block of an unmerged x is {x}).
- *2026-12-26.* A reader of L023 found that sections 1 and 6 still spoke as if there were no lists within 60 but those of
  L012, L015 and L018, and as if column D of the overview had 36 configurations; since L023 it has 47. Both places say so now.
