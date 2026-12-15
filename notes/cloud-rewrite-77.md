# Brief 4 — configuration 77's certificate as a combination of chord lifts

Session of 2026-12-15 (cloud, branch `cloud/brief4-rewrite-77`). Code:
`src/stage3_identity_rewrite_r10.py` (new; a copy of
`src/stage3_identity_rewrite.py` reworked for ring size 10). Results:
`results/stage3_identity_rewrite_r10.json` and `.md`. An experiment: no lemma,
no new coverage.

## Short answer

- **Generators at ring size 10: 85,040** after removing duplicates (equal or
  opposite vectors), with 21,699,620 non-zero entries. By ring size of the
  four-term identity that is lifted: 24,650 (size 4), 32,060 (5), 18,600 (6),
  7,140 (7), 2,080 (8), 450 (9), and the 60 four-term identities of size 10.
  Every one was checked to be an identity (B^T g = 0, exact integers).
- **A combination exists.** Exact: modulo the prime 1,048,573 the 603 sums
  have rank 603 and the generators have rank 1,858 = 2,461 − 603, which proves
  that the generators span every identity at ring size 10 over the rationals
  (argument below). And one combination was written down and verified
  exactly (next point).
- **Fewest generators found: 58**, with coefficients ±1/8, ±1/4, ±1/2
  (4, 50 and 4 of them). Verified twice in exact arithmetic: from the
  generator matrix in Python integers on all 2,461 colourings, and again from
  the written description of each term alone. **Not proved minimal**, not even
  for the reduced set it was found on (the solver's lower bound there was 18
  when it hit its time limit), and that reduced set is 691 of the 85,040
  generators.
- **No integer combination was found.** On the three reduced sets tried the
  solver either reported "infeasible" (100, 691 and 936 generators,
  coefficients limited to |c| ≤ 6; floating-point solver verdicts) or ran out
  of time with nothing (4,783 generators, 300 s). This does not show that
  none exists. What is exact: 8·y is an integer combination (the 58 terms
  times 8).
- **Comparison with the direct check.** Checking the certificate directly
  takes 176 sums over its 12 non-zero entries. The combination found uses 58
  lifted identities which together have 3,244 non-zero positions (from 4 to
  196 each) and need fractional coefficients. As it stands this is **not** a
  shorter or more readable proof than the 176 sums.

## What was run

Machine: 4 cores, 15 GB, shared with other jobs (load average about 6 during
these runs, so the times below are for less than one full core). One process
at a time, `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`. Logs are in
`.cache/b4/` (not in the repository).

1. `python -m src.stage3_identity_rewrite_r10 1:merge` — the test at ring
   size 6 the brief asks for. 69 generators, rank 16 = 31 − 15 (spans
   everything). Result: an integer combination of 7 generators, which the
   solver reports optimal for integer coefficients |c| ≤ 6 over all 69
   generators (solver verdict, 61 s); and a rational combination of 6
   generators (coefficients ±1/2, ±1), optimal only for a 22-generator
   neighbourhood. Both verified exactly.
2. `python -m src.stage3_identity_rewrite_r10 77:merge` (defaults: 900 s for
   the column generation, 400 s for reweighting, 300 s per integer
   programme). 24 minutes in all.
3. `python -m src.stage3_identity_rewrite_r10 77:merge --refine 1 --seconds 420 --count-seconds 780`
   — the neighbourhood step only, starting from the combination stored by
   run 2. 13 minutes.
4. `python -m src.stage3_identity_rewrite_r10` (no key) — re-checks every
   stored combination from its text and rewrites the `.md`.
5. `python -m src.test_reducibility` prints `ok`.

No solver call was allowed more than 15 minutes. Total computing for the
brief, failed runs included: about 100 minutes of wall-clock time.

