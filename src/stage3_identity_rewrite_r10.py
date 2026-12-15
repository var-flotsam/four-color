"""Write a stored certificate as a combination of chord lifts of four-term identities, at ring size 10.

Usage:  python -m src.stage3_identity_rewrite_r10 KEY [KEY ...] [--lp-seconds N] [--reweight-seconds N]
        [--seconds N] [--count-seconds N] [--reweight-rounds N] [--plain 1] [--refine 1]
        e.g.  python -m src.stage3_identity_rewrite_r10 1:merge          (ring size 6, the test)
              python -m src.stage3_identity_rewrite_r10 77:merge         (ring size 10)

A copy of src/stage3_identity_rewrite.py made to work with tens of thousands of
generators (Brief 4 of notes/cloud-briefs.md; the account is in
notes/cloud-rewrite-77.md). An experiment, not a lemma.

Generators at ring size r (the same as in the original module):
  * every four-term identity of ring size r (`four_term` in stage3_identity_generators);
  * every chord lift (S, D) to ring size r of every four-term identity of a ring size m < r.
Two generators that are equal or opposite as vectors are kept once. Every
generator is checked to be an identity (B^T g = 0, exact integers).

Steps for a certificate y (keys of results/stage3_small_identities.json):
  1. span      rank of the generators modulo the prime P against the dimension of the
               identity space modulo P. If the two agree the generators span every
               identity over the rationals (argument in `span_check`), so a rational
               combination exists; this is exact.
  2. lp        first on the generators with at most 8, 16, 32, 64 non-zero positions only;
               then min sum w_i |c_i| subject to sum c_i g_i = y, real c, over all
               generators by column generation (HiGHS interior point with crossover, on
               a maximal independent set of the equations). w_i is the Euclidean length
               of g_i (with w_i = 1 the solver prefers generators with many non-zero
               positions). Floating-point verdicts, time limit.
  3. reweight  the same linear programme with weights w_i / (w_i |c_i| + eps) from the previous
               solution, a few rounds, on the columns the column generation ended with:
               a heuristic for using fewer generators.
  4. rational  each solution of 2 and 3 is turned into fractions (first by rounding to
               small denominators, else by exact elimination with python-flint on its
               columns) and checked exactly.
  5. integer   integer c with the smallest sum |c_i|, then with the fewest generators
               (binary indicators), on reduced sets of generators. HiGHS branch and
               bound, time limits.
  6. nearby    the two integer programmes of 5 with cost w_i, and "fewest generators"
               with real coefficients |c_i| <= 2, on the generators whose non-zero
               positions lie among those touched by y and by the best combination so far.
               With --refine 1 only this step is run, starting from the combinations
               already stored in the results file by an earlier run.
  7. exact     every combination kept is recomputed in Python integers on all positions
               and compared with y; before writing, each stored combination is recomputed
               once more from its written description alone (`check_written`).
Only combinations that pass step 7 are written out. "Optimal" for a reduced set of
generators is NOT optimal for all generators, and the output says which set was used.

Writes results/stage3_identity_rewrite_r10.json and .md.
"""
from __future__ import annotations

import itertools
import json
import math
import resource
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from flint import fmpz_mat
from scipy.optimize import Bounds, LinearConstraint, linprog, milp

from .stage3_identity_generators import FACT, canon, chord_sets, colourings, four_term, relations, show

RES = Path(__file__).resolve().parent.parent / "results"
P = 1_048_573  # prime below 2^20: products of two residues, summed 2,000 times, stay below 2^53


def peak_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024


# ---------------------------------------------------------------- generators

def generators(r: int, cols, B, sizes=None):
    """returns (sparse integer matrix, one generator per column; list of descriptions)"""
    n = len(cols)
    C = np.array(cols, dtype=np.int8)
    ncol = np.array([len(set(k)) for k in cols])
    indptr, indices, data, desc = [0], [], [], []
    seen = set()

    def add(nz, vals, d):
        if len(nz) == 0:
            return
        if vals[0] < 0:
            vals = -vals
            d = d[:4] + (-1,)
        key = nz.astype(np.int16).tobytes() + vals.astype(np.int8).tobytes()
        if key in seen:
            return
        seen.add(key)
        indices.append(nz.astype(np.int32))
        data.append(vals.astype(np.int64))
        indptr.append(indptr[-1] + len(nz))
        desc.append(d)

    for t, z in enumerate(four_term(r, cols, B)):
        nz = np.flatnonzero(z)
        add(nz, z[nz], (r, t, None, (), 1))
    differ = {(u, v): C[:, u] != C[:, v] for u in range(r) for v in range(u + 1, r)}
    for m in range(r - 1, 3, -1):
        if sizes is not None and m not in sizes:
            continue
        cm = colourings(m)
        Bm = relations(m, cm)
        idx = {k: i for i, k in enumerate(cm)}
        T = four_term(m, cm, Bm)
        for S in itertools.combinations(range(r), m):
            sub_i = np.full(n, -1)
            w = np.zeros(n, dtype=np.int64)
            for i, k in enumerate(cols):
                sub = tuple(k[v] for v in S)
                if all(sub[j] != sub[j - 1] for j in range(m)):
                    sub_i[i] = idx[canon(sub)]
                    w[i] = FACT[4 - len(set(sub))] // FACT[4 - ncol[i]]
            ok = np.flatnonzero(sub_i >= 0)
            Ds = [tuple((min(u, v), max(u, v)) for u, v in D) for D in chord_sets(r, S)]
            for t, z in enumerate(T):
                vals = z[sub_i[ok]] * w[ok]
                keep = vals != 0
                nz, vals = ok[keep], vals[keep]
                if len(nz) == 0:
                    continue
                for D in Ds:
                    mask = np.ones(len(nz), dtype=bool)
                    for e in D:
                        mask &= differ[e][nz]
                    add(nz[mask], vals[mask], (m, t, S, D, 1))
    G = sp.csc_matrix((np.concatenate(data), np.concatenate(indices), np.array(indptr)),
                      shape=(n, len(desc)), dtype=np.int64)
    assert abs(G.T @ sp.csr_matrix(B)).sum() == 0, "a generator is not an identity"
    return G, desc


