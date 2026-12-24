# Draft L008: lemmas about parts of a configuration

**Draft, not adopted. No configuration is covered by it, and nothing here is counted as coverage.**

*Status of the proofs.* The statements about parts were first proved in a scratch report. Three readers,
separately, looked for gaps. They found no false statement, but places where a proof was too short, and **one
rule that was wrong as it was written**: the list of checks for a class with a lemma left out two comparisons
(section 5; the programs had made them, so no stored proof was affected). All gaps they named are repaired
below. The text repaired in this way was then read once more, and the programs too. It showed a gap in Lemma 5
(that φ keeps all cyclic lists in one direction was used and not said), two false side remarks (on the least
number of positions of a shape, and on the number of words of Theorem 4), an example without its assumptions
in the introduction, and several missing steps; no lemma or theorem was false. All this is repaired below.
A further reader then read these repairs, with Theorems 3 to 7 and Lemma 6, and found them right except for a
missing definition and two missing reasons in section 4 and the missing hypotheses of Lemma 6. **These four
insertions are the only part that nobody but their writer has read since.** No gap is known that is left open.

*Not reproducible from the repository.* A few statements marked † were found by programs or with files that
are not in the repository. No proof here rests on them.

*What it rests on.* `notes/draft-L007-merge-then-chains.md`, itself a draft, is used for: Fact F (the
projection), its combinatorial Lemmas 4, 8, 9 and 10, and the fact that a merge or a contract makes S contain
a colouring of a special kind. So, as there, it rests on two statements of Robertson, Sanders, Seymour and
Thomas (RSST): a minimal counterexample is an internally 6-connected triangulation (2.1), and a configuration
that appears has a projection (3.3). Lemmas and theorems of L007 are always cited as "L007, Lemma 4".

**What this is.** L007 shows that a configuration K is reducible by a finite list of Kempe steps on the ring
of K. Here the steps may also be made on the ring of a connected *part* of K. The ring of a part is shorter,
and what is found there depends only on the shape of the part. So it is a small lemma that holds in every
configuration that contains the shape. Example: *in a minimal counterexample let A and B be adjacent vertices
of degree 5. Number the six positions around them so that A sees 1, 2, 3, 6 and B sees 3, 4, 5, 6. If A and B
are taken out, no 4-colouring of the rest gives the positions 1, …, 6 the colours a, b, a, c, d, b.* (The
place where the word starts matters.)

**What it gives.** A gain, but a moderate one. With 20 lemmas, 74 lines in all, the proofs of 264
configurations become 23 % shorter in lines and 17 % in comparisons; against a control without lemmas, made
with the same search and the same time, 19 % and 15 %. The large proofs stay large. These numbers are computed
from `results/part_lemmas.csv`; of the 264 proofs with lemmas only 106 are in the repository, and the control
is not, so the other rows cannot be checked again from it†.

## 1. Parts and their rings

*Words used.* A *graph* has vertices and edges; a *loop* is an edge that joins a vertex to itself, *parallel
edges* join the same two vertices. A set of vertices is *connected* if any two of them are joined by a path
inside the set. A *component* of a graph is a largest connected set of its vertices. A graph is *planar* if it
can be drawn on the sphere without crossings; the pieces into which the drawing cuts the sphere are its
*regions*. A *4-colouring* gives the two ends of every edge different ones of the colours a, b, c, d. To
*contract* a connected set of vertices is to shrink it to one vertex.

**Setting.** In sections 1 and 2, T is a graph drawn on the sphere, without loops, with at least three
vertices, such that every region is a *triangle*: an open disc bounded by a closed walk of three edges. T is
then connected. Parallel edges are allowed. (T need not be a counterexample to anything.) Since there are no
loops, the three vertices of a triangle are different, and so are its edges. So every edge is on exactly two
regions. "Next" at a vertex means next in clockwise order. An edge at x and the next one at x are two sides of
one triangle.

L is a non-empty connected set of vertices of T, not all of them. H_L is T without the vertices of L and all
edges at them. An edge with one end in L and one outside is a *leaving edge*, and these are its *inner end*
and its *outer end*. A region is *mixed* if it has a vertex in L and one outside.

**Lemma 1 (one step around L).** A mixed region has exactly two leaving edges d, d′ on its boundary. Each
leaving edge is on exactly two regions, both mixed. For d, d′ one of two things holds.

- *(change)* They have the same inner end. Then their outer ends y, y′ are different, and the third side of
  the region is an edge of H_L that joins y and y′.
- *(stay)* They have the same outer end. The third side joins their inner ends.

*Proof.* The region has three different vertices, one or two of them in L. If one is in L, the two sides at
this vertex leave, and the third side has both ends outside L. If two are in L, the two sides at the vertex
outside leave. A leaving edge is on two regions, and both contain its two ends. ∎

**The walks around L.** By Lemma 1 every leaving edge has two mixed regions, and every mixed region two
leaving edges. So, passing from a leaving edge through a mixed region to the other leaving edge of this
region, and so on, one comes back to the first edge, and the leaving edges fall into closed sequences, the
*walks around L*. In clockwise terms: from the leaving edge xy go to the next edge at x; if it leaves too, it
is the following one; if it goes to z in L, the following one is the edge zy, which is next after zx at z.

**Definition.** L is a *part* of T if there is only one walk around L.

**Lemma 2.** The walks around L correspond one-to-one to the components of H_L. So a connected non-empty set L
is a part exactly if H_L is connected and non-empty.

*Proof.* The outer ends of successive leaving edges of a walk are equal or joined by an edge of H_L (Lemma 1).
So a walk belongs to one component. T is connected, so every component has a leaving edge, hence a walk. We
have to show that no component C has two walks.

Put a point w(d) on every leaving edge d, and in each mixed region draw an arc that joins the points on its
two leaving edges. The arcs form closed curves without crossings, one for each walk, and different ones do not
meet. They do not meet L, H_L or the edges inside L or H_L. Suppose Γ₁ and Γ₂ belong to two walks of C. Let d₁
be a leaving edge of the first walk. The curve Γ₁ meets d₁ only in w(d₁), and crosses it there, because its
two arcs at this point lie in the two regions on the two sides of d₁. By the Jordan curve theorem Γ₁ has two
sides, and the two ends of d₁ lie on different ones. L and C are connected and do not meet Γ₁. So L is on one
side and C on the other. Now a leaving edge of the second walk joins L to C, and it meets Γ₂ only, not Γ₁.
This is a contradiction. ∎

From now on **L is a part and H_L has at least two vertices.**

**The ring of L.** Cut the walk at every step of the kind *change*. The pieces are the *positions* 1, …, q of
the ring of L. All leaving edges in a position i have the same outer end; call it ℓ(i). From position i to i+1
(and from q to 1) there is one change, and its region gives an edge ε(i) of H_L that joins ℓ(i) and ℓ(i+1),
which are different.

*There are at least two positions.* Suppose there is no change. Then all leaving edges have one outer end y.
Going around y from one of them we meet only leaving edges: an edge of H_L next to a leaving edge would give a
mixed region with a change. So y has no neighbour in H_L; as H_L is connected, y is its only vertex, which is
excluded. A single change is impossible, since the other steps do not alter the outer end.

*Repetitions.* Positions that do not follow one another may have the same vertex, ℓ(i) = ℓ(j), and then ε(i) =
ε(j) is possible. As in L007, everything below is said about positions and not about vertices. **Each leaving
edge belongs to exactly one position**, also if its outer end stands at several.

*Example.* In configuration 5 (ring 1, …, 8, vertices 9, …, 13) the set {10, 11, 12, 13} is a part with the
ring 2, 3, 4, 5, 6, 7, 8, 1, 9, 1. The ring vertex 1 stands at two positions, and vertex 9 of the
configuration is on the ring of the part.

**Words.** A *ring colouring* of L is a map κ from the positions to the colours with κ(i) ≠ κ(i+1) for all i,
also from q to 1. It is written as a word.

- S(L) is the set of the ring colourings i ↦ f(ℓ(i)) for all 4-colourings f of H_L. (These are ring colourings
  because of the edges ε(i).) We say that f *shows* this word.
- Ext(L) is the set of the ring colourings κ that *extend to L*: there are colours g for the vertices of L
  such that neighbours in L differ and g(x) ≠ κ(i) for every leaving edge in position i with inner end x.

Both sets are closed under renaming the colours. Words that differ by a renaming count as one; the *standard
form* uses a, b, c, d in order of first appearance.

## 2. What L007 proves for K holds for every part

**Lemma 3.** Add to H_L new vertices h, z₁, …, z_q and the edges hzᵢ, zᵢzᵢ₊₁, zᵢℓ(i) for i = 1, …, q (indices
mod q). The graph H_L⁺ obtained is planar.

*Proof.* Take the points w(d) and the arcs from the proof of Lemma 2 as new vertices and edges. This gives a
drawing without crossings. As L is a part, all new vertices lie on one circle, in the order of the walk. Each
leaving edge is divided into an inner piece, from L to w(d), and an outer piece, from w(d) to H_L. Contract L,
which is connected, to one vertex h: now h is joined to every w(d). For each position i contract the stretch
of the circle made of its points w(d) to one vertex zᵢ. (It is a stretch and not the whole circle, since q ≥
2.) The arcs that are left are those of the changes, one from zᵢ to zᵢ₊₁ for each i, and the outer pieces in
position i join zᵢ to ℓ(i). Leave out superfluous parallel edges. The result is H_L⁺, and contracting and
deleting keep a graph planar. ∎

