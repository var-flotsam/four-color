"""Build the free completion of a configuration, and enumerate sub-configurations.

A configuration here is given by the rotation system of its vertices inside
some larger plane graph: rot[v] is the clockwise cyclic list of all neighbours
of v, and `inside` is the set of vertices that belong to the configuration.
Entries of rot[v] that are not in `inside` only matter through their position:
they say where the outside is, and gamma(v) = len(rot[v]).

build() returns a Config in the format of unavoidable.conf (ring vertices
1..r in order, then the configuration), or None if the vertex set does not
form a configuration in RSST's sense:
  (i)   G - v has at most two components, and if two then gamma(v) = deg(v) + 2;
  (ii)  gamma(v) > deg(v) on the boundary, gamma(v) = deg(v) off it, gamma >= 5;
  (iii) ring-size >= 2;
and every bounded face of the induced graph must be a triangle of the host.
"""
from __future__ import annotations

from collections import deque

from .rsst_format import Config, validate


def build(rot: dict[int, list[int]], inside: set[int], name: str = "") -> Config | None:
    inside = set(inside)
    order = sorted(inside)
    if not order or any(len(rot[v]) < 5 for v in order):
        return None

    # connected?
    seen = {order[0]}
    q = deque([order[0]])
    while q:
        v = q.popleft()
        for x in rot[v]:
            if x in inside and x not in seen:
                seen.add(x)
                q.append(x)
    if len(seen) != len(order):
        return None

    # corners: maximal cyclic runs of outside entries in each rotation
    corners = []            # (v, start position, length)
    corner_at = {}          # (v, position of the first outside entry) -> corner index
    for v in order:
        R = rot[v]
        d = len(R)
        out = [x not in inside for x in R]
        if all(out):
            if len(order) != 1:
                return None
            corners.append((v, 0, d))
            corner_at[(v, 0)] = 0
            continue
        mine = []
        for i in range(d):
            if out[i] and not out[i - 1]:
                g = 1
                while out[(i + g) % d]:
                    g += 1
                corner_at[(v, i)] = len(corners)
                corners.append((v, i, g))
                mine.append(g)
        if len(mine) > 2 or (len(mine) == 2 and mine != [1, 1]):
            return None     # condition (i)

    if len(order) == 1:
        v, _, g = corners[0]
        r, n = g, g + 1
        adj: list[list[int]] = [[] for _ in range(n + 1)]
        adj[n] = list(range(1, r + 1))
        for i in range(1, r + 1):
            adj[i] = [i % r + 1, n, (i - 2) % r + 1]
        c = Config(0, name, n, r, 0, 0, [], adj, [0] * n)
        return c if not validate(c) else None

    # Walk the outer face. The corner after (v, run, b), where b is the inside
    # neighbour that follows the run, is the corner at b whose run follows v.
    def next_corner(ci):
        v, i, g = corners[ci]
        R = rot[v]
        b = R[(i + g) % len(R)]
        Rb = rot[b]
        return corner_at.get((b, (Rb.index(v) + 1) % len(Rb)))

    start = next((k for k, (_, _, g) in enumerate(corners) if g >= 2), None)
    if start is None:
        return None                                   # ring-size would be < 2
    walk = [start]
    while True:
        nxt = next_corner(walk[-1])
        if nxt is None:
            return None                               # a bounded face that is not a triangle
        if nxt == start:
            break
        walk.append(nxt)
        if len(walk) > len(corners):
            return None
    if len(walk) != len(corners):
        return None                                   # some outside run is a hole

    # Ring vertices. Each corner has slots 0..g-1 in clockwise order around v.
    # The last slot of a corner and the first slot of the next corner are the
    # same ring vertex. Numbering starts at slot 1 of the first corner, so that
    # every ring vertex is met in one contiguous stretch of the walk.
    ring_of: dict[tuple[int, int], int] = {}
    ring_nbrs: dict[int, list[int]] = {}
    r = 0
    for pos, ci in enumerate(walk):
        v, _, g = corners[ci]
        for j in range(g):
            if pos == 0 and j == 0:
                continue                              # numbered last
            if j > 0 or pos == 0:
                r += 1
            ring_of[(ci, j)] = r
            ring_nbrs.setdefault(r, []).append(v)
    ring_of[(walk[0], 0)] = r
    ring_nbrs[r].append(corners[walk[0]][0])
    if r < 2:
        return None

    n = r + len(order)
    newid = {v: r + 1 + k for k, v in enumerate(order)}
    adj = [[] for _ in range(n + 1)]
    for v in order:
        R = rot[v]
        d = len(R)
        row = []
        for i in range(d):
            if R[i] in inside:
                row.append(newid[R[i]])
            else:
                s0 = i
                while (v, s0) not in corner_at:
                    s0 = (s0 - 1) % d
                row.append(ring_of[(corner_at[(v, s0)], (i - s0) % d)])
        adj[newid[v]] = row
    for x in range(1, r + 1):
        # clockwise at a ring vertex: next ring vertex, then the configuration
        # vertices in reverse order of the walk, then the previous ring vertex
        adj[x] = [x % r + 1] + [newid[v] for v in reversed(ring_nbrs[x])] + [(x - 2) % r + 1]
    c = Config(0, name, n, r, 0, 0, [], adj, [0] * n)
    return c if not validate(c) else None


def interior_rotation(c: Config) -> tuple[dict[int, list[int]], set[int]]:
    inside = set(range(c.r + 1, c.n + 1))
    return {v: c.adj[v] for v in inside}, inside


def sub_configurations(c: Config):
    """Yield (vertex set, Config) for every proper sub-configuration of c: a proper
    subset W of the configuration's vertices such that the induced graph, with the
    same degrees gamma, is itself a configuration appearing in c."""
    rot, inside = interior_rotation(c)
    full = frozenset(inside)
    seen = {full}
    stack = [full]
    while stack:
        W = stack.pop()
        for v in W:
            U = W - {v}
            if not U or U in seen:
                continue
            seen.add(U)
            sub = build(rot, set(U))
            # Deleting vertices one at a time from a valid set reaches every valid
            # subset only if we also pass through invalid ones, so always recurse.
            stack.append(U)
            if sub is not None:
                yield U, sub
