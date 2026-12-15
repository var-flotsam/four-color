# Brief 5 — the certificates of configurations 1, 5 and 8 as combinations of lifts

Cloud session of 2026-12-15. Code: `src/stage3_identity_rewrite.py` (rewritten).
Results: `results/stage3_identity_rewrite.json` and `.md`. An experiment, not a
lemma; no new coverage.

## Outcome in one paragraph

All three certificates now have an exactly verified combination of chord lifts
of four-term identities. For configuration 1 the smallest number of generators
is settled exactly: 6 with coefficients in halves, 7 with integer coefficients,
against 12 sums. For configurations 5 and 8 the combinations found are long:
110 and 123 generators, against 65 and 83 sums and against 22 and 28 entries.
These two are **not** shown to be the shortest (the proved lower bound is 4),
so "rewriting as lifts is longer than the list of sums at ring size 8" is what
was found, not what was proved.

## What was run

Machine: 4 cores, 15 GB, shared with other jobs (load average 5.5 to 7 during
all runs). One process at a time, `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`.

    python -m src.stage3_identity_rewrite 1:merge 5:merge 8:merge     # 16 min 10 s wall, 13 min 32 s CPU
    python -m src.stage3_identity_rewrite --verify                    # 0.6 s
    python -m src.test_reducibility                                   # ok

Limits in the first command (defaults of the module): heuristic search 300 s
per certificate (wall clock, so the number of restarts depends on the load: 10
restarts for `5:merge`, 12 for `8:merge`; random seed 0); exhaustive search up
to 6 generators at ring size 6 and up to 3 at ring size 8. Memory stayed far
below 2 GB (the largest arrays are 183 × 2,535 integers).

After that run two lines of the module changed that do not touch the
computation (the `--verify` mode was added and an unused variable removed); the
results files are those of the run.

## Results

"Sums" is the number of non-empty sums the direct check Bᵀy = 0 adds up (the
number printed in `results/stage3_small_identities.md`); ring size 6 has 15
sums in all, ring size 8 has 91.

| Certificate | Ring | Entries | Sums | Generators (best found) | Coefficients | Best with integer coefficients | Smallest proved? |
|---|---|---|---|---|---|---|---|
| `1:merge` | 6 | 6 | 12 | 6 | 1/2 (three times), ±1 | 7 (coefficients ±1, ±2) | yes, both (exact) |
| `5:merge` | 8 | 22 | 65 | 110 | denominators 1 and 2, largest 14 | none found | no; at least 4 (exact) |
| `8:merge` | 8 | 28 | 83 | 123 | denominators 1 and 2, largest 15 | none found | no; at least 4 (exact) |

The combinations themselves are in `results/stage3_identity_rewrite.md` (every
term with its four-term identity, ring vertices and chords) and in the json.

By ring size of the lifted four-term identity: `1:merge` (6 generators) uses 2
of size 4, 3 of size 5, 1 of size 6; `5:merge` uses 15 of size 5, 54 of size 6,
33 of size 7, 8 of size 8; `8:merge` uses 1 of size 4, 21 of size 5, 43 of
size 6, 50 of size 7, 8 of size 8.

### What is exact

- **Every generator is an identity** (Bᵀg = 0 in integers), as before.
- **An integer combination exists for every integer identity at ring sizes 6
  and 8.** The Smith normal form of the generator matrix (python-flint, exact)
  has rank 16 at ring size 6 and 183 at ring size 8, equal to the number of
  independent identities (colourings minus the exact rank of B), and all
  non-zero invariant factors are 1. So the generators span the full lattice of
  integer identities; in particular each of the three certificates is an
  integer combination of generators. 22 s at ring size 8.
- **Every reported combination is verified exactly**, twice: by the module
  when it is found (coefficients by fraction-free elimination, then
  Σ cᵢgᵢ = y in integers), and by `--verify`, which rebuilds each generator
  from its written description alone and compares with the stored certificate.
- **Configuration 1, smallest number of generators.** An exhaustive search
  over sets of generators (exact: every zero test is the vanishing of a minor
  of at most 7 columns with entries of absolute value at most 2, hence below
  the prime 2³¹ − 1 in absolute value) finds: no set of 1, 2, 3, 4 or 5
  generators spans the certificate; exactly 4 sets of 6 linearly independent
  generators do, and all four need the coefficient 1/2. So the smallest number
  is 6 with rational coefficients and, because a combination with 7 generators
  and integer coefficients was found, 7 with integer coefficients. No bound on
  the size of the coefficients is assumed. 195 s for the sets of 6.
- **Configurations 5 and 8, lower bound.** The same search shows that no set
  of 1, 2 or 3 generators spans either certificate (75 s and 60 s). Nothing
  beyond that: sets of 4 would take hours in this form.

### What is only a search result

The combinations with 110 and 123 generators come from a local search: start
from a basic solution of G c = y (sparse generators tried first), exchange one
generator at a time, always the exchange that leaves the fewest non-zero
coefficients, allow 30 sideways moves, restart with another order. It runs
modulo two primes and its output is only a proposal for the exact solver.
It is weak: at ring size 6 single restarts end anywhere between 6 and 10
generators while the true minimum is 6. **Not found is not "does not exist":
much shorter combinations for 5 and 8 are not excluded**, and neither is one
with integer coefficients and about as many generators.

No explicit combination with integer coefficients was produced at ring size 8.
One exists (Smith normal form above). What the found combinations give
directly is an integer combination for 2y (all denominators are 1 or 2).

## Failed approaches and dead ends

