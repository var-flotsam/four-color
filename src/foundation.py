"""Tools for src/check_foundation.py and src/test_foundation.py, the checks of the draft L021.

Written from the text of the draft. Nothing of the other modules in src/ is imported, so that these checks are a second way.
1. The file of RSST; what section 1 of the draft asks of a free completion, (K1) to (K5); the two sides of a K-path, and Lemma 3.
2. Words, splits, arcs, patterns, divisions into classes, swaps (section 4 of the draft).
3. Triangulations of the sphere in which a configuration appears, also with ring vertices that have the same image; the sides of circuits
   in them; contraction in the drawing. They serve to test the lemmas on real graphs, and for section 8 of the draft.
"""
from __future__ import annotations

import random
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data" / "rsst" / "unavoidable.conf"


class Refused(Exception):
    """A check failed."""


def need(ok, why):
    if not ok:
        raise Refused(why)


class Conf:
    """A configuration K with its free completion.  Ring 1..r, K = r+1..n, rot[v] = neighbours in clockwise order.
    For a ring vertex the list runs from one ring neighbour to the other through the inside."""

    def __init__(self, r, rot, name=""):
        self.r, self.rot, self.name = r, {v: list(x) for v, x in rot.items()}, name
        self.n = len(rot)
        self.K = [v for v in rot if v > r]
        self.nb = {v: frozenset(x) for v, x in rot.items()}

    def copy(self):
        return Conf(self.r, self.rot, self.name)


def read_data(path=DATA):
    out, block = {}, []
    for line in list(Path(path).read_text(encoding="utf-8").splitlines()) + [""]:
        if line.strip():
            block.append(line)
        elif block:
            n, r = map(int, block[1].split()[:2])
            rot = {}
            for row in block[3:3 + n]:
                x = list(map(int, row.split()))
                need(len(x) == 2 + x[1], f"row of {x[0]}")
                rot[x[0]] = x[2:]
            out[len(out) + 1] = Conf(r, rot, str(len(out) + 1))
            out[len(out)].extendable = int(block[1].split()[2])      # as printed by RSST
            block = []
    return out


# ---------------------------------------------------------------- what the foundation asks of the free completion
def connected(vertices, nb):
    vertices = set(vertices)
    if not vertices:
        return False
    seen, todo = set(), [min(vertices)]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo += [w for w in nb[v] if w in vertices and w not in seen]
    return seen == vertices


def corners(c, x):
    """The stretches of ring neighbours of x between consecutive neighbours in K, as lists (before, ring..., after)."""
    row = c.rot[x]
    inner = [i for i, y in enumerate(row) if y > c.r]
    out = []
    for a, i in enumerate(inner):
        j = inner[(a + 1) % len(inner)]
        between = [row[(i + s) % len(row)] for s in range(1, (j - i) % len(row) or len(row))]
        if between:
            out.append((row[i], between, row[j]))
    return out


