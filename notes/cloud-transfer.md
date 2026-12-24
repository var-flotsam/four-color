# Forced zeros inherited from sub-configurations (ring sizes 11 and 12)

Written 2026-12-24 on branch `brief-12`. Statement and proof:
[draft-transfer-lemma.md](draft-transfer-lemma.md). Test:
`src/test_transfer_lemma.py`. Tables: `results/transfer_r11.csv` (81 rows),
`results/transfer_r12.csv` (175 rows).

**In one line:** the lemma stands, but it covers no configuration, and as a
source of coverage it is a dead end: no inherited merge was found where one
would have been new.

## What was asked

Notation as in L004. For a configuration K with ring size r, Ext(K) is the set
of ring colourings that extend into K, and Z(K) the set of the others that the
counting relations force to zero. A *merge* identifies ring vertices of K. A
*safe* merge (L004, Lemma C) is of use when it has a *target* (a non-extending
ring colouring constant on its blocks) and all its targets lie in Z(K); then
L004, Theorem B, disposes of K. Below, "a merge" means such a merge.

For a small configuration L inside K, the lemma says that a colouring κ of
K's ring is in Z(K) if it does not extend into K and some colouring of the
part between the two rings joins it to a colouring in Z(L). We call these κ
*inherited*. The hope was that a few small pieces L, each with a certificate a
person can read, would account for the merges of many large K. So: how much of
Z(K) is inherited, and does any merge have only inherited targets?

This was counted for the 81 configurations of ring size 11 and the 175 of ring
size 12 in `results/stage3_exact_z_r11.csv` and `..._r12.csv`. The pieces were
all proper sub-configurations of ring size at most 11 that meet RSST's
conditions for a configuration, as listed by `sub_configurations` in
`src/free_completion.py`: 603 different ones up to rotation and reflection.

| Ring size of the piece | 5 | 6 | 7 | 8 | 9 | 10 | 11 | all |
|---|---|---|---|---|---|---|---|---|
| Pieces | 1 | 3 | 5 | 15 | 43 | 130 | 406 | 603 |
| of these with Z(L) not empty | 0 | 0 | 3 | 13 | 34 | 124 | 390 | 564 |

197 pieces have ring size at most 10. Ring 11 uses 178 of them and 323 of ring
size 11; ring 12 uses 169 and 279.

## The result

**Merges.** 48 of the 81 and 93 of the 175 configurations have a merge with
the full Z(K). In 9 and 10 of them Z(K) is already *all* non-extending
colourings, so that L004, Theorem B(a), applies without any merge. In the
other 39 and 83 Z(K) is a proper subset, and the merge is needed.

| | Ring 11 | Ring 12 |
|---|---|---|
| Merges with the full Z(K) | 13,465 | 35,532 |
| of these inherited, pieces of ring size ≤ 9 | 2 | 0 |
| pieces ≤ 10 | 18 | 3 |
| pieces ≤ 11 | 61 | 17 |
| Configurations with an inherited merge, pieces ≤ 11 (merges) | 78 (1), 82 (16), 105 (38), 202 (5), 363 (1) | 109 (3), 236 (11), 383 (3) |
| Among those where Z(K) is a proper subset | **0 of 39** | **0 of 83** |

All eight configurations are among those where Z(K) is everything, so the
inherited merges give nothing there that was not known more simply. For the
39 and 83 an inherited merge was **not found with sub-configurations meeting
RSST's conditions of ring size at most 11 (and other one-hole pieces of ring
size at most 10, see below)**. This is not a proof that there is none: the
lemma allows further pieces, which were not tried.

*How near the 39 and 83 come.* For each configuration take the merge with the
largest inherited share of its targets (pieces ≤ 11). The median of that share
is 0.366 at ring 11 and 0.262 at ring 12; the best are 0.946, 0.919, 0.883 and
0.751, 0.646, 0.615. A merge needs 1.

**Share of Z(K) that is inherited** (pooled: all colourings together; median:
over configurations).

| | pieces ≤ 9 | ≤ 10 | ≤ 11 |
|---|---|---|---|
| Ring 11, all 81: pooled / median | 12.9% / 10.6% | 16.6% / 13.4% | 25.1% / 16.5% |
| the 39 with a merge, Z(K) proper: pooled | 9.3% | 10.4% | 15.6% |
| the 33 without a merge: pooled | 16.6% | 21.9% | 34.0% |
| Ring 12, all 175: pooled / median | 11.8% / 10.8% | 14.2% / 13.5% | 16.5% / 16.0% |
| the 83 with a merge, Z(K) proper: pooled | 8.3% | 9.9% | 11.1% |
| the 82 without a merge: pooled | 19.7% | 22.3% | 26.0% |

At least 90% is inherited (pieces ≤ 11) in 15 configurations of ring 11 (16,
42, 43, 44, 47, 115, 116, 124, 134, 330, 333, 334, 342, 355, 569; all of Z(K)
in 116, 330 and 334) and in 2 of ring 12 (93, 141). None of the 17 has a merge.
The last column is not like for like: it includes pieces with a ring as large
as K's at ring 11, but not at ring 12.

**The pieces are not small.** Eight pieces are enough for the eight
configurations, four for each ring size, with one piece serving two
configurations of ring 11 and configuration 383 needing two. All eight have
ring size 11 and 6 to 8 vertices inside. That is close to K itself, and there
is almost no sharing.