Scratch scripts, not in the repository; logs were kept under `.cache/b5/`
(not committed), so the numbers in this section cannot be regenerated from the
committed code. Solver verdicts here are floating point (HiGHS through
`scipy.optimize.milp`, default tolerances), wall-clock limits under load 6–7.

1. **Integer programme minimising the number of generators** (integer
   coefficients c = p − n, a binary indicator per generator, |c| ≤ L).
   - Ring size 6 (`1:merge`): L = 1 gives 8 generators (2.8 s, reported
     optimal); L = 2 gives 7 (16.5 s, reported optimal); L = 6 gives 7 after
     120 s, limit reached, bound 5, not closed. With real coefficients, |c| ≤ 6:
     6 generators with coefficients ±1 and 1/2 (26 s, reported optimal). All
     consistent with the exact result above, which supersedes them.
   - Ring size 8, all 2,534 generators, L = 1: no feasible point and no bound
     after 300 s, for `5:merge` and for `8:merge`.
   - Ring size 8, `5:merge`, the 560 generators lifted from sizes 6 and 8
     (whose integer span contains the certificate, see 5), L = 2: neither the
     version minimising Σ|c| (the formulation committed before this session)
     nor the one minimising the number of generators found a feasible point in
     150 s each.
   This is why the integer programme was removed from the module.
2. **Linear programme minimising Σ|c|, reweighted** (weights 1/(|c| + 0.001),
   8 rounds, 6 random starts), `5:merge`: every solution had 183 non-zero
   coefficients, i.e. a full basis; no sparsity at all. An integer programme on
   the 680 generators these solutions touched found nothing with integer
   coefficients (L = 1, 2; 120 s each) and 182 generators with real
   coefficients (bound 3).
3. **Greedy and beam search** (subtract ±1 or ±2 times a generator, keep the
   residuals with fewest non-zero entries or smallest Σ|entry|, beam width up
   to 40, depth 80): never reached zero, not even for `1:merge`.
4. **Generators supported near the certificate.** Generators whose non-zero
   positions lie inside the certificate's own: none. Growing the set of
   positions by generators at least half inside it reaches all colourings
   within three rounds without the certificate entering the span of the
   generators inside (true at ring size 6 too: 30 of 31 colourings were needed
   before it did). The rewriting is not local.
5. **Smaller families of generators** (exact, Hermite normal form, ring size 8).
   - Four-term identities of size 8 with lifts from size 4 only: rank 181 of
     183, and the lattice has invariant factors 5 and 15, so even inside its
     span integer combinations fail.
   - With lifts from sizes 4 and 5: rank 181, invariant factors 3.
   - With lifts from sizes 4 and 6 (1,366 generators): rank 183, all invariant
     factors 1. So sizes 5 and 7 are not needed for existence.
   - Lifts from sizes 6, 7 and size-8 identities without size 4 and 5 (728
     generators), or sizes 6 and 8 only (560): rank 182; `5:merge` is in the
     integer span, `8:merge` is not in the rational span. `8:merge` enters once
     the lifts of the ring-4 identity with no chord or one chord and 172 or 214
     non-zero entries are added.
   - Generators with at most 16 non-zero entries (632): rank 181, neither
     certificate in the span.
   None of this was turned into a shorter combination.
6. **A bug caught by the exact check.** The first local search worked modulo
   the single prime 2³¹ − 1 and returned, for `5:merge`, a "combination" of 173
   generators that is one only modulo that prime (exact rank of generators with
   the certificate: 174). Cause: the search compares on the order of 10⁸ pairs
   of residues per step, so chance coincidences modulo a 31-bit prime are
   expected. The committed search uses two primes together; in the final run no
   proposed support failed the exact check (0 of 598 checked).

## Facts from the earlier session: what was re-verified

- Ring size 6 has 16 independent identities, ring size 8 has 183: re-verified
  exactly (python-flint rank of B over the integers).
- "The generators span every identity over the rationals at sizes 6 and 8":
  re-verified exactly, and strengthened to the integers (Smith normal form).
- "Chord lifts of the one ring-4 identity have rank 15 at size 6" and "lifts
  of one representative identity each from sizes 4 and 6 have rank 182 at size
  8": **not** re-verified in that form. What was computed here uses all
  four-term identities of each size, not one representative (item 5).

## Not done

- No proof of minimality for 5 and 8, and no serious lower bound (4 against
  110 and 123).
- No explicit integer combination for 5 and 8.
- No search that exploits the symmetry of the certificates (the merges
  1~7 2~6 3~5 and 1~3~5~7 are symmetric under reflections of the ring), and no
  attempt to choose generators by hand.
- A stronger exact solver was not available (`scipy`'s HiGHS interface accepts
  no starting solution, so a combination found by the local search could not be
  handed to the integer programme as a start).
- `77:merge` (ring size 10) belongs to brief 4 and was not run. Brief 4 edits
  the same module; this version replaces the function `rewrite` and the
  command line, so the two patches will conflict in
  `src/stage3_identity_rewrite.py`.
- Total compute in this session, exploration included: about 70 minutes of the
  90 allowed.

## Reading

For the Birkhoff diamond the rewriting is a real saving on paper: 6 lifts (or
7 with whole-number coefficients) instead of 12 sums, each lift with a short
proof. At ring size 8 the only combinations found are longer than both the
certificate's sums (65, 83) and the complete list of sums (91), so on this
evidence the idea in the log entry of 2026-12-14 ("replace the sums by a few
lifts") does not pay at ring size 8. The evidence is one weak search; the
question whether short combinations exist there is open.