def check_completion(c):
    """Conditions (K1)-(K5) of section 1. K4 is checked in a stronger form: more than one corner only at a vertex
    without which K falls apart."""
    r, nb = c.r, c.nb
    need(set(c.rot) == set(range(1, c.n + 1)), "numbering")
    for v, row in c.rot.items():
        need(len(set(row)) == len(row) and v not in row, f"K1: loop or double edge at {v}")
        need(all(v in nb[w] for w in row), f"K1: not symmetric at {v}")
    need(r >= 6, "K1: r >= 6")
    for i in range(1, r + 1):
        need({w for w in nb[i] if w <= r} == {i % r + 1, (i - 2) % r + 1}, f"K1: ring edges at {i}")
        need({c.rot[i][0], c.rot[i][-1]} == {i % r + 1, (i - 2) % r + 1}, f"K1: ring edges at {i}")
    # regions: consecutive neighbours at an inner vertex are adjacent; the triangles seen from all corners agree
    for x in c.K:
        row = c.rot[x]
        for i, y in enumerate(row):
            z = row[(i + 1) % len(row)]
            need(z in nb[y], f"K2: no triangle {x} {y} {z}")
            ry = c.rot[y]
            p = ry.index(x)
            need((y > r or p > 0) and ry[p - 1] == z, f"K2: triangle {x} {y} {z} read from {y}")
    for i in range(1, r + 1):
        for y, z in zip(c.rot[i], c.rot[i][1:]):
            need(z in nb[y], f"K2: no triangle {i} {y} {z}")
        need(len(c.rot[i]) >= 3, f"K2: {i} sees no vertex of K")
    # Euler: V - E + F = 1 for a triangulated disc with ring r
    e = sum(len(x) for x in c.rot.values()) // 2
    need(e == 3 * c.n - 3 - r, "K2: number of edges of a triangulated disc")
    # the regions with all corners in K are exactly the finite regions of K (Euler), so the ring lies in one region of K
    tri = {frozenset((x, y, z)) for x in c.K for y, z in zip(c.rot[x], c.rot[x][1:] + c.rot[x][:1]) if y > r and z > r}
    inner = sum(len([y for y in c.rot[x] if y > r]) for x in c.K) // 2
    need(connected(c.K, nb), "K3: K connected")
    need(len(tri) == inner - len(c.K) + 1, "K3: finite regions of K")
    for x, y, z in combinations(c.K, 3):                # every triangle, also one with vertices inside, which the count does not see
        need(not (y in nb[x] and z in nb[x] and z in nb[y]) or frozenset((x, y, z)) in tri, f"K3: the triangle {x} {y} {z} is no region")
    for x in c.K:
        parts = corners(c, x)
        cut = not connected([v for v in c.K if v != x], nb) if len(c.K) > 1 else False
        need(len(c.rot[x]) >= 5, f"K4: degree of {x}")
        if cut:
            need(len(parts) >= 2 and all(len(p[1]) == 1 for p in parts), f"K4: corners at the cut vertex {x}")
        else:
            need(len(parts) <= 1, f"K4: more than one corner at {x}")
    for i in range(1, r + 1):
        need(any(w > r for w in nb[i]), f"K5: {i} has no neighbour in K")
    return True


def shape(degree, rot):
    """A standard form of a connected plane graph with degrees: two get the same exactly if there is an isomorphism that
    keeps the degrees and the drawing, a reflection allowed. All starts at an edge are tried, in both directions."""
    best = None
    for turn in (1, -1):
        rows = {v: x[::turn] for v, x in rot.items()}
        for s in rows:
            for first in rows[s]:
                number, order, enter, out = {s: 0}, [s], {s: first}, []
                for v in order:                          # grows while it is read
                    i = rows[v].index(enter[v])
                    row = rows[v][i:] + rows[v][:i]
                    for y in row:
                        if y not in number:
                            number[y] = len(number)
                            order.append(y)
                            enter[y] = v
                    out.append((degree[v], tuple(number[y] for y in row)))
                if best is None or out < best:
                    best = out
    need(len(best) == len(rot), "shape: not connected")
    return tuple(best)


def shape_of(c):
    """The standard form of K with its prescribed degrees (they determine the free completion)."""
    return shape({x: len(c.rot[x]) for x in c.K}, {x: [y for y in c.rot[x] if y > c.r] for x in c.K})


# ---------------------------------------------------------------- sides of a path through K
def sides(c, path):
    """The two sides of a K-path as sets of vertices, computed by walking (Lemma 1: from edge to edge at the inner
    vertices, then through K without the path), and compared with the two stretches of the ring."""
    u, w, inner = path[0], path[-1], path[1:-1]
    need(u != w and u <= c.r and w <= c.r, "path: ends on the ring")
    need(inner and all(x > c.r for x in inner), "path: inner vertices in K")
    need(len(set(path)) == len(path) and all(b in c.nb[a] for a, b in zip(path, path[1:])), "path: not a path")
    start = [set(), set()]
    for a, x, b in zip(path, path[1:], path[2:]):
        row = c.rot[x]
        i, j = row.index(a), row.index(b)
        m = len(row)
        start[0] |= {row[(i + s) % m] for s in range(1, (j - i) % m)}
        start[1] |= {row[(j + s) % m] for s in range(1, (i - j) % m)}
    out = []
    for s in start:
        side, todo = set(), [v for v in s if v not in path]
        while todo:
            v = todo.pop()
            if v not in side:
                side.add(v)
                if v > c.r:
                    todo += [z for z in c.nb[v] if z not in path and z not in side]
        out.append(side)
    arc1 = {(u + s - 1) % c.r + 1 for s in range(1, (w - u) % c.r)}
    arc2 = set(range(1, c.r + 1)) - arc1 - {u, w}
    need(not out[0] & out[1], "sides overlap")
    need({frozenset(v for v in s if v <= c.r) for s in out} == {frozenset(arc1), frozenset(arc2)}, "sides: ring")
    need(out[0] | out[1] | set(path) == set(c.rot), "sides: a vertex is missing")
    return out