| Step (ring size 10) | Time | Peak memory |
|---|---|---|
| build and deduplicate 85,040 generators, check each is an identity | 10 s | 0.7 GB |
| ranks modulo the prime (sums, then generators sparsest first, stop at 1,858) | 289 s | 0.8 GB |
| linear programmes on sparse generators only (4 of them) | < 10 s | |
| column generation, 4 rounds, stopped by the time limit | 902 s | 1.5 GB |
| reweighting, 3 rounds on 8,000 columns | 235 s | 1.5 GB |
| integer programme, 4,783 columns | 300 s (limit) | 1.5 GB |
| neighbourhood: fewest generators, 691 columns | 780 s (limit) | 0.9 GB |

The largest resident size seen for any run was about 1.6 GB (the first,
abandoned, version).

## Method, and what is exact

**Span (exact).** Identities are the y with B^T y = 0, so their dimension is
2,461 − rank_Q(B) ≤ 2,461 − rank_p(B). Every generator is an identity, so
rank_p(G) ≤ rank_Q(G) ≤ that dimension. The code finds rank_p(B) = 603 and
rank_p(G) = 1,858 = 2,461 − 603, so all of these are equal: the dimension is
1,858 and the generators span it. (Elimination modulo p = 1,048,573 in
float64 arrays; every intermediate value is an integer below 2^53, so the
arithmetic is exact.) The generators were taken sparsest first, which gives
the rank of each sparse family as a by-product:

| Generators with at most … non-zero positions | How many | Rank mod p |
|---|---|---|
| 4 (the four-term identities of size 10) | 60 | 60 |
| 8 | 510 | 390 |
| 16 | 2,270 | 1,302 |
| 32 | 7,210 | 1,811 |
| 64 | 18,100 | 1,856 |
| all | 85,040 | 1,858 |

(The greedy basis needed one generator with 196 positions and one with 1,201
to get from 1,856 to 1,858.)

**The certificate is not a combination of sparse generators (floating
point).** The linear programme "Σ c g = y" restricted to the generators with
at most 8, 16, 32 or 64 positions is reported infeasible by HiGHS each time.
This is a solver verdict; no exact proof (a vector orthogonal to all 18,100
sparse generators but not to y) was produced. If it is right, every
combination must use generators with more than 64 non-zero positions, whose
other positions then have to be cancelled by more generators — which fits the
size of what was found.

**Linear programme (floating point).** Minimise Σ wᵢ|cᵢ| subject to Σ cᵢgᵢ = y
over all 85,040 generators, by column generation: solve on a working set,
price every generator with the dual values, add the 3,000 worst offenders,
repeat. The equations are imposed on 1,858 positions only (the pivot
positions of the echelon form; an identity that vanishes there is zero, by
the span result). The weight wᵢ is the Euclidean length of gᵢ. It stopped at
the 900 s limit after 4 rounds: cost 89.88 with 95 generators, **2,835
generators still pricing in, so not optimal over all generators**.

**Reweighting (heuristic).** Three more linear programmes on the 8,000
working columns with the largest |dual·g|/w, with weights wᵢ/(wᵢ|cᵢ| + ε)
from the previous solution: 82, 80, 80 generators. The 80-generator solution
rounds to fractions with denominators 2, 4, 7, 8, 14, 28 and passes the exact
check.

**Neighbourhood (integer programme, time limit).** Take the 716 colourings
touched by the certificate and the 80-generator combination. 691 generators
have all their non-zero positions among these. On those 691: minimise the
number of generators used (one binary indicator per generator, real
coefficients with |c| ≤ 2). HiGHS stopped at the 780 s limit with 58
generators (lower bound 18). The floating-point coefficients round to
multiples of 1/8 and pass the exact check.

**Exact checks.** `exact_check` recomputes Σ cᵢgᵢ with Python integers on all
2,461 positions. `check_written` recomputes each stored combination from the
text of its terms (words of the four-term identity, ring vertices S, chords
D, sign, coefficient) by the definition of a chord lift, in `Fraction`s,
without the generator matrix. Both pass for the 58-term combination (and for
both ring-6 combinations).