_T = {}


def full_desc(d, r):
    """(m, index of the four-term identity, S, D, sign) -> the dictionary the original module stores"""
    m, t, S, D, sign = d
    if m not in _T:
        cm = colourings(m)
        _T[m] = (cm, four_term(m, cm, relations(m, cm)))
    cm, T = _T[m]
    z = T[t]
    return dict(m=int(m), identity={show(cm[i]): int(z[i]) for i in np.flatnonzero(z)},
                S=None if S is None else [v + 1 for v in S], D=[[u + 1, v + 1] for u, v in D], sign=sign)


def describe(d) -> str:
    ident = " ".join(f"{'+' if v * d['sign'] > 0 else '-'}{k}" for k, v in d["identity"].items())
    if d["S"] is None:
        return f"[{ident}]"
    chords = (" with chords " + ", ".join(f"{u}-{v}" for u, v in d["D"])) if d["D"] else ""
    return f"[{ident}] on ring vertices {','.join(map(str, d['S']))}{chords}"


# ---------------------------------------------------------------- exact rank modulo P

class Echelon:
    """reduced row echelon basis modulo P, kept as float64 (all values are integers below 2^53)"""

    def __init__(self, n):
        self.E = np.zeros((0, n))
        self.piv = []
        self.members = []

    def add_rows(self, R, labels):
        R = np.mod(R.astype(np.float64), P)
        if self.piv:
            R = np.mod(R - np.mod(R[:, self.piv] @ self.E, P), P)
        new = []
        for i in range(len(R)):
            nz = np.flatnonzero(R[i])
            if len(nz) == 0:
                continue
            c = int(nz[0])
            row = np.mod(R[i] * pow(int(R[i, c]), -1, P), P)
            f = R[:, c].copy()
            f[i] = 0
            R = np.mod(R - np.outer(f, row), P)
            R[i] = row
            if len(self.E):
                self.E = np.mod(self.E - np.outer(self.E[:, c], row), P)
            new.append((i, c))
            self.members.append(labels[i])
        if new:
            # rows found in this block were not reduced against each other's later pivots in E
            self.E = np.vstack([self.E, R[[i for i, _ in new]]])
            self.piv += [c for _, c in new]
        return len(new)

    @property
    def rank(self):
        return len(self.piv)


def rank_mod_p(M, order=None, stop=None, block=256):
    """rank modulo P of the columns of the sparse matrix M, taken in the given order;
    returns (rank, labels of a maximal independent set found greedily, pivot positions)"""
    order = np.arange(M.shape[1]) if order is None else order
    ech = Echelon(M.shape[0])
    Mc = M.tocsc()
    for a in range(0, len(order), block):
        js = order[a:a + block]
        ech.add_rows(np.asarray(Mc[:, js].todense()).T, list(map(int, js)))
        if stop is not None and ech.rank >= stop:
            break
    return ech.rank, ech.members, ech.piv


def span_check(G, B):
    """Exact. Identities are the y with B^T y = 0, so dim = n - rank_Q(B) <= n - rank_P(B).
    Every generator is an identity, so rank_P(G) <= rank_Q(G) <= dim. If rank_P(G) = n - rank_P(B)
    all these are equal and the generators span every identity over the rationals.
    Also returned: a maximal independent set of generators (sparsest first, greedy) and the pivot
    positions `rows` of their echelon form. An identity that vanishes on `rows` is zero, so
    "sum c_i g_i = y" need only be imposed on those positions (the final check uses all positions)."""
    n = G.shape[0]
    rb, _, _ = rank_mod_p(sp.csc_matrix(B))
    order = np.argsort(np.diff(G.indptr), kind="stable")  # sparsest generators first
    rg, basis, rows = rank_mod_p(G, order=order, stop=n - rb)
    return rb, rg, basis, sorted(rows)


# ---------------------------------------------------------------- linear programmes

def solve_lp(A, b, weights=None, seconds=600.0):
    """min sum w |c| s.t. A c = b; returns (value, c, duals) or (None, message, None)"""
    n = A.shape[1]
    w = np.ones(n) if weights is None else weights
    A2 = sp.hstack([A, -A]).tocsc()
    res = linprog(np.concatenate([w, w]), A_eq=A2, b_eq=b, bounds=(0, None), method="highs-ipm",
                  options=dict(time_limit=seconds))
    if res.status != 0:
        return None, res.message, None
    return float(res.fun), res.x[:n] - res.x[n:], res.eqlin.marginals


