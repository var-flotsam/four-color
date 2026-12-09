# Lemmas

One file per lemma, named `L###-short-name.md`, using this template:

```markdown
# L001 — <name>

**Status:** draft | checked | formalized

## Statement
## Proof
## Covers
RSST configuration numbers: ...
## Check
How to run it: `python -m src.check_lemma L001`. Result and date.
```

## Index

| Lemma | Status | Covers |
|---|---|---|
| [L001](L001-consistency-in-vertex-language.md) Consistency in vertex language | checked | none (infrastructure) |
| [L002](L002-birkhoff-diamond.md) The Birkhoff diamond is D-reducible, by hand | checked | configuration 1 (16 extension lines, 22 swap lines) |
| [L003](L003-six-vertex-with-three-fives.md) A 6-vertex with three consecutive 5-neighbours | checked | configuration 2 (39 extension lines, 89 swap lines) |
| [L004](L004-counting-relations.md) Counting relations (Birkhoff–Lewis), reducibility by one identity, and when ring vertices may be merged | checked | none by itself (contains a second, six-term proof for configuration 1) |
| [L005](L005-ring-8-by-identity.md) Two ring-8 configurations are reducible by one counting identity each | checked | configurations 5 and 8 (22 and 25 extensions, tables of 65 and 83 lines) |
| [L006](L006-merge-alone.md) Configurations that are reducible by a merge of ring vertices alone | checked | configurations 19, 77 and 99 (41, 41 and 122 extensions; no identity, no chains) |

Certificate lemmas (L002 and L003) are built and checked with
`python -m src.lemma_certificates build` and `... check`. L002 also proves the
three rules (E, K, S) that every certificate uses.

L004 is checked with `python -m src.check_lemma_L004` (Theorem A) and
`python -m src.check_lemma_C` (Lemma C, on real triangulations); its surveys
are `python -m src.stage3_identities` and `python -m src.stage3_small_identities`.

L005 is built and checked with `python -m src.lemma_identities build` and
`... check`. Its proofs use no Kempe chains: they rest on L004.

L006 is built and checked with `python -m src.lemma_merge_only build` and
`... check`; the search behind it is `python -m src.stage3_merge_only`, which
tests every safe merge of all 633 configurations. It rests on Theorem B(c)
and Lemma C of L004 only.
