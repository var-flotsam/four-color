"""Where do the identities of L004 come from?  An experiment, not a lemma.

An *identity* at ring size r is a vector y over the ring colourings (up to
renaming colours) with B^T y = 0: by Theorem A of L004, sum_k y(k) n(k) = 0 for
the colouring counts n of every planar graph inside the ring.

Chord lift.  Let S be a set of m >= 4 ring vertices, D a set of non-crossing
chords between ring vertices drawn outside the ring, each inside the cycle
through S, and z an identity at ring size m.  Put

    y(k) = z(k|S) * w(k) * prod_{uw in D} [k_u != k_w]

if k|S is a proper colouring of the cycle on S, and y(k) = 0 otherwise, where
w(k) = (4 - a)! / (4 - b)!, a = number of colours of k|S, b = number of
colours of k.  Then y is an identity at ring size r.  (Reason: add the cycle
on S and the chords D outside the ring; the graph inside the cycle on S is
planar, so z applies to it, and its counts are sums of the counts n(k); w
counts the ways of naming the colours of k that k|S does not use.)  The code
does not rely on this argument: it checks B^T y = 0 for every lift it builds.

What is measured: for each ring size r, the dimension of the space of
identities, and the rank of the chord lifts of the four-term identities PRIM
of the smaller ring sizes.

Two ways of computing ranks.
  float  (ring sizes up to FLOAT_TOP = 9) singular values, with the gap printed.
  exact  elimination modulo a prime (`Echelon`; default prime 1,048,573, and a
         second run with `prime=P` gives an independent opinion). The lifts
         are built in batches and only an independent subset is kept, so no
         dense matrix of all lifts is ever stored.
What the modular ranks prove.  Every lift is checked to satisfy B^T y = 0 in
exact integer arithmetic, so (rank over Q of any set of lifts) <= dim, where
dim = N - rank_Q(B) <= N - rank_p(B); and rank_Q >= rank_p always. Hence
  * "rank_p(lifts) = N - rank_p(B)" proves that the lifts span every identity
    and that dim = N - rank_p(B): an exact statement.
  * "rank_p(lifts) = N - rank_p(B) - g" with g > 0 proves only rank_Q >= that
    number. That the rank over Q is really smaller than dim is then proved by
    a *separating vector* (`separating_vector`): an integer vector u, found by
    exact rational solving, with (lift) . u = 0 for every lift (checked in
    exact integers, lift by lift) and t . u != 0 for one identity t.

Usage:  python -m src.stage3_identity_generators [TOP] [prime=P] [noseparate]

Writes results/stage3_identity_generators.csv (with another prime:
..._p<P>.csv), rewritten after every ring size. Columns: `identities` is
N - rank_p(B); `rank_of_lifts`, `new_dimensions` (= identities - rank_of_lifts),
`four_term_outside_lifts` and `four_term_needed` are computed modulo the prime;
the column `proved` says what the row establishes over the rationals.
"""
from __future__ import annotations

import csv
import itertools
import sys
import time
from pathlib import Path

import numpy as np

from .counting import relation_matrix
from .reducibility import canonical_colorings

RES = Path(__file__).resolve().parent.parent / "results"
FACT = [1, 1, 2, 6, 24]

FLOAT_TOP = 9                 # largest ring size at which the floating-point ranks are also computed
PRIME = 1_048_573             # below 2^20, so that sums of 8192 products stay below 2^53 (exact in float64)
BATCH = 256

# one four-term identity at each of the ring sizes 4, 6, 8, 9, 10 (words: colour of ring vertex 1, 2, ...)
PRIM = {4: {"abab": 1, "abac": -1, "abcb": -1, "abcd": 1},
        6: {"abacab": 1, "abacad": -1, "abcacb": -1, "abcacd": 1},
        8: {"ababacac": 1, "ababacad": -1, "ababacbc": -1, "ababacbd": 1},
        9: {"abababcac": 1, "abababcad": -1, "abababcbc": -1, "abababcbd": 1},
        10: {"abababacac": 1, "abababacad": -1, "abababacbc": -1, "abababacbd": 1}}


