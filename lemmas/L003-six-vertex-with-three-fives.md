# L003 — A 6-vertex with three consecutive 5-neighbours is D-reducible, by hand

**Status:** checked (complete written certificate, verified by computer; not formalized)

**What is new here.** Again nothing mathematically; this configuration has been
known to be reducible since the 1920s. This file gives a complete, line-by-line
certificate: 39 extension lines and 89 chain-swap lines. It is about four times
as long as L002 and is near the limit of what is comfortable to check by hand.

Read L002 first. The notation, the three rules (E, K, S), their proofs and the
worked example are all there and are used here unchanged.

## The configuration

RSST configuration 2. A vertex u₁ of degree 6 with three consecutive neighbours
u₂, u₃, u₄ of degree 5. The edges among them are u₁u₂, u₁u₃, u₁u₄, u₂u₃ and u₃u₄.

Its free completion adds a ring of seven vertices v₁, …, v₇.

| Ring vertex | Neighbours in the configuration |
|---|---|
| v₁ | u₁, u₄ |
| v₂ | u₁ |
| v₃ | u₁, u₂ |
| v₄ | u₂ |
| v₅ | u₂, u₃ |
| v₆ | u₃, u₄ |
| v₇ | u₄ |

The ring edges are e₁ = v₁v₂, …, e₇ = v₇v₁.

## Statement

**L003.** For this configuration, the only consistent set of ring colourings
disjoint from the set of colourings that extend to the free completion is the
empty set. That is, C′(K) = ∅ and the configuration is D-reducible.

As in L002, the consequence that it cannot appear in a minimal counterexample
uses RSST's (3.1) and (3.7).

## Notation

As in L002, with words of seven digits. A ring of seven has 91 standard words
(the 7-cycle has 3⁷ − 3 = 2,184 proper 4-colourings, in 91 classes of 24). A
colouring of an odd ring has 2, 4 or 6 change edges for any split, so a step has
1, 2 or 5 patterns.

## Symmetries used

<!-- BEGIN SYMMETRIES -->
- σ1: v1→v3, v3→v1, v4→v7, v5→v6, v6→v5, v7→v4, u2→u4, u4→u2
<!-- END SYMMETRIES -->

## Proof

### Part 1: thirty-nine colourings extend (Rule E)

To check a line, confirm that the five edges among the uᵢ and the eleven edges
between ring and configuration all join different colours.

