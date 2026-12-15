"""Write stored certificates as combinations of chord lifts of four-term identities.

Usage:  python -m src.stage3_identity_rewrite KEY [KEY ...] [--seconds N] [--exhaust K] [--seed N]
        e.g.  python -m src.stage3_identity_rewrite 1:merge 5:merge 8:merge
        python -m src.stage3_identity_rewrite --verify     (re-check the results file, exact)

An experiment (see notes/log.md, 2026-12-14 and 2026-12-15, and notes/cloud-rewrite-158.md), not a lemma.

Generators at ring size r:
  * every four-term identity of ring size r (`four_term` in stage3_identity_generators);
  * every chord lift (S, D) to ring size r of every four-term identity of a ring size m < r.
Each generator is checked to be an identity (B^T g = 0, exact integers).

What is computed for a certificate y (keys of results/stage3_small_identities.json):

1. `lattice` (exact, python-flint): the Smith normal form of the generator matrix. If all its
   non-zero invariant factors are 1 and its rank is the dimension of the space of identities,
   then every integer identity, y included, is an INTEGER combination of generators.
2. `search` (heuristic): a combination with few generators. Every solution with the fewest
   generators uses linearly independent ones, so it is a basic solution of G c = y; the search
   walks from one basic solution to another by exchanging one generator at a time, taking the
   exchange that leaves the fewest non-zero coefficients. It works modulo two primes; nothing it
   returns is trusted.
3. `solve_exactly` (exact): the coefficients on the support that the search returns, as
   fractions, by fraction-free elimination; `check` then verifies sum_i c_i g_i = y in integers.
   Only combinations that pass are written out.
4. `spanning_sets` (exact): every set of exactly k linearly independent generators whose span
   contains y (and no proper subset's does), by exhaustive search. Exact because every zero test
   is the vanishing of a minor of at most k+1 columns, whose absolute value is below the prime.
   If there is none for k = 1, ..., K, no combination with rational coefficients uses K or fewer
   generators. Affordable up to k = 6 at ring size 6 and k = 3 at ring size 8.

The number of generators is proved smallest only where step 4 reaches it; otherwise the note
says "not proved". An earlier version used linear and integer programmes (scipy.optimize.milp);
they are gone from this module because they did not finish at ring size 8 (see the note).

Writes results/stage3_identity_rewrite.json and .md.
"""
from __future__ import annotations

import itertools
import json
import math
import os
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from flint import fmpz_mat

from .stage3_identity_generators import FACT, canon, chord_sets, colourings, four_term, relations, show

RES = Path(__file__).resolve().parent.parent / "results"
P1 = 2147483647   # 2^31 - 1, prime
P2 = 2147483629   # 2^31 - 19, prime


def generators(r: int, cols, B, sizes=None):
    """returns (sparse matrix, one generator per column; list of descriptions)"""
    data, rows_i, cols_i, desc = [], [], [], []
    seen = set()

    def add(y, d):
        nz = np.flatnonzero(y)
        if len(nz) == 0:
            return
        vals = y[nz]
        if vals[0] < 0:
            vals = -vals
            d = dict(d, sign=-1)
        key = (tuple(nz.tolist()), tuple(vals.tolist()))
        if key in seen:
            return
        seen.add(key)
        j = len(desc)
        rows_i.extend(nz.tolist())
        cols_i.extend([j] * len(nz))
        data.extend(vals.tolist())
        desc.append(d)

    def words(cm, z):
        return {show(cm[i]): int(z[i]) for i in np.flatnonzero(z)}

    for z in four_term(r, cols, B):
        add(z, dict(m=r, identity=words(cols, z), S=None, D=[], sign=1))
    for m in range(r - 1, 3, -1):
        if sizes is not None and m not in sizes:
            continue
        cm = colourings(m)
        Bm = relations(m, cm)
        idx = {k: i for i, k in enumerate(cm)}
        T = four_term(m, cm, Bm)
        for S in itertools.combinations(range(r), m):
            sub_i = np.full(len(cols), -1)
            w = np.zeros(len(cols), dtype=np.int64)
            for i, k in enumerate(cols):
                sub = tuple(k[v] for v in S)
                if all(sub[j] != sub[j - 1] for j in range(m)):
                    sub_i[i] = idx[canon(sub)]
                    w[i] = FACT[4 - len(set(sub))] // FACT[4 - len(set(k))]
            ok = sub_i >= 0
            masks = [(D, np.array([all(k[u] != k[v] for u, v in D) for k in cols])) for D in chord_sets(r, S)]
            for z in T:
                base = np.zeros(len(cols), dtype=np.int64)
                base[ok] = z[sub_i[ok]] * w[ok]
                if not base.any():
                    continue
                for D, mask in masks:
                    add(base * mask, dict(m=m, identity=words(cm, z), S=[v + 1 for v in S],
                                          D=[[u + 1, v + 1] for u, v in D], sign=1))
    G = sp.csc_matrix((data, (rows_i, cols_i)), shape=(len(cols), len(desc)), dtype=np.int64)
    assert (G.T @ B).nnz == 0 if sp.issparse(G.T @ B) else not (G.T @ B).any(), "a generator is not an identity"
    return G, desc