def canon(k):
    m: dict[int, int] = {}
    return tuple(m.setdefault(v, len(m)) for v in k)


def word(s: str):
    return tuple("abcd".index(c) for c in s)


def show(k) -> str:
    return "".join("abcd"[v] for v in k)


def colourings(r: int):
    if r >= 6:
        return list(canonical_colorings(r))
    out = {canon(k) for k in itertools.product(range(4), repeat=r) if all(k[i] != k[i - 1] for i in range(r))}
    return sorted(out)


def _partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for n in range(len(rest) + 1):
        for others in itertools.combinations(rest, n):
            left = [x for x in rest if x not in others]
            for p in _partitions(left):
                yield [(first,) + others] + p


def relations(r: int, cols) -> np.ndarray:
    """B: rows = colourings, columns = non-crossing partitions with no two adjacent ring
    vertices in a block; entry 1 if the colouring is constant on every block."""
    if r >= 6:
        return np.asarray(relation_matrix(r)).astype(np.int64)
    sig = []
    for p in _partitions(list(range(r))):
        if any((b[i] - b[j]) % r in (1, r - 1) for b in p for i in range(len(b)) for j in range(i)):
            continue
        if any(a < b < c < d or b < a < d < c
               for b1, b2 in itertools.combinations(p, 2)
               for a, c in itertools.combinations(b1, 2) for b, d in itertools.combinations(b2, 2)):
            continue
        sig.append(p)
    return np.array([[int(all(len({k[v] for v in b}) == 1 for b in s)) for s in sig] for k in cols], dtype=np.int64)


def _noncrossing_sets(poly):
    n = len(poly)
    diags = [(i, j) for i in range(n) for j in range(i + 2, n) if not (i == 0 and j == n - 1)]
    out: list[list] = [[]]
    for d in diags:
        out += [s + [d] for s in out
                if not any(d[0] < e[0] < d[1] < e[1] or e[0] < d[0] < e[1] < d[1] for e in s)]
    return [[(poly[i], poly[j]) for i, j in s] for s in out]


def chord_sets(r: int, S):
    """every set D of non-crossing chords inside the caps between consecutive vertices of S"""
    caps = []
    for t in range(len(S)):
        a, b = S[t], S[(t + 1) % len(S)]
        gap = (b - a) % r
        if gap >= 3:
            caps.append(_noncrossing_sets([(a + j) % r for j in range(gap + 1)]))
    for combo in itertools.product(*caps):
        yield [d for part in combo for d in part]


def lift_batches(r: int, cols, m: int, z_words: dict, batch: int = 4096):
    """The chord lifts of the identity z_words (ring size m) to ring size r, in batches (int64 arrays)."""
    cm = colourings(m)
    idx = {k: i for i, k in enumerate(cm)}
    z = np.zeros(len(cm), dtype=np.int64)
    for s, v in z_words.items():
        z[idx[word(s)]] = v
    C = np.array(cols, dtype=np.int8)
    ncol = np.array([len(set(k)) for k in cols])
    fact = np.array(FACT, dtype=np.int64)
    rows = []
    for S in itertools.combinations(range(r), m):
        sub = C[:, list(S)]
        uniq, inv = np.unique(sub, axis=0, return_inverse=True)
        val = np.zeros(len(uniq), dtype=np.int64)
        for j, u in enumerate(uniq):
            u = tuple(int(v) for v in u)
            if all(u[t] != u[t - 1] for t in range(m)):
                val[j] = z[idx[canon(u)]] * FACT[4 - len(set(u))]
        base = val[inv.ravel()] // fact[4 - ncol]
        nz = np.flatnonzero(base)
        for D in chord_sets(r, S):
            y = np.zeros(len(cols), dtype=np.int64)
            keep = nz
            for u, v in D:
                keep = keep[C[keep, u] != C[keep, v]]
            y[keep] = base[keep]
            rows.append(y)
            if len(rows) == batch:
                yield np.array(rows)
                rows = []
    if rows:
        yield np.array(rows)