**Lemma 4 (traces do not cross).** Let f be a 4-colouring of H_L, and divide the colours into two pairs. Call
positions i, j *joined* if ℓ(i) and ℓ(j) are equal or connected by a path in H_L whose vertices all have
colours of one pair. There are no positions i₁ < i₂ < i₃ < i₄ such that i₁ and i₃ are joined, i₂ and i₄ are
joined, and i₁ and i₂ are not.

*Proof.* Suppose there are. Let A be the set of vertices that can be reached from ℓ(i₁) by such paths, and B
the same for ℓ(i₂). Then ℓ(i₃) is in A and ℓ(i₄) in B. A and B are connected and have no common vertex. Cut
the circle z₁…z_q into four paths Z₁, …, Z₄ such that Zⱼ contains the z with index iⱼ. The five sets {h}, Z₁ ∪
A, Z₂ ∪ B, Z₃, Z₄ are disjoint and connected in H_L⁺, and any two of them are joined by an edge: h is joined
to all z; Z₁ and Z₂, Z₂ and Z₃, Z₃ and Z₄, Z₄ and Z₁ on the circle; A and Z₃ by the edge at z with index i₃; B
and Z₄ by the edge at z with index i₄. Contracting the five sets gives the complete graph K₅, which is not
planar. This contradicts Lemma 3. ∎

*Change edges, patterns, blocks and swaps* are defined as in L007, with the pair (i, i+1) of positions in the
place of the ring edge eᵢ. In short: a *split* divides the four colours into two pairs. The *type* of a
position is the pair that contains its colour. A *change edge* is a pair (i, i+1) of positions of different
types; their number is even, 2k. A *pattern* divides them into k pairs that do not cross. Two positions are in
one *block* of the pattern if no pair separates them. The *swap* at a set U of positions replaces the colour
of each position in U by the other colour of its pair. It is *allowed* for the pattern if U is a union of
blocks. All positions of a block have the same type.

**Theorem 1.** Let T be as in the setting, L a part, and let H_L have at least two vertices.

1. If κ is in S(L) and extends to L, then T has a 4-colouring.
2. S(L) is *consistent*: for every κ in S(L) and every split there is a pattern of the change edges of κ such
   that every swap allowed for it turns κ into an element of S(L).
3. Let κ be in S(L), and for some split let F be a list of swaps such that every pattern allows one of them.
   Then some swap in F turns κ into an element of S(L).
4. If T is a minimal counterexample, S(L) is not empty, and no element of it extends to L.

*Proof.* (1) Let f show κ and let g be the colours for L. Colour T by f on H_L and g on L. An edge with both
ends outside L or both in L is fine. A leaving edge belongs to one position i; if x is its inner end, its ends
have the colours g(x) ≠ κ(i) = f(ℓ(i)).

(2) Let f show κ. If k = 0, all positions have one type and form one block. The swap at no position changes
nothing, and the swap at all positions is shown by f with the two colours of each pair exchanged. Let k ≥ 1.
"Joined" is an equivalence relation; its classes are the *traces*. Joined positions have the same type. If (i,
i+1) is no change edge, i and i+1 are joined by ε(i). So a trace is a union of *arcs*, the stretches between
successive change edges. If ℓ(i) = ℓ(j), then i and j are in one trace. Traces do not cross (Lemma 4). By
L007, Lemma 4, there is a pattern whose blocks are unions of traces. Let U be a union of its blocks. Let W be
the set of all vertices of H_L that can be reached from some ℓ(i), i in U, by a path with colours of one pair.
Exchange the colours within each pair at all vertices of W, and call the result f′.

- *f′ is a 4-colouring of H_L.* If the ends of an edge have colours of one pair, both are in W or neither is.
  If they have colours of different pairs, this stays so.
- *f′ shows the swap of κ at U.* If i is in U, then ℓ(i) is in W. If ℓ(i) is in W, then i is joined to some j
  in U, and i is in U, because U is a union of traces.

(3) Take the pattern of (2) and a swap in F that it allows.

(4) H_L has fewer vertices than T, not more edges, and no loops. As T is minimal, H_L has a 4-colouring, and
it shows an element of S(L). The rest is (1). ∎

A list F as in (3) is found with L007, Lemmas 8 to 10 (a pattern allows a swap exactly if it pairs the end
edges of the swap among themselves; windows; fans), or by comparing it with all patterns. For L = K, which is
a part (see after Lemma 5), the theorem contains L007, Lemma 1, Theorem 1 and Lemma 9.

**From the free completion to T.** Let K be a configuration that appears in the minimal counterexample T, S₀
its free completion (the drawing in the data file: the ring 1, …, r, and K inside), and φ the projection from
S₀ to T. We read parts and rings from S₀.

**Lemma 5.** Let L be a non-empty connected subset of K. The walks around L in S₀ correspond under φ to those
in T. So L is a part in S₀ exactly if it is one in T. If y₁, …, y_q is then the ring in S₀, the ring in T is
φ(y₁), …, φ(y_q), with the same inner ends at each position (up to the direction in which one goes around).
H_L has at least two vertices. Moreover φ carries the cyclic lists of the edges at the vertices of L in S₀ to
those in T, **either all in the same direction or all reversed**.

*Proof.* In S₀ every region at a vertex of K is a triangle with three different vertices, so Lemma 1 and the
definition of the walks make sense there. By L007, Fact F, φ maps the edges and the regions at a vertex x of K
one-to-one onto those of T at x and keeps incidences; it fixes K, and it sends the ring vertices to vertices
not in K. So leaving edges go to leaving edges with the same inner end, and mixed regions to mixed regions.
All leaving edges and mixed regions of T are images, because they have a vertex in L. Different ones have
different images, since φ identifies two edges only if both are ring edges, and never two regions. A step is a
*stay* in S₀ exactly if the third side of the region has both ends in L, and the same holds for the image. So
the walks correspond, with their changes. H_L contains the images of two neighbouring ring vertices, and these
are different (Fact F(3)).

*The direction.* Let x be in L. Two edges at x are next to each other exactly if they are on a common region
at x, and φ keeps this. A one-to-one map between two cyclic lists of the same length (at least 3) that keeps
neighbours keeps the cyclic order or reverses it. Now let xx′ be an edge with both ends in L, and R, R′ its
two regions, such that R lies between xx′ and the next edge at x, clockwise. Then R′ lies between x′x and the
next edge at x′. The same holds in T for the edge φ(xx′) and its two regions, which are φ(R) and φ(R′): the
region that comes next at x is not the one that comes next at x′. So if φ(R) comes next at x, then φ(R′) comes
next at x′, and if not, then not. That is, φ keeps the order at x exactly if it does so at x′. L is connected,
so it is the same choice for all vertices of L. ∎

*K itself is a part.* In S₀ the edges from K to the ring vertex i lie between the ring edges i−1 and i, and
each ring edge is on one triangle whose third vertex is in K (proof of Fact F(3)). So the walk around K passes
all edges at 1, then all at 2, and so on: there is one walk, and its positions are 1, …, r. In T the ring of K
is φ(1), …, φ(r), and S(K) is the set S of L007.

φ may identify ring vertices of K, so φ(y) may stand at more positions than y. Theorem 1 allows this. Internal
6-connectivity and the absence of parallel edges are used only inside L007.

**The condition cannot be left out.** Let T have the vertices 0, …, 8 and these neighbours, in cyclic order,
all in one direction:

| Vertex | Neighbours | Vertex | Neighbours | Vertex | Neighbours |
|---|---|---|---|---|---|
| 0 | 1, 2, 3, 5 | 3 | 0, 2, 6, 5 | 6 | 2, 8, 7, 5, 3 |
| 1 | 0, 5, 4, 2 | 4 | 1, 5, 7, 8, 2 | 7 | 4, 5, 6, 8 |
| 2 | 0, 1, 4, 8, 6, 3 | 5 | 0, 3, 6, 7, 4, 1 | 8 | 2, 4, 7, 6 |

The set L = {1, 2, 3, 5} goes around the vertex 0, and there are two walks: one meets only 0, the other gives
the ring 4, 8, 6, 7. Colour these a, b, c, d. This extends to L in one way only (2 = d, 5 = b, 1 = c, 3 = a),
and then 0 has neighbours of all four colours. So a word can be shown by H_L and extend, and yet the colours
do not fit together to a 4-colouring of T. (A random search met no smaller example†; smaller ones are not
excluded.) In the list of 633 configurations 1,785 of the 136,448 connected sets are not parts; they occur in
140 configurations.

## 3. From a part to a smaller part

**Theorem 2 (Rule X).** Let L be a part, L′ a part contained in L and not equal to it, κ a ring colouring of
L, and g colours for the vertices of L outside L′. Suppose

- neighbours in L outside L′ have different colours, and g(x) ≠ κ(i) for every leaving edge of L in position i
  whose inner end x is not in L′;
- κ′ is not in S(L′), where κ′ is the word that κ and g give on the ring of L′.

Then κ is not in S(L).

*The word κ′.* A position of the ring of L′ is a stretch of leaving edges of L′ with one outer end y. If y is
in L, the letter is g(y). If y is not in L, these edges leave L as well, and their inner ends are in L; two
successive ones have a region whose third side is inside L′, so for L this step is a *stay* too, and all of
them are in one position i of the ring of L. The letter is κ(i). So κ′ is well defined, also if a vertex
stands at several positions.

*Proof.* Suppose a 4-colouring f of H_L shows κ. Colour H_{L′} by f and g. An edge of H_{L′} that is not in
H_L has an end x in L outside L′. If its other end is in L, it is outside L′, and the colours differ by the
first condition. If not, the edge leaves L in some position i, and its ends have the colours g(x) ≠ κ(i). So
this is a 4-colouring of H_{L′}, and it shows κ′. This contradicts the second condition. ∎