def lattice(G, B) -> dict:
    """exact: rank and invariant factors of the generator matrix, rank of B"""
    S = fmpz_mat(G.toarray().T.tolist()).snf()
    diag = [abs(int(S[i, i])) for i in range(min(S.nrows(), S.ncols()))]
    factors = sorted({d for d in diag if d})
    rank = sum(1 for d in diag if d)
    identities = B.shape[0] - fmpz_mat(B.tolist()).rank()
    return dict(generators=int(G.shape[1]), rank=rank, identities=int(identities), invariant_factors=factors,
                all_integer_identities_are_integer_combinations=bool(rank == identities and factors == [1]))


def inv_mod(a, p):
    """elementwise inverse modulo the prime p of an int64 array with entries in 1..p-1"""
    r = np.ones_like(a)
    b = a.copy()
    e = p - 2
    while e:
        if e & 1:
            r = r * b % p
        b = b * b % p
        e >>= 1
    return r


def pivot(T, row, col, p):
    T[row] = T[row] * pow(int(T[row, col]), p - 2, p) % p
    f = T[:, col].copy()
    f[row] = 0
    return (T - f[:, None] * T[row][None] % p) % p


def tableau(Gd, y, order, p):
    """reduced row echelon form modulo p of [G[:, order] | y]; row i has its pivot in column basis[i]"""
    M = np.concatenate([Gd[:, order], np.asarray(y)[:, None]], axis=1).astype(np.int64) % p
    basis, row = [], 0
    for j in range(M.shape[1] - 1):
        nz = np.flatnonzero(M[row:, j])
        if len(nz) == 0:
            continue
        i = row + int(nz[0])
        if i != row:
            M[[row, i]] = M[[i, row]]
        M = pivot(M, row, j, p)
        basis.append(j)
        row += 1
        if row == M.shape[0]:
            break
    if M[row:, -1].any():
        raise ValueError("y is not in the span of the generators (modulo p)")
    return M[:row], basis


