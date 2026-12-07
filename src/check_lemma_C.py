"""Test Lemma C of L004 (when may ring vertices be merged?) on real triangulations.

Usage:  python -m src.check_lemma_C [max_ring] [walks]

Lemma C says: if `merge_is_safe(c, u, w)` holds, then in every internally
6-connected triangulation T in which the configuration appears, the images of
ring vertices u and w are not two different adjacent vertices; and if
`surely_distinct(c, u, w)` holds, the images are different. This program does
not prove that. It looks for a counterexample:

1. Build internally 6-connected triangulations: start from a few symmetric
   ones (two poles joined by layers of k-cycles) and walk randomly by edge
   flips and vertex insertions, keeping every triangulation that has no short
   circuit. Short circuits are found by brute force, straight from RSST's
   definition, with no shared code with the lemma.
2. In each one, find every appearance of every configuration with ring size at
   most max_ring (an induced copy of K with the prescribed degrees whose edge
   order around every vertex matches the free completion), and read off the
   projection phi on the ring.
3. For every pair of ring vertices compare what phi does with what the two
   functions promise.

The run fails if a promise is broken, or if the test was empty (no adjacent or
identified ring pairs seen at all). It is a random test: passing it is
evidence, not proof.

The idea and first version of this test came from an independent review of
Lemma C on 2026-12-07.
"""
from __future__ import annotations

import random
import sys
import time
from collections import Counter
from itertools import combinations

from .rsst_format import parse
from .stage3_small_identities import merge_is_safe, surely_distinct

# --------------------------------------------------------------------------
# triangulations as rotation systems: rot[v] = neighbours of v in cyclic order
# --------------------------------------------------------------------------

def faces_of(rot):
    return {frozenset((v, nb[i], nb[(i + 1) % len(nb)])) for v, nb in rot.items() for i in range(len(nb))}


def check_triangulation(rot) -> None:
    n = len(rot)
    e = sum(len(x) for x in rot.values()) // 2
    faces = faces_of(rot)
    assert all(len(f) == 3 for f in faces) and e == 3 * n - 6 and len(faces) == 2 * n - 4
    for v, nb in rot.items():
        assert len(set(nb)) == len(nb) and v not in nb and all(v in rot[w] for w in nb)


def has_short_circuit(rot) -> bool:
    """RSST: a circuit with at most 5 edges and a vertex strictly on each side,
    two on each side if it has exactly 5 edges."""
    faces = list(faces_of(rot))
    edge_faces: dict = {}
    for i, f in enumerate(faces):
        for a, b in combinations(sorted(f), 2):
            edge_faces.setdefault((a, b), []).append(i)

    def separates(cyc) -> bool:
        on = {(min(a, b), max(a, b)) for a, b in zip(cyc, cyc[1:] + cyc[:1])}
        seen, stack = {0}, [0]
        while stack:                                   # faces reachable without crossing the circuit
            f = stack.pop()
            for a, b in combinations(sorted(faces[f]), 2):
                if (a, b) not in on:
                    for g in edge_faces[(a, b)]:
                        if g not in seen:
                            seen.add(g)
                            stack.append(g)
        side1 = set().union(*(faces[f] for f in seen)) - set(cyc)
        side2 = set(rot) - set(cyc) - side1
        need = 2 if len(cyc) == 5 else 1
        return len(side1) >= need and len(side2) >= need

    def grow(path) -> bool:
        for z in rot[path[-1]]:
            if z == path[0] and len(path) >= 3:
                if path[1] < path[-1] and separates(path):
                    return True
            elif z > path[0] and z not in path and len(path) < 5:
                if grow(path + [z]):
                    return True
        return False

    return any(grow([s]) for s in sorted(rot))


def flip(rot, a, b) -> bool:
    ra = rot[a]
    i = ra.index(b)
    c, d = ra[i - 1], ra[(i + 1) % len(ra)]
    if c == d or d in rot[c]:
        return False
    ra.remove(b)
    rot[b].remove(a)
    for x, y in ((c, d), (d, c)):
        rx = rot[x]
        i, j = rx.index(a), rx.index(b)
        rx.insert(i + 1 if (i + 1) % len(rx) == j else j + 1, y)
    return True