(If κ gives two colours to one vertex that stands at two positions, no f shows it, and the statement is true
for a trivial reason.) If one takes L′ empty, one gets the rule that a word that extends is not in S(L),
Theorem 1(4).

## 4. Shapes: why this gives lemmas

In this section T is a minimal counterexample. So it has no parallel edges, nor has a free completion, and a
neighbour can be given by its name.

**Shapes.** Let L be a part, of T or of a free completion S₀, such that H_L has at least two vertices. Write
down, for every vertex x of L, its neighbours in cyclic order, all in one direction around: a neighbour in L
by its name, a leaving edge by the number of its position. Such a list of lists is a *shape* Σ; its vertices
are called A, B, …, its positions 1, …, q. A *reading* of Σ onto a part L (of T, or of S₀) is a one-to-one map
of the vertices of Σ onto those of L and of the positions of Σ onto those of the ring of L that carries every
cyclic list of Σ to the list at the image, **either all in the same direction or all reversed**. A *symmetry*
of Σ is a reading of Σ onto itself. For S₀ we always mean a set L ⊆ K, and "part" means that there is one
walk around L (Lemma 5). A reading of a shape Σ′ onto a set N of vertices of a shape Σ is defined in the same
way, with the lists, the walk and the positions of N as described under "Parts inside a shape". So a symmetry
of Σ is a reading of Σ onto the set of all its vertices, and a reading of Σ′ onto N, followed by a reading of
Σ, is a reading of Σ′.

The numbers of the positions need not be compared separately. By Lemma 1 the walk can be followed in the lists
alone: after the leaving edge xy comes the next entry at x, or, if this is a vertex z, the entry after x in
the list of z.

*Parts inside a shape.* The same rule can be used for a set N of vertices of Σ in the place of L: its leaving
edges are the entries, in the lists of the vertices in N, that are not in N, that is, positions of Σ and
vertices of Σ outside N. So the lists of Σ determine whether there is one walk around N, the positions of its
ring (a step is a *stay* if the entry stays the same), and the word that a word λ on the ring of Σ and colours
g of the vertices outside N give on the ring of N.

The entry does decide what is a stay. Let a step for N be a stay, with the outer end y. If y is in L, the
entry is the name y both times. If y is not in L, the third side of the region lies in N ⊆ L, so the step is a
stay for L too, and the position is the same. If the step is a change, the two outer ends y ≠ y′ are
neighbours. The entries are then two names, or a name and a position, or two successive positions of L, and
these are different, since successive positions have different outer ends.

A reading ρ of Σ onto L carries lists to lists in one direction, so it carries the walks around N to those
around ρ(N). If the lists are reversed, "next" becomes "the one before". This rule gives the same walks, run
backwards, because y comes after x in the list of z exactly if x comes before y there. H_{ρ(N)} contains H_L,
so it has at least two vertices. If N is connected and has one walk, ρ(N) is
therefore a part of T, its ring is the image of that of N, and the word on it is the same. This is meant by
"inside Σ" below. A set onto which a shape Σ′ is read is connected and has one walk, since this holds for a
part with the shape Σ′.

**Derivations.** A *library* is a finite list of entries (Σ, λ), a shape and a word on its ring. The entry is
*justified* if one of these holds.

- **E.** λ extends to Σ.
- **X.** Theorem 2 can be applied inside Σ with a smaller part whose shape is Σ′, read onto it in some way,
  and an *earlier* entry (Σ′, λ′) such that the word κ′, read back, is λ′ up to a renaming.
- **K.** For some split there is a list of swaps such that every pattern allows one of them, and each gives a
  word that is, up to a renaming and up to a symmetry of Σ, the word of an *earlier* entry for the same shape.

**Theorem 3.** Let T be a minimal counterexample, and let all entries of the library be justified. Then for
every entry (Σ, λ), every part L of T and every reading ρ of Σ onto L, the word that ρ makes of λ is not in
S(L). (H_L has at least two vertices, as Theorem 1 asks: this is part of the definition of a shape. It also
follows from the reading, since a ring has at least two positions, and successive positions have different
outer ends. For a general triangulation as in section 1 exactly two positions are possible, for instance
around two vertices of K₄; `src/check_part_lemmas.py` accepts only shapes with three or more.)

*Proof.* By induction on the place in the list, *for all L and ρ at once*. E: ρ carries the colours over, and
Theorem 1(4) applies. X: let N be the smaller part of Σ. By "Parts inside a shape" ρ(N) is a part of T,
contained in L and not equal to it, the colours g carried over by ρ satisfy the first condition of Theorem 2
because they do so in Σ, and the word on the ring of ρ(N) is κ′ read by ρ. The reading of Σ′ onto N, followed
by ρ, is a reading of Σ′ onto ρ(N). By induction κ′ is not in the S of this part; now use Theorem 2. K:
suppose the word λ, read by ρ, is in S(L). Nothing in Theorem 1 depends on the direction in which the ring is
numbered. So by Theorem 1(3) one of the swaps leads to an element of S(L). This element is an earlier word λ₁
read by ρ, or it is λ₁ read by ρ after a symmetry σ. But ρ after σ is a reading as well, so this is excluded
by induction. ∎

*No circles.* X goes to a shape with fewer vertices, and otherwise only earlier entries are used. A proof of a
configuration K is the same with the list of K itself, read from S₀, in the place of Σ: K is a part of S₀, and
by Lemma 5 φ is a reading of this list onto K in T (φ fixes K and carries position i to position i). In the
same way a reading of a library shape onto a part L in S₀, followed by φ, is a reading onto L in T. For the
list of K the words to be settled are those that the merge or the contract allows. **The merge need not have
the symmetries of K**: the derivation speaks about S(K) only. Of allowed words that a symmetry carries into
each other it is enough to settle one.

**A trap.** That each list of one shape is a list of the other up to reversal is not enough. Take the paths
A–M–N–B with

    A: (1), (2), (3), (4), M;   M: A, ·, N, ·, ·;   N: M, ·, B, ·, ·;   B: ·, ·, ·, ·, N     and the same with     N: M, ·, ·, B, ·

(a dot stands for a leaving edge). The lists of N are the same up to reversal, but no reading exists. Nine
words that Kempe steps exclude for the first shape, for instance ababcdad, *extend* for the second. This is
tested in `src/test_part_lemmas.py`.

## 5. Classes: one line for many words

A *class* on the ring of L gives to each position i a set Tᵢ of letters. Its *members* are the ring colourings
κ with κ(i) in Tᵢ for all i.

- **Class E**: colours g for **all** vertices of L.
- **Class X**: a smaller part L′ (the vertices without a colour), an earlier lemma λ′, a reading of its shape
  onto L′, given by the vertices for A, B, … and by the ring of L′ in the order of the lemma, the word that
  stands there, and colours g for all vertices of L outside L′. The positions of the ring of L that are also
  on the ring of L′ get a *fixed letter* from this word.

**To check a class:**

1. (X) L′ is not empty and not L, and it has the shape of the lemma, all lists compared in one direction.
2. (X) The word is that of the lemma, up to a renaming.
3. (X) Where the ring of L′ passes a vertex of L outside L′, the word has the colour g of this vertex. Where
   it passes one position of the ring of L twice, both letters agree.
4. Neighbours have different colours, for a vertex x with a colour g(x) and **any** neighbour with a colour:
   another such vertex, or **a position with a fixed letter**.
5. A position with a fixed letter has this one letter. At every other position no letter of Tᵢ is the colour
   of a neighbour in L.

**To check that a word belongs to a class:** the renaming is one-to-one, and every letter is in its set.

**Lemma 6.** Let T be a minimal counterexample and L a part of T. Let the lemma named by a class X be an entry
of a library all of whose entries are justified. Then no member of a class that passes these checks is in
S(L), nor is a renaming of one. The same holds if the class is written for a shape Σ, or for a part of S₀, and
carried to T by a reading.

*Proof.* Let κ be a member. For a class E, 4 and 5 say that κ extends by g. For a class X, 4 and 5 give the
first condition of Theorem 2; by 1 to 3 and because fixed letters are in their sets, the word κ′ is the word
of the lemma, read onto L′. By Theorem 3 it is not in S(L′). ∎

*Classes and the library.* A class of a shape Σ is a short way to write many entries (Σ, κ), one for each
member κ: of kind E for a class E, and of kind X, with the lemma named, for a class X. This is what the proof
just given shows. In the list of all entries they stand after the lemma that the class names and before the
steps for Σ. So there is no circle: Theorem 3 is applied to the lemma, which is earlier, and a swap that ends
in a member of a class ends, up to a renaming, in the word of an earlier entry, as rule K asks. The twenty
words of section 7 are the entries that are reached by steps; the members of the classes there are further
entries. For a configuration the list of K takes the place of Σ.

**The two comparisons that were missing.** The first version of this rule did not ask for the first half of 3
and for the second half of 4. Then it accepts false classes. Example: the path A–B–C–D with

    A: (1), (2), (3), B, (8);   B: A, (3), (4), C, (8);   C: B, (4), (5), D, (8);   D: C, (5), (6), (7), (8)

L′ = {A, B}, on its ring 8, 1, 2, 3, 4, C the word abcdad, C = d, D = a, with the sets b, c, d, a, bc, bcd,
bcd, a for the positions 1, …, 8. Every other check is passed. But position 8 has the letter a and is a
neighbour of D = a. The member bcdabcba lies in the largest consistent set of words that do not extend, so no
derivation can exclude it. `src/check_part_lemmas.py` refuses this class, and the test tries it.

## 6. General statements