def search(Gd, y, order, rng, deadline, plateau: int = 30):
    """heuristic. Returns (candidate supports, number of exchanges): the columns with non-zero
    coefficient in the basic solutions that were the smallest so far when met. Arithmetic modulo P1 and P2 together (one
    prime of this size is not enough: the search compares about 10^8 pairs of ratios per step,
    and a first version with P1 alone returned a support that failed the exact check)."""
    T1, basis = tableau(Gd, y, order, P1)
    T2, basis2 = tableau(Gd, y, order, P2)
    if basis != basis2:
        return [], 0
    N = T1.shape[1] - 1
    found, best, stall, steps = [], None, 0, 0
    while True:
        c1, c2 = T1[:, -1], T2[:, -1]
        S = np.flatnonzero(c1)
        s = len(S)
        support = tuple(sorted(int(order[basis[i]]) for i in S))
        if best is None or s < best:
            best, stall = s, 0
        if s <= best and support not in found:
            found.append(support)
        if s < 2 or time.time() > deadline:
            break
        D1, D2 = T1[S, :N], T2[S, :N]
        nz = D1 != 0
        key = (c1[S][:, None] * inv_mod(np.where(nz, D1, 1), P1) % P1) * (1 << 31) \
            + c2[S][:, None] * inv_mod(np.where(D2 != 0, D2, 1), P2) % P2
        key = np.where(nz, key, -1 - np.arange(s)[:, None])       # ratio c_i / d_i, or a value equal to no other
        ks = np.sort(key, axis=0)
        run = np.ones(N, dtype=np.int64)
        gain = np.where(ks[0] >= 0, 1, 0)
        theta = ks[0].copy()
        for i in range(1, s):
            run = np.where(ks[i] == ks[i - 1], run + 1, 1)
            better = (run > gain) & (ks[i] >= 0)
            gain = np.where(better, run, gain)
            theta = np.where(better, ks[i], theta)
        outside = (T1[:, :N] != 0).sum(axis=0) - nz.sum(axis=0)
        new = np.where(gain > 0, s - gain + outside + 1, 10 ** 9)   # non-zero coefficients after the exchange
        new[basis] = 10 ** 9
        m = int(new.min())
        if m > s or (m == s and stall >= plateau):
            break
        if m == s:
            stall += 1
        e = int(rng.choice(np.flatnonzero(new == m)))
        row = int(S[rng.choice(np.flatnonzero(key[:, e] == theta[e]))])
        if T2[row, e] == 0:
            break
        T1, T2 = pivot(T1, row, e, P1), pivot(T2, row, e, P2)
        basis[row] = e
        steps += 1
    return found, steps


def solve_exactly(Gd, y, support):
    """the unique fractions c with sum_j c_j G[:, support_j] = y, or None (dependent columns, or y not in their span)"""
    k = len(support)
    A = fmpz_mat([[int(Gd[i, j]) for j in support] + [int(y[i])] for i in range(Gd.shape[0])])
    R, den, rank = A.rref()
    if rank != k or any(int(R[i, i]) != int(den) for i in range(k)):
        return None
    return [Fraction(int(R[i, k]), int(den)) for i in range(k)]


def check(Gd, y, support, coeffs) -> bool:
    """exact: sum_j c_j g_j = y, in integers after clearing denominators"""
    den = 1
    for f in coeffs:
        den = den * f.denominator // math.gcd(den, f.denominator)
    total = [0] * Gd.shape[0]
    for j, f in zip(support, coeffs):
        mult = int(f * den)
        for i in np.flatnonzero(Gd[:, j]):
            total[i] += int(Gd[i, j]) * mult
    return all(total[i] == int(y[i]) * den for i in range(len(total)))


def spanning_sets(Gd, y, k: int, deadline: float):
    """exact. Returns (sets, complete): every set of exactly k linearly independent columns of G
    whose span contains y while no proper subset's does, each with its coefficients; `complete`
    is False if the deadline stopped the search."""
    p = P1
    big = max(int(np.abs(Gd).max()), int(np.abs(y).max()))
    assert (big * math.sqrt(k + 1)) ** (k + 1) < p, "minors could reach the prime: zero tests would not be exact"
    R0 = np.vstack([Gd.T.astype(np.int64) % p, np.asarray(y, dtype=np.int64)[None] % p])
    n = R0.shape[0] - 1
    rnd = np.random.default_rng(12345).integers(1, p, size=R0.shape[1])
    candidates, complete = [], True

    def last_two(R, chosen, start):
        R2 = pivot(R.copy(), n, int(np.flatnonzero(R[n])[0]), p)[start:n]
        rows = np.flatnonzero(R2.any(axis=1))
        if len(rows) < 2:
            return
        M = R2[rows]
        lead = M[np.arange(len(M)), (M != 0).argmax(axis=1)]
        h = (M * inv_mod(lead, p)[:, None] % p * rnd % p).sum(axis=1) % p     # equal for proportional rows
        _, inverse, counts = np.unique(h, return_inverse=True, return_counts=True)
        for g in np.flatnonzero(counts > 1):
            for a, b in itertools.combinations((rows[inverse == g] + start).tolist(), 2):
                candidates.append(tuple(chosen) + (a, b))

    def rec(R, chosen, start, left):
        nonlocal complete
        if left == 2:
            last_two(R, chosen, start)
            return
        for j in range(start, n - left + 1):
            if time.time() > deadline:
                complete = False
                return
            if not R[j].any():
                continue
            R1 = pivot(R.copy(), j, int(np.flatnonzero(R[j])[0]), p)
            if not R1[n].any():
                continue        # y is already in the span of fewer columns
            rec(R1, chosen + [j], j + 1, left - 1)

    if k == 1:
        candidates = [(j,) for j in range(n)]
    else:
        rec(R0, [], 0, k)
    out = []
    for sup in candidates:
        c = solve_exactly(Gd, y, sup)
        if c is not None and all(c) and check(Gd, y, sup, c):
            out.append((sup, c))
    return out, complete