<!-- BEGIN E-TABLE -->
| Label | Ring v1…v7 | Configuration |
|---|---|---|
| E1 | 1212132 | u1=3, u2=4, u3=2, u4=4 |
| E2 | 1212312 | u1=3, u2=4, u3=2, u4=4 |
| E3 | 1212313 | u1=3, u2=4, u3=2, u4=4 |
| E4 | 1212323 | u1=3, u2=4, u3=1, u4=4 |
| E5 | 1212343 | u1=3, u2=4, u3=1, u4=2 |
| E6 | 1213132 | u1=3, u2=4, u3=2, u4=4 |
| E7 | 1213134 | u1=3, u2=2, u3=4, u4=2 |
| E8 | 1213143 | u1=4, u2=2, u3=3, u4=2 |
| E9 | 1213232 | u1=3, u2=4, u3=1, u4=4 |
| E10 | 1213234 | u1=3, u2=4, u3=1, u4=2 |
| E11 | 1213243 | u1=3, u2=4, u3=1, u4=2 |
| E12 | 1213413 | u1=4, u2=2, u3=3, u4=2 |
| E13 | 1213414 | u1=4, u2=2, u3=3, u4=2 |
| E14 | 1213423 | u1=3, u2=2, u3=1, u4=4 |
| E15 | 1213424 | u1=4, u2=2, u3=1, u4=3 |
| E16 | 1213432 | u1=3, u2=2, u3=1, u4=4 |
| E17 | 1213434 | u1=3, u2=2, u3=1, u4=2 |
| E18 | 1231324 | u1=4, u2=2, u3=1, u4=3 |
| E19 | 1231342 | u1=4, u2=2, u3=1, u4=3 |
| E20 | 1231343 | u1=4, u2=2, u3=1, u4=2 |
| E21 | 1231413 | u1=4, u2=2, u3=3, u4=2 |
| E22 | 1231414 | u1=4, u2=2, u3=3, u4=2 |
| E23 | 1231424 | u1=4, u2=2, u3=1, u4=3 |
| E24 | 1231434 | u1=4, u2=2, u3=1, u4=2 |
| E25 | 1232312 | u1=4, u2=1, u3=2, u4=3 |
| E26 | 1232314 | u1=4, u2=1, u3=2, u4=3 |
| E27 | 1232342 | u1=4, u2=1, u3=2, u4=3 |
| E28 | 1232412 | u1=4, u2=1, u3=2, u4=3 |
| E29 | 1232413 | u1=4, u2=1, u3=3, u4=2 |
| E30 | 1232414 | u1=4, u2=1, u3=2, u4=3 |
| E31 | 1234143 | u1=4, u2=2, u3=3, u4=2 |
| E32 | 1234213 | u1=4, u2=1, u3=3, u4=2 |
| E33 | 1234214 | u1=4, u2=1, u3=3, u4=2 |
| E34 | 1234243 | u1=4, u2=1, u3=3, u4=2 |
| E35 | 1234312 | u1=4, u2=1, u3=2, u4=3 |
| E36 | 1234314 | u1=4, u2=1, u3=2, u4=3 |
| E37 | 1234324 | u1=4, u2=2, u3=1, u4=3 |
| E38 | 1234342 | u1=4, u2=1, u3=2, u4=3 |
| E39 | 1234343 | u1=4, u2=2, u3=1, u4=2 |
<!-- END E-TABLE -->

### Part 2: the other fifty-two are good (Rules K and S)

<!-- BEGIN K-STEPS -->
**K1. 1212342**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e4, e5–e7 | v2 | 1213423 | E14 |
| e1–e2, e3–e7, e4–e5 | v2 | 1213423 | E14 |
| e1–e4, e2–e3, e5–e7 | v3 | 1232342 | E27 |
| e1–e7, e2–e3, e4–e5 | v3 | 1232342 | E27 |
| e1–e7, e2–e5, e3–e4 | v4 | 1213432 | E16 |

**K2. 1213123**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e4, e5–e7 | v2 | 1212132 | E1 |
| e1–e2, e3–e7, e4–e5 | v2 | 1212132 | E1 |
| e1–e4, e2–e3, e5–e7 | v2, v4 | 1213132 | E6 |
| e1–e7, e2–e3, e4–e5 | v1 | 1234324 | E37 |
| e1–e7, e2–e5, e3–e4 | v1 | 1234324 | E37 |

By symmetry σ1: **1213213** is good.

**K3. 1231213**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e4–e5 | v2 | 1231413 | E21 |
| e1–e5, e2–e4 | v3, v4 | 1213213 | K2·σ1 |

By symmetry σ1: **1231323** is good.

**K4. 1231243**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e3, e4–e5, e6–e7 | v5 | 1231343 | E20 |
| e1–e3, e4–e7, e5–e6 | v6 | 1231213 | K3 |
| e1–e5, e3–e4, e6–e7 | v4 | 1234243 | E34 |
| e1–e7, e3–e4, e5–e6 | v1 | 1234213 | E32 |
| e1–e7, e3–e6, e4–e5 | v1 | 1234213 | E32 |

By symmetry σ1: **1231423** is good.

**K5. 1231312**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e3, e4–e5, e6–e7 | v2, v3 | 1231213 | K3 |
| e1–e3, e4–e7, e5–e6 | v6 | 1231342 | E19 |
| e1–e5, e3–e4, e6–e7 | v4 | 1234312 | E35 |
| e1–e7, e3–e4, e5–e6 | v1 | 1234342 | E38 |
| e1–e7, e3–e6, e4–e5 | v1 | 1234342 | E38 |