def lp_l1(Gr, b, start, seconds, w, tol=1e-6, batch=3000, log=print):
    """min sum w_i |c_i| s.t. Gr c = b over ALL columns of Gr, by column generation from the columns `start`.
    Returns dict(value, c, work, red, proved, why): proved means that the last pricing round found
    no column with |dual . g| > (1 + tol) w (a floating-point statement); red = |dual . g| / w for every column."""
    work = np.array(sorted(set(map(int, start))))
    t0 = time.time()
    last = None
    it = 0
    while True:
        left = seconds - (time.time() - t0)
        if left <= 0:
            return dict(last, proved=False, why="time limit") if last else None
        val, c, pi = solve_lp(Gr[:, work], b, weights=w[work], seconds=left)
        if val is None:
            return dict(last, proved=False, why=f"solver: {c}") if last else dict(value=None, why=str(c))
        red = np.abs(Gr.T @ pi) / w
        viol = np.setdiff1d(np.flatnonzero(red > 1 + tol), work)
        log(f"  lp round {it}: {len(work)} columns, value {val:.6f}, {int((np.abs(c) > 1e-9).sum())} generators used, "
            f"{len(viol)} columns price in (largest |dual.g|/w {red.max():.4f}) [{time.time() - t0:.0f}s]", flush=True)
        last = dict(value=val, c={int(work[i]): float(c[i]) for i in np.flatnonzero(np.abs(c) > 1e-9)},
                    work=work, red=red, rounds=it + 1)
        if len(viol) == 0:
            return dict(last, proved=True, why="")
        if len(viol) > batch:
            viol = viol[np.argsort(-red[viol])[:batch]]
        work = np.union1d(work, viol)
        it += 1


def reweight(Gr, b, subset, c0, rounds, seconds, w, log=print):
    """iteratively reweighted sum w |c| on the columns `subset`: weights w / (w |c| + eps) from the previous
    solution (heuristic for few non-zero coefficients); yields the solutions as dicts column -> float"""
    subset = np.asarray(subset)
    A = Gr[:, subset]
    c = np.array([c0.get(int(j), 0.0) for j in subset])
    t0 = time.time()
    for it in range(rounds):
        left = seconds - (time.time() - t0)
        if left <= 0:
            return
        x = np.abs(c) * w[subset]
        val, c_new, _ = solve_lp(A, b, weights=w[subset] / (x + 0.05 * max(x.max(), 1e-9)), seconds=left)
        if val is None:
            log(f"  reweighting round {it}: solver: {c_new}", flush=True)
            return
        c = c_new
        nz = np.flatnonzero(np.abs(c) > 1e-9)
        log(f"  reweighting round {it}: {len(subset)} columns, {len(nz)} generators used, sum |c| {np.abs(c).sum():.4f} "
            f"[{time.time() - t0:.0f}s]", flush=True)
        yield {int(subset[i]): float(c[i]) for i in nz}


# ---------------------------------------------------------------- exact arithmetic

def exact_check(G, y, out) -> bool:
    """out: column -> Fraction. Python integers only, all positions."""
    den = 1
    for f in out.values():
        den = den * f.denominator // math.gcd(den, f.denominator)
    total = [0] * G.shape[0]
    Gc = G.tocsc()
    for j, f in out.items():
        num = int(f * den)
        for p in range(Gc.indptr[j], Gc.indptr[j + 1]):
            total[int(Gc.indices[p])] += int(Gc.data[p]) * num
    return all(total[i] == int(y[i]) * den for i in range(len(y)))


def rationalise(G, y, rows, c):
    """fractions for the float solution c (dict column -> float), verified exactly; (dict or None, how)"""
    out = {j: Fraction(v).limit_denominator(720) for j, v in c.items()}
    out = {j: f for j, f in out.items() if f != 0}
    if exact_check(G, y, out):
        return out, "rounded to denominators at most 720"
    js = sorted(c)
    A = G[rows][:, js].toarray()
    M = fmpz_mat([[int(v) for v in A[i]] + [int(y[rows[i]])] for i in range(len(rows))])
    R, den, rank = M.rref()
    k = len(js)
    out = {}
    for i in range(rank):
        p = next(q for q in range(k + 1) if R[i, q] != 0)
        if p == k:
            return None, "exact elimination: y is not a combination of these columns"
        f = Fraction(int(R[i, k]), int(den))
        if f != 0:
            out[js[p]] = f
    if exact_check(G, y, out):
        return out, "exact elimination on the columns of the floating-point solution"
    return None, "exact elimination gave a vector that fails the check on all positions"


# ---------------------------------------------------------------- integer programmes on reduced sets

def integer_l1(Gr, b, subset, seconds, largest=6, w=None):
    """integer c on the columns `subset` with the smallest sum w |c|; (dict or None, status text, bound)"""
    subset = np.asarray(subset)
    n = len(subset)
    A = Gr[:, subset]
    A2 = sp.hstack([A, -A]).tocsc()
    ww = np.ones(n) if w is None else w[subset]
    res = milp(np.concatenate([ww, ww]), constraints=LinearConstraint(A2, b, b), integrality=np.ones(2 * n),
               bounds=Bounds(0, largest), options=dict(time_limit=seconds))
    bound = getattr(res, "mip_dual_bound", None)
    if res.x is None:
        return None, res.message, bound
    c = np.rint(res.x[:n] - res.x[n:]).astype(int)
    return {int(subset[i]): Fraction(int(c[i])) for i in np.flatnonzero(c)}, res.message, bound