def denominators(coeffs):
    return sorted({f.denominator for f in coeffs})


def record(desc, support, coeffs) -> dict:
    by_size = {}
    for j in support:
        by_size[desc[j]["m"]] = by_size.get(desc[j]["m"], 0) + 1
    return dict(generators=len(support), integer=denominators(coeffs) == [1], denominators=denominators(coeffs),
                largest_coefficient=str(max(abs(f) for f in coeffs)),
                by_ring_size_of_four_term_identity={str(m): by_size[m] for m in sorted(by_size)},
                terms=[dict(coefficient=str(f), **desc[j]) for j, f in sorted(zip(support, coeffs))])


def describe(d) -> str:
    ident = " ".join(f"{'+' if v * d['sign'] > 0 else '-'}{k}" for k, v in d["identity"].items())
    if d["S"] is None:
        return f"[{ident}]"
    chords = (" with chords " + ", ".join(f"{u}-{v}" for u, v in d["D"])) if d["D"] else ""
    return f"[{ident}] on ring vertices {','.join(map(str, d['S']))}{chords}"


def main(argv) -> None:
    keys, seconds, exhaust, seed = [], 300.0, None, 0
    it = iter(argv)
    for a in it:
        if a == "--seconds":
            seconds = float(next(it))
        elif a == "--exhaust":
            exhaust = int(next(it))
        elif a == "--seed":
            seed = int(next(it))
        else:
            keys.append(a)
    vec = json.loads((RES / "stage3_small_identities.json").read_text())
    path = RES / "stage3_identity_rewrite.json"
    store = json.loads(path.read_text()) if path.exists() else {}
    cache = {}
    for key in keys:
        y = np.array(vec[key]["y"], dtype=np.int64)
        r = next(rr for rr in range(6, 12) if len(colourings(rr)) == len(y))
        if r not in cache:
            t = time.time()
            cols = colourings(r)
            B = relations(r, cols)
            G, desc = generators(r, cols, B)
            t_gen = time.time() - t
            t = time.time()
            lat = lattice(G, B)
            print(f"ring {r}: {G.shape[1]} generators ({t_gen:.0f}s); exact lattice check ({time.time() - t:.0f}s): "
                  f"rank {lat['rank']}, identities {lat['identities']}, invariant factors {lat['invariant_factors']}", flush=True)
            cache[r] = (cols, B, G, desc, G.toarray(), lat)
        cols, B, G, desc, Gd, lat = cache[r]
        N = Gd.shape[1]
        entries = int((y != 0).sum())
        sums = int((B[y != 0].sum(axis=0) > 0).sum())
        out = dict(ring=r, entries=entries, sums=sums, sums_at_this_ring_size=int(B.shape[1]), lattice=lat,
                   load_average_at_start=os.getloadavg()[0], seed=seed)

        # heuristic search, then exact solution and exact check of every candidate support
        t = time.time()
        rng = np.random.default_rng(seed)
        nnz = (Gd != 0).sum(axis=0)
        solutions, failed, restarts, steps = {}, 0, 0, 0
        deadline = t + seconds
        while time.time() < deadline and restarts < 200:
            noise = (1, 4, 16, 64)[restarts % 4]
            order = np.argsort(nnz + rng.uniform(0, noise, N), kind="stable")      # sparse generators first
            found, n_steps = search(Gd, y, order, rng, deadline)
            restarts += 1
            steps += n_steps
            smallest = min((len(sup) for sup in list(solutions) + found), default=0)
            for sup in found:
                if sup in solutions or len(sup) > smallest + 2:
                    continue
                c = solve_exactly(Gd, y, sup)
                if c is None or not all(c) or not check(Gd, y, sup, c):
                    failed += 1
                    continue
                solutions[sup] = c
        out["search"] = dict(seconds_allowed=seconds, seconds_used=round(time.time() - t, 1), restarts=restarts, exchanges=steps,
                             verified_combinations=len(solutions), supports_failing_exact_check=failed)

        # exhaustive search over small sets of generators
        k_max = exhaust if exhaust is not None else (6 if N <= 100 else 3 if N <= 3000 else 2)
        t = time.time()
        proved_below, table, missed = 1, {}, 0
        for k in range(1, k_max + 1):
            tk = time.time()
            sets, complete = spanning_sets(Gd, y, k, time.time() + (1200 if N <= 100 else 240))
            table[str(k)] = dict(sets=len(sets), integer_sets=sum(1 for _, c in sets if denominators(c) == [1]),
                                 complete=complete, seconds=round(time.time() - tk, 1))
            print(f"{key}: sets of exactly {k} generators spanning y: {len(sets)} "
                  f"({table[str(k)]['integer_sets']} with integer coefficients; "
                  f"{'complete' if complete else 'NOT complete, time limit'}; {time.time() - tk:.0f}s)", flush=True)
            if complete:    # consistency: a verified combination with k generators is such a set
                missed += sum(1 for sup in solutions if len(sup) == k and sup not in {tuple(s) for s, _ in sets})
            for sup, c in sets:
                solutions.setdefault(tuple(sup), c)
            if not complete:
                break
            if sets:
                break
            proved_below = k + 1
        out["exhaustive"] = dict(table=table, search_results_missed_by_exhaustive_search=missed, no_rational_combination_with_fewer_than=proved_below,
                                 seconds=round(time.time() - t, 1))

        if not solutions:
            out["found"] = False
            store[key] = out
            print(f"{key}: no verified combination", flush=True)
            continue
        rank_key = lambda item: (len(item[0]), denominators(item[1])[-1], sum(abs(f) for f in item[1]), item[0])
        best = min(solutions.items(), key=rank_key)
        ints = [item for item in solutions.items() if denominators(item[1]) == [1]]
        out["found"] = True
        out["best"] = record(desc, *best)
        out["best_integer"] = record(desc, *min(ints, key=rank_key)) if ints else None
        # what is proved about the smallest number of generators
        g = len(best[0])
        out["minimum_with_rational_coefficients_proved"] = bool(proved_below == g)
        if ints:
            gi = out["best_integer"]["generators"]
            out["minimum_with_integer_coefficients_proved"] = bool(
                proved_below == gi or (proved_below == gi - 1 and str(gi - 1) in table
                                       and table[str(gi - 1)]["complete"] and table[str(gi - 1)]["integer_sets"] == 0))
        else:
            out["minimum_with_integer_coefficients_proved"] = False
        store[key] = out
        b = out["best"]
        print(f"{key}: ring {r}, {entries} entries, {sums} sums -> {b['generators']} generators, denominators {b['denominators']}, "
              f"largest coefficient {b['largest_coefficient']}, by ring size {b['by_ring_size_of_four_term_identity']}; "
              f"best with integer coefficients: {out['best_integer']['generators'] if ints else 'none found'}; "
              f"no rational combination with fewer than {proved_below} (exact)", flush=True)
        path.write_text(json.dumps(store, indent=1))
    path.write_text(json.dumps(store, indent=1))
    write_md(store)