By symmetry σ1: **1232313** is good.

**K6. 1231314**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e6–e7 | v2 | 1231312 | K5 |
| e1–e7, e2–e6 | v1 | 1213134 | E7 |

By symmetry σ1: **1234313** is good.

**K7. 1231214**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e3, e4–e5 | v5 | 1231314 | K6 |
| e1–e5, e3–e4 | v4 | 1234214 | E33 |

By symmetry σ1: **1234323** is good.

**K8. 1231412**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e4–e5 | v3 | 1231312 | K5 |
| e2–e5, e3–e4 | v4 | 1232412 | E28 |

By symmetry σ1: **1232343** is good.

**K9. 1232434**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e4–e7 | v3 | 1232343 | K8·σ1 |
| e2–e7, e3–e4 | v4 | 1231434 | E24 |

By symmetry σ1: **1234142** is good.

**K10. 1213124**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e4, e5–e6 | v6 | 1213134 | E7 |
| e1–e2, e3–e6, e4–e5 | v5 | 1213424 | E15 |
| e1–e4, e2–e3, e5–e6 | v6 | 1213134 | E7 |
| e1–e6, e2–e3, e4–e5 | v5 | 1213424 | E15 |
| e1–e6, e2–e5, e3–e4 | v1, v7 | 1234323 | K7·σ1 |

By symmetry σ1: **1213214** is good.

**K11. 1212314**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e5 | v2 | 1213214 | K10·σ1 |
| e1–e5, e2–e3 | v3 | 1232413 | E29 |

By symmetry σ1: **1213142** is good.

**K12. 1212324**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e4–e5, e6–e7 | v5 | 1212323 | E4 |
| e4–e7, e5–e6 | v6 | 1212314 | K11 |

By symmetry σ1: **1213242** is good.

**K13. 1231242**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e4–e7 | v2 | 1231424 | E23 |
| e1–e7, e2–e4 | v1 | 1213242 | K12·σ1 |

By symmetry σ1: **1232423** is good.

**K14. 1212123**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e4, e5–e7 | v2 | 1213132 | E6 |
| e1–e2, e3–e7, e4–e5 | v2 | 1213132 | E6 |
| e1–e4, e2–e3, e5–e7 | v2, v4 | 1212132 | E1 |
| e1–e7, e2–e3, e4–e5 | v5 | 1212324 | K12 |
| e1–e7, e2–e5, e3–e4 | v4 | 1213123 | K2 |

By symmetry σ1: **1213212** is good.

**K15. 1212134**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e3–e4, e6–e7 | v2 | 1213142 | K11·σ1 |
| e1–e2, e3–e7, e4–e6 | v2 | 1213142 | K11·σ1 |
| e1–e4, e2–e3, e6–e7 | v7 | 1212132 | E1 |
| e1–e7, e2–e3, e4–e6 | v1 | 1232314 | E26 |
| e1–e7, e2–e6, e3–e4 | v1 | 1232314 | E26 |

By symmetry σ1: **1213412** is good.

**K16. 1231212**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e4–e5, e6–e7 | v2 | 1231414 | E22 |
| e1–e2, e4–e7, e5–e6 | v2 | 1231414 | E22 |
| e1–e5, e2–e4, e6–e7 | v7 | 1231214 | K7 |
| e1–e7, e2–e4, e5–e6 | v1 | 1213232 | E9 |
| e1–e7, e2–e6, e4–e5 | v1 | 1213232 | E9 |

By symmetry σ1: **1232323** is good.