**No contradiction with the lemma.** In all 256 configurations no inherited
colouring lies outside the exact Z(K), and no non-extending colouring met a
pattern in Ext(L).

## Why it is a dead end for coverage

1. Where the merge is needed (Z(K) a proper subset), none was found to be
   inherited: 0 of 39 and 0 of 83, with the pieces named above.
2. The inherited share is larger where it does not help: where Z(K) gives no
   merge, or is everything.
3. Where merges are inherited, Z(K) is everything, and the pieces are nearly as
   large as K, so there is no gain in readability either.

What stays useful is the lemma itself: a statement about how Z behaves under
inclusion, with a formula that turns an exact certificate for L into one for K.

## Exact and floating point

- **Exact:** Z(K) (`results/exact_z_r11`, `exact_z_r12`), the sets Ext, the
  extension of colourings, the test of the merges, and
  `src/test_transfer_lemma.py`.
- **Floating point: every Z(L).** They are verdicts of a linear-programming
  solver; none has an exact certificate. So every inherited set and every count
  of inherited merges above is a floating-point result, although all inherited
  sets lie inside exact ones.

## The review

A second pass with its own code (parser, ring of L, colourings, another solver
for Z(L)) judged that the proof stands. It took the rule for safe merges and
the exact Z(K) from the repository. It found the same numbers

- for pieces of ring size ≤ 9 and ≤ 10 in all 256 configurations;
- for pieces ≤ 11 in 15 configurations: the eight above and 15, 17, 93, 99,
  116, 141, 330;
- for Z(L) of all 197 pieces of ring size ≤ 10 and 140 of the 406 of ring size
  11, the eight pieces included.

Its corrections are worked into this note and the draft: the remark on L = K
in the draft; the numbers of pieces (197, 178, 169; the first count said 198,
181, 172); and the wording of the negative results.

**Pieces that fail RSST's conditions.** The lemma needs only a connected piece
with one hole, not RSST's conditions. The reviewer added all such pieces of
ring size ≤ 10. Compared with RSST pieces ≤ 10:

| | Ring 11 | Ring 12 |
|---|---|---|
| Configurations whose inherited set grows | 73 of 81 | 163 of 175 |
| Inherited colourings, total | 41,816 → 47,124 | 207,500 → 228,599 |
| Inherited merges, total | 18 → 19 | 3 → 3 |
| Inherited merges where Z(K) is a proper subset | 0 → 0 | 0 → 0 |
| Inherited colourings outside Z(K) | 0 | 0 |

The new merge is in configuration 363, where Z(K) is everything. So these
pieces do matter for the size of the inherited set, and "all sub-configurations"
must not be read as "all pieces the lemma allows".

## Not checked

- No exact certificate for any piece; no y_K was built in exact integers for a
  configuration of RSST's list, only for random small graphs.
- Pieces of ring size ≤ 11 were recounted for 15 configurations, not for the
  other 241; 266 of the 406 pieces of ring size 11 have one solver only.
- Not tried at all: pieces of ring size 12 and more (840 different ones of ring
  size 12 meet RSST's conditions), and pieces of ring size 11 and more that
  fail them.
- That eight is the *smallest* number of pieces; only that the eight are enough
  was confirmed.
- Not redone in the review: the check with Euler's formula mentioned in the
  draft, the rule for safe merges, and the exact files of Z(K). The standard
  facts on plane drawings that the draft quotes were not proved again.

## The tables

One row for each configuration. `index`, `ring`: the configuration; `N`: number
of non-extending ring colourings; `Z`: size of the exact Z(K); `occ`: number of
sub-configurations of ring size ≤ 11, with repeats; `nonempty`: those with Z(L)
not empty; `incomplete`: those without a complete answer from the solver
(always 0); `pieces`: different pieces with Z(L) not empty; `safe`: safe
merges; `no_target`: safe merges without any target; `cert_Z`: safe merges with
all targets in Z(K); `inh9`, `inh10`, `inh11`: size of the inherited set with
pieces of ring size ≤ 9, 10, 11; `cert9`, `cert10`, `cert11`: safe merges with
all targets inherited; `outside_Z`: inherited colourings outside Z(K) (always
0); `contract`: number of edges in RSST's contract.

Configuration 99 has one safe merge with no target. The four `cert` columns
count it (`no_target` = 1). It passes for no reason that has to do with Z, so
it is left out of every count in this note.

## How to repeat, and what cannot be repeated

    python -m src.test_transfer_lemma      # about half a minute; ends with ok

It tests the identity and the signs on random graphs in exact integers, not the
counts.

**The counting scripts are not in the repository**, neither the first ones nor
the reviewer's. From the repository alone:

- *can be recomputed from the two tables:* the numbers of configurations and
  merges, the shares of Z(K), the lists of configurations. The columns `N`,
  `Z`, `safe` and `cert_Z` can also be compared with
  `results/stage3_exact_z_r{11,12}.csv` (`nonextending`, `z0_size`,
  `safe_merges`, `with_certificate`; they agree, except that
  `with_certificate` leaves out the merge of configuration 99);
- *cannot be regenerated:* the columns `occ`, `nonempty`, `incomplete`,
  `pieces`, `inh*`, `cert9` to `cert11` and `outside_Z` themselves; the sets
  Z(L); the table of pieces and how many each ring uses; "how near"; the eight
  pieces; and everything about pieces that fail RSST's conditions.
  `sub_configurations` still lists the pieces, so the counts could be made
  anew with new code.