def lifts(r: int, cols, m: int, z_words: dict) -> np.ndarray:
    return np.vstack(list(lift_batches(r, cols, m, z_words)) + [np.zeros((0, len(cols)), dtype=np.int64)])


def is_identity(Y: np.ndarray, Bf: np.ndarray) -> bool:
    """Exact check of Y B = 0 for integer rows Y. The product is taken in float64,
    which is exact because every partial sum is an integer below 2^53."""
    assert np.abs(Y).max(initial=0) * Bf.shape[0] < 2 ** 52
    return not (Y.astype(np.float64) @ Bf).any()


class Echelon:
    """Reduced row echelon basis modulo a prime p < 2^20 of the rows added so far.

    Entries are kept as float64 integers in [0, p). Products of two entries are
    below 2^40 and at most 8192 of them are added in one matrix product, so all
    arithmetic is exact."""

    def __init__(self, n: int, p: int = PRIME):
        assert p < 2 ** 20 and n < 2 ** 15
        assert p >= 2 and all(p % q for q in range(2, int(p ** 0.5) + 1)), "p must be prime"
        self.n, self.p = n, p
        self.rows = np.zeros((0, n))
        self.piv: list[int] = []

    @property
    def rank(self) -> int:
        return len(self.piv)

    def _times(self, X, Y):
        """X @ Y mod p, at most 8192 terms per sum."""
        out = np.zeros((X.shape[0], Y.shape[1]))
        for a in range(0, X.shape[1], 8192):
            out = np.mod(out + X[:, a:a + 8192] @ Y[a:a + 8192], self.p)
        return out

    def reduce(self, X: np.ndarray) -> np.ndarray:
        """The rows of X (integers) modulo the basis."""
        X = np.mod(X, self.p).astype(np.float64)
        if self.rank:
            X = np.mod(X - self._times(X[:, self.piv], self.rows), self.p)
        return X

    def add(self, X: np.ndarray) -> int:
        """Add integer rows; returns the number by which the rank went up.
        `self.kept` then lists the rows of X that raised the rank."""
        before = self.rank
        self.kept = []
        for a in range(0, len(X), BATCH):
            Y = self.reduce(X[a:a + BATCH])
            alive = np.flatnonzero(Y.any(axis=1))
            new, piv = [], []
            for i in alive:                               # Gauss-Jordan inside the batch
                y = Y[i]
                for q, row in zip(piv, new):
                    if y[q]:
                        y = np.mod(y - y[q] * row, self.p)
                nzs = np.flatnonzero(y)
                if not len(nzs):
                    continue
                q = int(nzs[0])
                y = np.mod(y * pow(int(y[q]), self.p - 2, self.p), self.p)
                for j, row in enumerate(new):
                    if row[q]:
                        new[j] = np.mod(row - row[q] * y, self.p)
                new.append(y)
                piv.append(q)
                self.kept.append(a + int(i))
            if not new:
                continue
            Y = np.array(new)
            if self.rank:
                self.rows = np.mod(self.rows - self._times(self.rows[:, piv], Y), self.p)
            self.rows = np.vstack([self.rows, Y])
            self.piv += piv
        return self.rank - before

    def contains(self, X: np.ndarray) -> np.ndarray:
        return ~self.reduce(X).any(axis=1)


def rank_mod(M: np.ndarray, p: int = PRIME) -> int:
    e = Echelon(M.shape[1], p)
    e.add(M)
    return e.rank


