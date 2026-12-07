"""Independent reducibility checker, written in vertex-coloring language.

RSST work with edge 3-colorings ("tri-colorings") of a near-triangulation.
By Tait's correspondence these are the same thing as vertex 4-colorings taken
up to a translation of the colors (colors live in Z2 x Z2, and an edge gets
the sum of its ends). So:

    canonical ring edge-colorings (up to S3)  <->  ring vertex 4-colorings up to S4

and the counts a = |C(K)| and b = |C'(K)| in unavoidable.conf can be compared
directly with what this module computes. Nothing here is derived from the
authors' program reduce.c.

Definitions used
----------------
G      the free completion: the configuration plus its ring R (a cycle of r
       vertices, numbered 0..r-1 here).
C      ring colorings that extend to a proper 4-coloring of G.
Kempe structure.  Split the four colors into two pairs P | Q (three ways).
       Outside the ring, a minimal counterexample is a triangulated disk. A
       P-chain is a connected piece of the subgraph on P-colored vertices,
       likewise Q-chains. Around the ring, maximal runs of same-pair vertices
       alternate P, Q, P, Q, ... (2k runs). Which runs are joined by chains is
       a non-crossing pattern: equivalently a non-crossing perfect matching of
       the 2k places where the pair changes.
       Swapping the two colors on any chain gives another valid coloring.
       This picture is motivation. What the code relies on is lemma L001
       (lemmas/L001-consistency-in-vertex-language.md): the orbits below are
       exactly RSST's sets of edge-colorings that fit a signed matching.
Orbit  a pattern together with all the ring colorings reachable by swapping
       chains.
Consistent set.  A set B of ring colorings such that for every coloring in B
       and every split P | Q, some orbit containing it lies entirely in B.
C'     the largest consistent set disjoint from C. If a minimal counter-
       example contained K, its ring coloring would lie in C'.

D-reducible: C' is empty.
C-reducible: there is a contract X (a few edges of G) such that no coloring
       in C' extends to G with the edges of X collapsed.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import numpy as np

CACHE = Path(__file__).resolve().parent.parent / ".cache"

# The six permutations of the colors that fix color 0.
_PERMS_FIX0 = [(0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3), (0, 2, 3, 1), (0, 3, 1, 2), (0, 3, 2, 1)]


# --------------------------------------------------------------------------
# Ring colorings
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def canonical_colorings(r: int) -> tuple[tuple[int, ...], ...]:
    """Proper 4-colorings of the r-cycle, one per S4-orbit, in lexicographic order.

    Canonical means colors appear in order of first use: 0, then 1, then ...
    """
    out: list[tuple[int, ...]] = []
    c = [0] * r

    def rec(i: int, used: int) -> None:
        if i == r:
            if c[r - 1] != c[0]:
                out.append(tuple(c))
            return
        for col in range(min(used + 1, 4)):
            if col != c[i - 1]:
                c[i] = col
                rec(i + 1, max(used, col + 1))

    rec(1, 1)
    return tuple(out)


def code_of(col) -> int:
    x = 0
    for i, v in enumerate(col):
        x |= v << (2 * i)
    return x


@lru_cache(maxsize=None)
def canonical_index(r: int) -> dict[int, int]:
    return {code_of(c): i for i, c in enumerate(canonical_colorings(r))}


# --------------------------------------------------------------------------
# Step A: which ring colorings extend into the configuration?
# --------------------------------------------------------------------------

def extendable_ids(n: int, r: int, adj: list[list[int]]) -> list[int]:
    """Ids (positions in canonical_colorings(r)) of ring colorings that extend to G.

    `adj` is 1-based as in the data file. Depth-first search over canonical
    ring colorings; a branch is cut as soon as the interior has no coloring
    compatible with the ring vertices fixed so far.
    """
    m = n - r
    # interior vertices renumbered 0..m-1
    ring_to_int = [[v - r - 1 for v in adj[i + 1] if v > r] for i in range(r)]
    int_adj = [[v - r - 1 for v in adj[u + r + 1] if v > r] for u in range(m)]

    # Order the interior so that each vertex comes after a neighbor (BFS).
    order = [0]
    seen = {0}
    for u in order:
        for v in int_adj[u]:
            if v not in seen:
                seen.add(v)
                order.append(v)
    assert len(order) == m, "interior is not connected"
    pos = {u: i for i, u in enumerate(order)}
    earlier = [[v for v in int_adj[u] if pos[v] < pos[u]] for u in order]

    forb = [0] * m            # bitmask of colors forbidden by colored ring neighbors
    icol = [0] * m

    def interior_ok(i: int) -> bool:
        if i == m:
            return True
        u = order[i]
        avail = 15 & ~forb[u]
        for v in earlier[i]:
            avail &= ~(1 << icol[v])
        while avail:
            bit = avail & -avail
            icol[u] = bit.bit_length() - 1
            if interior_ok(i + 1):
                return True
            avail ^= bit
        return False

    index = canonical_index(r)
    ring = [0] * r
    result: list[int] = []

    def rec(i: int, used: int) -> None:
        if i == r:
            if ring[r - 1] != ring[0]:
                result.append(index[code_of(ring)])
            return
        last = i == r - 1
        for col in range(min(used + 1, 4)):
            if col == ring[i - 1] or (last and col == ring[0]):
                continue
            bit = 1 << col
            saved = [forb[u] for u in ring_to_int[i]]
            dead = False
            for u in ring_to_int[i]:
                forb[u] |= bit
                if forb[u] == 15:
                    dead = True
            if not dead and interior_ok(0):
                ring[i] = col
                rec(i + 1, max(used, col + 1))
            for u, s in zip(ring_to_int[i], saved):
                forb[u] = s

    # ring vertex 0 gets color 0
    for u in ring_to_int[0]:
        forb[u] |= 1
    rec(1, 1)
    return result


# --------------------------------------------------------------------------
# Step B: Kempe structure of the r-ring (depends only on r)
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def noncrossing_matchings(k: int) -> tuple[tuple[tuple[int, int], ...], ...]:
    """All non-crossing perfect matchings of points 0..2k-1 on a circle."""
    def rec(pts: tuple[int, ...]):
        if not pts:
            yield ()
            return
        a = pts[0]
        for j in range(1, len(pts), 2):
            for inner in rec(pts[1:j]):
                for outer in rec(pts[j + 1:]):
                    yield ((a, pts[j]),) + inner + outer
    return tuple(rec(tuple(range(2 * k))))


@lru_cache(maxsize=None)
def _matching_tables(k: int):
    """For each non-crossing matching on 2k change-points, describe the chains.

    Arcs (runs) are numbered 0..2k-1; arc j lies between change-points j-1 and j,
    and arc 0 is the one containing ring vertex 0. Even arcs are P, odd arcs Q.
    A chord (i, j) puts arcs i+1 and j in one region, and arcs i and j+1 in one
    region. The regions are the chains ("blocks"); there are k+1 of them.

    Returns
      var_arcs   (nm, k-1)       arcs that are not the first arc of their block
      flip_blk   (nm, k-1, 2k)   0/1 rows: the blocks that may be swapped
    The block of arc 0 and the block of arc 1 are never swapped: swapping every
    P-chain, or every Q-chain, is just a renaming of colors.
    """
    ms = noncrossing_matchings(k)
    nm = len(ms)
    t = k - 1
    var_arcs = np.zeros((nm, t), dtype=np.int64)
    flip_blk = np.zeros((nm, t, 2 * k), dtype=np.int64)
    for mi, m in enumerate(ms):
        parent = list(range(2 * k))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i, j in m:
            for x, y in ((i + 1, j), (i, (j + 1) % (2 * k))):
                rx, ry = find(x), find(y)
                if rx != ry:
                    parent[max(rx, ry)] = min(rx, ry)
        blocks: dict[int, list[int]] = {}
        for a in range(2 * k):
            blocks.setdefault(find(a), []).append(a)
        assert len(blocks) == k + 1
        assert all(len({a % 2 for a in b}) == 1 for b in blocks.values())
        va = [a for b in blocks.values() for a in b[1:]]
        assert len(va) == t
        var_arcs[mi] = va
        fixed = {find(0), find(1)}
        row = 0
        for root, b in blocks.items():
            if root in fixed:
                continue
            flip_blk[mi, row, b] = 1
            row += 1
        assert row == t
    return var_arcs, flip_blk


@lru_cache(maxsize=None)
def _subsets(t: int) -> np.ndarray:
    """(2^t, t) 0/1 matrix listing all subsets of t items."""
    return ((np.arange(1 << t)[:, None] >> np.arange(t)[None, :]) & 1).astype(np.int64)


def _raw_table(r: int):
    """Lookup from a raw coloring with vertex 0 colored 0 to (canonical id, split index).

    The split index says which of the three splits of the canonical colors
    corresponds to the raw split {0,1} | {2,3}: it is (partner of canonical
    color 0) - 1.
    """
    canon = np.array(canonical_colorings(r), dtype=np.int64)        # (N, r)
    shifts = 2 * np.arange(r, dtype=np.int64)
    codes, ids, thetas = [], [], []
    N = canon.shape[0]
    for perm in _PERMS_FIX0:
        p = np.array(perm, dtype=np.int64)
        raw = p[canon]
        codes.append((raw << shifts).sum(axis=1))
        ids.append(np.arange(N, dtype=np.int64))
        inv1 = perm.index(1)           # canonical color whose raw color is 1
        thetas.append(np.full(N, inv1 - 1, dtype=np.int64))
    codes = np.concatenate(codes)
    ids = np.concatenate(ids)
    thetas = np.concatenate(thetas)
    ucodes, first = np.unique(codes, return_index=True)
    return ucodes, ids[first] * 3 + thetas[first]


def kempe_orbits(r: int) -> list[np.ndarray]:
    """All Kempe orbits of the r-ring, as arrays of keys.

    Each array has one row per orbit; entries are 3*id + split, meaning
    "coloring `id`, seen through split number `split`, lies in this orbit".
    Cached on disk because the r = 14 table has tens of millions of entries.
    """
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"kempe_r{r}.npz"
    if f.exists():
        with np.load(f) as z:
            return [z[k] for k in sorted(z.files, key=lambda s: int(s[1:]))]

    ucodes, ukeys = _raw_table(r)
    canon = canonical_colorings(r)
    per_k: dict[int, list[np.ndarray]] = {}

    # k = 0: every ring vertex in P. Only possible for r even: the coloring 0101...
    if r % 2 == 0:
        alt = tuple(i % 2 for i in range(r))
        per_k[0] = [np.array([[3 * canon.index(alt) + 0]], dtype=np.int32)]

    for pattern in range(1, 1 << (r - 1)):
        cls = [(pattern >> (v - 1)) & 1 if v else 0 for v in range(r)]   # 1 = Q; vertex 0 is P
        changes = [e for e in range(r) if cls[e] != cls[(e + 1) % r]]
        k = len(changes) // 2
        # arcs: arc j (j >= 1) = vertices changes[j-1]+1 .. changes[j];
        # arc 0 = changes[-1]+1 .. r-1 together with 0 .. changes[0]
        arc_mask = np.zeros(2 * k, dtype=np.int64)
        base = 0
        for j in range(2 * k):
            if j == 0:
                verts = list(range(changes[-1] + 1, r)) + list(range(0, changes[0] + 1))
                offs = [v - r for v in range(changes[-1] + 1, r)] + list(range(0, changes[0] + 1))
            else:
                verts = list(range(changes[j - 1] + 1, changes[j] + 1))
                offs = list(range(len(verts)))
            for v, o in zip(verts, offs):
                arc_mask[j] |= 1 << (2 * v)
                base |= ((2 * cls[v]) | (o & 1)) << (2 * v)     # colors alternate along a run
        var_arcs, flip_blk = _matching_tables(k)
        sub = _subsets(k - 1)
        sv = arc_mask[var_arcs] @ sub.T          # (nm, 2^(k-1)): choices of orbit
        sb = (flip_blk @ arc_mask) @ sub.T       # (nm, 2^(k-1)): members of an orbit
        members = base ^ sv[:, :, None] ^ sb[:, None, :]
        idx = np.searchsorted(ucodes, members)
        assert np.array_equal(ucodes[idx], members)
        keys = ukeys[idx].reshape(-1, sb.shape[1]).astype(np.int32)
        per_k.setdefault(k, []).append(keys)

    out = {f"k{k}": np.concatenate(v) for k, v in per_k.items()}
    np.savez(f, **out)
    return [out[k] for k in sorted(out, key=lambda s: int(s[1:]))]


def maximal_consistent(r: int, extendable: list[int], orbits: list[np.ndarray]) -> np.ndarray:
    """Boolean array over canonical colorings: membership in C'."""
    N = len(canonical_colorings(r))
    B = np.ones(N, dtype=bool)
    B[extendable] = False
    live = orbits
    while True:
        B3 = np.repeat(B, 3)
        live = [o[B3[o].all(axis=1)] for o in live]     # orbits lying entirely in B
        mark = np.zeros(3 * N, dtype=bool)
        for o in live:
            mark[o.ravel()] = True
        if r % 2 == 0:
            # The 2-colored coloring 0101... has id 0. Its colors 2 and 3 are
            # both unused, so splits 1 and 2 are the same split for it.
            mark[1] = mark[2] = mark[1] | mark[2]
        newB = B & mark.reshape(N, 3).all(axis=1)
        if np.array_equal(newB, B):
            return B
        B = newB