def integer_count(Gr, b, subset, seconds, largest=6):
    """integer c with |c| <= largest on the columns `subset` using the fewest columns (binary indicators);
    (dict or None, status text, lower bound valid for this set and this bound on |c| only)"""
    subset = np.asarray(subset)
    n = len(subset)
    A = Gr[:, subset].tocsc()
    I = sp.identity(n, format="csc")
    Z = sp.csc_matrix((A.shape[0], n))
    cons = [LinearConstraint(sp.hstack([A, Z]).tocsc(), b, b),
            LinearConstraint(sp.hstack([I, -largest * I]).tocsc(), -np.inf, 0),   # c <= L z
            LinearConstraint(sp.hstack([I, largest * I]).tocsc(), 0, np.inf)]     # c >= -L z
    obj = np.concatenate([np.zeros(n), np.ones(n)])
    lb = np.concatenate([-largest * np.ones(n), np.zeros(n)])
    ub = np.concatenate([largest * np.ones(n), np.ones(n)])
    res = milp(obj, constraints=cons, integrality=np.ones(2 * n), bounds=Bounds(lb, ub),
               options=dict(time_limit=seconds))
    bound = getattr(res, "mip_dual_bound", None)
    if res.x is None:
        return None, res.message, bound
    c = np.rint(res.x[:n]).astype(int)
    return {int(subset[i]): Fraction(int(c[i])) for i in np.flatnonzero(c)}, res.message, bound


def count_real(Gr, b, subset, seconds, largest=2.0):
    """real c with |c| <= largest on the columns `subset` using the fewest columns (binary indicators);
    (dict column -> float or None, status text, lower bound valid for this set and this bound on |c| only)"""
    subset = np.asarray(subset)
    n = len(subset)
    A = Gr[:, subset].tocsc()
    I = sp.identity(n, format="csc")
    Z = sp.csc_matrix((A.shape[0], n))
    cons = [LinearConstraint(sp.hstack([A, Z]).tocsc(), b, b),
            LinearConstraint(sp.hstack([I, -largest * I]).tocsc(), -np.inf, 0),
            LinearConstraint(sp.hstack([I, largest * I]).tocsc(), 0, np.inf)]
    obj = np.concatenate([np.zeros(n), np.ones(n)])
    lb = np.concatenate([-largest * np.ones(n), np.zeros(n)])
    ub = np.concatenate([largest * np.ones(n), np.ones(n)])
    res = milp(obj, constraints=cons, integrality=np.concatenate([np.zeros(n), np.ones(n)]), bounds=Bounds(lb, ub),
               options=dict(time_limit=seconds))
    bound = getattr(res, "mip_dual_bound", None)
    if res.x is None:
        return None, res.message, bound
    c = res.x[:n]
    return {int(subset[i]): float(c[i]) for i in np.flatnonzero((np.abs(c) > 1e-7) & (res.x[n:] > 0.5))}, res.message, bound


def neighbourhood(G, cols_in, y, extra=0):
    """columns of G with at most `extra` non-zero positions outside the positions touched by y and by the
    columns `cols_in`; also the number of those positions"""
    touched = np.zeros(G.shape[0], dtype=bool)
    touched[np.flatnonzero(y)] = True
    for j in cols_in:
        touched[G.indices[G.indptr[j]:G.indptr[j + 1]]] = True
    pattern = sp.csc_matrix((np.ones(G.nnz), G.indices, G.indptr), shape=G.shape)
    outside = np.asarray(pattern.T @ (~touched).astype(float)).ravel()
    return np.flatnonzero(outside <= extra), int(touched.sum())


# ---------------------------------------------------------------- driver

CACHE = Path(__file__).resolve().parent.parent / ".cache" / "b4"