def four_term(r: int, cols, B) -> np.ndarray:
    """all identities k - k' - k'' + k''' where k', k'' change the colour of one ring vertex each
    (two different vertices) and k''' makes both changes"""
    idx = {k: i for i, k in enumerate(cols)}
    seen, rows = set(), []
    for k in cols:
        moves = [(i, c) for i in range(r) for c in range(4)
                 if c != k[i] and c != k[i - 1] and c != k[(i + 1) % r]]
        for (i, ci), (j, cj) in itertools.combinations(moves, 2):
            if i == j or ((i - j) % r in (1, r - 1) and ci == cj):
                continue
            ki = k[:i] + (ci,) + k[i + 1:]
            kj = k[:j] + (cj,) + k[j + 1:]
            kij = ki[:j] + (cj,) + ki[j + 1:]
            a, b, c, d = idx[k], idx[canon(ki)], idx[canon(kj)], idx[canon(kij)]
            if len({a, b, c, d}) < 4 or (B[a] - B[b] - B[c] + B[d]).any():
                continue
            key = (frozenset((a, d)), frozenset((b, c)))
            if key in seen or key[::-1] in seen:
                continue
            seen.add(key)
            y = np.zeros(len(cols), dtype=np.int64)
            y[[a, d]] = 1
            y[[b, c]] = -1
            rows.append(y)
    return np.array(rows).reshape(len(rows), len(cols))


def rank_and_gap(M: np.ndarray):
    if len(M) == 0:
        return 0, ""
    sv = np.linalg.svd(M.astype(float), compute_uv=False)
    rk = int((sv > 1e-8 * sv[0]).sum())
    gap = f"{sv[rk - 1]:.1e} / {sv[rk]:.1e}" if rk < len(sv) else f"{sv[rk - 1]:.1e} / -"
    return rk, gap