# --------------------------------------------------------------------------
# Step C: contracts
# --------------------------------------------------------------------------

def contract_extends(n: int, r: int, adj: list[list[int]],
                     contract: list[tuple[int, int]], ring_col: tuple[int, ...]) -> bool | None:
    """Does `ring_col` extend to a 4-coloring of G with the contract edges collapsed?

    Returns None if the collapsed graph has a loop (then it has no colorings at all).
    """
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x, y in contract:
        parent[find(x)] = find(y)
    nbrs: dict[int, set[int]] = {}
    for i in range(1, n + 1):
        for j in adj[i]:
            a, b = find(i), find(j)
            if a == b:
                if (i, j) not in contract and (j, i) not in contract:
                    return None
                continue
            nbrs.setdefault(a, set()).add(b)
            nbrs.setdefault(b, set()).add(a)
    color: dict[int, int] = {}
    for i in range(1, r + 1):
        a = find(i)
        if color.setdefault(a, ring_col[i - 1]) != ring_col[i - 1]:
            return False
    for a, c in color.items():
        if any(color.get(b) == c for b in nbrs.get(a, ())):
            return False
    todo = [a for a in nbrs if a not in color]

    def rec(i: int) -> bool:
        if i == len(todo):
            return True
        a = todo[i]
        usedc = {color[b] for b in nbrs[a] if b in color}
        for c in range(4):
            if c not in usedc:
                color[a] = c
                if rec(i + 1):
                    return True
                del color[a]
        return False

    return rec(0)