def prepare(r: int):
    """generators and the span check at ring size r; kept in .cache/b4 (not in the repository) for reuse"""
    cols = colourings(r)
    B = relations(r, cols)
    f = CACHE / f"rewrite_generators_r{r}.npz"
    if f.exists():
        z = np.load(f, allow_pickle=True)
        G = sp.csc_matrix((z["data"], z["indices"], z["indptr"]), shape=tuple(z["shape"]))
        desc = [tuple(d) for d in z["desc"]]
        info = json.loads(str(z["info"]))
        assert abs(G.T @ sp.csr_matrix(B)).sum() == 0, "a generator is not an identity"
        print(f"ring {r}: {G.shape[1]} generators read from .cache/b4/{f.name} and checked again to be identities; "
              f"span check as stored: rank {info['rank_generators_mod_p']} of {info['identity_dimension_mod_p']}", flush=True)
        return cols, B, G, desc, info, z["basis"].tolist(), z["rows"].tolist()
    t = time.time()
    G, desc = generators(r, cols, B)
    gen_s = time.time() - t
    by_m = {}
    for d in desc:
        by_m[d[0]] = by_m.get(d[0], 0) + 1
    print(f"ring {r}: {len(cols)} colourings, {B.shape[1]} sums, {G.shape[1]} generators "
          f"({G.nnz} non-zero entries; by ring size of the four-term identity {dict(sorted(by_m.items()))}) "
          f"({gen_s:.0f}s, peak {peak_mb():.0f} MB)", flush=True)
    info = dict(colourings=len(cols), sums=int(B.shape[1]), generators=int(G.shape[1]), nonzeros=int(G.nnz),
                generators_by_size={str(k): v for k, v in sorted(by_m.items())}, build_seconds=round(gen_s, 1))
    t = time.time()
    rb, rg, basis, rows = span_check(G, B)
    spans = rg == len(cols) - rb
    if not spans:
        rows = list(range(len(cols)))
    info.update(rank_B_mod_p=rb, identity_dimension_mod_p=len(cols) - rb, rank_generators_mod_p=rg,
                generators_span_all_identities=bool(spans), rank_seconds=round(time.time() - t, 1))
    print(f"  modulo {P}: rank of the sums {rb}, so at most {len(cols) - rb} identities; rank of the generators "
          f"{rg}; span everything: {spans} ({time.time() - t:.0f}s, peak {peak_mb():.0f} MB)", flush=True)
    if CACHE.parent.exists():
        CACHE.mkdir(exist_ok=True)
        dd = np.empty(len(desc), dtype=object)
        for i, d in enumerate(desc):
            dd[i] = d
        np.savez_compressed(f, data=G.data, indices=G.indices, indptr=G.indptr, shape=np.array(G.shape), desc=dd,
                            info=json.dumps(info), basis=np.array(basis, dtype=np.int64), rows=np.array(rows, dtype=np.int64))
    return cols, B, G, desc, info, basis, rows


def ring_of(y):
    return next(rr for rr in range(6, 12) if len(colourings(rr)) == len(y))