def common(c, y, z):
    return any(x > c.r for x in c.nb[y] & c.nb[z])


def counts(c, path, admitted):
    """The two counts of Lemma 3: vertices of K, plus at most 2 for admitted ring vertices at inner vertices."""
    out = []
    for side in sides(c, path):
        ring = [y for y in side if y <= c.r and any(x in path[1:-1] for x in c.nb[y]) and admitted(y)]
        two = any(common(c, y, z) for y, z in combinations(ring, 2))
        out.append((len([v for v in side if v > c.r]), 2 if two else min(1, len(ring))))
    return out


def k_paths(c, u, w, most):
    def go(p):
        for x in c.rot[p[-1]]:
            if x == w and len(p) >= 2:
                yield p + [w]
            elif x > c.r and x not in p and len(p) < most:
                yield from go(p + [x])
    yield from (p for p in go([u]))


def c1(c, u, w):
    return common(c, u, w)


def c3_path(c, path):
    u, w, d = path[0], path[-1], len(path) - 1
    if not 3 <= d <= 5:
        return False
    return min(map(sum, counts(c, path, lambda y: common(c, y, u) or common(c, y, w)))) >= (2 if d == 5 else 1)


def c3(c, u, w):
    return next((p for p in k_paths(c, u, w, 5) if c3_path(c, p)), None)


@lru_cache(maxsize=None)
def _differ(key, u, w):
    c = _CONF[key]
    return c1(c, u, w) or c3(c, u, w) is not None


_CONF = {}


def differ(c, u, w):
    """C1 or C3"""
    _CONF[id(c)] = c
    return _differ(id(c), min(u, w), max(u, w))


def c4_path(c, path):
    u, w, d = path[0], path[-1], len(path) - 1
    if not 2 <= d <= 4 or w in c.nb[u]:
        return False
    return min(map(sum, counts(c, path, lambda y: differ(c, y, u) and differ(c, y, w)))) >= (2 if d == 4 else 1)


def c4(c, u, w):
    return next((p for p in k_paths(c, u, w, 4) if c4_path(c, p)), None)


# ==================================================================================================
# 2. words
# ==================================================================================================
SPLITS = ("ab|cd", "ac|bd", "ad|bc")


def standard(w):
    names = {}
    for x in w:
        if x not in names:
            names[x] = "abcd"[len(names)]
    return "".join(names[x] for x in w)


def pair_of(split):
    p, q = split.split("|")
    return {p[0]: p[1], p[1]: p[0], q[0]: q[1], q[1]: q[0]}


def swap(w, split, places):
    other = pair_of(split)
    return "".join(other[x] if i in places else x for i, x in enumerate(w, 1))


def arcs(w, split):
    """The arcs in ring order, each a tuple of ring vertices; the change edge number i follows arc i."""
    r, first = len(w), split.split("|")[0]
    t = [x in first for x in w]
    ch = [i for i in range(1, r + 1) if t[i - 1] != t[i % r]]
    out = []
    for a, end in enumerate(ch):
        start = ch[a - 1] - (r if a == 0 else 0)
        out.append(tuple((x - 1) % r + 1 for x in range(start + 1, end + 1)))
    return out


@lru_cache(None)
def patterns(k):
    """All ways to join the change edges 0..2k-1 two by two without crossing."""
    def go(e):
        if not e:
            return [()]
        return [((e[0], e[j]),) + a + b for j in range(1, len(e), 2) for a in go(e[1:j]) for b in go(e[j + 1:])]
    return tuple(go(tuple(range(2 * k))))


def blocks_of(pattern, k):
    """Arc i has the change edges i-1 and i at its ends.  Two arcs are in one block if no chord separates them."""
    key = {}
    for a in range(2 * k):
        key.setdefault(tuple(e < a <= f for e, f in pattern), []).append(a)
    return tuple(frozenset(x) for x in key.values())


@lru_cache(None)
def all_blocks(k):
    return tuple(blocks_of(m, k) for m in patterns(k))


def cross(p, q):
    """Sets of arcs p, q (disjoint): are there i, i' in p and j, j' in q in the order i, j, i', j'?"""
    return any(any(a < x < b for x in q) and any(x < a or x > b for x in q) for a, b in combinations(sorted(p), 2))