def finite_triangles(n: int, r: int, adj: list[list[int]]) -> set[frozenset[int]]:
    """The finite regions of the free completion, read off the rotation system."""
    tris: set[frozenset[int]] = set()
    for i in range(1, n + 1):
        d = len(adj[i])
        for j in range(d - 1 if i <= r else d):       # ring vertices: no wrap-around
            tris.add(frozenset((i, adj[i][j], adj[i][(j + 1) % d])))
    assert len(tris) == 2 * n - r - 2, "Euler count of finite regions"
    return tris


def contract_problems(n: int, r: int, adj: list[list[int]],
                      contract: list[tuple[int, int]]) -> list[str]:
    """Check the side conditions RSST put on a contract X (JCTB 70, 1997).

    p. 9   X is a nonempty subset of E(S) - E(R), sparse in S.
    p. 6   sparse: every region is incident with at most one edge of X, and
           the infinite region with none.
    (3.2)  1 <= |X| <= 4.
    (3.6)  if |X| = 4 there is a triad for X: a vertex v of the configuration
           such that (ii) at least three neighbours of v are incident with a
           member of X, and (iii) if v has degree 5, not every member of X
           faces v.  (An edge e faces v if e is not incident with v and some
           finite triangle is incident with both.)
    The coloring condition is checked separately. Empty list means all hold.
    """
    bad: list[str] = []
    X = [frozenset(e) for e in contract]
    if not (1 <= len(X) <= 4):
        bad.append("need 1 <= |X| <= 4")
    if len(set(X)) != len(X) or any(len(e) != 2 for e in X):
        bad.append("repeated or degenerate edge")
    for x, y in contract:
        if y not in adj[x] or x not in adj[y]:
            bad.append(f"{x}-{y} is not an edge")
        if x <= r and y <= r:
            bad.append(f"{x}-{y} is a ring edge")
    tris = finite_triangles(n, r, adj)
    for t in tris:
        if sum(1 for e in X if e <= t) > 1:
            bad.append(f"not sparse: triangle {sorted(t)} has two edges of X")
    if len(X) == 4:
        touched = set().union(*X)

        def is_triad(v: int) -> bool:
            if sum(1 for u in adj[v] if u in touched) < 3:
                return False
            if len(adj[v]) == 5:
                faces = [v not in e and (e | {v}) in tris for e in X]
                if all(faces):
                    return False
            return True

        if not any(is_triad(v) for v in range(r + 1, n + 1)):
            bad.append("|X| = 4 but no triad")
    return bad
