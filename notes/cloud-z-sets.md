# Symmetry and coincidence checks on the 302 exact forced-zero sets (2026-12-22)

Code: `src/stage3_z_sets.py`. Tables: `results/stage3_z_sets.csv` (one row
per configuration, 302 rows) and `results/stage3_z_pairs.csv` (69 rows: one
per pair and ring map under which the two Ext sets or the two Z sets are
equal or nested). Ring sizes 6 to 12; nothing at ring 13 or 14.

Everything below is exact comparison of finite sets of colouring ids. No
solver, no relation matrix, no floating point.

## What is trusted and shared

- **Z**: the `z0` line of the stored file named in column `file` of
  `results/stage3_exact_z_r{RING}.csv`. The file's sha256 and the set size
  are compared with the row (all 302 agree). That each file passes
  `src/check_exact_z.py` is taken from the row (`exact = yes`); it was not
  run again here.
- **Ext**: `.cache/rounds_r{RING}.npz`, entry 0 = extends. Its size equals
  the count `a` of the data file for all 302. With the option `recompute`
  it was also compared with `extendable_ids` of `src/reducibility.py` for
  all 302: equal (log `b10_zsets_recompute.log`).
- **Colouring ids**: positions in `canonical_colorings(RING)`.

These three are shared by the checker and by any second verifier reading
the same files. The tests of section 1 are a check of them that does not
go through the relation matrix.

Ring maps: positions 0 .. r-1; `rot s` is i -> i+s, `ref s` is i -> s-i; a
colouring is moved by new[g(i)] = old[i] and renamed. `selftest` checks the
id permutations against the definition written out again and checks the
group law, for ring sizes 4 to 8.

## 1. Stabiliser of Ext, invariance of Z, automorphisms

Z is determined by Ext and the relation matrix, and the dihedral maps
permute the non-crossing partitions, so a map that fixes Ext must fix Z.

**Not checked by code:** that premise. The module never loads the relation
matrix or the partitions; that the matrix is carried to itself by every
ring map is an argument on paper (a ring map carries a non-crossing
partition to a non-crossing partition, and a colouring compatible with one
to a colouring compatible with the image). With 0 failures this changes no
verdict below. It matters for reading a future failure: besides Ext, the
numbering and the stored Z, a relation matrix that is not symmetric as
built would be a fourth possible cause, and this module could not tell it
apart. The same holds for the monotonicity derivation of section 2, which
is an argument in the docstring, not a computation.

| ring | configurations | Stab(Ext) of order 1 | 2 | 4 | non-identity maps tested on Z | failures |
|---|---|---|---|---|---|---|
| 6 | 1 | 0 | 0 | 1 | 3 | 0 |
| 7 | 1 | 0 | 1 | 0 | 1 | 0 |
| 8 | 5 | 0 | 3 | 2 | 9 | 0 |
| 9 | 8 | 4 | 4 | 0 | 4 | 0 |
| 10 | 31 | 13 | 17 | 1 | 20 | 0 |
| 11 | 81 | 67 | 14 | 0 | 14 | 0 |
| 12 | 175 | 160 | 15 | 0 | 15 | 0 |
| all | 302 | 244 | 54 | 4 | 66 | 0 |

**Result: no failure.** Z is invariant under Stab(Ext) for all 302.

**How much this tests.** Only the 58 configurations with a non-trivial
stabiliser are tested at all; for the other 244 the test is empty. For the
58, a wrong Z is seen unless the error is itself symmetric. Measured by
`python -m src.stage3_z_sets planted` (log `b10_zsets_planted.log`): for
each of the 58, every change of Z by a single colouring is made in turn and
the changed set tested, all cases, no sampling.

| ring | configurations tested | one colouring removed from Z: seen / cases | one non-extending colouring added: seen / cases |
|---|---|---|---|
| 6 | 1 | 0 / 1 | 12 / 14 |
| 7 | 1 | 22 / 24 | 26 / 28 |
| 8 | 5 | 428 / 462 | 370 / 417 |
| 9 | 4 | 1,602 / 1,641 | 668 / 678 |
| 10 | 18 | 16,178 / 16,672 | 16,468 / 17,168 |
| 11 | 14 | 35,896 / 36,156 | 48,042 / 48,366 |
| 12 | 15 | 107,808 / 109,016 | 168,158 / 170,304 |
| all | 58 | 161,934 / 163,972 | 233,744 / 236,975 |