@lru_cache(None)
def divisions(k):
    """All divisions of the arcs 0..2k-1 into classes of one type (parity) that do not cross."""
    out = []

    def go(a, cl):
        if a == 2 * k:
            out.append(tuple(cl))
            return
        for i, p in enumerate(cl):
            if (min(p) - a) % 2 == 0:
                q = p | {a}
                if not any(cross(q, o) for j, o in enumerate(cl) if j != i):
                    go(a + 1, cl[:i] + [q] + cl[i + 1:])
        go(a + 1, cl + [frozenset([a])])
    go(0, [])
    return tuple(out)


def pattern_from(classes, k):
    """Step 2 of Lemma 5: for every class A1, ..., An of arcs of the first type join the change edge at the end of A_i
    with the one at the beginning of A_(i+1)."""
    out = []
    for p in classes:
        if min(p) % 2 == 0:
            s = sorted(p)
            for i, a in enumerate(s):
                b = s[(i + 1) % len(s)]
                out.append(tuple(sorted((a, (b - 1) % (2 * k)))))
    return tuple(sorted(out))


def is_pattern(p, k):
    ends = [e for x in p for e in x]
    return sorted(ends) == list(range(2 * k)) and not any(a < c < b < d for a, b in p for c, d in p)


def is_union(U, classes):
    return all(c <= U or not c & U for c in classes)


# ------------------------------------------------------------------ constant words, extension
class Extends:
    def __init__(self, c):
        self.c, self.memo = c, {}
        # K in an order in which each vertex has many earlier neighbours
        order, done = [], set(range(1, c.r + 1))
        while len(order) < len(c.K):
            v = max((x for x in c.K if x not in done), key=lambda x: len(c.nb[x] & done))
            order.append(v)
            done.add(v)
        self.order = [(v, [x for x in c.nb[v] if x <= c.r or x in order[:i]]) for i, v in enumerate(order)]

    def colouring(self, w):
        col = dict(enumerate(w, 1))

        def go(i):
            if i == len(self.order):
                return True
            v, before = self.order[i]
            used = {col[x] for x in before}
            for x in "abcd":
                if x not in used:
                    col[v] = x
                    if go(i + 1):
                        return True
                    del col[v]
            return False
        return {v: col[v] for v in self.c.K} if go(0) else None

    def __call__(self, w):
        w = standard(w)
        if w not in self.memo:
            self.memo[w] = self.colouring(w) is not None
        return self.memo[w]


def constant_words(r, merge):
    block = {x: b[0] for b in merge for x in b}
    out = []

    def go(w):
        i = len(w) + 1
        if i > r:
            if w[0] != w[-1]:
                out.append("".join(w))
            return
        top = "abcd"[:len(set(w)) + 1]
        for x in ([w[block[i] - 1]] if block.get(i, i) < i else top):
            if not w or w[-1] != x:
                go(w + [x])
    merge = [sorted(b) for b in merge]
    block = {x: b[0] for b in merge for x in b}
    go([])
    return out


@lru_cache(None)
def class_masks(k, by):
    return tuple(tuple(sum(1 << a for a in p) for p in cl) for cl in (all_blocks(k) if by == "patterns" else divisions(k)))


def some_union(masks, good):
    """Is good(U) true for some union U of the classes? The first class is left out: exchanging everything renames."""
    todo = [0]
    for m in masks[1:]:
        for u in list(todo):
            if good(u | m):
                return True
            todo.append(u | m)
    return False


def removable(w, known, by):
    """Is there a split such that for every pattern (or every division into classes) some union of blocks (classes)
    leads to a known word?"""
    for split in SPLITS:
        A = arcs(w, split)
        k = len(A) // 2
        if k < 2:
            continue
        memo = {}

        def good(u):
            if u not in memo:
                memo[u] = known(swap(w, split, {x for a in range(2 * k) if u >> a & 1 for x in A[a]}))
            return memo[u]
        if all(some_union(m, good) for m in class_masks(k, by)):
            return True
    return False


def settle(c, merge, helpers=(), by="patterns", ext=None):
    """Rounds of single Kempe steps on the constant words and the helpers. Returns (constant, not extending, what stays,
    rounds)."""
    ext = ext or Extends(c)
    const = constant_words(c.r, merge)
    stuck = {w for w in const if not ext(w)}
    left, gone, rounds = stuck | {h for h in helpers if not ext(h)}, set(), 0
    while True:
        now = {w for w in left if removable(w, lambda v: ext(v) or standard(v) in gone, by)}
        if not now:
            return len(const), len(stuck), left & set(const), rounds
        gone |= now
        left -= now
        rounds += 1