def main(argv) -> None:
    opts = {"--lp-seconds": 900.0, "--reweight-seconds": 400.0, "--seconds": 300.0, "--count-seconds": 300.0,
            "--reweight-rounds": 3.0, "--plain": 0.0, "--refine": 0.0}
    keys = []
    it = iter(argv)
    for a in it:
        if a in opts:
            opts[a] = float(next(it))
        else:
            keys.append(a)
    vec = json.loads((RES / "stage3_small_identities.json").read_text())
    path = RES / "stage3_identity_rewrite_r10.json"
    store = json.loads(path.read_text()) if path.exists() else {}
    cache = {}
    for key in keys:
        y = np.array(vec[key]["y"], dtype=np.int64)
        r = ring_of(y)
        if r not in cache:
            cache[r] = prepare(r)
        cols, B, G, desc, info, basis, rows = cache[r]
        assert not (y @ B).any(), "the stored certificate is not an identity"
        rec = dict(ring=r, reducer=vec[key].get("reducer"), entries=int((y != 0).sum()), prime=P, **info)
        rec["sums_direct"] = int((B[y != 0].sum(axis=0) > 0).sum())
        rec["limits_seconds"] = dict(lp=opts["--lp-seconds"], reweight=opts["--reweight-seconds"],
                                     integer=opts["--seconds"], count=opts["--count-seconds"])
        size = np.diff(G.indptr)
        # weights: Euclidean length of the generator (so that a generator and a multiple of it cost the same),
        # or 1 with --plain 1
        plain = bool(opts["--plain"]) or store.get(key, {}).get("weights") == "1" and bool(opts["--refine"])
        w = np.ones(G.shape[1]) if plain else np.sqrt(np.asarray(G.multiply(G).sum(axis=0)).ravel().astype(float))
        rec["weights"] = "1" if plain else "Euclidean length of the generator"
        rows = np.array(rows)
        Gr = G[rows].astype(float).tocsc()
        b = y[rows].astype(float)
        steps, found = [], []   # found: (kind, how, dict column -> Fraction), all exactly verified

        def keep(kind, how, out):
            assert exact_check(G, y, out)
            found.append((kind, how, out))

        def search():
            # 2a. is y a combination of the generators with few non-zero positions? (floating point)
            rec["sparse_only"] = []
            for k in (8, 16, 32, 64):
                sub = np.flatnonzero(size <= k)
                if len(sub) == 0 or len(sub) == G.shape[1]:
                    continue
                t = time.time()
                val, c, _ = solve_lp(Gr[:, sub], b, weights=w[sub], seconds=120)
                rec["sparse_only"].append(dict(positions_at_most=k, generators=int(len(sub)),
                                               rank_mod_p=int((size[np.array(basis)] <= k).sum()),
                                               solver="feasible" if val is not None else str(c).strip(), seconds=round(time.time() - t, 1)))
                print(f"  generators with at most {k} positions ({len(sub)}): {'feasible' if val is not None else str(c).strip()}", flush=True)
            # 2. linear programme over all generators
            t = time.time()
            start = set(np.flatnonzero(size <= np.sort(size)[min(len(size) - 1, 3000)]).tolist()) | set(basis)
            lp = lp_l1(Gr, b, start, opts["--lp-seconds"], w)
            lp_s = time.time() - t
            if lp is None or lp.get("value") is None:
                why = "no linear programme finished within the time limit" if lp is None else lp["why"]
                print(f"{key}: linear programme: {why}", flush=True)
                rec.update(found=False, reason=f"linear programme: {why}", steps=steps, peak_mb=round(peak_mb()))
                store[key] = rec
                return False
            print(f"{key}: linear programme value {lp['value']:.6f} with {len(lp['c'])} generators, "
                  f"{'optimal over all generators' if lp['proved'] else 'NOT shown optimal over all generators (' + lp['why'] + ')'} "
                  f"(floating point; {lp_s:.0f}s, peak {peak_mb():.0f} MB)", flush=True)
            rec.update(lp_value=round(lp["value"], 6), lp_generators=len(lp["c"]), lp_optimal_over_all_generators=lp["proved"],
                       lp_stopped=lp["why"], lp_rounds=lp["rounds"], lp_seconds=round(lp_s, 1), lp_working_columns=int(len(lp["work"])))
            out, how = rationalise(G, y, rows, lp["c"])
            steps.append(dict(step="linear programme, sum |c|", columns=int(len(lp["work"])), set="working set of the column generation",
                              solver=f"value {lp['value']:.6f}", generators=len(lp["c"]), exact=out is not None, how=how, seconds=round(lp_s, 1)))
            if out is not None:
                keep("rational", f"linear programme; {how}", out)

            # 3. reweighting on the columns the column generation ended with (the 8,000 with the largest |dual.g|/w if more)
            work, red = lp["work"], lp["red"]
            sub = work if len(work) <= 8000 else work[np.argsort(-red[work])[:8000]]
            sub = np.union1d(sub, np.array(sorted(lp["c"]), dtype=sub.dtype))
            t = time.time()
            for i, c in enumerate(reweight(Gr, b, sub, lp["c"], int(opts["--reweight-rounds"]), opts["--reweight-seconds"], w)):
                out, how = rationalise(G, y, rows, c)
                steps.append(dict(step=f"reweighted linear programme, round {i + 1}", columns=int(len(sub)),
                                  set="columns the column generation ended with", solver="", generators=len(c),
                                  exact=out is not None, how=how, seconds=round(time.time() - t, 1)))
                if out is not None:
                    keep("rational", f"reweighted linear programme, round {i + 1}; {how}", out)
                t = time.time()

            # 5. integer coefficients on reduced sets
            union = sorted(set().union(*[set(o) for _, _, o in found])) if found else []
            face = np.flatnonzero(red >= 1 - 1e-6)
            sets = [("the generators used by the rational combinations found above", np.array(union, dtype=int)),
                    ("those, and the generators with |dual.g| >= (1 - 1e-6) w in the last linear programme", np.union1d(union, face).astype(int)),
                    ("the working set of the column generation", np.asarray(work))]
            best_int = None
            for name, subset in sets:
                if len(subset) == 0 or len(subset) > 8000:
                    steps.append(dict(step="integer, sum |c|", set=name, columns=int(len(subset)), solver="skipped (size)"))
                    continue
                t = time.time()
                out, msg, bound = integer_l1(Gr, b, subset, opts["--seconds"])
                ok = out is not None and exact_check(G, y, out)
                steps.append(dict(step="integer, sum |c|", set=name, columns=int(len(subset)), solver=msg.strip(), exact=bool(ok),
                                  sum_abs=float(sum(abs(f) for f in out.values())) if ok else None,
                                  generators=len(out) if ok else None, solver_bound=None if bound is None else float(bound),
                                  seconds=round(time.time() - t, 1)))
                print(f"  integer sum|c| on {len(subset)} columns ({name}): {msg.strip()} -> "
                      f"{str(len(out)) + ' generators, exact check passed' if ok else 'nothing'} "
                      f"({time.time() - t:.0f}s, peak {peak_mb():.0f} MB)", flush=True)
                if ok:
                    keep("integer", f"integer programme for sum |c| on {name}", out)
                    if best_int is None or len(out) < len(best_int):
                        best_int = out
                    break
            if best_int is not None:
                ints = sorted(set().union(*[set(o) for k, _, o in found if k == "integer"]) | set(union))
                for name, subset in (("the generators used by the combinations found above", np.array(ints, dtype=int)),
                                     ("all generators", np.arange(G.shape[1]))):
                    if len(subset) > 3000:
                        steps.append(dict(step="integer, number of generators", set=name, columns=int(len(subset)), solver="skipped (size)"))
                        continue
                    t = time.time()
                    out, msg, bound = integer_count(Gr, b, subset, opts["--count-seconds"])
                    ok = out is not None and exact_check(G, y, out)
                    steps.append(dict(step="integer, number of generators (|c| <= 6)", set=name, columns=int(len(subset)),
                                      solver=msg.strip(), exact=bool(ok), generators=len(out) if ok else None,
                                      solver_bound=None if bound is None else float(bound), seconds=round(time.time() - t, 1)))
                    print(f"  fewest generators on {len(subset)} columns ({name}): {msg.strip()} -> "
                          f"{str(len(out)) + ' generators, exact check passed' if ok else 'nothing'}"
                          f"{'' if bound is None else ', solver bound ' + format(float(bound), '.3f')} "
                          f"({time.time() - t:.0f}s, peak {peak_mb():.0f} MB)", flush=True)
                    if ok:
                        keep("integer", f"integer programme for the number of generators on {name}", out)
            return True

        refine = bool(opts["--refine"]) and store.get(key, {}).get("found")
        if refine:
            # start from the combinations stored by an earlier run (checked again exactly)
            old = store[key]
            rec = dict(old, limits_seconds=dict(old["limits_seconds"], refine_integer=opts["--seconds"],
                                                refine_count=opts["--count-seconds"]))
            steps = [a for a in old["steps"] if not a["step"].startswith("neighbourhood")]
            for cmb in old["combinations"]:
                keep(cmb["kind"], cmb["how"], {t["column"]: Fraction(t["coefficient"]) for t in cmb["terms"]})
        elif not search():
            continue

        # 7. the neighbourhood of the best combination so far: generators whose non-zero positions lie
        #    (all but `extra`) among the positions touched by the certificate and by that combination
        seed = min((o for _, _, o in found), key=len, default=None)
        for extra in (() if seed is None else (0, 4)):
            subset, touched = neighbourhood(G, list(seed), y, extra)
            name = (f"generators with at most {extra} positions outside the {touched} positions touched by the certificate "
                    f"and the {len(seed)}-generator combination")
            if len(subset) > 3000:
                steps.append(dict(step="neighbourhood", set=name, columns=int(len(subset)), solver="skipped (size)"))
                continue
            t = time.time()
            out, msg, bound = integer_l1(Gr, b, subset, opts["--seconds"], w=w)
            ok = out is not None and exact_check(G, y, out)
            steps.append(dict(step="neighbourhood: integer, sum w |c|", set=name, columns=int(len(subset)), solver=msg.strip(),
                              exact=bool(ok), generators=len(out) if ok else None,
                              sum_abs=float(sum(abs(f) for f in out.values())) if ok else None,
                              solver_bound=None if bound is None else float(bound), seconds=round(time.time() - t, 1)))
            print(f"  neighbourhood, integer sum w|c| on {len(subset)} columns ({extra} outside {touched}): {msg.strip()} -> "
                  f"{str(len(out)) + ' generators, exact check passed' if ok else 'nothing'} "
                  f"({time.time() - t:.0f}s, peak {peak_mb():.0f} MB)", flush=True)
            if ok:
                keep("integer", f"integer programme for sum w |c| on the {len(subset)} {name}", out)
            if extra:
                continue
            t = time.time()
            c, msg, bound = count_real(Gr, b, subset, opts["--count-seconds"])
            out, how = (None, "") if c is None else rationalise(G, y, rows, c)
            steps.append(dict(step="neighbourhood: fewest generators, real |c| <= 2", set=name, columns=int(len(subset)),
                              solver=msg.strip(), exact=out is not None, how=how, generators=len(out) if out else None,
                              solver_bound=None if bound is None else float(bound), seconds=round(time.time() - t, 1)))
            print(f"  neighbourhood, fewest generators on {len(subset)} columns ({extra} outside {touched}): {msg.strip()} -> "
                  f"{str(len(out)) + ' generators, exact check passed' if out else 'nothing'}"
                  f"{'' if bound is None else ', solver bound ' + format(float(bound), '.3f')} "
                  f"({time.time() - t:.0f}s, peak {peak_mb():.0f} MB)", flush=True)
            if out:
                keep("rational", f"programme for the number of generators on the {len(subset)} {name}; {how}", out)
        rec["steps"] = steps
        rec["peak_mb"] = max(round(peak_mb()), rec.get("peak_mb", 0) if refine else 0)
        if not found:
            rec.update(found=False, reason="no combination passed the exact check (this does not show that none exists)")
            store[key] = rec
            print(f"{key}: no exactly verified combination", flush=True)
            continue
        rec["found"] = True
        rec["combinations"] = []
        for kind in ("integer", "rational"):
            cands = [(len(o), how, o) for k, how, o in found if k == kind]
            if not cands:
                continue
            _, how, out = min(cands, key=lambda c: c[0])
            by_size = {}
            for j in out:
                by_size[desc[j][0]] = by_size.get(desc[j][0], 0) + 1
            dens = sorted({f.denominator for f in out.values()})
            rec["combinations"].append(dict(
                kind=kind, how=how, generators_used=len(out), sum_abs=str(sum(abs(f) for f in out.values())),
                denominators=dens, used_by_size={str(k): v for k, v in sorted(by_size.items())}, exact=True,
                terms=[dict(coefficient=str(f), column=int(j), support=int(size[j]), **full_desc(desc[j], r))
                       for j, f in sorted(out.items())]))
            print(f"{key}: ring {r}, {rec['entries']} entries, {rec['sums_direct']} sums -> {kind} combination of {len(out)} "
                  f"generators (by ring size of the four-term identity: {dict(sorted(by_size.items()))}), denominators {dens}, "
                  f"sum |c| {float(sum(abs(f) for f in out.values())):.4f}; exact check passed", flush=True)
        store[key] = rec
    check_written(store, vec)
    path.write_text(json.dumps(store, indent=1))
    write_md(store)