**K17. 1231232**, split {1,3} | {2,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e2, e4–e5, e6–e7 | v2 | 1231434 | E24 |
| e1–e2, e4–e7, e5–e6 | v2 | 1231434 | E24 |
| e1–e5, e2–e4, e6–e7 | v1, v6 | 1213232 | E9 |
| e1–e7, e2–e4, e5–e6 | v1 | 1213212 | K14·σ1 |
| e1–e7, e2–e6, e4–e5 | v1 | 1213212 | K14·σ1 |

By symmetry σ1: **1232123** is good.

**K18. 1232124**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e6–e7 | v3 | 1232123 | K17·σ1 |
| e2–e7, e3–e6 | v1, v2 | 1231214 | K7 |

By symmetry σ1: **1234232** is good.

**K19. 1232134**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e4, e5–e6 | v6 | 1232124 | K18 |
| e1–e6, e4–e5 | v5 | 1232434 | K9 |

By symmetry σ1: **1234132** is good.

**K20. 1231234**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e5–e7 | v3 | 1231243 | K4 |
| e2–e7, e3–e5 | v1, v2 | 1232134 | K19 |

By symmetry σ1: **1234123** is good.

**K21. 1231432**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e3, e5–e7 | v2, v3 | 1231423 | K4·σ1 |
| e1–e7, e3–e5 | v1 | 1234132 | K19·σ1 |

By symmetry σ1: **1232143** is good.

**K22. 1232142**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e4, e6–e7 | v7 | 1232143 | K21·σ1 |
| e1–e7, e4–e6 | v1 | 1232412 | E28 |

By symmetry σ1: **1232432** is good.

**K23. 1232132**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e5–e6 | v3 | 1232142 | K22 |
| e2–e6, e3–e5 | v4, v5 | 1231232 | K17 |

**K24. 1232424**, split {1,4} | {2,3}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e1–e4, e5–e6 | v6 | 1232434 | K9 |
| e1–e6, e4–e5 | v5 | 1232124 | K18 |

By symmetry σ1: **1234242** is good.

**K25. 1234124**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e4, e6–e7 | v7 | 1234123 | K20·σ1 |
| e2–e7, e4–e6 | v1, v2 | 1234214 | E33 |

By symmetry σ1: **1234234** is good.

**K26. 1234134**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e4, e5–e7 | v3, v4 | 1234143 | E31 |
| e2–e7, e4–e5 | v5 | 1234234 | K25·σ1 |

**K27. 1231313**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e4–e5, e6–e7 | v3 | 1231414 | E22 |
| e2–e3, e4–e7, e5–e6 | v3 | 1231414 | E22 |
| e2–e5, e3–e4, e6–e7 | v4 | 1232313 | K5·σ1 |
| e2–e7, e3–e4, e5–e6 | v4 | 1232313 | K5·σ1 |
| e2–e7, e3–e6, e4–e5 | v5 | 1231413 | E21 |

**K28. 1232324**, split {1,2} | {3,4}.

| Pattern (pairs of change edges) | Swap at | Result | Known from |
|---|---|---|---|
| e2–e3, e4–e5, e6–e7 | v3 | 1232423 | K13·σ1 |
| e2–e3, e4–e7, e5–e6 | v3 | 1232423 | K13·σ1 |
| e2–e5, e3–e4, e6–e7 | v4 | 1231324 | E18 |
| e2–e7, e3–e4, e5–e6 | v4 | 1231324 | E18 |
| e2–e7, e3–e6, e4–e5 | v5 | 1232424 | K24 |

By symmetry σ1: **1234212** is good.
<!-- END K-STEPS -->

### Part 3: nothing is left

The 39 colourings of Part 1, the 28 of the K-steps and their 24 images under the
symmetry are 91 different standard words. So every ring colouring is good, and
the configuration is D-reducible. ∎

## Covers

RSST configuration number: 2.

## Check

How to run it: `python -m src.lemma_certificates check`

The certificate is stored in `certificates/L003-config-002.json`. The check is
the same as for L002.

Result: passed, 2026-12-07.