In this section L is a part of a minimal counterexample T with the shape described, "κ" a ring colouring of L.
A position is *seen by* a vertex x of L if it contains a leaving edge at x. We use Theorem 1(2) in this form:
*if for every pattern of the change edges of κ (for one split) some allowed swap gives a word that is not in
S(L), then κ is not in S(L).* Two remarks help.

- **(B)** All positions in a block have the same type.
- **(N)** *Let R be an arc (a stretch of positions between two successive change edges). If the position
  before R and the position after R are in one block, then R is a block.* Proof: let e and f be the change
  edges at the two ends of R. If e were paired with another edge than f, this pair would separate the position
  before R from the one after R. So e is paired with f, and this pair separates R from everything else. ∎

**Theorem 4 (two adjacent vertices, the first of any degree).** Let L = {A, B}, and let κ have only the
colours a, b at the positions seen by A. Let v₁, v₂, … be the positions seen by B in order, starting from A.

1. If B has degree 5 and v₁, v₂, v₃, v₄ have four different colours, κ is not in S(L).
2. If B has degree 6, v₁ and v₅ have the same colour, and v₁, …, v₅ have all four colours, κ is not in S(L).

*Proof.* The first and the last vᵢ are also seen by A (the triangles at the edge AB), so they have colours a,
b. Successive leaving edges at B have the same inner end, so the step from one to the next is a change (Lemma
1), and the edges at B lead to successive positions. For 1 < i < last the edge from B to vᵢ has a change on
both sides, so the position vᵢ consists of this one edge, and it is not seen by A. The same holds for the
edges at A, which has at least four leaving edges, since all degrees in T are at least 5. So the first and the
last vᵢ are different positions, and v₁, v₂, … are all different.

(1) Rename so that v₁, v₂, v₃, v₄ = a, c, d, b. Split ad | bc.

- *v₃ is not in the block of v₁.* Swap this block. Its positions have colours a or d; the only position with
  colour d on the ring is v₃. So in the block a becomes d everywhere. Now A sees only a, b, d: put A = c. B
  sees d, c, d, b: put B = a. The new word extends.
- *v₃ is in the block of v₁.* By (N) {v₂} is a block. Swap it: v₂ becomes b. A sees a, b: put A = d. B sees a,
  b, d, b: put B = c. The new word extends.

(2) Rename so that v₁ = v₅ = a. Then v₂, v₃, v₄ are b, c, d in some order.

*First case: b is in the middle*, v₁, …, v₅ = a, c, b, d, a. Split ab | cd. The only positions with colours c,
d are v₂ and v₄. If they are in different blocks, {v₂} is a block; swap it, c becomes d. B sees a, d, b, d, a,
and A sees a, b: put B = c, A = d. If they are in one block, {v₃} is a block by (N); swap it, b becomes a. B
sees a, c, a, d, a, and A sees a, b: put B = b, A = c.

*Second case: b is at one end.* Up to the direction and the names c, d we have v₁, …, v₅ = a, c, d, b, a.
Split ad | bc. The only position with colour d is v₃, the only one with colour c is v₂.

- *v₃ is neither in the block of v₁ nor in that of v₅.* Swap the union of these two blocks. There a becomes d.
  A sees a, b, d: put A = c. B sees d, c, d, b, d: put B = a.
- *v₃ is in the block of v₁ or of v₅.* By (N) {v₂} or {v₄} is a block. So the block of v₄ does not contain v₂.
  Swap the block of v₄: there b becomes c. A sees a, b, c: put A = d. B sees a, c, d, c, a: put B = b.

In every case the new word extends, so it is not in S(L). ∎

*The words.* The positions seen by A follow one another, so their colours alternate. For B of degree 5 such
words exist exactly if the degree d of A is odd, and up to direction and renaming there is one for each d:
(ab)…(ab) a c d b with (d−3)/2 pairs ab, that is abacdb, ababacdb, abababacdb for d = 5, 7, 9. For B of degree
6 they exist exactly if d is even. For each d there are then three up to renaming (the other colour of A
stands in the middle of v₂, v₃, v₄ or at one of the two ends), and two if the direction is ignored as well,
since the two ends are mirror images. For d = 6 these two are ababcadb and ababacdb; the third word is
ababcdab.

**Theorem 5 (a triangle).** Let L = {A, B, C} with A, B, C joined to each other, A of degree 6, C of degree 5
and B of any degree, with the neighbours in order

    A: B, t, r, r′, s, C      C: A, s, q, p, B      (the positions seen by B go from p to t)

Let κ have only the colours a, c at the positions seen by B, and t = p = c, s = d, q = b. If (r, r′) = (b, a)
or (r, r′) = (a, b), then κ is not in S(L).

*Proof.* Below, Theorem 2 is used with the part {B, C}. *It is a part:* it is connected, and A, the vertex
left out, has a neighbour in the connected graph H_L. So H_L together with A is connected, and Lemma 2
applies. The same reason serves for {P, M} in Theorem 6 and for the table in section 7, since every vertex
left out there has a leaving edge.

*First* (r, r′) = (b, a). Split ac | bd. The positions with colours b, d are r, s, q, and s, q are successive,
so they are in one block.

- *r is not in the block of s.* Then {r} is a block. Swap it: r = d. Put A = b, B = d, C = a. A sees d, c, d,
  a, d, a; C sees b, d, b, c, d; B sees b, a and positions with a, c. The word extends.
- *r is in the block of s.* By (N) {r′} is a block. Swap it: r′ = c. Now use Theorem 2 with the smaller part
  {B, C} and A = a. A sees c, b, c, d, which is allowed. On the ring of {B, C} the positions seen by B are A =
  a and those with a, c. C sees, in order from B, p, q, s, A = c, b, d, a, four different colours. By Theorem
  4(1), with B, C in the place of A, B, this word is not in S({B, C}). So the new word is not in S(L).

*Second* (r, r′) = (a, b). Split ab | cd.

- *t is not in the block of s.* Swap the block of t: there c becomes d, since s is the only position with
  colour d. Now t = d, and p is c or d. Put A = c, B = b, C = a. A sees b, d, a, b, d, a; C sees c, d, b, p,
  b; B sees c, a and positions with a, c, d. The word extends.
- *t is in the block of s.* By (N) {r, r′} is a block. Swap it: (r, r′) = (b, a). This is the first case. ∎

The colours at the positions seen by B alternate from c to c, so such words exist exactly if the degree of B
is odd. For degrees 6, 5, 5 they are abcacbd and abcbcad up to renaming and direction.

**Theorem 6 (a path).** Let L = {P, M, Q}, P joined to M and M to Q, P and Q not joined, M and Q of degree 5
and P of any degree, with the neighbours in order

    M: P, s₁, s₂, Q, s₃      Q: M, s₂, q₁, q₂, s₃      (the positions seen by P go from s₃ to s₁)

Let κ have only the colours a, b at the positions seen by P, and (s₁, s₂, q₁, q₂, s₃) = (a, c, a, d, b). Then
κ is not in S(L).

*Proof.* Split ab | cd. The only positions with colours c, d are s₂ and q₂.

- *They are in different blocks.* Then {s₂} is a block. Swap it: s₂ = d. Use Theorem 2 with {P, M}, which is a
  part for the reason given in Theorem 5, and Q = c, which is allowed, since Q sees d, a, d, b. P sees a, b; M
  sees, in order from P, a, d, c, b, four different colours. By Theorem 4(1) the new word is not in S(L).
- *They are in one block.* By (N) {q₁} is a block. Swap it: q₁ = b. Put Q = a, M = d, P = c. Q sees d, c, b,
  d, b; M sees c, a, c, a, b; P sees d and positions with a, b. The word extends. ∎

Such words exist exactly if the degree of P is odd: abacadb for degrees 5, 5, 5, ababacadb for 7, 5, 5.

**Theorem 7 (a vertex of degree 6 next to a two-coloured set).** Let L consist of a vertex P of degree 6 and a
non-empty set W, such that P has exactly one neighbour M in W and the vertices of W can be coloured with two
colours so that neighbours differ. Let κ have only the colours b, d at the positions seen by vertices of W,
and at the five positions x₀, …, x₄ seen by P, in order from M, the colours d, a, b, c, d or d, c, b, a, d.
Then κ is not in S(L).

*Proof.* Exchanging the names a and c we may assume d, a, b, c, d. Split ac | bd. M is the only neighbour of P
in L, so P has five successive leaving edges, and as in Theorem 4 each of the positions x₁, x₂, x₃ consists of
one edge at P and is not seen by W; for this split each of them is an arc. The only positions with colours a,
c are x₁ and x₃.

- *They are in different blocks.* Then {x₁} is a block. Swap it: x₁ = c. Put P = a and colour W with a, c such
  that M = c. P sees c, d, c, b, c, d. The positions seen by W still have b, d.
- *They are in one block.* By (N) {x₂} is a block. Swap it: x₂ = d. Put P = b and colour W with a, c in any
  way. P sees M (a or c) and d, a, d, c, d. The positions seen by W still have b, d.

In both cases the new word extends. ∎

W may have any size and any degrees. For W = {A} this is the first case of Theorem 4(2).

**What was tested.** `src/test_part_lemmas.py` takes every split named in the proofs and *every* pattern, for
Theorems 4, 5, 6 with every degree 5, …, 11 of the free vertex, and for Theorem 7 with W one vertex or two
joined vertices, each degree 5, …, 11, ring at most 14, in all positions: no exception.

**What is not true or not known.** For two adjacent vertices of degrees (5, 5), (5, 6), (5, 7), (5, 8), (6,
6), (6, 7) and (7, 7) the test also shows that Kempe steps *on this ring* exclude nothing but the words of
Theorem 4; a separate program, not in the repository†, found the same for all 21 pairs with one degree at most
8, the other at most 11 and ring at most 14. The statement of Theorem 5 does not go over to a free degree of
A: for degrees d, 5, 5 with d = 8, …, 11 the same program† found no word beyond Theorem 4. A larger ring
around the part may exclude more words. A common generalization of Theorems 4 and 7 was tried on paper and not
found.