This measures single-colouring errors only. Because the stored Z is
invariant, such an error is missed exactly when the colouring is fixed by
every map of the stabiliser; that is true by construction, and the command
counts the disagreements between the two (0) only as a check of itself. An
error that is a union of whole orbits of the stabiliser is never seen, and
nothing here says how likely such an error is. (A first version of this
measurement, made by hand on the first 200 colourings of each tested Z at
rings 10 and 11, gave 3,350 of 3,465 and 2,173 of 2,212; it was not kept
as code and is replaced by the table.)

Order 4: configurations 1 (ring 6: rot 0, rot 3, ref 1, ref 4), 3 and 4
(ring 8), 325 (ring 10: rot 0, rot 5, ref 0, ref 5). The order-2
stabilisers are reflections except for three at ring 10 and two at ring 12
(a half turn).

Stab(Z) is larger than Stab(Ext) for one configuration only: 1 (ring 6),
whose Z is the single colouring 0 (ababab), fixed by all 12 maps.

**Automorphisms.** `automorphisms` lists all automorphisms of the graph of
the free completion by backtracking on the adjacency lists (no rotation
system, ring not assumed fixed); each result is checked again by
`is_automorphism`. Over the 302 configurations there are 368 automorphisms.
All 368 map the ring onto itself, all induce dihedral ring maps, all fix
Ext. For every configuration

- the set of induced ring maps equals that of `symmetries` in
  `src/certificate.py` (which searches one interior map per ring map), and
- it equals Stab(Ext), and the number of automorphisms equals the order of
  Stab(Ext): no dihedral map fixes Ext without coming from an automorphism,
  and no automorphism other than the identity fixes the ring pointwise.

## 2. Pairs of configurations of the same ring size

Compared: every pair, as stored and under each of the 2r maps applied to
the second configuration.

**No two configurations have the same Ext, and no two have the same Z**,
neither as stored nor up to ring maps. So there are 302 distinct Ext and
302 distinct Z; every class has one member. In particular no class "same Z,
different Ext" exists, and the test "same Ext gives same Z" had no case.

**No Ext is contained in another** (under any map), for any pair. So the
monotonicity statement

    g.Z(L) minus Ext(K) is inside Z(K)   whenever Ext(K) contains g.Ext(L)

(proof in the docstring; K the configuration with the larger Ext) had its
premise satisfied only with K = L, where it is the invariance test of
section 1: 66 cases, 0 failures. Between different configurations it was
tested on every ordered pair and every map, and **there was nothing to
test** (0 comparable pairs). It is not evidence for anything beyond
section 1.

**The named pairs.** "Differ in" counts colourings in one set and not the
other.

| pair | ring | Ext sizes | Z sizes | Ext differ, stored | Z differ, stored | Z in common, stored | fewest Z differences over the maps | most Z in common over the maps |
|---|---|---|---|---|---|---|---|---|
| 9 / 10 | 10 | 630 / 630 | 690 / 690 | 576 | 772 | 304 | 772 (as stored) | 304 |
| 70 / 71 | 11 | 1,716 / 1,716 | 3,280 / 3,280 | 1,494 | 2,918 | 1,821 | 2,312 (ref 6) | 2,124 |
| 330 / 404 | 11 | 1,287 / 1,245 | 10 / 125 | 1,932 | 135 | 0 | 133 (rot 3) | 1 |

- **70 and 71: the sets Z are not the same set**, as stored or under any
  ring map; they share at most 2,124 of 3,280 colourings. This answers the
  question left open in `notes/cloud-exact-z-small-rings.md`.
- 9 and 10: not the same either.
- 330 and 404 do not have equal sizes in the csv (Z 10 against 125, Ext
  1,287 against 1,245); the brief's remark is wrong for this pair. Their Z
  are almost disjoint.

Other pairs with equal Z size (all different sets under every map): ring
11: 54/72, 59/572; ring 12: 144/246, 173/174, 175/176, 351/352, 375/376,
391/393 (391 and 393 both have Z = all non-extending colourings). Details
in `.cache/logs/b10_zsets_full.log` and by `pair RING K L`.

**Strict inclusions of Z** (under some map): 28 pairs, none with an
inclusion of the Ext sets in either direction. In 15 of them the larger Z
is all non-extending colourings of its configuration, so the inclusion
says only that the smaller Z avoids the other's Ext.