def subdivide(rot, a, b, m):
    ra = rot[a]
    i = ra.index(b)
    c, d = ra[i - 1], ra[(i + 1) % len(ra)]
    ra[i] = m
    rot[b][rot[b].index(a)] = m
    for x in (c, d):
        rx = rot[x]
        i, j = rx.index(a), rx.index(b)
        rx.insert(i + 1 if (i + 1) % len(rx) == j else j + 1, m)
    rot[m] = [c, b, d, a]
    return c


def layered(k: int, layers: int):
    """Two poles joined by `layers` cycles of length k."""
    ring = lambda level, i: 2 + level * k + (i % k)
    rot = {0: [ring(0, i) for i in range(k)], 1: [ring(layers - 1, i) for i in range(k)][::-1]}
    for level in range(layers):
        for i in range(k):
            up = [0] if level == 0 else [ring(level - 1, i - 1), ring(level - 1, i)]
            down = [1] if level == layers - 1 else [ring(level + 1, i + 1), ring(level + 1, i)]
            rot[ring(level, i)] = up + [ring(level, i + 1)] + down + [ring(level, i - 1)]
    return rot


def degree_key(rot):
    return tuple(sorted((len(nb), tuple(sorted(len(rot[w]) for w in nb))) for nb in rot.values()))


def generate(walks: int, rng) -> list:
    found: dict = {}
    seeds = []
    for k, layers in ((5, 2), (6, 2), (5, 3), (6, 3), (7, 2), (7, 3), (6, 4)):
        rot = layered(k, layers)
        check_triangulation(rot)
        if not has_short_circuit(rot):
            seeds.append(rot)
            found[degree_key(rot)] = rot
    for _ in range(walks):
        rot = {v: list(nb) for v, nb in rng.choice(seeds).items()}
        nmax = rng.choice((16, 20, 24, 28))
        for _ in range(60):
            a = rng.choice(list(rot))
            b = rng.choice(rot[a])
            if rng.random() < 0.05 and len(rot) < nmax:
                if len(rot[a]) < 6:
                    continue
                c = subdivide(rot, a, b, max(rot) + 1)
                assert flip(rot, a, c)
            elif len(rot[a]) >= 6 and len(rot[b]) >= 6:
                flip(rot, a, b)
            else:
                continue
            key = degree_key(rot)
            if key not in found:
                found[key] = None if has_short_circuit(rot) else {v: list(nb) for v, nb in rot.items()}
    good = [r for r in found.values() if r is not None]
    for r in good:
        check_triangulation(r)
    return good


def oriented(rot):
    """Reverse rotations where needed so that all are clockwise in one drawing."""
    rot = {v: list(nb) for v, nb in rot.items()}
    succ = lambda v, w: rot[v][(rot[v].index(w) + 1) % len(rot[v])]
    pred = lambda v, w: rot[v][rot[v].index(w) - 1]
    start = next(iter(rot))
    seen, stack = {start}, [start]
    while stack:
        v = stack.pop()
        for w in rot[v]:
            if w not in seen:
                if succ(v, w) != pred(w, v):
                    rot[w].reverse()
                seen.add(w)
                stack.append(w)
    assert all(succ(v, w) == pred(w, v) for v in rot for w in rot[v])
    return rot


# --------------------------------------------------------------------------
# appearances and projections
# --------------------------------------------------------------------------