def write_md(store) -> None:
    lines = ["# Certificates rewritten as combinations of chord lifts of four-term identities", "",
             "Written by `python -m src.stage3_identity_rewrite`; every combination below was verified exactly",
             "(coefficients solved as fractions, then sum of coefficient × generator compared with the certificate in integers).",
             "An experiment; see `notes/cloud-rewrite-158.md`. A generator `[+w1 -w2 -w3 +w4] on ring vertices S with chords D`",
             "is the four-term identity n(w1) - n(w2) - n(w3) + n(w4) = 0 of the cycle through S, lifted.",
             "\"Sums\" is the number of non-empty sums that the direct check B^T y = 0 has to add up.", ""]
    for key in sorted(store, key=lambda s: (int(s.split(":")[0]), s)):
        d = store[key]
        if not d.get("found"):
            lines += [f"## {key} (ring size {d['ring']}): none found", ""]
            continue
        lat, ex = d["lattice"], d["exhaustive"]
        lines += [f"## {key} (ring size {d['ring']}): {d['entries']} entries, {d['sums']} sums; {d['best']['generators']} generators", "",
                  f"- Generators available: {lat['generators']}; rank {lat['rank']}; identities {lat['identities']}; "
                  f"invariant factors {lat['invariant_factors']} (exact). Every integer identity is an integer combination: "
                  f"{'yes' if lat['all_integer_identities_are_integer_combinations'] else 'not shown'}.",
                  f"- Exhaustive search (exact): no combination with rational coefficients uses fewer than "
                  f"{ex['no_rational_combination_with_fewer_than']} generators. "
                  + " ".join(f"Exactly {k}: {v['sets']} sets, {v['integer_sets']} integer"
                             f"{'' if v['complete'] else ' (search NOT complete)'}." for k, v in ex["table"].items()),
                  f"- Smallest number proved: with rational coefficients {'yes' if d['minimum_with_rational_coefficients_proved'] else 'no'}; "
                  f"with integer coefficients {'yes' if d['minimum_with_integer_coefficients_proved'] else 'no'}.",
                  f"- Heuristic search: {d['search']['restarts']} restarts, {d['search']['exchanges']} exchanges, "
                  f"{d['search']['seconds_used']} s (limit {d['search']['seconds_allowed']} s, load average {d['load_average_at_start']:.1f}).", ""]
        for title, rec in (("Fewest generators found", d["best"]), ("Fewest generators found with integer coefficients", d["best_integer"])):
            if rec is None:
                lines += [f"### {title}: none found", ""]
                continue
            if title.endswith("integer coefficients") and rec == d["best"]:
                lines += [f"### {title}: the same combination", ""]
                continue
            lines += [f"### {title}: {rec['generators']} (denominators {rec['denominators']}, largest coefficient {rec['largest_coefficient']})", ""]
            lines += [f"- {t['coefficient']} × {describe(t)}" for t in rec["terms"]] + [""]
    (RES / "stage3_identity_rewrite.md").write_text("\n".join(lines), encoding="utf-8")


