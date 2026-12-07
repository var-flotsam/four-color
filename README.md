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
- [ ] **Stage 2 — Structure.** Classify the configurations by boundary size, by the
      Kempe-chain argument each one needs, and by shared smaller pieces. Look for families.
- [ ] **Stage 3 — Lemmas.** For each family, write one parametric lemma and its proof.
      Check it by computer against every member of the family. Update coverage.
- [ ] **Stage 4 — Formalize** the lemmas with the best payoff.
- [ ] **Side track — Reformulations.** Tait edge-coloring, Kauffman's vector cross
      product, Penrose's formula, Bar-Natan's Lie-algebra approach, Tutte's golden
      identity. Look for a more conceptual route.

## Status

Coverage: **0 / 633**. Stage 1 baseline is complete. See `notes/log.md` for the research log.
