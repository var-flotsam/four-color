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
| [L004](L004-counting-relations.md) Counting relations (Birkhoff–Lewis) and reducibility by one identity | checked | none added (verified certificates for 30 of the 127 configurations with ring size ≤ 11, too large to count as hand proofs) |

Certificate lemmas (L002 and L003) are built and checked with
`python -m src.lemma_certificates build` and `... check`. L002 also proves the
three rules (E, K, S) that every certificate uses.

L004 is checked with `python -m src.check_lemma_L004`; its survey is
`python -m src.stage3_identities`.