## 7. The library

Twenty lemmas about nine shapes. They were chosen by a greedy search from 1,936 words† for which short proofs
had been found, so that together they save much work, and so that every lemma that a proof needs is in the
library. Twelve of the twenty follow at once from a general statement of section 6, after the other vertices
of the part have been coloured (Theorem 2). The program finds this table:

| Lemma | Word | Degrees | Follows from |
|---|---|---|---|
| S1.1 | ababacdb | 7, 5 | Theorem 4 for A, B |
| S2.1 | ababcadb | 6, 6 | Theorem 4 for A, B |
| S2.2 | ababacdb | 6, 6 | Theorem 4 for A, B |
| S3.1 | abacdb | 5, 5 | Theorem 4 for A, B |
| S4.1 | abcdbdbd | 6, 5, 5 | Theorem 7 for A, B, C |
| S5.1 | abcdadbd | 7, 5, 5 | – |
| S5.2 | abcdbdad | 7, 5, 5 | – |
| S5.3 | abcdadcd | 7, 5, 5 | – |
| S5.4 | abcdcdad | 7, 5, 5 | – |
| S6.1 | ababcdab | 5, 6, 5 | – |
| S7.1 | ababcbc | 5, 5, 5 | Theorem 4 for B, C; A = d |
| S7.2 | abacadb | 5, 5, 5 | Theorem 6 for A, B, C |
| S8.1 | ababcdc | 6, 5, 5 | Theorem 4 for B, C; A = d |
| S8.2 | abacabd | 6, 5, 5 | Theorem 4 for B, C; A = c |
| S8.3 | abcacbd | 6, 5, 5 | Theorem 5 for A, B, C |
| S8.4 | abcbcad | 6, 5, 5 | Theorem 5 for A, B, C |
| S9.1 | abcacad | 6, 5, 5, 5 | Theorem 7 for A, B, D; C = c |
| S9.2 | abcadad | 6, 5, 5, 5 | – |
| S9.3 | ababcdb | 6, 5, 5, 5 | – |
| S9.4 | ababcab | 6, 5, 5, 5 | – |

