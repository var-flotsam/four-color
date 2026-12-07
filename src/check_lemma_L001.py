"""Mechanical check of lemma L001 (see lemmas/L001-consistency-in-vertex-language.md).

Usage:  python -m src.check_lemma_L001 [max_ring]      (default 12)

This file implements RSST's definition of a consistent set *literally*, as
printed on p. 7 of "The Four-Colour Theorem" (JCTB 70, 1997):

  * an edge-colouring of the ring R is any map E(R) -> {-1, 0, 1}
    (here the colours are 0, 1, 2);
  * a signed matching M is a set of disjoint pairs {e, f} of ring edges, each
    with a sign +1 or -1, no two pairs crossing;
  * kappa theta-fits M if the edges with colour != theta are exactly the
    edges of M, and for each pair, kappa(e) = kappa(f) iff the sign is +1;
  * a set C is consistent if for every kappa in C and every theta there is a
    signed matching M that kappa theta-fits, with every colouring that
    theta-fits M also in C.

It uses no symmetry reduction, no vertex colourings and no "balanced" shortcut:
all 3^r edge-colourings and all signed matchings are enumerated.

Two checks are made.
  1. Families.  For each ring size, the family of sets {colourings fitting M}
     equals, after passing to colour-renaming classes, the family of Kempe
     orbits used by src/reducibility.py.
  2. Closures.  For every RSST configuration with ring size <= max_ring, the
     maximal consistent subset of C* - C computed from the literal definition
     is the same *set* as the one computed by src/reducibility.py.
"""
from __future__ import annotations

import sys
import time
from itertools import combinations, permutations

import numpy as np

from .reducibility import (_subsets, canonical_colorings, canonical_index, code_of,
                           extendable_ids, kempe_orbits, maximal_consistent,
                           noncrossing_matchings)
from .rsst_format import parse


def literal_matchings(r: int):
    """Yield (theta, members): members[s, c] = base-3 code of the colouring that
    theta-fits the signed matching with sign pattern s, choice c."""
    pow3 = [3 ** i for i in range(r)]
    for theta in range(3):
        al, be = [x for x in range(3) if x != theta]
        base = theta * sum(pow3)
        yield theta, np.array([[base]], dtype=np.int64)           # the empty matching
        for k in range(1, r // 2 + 1):
            sub = _subsets(k)                                      # (2^k, k)
            for edges in combinations(range(r), 2 * k):
                for m in noncrossing_matchings(k):
                    # contrib[i, sign, choice]: code of match i, minus the theta background
                    contrib = np.zeros((k, 2, 2), dtype=np.int64)
                    for i, (p, q) in enumerate(m):
                        e, f = pow3[edges[p]], pow3[edges[q]]
                        for sign in (0, 1):                        # 0: +1 (same colour), 1: -1
                            for ch in (0, 1):
                                ce = (al, be)[ch]
                                cf = ce if sign == 0 else (be, al)[ch]
                                contrib[i, sign, ch] = (ce - theta) * e + (cf - theta) * f
                    idx = np.arange(k)
                    members = base + contrib[idx[None, None, :],
                                             sub[:, None, :], sub[None, :, :]].sum(axis=2)
                    yield theta, members


def edge_code_to_class(r: int):
    """For every edge-colouring code: the id of the class of vertex colourings it
    comes from (Tait), or -1 if it does not come from a vertex colouring."""
    index = canonical_index(r)
    out = np.full(3 ** r, -1, dtype=np.int64)
    for code in range(3 ** r):
        x, col, v = code, [0], 0
        for _ in range(r):
            v ^= (x % 3) + 1            # edge colours 0,1,2 are the nonzero elements 1,2,3 of Z2 x Z2
            x //= 3
            col.append(v)
        if col[-1] != 0:
            continue                    # colours around the ring do not sum to zero
        col = col[:-1]
        relabel: dict[int, int] = {}
        canon = [relabel.setdefault(c, len(relabel)) for c in col]
        out[code] = index[code_of(canon)]
    return out


def class_to_edge_codes(r: int, ids) -> np.ndarray:
    """All edge-colourings (under all renamings of the three edge colours) of the given classes."""
    canon = canonical_colorings(r)
    codes = set()
    for i in ids:
        c = canon[i]
        ed = [(c[j] ^ c[(j + 1) % r]) - 1 for j in range(r)]
        for p in permutations(range(3)):
            codes.add(sum(p[x] * 3 ** j for j, x in enumerate(ed)))
    return np.fromiter(codes, dtype=np.int64, count=len(codes))


def literal_closure(r: int, groups, start: np.ndarray) -> np.ndarray:
    """Maximal consistent subset of `start` (boolean over all 3^r edge-colourings)."""
    B = start.copy()
    live = groups
    while True:
        live = [(th, mem[B[mem].all(axis=1)]) for th, mem in live]
        mark = np.zeros((3, 3 ** r), dtype=bool)
        for th, mem in live:
            mark[th, mem.ravel()] = True
        newB = B & mark.all(axis=0)
        if np.array_equal(newB, B):
            return B
        B = newB


def main(max_ring: int = 12) -> int:
    cfgs = [c for c in parse() if c.r <= max_ring]
    ok = True
    for r in sorted({c.r for c in cfgs}):
        t0 = time.time()
        # group the literal signed matchings by (theta, size) for vectorised use
        buckets: dict[tuple[int, int], list[np.ndarray]] = {}
        for th, members in literal_matchings(r):
            buckets.setdefault((th, members.shape[1]), []).append(members)
        groups = [(th, np.concatenate(v)) for (th, _), v in buckets.items()]
        n_match = sum(g.shape[0] for _, g in groups)

        # check 1: families agree, as families of sets of classes
        cls = edge_code_to_class(r)
        lit = set()
        for _, mem in groups:
            ids = cls[mem]
            for row in ids[(ids >= 0).all(axis=1)]:     # rows of vertex colourings (balanced M)
                lit.add(frozenset(row.tolist()))
            assert ((ids >= 0).all(axis=1) | (ids < 0).all(axis=1)).all()
        ours = {frozenset((row // 3).tolist()) for o in kempe_orbits(r) for row in o}
        fam_ok = lit == ours

        # check 2: closures agree on every configuration of this ring size
        orbits = kempe_orbits(r)
        group = [c for c in cfgs if c.r == r]
        nonempty = 0
        clos_ok = True
        for c in group:
            ext = extendable_ids(c.n, c.r, c.adj)
            mine = maximal_consistent(r, ext, orbits)
            start = np.ones(3 ** r, dtype=bool)
            start[class_to_edge_codes(r, ext)] = False
            lit_B = literal_closure(r, groups, start)
            expect = np.zeros(3 ** r, dtype=bool)
            expect[class_to_edge_codes(r, np.flatnonzero(mine))] = True
            if not np.array_equal(lit_B, expect):
                clos_ok = False
                print(f"  MISMATCH on configuration {c.index}")
            nonempty += bool(mine.any())
        ok &= fam_ok and clos_ok
        print(f"ring {r}: {n_match} signed matchings, {len(ours)} orbit classes; "
              f"families {'agree' if fam_ok else 'DIFFER'}; "
              f"closures {'agree' if clos_ok else 'DIFFER'} on {len(group)} configurations "
              f"({nonempty} with nonempty C')  [{time.time() - t0:.0f}s]", flush=True)
    print("L001 check:", "PASSED" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 12))