def induced_copies(c, rot, adjs):
    """Maps g from the vertices of K to T: induced, with the prescribed degrees."""
    r, n = c.r, c.n
    inner = list(range(r + 1, n + 1))
    sadj = {x: set(c.adj[x]) for x in inner}
    order = [inner[0]]
    while len(order) < len(inner):
        order.append(next(x for x in inner if x not in order and any(y in sadj[x] for y in order)))
    out, g, used = [], {}, set()

    def rec(i):
        if i == len(order):
            out.append(dict(g))
            return
        x = order[i]
        if i == 0:
            cand = [v for v in rot if len(rot[v]) == len(c.adj[x])]
        else:
            y = next(y for y in order[:i] if y in sadj[x])
            cand = [v for v in rot[g[y]] if len(rot[v]) == len(c.adj[x])]
        for v in cand:
            if v not in used and all((g[y] in adjs[v]) == (y in sadj[x]) for y in order[:i]):
                g[x] = v
                used.add(v)
                rec(i + 1)
                del g[x]
                used.discard(v)

    rec(0)
    return out


def projection(c, rot, g):
    """phi on the ring vertices, or None if the edge orders do not match in either orientation."""
    r, n = c.r, c.n
    image = set(g.values())
    for sign in (1, -1):
        phi, ok = {}, True
        for x in range(r + 1, n + 1):
            sa, ta = c.adj[x], rot[g[x]]
            d = len(sa)
            i0 = next(i for i in range(d) if sa[i] > r)
            j0 = ta.index(g[sa[i0]])
            for t in range(d):
                s, v = sa[(i0 + t) % d], ta[(j0 + sign * t) % d]
                if (s > r and g[s] != v) or (s <= r and (v in image or phi.setdefault(s, v) != v)):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return phi
    return None


def main(max_ring: int = 9, walks: int = 400) -> None:
    t0 = time.time()
    tris = [oriented(t) for t in generate(walks, random.Random(1))]
    sizes = sorted(len(t) for t in tris)
    print(f"{len(tris)} internally 6-connected triangulations with {sizes[0]} to {sizes[-1]} vertices "
          f"({time.time() - t0:.0f}s)", flush=True)
    # used in C1: every ring edge lies on a triangle whose third vertex is in K
    assert all(any(x > c.r for x in set(c.adj[v]) & set(c.adj[v % c.r + 1]))
               for c in parse() for v in range(1, c.r + 1))
    cfgs = [c for c in parse() if c.r <= max_ring]
    promise = {}
    for c in cfgs:
        pairs = list(combinations(range(1, c.r + 1), 2))
        promise[c.index] = ({p: surely_distinct(c, *p) for p in pairs}, {p: merge_is_safe(c, *p) for p in pairs})
    stats: Counter = Counter()
    appeared = set()
    broken = []
    for ti, rot in enumerate(tris):
        adjs = {v: set(nb) for v, nb in rot.items()}
        for c in cfgs:
            distinct, safe = promise[c.index]
            for g in induced_copies(c, rot, adjs):
                phi = projection(c, rot, g)
                if phi is None:
                    continue
                r = c.r
                assert len(phi) == r and all(phi[i % r + 1] in adjs[phi[i]] for i in range(1, r + 1))
                stats["appearances"] += 1
                appeared.add(c.index)
                stats["appearances where two ring vertices coincide"] += len(set(phi.values())) < r
                for (u, w) in distinct:
                    same = phi[u] == phi[w]
                    adjacent = not same and phi[w] in adjs[phi[u]]
                    ring_neighbours = (w - u) in (1, r - 1)
                    stats["pairs promised safe"] += safe[(u, w)]
                    stats["pairs promised distinct"] += distinct[(u, w)]
                    stats["pairs that coincide"] += same
                    stats["non-neighbour pairs adjacent in T"] += adjacent and not ring_neighbours
                    if distinct[(u, w)] and same:
                        broken.append(("distinct", c.index, u, w, ti))
                    if safe[(u, w)] and adjacent:
                        broken.append(("safe", c.index, u, w, ti))
    for k, v in sorted(stats.items()):
        print(f"  {k}: {v:,}")
    print(f"  configurations that appeared: {len(appeared)} of {len(cfgs)}")
    print(f"  broken promises: {len(broken)} {broken[:10]}")
    assert not broken
    assert stats["pairs that coincide"] > 0 and stats["non-neighbour pairs adjacent in T"] > 0, "empty test"
    print(f"Lemma C: no counterexample found ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main(*(int(v) for v in sys.argv[1:3]))