# ==================================================================================================
# 3. triangulations
# ==================================================================================================
def holes(labels):
    """The closed walk of the labels, cut at repeated labels into circuits (the labels come from a non-crossing
    identification)."""
    out, stack = [], []
    for x in labels:
        if x in stack:
            i = stack.index(x)
            out.append(stack[i:])
            stack = stack[:i]
        stack.append(x)
    out.append(stack)
    return out


class Sphere:
    """A triangulation given by its oriented triangles."""

    def __init__(self, triangles):
        self.t = [tuple(x) for x in triangles]
        self.refresh()

    def refresh(self):
        self.at, self.nb = {}, {}
        for i, (a, b, c) in enumerate(self.t):
            for e in ((a, b), (b, c), (c, a)):
                need(e not in self.at, f"sphere: edge {e} twice in one direction")
                self.at[e] = i
                self.nb.setdefault(e[0], set()).add(e[1])
                self.nb.setdefault(e[1], set()).add(e[0])

    def check(self):
        need(all((b, a) in self.at for a, b in self.at), "sphere: an edge with one triangle")
        need(len(self.nb) - len(self.at) // 2 + len(self.t) == 2, "sphere: Euler")
        for v in self.nb:
            need(len(self.around(v)) == len(self.nb[v]), f"sphere: link of {v}")

    def third(self, a, b):
        return next(x for x in self.t[self.at[a, b]] if x not in (a, b))

    def around(self, v):
        """The neighbours of v in their cyclic order."""
        first = min(self.nb[v], key=str)
        out, x = [first], self.third(v, first)
        while x != first:
            out.append(x)
            x = self.third(v, x)
        return out

    def two_sides(self, circuit):
        """The vertices strictly on the two sides of a circuit: triangles joined across edges not on it."""
        n = len(circuit)
        need(n >= 3 and len(set(circuit)) == n, "not a circuit")
        cut = {frozenset((circuit[i], circuit[(i + 1) % n])) for i in range(n)}
        need(all(tuple(e) in self.at for e in map(tuple, cut)), "not a circuit of the graph")
        seen, out = set(), []
        for s in range(len(self.t)):
            if s in seen:
                continue
            todo, vs = [s], set()
            while todo:
                i = todo.pop()
                if i in seen:
                    continue
                seen.add(i)
                a, b, c = self.t[i]
                vs |= {a, b, c}
                todo += [self.at[y, x] for x, y in ((a, b), (b, c), (c, a)) if frozenset((x, y)) not in cut]
            out.append(vs - set(circuit))
        need(len(out) == 2, "Jordan: not two sides")
        return out

    def short_circuit(self, known=None, nb=None):
        """A circuit with at most 5 edges and enough vertices on both sides, or None (looks at all circuits). With
        `known` and `nb`: only circuits of the graph nb, and only the vertices in `known` are counted."""
        known, nb = known or set(self.nb), nb or self.nb
        order = sorted(known, key=str)
        rank = {v: i for i, v in enumerate(order)}
        for s in order:
            stack = [(s,)]
            while stack:
                p = stack.pop()
                for x in sorted(nb[p[-1]], key=str):        # sorted: the same example in every run
                    if x == s and len(p) >= 3 and rank[p[1]] < rank[p[-1]]:
                        if min(len(z & known) for z in self.two_sides(p)) >= (2 if len(p) == 5 else 1):
                            return p
                    elif rank[x] > rank[s] and x not in p and len(p) < 5:
                        stack.append(p + (x,))
        return None

    def insert(self, i, v):
        a, b, c = self.t[i]
        self.t[i:i + 1] = [(a, b, v), (b, c, v), (c, a, v)]
        self.refresh()

    def flip(self, a, b):
        c, d = self.third(a, b), self.third(b, a)
        if c == d or c in self.nb[d]:
            return False
        i, j = self.at[a, b], self.at[b, a]
        self.t[i], self.t[j] = (a, d, c), (d, b, c)
        self.refresh()
        return True


def inner_triangles(c, label):
    """The triangles of the free completion, in one direction, with ring vertex i called label(i)."""
    out = set()
    for x in c.K:
        for y, z in zip(c.rot[x], c.rot[x][1:] + c.rot[x][:1]):
            t = (x, y, z)
            i = t.index(min(t))
            out.add(t[i:] + t[:i])
    name = lambda v: v if v > c.r else label(v)
    return [tuple(map(name, t)) for t in sorted(out)]


def random_identification(c, rng, allowed=None):
    """Random disjoint blocks of ring vertices that do not cross, whose members have no common neighbour in K."""
    block = {i: i for i in range(1, c.r + 1)}
    pairs = [p for p in combinations(range(1, c.r + 1), 2) if not c.nb[p[0]] & c.nb[p[1]] & set(c.K)]
    rng.shuffle(pairs)
    for u, w in pairs[:rng.randrange(0, 4)]:
        new = {i: (block[u] if b == block[w] else b) for i, b in block.items()}
        groups = {}
        for i, b in new.items():
            groups.setdefault(b, []).append(i)
        fine = all(not (c.nb[x] & c.nb[y] & set(c.K)) for g in groups.values() for x, y in combinations(g, 2))
        fine = fine and not any(any(a < x < b for x in q) and any(x < a or x > b for x in q)
                                for p, q in combinations(groups.values(), 2) for a, b in combinations(p, 2))
        if fine:
            block = new
    return {i: min(j for j in block if block[j] == block[i]) for i in block}


def close_up(c, block, rng, extra=3, flips=12):
    """Glue an outside to K: each hole gets a vertex joined to its whole boundary, then random vertices and flips that
    do not touch K. Returns the sphere and the map from the ring vertices to their images."""
    ell = {i: f"o{block[i]}" for i in block}
    tri = inner_triangles(c, lambda i: ell[i])
    have = {(a, b) for t in tri for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}
    walk = [ell[i] for i in range(1, c.r + 1)]
    new = 0
    for hole in holes(walk):
        if len(hole) == 2:
            continue                                  # two ring edges with the same image
        edges = [(hole[i], hole[(i + 1) % len(hole)]) for i in range(len(hole))]
        turn = [(b, a) if (a, b) in have else (a, b) for a, b in edges]
        if len(hole) == 3 and rng.random() < .5:
            a, b = turn[0]
            tri.append((a, b, next(x for x in hole if x not in (a, b))))
            continue
        new += 1
        tri += [(a, b, f"z{new}") for a, b in turn]
    s = Sphere(tri)
    s.check()
    K = set(c.K)
    for e in range(rng.randrange(extra + 1)):
        out = [i for i, t in enumerate(s.t) if not K & set(t)]
        if out:
            s.insert(rng.choice(out), f"y{e}")
    ring = {frozenset((walk[i], walk[i - 1])) for i in range(c.r)}
    for _ in range(flips):
        es = sorted((e for e in s.at if not K & set(e) and frozenset(e) not in ring), key=str)
        if es:
            s.flip(*rng.choice(es))
    s.check()
    return s, ell


def polygon(hole):
    """The triangulations of a polygon without inner vertices, as lists of triangles, in its direction."""
    if len(hole) < 3:
        return [[]]
    return [[(hole[0], hole[i], hole[-1])] + x + y for i in range(1, len(hole) - 1)
            for x in polygon(hole[:i + 1]) for y in polygon(hole[i:])]


def fillings(hole, centre="n"):
    """All ways to fill a circuit with at most 5 edges such that it is not short: no inner vertex, or one if it has 5
    edges, joined to all of them (a vertex of degree 4 or less always gives a short circuit around it)."""
    n = len(hole)
    return polygon(hole) + ([[(hole[i], hole[(i + 1) % n], centre) for i in range(n)]] if n == 5 else [])


def layered(c, block, layers=2, small=None):
    """Glue an outside to K. A hole of n edges gets `layers` circuits of n vertices, one inside the other, and a last
    vertex; but with small = a number, the holes with at most 5 edges get the choice of fillings with this number (None if
    there is no such choice)."""
    ell = {i: f"o{block[i]}" for i in block}
    tri = inner_triangles(c, lambda i: ell[i])
    have = {(a, b) for t in tri for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))}
    cuts = holes([ell[i] for i in range(1, c.r + 1)])
    if small is not None:
        few = [h if (h[1], h[0]) in have else h[::-1] for h in cuts if len(h) <= 5]
        ways = list(product(*(fillings(h, f"n{j}") for j, h in enumerate(few))))
        if small >= len(ways):
            return None
        tri += [t for way in ways[small] for t in way]
        cuts = [h for h in cuts if len(h) > 5]
    for h, hole in enumerate(cuts):
        n = len(hole)
        cur = hole if (hole[1], hole[0]) in have else hole[::-1]
        need(all((cur[(i + 1) % n], cur[i]) in have for i in range(n)), "layers: direction")
        for l in range(layers):
            nxt = [f"w{h}.{l}.{i}" for i in range(n)]
            for i in range(n):
                j = (i + 1) % n
                tri += [(cur[i], cur[j], nxt[i]), (cur[j], nxt[j], nxt[i])]
            cur = nxt
        tri += [(cur[i], cur[(i + 1) % n], f"m{h}") for i in range(n)]
    s = Sphere(tri)
    s.check()
    return s, ell


