"""Stage 3: can ONE identity serve two configurations?

Usage:  python -m src.stage3_shared_identities RING

If one integer vector y and one safe merge tau (L004, Theorem B(c)) were a
certificate for two configurations at once, that identity would be a lemma
covering both. For two configurations a, b with the same ring size this is the
same as a certificate for the "virtual" configuration whose extending
colourings are those that extend into both: y must be >= 0 wherever one of
them does not extend, and >= 1 on the colourings constant on tau that do not
extend into both.

For every pair of configurations of the given ring size that have a merge
certificate of their own, and every rotation and reflection of the second
one's ring, this asks the linear-programming solver whether such a y exists
for some tau that is safe for both. It prints the number of (symmetry, tau)
choices that work. Floating-point verdicts, not proofs.

Result 2026-12-07: 0 for all 3 pairs at ring size 8 and all 15 pairs at ring
size 9 (see notes/log.md).
"""
import sys
from itertools import combinations

import numpy as np

from .counting import proper_noncrossing, relation_matrix
from .reducibility import CACHE, canonical_colorings
from .rsst_format import parse
from .stage3_small_identities import lp_size, partition_is_safe

ring = int(sys.argv[1])
cfgs = [c for c in parse() if c.r == ring]
B = relation_matrix(ring)
ncp = proper_noncrossing(ring)
cols = canonical_colorings(ring)
where = {k: i for i, k in enumerate(cols)}
pid = {tuple(sorted(tuple(sorted(b)) for b in p)): j for j, p in enumerate(ncp)}
ext = {c.index: np.load(CACHE / f"rounds_r{ring}.npz")[str(c.index)] == 0 for c in cfgs}
safe = {c.index: {j for j, tau in enumerate(ncp) if partition_is_safe(c, tau)} for c in cfgs}


def canon_key(k):
    seen = {}
    return tuple(seen.setdefault(v, len(seen)) for v in k)


def dihedral(r):
    for s in range(r):
        yield tuple((i + s) % r for i in range(r))
        yield tuple((s - i) % r for i in range(r))


def moved(index, g):
    """ext vector and safe set of the configuration with ring position i renamed g[i]."""
    inv = [0] * ring
    for i, gi in enumerate(g):
        inv[gi] = i
    # new colouring k (on new positions) corresponds to old colouring i -> k[g[i]]
    e = np.array([ext[index][where[canon_key(tuple(k[g[i]] for i in range(ring)))]] for k in cols])
    s = set()
    for j in safe[index]:
        s.add(pid[tuple(sorted(tuple(sorted(g[i] for i in b)) for b in ncp[j]))])
    return e, s


def feasible(e, j):
    target = B[:, j].astype(bool) & ~e
    return target.any() and lp_size(B, e, target) is not None


works = {c.index: {j for j in safe[c.index] if feasible(ext[c.index], j)} for c in cfgs}
have = [i for i in works if works[i]]


def pair_job(pair):
    a, b = pair
    hits, first = 0, ""
    for g in dihedral(ring):
        e_b, s_b = moved(b, g)
        e_all = ext[a] & e_b
        for j in sorted(works[a] & s_b):
            if feasible(e_all, j):
                hits += 1
                if hits == 1:
                    first = f"g = {g}, tau = " + " ".join("~".join(str(v + 1) for v in blk) for blk in ncp[j] if len(blk) > 1)
    return a, b, hits, first


if __name__ == "__main__":
    from multiprocessing import Pool
    print("configurations with a certificate:", have, flush=True)
    with Pool() as pool:
        for a, b, hits, first in pool.imap_unordered(pair_job, list(combinations(have, 2))):
            print("pair", a, b, "shared (symmetry, reducer) choices:", hits, first, flush=True)