def check_written(store, vec) -> None:
    """Recompute every stored combination from its written description alone (the four-term identity as
    words, the ring vertices S, the chords D, the sign, the coefficient), by the definition of a chord
    lift and in Fractions, and compare with the certificate. Does not use the generator matrix."""
    for key, d in store.items():
        r = d["ring"]
        cols = colourings(r)
        y = vec[key]["y"]
        for cmb in d.get("combinations", []):
            total = [Fraction(0)] * len(cols)
            for t in cmb["terms"]:
                z = {tuple("abcd".index(ch) for ch in s): v for s, v in t["identity"].items()}
                S = list(range(r)) if t["S"] is None else [v - 1 for v in t["S"]]
                for i, k in enumerate(cols):
                    sub = tuple(k[v] for v in S)
                    if any(sub[j] == sub[j - 1] for j in range(len(S))) or any(k[u - 1] == k[v - 1] for u, v in t["D"]):
                        continue
                    zi = z.get(canon(sub), 0)
                    if zi:
                        total[i] += Fraction(t["coefficient"]) * t["sign"] * zi * (FACT[4 - len(set(sub))] // FACT[4 - len(set(k))])
            assert all(total[i] == y[i] for i in range(len(y))), f"{key}: the written {cmb['kind']} combination is not the certificate"
            print(f"{key}: the written {cmb['kind']} combination of {len(cmb['terms'])} generators, recomputed from its "
                  f"description, equals the certificate (exact)", flush=True)


def write_md(store) -> None:
    lines = ["# Certificates rewritten as combinations of chord lifts of four-term identities (ring size 10 version)", "",
             "Written by `python -m src.stage3_identity_rewrite_r10`; every combination listed was verified in exact",
             "integer arithmetic on all ring colourings, and again from the text of its terms alone. An experiment; see `notes/cloud-rewrite-77.md`. A generator",
             "`[+w1 -w2 -w3 +w4] on ring vertices S with chords D` is the four-term identity",
             "n(w1) - n(w2) - n(w3) + n(w4) = 0 of the cycle through S, lifted to the whole ring.",
             "\"Positions\" is the number of ring colourings on which the lifted generator is not zero.",
             "Solver statements (linear and integer programmes) are floating point; \"optimal\" for a reduced",
             "set of generators says nothing about all generators.", ""]
    for key in sorted(store, key=lambda s: (int(s.split(":")[0]), s)):
        d = store[key]
        lines += [f"## {key} (ring size {d['ring']})", "",
                  f"- certificate: {d['entries']} non-zero entries, {d['sums_direct']} sums when checked directly"
                  + (f", reducer `{d['reducer']}`" if d.get("reducer") else ""),
                  f"- generators: {d['generators']} after removing duplicates "
                  f"(by ring size of the four-term identity: {d['generators_by_size']}), {d['nonzeros']} non-zero entries",
                  f"- exact, modulo {d['prime']}: rank of the sums {d['rank_B_mod_p']}, rank of the generators "
                  f"{d['rank_generators_mod_p']}, colourings {d['colourings']}; the generators "
                  + ("span every identity, so a rational combination exists" if d["generators_span_all_identities"]
                     else "were NOT shown to span every identity")]
        if "lp_value" in d:
            for a in d.get("sparse_only", []):
                lines += [f"- only the {a['generators']} generators with at most {a['positions_at_most']} positions "
                          f"(rank modulo the prime {a['rank_mod_p']}), linear programme (floating point): {a['solver']}"]
            lines += [f"- linear programme (floating point), cost of a generator = {d['weights']}: smallest cost found {d['lp_value']} with "
                      f"{d['lp_generators']} generators after {d['lp_rounds']} rounds of column generation, {d['lp_seconds']} s; "
                      + ("no generator prices in, so optimal over all generators" if d["lp_optimal_over_all_generators"]
                         else f"NOT shown optimal over all generators (stopped: {d['lp_stopped']})")]
        for a in d.get("steps", []):
            if a["step"].startswith("linear programme"):
                continue
            lines += [f"- {a['step']}; {a['columns']} columns ({a['set']}): {a['solver']}"
                      + (f"; {a['generators']} generators" if a.get("generators") else "")
                      + (f", sum of |coefficients| {a['sum_abs']}" if a.get("sum_abs") else "")
                      + (f"; solver bound {a['solver_bound']:.3f}" if a.get("solver_bound") is not None else "")
                      + (f"; exact check {'passed' if a['exact'] else 'not passed'}" if "exact" in a else "")
                      + (f" ({a['how']})" if a.get("how") else "")
                      + (f"; {a['seconds']} s" if "seconds" in a else "")]
        lines += [f"- peak memory {d.get('peak_mb')} MB"]
        if not d["found"]:
            lines += ["", f"**None found**: {d['reason']}", ""]
            continue
        for c in d["combinations"]:
            lines += ["", f"### {c['kind'].capitalize()} combination with the fewest generators found: {c['generators_used']} generators", "",
                      f"From: {c['how']}. By ring size of the four-term identity: {c['used_by_size']}; "
                      f"denominators {c['denominators']}; sum of |coefficients| {c['sum_abs']}"
                      f" (about {float(Fraction(c['sum_abs'])):.3f}). Not shown to be the fewest possible.", ""]
            lines += [f"- {t['coefficient']} × {describe(t)}  ({t['support']} positions)" for t in c["terms"]]
        lines += [""]
    (RES / "stage3_identity_rewrite_r10.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