def path_in(nb, vertices, a, b, rng):
    """A random simple path from a to b with all vertices in the set given, or None."""
    seen, stack = {a}, [[a]]
    while stack:
        p = stack.pop(rng.randrange(len(stack)))
        if p[-1] == b:
            return p
        for x in sorted(nb[p[-1]], key=str):
            if x in vertices and x not in seen:
                seen.add(x)
                stack.append(p + [x])
    return None


def random_colouring(vertices, nb, rng, tries=60):
    """A 4-colouring found by colouring in random order, vertices with the fewest colours left first."""
    vs = sorted(vertices, key=str)
    for _ in range(tries):
        left = {v: set("abcd") for v in vs}
        col = {}
        while left:
            v = min(left, key=lambda x: (len(left[x]), rng.random()))
            if not left[v]:
                break
            x = rng.choice(sorted(left.pop(v)))
            col[v] = x
            for y in nb[v]:
                if y in left:
                    left[y].discard(x)
        else:
            return col
    return None


# --------------------------------------------------------------- contraction on the sphere, with rotations
class Drawing:
    """A graph drawn on the sphere: darts 2e, 2e+1 of edge e; next dart around each vertex."""

    def __init__(self, sphere):
        self.rot, self.end = {}, {}
        num = {}
        for i, (a, b) in enumerate(sorted({tuple(sorted(e, key=str)) for e in sphere.at}, key=str)):
            num[a, b], num[b, a] = 2 * i, 2 * i + 1
            self.end[2 * i], self.end[2 * i + 1] = a, b
        for v in sphere.nb:
            self.rot[v] = [num[v, x] for x in sphere.around(v)]

    def delete_edge(self, d):
        for x in (d, d ^ 1):
            self.rot[self.end[x]].remove(x)
            del self.end[x]

    def delete_vertex(self, v):
        for d in list(self.rot[v]):
            if d in self.end:
                self.delete_edge(d)
        del self.rot[v]

    def contract(self, d):
        """Contract the edge with dart d at u into its other end v; the edge must not be a loop."""
        u, v = self.end[d], self.end[d ^ 1]
        need(u != v, "contract: loop")
        i, j = self.rot[u].index(d), self.rot[v].index(d ^ 1)
        moved = self.rot[u][i + 1:] + self.rot[u][:i]
        self.rot[v][j:j + 1] = moved
        for x in moved:
            self.end[x] = v
        del self.rot[u], self.end[d], self.end[d ^ 1]
        return v

    def euler(self):
        """V - E + F - 2 (number of components), faces counted for each component by itself; 0 on the sphere."""
        nxt = {}
        for row in self.rot.values():
            for i, d in enumerate(row):
                nxt[d] = row[(i + 1) % len(row)]
        faces, seen = 0, set()
        for d in nxt:
            if d not in seen:
                faces += 1
                while d not in seen:
                    seen.add(d)
                    d = nxt[d ^ 1]
        comp, done = 0, set()
        for v in self.rot:
            if v in done:
                continue
            comp += 1
            todo = [v]
            while todo:
                x = todo.pop()
                if x not in done:
                    done.add(x)
                    todo += [self.end[d ^ 1] for d in self.rot[x]]
        lone = sum(not row for row in self.rot.values())
        # a component without edges has one face
        return len(self.rot) - len(self.end) // 2 + (faces + lone) - 2 * comp

    def loops(self):
        return [d for d in self.end if d % 2 == 0 and self.end[d] == self.end[d ^ 1]]