def verify_file() -> None:
    """exact and independent of the search: rebuild every generator named in the results file from
    its description alone (the formula in the docstring of stage3_identity_generators) and check
    that the written combination equals the stored certificate"""
    vec = json.loads((RES / "stage3_small_identities.json").read_text())
    store = json.loads((RES / "stage3_identity_rewrite.json").read_text())
    for key, d in store.items():
        cols = colourings(d["ring"])
        y = vec[key]["y"]
        for name in ("best", "best_integer"):
            rec = d.get(name)
            if not rec:
                continue
            total = [Fraction(0)] * len(cols)
            for t in rec["terms"]:
                c = Fraction(t["coefficient"]) * t["sign"]
                for i, k in enumerate(cols):
                    if t["S"] is None:
                        value = t["identity"].get(show(k), 0)
                    else:
                        sub = tuple(k[v - 1] for v in t["S"])
                        if any(sub[j] == sub[j - 1] for j in range(len(sub))) or any(k[u - 1] == k[v - 1] for u, v in t["D"]):
                            continue
                        value = t["identity"].get(show(canon(sub)), 0) * FACT[4 - len(set(sub))] // FACT[4 - len(set(k))]
                    total[i] += c * value
            ok = all(total[i] == y[i] for i in range(len(cols))) and len(rec["terms"]) == rec["generators"]
            print(f"{key} {name}: {rec['generators']} generators, {'verified' if ok else 'FAILED'}", flush=True)
            assert ok


if __name__ == "__main__":
    if sys.argv[1:] == ["--verify"]:
        verify_file()
    else:
        main(sys.argv[1:])
