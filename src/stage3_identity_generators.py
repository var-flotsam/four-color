"""Where do the identities of L004 come from?  An experiment, not a lemma.

Usage:  python -m src.stage3_identity_generators [TOP]      (default TOP = 9)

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
of ring sizes 4, 6, 8.  Ranks are floating point (singular values, with the
gap printed); membership of each lift in the identity space is exact.

Writes results/stage3_identity_generators.csv.
"""
from __future__ import annotations

import csv
import itertools
import sys
from pathlib import Path

import numpy as np

from .counting import relation_matrix
from .reducibility import canonical_colorings

RES = Path(__file__).resolve().parent.parent / "results"
FACT = [1, 1, 2, 6, 24]

# one four-term identity at each of the ring sizes 4, 6, 8 (words: colour of ring vertex 1, 2, ...)
PRIM = {4: {"abab": 1, "abac": -1, "abcb": -1, "abcd": 1},
        6: {"abacab": 1, "abacad": -1, "abcacb": -1, "abcacd": 1},
        8: {"ababacac": 1, "ababacad": -1, "ababacbc": -1, "ababacbd": 1}}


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


def lifts(r: int, cols, m: int, z_words: dict) -> np.ndarray:
    cm = colourings(m)
    idx = {k: i for i, k in enumerate(cm)}
    z = np.zeros(len(cm), dtype=np.int64)
    for s, v in z_words.items():
        z[idx[word(s)]] = v
    rows = []
    for S in itertools.combinations(range(r), m):
        base = np.zeros(len(cols), dtype=np.int64)
        for i, k in enumerate(cols):
            sub = tuple(k[v] for v in S)
            if all(sub[j] != sub[j - 1] for j in range(m)):
                zi = z[idx[canon(sub)]]
                if zi:
                    base[i] = zi * FACT[4 - len(set(sub))] // FACT[4 - len(set(k))]
        nz = np.flatnonzero(base)
        for D in chord_sets(r, S):
            y = np.zeros(len(cols), dtype=np.int64)
            for i in nz:
                if all(cols[i][u] != cols[i][v] for u, v in D):
                    y[i] = base[i]
            rows.append(y)
    return np.array(rows).reshape(len(rows), len(cols))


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


def main(top: int = 9) -> None:
    out = []
    for r in range(4, top + 1):
        cols = colourings(r)
        B = relations(r, cols)
        dim = len(cols) - int(np.linalg.matrix_rank(B.astype(float)))
        L = np.vstack([lifts(r, cols, m, PRIM[m]) for m in PRIM if m < r] + [np.zeros((0, len(cols)), dtype=np.int64)])
        assert not (L @ B).any(), "a chord lift is not an identity"
        rk, gap = rank_and_gap(L)
        T = four_term(r, cols, B)
        assert not (T @ B).any()
        rk4, _ = rank_and_gap(T)
        rk_all, gap_all = rank_and_gap(np.vstack([L, T]))
        outside = 0
        if rk < dim and len(L):
            Q = np.linalg.svd(L.astype(float), full_matrices=False)[2][:rk]
            outside = int(sum(np.abs(t - Q.T @ (Q @ t)).max() > 1e-6 for t in T))
        elif not len(L):
            outside = len(T)
        print(f"ring {r}: {len(cols)} colourings, {B.shape[1]} sums, {dim} identities; "
              f"{len(L)} chord lifts from sizes 4, 6, 8 below {r} have rank {rk} (gap {gap}); "
              f"{len(T)} four-term identities, rank {rk4}, {outside} outside the lifts; together rank {rk_all}", flush=True)
        out.append(dict(ring=r, colourings=len(cols), sums=B.shape[1], identities=dim, chord_lifts=len(L),
                        rank_of_lifts=rk, singular_value_gap=gap, four_term_identities=len(T),
                        rank_of_four_term=rk4, four_term_outside_lifts=outside, rank_together=rk_all,
                        gap_together=gap_all))
    with open(RES / "stage3_identity_generators.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 9)
