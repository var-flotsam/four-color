# Toward a Human-Checkable Proof of the Four Color Theorem

Every known proof of the Four Color Theorem leans on a computer. The standard one,
by Robertson, Sanders, Seymour and Thomas (1997, announced 1996; "RSST"), works like this:

1. Assume a minimal counterexample exists: a planar triangulation that is not 4-colorable
   and is as small as possible.
2. **Unavoidability:** it must contain one of 633 specific configurations. This step uses
   a discharging argument with 32 rules.
3. **Reducibility:** none of those 633 configurations can occur in a minimal counterexample.
   This is checked one configuration at a time, by computer.

The overall argument reads fine in ordinary mathematical language. Step 3 does not,
because there are too many cases for a person to check.

## Goal

Replace the 633 computer checks in step 3 (and, eventually, the case analysis in step 2)
with a **small number of general lemmas**, each with a readable proof.

We do this in stages and keep score:

> **Coverage** = number of the 633 RSST configurations whose reducibility follows from a
> human-readable lemma in this repository.
>
> **Machine-checked only** = a separate tally (decided 2026-12-21): configurations with an
> exact certificate that a short program checks in integer arithmetic but that is too
> large to read. These do not count towards coverage.
>
> **Certificate lines** = the number of individual Kempe-chain steps a person would have
> to check for the configurations not yet covered (defined in `notes/stage2-structure.md`).

Every lemma must also be **checked mechanically**: against every configuration it claims
to cover, and, where practical, in a proof assistant. The history of this theorem is
full of convincing proofs that turned out to be wrong (Kempe 1879, refuted by Heawood
in 1890), so no argument counts until it has been checked.

## Layout

| Path | Contents |
|---|---|
| `data/` | Published RSST data (configurations, discharging rules), with sources noted |
| `src/` | Code: parsing, reducibility checking (D- and C-reducibility), clustering and analysis |
| `lemmas/` | One file per general lemma: the statement, a human proof, and the configurations it covers |
| `notes/` | Literature notes, reformulations, dead ends, the research log |
| `formal/` | Proof-assistant work (Lean or Rocq), once it is needed |

## Roadmap

- [x] **Stage 1 — Baseline.** Get the RSST data and write our own reducibility checker
      that confirms all 633 configurations independently. Done 2026-12-07: all 633
      confirmed (249 D-reducible, 384 C-reducible), with counts matching RSST's data file exactly,
      and all 384 contracts meet the paper's side conditions. Lemma L001 proves that
      our vertex-colouring computation is the one RSST define. See `notes/log.md`.
- [x] **Stage 2 — Structure.** Classify the configurations by boundary size, by the
      Kempe-chain argument each one needs, and by shared smaller pieces. Look for families.
      Done 2026-12-07: see `notes/stage2-structure.md`. Main result: a line-by-line
      certificate has about 1.28 billion lines, 94.5% of them from ring sizes 13 and 14.
- [ ] **Stage 3 — Lemmas.** For each family, write one parametric lemma and its proof.
      Check it by computer against every member of the family. Update coverage.
      Started 2026-12-07 with written certificates for configurations 1 and 2.
- [ ] **Stage 4 — Formalize** the lemmas with the best payoff.
- [ ] **Side track — Reformulations.** Tait edge-coloring, Kauffman's vector cross
      product, Penrose's formula, Bar-Natan's Lie-algebra approach, Tutte's golden
      identity. Look for a more conceptual route.

## Status

| Measure | Now | Goal |
|---|---|---|
| Coverage (configurations with a human-readable reducibility proof) | 7 / 633 | 633 / 633 |
| Machine-checked only (exact certificate, not readable; not counted above) | 80 | — |
| Certificate lines still unread (configurations not yet covered) | 1,274,780,385 | 0 |
| The same with grouped lines (measured estimate, not yet a verified certificate format) | about 161.4 million | 0 |

