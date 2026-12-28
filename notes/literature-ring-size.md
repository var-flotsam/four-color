# Literature check: can an unavoidable set have smaller rings?

Date: 2026-12-07. Question from `notes/stage2-structure.md` §7 item 4: the cost
of a reducibility certificate grows about 4.5 times per ring vertex, so an
unavoidable set of reducible configurations with *smaller rings* would be the
largest single saving. Does one exist?

**Short answer.** None is known, and the room is small.

- **Upper end.** Every published unavoidable set of reducible configurations
  reaches ring size 14 or more: Appel and Haken 14, RSST 14, Steinberger 16,
  Inoue et al. (2026) 18. In fifty years nobody has published one that stops
  at 13.
- **Lower end.** A map built by E. F. Moore contains no reducible configuration
  of ring size 11 or less, so every unavoidable set of reducible
  configurations must reach ring size 12.
- **So the best conceivable gain is two ring vertices** (from 14 to 12), and
  whether 12 or 13 is attainable appears to be open.
- **Even that would not be enough for us.** In the RSST list the cheapest
  ring-12 configuration needs about 28,000 grouped certificate lines and the
  typical one about 80,000 (our own measurement, below).

Conclusion for this project: **drop "smaller rings" as a route to a
human-checkable proof.** Any proof of this type contains a configuration of
ring size at least 12, and our kind of certificate for such a configuration
runs to tens of thousands of lines. The saving has to come from a different
kind of reducibility argument, not from a different list.

## How to read this note

Each claim is marked with how it was checked.

- **[read]** I, or a fetch agent working for me, read the sentence in the
  source text during this session.
- **[second-hand]** Reported by a fetch agent from a machine summary of part of
  a page that was not read word for word. Treat as unconfirmed.
- **[ours]** Computed from the data in this repository.
- **[memory]** From my own recollection, not checked against a source today.

## 1. Published unavoidable sets of reducible configurations

