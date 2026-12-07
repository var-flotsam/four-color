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

Certificate lemmas (L002 onward) are built and checked with
`python -m src.lemma_certificates build` and `... check`. L002 also proves the
three rules (E, K, S) that every certificate uses.