## The combination found

Listed in full in `results/stage3_identity_rewrite_r10.md`. Summary:

- 58 generators: 4 four-term identities of size 10, and lifts of four-term
  identities of size 9 (7 of them), 8 (18), 7 (11) and 6 (18). None from
  sizes 4 or 5.
- Coefficients: −1/2 (3), −1/4 (25), −1/8 (3), 1/8 (1), 1/4 (25), 1/2 (1);
  sum of absolute values 15.
- Non-zero positions per generator: 4 (4 generators), 8 (7), 16 (11), 28 (7),
  32 (7), 56 (2), 64 (5), 80 (2), 112 (5), 160 (4), 196 (4).

## Failed approaches and dead ends

- **First version: the original module's programme, unchanged in form**
  (minimise Σ|cᵢ| with all weights 1, all 2,461 equations, HiGHS default
  simplex). The first linear programme (7,257 columns) finished; the second
  (11,257 columns) had not finished after more than 12 minutes and was
  stopped. On the same 7,257-column programme, with 1,858 independent
  equations, the dual simplex took 291 s and the interior-point method 29 s;
  everything afterwards uses interior point.
- **Weights 1 give useless solutions here.** With interior point: 144.17 with
  1,820 generators on the starting set, 24.58 with 1,858 generators after
  one round, 31,107 generators still pricing in. Unweighted, the programme
  prefers generators with many and large entries and uses a full basis of
  them. Stopped. With Euclidean-length weights the count fell to 114 and 95
  within the same number of rounds. (`--plain 1` reproduces the unweighted
  version.)
- **Column generation did not converge** within 900 s; the optimum of the
  weighted linear programme over all generators is not known.
- **Integer programmes found nothing**: infeasible on the 100 generators used
  by the rational solutions, on the 691- and the 936-generator
  neighbourhoods (all with |c| ≤ 6); time limit with no solution on 4,783
  generators; the 16,257-column working set was skipped as too large. The
  original module's fallback of scaling y by 2 or 6 was not tried at ring
  size 10; the combination found shows that scaling by 8 works.
- **Minimality**: not proved in any sense at ring size 10. The neighbourhood
  programme's bound (18 against 58) is for 691 generators and |c| ≤ 2 only.
- A slip caught before any result was used: the first draft of the
  independent text check floored the fractional coefficients and reported
  mismatches; the check, not the combination, was wrong, and the corrected
  version is `check_written` in the module.

## Housekeeping

- The generator matrix, the greedy basis and the 1,858 independent positions
  are cached in `.cache/b4/rewrite_generators_r10.npz` (built in 5 minutes if
  absent). The independent positions in that file were added by hand from a
  scratch computation (rank of the basis generators' rows) because the first
  version of the module did not store them; a fresh build stores the echelon
  pivots instead, which serve the same purpose. The linear and integer
  programmes do not depend on which independent set is used for their
  correctness, since every result is checked on all positions.
- Run 3 (`--refine`) only recorded its own peak memory (928 MB); the stored
  value for `77:merge` was set by hand to the 1,459 MB of run 2, and the
  module now keeps the larger of the two.
- The `1:merge` entry of the results file is from a full run of the last
  version of the module (run 1, repeated just before the commit).

## Left undone

- The optimum of the linear programme over all generators (needs a solver
  with warm starts, or more time).
- Any lower bound on the number of generators that holds for all 85,040.
- An integer combination of y itself, or a proof that there is none (a
  lattice question: Smith normal form of the generator matrix would settle
  it exactly).
- An exact proof that y is outside the span of the generators with at most 64
  positions.
- Whether fewer generators are possible with a different seed or
  neighbourhood (only one seed, the 80-generator solution, was tried).
- `77:merge` was the only ring-10 certificate run.