| Proof | Year | Configurations | Kinds used | Largest ring | Discharging rules |
|---|---|---|---|---|---|
| Appel, Haken (with Koch) | 1976–77 | 1,482 in the published version | D and C | 14 | 487 |
| Robertson, Sanders, Seymour, Thomas | 1997 | 633 | D and contracts of at most 4 edges | 14 | 32 |
| Steinberger | 2010 | 2,822 | D only | 16 | 42 |
| Inoue, Kawarabayashi, Miyashita, Mohar, Thomassen, Thorup | 2026 | 8,202 | D only | 18 | 84 (built on Steinberger's) |

Sources for the rows:

- Appel–Haken ring size 14, 487 rules; RSST ring size 14, 32 rules; Steinberger
  ring size up to 16, 42 rules: Steinberger's introduction **[read]**. The
  figure 1,482 is from Inoue et al. **[read]**; other sources say 1,476
  (Steinberger's paper as quoted by search) or 1,936 for the first preprint
  **[second-hand]**. The differences are said to come from removing duplicates
  and configurations contained in others **[second-hand]**.
- RSST 633 and ring sizes 6 to 14: **[ours]**, from the downloaded list
  (1, 1, 5, 8, 31, 81, 175, 194, 137 configurations for ring sizes 6 to 14).
- Steinberger's 2,822: the arXiv abstract **[read, via search result]**. His
  ring-size breakdown **[read]**:

  | Ring size | 6–8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
  |---|---|---|---|---|---|---|---|---|---|
  | % of his set | 0.26 | 0.53 | 2.30 | 6.60 | 16.7 | 26.1 | 26.3 | 15.5 | 5.7 |

- Inoue et al.: 8,202 D-reducible configurations, each with at most 19
  vertices and ring size at most 18, 84 rules **[read]**. The paper is not a new
  proof of the theorem; it strengthens the known ones to get a 4-colouring
  algorithm running in time O(n log n) **[read]**. It is computer-assisted
  (C++ programs, a couple of hours on 256 cores) and not formalised **[read]**.

The direction of travel in the literature is **towards more configurations and
larger rings**, in exchange for something else: Steinberger wanted a set that
is D-reducible only (no contracts), Inoue et al. wanted many configurations
that can be reduced at once. Nobody has traded in the other direction.

## 2. What is said about smaller rings

- Steinberger, introduction **[read]**: "We were not able to find an unavoidable
  set using only configurations of ring-size 14 or less, but we have no opinion
  as to whether such a set exists or not." This is about D-reducible sets. It
  is the only explicit statement on the question that I found.
- Robin Wilson's history of the Appel–Haken proof **[read]**: in the 1960s
  E. F. Moore (University of Wisconsin) built maps containing no known
  reducible configurations, and "One of his maps contained no reducible
  configurations with ring-size 11 or less, so any unavoidable set of reducible
  configurations necessarily contains at least one reducible configuration of
  ring-size 12 or greater."
  - Only this one source was found for Moore's map. A second page that might
    confirm it (Wilson's lecture slides) could not be read, and the primary
    reference was not recovered.
  - "Reducible" there must mean reducible by the methods then in use (D- and
    C-reducibility and close relatives). Read literally it would be an odd
    claim, since by the theorem itself every configuration is "reducible" in
    the sense that it cannot occur in a minimal counterexample.
- The same history **[read]**: early estimates expected ring size 18 (Heesch's
  1970 list had about 8,900 configurations up to ring size 18), and Appel and
  Haken's proof was feasible in 1976 only because they got down to 14.
- Nothing found, in any source, that says ring size 13 or 12 suffices, or that
  either is impossible. Inoue et al. state no lower bound **[read]**.

So the state of knowledge is: **12 ≤ (smallest possible largest ring) ≤ 14**,
for D- and C-reducibility, with the lower bound resting on one secondary
source.

## 3. What the bound means in our units

**[ours]**, from `results/stage2_closure.csv` and `results/stage3_grouping.csv`.
"Plain" is one line per chain pattern; "grouped" is the shorter form measured
in the log entry "Grouped lines measured". The floor is two lines for each
colouring that has to be removed; the last column takes the configuration with
the fewest such colourings.

| Ring size | Configurations in RSST | Cheapest: plain | Cheapest: grouped | Typical: grouped | Lowest floor |
|---|---|---|---|---|---|
| 11 | 81 | 35,708 | 9,175 | 23,297 | 4,478 |
| 12 | 175 | 147,160 | 28,122 | 80,558 | 12,226 |
| 13 | 194 | 502,893 | 75,020 | 236,396 | 28,854 |
| 14 | 137 | 2,518,310 | 266,846 | 768,372 | 93,140 |

These are figures for the RSST configurations, not bounds for every possible
configuration of that ring size. Still, the cheapest of 175 ring-12
configurations needing 28,000 lines (and at least 12,000 however the lines are
grouped) says clearly enough that a configuration of ring size 12 is out of
reach of a line-by-line hand check.

A related observation **[ours]**. Take a triangulation in which all vertices
have degree 6 except twelve of degree 5, placed far apart. Any configuration
appearing in it has at most one vertex of degree 5 and otherwise degree 6, so
every unavoidable set must contain such a configuration. In the RSST list
exactly one does: configuration 21 (one 5 with six 6s, ring size 11, about
25,000 grouped lines). No RSST configuration consists of 6s only. Inoue et al.
make the same point about needing a "6-regular" configuration **[read]**.

## 4. Other things the search turned up

Relevant to later stages, not to ring size.

- **Block-count reducibility.** A stronger closure than the one we compute.
  RSST "advertised an alternate unavoidable set of only 591 configurations
  containing some block-count reducible configurations" (Steinberger
  **[read]**). RSST say it themselves on p. 21 of the authors' copy of the 1997
  paper; for the method they cite a manuscript by D. I. A. Cohen, among others
  **[read]**. This could shorten the *list*; I do not know whether it shortens
  certificates.
- **Reducibility without Kempe chains.** Baldridge and McCarty, "A new way to
  prove configuration reducibility using gauge theory" (arXiv:2412.18558, 2024)
  **[read]**. They prove the Birkhoff diamond reducible with a "state system"
  of ribbon graphs and no Kempe switches. The proof is by supercomputer (2^21
  states), so it is not shorter than ours in practice. They conjecture that one
  of four tiny configurations (a pentagon, a hexagon, two adjacent pentagons,
  three mutually adjacent pentagons) is reducible in their sense, and say the
  last would replace 148 of the 633. This belongs to the reformulations side
  track.
- **A human-checkable relative.** Inoue, Kawarabayashi and Miyashita
  (arXiv:2510.15407, 2025) prove a weaker statement, a 5-colouring with one
  small colour class, using 10 families of reducible configurations and 5
  discharging rules, checkable without a computer **[read, via search
  result]**. A model for what "few families, short rules" looks like.
- **RSST's own note on reducibility**, arXiv:1401.6481 (2014), 8 pages
  **[read, abstract only]**: extra detail on one of the two computer-checked
  lemmas, with the programs attached. Worth reading in full for Stage 4.
- Thomassen, in a Quanta Magazine article of 10 September 2026 on the Inoue et
  al. paper **[read]**: "What I would like is a proof without the use of a
  computer." So the goal of this project is regarded as open by people working
  on the theorem now.
- Gonthier's formal proof (Coq, 2005/2008) uses the RSST 633 **[memory]**.

## 5. Not done

- Moore's map was not traced to a primary source, and I have not seen the map
  or how many vertices it has.
- Appel and Haken's own papers and book were not read; what is said about them
  comes from Steinberger, Inoue et al. and Wilson.
- Wilson's article was read only in its first half. The page at Project Euclid
  for its journal version returned nothing.
- No search of the German literature (Heesch, Dürre, Stromquist's thesis,
  Allaire and Swart) beyond what these sources mention.
- I did not look for results on unavoidable sets under *stronger* notions of
  reducibility than block-count.

## Sources

- J. Steinberger, "An unavoidable set of D-reducible configurations",
  arXiv:0905.0043. <https://arxiv.org/abs/0905.0043> (read via
  <https://ar5iv.labs.arxiv.org/html/0905.0043>, first 40% word for word).
- Y. Inoue, K. Kawarabayashi, A. Miyashita, B. Mohar, C. Thomassen, M. Thorup,
  "The Four Color Theorem with Linearly Many Reducible Configurations and
  Near-Linear Time Coloring", arXiv:2603.24880 (v3, October 2026; preliminary
  version to appear at FOCS 2026). <https://arxiv.org/abs/2603.24880>
- R. Wilson, "Wolfgang Haken and the four-color problem", as reproduced at
  <https://celebratio.org/Haken_W/article/793>. Journal version: Illinois
  Journal of Mathematics, volume 60, issue 1 (not readable online today).
- S. Baldridge, B. McCarty, "A new way to prove configuration reducibility
  using gauge theory", arXiv:2412.18558. <https://arxiv.org/abs/2412.18558>
- Y. Inoue, K. Kawarabayashi, A. Miyashita, "5-Coloring Planar Graphs with a
  Color Class of Order at Most |V|/6", arXiv:2510.15407.
  <https://arxiv.org/abs/2510.15407>
- N. Robertson, D. P. Sanders, P. Seymour, R. Thomas, "Reducibility in the
  Four-Color Theorem", arXiv:1401.6481. <https://arxiv.org/abs/1401.6481>
- G. Barber, "The Four Color Theorem Gets a Rare New Proof", Quanta Magazine,
  10 September 2026.
  <https://www.quantamagazine.org/the-four-color-theorem-gets-a-rare-new-proof-20260910/>

All retrieved 2026-12-07.
