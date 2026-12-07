# Toward a Human-Checkable Proof of the Four Color Theorem

Every known proof of the Four Color Theorem leans on a computer. The standard one,
by Robertson, Sanders, Seymour and Thomas (1996, "RSST"), works like this:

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
      confirmed (249 D-reducible, 384 C-reducible), with counts matching RSST exactly,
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
| Coverage (configurations with a human-readable reducibility proof) | 4 / 633 | 633 / 633 |
| Certificate lines still unread (configurations not yet covered) | 1,275,262,951 | 0 |
| The same with grouped lines (measured estimate, not yet a verified certificate format) | about 161.6 million | 0 |

Covered so far: configurations 1 and 2 by Kempe-chain proofs (lemmas L002 and L003),
and configurations 5 and 8 by counting identities (lemma L005, which rests on L004).
All four are small; what is new is the pipeline that writes and checks their proofs,
and for 5 and 8 the kind of proof. Stages 1 and 2 are complete, Stage 3 has started. See `notes/log.md`.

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
Limits seen so far: 4 of the 15 configurations with ring size at most 9 have no such
identity with the reducers tried; no identity is shared between two configurations;
and the method has only been run up to ring size 11 (without merges) and 9 (with).
See `lemmas/L004-counting-relations.md`.
