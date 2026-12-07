"""Counting relations for ring colourings, and reducibility by a linear identity.

Background (proved in lemmas/L004-counting-relations.md). Let H be a plane graph
whose outer face is bounded by the ring v_0 .. v_{r-1}. For a ring colouring
kappa let n(kappa) be the number of 4-colourings of H that extend kappa. Then

    n(kappa) = sum of c(sigma) over the partitions sigma in NCP(r) on whose
               blocks kappa is constant,

for integers c(sigma) depending on H. Here NCP(r) is the set of partitions of
the ring positions that are non-crossing and proper (no block contains two
neighbouring positions). In matrix form n = B c, with B the 0/1 matrix
"kappa is constant on the blocks of sigma".

Use. If K appears in a minimal counterexample T and H is T without K, then n
is not zero (H is 4-colourable), n >= 0, and n(kappa) = 0 whenever kappa
extends into K. If no vector of the form B c has these properties, K is
reducible. A proof of that is one vector y with

    B^T y = 0,   y(kappa) >= 1 for every kappa that does not extend into K,

because then 0 = y . n >= sum of n over non-extending kappa > 0.
Working name here: K is *reducible by identity*, and y is its certificate.
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm

import numpy as np

from .reducibility import canonical_colorings, contract_extends
from .rsst_format import Config


# --------------------------------------------------------------------------
# the partitions and the matrix B
# --------------------------------------------------------------------------

def _linear(lo: int, hi: int):
    """Non-crossing partitions of lo..hi-1 with no two consecutive numbers in a block."""
    if lo >= hi:
        yield []
        return
    yield from _with_first_block(lo, hi, cyclic=False)


def _with_first_block(lo: int, hi: int, cyclic: bool):
    def blocks(last: int, block: list[int]):
        # close the block here ...
        if not (cyclic and len(block) > 1 and last == hi - 1):
            yield block
        # ... or add another element, at least two further on
        for nxt in range(last + 2, hi):
            yield from blocks(nxt, block + [nxt])

    for block in blocks(lo, [lo]):
        gaps = [(block[j] + 1, block[j + 1]) for j in range(len(block) - 1)] + [(block[-1] + 1, hi)]

        def fill(g: int):
            if g == len(gaps):
                yield []
                return
            for part in _linear(*gaps[g]):
                for rest in fill(g + 1):
                    yield part + rest

        for rest in fill(0):
            yield [tuple(block)] + rest


@lru_cache(maxsize=None)
def proper_noncrossing(r: int) -> tuple[tuple[tuple[int, ...], ...], ...]:
    """NCP(r): non-crossing partitions of the positions 0..r-1 of a cycle in which
    no block contains two cyclically neighbouring positions."""
    return tuple(tuple(sorted(p)) for p in _with_first_block(0, r, cyclic=True))


@lru_cache(maxsize=None)
def relation_matrix(r: int) -> np.ndarray:
    """B[kappa, sigma] = 1 if colouring class kappa is constant on every block of sigma."""
    C = np.array(canonical_colorings(r), dtype=np.int8)
    parts = proper_noncrossing(r)
    B = np.ones((len(C), len(parts)), dtype=np.int8)
    for j, p in enumerate(parts):
        ok = np.ones(len(C), dtype=bool)
        for block in p:
            for v in block[1:]:
                ok &= C[:, v] == C[:, block[0]]
        B[:, j] = ok
    return B


def rank_mod_p(A: np.ndarray, p: int = 2_147_483_629) -> int:
    """Rank of an integer matrix modulo a large prime (a lower bound for the
    rational rank, and equal to it unless p divides a minor)."""
    M = (A.astype(np.int64) % p).copy()
    rank = 0
    rows, cols = M.shape
    for col in range(cols):
        piv = np.flatnonzero(M[rank:, col])
        if len(piv) == 0:
            continue
        i = rank + piv[0]
        M[[rank, i]] = M[[i, rank]]
        inv = pow(int(M[rank, col]), p - 2, p)
        M[rank] = (M[rank] * inv) % p
        nz = np.flatnonzero(M[:, col])
        nz = nz[nz != rank]
        if len(nz):
            # products of two numbers below 2^31 fit in int64
            M[nz] = (M[nz] - (M[nz, col][:, None] * M[rank][None, :]) % p) % p
        rank += 1
        if rank == rows:
            break
    return rank


# --------------------------------------------------------------------------
# counting colourings of a free completion
# --------------------------------------------------------------------------

def extension_counts(c: Config, contract: bool = False) -> np.ndarray:
    """For each canonical ring colouring: the number of 4-colourings of the free
    completion that extend it. With contract=True, of the free completion with
    the contract edges collapsed (0 if the colouring is not constant on a
    collapsed ring pair; -1 everywhere if collapsing creates a loop)."""
    n, r = c.n, c.r
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    cols = canonical_colorings(r)
    collapsed: set[tuple[int, int]] = set()
    if contract:
        for x, y in c.contract:
            parent[find(x)] = find(y)
            collapsed |= {(x, y), (y, x)}
    nbrs: dict[int, set[int]] = {}
    for i in range(1, n + 1):
        nbrs.setdefault(find(i), set())
        for j in c.adj[i]:
            a, b = find(i), find(j)
            if a == b:
                if (i, j) in collapsed:
                    continue
                return np.full(len(cols), -1, dtype=np.int64)   # another edge became a loop
            nbrs[a].add(b)
            nbrs.setdefault(b, set()).add(a)
    ring = [find(i) for i in range(1, r + 1)]
    inner = [a for a in nbrs if a not in set(ring)]
    # colour vertices with many coloured neighbours first
    order: list[int] = []
    done = set(ring)
    while len(order) < len(inner):
        a = max((a for a in inner if a not in done), key=lambda a: len(nbrs[a] & done))
        order.append(a)
        done.add(a)
    out = np.zeros(len(cols), dtype=np.int64)
    for k, col in enumerate(cols):
        colour: dict[int, int] = {}
        ok = True
        for a, v in zip(ring, col):
            if colour.setdefault(a, v) != v:
                ok = False
        if not ok or any(colour[a] == colour[b] for a in colour for b in nbrs[a] if b in colour):
            continue

        def rec(i: int) -> int:
            if i == len(order):
                return 1
            a = order[i]
            used = {colour[b] for b in nbrs[a] if b in colour}
            total = 0
            for v in range(4):
                if v not in used:
                    colour[a] = v
                    total += rec(i + 1)
                    del colour[a]
            return total

        out[k] = rec(0)
    return out


# --------------------------------------------------------------------------
# linear programmes
# --------------------------------------------------------------------------

def feasible_weight(B: np.ndarray, ext: np.ndarray, target: np.ndarray, also_zero: np.ndarray | None = None):
    """Largest possible value of sum(n[target]) over vectors n = B c with n >= 0,
    n = 0 on ext (and on also_zero), and total sum 1. Returns None if there is no
    such n at all, otherwise the maximum (0 means: target can never be hit)."""
    from scipy.optimize import linprog
    zero = ext if also_zero is None else ext | also_zero
    N, S = B.shape
    Bf = B.astype(float)
    res = linprog(-(Bf[target].sum(axis=0)),
                  A_ub=-Bf[~zero], b_ub=np.zeros(int((~zero).sum())),
                  A_eq=np.vstack([Bf[zero], Bf[~zero].sum(axis=0)[None, :]]),
                  b_eq=np.concatenate([np.zeros(int(zero.sum())), [1.0]]),
                  bounds=[(None, None)] * S, method="highs")
    if res.status == 2:
        return None
    assert res.status == 0, res.message
    return -res.fun


def find_certificate(B: np.ndarray, free: np.ndarray, target: np.ndarray):
    """A vector y with B^T y = 0, y >= 0 off `free`, y >= 1 on `target` (target must
    avoid `free`), of small total size. Returns (y, status):
      "found"      y is an integer vector that passed the exact check
      "none"       the solver reports that no such y exists (floating point)
      "inexact"    a floating-point solution exists but no exact one was recovered
      "undecided"  the solver gave up (y is None)

    Method: solve a linear programme in floating point at a vertex, read off which
    bounds are tight there, and solve for the remaining entries exactly over the
    rationals. The result is then checked in integer arithmetic."""
    from flint import fmpz_mat
    from scipy.optimize import linprog
    N, S = B.shape
    assert not (free & target).any()
    nonfree = np.flatnonzero(~free)
    fr = np.flatnonzero(free)
    # variables: y on nonfree; y+ and y- on free (y = y+ - y-); all with lower bounds
    A = np.hstack([B[nonfree].T, B[fr].T, -B[fr].T]).astype(np.int64)
    lb = np.concatenate([target[nonfree].astype(np.int64), np.zeros(2 * len(fr), dtype=np.int64)])
    for method in ("highs-ds", "highs", "highs-ipm"):
        res = linprog(np.ones(A.shape[1]), A_eq=A.astype(float), b_eq=np.zeros(S),
                      bounds=[(float(v), None) for v in lb], method=method)
        if res.status in (0, 2):
            break
    else:
        return None, "undecided"
    if res.status == 2:
        return None, "none"
    loose = np.flatnonzero(res.x - lb > 1e-7)
    x = [Fraction(int(v)) for v in lb]
    if len(loose):
        AK = A[:, loose]
        rhs = -(A @ lb) + AK @ lb[loose]            # move the tight entries to the right
        M = AK.T @ AK
        v = AK.T @ rhs
        try:
            sol = fmpz_mat(len(loose), len(loose), [int(t) for t in M.ravel()]).solve(
                fmpz_mat(len(loose), 1, [int(t) for t in v]))
        except ZeroDivisionError:
            return None, "inexact"
        for j, i in enumerate(loose):
            q = sol[j, 0]
            x[i] = Fraction(int(q.numer()), int(q.denom()))
    y = [Fraction(0)] * N
    for j, i in enumerate(nonfree):
        y[i] = x[j]
    for j, i in enumerate(fr):
        y[i] = x[len(nonfree) + j] - x[len(nonfree) + len(fr) + j]
    den = lcm(*(f.denominator for f in y))
    yi = [int(f * den) for f in y]
    g = gcd(*yi) or 1
    yi = np.array([v // g for v in yi], dtype=object)
    if check_certificate(B, free, target, yi):
        return yi, "found"
    return None, "inexact"


def check_certificate(B: np.ndarray, free: np.ndarray, target: np.ndarray, y) -> bool:
    """Exact check, in integer arithmetic, of the three conditions on y."""
    y = np.array([int(v) for v in y], dtype=object)
    if any(v < 0 for v in y[~free]) or any(v < 1 for v in y[target]):
        return False
    Bo = B.astype(object)
    return all(int(v) == 0 for v in Bo.T.dot(y))