Covered so far: configurations 1 and 2 by Kempe-chain proofs (lemmas L002 and L003),
configurations 5 and 8 by counting identities (lemma L005, which rests on L004), and
configurations 19, 77 and 99 by merging ring vertices alone (lemma L006, which rests on
L004 too). The first four are small; 19 and 77 have ring size 10 and 99 has ring size 12,
with chain proofs of about 20,000 and 440,000 lines against tables of 41 and 122 lines
here. Machine-checked only (80, corrected 2026-12-28): configurations with a safe merge
whose target colourings are all forced to zero, or with no reducer needed; by Theorem B
of L004 either one settles the configuration. The vectors are in `results/exact_z_r*/`,
checked by `python -m src.stage3_exact_z check RING` and `python -m src.verify_exact_z all
RING`. Ring size 8: 24. Ring size 9: 7, 12, 26, 27, 38, 324. Ring size 10: 9, 10, 13, 14, 28, 33,
35, 37, 48, 111, 113, 117, 325, 329, 344, 567. Ring size 11: 17, 18, 21, 41, 49, 50, 51,
53, 55, 56, 57, 59, 61, 70, 71, 72, 78, 82, 105, 118, 119, 121, 122, 125, 130, 135, 136,
202, 242, 331, 335, 337, 338, 340, 341, 349, 350, 363, 368, 402, 405, 424, 568, 570, 571,
572, 583, 622. Ring size 12: 98, 100, 109, 236, 383, 391, 392, 393, 491. (The earlier
figure, 24, counted only those that need no reducer.) Ring sizes 12 and 13 have 83 and 49
more whose vector files are not in this repository; they are not counted.

**Proofs waiting to be read (2026-12-28).** The drafts L007 to L024 in `notes/` contain
hand proofs for many more configurations. None is adopted, so none is counted. Two are
written as lemmas ready for adoption: `notes/proposed-lemma-odd-fans.md` (would bring
coverage to 10) and `notes/proposed-lemma-short-walks.md` (28; both together 30).
`notes/overview-of-proofs.md` lists what each draft settles and who has read it.

Stages 1 and 2 are complete, Stage 3 has started. See `notes/log.md`.

**Where things stand (2026-12-07).** The measurements say that the known reducibility
proofs cannot be turned into a human-checkable text by reorganising them:

| Organisation of the proof | Size for all 633 |
|---|---|
| One line per colouring and chain pattern | 1.28 billion lines |
| Lines grouped by swap | about 162 million lines |
| Identical steps shared between colourings | about 117 million lines |
| One statement per family of colourings agreeing on a stretch of the ring (optimistic) | at least 10.7 million statements |
| One statement per family of colourings with the same chain structure (very optimistic) | at least 133,000 statements |

A different unavoidable set would not rescue this either: none is known with rings
below 14, and every such set must reach ring size 12. See
`notes/stage3-certificate-limits.md` and `notes/literature-ring-size.md`. Progress
now needs a different kind of reducibility argument.

**A first different kind of argument (L004, L005).** Counting identities (the
Birkhoff–Lewis equations) prove reducibility with no Kempe chains: one integer vector
per configuration, plus a smaller graph to compare with. With the right smaller graph
(the configuration deleted and some ring vertices merged) the vectors are short for
small configurations: 6 non-zero entries for the Birkhoff diamond, 19 at ring size 7,
22 to 47 at ring size 8, 31 to 206 at ring size 9, against 35 to about 2,000 grouped
lines for the chain proofs. Configurations 5 and 8 are written out this way in L005.
A survey of all 127 configurations with ring size at most 11 (2026-12-09) finds that 77
have an identity of this kind with some safe merge, against 30 without merges; these
are real-valued certificates reported by a solver, not yet short integer ones. Limits
seen so far: 50 of the 127 have no such identity with any merge; no identity is shared
between two configurations; at ring sizes 10 and 11 a search for small integer
certificates (2026-12-14 and -15, up to 30 minutes per configuration) found only four
(12 entries for configuration 77, 66 for 19, 58 and 78 for 82 and 105, the last three
needing several hundred sums each) and nothing for the 62 others that have a merge
identity. At ring size 12 the survey (2026-12-16 to -21) finds a merge identity for 93 of
the 175 configurations and none for 82; ten of the 93 need no reducer at all. The
answers for every ring size from 6 to 12 (302 configurations: 170 with a merge identity,
132 without, 28 needing no reducer) are now confirmed in exact integer arithmetic. For
ring sizes 6 to 11 the exact vectors are in this repository (`results/exact_z_r*/`, 127
files, re-checked locally on 2026-12-21); for ring size 12 only ten of the 175 are here,
the rest were checked in a cloud run. Ring size 13 is complete
(2026-12-23): all 194 configurations have an exact row, 49 with a merge identity and two of
those (395, 396) with no reducer needed; checked in the cloud only, since the vector files
are not here. Ring size 14 has not been run for identities. A second, separately written checker (`src/verify_exact_z.py`) accepts
all 127 stored files of ring sizes 6 to 11. Side results of 2026-12-23, none of them a
lemma: combining the identities with Kempe chains settles no C-reducible configuration
of ring size at most 11 by itself, but gives configurations 4 and 40 a merge that
neither tool gives alone (`notes/cloud-hybrid-closure.md`); at ring size 10, the 16
configurations without a small certificate still have none over all 821 maximal merges
tried (`notes/cloud-cert-search-merges.md`).
See `lemmas/L004-counting-relations.md`.