- Ring 10: Z(327) in Z(329) (as stored; 329 has Z = all).
- Ring 11: Z(330), 10 colourings, lies in a map of Z of 17, 21, 57, 59,
  70, 71, 78, 130, 136, 242, 335, 338, 350, 363, 368, 405, 424, 583, 622
  (as stored for 71 and 350); Z(334), 44 colourings, in 78 and 405.
- Ring 12: Z(141), 60 colourings, in 98, 99 (as stored), 236; Z(410), 43
  colourings, in 98, 236, 383. All four larger ones have Z = all.

The maps and the overlap counts are the rows of
`results/stage3_z_pairs.csv`. No Z is empty.

## 3. Per ring size

| ring | configurations | distinct Z stored | distinct Z up to maps | Z = all of N | colourings | in no Z | in no Z under any map | in every Z | non-extending for every configuration |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 1 | 1 | 1 | 0 | 31 | 30 | 30 | 1 | 15 |
| 7 | 1 | 1 | 1 | 0 | 91 | 67 | 42 | 24 | 52 |
| 8 | 5 | 5 | 5 | 1 | 274 | 35 | 1 | 0 | 46 |
| 9 | 8 | 8 | 8 | 3 | 820 | 15 | 0 | 1 | 150 |
| 10 | 31 | 31 | 31 | 5 | 2,461 | 0 | 0 | 0 | 142 |
| 11 | 81 | 81 | 81 | 9 | 7,381 | 0 | 0 | 0 | 183 |
| 12 | 175 | 175 | 175 | 10 | 22,144 | 0 | 0 | 0 | 171 |

"In no Z under any map": in no g.Z(K) for any K of that ring size and any
map g. At rings 6 and 7 there is one configuration, so the columns say
little. Ring 8: the one colouring in no image is id 217. Ring 9: the one
colouring in every Z as stored is id 681 (it is not in every image). From
ring 10 on every colouring is in some Z and none is in all, although 142
to 183 colourings extend into no configuration of the ring size. The id
lists: `python -m src.stage3_z_sets ids RING`.

## What this does and does not give

- The 58 exact sets with a symmetric Ext pass a necessary condition that
  the checker does not test. The other 244 are untouched by it.
- Ext of the cache, the data file's counts and `extendable_ids` agree for
  all 302; every dihedral symmetry of Ext comes from an automorphism.
- No identity-based statement can serve two of these 302 configurations
  merely because their Z coincide: no two Z coincide, even up to ring maps.
  Whether one identity serves several configurations is a different
  question (it needs a common subset of their Z, not equal Z) and was not
  examined here.
- Rings 13 and 14 were not touched.

## Limits and failures on record

- The monotonicity test between different configurations had no case. It
  is reported as empty, not as passed.
- The invariance test is empty for 244 configurations.
- That the stored files pass the checker was not re-run; the rows are
  trusted for it. Only sha256 and set size were compared.
- The premise on the relation matrix (section 1) is not checked by code.
- The brief's remark that 330 and 404 have equal sizes is not what the csv
  says.
- An import on Windows was not tried; the module has no `fcntl` or
  `resource` import and uses only numpy and the standard library.
- `/usr/bin/time` and `column` are not installed in the session; peak
  memory (95 MB for the full run) was read from the resource usage of a
  child process.
- After review: `pair` and `ids` returned exit status 0 whatever the
  analysis found, and `automorphisms` would have stopped silently at
  100,000 results (the largest count in the data is 4). Both corrected:
  the two commands print and return failures, the search raises instead
  of cutting the list. The csv files did not change (byte-identical).

## Repeat

From the repository root, with `.cache/rounds_r{6..12}.npz` and the ring-12
files of `.cache/exact_z_r12/` present:

    python -m src.stage3_z_sets selftest
    python -m src.stage3_z_sets              # writes the two csv files, 8 s
    python -m src.stage3_z_sets recompute    # also recomputes Ext, 25 s
    python -m src.stage3_z_sets planted      # the table of section 1
    python -m src.stage3_z_sets pair 11 70 71
    python -m src.stage3_z_sets ids 8

Exit status 1 if any test fails. Logs: `.cache/logs/b10_zsets_full.log`,
`b10_zsets_full2.log` (after the corrections; equal apart from timings),
`b10_zsets_recompute.log`, `b10_zsets_planted.log`.