def separating_vector(G: np.ndarray, piv: list[int]):
    """G: integer rows, independent modulo the prime, with pivot columns piv (one per row,
    so G[:, piv] is invertible). Returns the integer vector u, zero outside piv, with
    G u = (0, ..., 0, c) for some integer c != 0, by exact rational solving."""
    from flint import fmpz_mat
    d = len(G)
    A = fmpz_mat(d, d, [int(v) for v in G[:, piv].ravel()])
    sol = A.solve(fmpz_mat(d, 1, [0] * (d - 1) + [1]))
    den = 1
    for j in range(d):
        den = den * int(sol[j, 0].denom()) // np.gcd.reduce([den, int(sol[j, 0].denom())], dtype=object)
    u = np.zeros(G.shape[1], dtype=object)
    for j, q in enumerate(piv):
        u[q] = int(sol[j, 0].numer()) * (den // int(sol[j, 0].denom()))
    return u


def dot_exact(Y: np.ndarray, u) -> list[int]:
    """Y u in Python integers (u may hold large integers)."""
    out = []
    for y in Y:
        nz = np.flatnonzero(y)
        out.append(sum(int(y[i]) * u[i] for i in nz))
    return out


def main(top: int = 11, prime: int = PRIME, separate: bool = True) -> None:
    out = []
    for r in range(4, top + 1):
        t0 = time.time()
        cols = colourings(r)
        N = len(cols)
        B = relations(r, cols)
        Bf = B.astype(np.float64)
        rank_B = rank_mod(B, prime)
        dim = N - rank_B                      # an upper bound for the dimension until the lifts reach it
        sizes = [m for m in PRIM if m < r]

        # exact: lifts in batches, keeping an independent subset
        E = Echelon(N, prime)
        basis, count, by_size = [], 0, []
        for m in sizes:
            for Y in lift_batches(r, cols, m, PRIM[m]):
                assert is_identity(Y, Bf), "a chord lift is not an identity"
                count += len(Y)
                E.add(Y)
                basis += [Y[i] for i in E.kept]
            by_size.append(f"{m}:{E.rank}")
        rk = E.rank
        T = four_term(r, cols, B)
        assert is_identity(T, Bf)
        rk4 = rank_mod(T, prime)
        out_mask = ~E.contains(T) if len(T) else np.zeros(0, dtype=bool)
        outside = int(out_mask.sum())
        lift_piv = list(E.piv)
        E.add(T)
        added = [T[i] for i in E.kept]
        rk_all = E.rank
        spans = rk_all == dim                 # exact: see the module docstring

        # exact proof that the lifts alone do not span: a separating vector
        sep, sep_ok = "", False
        if separate and rk < dim and added and count:
            t1 = time.time()
            t = added[0]
            G = np.array(basis + [t])
            u = separating_vector(G, lift_piv + [E.piv[rk]])
            bad = 0
            for m in sizes:
                for Y in lift_batches(r, cols, m, PRIM[m]):
                    bad += sum(1 for v in dot_exact(Y, u) if v != 0)
            tu = dot_exact(t[None], u)[0]
            digits = max(len(str(abs(int(v)))) for v in u)
            sep_ok = bad == 0 and tu != 0
            if sep_ok:
                sep = (f"yes: u with up to {digits} digits, zero on all {count} lifts, "
                       f"non-zero on a four-term identity ({time.time() - t1:.0f}s)")
            else:       # possible when the rank of the lifts modulo the prime is below their rank over Q
                sep = (f"not confirmed: u is non-zero on {bad} of {count} lifts"
                       f"{'' if tu else ' and zero on the four-term identity'}; try another prime")

        # floating point, as in the first version of this module (small rings only)
        fl = dict(float_rank_of_lifts="", singular_value_gap="", float_rank_together="", gap_together="",
                  float_agrees="")
        if r <= FLOAT_TOP:
            L = np.vstack([lifts(r, cols, m, PRIM[m]) for m in sizes] + [np.zeros((0, N), dtype=np.int64)])
            frk, gap = rank_and_gap(L)
            frk_all, gap_all = rank_and_gap(np.vstack([L, T]))
            fdim = N - int(np.linalg.matrix_rank(Bf))
            fl = dict(float_rank_of_lifts=frk, singular_value_gap=gap, float_rank_together=frk_all, gap_together=gap_all)
            fl["float_agrees"] = "yes" if (fdim, frk, frk_all) == (dim, rk, rk_all) else (
                f"NO: floating point gives dimension {fdim}, lifts {frk}, together {frk_all}")

        # what the row proves about the rank of the lifts over Q (module docstring)
        if rk == dim:
            status = "exact: the lifts span every identity"
        elif spans and count == 0:
            status = "exact: there are no lifts"
        elif spans and dim - rk == 1 and sep_ok:
            status = "exact: the lifts miss exactly one dimension"
        elif spans and sep_ok:
            status = f"dimension exact; the lifts miss between 1 and {dim - rk} dimensions"
        elif spans:
            status = f"dimension exact; rank of the lifts at least {rk} (modular bound only)"
        else:
            status = "modular bounds only"
        secs = round(time.time() - t0)
        print(f"ring {r}: {N} colourings, {B.shape[1]} sums (rank {rank_B} mod {prime}), {dim} identities; "
              f"{count} chord lifts from sizes {sizes} have rank {rk} (after each size {' '.join(by_size)}); "
              f"{len(T)} four-term identities, rank {rk4}, {outside} outside the lifts; together rank {rk_all}"
              f"{' = all identities (exact)' if spans else f' < {dim} = N - rank of B mod p (dimension not determined)'}; "
              f"separating vector: {sep or '-'}; {status}; {secs}s",
              flush=True)
        out.append(dict(ring=r, colourings=N, sums=B.shape[1], identities=dim, chord_lifts=count,
                        rank_of_lifts=rk, new_dimensions=dim - rk, rank_after_each_size=" ".join(by_size),
                        four_term_identities=len(T), rank_of_four_term=rk4, four_term_outside_lifts=outside,
                        rank_together=rk_all, lifts_and_four_term_span_all="yes" if spans else "no",
                        four_term_needed=len(added), separating_vector=sep, proved=status, prime=prime, **fl,
                        seconds=secs))
        tag = "" if prime == PRIME else f"_p{prime}"
        with open(RES / f"stage3_identity_generators{tag}.csv", "w", newline="") as f:      # after every ring
            w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a.isdigit()]
    prime = [int(a[6:]) for a in sys.argv[1:] if a.startswith("prime=")]
    main(int(args[0]) if args else 11, prime[0] if prime else PRIME, "noseparate" not in sys.argv)
