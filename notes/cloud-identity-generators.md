# Identity generators at ring sizes 10 and 11 (cloud brief 2, 2026-12-15)

Code: `src/stage3_identity_generators.py`. Results:
`results/stage3_identity_generators.csv`. An experiment about the space of
identities; no lemma, no new coverage.

## Result

Terms as in the module's docstring: an *identity* at ring size r is a vector y
on ring colourings with Bᵀy = 0; a *chord lift* carries an identity of a
smaller ring size to ring size r; a *four-term identity* is k − k′ − k″ + k‴,
where k′ and k″ each change the colour of one ring vertex and k‴ makes both
changes.

| Ring size | Colourings | Identities (dimension) | Chord lifts built | Rank of the lifts | New dimensions | Four-term identities of this size | of these outside the lifts |
|---|---|---|---|---|---|---|---|
| 4 | 4 | 1 | 0 | 0 | 1 | 1 | 1 |
| 5 | 10 | 4 | 5 | 4 | 0 | 5 | 0 |
| 6 | 31 | 16 | 27 | 15 | 1 | 12 | 12 |
| 7 | 91 | 55 | 154 | 55 | 0 | 21 | 0 |
| 8 | 274 | 183 | 850 | 182 | 1 | 32 | 32 |
| 9 | 820 | 588 | 4,719 | 587 | 1 | 45 | 45 |
| 10 | 2,461 | 1,858 | 26,275 | 1,857 | 1 | 60 | 60 |
| 11 | 7,381 | 5,796 | 146,773 | 5,796 | 0 | 77 | 0 |

"Chord lifts" are the lifts of one four-term identity at each of the sizes 4,
6, 8, 9, 10 below the ring size (the list `PRIM` in the module).

- **Ring size 9** (step 1 of the brief). +abababcac −abababcad −abababcbc
  +abababcbd is an identity and lies outside the lifts from sizes 4, 6, 8;
  with it the rank is 588, the full dimension. It is now `PRIM[9]`.
- **Ring size 10.** The lifts from sizes 4, 6, 8, 9 have rank 1,857, one short
  of the dimension 1,858. All 60 four-term identities of size 10 lie outside
  the lifts and any one of them fills the gap.
  +abababacac −abababacad −abababacbc +abababacbd is now `PRIM[10]`.
- **Ring size 11.** The lifts from sizes 4, 6, 8, 9, 10 have rank 5,796, the
  full dimension: there is no new dimension, and all 77 four-term identities
  of size 11 lie inside the lifts. Without the lifts of the size-10 identity
  the rank is 5,786 (so the 11 lifts of that one identity supply 10
  dimensions).
- **So for every ring size from 4 to 11, every identity is a rational
  combination of chord lifts of five four-term identities** (sizes 4, 6, 8, 9,
  10) **and those identities themselves.** No "shortest new identity" had to
  be looked for, because the four-term identities filled every gap.
- Rank of the lifts after each smaller size is added (column
  `rank_after_each_size`): ring 10: 1,398 (size 4), 1,803 (+6), 1,848 (+8),
  1,857 (+9). Ring 11: 4,125, 5,522, 5,731, 5,786, 5,796 (+10).
- The pattern in the "new dimensions" column is 1, 0, 1, 0, 1, 1, 1, 0. It is
  not "even sizes only" (9 has one) and not "every size from 8 on" (11 has
  none). No rule is claimed.

## What is exact

Every lift and every four-term identity is checked to satisfy Bᵀy = 0 in
exact integer arithmetic (the product is taken in float64, where it is exact
because all partial sums are integers below 2⁵²; the code asserts the bound).

Ranks are computed by elimination modulo the prime p = 1,048,573. A rank
modulo p is a lower bound for the rank over the rationals. The table is
nevertheless exact, for these reasons (also in the module docstring; the csv
column `proved` records which case applies to each row):

- *Dimension, and "lifts plus four-term identities span everything" (all
  sizes).* The identities are the vectors with Bᵀy = 0, so their dimension is
  N − rank(B) ≤ N − rank_p(B). The rows found are identities, so their rank is
  at most the dimension, and at least their rank modulo p. For every size the
  two modular numbers agree, which forces equality throughout.
- *"The lifts span everything" (sizes 5, 7, 11).* The same argument with the
  lifts alone.
- *"The lifts miss exactly one dimension" (sizes 6, 8, 9, 10).* The modular
  rank shows that the lifts have rank at least dimension − 1. That they do not
  have full rank is proved by a *separating vector*: an integer vector u,
  found by exact rational solving (python-flint), on which every single lift
  is zero (checked lift by lift in Python integers) and one four-term
  identity is not. The entries of u have at most two digits.
- Size 4 has no smaller ring, so no lifts.

Not exact, and only reported for comparison: the floating-point ranks of the
first version (singular values), kept for sizes 4 to 9. **They agree with the
exact ranks in every case** (column `float_agrees`), so the table in the log
entry of 2026-12-14 is confirmed.

A second run for sizes 4 to 10 with the prime 1,048,571 gave the same numbers
(not needed for the argument; its csv is not committed).

## What was run

Machine: 4 cores, 15 GB memory, shared with other jobs throughout (load
average 5 to 7), so the times below are upper bounds.

| Command | Time | Peak memory |
|---|---|---|
| `python -m src.stage3_identity_generators 11` (sizes 4–11, one thread) | 0, 0, 0, 0, 1, 5, 45, 780 s per size | 4.75 GB |
| `python -m src.stage3_identity_generators 10 prime=1048571` | under a minute | not measured |
| scratch run of ring 11 with `PRIM` up to size 9 only | 684 s | not measured |

Method at sizes 10 and 11: lifts are built in batches of 4,096 and reduced
against a reduced row echelon basis modulo p held as float64 integers (every
operation exact: entries below 2²⁰, at most 8,192 products per sum). Only the
independent lifts are kept, so the largest array is the basis (5,796 × 7,381).
The dense matrix of all lifts (146,773 × 7,381) is never formed.

The last figure in the list above (5,786 without the size-10 lifts) is also
visible in the committed csv as the entry `9:5786` of `rank_after_each_size`.

## Review

The module was reviewed by independent agents before the final run (one on
the arithmetic of the elimination, one on the logic of the claims). The
elimination was compared with two independent rank computations on 400 random
matrices and found correct. Three defects were confirmed and fixed:

- A prime that divides a minor of the lift matrix (for example 5 or 7) made
  the run stop with an assertion and lose all rows. Now the row says "not
  confirmed … try another prime" and the csv is written after every size.
- The csv gave modular quantities without saying what they prove. The column
  `proved` now does.
- A composite number passed as `prime=` was accepted and gave wrong ranks. It
  is now refused.

## Failures and dead ends

- No approach failed outright. The plan to use a library routine for modular
  rank (python-flint `nmod_mat`) was dropped before trying it: building a
  matrix of 10,000 × 7,381 entries from Python lists costs gigabytes, while
  the float64 elimination needs none of that.
- The first attempt to measure memory with `/usr/bin/time` failed (not
  installed here); Python's own peak-memory figure was used instead.

## Not done

- A second prime at ring size 11 (not needed: the ring-11 row is exact by the
  argument above).
- No proof of *why* the lifts behave this way, and no check against the
  literature. These are computed facts for sizes 4 to 11 only.
- Only one four-term identity per size is lifted. Whether a different choice
  of representatives changes the "rank after each size" figures was not
  examined (the final rank cannot change at sizes where it is the full
  dimension).