All twenty are also proved one by one, by classes and swaps. These are the proofs that are counted and that
the checker reads (`results/part_lemmas/library.txt`). *Notation.* (1), (2), … are the positions of the ring.
*Edge i* is the pair of positions (i, i+1), and the last edge joins the last position and the first; "change
edges 1, 2, 5" are the pairs (1, 2), (2, 3), (5, 6). "4–5 (at 5): abacab = cdcacd in C1" means: the swap with
the end edges 4 and 5 is made at position 5 and gives abacab; renamed this is cdcacd, and each letter is in
its set of class C1. "Read by σ2": the word is read in the order given for the symmetry σ2. *Check σ2 itself:*
put the images of the vertices and of the positions into every list of neighbours; it must become the list of
the image, begun at another place, all in the same direction or all reversed. "Window", "Fan" and "Cases" say
why every pattern allows one of the swaps (`notes/merge-chains-proofs.md`, "When the swaps listed are
enough"). In "Cases: 5–2, 1–6 → 1–2 + 5–6; …" the pairs before an arrow are change edges that the pattern
joins, and after it stands a listed swap that every pattern with these pairs allows; the first pairs of all
cases start from the same change edge, here 5, and all its possible partners occur.

#### Shape S1, degrees 7, 5

Neighbours: A: (1), (2), (3), (4), (5), B, (8); B: A, (5), (6), (7), (8).

Impossible on the ring: **S1.1** ababacdb. (Lemma S1.n is step Kn.)

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b | bcd | bcd | bcd | bcd | cd | acd | acd | cd |

**K1. ababacdb**, split ad | bc, change edges 1, 2, 3, 4, 5, 6, 7, 8. Window 4, 5, 6, 7, 8.

- 4–5 (at 5): ababdcdb = bcbcdadc in C1
- 5–6 (at 6): abababdb = cdcdcdad in C1
- 6–7 (at 7): ababacab = cdcdcacd in C1
- 7–8 (at 8): ababacdc = cbcbcdad in C1

#### Shape S2, degrees 6, 6

Neighbours: A: (1), (2), (3), (4), B, (8); B: A, (4), (5), (6), (7), (8).

Impossible on the ring: **S2.1** ababcadb; **S2.2** ababacdb. (Lemma S2.n is step Kn.)

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b | bcd | bcd | bcd | cd | acd | acd | acd | cd |

**K1. ababcadb**, split ab | cd, change edges 4, 5, 6, 7. Window 7, 4, 5.

- 4–7 (at 5, 6, 7): ababdbcb = bcbcdcac in C1
- 4–5 (at 5): ababdadb = cdcdacad in C1

**K2. ababacdb**, split ad | bc, change edges 1, 2, 3, 4, 5, 6, 7, 8. Cases: 5–2, 1–6 → 1–2 + 5–6; 5–2, 1–8, 3–4, 6–7 → 6–7; 5–4 → 4–5; 5–6 → 5–6; 5–8, 6–7 → 6–7.

- 5–6 (at 6): abababdb = cdcdcdad in C1
- 6–7 (at 7): ababacab = cdcdcacd in C1
- 4–5 (at 5): ababdcdb = bcbcdadc in C1
- 1–2 + 5–6 (at 2, 6): acababdb = cbcdcdad in C1

#### Shape S3, degrees 5, 5

Neighbours: A: (1), (2), (3), B, (6); B: A, (3), (4), (5), (6).

Impossible on the ring: **S3.1** abacdb. (Lemma S3.n is step Kn.)

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b | bcd | bcd | cd | acd | acd | cd |

**K1. abacdb**, split ad | bc, change edges 1, 2, 3, 4, 5, 6. Window 2, 3, 4, 5.

- 2–3 (at 3): abdcdb = bcdadc in C1
- 3–4 (at 4): ababdb = cdcdad in C1
- 4–5 (at 5): abacab = cdcacd in C1

#### Shape S4, degrees 6, 5, 5

Neighbours: A: (1), (2), (3), (4), B, (8); B: A, (4), (5), C, (8); C: B, (5), (6), (7), (8).

Impossible on the ring: **S4.1** abcdbdbd. (Lemma S4.n is step Kn.)

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b, C=a | bcd | bcd | bcd | cd | cd | bcd | bcd | cd |
| C2 | A=a, B=b, C=c | bcd | bcd | bcd | cd | ad | abd | abd | d |

**K1. abcdbdbd**, split ac | bd, change edges 1, 2, 3, 8. Window 8, 1, 2.

- 1–8 (at 2, 3, 4, 5, 6, 7, 8): adabdbdb = bdbcdcdc in C1
- 1–2 (at 2): adcdbdbd = bdcdadad in C2

#### Shape S5, degrees 7, 5, 5

Neighbours: A: (1), (2), (3), (4), B, C, (8); B: A, (4), (5), (6), C; C: A, B, (6), (7), (8).

Impossible on the ring: **S5.1** abcdadbd; **S5.2** abcdbdad; **S5.3** abcdadcd; **S5.4** abcdcdad. (Lemma S5.n is step Kn.)

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b, C=c | bcd | bcd | bcd | cd | acd | ad | abd | bd |

**K1. abcdadbd**, split ac | bd, change edges 1, 2, 3, 4, 5, 8. Window 8, 1, 2, 3.

- 1–8 (at 2, 3, 4, 5, 6, 7, 8): adabcbdb = cbcdadbd in C1
- 1–2 (at 2): adcdadbd = cdbdcdad in C1
- 2–3 (at 3): abadadbd = cbcdcdbd in C1

**K2. abcdbdad**, split ac | bd, change edges 1, 2, 3, 6, 7, 8. Window 8, 1, 2, 3.

- 1–8 (at 2, 3, 4, 5, 6, 7, 8): adabdbcb = bcbdcdad in C1
- 1–2 (at 2): adcdbdad = bdcdadbd in C1
- 2–3 (at 3): abadbdad = bcbdcdbd in C1

**K3. abcdadcd**, split ac | bd, change edges 1, 2, 3, 4, 5, 6, 7, 8. Cases: 1–2 → 1–2; 1–4, 2–3 → 2–3; 1–6 → 1–6; 1–8 → 1–8.

- 1–2 (at 2): adcdadcd = cdbdcdbd in C1
- 2–3 (at 3): abadadcd = cbcdcdad in C1
- 1–6 (at 2, 3, 4, 5, 6): adabcbcd = cbcdadab in C1
- 1–8 (at 2, 3, 4, 5, 6, 7, 8): adabcbab = bcbdadbd in C1

**K4. abcdcdad**, split ac | bd, change edges 1, 2, 3, 4, 5, 6, 7, 8. Cases: 1–2 → 1–2; 1–4, 2–3 → 2–3; 1–6, 2–3 → 2–3; 1–6, 2–5 → 1–2 + 5–6; 1–8 → 1–8.

- 1–2 (at 2): adcdcdad = bdcdcdbd in C1
- 2–3 (at 3): abadcdad = bcbdadbd in C1
- 1–8 (at 2, 3, 4, 5, 6, 7, 8): adababcb = cbcdcdad in C1
- 1–2 + 5–6 (at 2, 6): adcdcbad = bdcdcabd in C1

#### Shape S6, degrees 5, 6, 5

Neighbours: A: (1), (2), (3), B, (8); B: A, (3), (4), C, (7), (8); C: B, (4), (5), (6), (7).

Impossible on the ring: **S6.1** ababcdab. (Lemma S6.n is step Kn.)

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b, C=a | bcd | bcd | cd | cd | bcd | bcd | cd | cd |
| C2 | A=a, B=b, C=c | bcd | bcd | cd | ad | abd | abd | ad | cd |

**K1. ababcdab**, split ac | bd, change edges 1, 2, 3, 4, 5, 6, 7, 8. Window 3, 4, 5, 6, 7.

- 3–4 (at 4): abadcdab = dcdabadc in C2
- 4–5 (at 5): ababadab = cdcdcbcd in C1
- 5–6 (at 6): ababcbab = cdcdbdcd in C1
- 6–7 (at 7): ababcdcb = cdcdabad in C2

#### Shape S7, degrees 5, 5, 5

Neighbours: A: (1), (2), (3), B, (7); B: A, (3), (4), C, (7); C: B, (4), (5), (6), (7).

Impossible on the ring: **S7.1** ababcbc; **S7.2** abacadb. (Lemma S7.n is step Kn.)

- σ2: read the ring as 6, 5, 4, 3, 2, 1, 7; the vertices A, B, C go to C, B, A

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b, C=a | bcd | bcd | cd | cd | bcd | bcd | cd |
| C2 | A=a, B=b, C=c | bcd | bcd | cd | ad | abd | abd | d |

**K1. ababcbc**, split ac | bd, change edges 1, 2, 3, 4, 5, 6. Window 6, 1, 2, 3.

- 1–6 (at 2, 3, 4, 5, 6): adcdadc = bdcdbdc in C1
- 1–2 (at 2): adabcbc = cbcadad in C2
- 2–3 (at 3): abcbcbc = bcdcdcd in C1

**K2. abacadb**, split ab | cd, change edges 3, 4, 5, 6. Window 6, 3, 4.

- 3–6 (at 4, 5, 6): abadbcb = cdcadbd in C2
- 3–4 (at 4): abadadb, read by σ2 dadabab = ababcbc, which is K1

#### Shape S8, degrees 6, 5, 5

Neighbours: A: (1), (2), (3), B, C, (7); B: A, (3), (4), (5), C; C: A, B, (5), (6), (7).

Impossible on the ring: **S8.1** ababcdc; **S8.2** abacabd; **S8.3** abcacbd; **S8.4** abcbcad. (Lemma S8.n is step Kn.)

- σ2: read the ring as 2, 1, 7, 6, 5, 4, 3; the vertices A, B, C go to A, C, B

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b, C=c | bcd | bcd | cd | acd | ad | abd | bd |

**K1. ababcdc**, split ac | bd, change edges 1, 2, 3, 4, 5, 6. Window 1, 2, 3, 4.

- 1–2 (at 2): adabcdc = cbcadbd in C1
- 2–3 (at 3): abcbcdc = bcdcdad in C1
- 3–4 (at 4): abadcdc = cbcadad in C1

**K2. abacabd**, split ad | bc, change edges 1, 2, 3, 4, 5, 6. Window 5, 6, 1, 2.

- 5–6 (at 6): abacacd = dcdadab in C1
- 1–6 (at 2, 3, 4, 5, 6): acdbdcd = cbdadbd in C1
- 1–2 (at 2): acacabd = dcdcdab in C1

**K3. abcacbd**, split ac | bd, change edges 1, 2, 5, 7. Window 7, 1, 2.

- 1–7 (at 2, 3, 4, 5, 6, 7): adacadb = abacabd, which is K2
- 1–2 (at 2): adcacbd = cbdcdab in C1

**K4. abcbcad**, split ac | bd, change edges 1, 2, 3, 4, 6, 7. Window 7, 1, 2, 3.

- 1–7 (at 2, 3, 4, 5, 6, 7): adadacb = dcdcdab in C1
- 1–2 (at 2): adcbcad, read by σ2 dadacbc = ababcdc, which is K1
- 2–3 (at 3): ababcad = dcdcadb in C1

#### Shape S9, degrees 6, 5, 5, 5

Neighbours: A: (1), (2), (3), B, C, (7); B: A, (3), (4), D, C; C: A, B, D, (6), (7); D: B, (4), (5), (6), C.

Impossible on the ring: **S9.1** abcacad; **S9.2** abcadad; **S9.3** ababcdb; **S9.4** ababcab. (Lemma S9.n is step Kn.)

- σ2: read the ring as 2, 1, 7, 6, 5, 4, 3; the vertices A, B, C, D go to A, C, B, D

| Class | Colours | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| C1 | A=a, B=b, C=c, D=a | bcd | bcd | cd | cd | bcd | bd | bd |
| C2 | A=a, B=b, C=c, D=d | bcd | bcd | cd | ac | abc | ab | bd |

**K1. abcacad**, split ac | bd, change edges 1, 2, 6, 7. Window 7, 1, 2.

- 1–7 (at 2, 3, 4, 5, 6, 7): adacacb = cdcacab in C2
- 1–2 (at 2): adcacad = dbcdcdb in C1

**K2. abcadad**, split ab | cd, change edges 2, 3, 4, 5, 6, 7. Cases: 2–3, 4–5 → 4–5; 2–3, 4–7 → 4–7; 2–5 → 2–5; 2–7 → 2–7.

- 4–7 (at 5, 6, 7): abcacbc = cbdcdbd in C1
- 2–5 (at 3, 4, 5): abdbcad = bcdcabd in C2
- 2–7 (at 3, 4, 5, 6, 7): abdbcbc, read by σ2 bacbcbd = abcacad, which is K1
- 4–5 (at 5): abcacad, which is K1

**K3. ababcdb**, split ac | bd, change edges 1, 2, 3, 4, 5, 7. Fan at 4.

- 4–5 (at 5): ababadb = cdcdcbd in C1
- 1–4 (at 2, 3, 4): adcdcdb, read by σ2 dabdcdc = abcadad, which is K2
- 3–4 (at 4): abadcdb = cdcabad in C2

**K4. ababcab**, split ac | bd, change edges 1, 2, 3, 4, 6, 7. Window 2, 3, 4, 6.

- 2–3 (at 3): abcbcab = bdcdcbd in C1
- 3–4 (at 4): abadcab, read by σ2 babacda = ababcdb, which is K3
- 4–6 (at 5, 6): ababacb = cdcdcbd in C1

## 8. One configuration worked in full: configuration 2

This proof is short because the lemma does all the Kempe steps. It shows the checks of classes, of a lemma and
of a merge. It has no Kempe step on the ring of K itself: such steps, a fan, a list of cases and words read by
a symmetry are in the short proof of configuration 5 in `notes/part-lemmas-proofs.md`, and a contract is in
that of configuration 4. Nor does it show how much is saved: without lemmas the same search found a proof with
13 lines and 123 comparisons (here 12 and 136, the reducer not counted).

Ring 1, …, 7; K = {8, …, 11}, numbered as in `data/rsst/unavoidable.conf`.

| Vertex of K | Degree | Neighbours, in order around it |
|---|---|---|
| 8 | 6 | 2, 3, 9, 10, 11, 1 |
| 9 | 5 | 3, 4, 5, 10, 8 |
| 10 | 5 | 9, 5, 6, 11, 8 |
| 11 | 5 | 10, 6, 7, 1, 8 |

**The merge.** τ merges the ring vertices {1, 3}, {4, 7}.

The rules C1, C3 and C4, what is counted on each side of a path and why one or two are needed, are explained
in `notes/merge-chains-proofs.md`, "When a merge is safe", and proved in L004. In short: if the merge were not
safe, the path would give a circuit of T of the length named, and T has none of length 3 or 4 with a vertex on
each side and none of length 5 with two on each side.

*τ is safe* (Lemma C of L004): C4 for two ring vertices in one block, C1 or C3 for two in different blocks.

- 1 and 3 (same block), C4: path 1, 8, 3 (2 edges, so a circuit of length 3; 1 needed on each side).
  - One side: ring vertex 2 (joined to 8; different from 1 by C1 through 8; different from 3 by C1 through 8).
  - Other side: vertex 9 of K.
- 4 and 7 (same block), C4: path 4, 9, 10, 11, 7 (4 edges, so a circuit of length 5; 2 needed on each side).
  - One side: ring vertex 5 (joined to 9; different from 4 by C1 through 9; different from 7 by C3, see (i)) and ring vertex 6 (joined to 10; different from 4 by C3, see (ii); different from 7 by C1 through 11); these two ring vertices are different by C1 through 10.
  - Other side: vertex 8 of K and ring vertex 1 (joined to 11; different from 4 by C3, see (iii); different from 7 by C1 through 11).
  - (i) 5 and 7, C3: path 5, 10, 11, 7 (3 edges, so a circuit of length 3; 1 needed on each side).
    - One side: ring vertex 6 (joined to 10; different from 5 by C1 through 10).
    - Other side: vertex 8 of K.
  - (ii) 6 and 4, C3: path 6, 10, 9, 4 (3 edges, so a circuit of length 3; 1 needed on each side).
    - One side: ring vertex 5 (joined to 10; different from 6 by C1 through 10).
    - Other side: vertex 8 of K.
  - (iii) 1 and 4, C3: path 1, 8, 9, 4 (3 edges, so a circuit of length 3; 1 needed on each side).
    - One side: ring vertex 2 (joined to 8; different from 1 by C1 through 8).
    - Other side: vertex 10 of K.
- 1 and 4 (different blocks), C3: path 1, 8, 9, 4 (3 edges, so a circuit of length 3; 1 needed on each side).
  - One side: ring vertex 2 (joined to 8; different from 1 by C1 through 8).
  - Other side: vertex 10 of K.
- 1 and 7 (different blocks): C1 through 11.
- 3 and 4 (different blocks): C1 through 9.
- 3 and 7 (different blocks), C3: path 3, 8, 11, 7 (3 edges, so a circuit of length 3; 1 needed on each side).
  - One side: vertex 9 of K.
  - Other side: ring vertex 1 (joined to 8; different from 3 by C1 through 8).

| Path | Ring vertices on one side | On the other | Vertices of K counted, with a way to the ring |
|---|---|---|---|
| 1, 8, 3 | 2 | 4, 5, 6, 7 | 9–4 |
| 4, 9, 10, 11, 7 | 5, 6 | 1, 2, 3 | 8–1 |
| 5, 10, 11, 7 | 6 | 1, 2, 3, 4 | 8–1 |
| 6, 10, 9, 4 | 7, 1, 2, 3 | 5 | 8–1 |
| 1, 8, 9, 4 | 2, 3 | 5, 6, 7 | 10–5 |
| 3, 8, 11, 7 | 4, 5, 6 | 1, 2 | 9–4 |

In the last column "9–4" says: vertex 9 is joined to ring vertex 4. This is a way from 9 to the ring that
avoids the path, so 9 lies on the side of 4.

**Allowed colourings:** 9. None is missing: circuits of lengths 2, 2, 3, product 54, 54/6 = 9.

**Lemmas used:** S3.1.

**Classes and steps.**

- σ2: read the ring as 3, 2, 1, 7, 6, 5, 4; the vertices 8, 9, 10, 11 go to 8, 11, 10, 9

| Class | Colours | Lemma | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|---|
| C1 | 8=a, 9=b, 10=c, 11=b |  | cd | bcd | cd | acd | ad | ad | acd |
| C2 | 8=d, 11=c | S3.1, A = 10, B = 9; ring 6, 11, 8, 3, 4, 5: dcdabc | ab | abc | a | b | c | d | abd |
| C3 | 8=b, 11=d | S3.1, A = 9, B = 10; ring 3, 4, 5, 6, 11, 8: abacdb | ac | acd | a | b | a | c | abc |

**The allowed colourings.**

| Word | Settled | Symmetric to it | Word | Settled | Symmetric to it |
|---|---|---|---|---|---|
| ababacb | = dcdcdac in C1 | ababcab (σ2) | ababcdb | in C2 |  |
| abacabc | = acabacb in C3 | abacbac (σ2) | abacadc | = dbdcdac in C1 | abacdac (σ2) |
| abacbdc | = acabcdb in C2 | abacdbc (σ2) |  |  |  |

So no allowed colouring is in S(K), and configuration 2 does not appear in T, given the drafts named above. ∎

Lines: 3 classes, 0 swaps, 5 allowed colourings, 4 in the lemmas used, together 12; with 9 that justify the reducer 21. Comparisons: 136, without the reducer: 103 here and 33 in the lemmas used.

**The checks, one of each kind.**

- *The lemma S3.1* (section 7). A = a sees (1), (2), (3), (6), and B = b sees (3), (4), (5), (6). So (1), (2)
  may be b, c, d; (3), (6) c or d; (4), (5) a, c, d. These are the sets of C1 there. In abacdb with the split
  ad | bc the pairs alternate, so all six pairs of neighbouring positions are change edges, k = 3. The three
  swaps 2–3, 3–4, 4–5 form a window of four neighbouring change edges, and three swaps of this kind are
  enough. The swap 3–4 changes position 4 from c to b and gives ababdb; with a, b, d renamed c, d, a this is
  cdcdad, and the letters are in bcd, bcd, cd, acd, acd, cd.
- *Class C1 of the configuration* (kind E). Neighbours in K are 8–9, 8–10, 8–11, 9–10, 10–11; their colours
  differ. Ring vertex 1 is joined to 8 = a and 11 = b, so c, d are left; ring vertex 2 only to 8 = a, so b, c,
  d; and so on.
- *Class C2* (kind X). The part is {9, 10}, two neighbours of degree 5. (i) With A = 10, B = 9 and the ring 6,
  11, 8, 3, 4, 5 the list of A in the lemma, (1), (2), (3), B, (6), becomes 6, 11, 8, 9, 5. This is the list
  of 10 in the table, 9, 5, 6, 11, 8, begun at another place. The list of B, A, (3), (4), (5), (6), becomes
  10, 8, 3, 4, 5, the list of 9. Both in the same direction. (ii) The word dcdabc becomes abacdb if d, c, a, b
  are renamed a, b, c, d. (iii) 11 and 8 are vertices of K on this ring: 11 = c and 8 = d, as in the word.
  (iv) 8 = d and 11 = c differ; 8 is joined to ring vertex 3, whose fixed letter is a; 11 is joined to 6,
  whose fixed letter is d. (v) Ring vertex 1 is joined to 8 and 11, so a, b are left; 2 only to 8, so a, b, c;
  7 only to 11, so a, b, d.
- *An allowed colouring.* abacabc, renamed acabacb: the letters are in the sets ac, acd, a, b, a, c, abc of
  C3.
- *Symmetry.* K has the symmetry σ2 that reads the ring as 3, 2, 1, 7, 6, 5, 4 and exchanges the vertices 9
  and 11. For instance the list of 9, that is 3, 4, 5, 10, 8, becomes 1, 7, 6, 10, 8, and this is the list of
  11 reversed; so it is for all four lists. It carries ababacb to ababcab, so only one of the two is listed.
  (Both are allowed here.)
- *The list is complete.* The merge turns the ring into circuits of lengths 2, 2 and 3; 3 · 3 · 6 = 54. So
  there are 4 · 54 colourings of the merged ring, 4 for the vertex where one starts. A circuit of odd length
  needs a third colour, so each of them uses at least three colours, and each word stands for 24 of them; this
  is why 54 is divided by 6. (If all lengths are even, there is also one word with two colours, which stands
  for 12, and the number is (product + 3)/6.) How the circuits are found, and the proof of the count, are in
  `notes/merge-chains-proofs.md`, "Why the list of allowed colourings is complete".
- *The number 136.* By the rule in section 9: class C1 has 16 edges with an end in K. C2 and C3 have 10 edges
  with an end in the two coloured vertices and a ring of 6, so 16 each, and for the shape 5 + 5 = 10 each. The
  five allowed words take 7 each. Together 16 + 32 + 20 + 35 = 103. The lemma takes 9 edges for its class, 6
  for finding the change edges and 3 · 6 for the swaps, together 33.

## 9. Numbers

264 configurations were run: all 126 of rings 7 to 11, and the 138 of ring 12 whose older proof uses a merge.
The 37 of ring 12 with a contract were not run, and ring 13 was not run with a fixed library. Five kinds of
proofs are compared: the *older* ones (merge or contract, then Kempe steps on the ring of K only; for each
configuration the shortest of those at hand: those behind L007, among them all of `results/merge_chains/`, and
some found later); a *control* with the same search program and the same time but without lemmas (12 seconds a
configuration, 26 at ring 12), which has also symmetries and classes; and proofs with fixed libraries of 10,
20 and 40 lemmas (37, 74 and 157 lines). The libraries of 10, 20, 40 are contained in each other.

*A correction.* The first version of this table left out the certificates of `results/merge_chains/` and a
later set of the same kind among the older proofs. For the configurations 26, 109, 117, 328 and 334 these are
shorter, by 53 lines together of 158,150. The percentages did not change. For the older proofs the colourings
of K are those that the search listed or, where none were listed, those of a greedy choice; for no proof with
a list did the greedy choice need fewer. That no shorter older proof or choice exists is not claimed.

*Lines*: one for each class (older proofs: for each colouring of K), each allowed word and each swap. In the
new proofs words that a symmetry carries into each other count once. The lemmas that a proof needs are counted
in every proof again. *Comparisons* are of two colours or two neighbours. They are counted by this rule, the
same for all kinds:

- a class E: the edges with an end in the piece (K, or the shape);
- a class X: the edges with an end in a coloured vertex, and the number of positions of the ring of the part;
  and for each place where a part is used (a part with its ring and its shape), once, the sum of the degrees
  in the part;
- a step: the length of the ring, to find the change edges;
- a swap or an allowed word: the length of the ring, twice if a symmetry is used;
- each symmetry used in this way, once: the sum of the degrees of the piece. (Symmetries that only name the
  words in the column "Symmetric to it" are not counted.)

The classes and steps of the lemmas that a proof needs are added. *Reducer lines* justify the merge or the
contract, counted as in `results/merge_chains.csv`.

| All 264, without reducer lines | lines, sum | median | comparisons, sum | median | at most 100 / 128 / 200 / 300 lines |
|---|---|---|---|---|---|
| older proofs | 158,097 | 481.5 | 2,317,496 | 7,281 | 15 / 22 / 46 / 71 |
| no lemmas (control) | 150,431 | 455 | 2,253,971 | 6,972.5 | 22 / 30 / 51 / 81 |
| 10 lemmas | 123,983 | 369 | 1,952,697 | 5,752 | 26 / 38 / 69 / 102 |
| 20 lemmas | 121,221 | 360 | 1,918,370 | 5,764.5 | 27 / 37 / 70 / 106 |
| 40 lemmas | 121,210 | 366 | 1,927,788 | 5,832 | 23 / 35 / 66 / 104 |

| All, with reducer lines | lines, sum | median | at most 100 / 128 / 200 / 300 lines |
|---|---|---|---|
| older proofs | 168,427 | 514 | 14 / 20 / 40 / 67 |
| 20 lemmas | 131,763 | 382 | 20 / 30 / 60 / 95 |

| Ring | configurations | lines, sum: older / control / 20 lemmas | median | comparisons, sum | median |
|---|---|---|---|---|---|
| 7 | 1 | 20 / 13 / 12 | 20 / 13 / 12 | 179 / 123 / 136 | 179 / 123 / 136 |
| 8 | 5 | 206 / 151 / 205 | 47 / 28 / 46 | 2,286 / 2,030 / 2,824 | 474 / 323 / 628 |
| 9 | 8 | 642 / 520 / 523 | 80 / 60 / 61 | 7,641 / 6,939 / 7,497 | 999 / 797 / 832 |
| 10 | 31 | 6,942 / 5,663 / 4,982 | 185 / 153 / 135 | 89,394 / 80,126 / 73,831 | 2,380 / 2,244 / 2,119 |
| 11 | 81 | 36,117 / 33,266 / 28,414 | 361 / 337 / 283 | 497,046 / 471,154 / 422,540 | 5,061 / 4,858 / 4,232 |
| 12 | 138 | 114,170 / 110,818 / 87,085 | 789 / 763.5 / 551 | 1,720,950 / 1,693,599 / 1,411,542 | 11,839.5 / 11,689.5 / 9,191.5 |

The library itself has 74 lines and 861 comparisons. Printed once for all 264 proofs, it brings the sums to 115,289 lines and 1,851,773 comparisons. With the lemmas copied, 8 proofs have more lines than the older one and 22 more comparisons.

- **Most of the gain comes from ten lemmas**, and more than twenty do not help a proof that has to print its
  lemmas.
- **For small rings the lemmas do not help**: for rings 7 to 9 together the control has fewer lines and fewer
  comparisons.
- **Large proofs stay large.** One proof of ring 12 has at most 128 lines. With the reducer lines, 30 proofs
  of all rings have at most 128 lines; they are printed in `notes/part-lemmas-proofs.md`.
- Comparisons fall less than lines. By the counting rule a class with a lemma costs more to check than an
  ordinary line; how much of the difference this explains was not measured.
- *Not counted:* why the swaps listed are enough, that the list of allowed words is complete, and the
  comparisons for the reducer.
- The choice of the lemmas is greedy, and every search was limited by time. Other libraries of the same size
  may do better.

`results/part_lemmas/` has the library of 20 and the 106 proofs with at most 300 lines (reducer lines not
counted); `results/part_lemmas.csv` has a row for each of the 264. The other proofs, and those with 0, 10 and
40 lemmas, are kept outside the repository†. All 1,056 proofs were accepted by `src/check_part_lemmas.py` on
2026-12-24, and the older ones by `src/check_merge_chains.py`†; without those files only the rows of the 106
can be checked again. (The fingerprints in the table allow it for the other 158 proofs with 20 lemmas if the
files are supplied.)

*Shorter proofs.* A longer search took the 143 configurations whose best proof known had at most 400 lines, the
lines that justify the merge or contract included. Its results are in `results/part_lemmas_shorter/`: 137 proofs
with the library of 20, and 6 that are shorter with one of 40. They are not mixed into the table above, because
that table compares libraries under equal conditions. Proofs with at most 128 lines: 34 (before 32); at most 200:
66 (61); at most 300: 103 (97). All 143 together: 31,109 lines (32,000). The earlier numbers of configurations 1
and 396 were counted by another rule; for 396 the new number is the larger one. Trying longer single runs, on five
configurations, gained almost nothing; other weights in the search and a smaller choice of lemmas gained more†.
That a proof is the shortest is claimed nowhere.

## 10. What failed

† All numbers in this section come from scratch programs that are not in the repository. "Not found" does not
mean "does not exist".

- **Schematic Kempe steps.** The first idea was to give a step for a whole class of words at once, with sets
  of letters at some positions. The rule is sound, but the steps found settle 1.03 to 1.15 words each on
  average (rings 8 to 10; search output). The same free letters have to survive in the results of all k swaps,
  and a colouring of K leaves 2 or 3 of the 4 colours at a ring vertex, so hardly anything stays free.
- **Lemmas made for each configuration.** Before the library was fixed, each proof could use any lemma about
  its own parts. By itself, everything written out, the median number of lines fell from 155 to 117 at ring 10
  (27 configurations), from 304 to 244 at ring 11 (71) and from 809 to 650 in a sample of 12 at ring 12; but
  the comparisons, as a second reader counted them for these configurations, by about 19 % at ring 10, 16 % at
  rings 11 and 12, and **not at all (+2 %)** in ten examples of ring 13. These proofs are slightly shorter
  than those with the fixed library if the library is copied into each proof (ring 11: 17,941 against 18,656
  lines for the configurations with a merge).
- **Large libraries.** Collecting all these lemmas gave libraries of 806 words (rings 6 to 11, 4,057 lines)
  and 6,838 words (ring 12, 35,804 lines). Of these 7,457 words together 5,400 were used by one configuration
  only. The proofs look much shorter, but most of the drop at ring 12 is work moved into the lemmas: at ring
  12, 53,468 lines of proofs and 35,804 of lemmas, against 83,430 and 74 with the 20 lemmas (the same 138
  configurations; the large library had been made for 140). A run with 1,936 words on parts with at most four
  vertices left 62,705 swaps on the rings of K, against 75,069 with 20 lemmas and 115,029 with none; this is
  search output and was not checked.
- **Going back up from a part.** A word on the ring of L is impossible if all words on the ring of a larger
  part that agree with it are settled. The rule is sound, but in nine configurations tried it did not make
  proofs shorter.
- **Void runs.** The first program for going back up printed 176 lines for configuration 58, and proofs
  without any Kempe step for configuration 28. This is impossible; the proofs were circular, since a step
  could use its own consequence. These numbers are void. One of the seven early library runs is void as a
  whole: parts whose ring passes a vertex twice were misread, and the checker refused 42 lemmas. The later
  search programs leave such parts out.
- **A checker that could be deceived.** An earlier checker accepted a forged class: kind E, but with a part
  and without any colours, and all four letters at every position. It "proved" everything. The proofs then
  stored did not contain such a class. The format of `src/check_part_lemmas.py` has no room for it, and the
  test tries the forgery in three forms.
- **Contracts.** Of 15 configurations with a contract only three became shorter in the first runs, which did
  not aim at them.
- *Not tried:* merges on the ring of a part, several merges one after the other, two lemmas in one class, sets
  with two walks, a search for few comparisons instead of few lines.

## 11. What is known and what is new

**Everything about the literature in this section was seen in extracts and summaries of a web search only. No
paper was opened.**

- That a ring colouring is harmless if it extends directly or after Kempe interchanges is standard; it is the
  basis of D-reducibility. A summary of a recent paper (arXiv 2603.24880, according to the search) speaks of
  configurations all of whose ring colourings are "i-extendible". The impossible words here are of this kind,
  but for a part that need not be reducible itself.
- G. D. Birkhoff, *The reducibility of maps*, Amer. J. Math. 35 (1913), 115–128: according to a summary he
  found two disjoint sets of colourings of a ring of six, each closed under Kempe chains. That is the same
  notion on a short ring. His arguments were not seen.
- arXiv 2412.18558: according to a summary, two adjacent vertices of degree 5 cannot be proved reducible with
  Kempe interchanges alone. This agrees with the computation here: of 18 words that do not extend, 2 (abacdb
  and its mirror image) can be excluded on this ring, and 16 cannot.
- F. Allaire and E. R. Swart, J. Combin. Theory Ser. B 25 (1978), 339–362: only the reference was seen.
- Theorems 4 to 7, and the use of the excluded words of a part inside larger configurations, were not found.
  The arguments are Kempe's, and they may well be old. **No novelty is claimed.**

## Covers

None. Whether a configuration counts is decided in `lemmas/`, not here.

## Check

- `python -m src.check_part_lemmas`: the library and the 106 proofs, word by word and with every non-crossing
  pattern, and their rows in `results/part_lemmas.csv`. The checker shares no code with the search. It takes
  the test of merges and contracts from `src/check_merge_chains.py`.
- `python -m src.check_shorter_proofs`: the 143 proofs in `results/part_lemmas_shorter/` with the same checker, and
  every row of `results/part_lemmas_shorter.csv` except the columns "before".
- `python -m src.test_part_lemmas`:
  - for all 136,448 connected sets of vertices in the 633 configurations, that the walks correspond to the
    components of the rest (Lemma 2); 134,663 are parts, and 11,539 of these have a vertex at two positions;
  - the example of section 2; Theorem 1(1) and (2), from all 4-colourings, on 250 parts of random
    triangulations with 8 to 12 vertices, 85 of them with a vertex at two positions;
  - the general statements (section 6), the table and the traps of sections 4, 5 and 7;
  - every lemma of the library against the largest consistent set of its shape, computed without classes and
    lists of swaps;
  - damaged proofs, library texts and folders of every kind, each refused for the right reason, and random
    changes: what an accepted one settles is still right, and none ends in another error than a refusal;
  - that the library, the tables of the example and the numbers in this file are those of the files.
- `python -m src.write_part_lemmas check`: `notes/part-lemmas-proofs.md` is exactly what the program writes.
- `python -m src.import_part_lemmas` made the files from the results of the search; it needs files that are
  not in the repository.
- Lemma 1 to Theorem 3 were also tested by separate programs, outside the repository†, on about 50,000 parts
  of random triangulations and completions of 17 configurations, with no exception.
- *By hand only:* Lemmas 1 to 6 and Theorems 1 to 7. A random test is evidence, not proof, and no test can try
  the theorems on a real minimal counterexample, since there is none.
- *Before this can become a lemma:* a reader for this text, the adoption of L007, and a comparison of the
  quoted statements with RSST's paper.
