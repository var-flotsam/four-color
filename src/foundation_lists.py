"""Tools for src/check_foundation_lists.py and src/test_foundation_lists.py, the checks of the draft L021b.

Written from the text of the draft. Of the other modules in src/ only the names REPO, Refused and need are taken, from src/foundation.py, so
that these checks are a second way beside those of L012, L014, L015, L018 and L023. The files of the lists are only read.
1. Configurations as lists of neighbours; (K1) to (K5) and Lemma 3 of L021; the sets J of Lemma 8; the conditions of Lemma 7.
2. Shapes and placings (section 2 of the draft); patterns.
3. Every line of a list, read as an instance of Lemma 10 or 11: Rules E, K, P, R, readings, turned places, case steps, tables of sides.
4. A whole file: results/added_edges, results/case_steps, results/case_steps_11, results/case_steps_12, results/case_tables.
"""
from __future__ import annotations

import re
from functools import lru_cache
from itertools import combinations, permutations, product

from src.foundation import REPO, Refused, need


class Conf:
    """Ring 1..r, vertices of K r+1..n; rot[v] = neighbours in cyclic order (all in one direction)."""

    def __init__(self, number, r, rot):
        self.number, self.r, self.rot, self.n = number, r, rot, len(rot)
        self.K = tuple(range(r + 1, self.n + 1))
        self.nb = {v: frozenset(x) for v, x in rot.items()}
        self._differ = {}


def configurations():
    out, block = {}, []
    for line in (REPO / "data/rsst/unavoidable.conf").read_text(encoding="utf-8").splitlines() + [""]:
        if line.strip():
            block.append(line)
        elif block:
            n, r = map(int, block[1].split()[:2])
            rot = {}
            for row in block[3:3 + n]:
                x = list(map(int, row.split()))
                need(len(x) == 2 + x[1], "data")
                rot[x[0]] = tuple(x[2:])
            out[len(out) + 1] = Conf(len(out) + 1, r, rot)
            block = []
    return out


def connected(s, nb):
    s = set(s)
    if not s:
        return False
    seen, todo = set(), [min(s)]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo += [w for w in nb[v] if w in s and w not in seen]
    return seen == s


# ---------------------------------------------------------------- Lemma 3 of L021
def sides_of(c, path):
    """The two sides of a path through K. A side is what its first edges at the inner vertices reach without the path."""
    u, w, inner = path[0], path[-1], path[1:-1]
    need(u != w and u <= c.r and w <= c.r and inner and all(x > c.r for x in inner), f"path {path}: ends or inner vertices")
    need(len(set(path)) == len(path) and all(b in c.nb[a] for a, b in zip(path, path[1:])), f"path {path}: no path")
    first = [set(), set()]
    for a, x, b in zip(path, path[1:], path[2:]):
        row = c.rot[x]
        i, j, m = row.index(a), row.index(b), len(row)
        first[0] |= {row[(i + s) % m] for s in range(1, (j - i) % m)}
        first[1] |= {row[(j + s) % m] for s in range(1, (i - j) % m)}
    arcs = [{(u + s - 1) % c.r + 1 for s in range(1, (w - u) % c.r)}, {(w + s - 1) % c.r + 1 for s in range(1, (u - w) % c.r)}]
    out = []
    for s in first:
        side, todo = set(), [v for v in s if v not in path]
        while todo:
            v = todo.pop()
            if v not in side:
                side.add(v)
                if v > c.r:
                    todo += [z for z in c.nb[v] if z not in path and z not in side]
        out.append(side)
    need(not out[0] & out[1], "sides overlap")
    ring = [{v for v in s if v <= c.r} for s in out]
    need(ring in (arcs, arcs[::-1]), "sides and ring do not agree")
    return out


def common(c, y, z):
    return any(x > c.r for x in c.nb[y] & c.nb[z])


def admitted(c, kind, u, w, y):
    """The ring vertices that Lemma 3 lets us count."""
    if kind == "C3":
        return common(c, y, u) or common(c, y, w)
    return differ(c, y, u) and differ(c, y, w)


def side_count(c, kind, path, side):
    ring = [y for y in side if y <= c.r and admitted(c, kind, path[0], path[-1], y)]
    k = sum(v > c.r for v in side)
    return k + (2 if any(common(c, y, z) for y, z in combinations(ring, 2)) else min(1, len(ring)))


def bounds(kind, d):
    if kind == "C3":
        need(3 <= d <= 5, f"C3 with {d} edges")
        return 2 if d == 5 else 1
    need(2 <= d <= 4, f"C4 with {d} edges")
    return 2 if d == 4 else 1


def path_ok(c, kind, path):
    try:
        low = bounds(kind, len(path) - 1)
    except Refused:
        return False
    if kind == "C4" and path[-1] in c.nb[path[0]]:
        return False
    return all(side_count(c, kind, path, s) >= low for s in sides_of(c, path))


def paths(c, u, w, most):
    def go(p):
        for x in c.rot[p[-1]]:
            if x == w and len(p) > 1:
                yield p + [w]
            elif x > c.r and x not in p and len(p) < most:
                yield from go(p + [x])
    return go([u])


def differ(c, u, w):
    """C1 or C3."""
    key = (min(u, w), max(u, w))
    if key not in c._differ:
        c._differ[key] = common(c, u, w) or any(path_ok(c, "C3", p) for p in paths(c, u, w, 5))
    return c._differ[key]


def safe_pair(c, u, w):
    return any(path_ok(c, "C4", p) for p in paths(c, u, w, 4))


def check_printed(c, kind, path, counted):
    """A printed row: the vertices named, and only these, already give the count."""
    low = bounds(kind, len(path) - 1)
    need(kind != "C4" or path[-1] not in c.nb[path[0]], "C4 for neighbours on the ring")
    s = sides_of(c, path)
    named = [set(x) for x in counted]
    need(any(named[0] <= s[i] and named[1] <= s[1 - i] for i in (0, 1)), f"{path}: a vertex named is not on its side")
    for x in named:
        for y in x:
            need(y > c.r or admitted(c, kind, path[0], path[-1], y), f"{path}: ring vertex {y} is not admitted")
        need(side_count(c, kind, path, x) >= low, f"{path}: too few on a side")


# ---------------------------------------------------------------- Lemma 8: sets J
def block_of(merge, x):
    return next((b for b in merge if x in b), (x,))


def adjacent(c, J, X, I, Y):
    """An edge of S0 with an end in K between J u X and I u Y; J, I in K, X, Y on the ring."""
    return any(b in c.nb[a] for a in J for b in I) or any(b in c.nb[a] for a in J for b in Y) or \
        any(b in c.nb[a] for a in I for b in X)


def check_sets(c, merge, edges, J):
    """The conditions of Lemma 8. J: block (a tuple of ring vertices, perhaps one only) -> set of vertices of K."""
    merge = [tuple(b) for b in merge]
    flat = [x for b in merge for x in b]
    need(len(set(flat)) == len(flat) and all(len(b) > 1 for b in merge), "blocks")
    need(set(merge) <= set(J), "a block without a set")
    need(all(len(b) == 1 and b[0] not in flat for b in J if b not in merge), "sets for something else")
    for b in merge:
        for u, w in combinations(b, 2):
            need(safe_pair(c, u, w), f"(i) {u}, {w}")
    for a, b in combinations(J, 2):
        for u in a:
            for w in b:
                need(differ(c, u, w), f"(ii) {u}, {w}")
        need(not set(J[a]) & set(J[b]), f"(iii) sets of {a} and {b} meet")
    for b, s in J.items():
        need(s and set(s) <= set(c.K) and connected(s, c.nb), f"(iii) set of {b}")
        need(all(set(s) & c.nb[u] for u in b), f"(iii) a ring vertex of {b} does not see its set")
    for x, y in edges:
        X, Y = block_of(merge, x), block_of(merge, y)
        need(X != Y, f"(iv) {x}-{y} inside a block")
        for u in X:
            for w in Y:
                need(differ(c, u, w), f"(iv) images of {u}, {w}")
        need(adjacent(c, J.get(X, ()), X, J.get(Y, ()), Y), f"(iv) no edge for {x}-{y}")


def find_sets(c, merge, edges):
    """Smallest sets J for Lemma 8, or None. All choices are tried."""
    merge = [tuple(b) for b in merge]
    single = sorted({(x,) for e in edges for x in e if len(block_of(merge, x)) == 1})
    subsets = [frozenset(s) for k in range(1, len(c.K) + 1) for s in combinations(c.K, k) if connected(s, c.nb)]
    best = None
    for k in range(len(single) + 1):
        for active in combinations(single, k):
            if any(not differ(c, x[0], u) for x in active for b in list(merge) + [y for y in active if y != x] for u in b):
                continue
            order = merge + list(active)
            choice = [[s for s in subsets if all(s & c.nb[u] for u in b)] for b in order]

            def go(i, J, used, size):
                nonlocal best
                if best and size >= best[0]:
                    return
                if i == len(order):
                    if all(adjacent(c, J.get(X, ()), X, J.get(Y, ()), Y) for x, y in edges
                           for X, Y in [(block_of(merge, x), block_of(merge, y))]):
                        best = (size, dict(J))
                    return
                for s in choice[i]:
                    if best and size + len(s) >= best[0]:
                        break
                    if not s & used:
                        J[order[i]] = s
                        go(i + 1, J, used | s, size + len(s))
                        del J[order[i]]
            go(0, {}, frozenset(), 0)
    return best and {b: tuple(sorted(s)) for b, s in best[1].items()}


# ---------------------------------------------------------------- (K1) to (K5) of L021, for one free completion
def check_completion(c):
    r, nb = c.r, c.nb
    need(r >= 6, "K1: r")
    for v, row in c.rot.items():
        need(v not in row and len(set(row)) == len(row) and all(v in nb[w] for w in row), f"K1: list of {v}")
    for i in range(1, r + 1):
        need({w for w in nb[i] if w <= r} == {i % r + 1, (i - 2) % r + 1}, f"K1: ring edges at {i}")
        need(any(w > r for w in nb[i]), f"K5: {i}")
    need(connected(c.K, nb), "K3: connected")
    faces, regions = 0, set()
    for x in c.K:
        row = c.rot[x]
        regions |= {frozenset((x, y, z)) for y, z in zip(row, row[1:] + row[:1])}
        need(len(row) >= 5, f"K4: degree of {x}")
        runs = [i for i in range(len(row)) if row[i] <= r and row[i - 1] > r]
        lone = [i for i in runs if row[(i + 1) % len(row)] > r]
        need(len(runs) <= 1 or len(lone) == len(runs), f"K4: runs at {x}")
        faces += sum(y > r and z > r for y, z in zip(row, row[1:] + row[:1]))
    edges = sum(y > r for x in c.K for y in c.rot[x]) // 2
    need(faces % 3 == 0 and len(c.K) - edges + faces // 3 == 1, "K3: finite regions of K")
    for t in combinations(c.K, 3):
        need(any(y not in nb[x] for x, y in combinations(t, 2)) or frozenset(t) in regions, f"K3: the triangle {t} is no region of K")


# ---------------------------------------------------------------- Lemma 7: the conditions, from the printed rows
def cross(p, q):
    (a, b), (x, y) = sorted(p), sorted(q)
    return a < x < b < y or x < a < y < b


def chords(merge, edges):
    return [(frozenset(b), p) for b in merge for p in combinations(b, 2)] + [(frozenset(("e",) + tuple(e)), tuple(e)) for e in edges]


def check_drawable(merge, edges, r):
    flat = [x for b in merge for x in b]
    need(len(set(flat)) == len(flat) and all(len(b) > 1 for b in merge) and all(1 <= x <= r for x in flat), "blocks")
    for (k, p), (m, q) in combinations(chords(merge, edges), 2):
        need(k == m or not cross(p, q), f"(iii) {p} and {q} cross")
    need(all(block_of(merge, x) != block_of(merge, y) for x, y in edges), "(iii) an added edge inside a block")
    need(len(edges) <= r and len({frozenset(e) for e in edges}) == len(edges), "(iii) number of added edges")


ROW = r"\| (\d+), (\d+) (merged|different) \((C1|C3|C4)\) \| (.*?) \| ?(.*?) ?\|$"


def counted(text):
    out, ring = [], False
    for x in re.split(r", | and ", text):
        ring = x.startswith("ring ") or (ring and x.isdigit())
        out.append(int(x.replace("ring ", "")))
    return out


def read_rows(c, lines):
    """Every printed row, checked with the vertices it names. Returns pair -> kind."""
    out = {}
    for line in lines:
        m = re.match(ROW, line)
        need(m, f"format: {line}")
        u, w, kind = int(m[1]), int(m[2]), m[4]
        pair = (min(u, w), max(u, w))
        need((m[3] == "merged") == (kind == "C4") and (pair, m[3]) not in out, f"row: {line}")
        if kind == "C1":
            x = re.fullmatch(r"common neighbour (\d+)", m[5])
            need(x and int(x[1]) > c.r and {u, w} <= c.nb[int(x[1])], f"C1: {line}")
        else:
            path = list(map(int, m[5].split(", ")))
            need({path[0], path[-1]} == {u, w}, f"ends: {line}")
            check_printed(c, kind, path, [counted(x) for x in m[6].split("; ")])
        out[pair, m[3]] = kind
    return out


def check_reducer(c, merge, edges, rows, ends):
    """Lemma 7: (i), (ii), (iii), (iv) from the printed rows. Two neighbours on the ring have different images (Lemma 1 of
    L021). ends: (added edge, block) -> the end that is named."""
    check_drawable(merge, edges, c.r)

    def differ_shown(u, w):
        return w in c.nb[u] or ((min(u, w), max(u, w)), "different") in rows
    asked = set()

    def ask(u, w, why):
        need(u != w and differ_shown(u, w), f"{why} no row for {u}, {w}")
        asked.add((min(u, w), max(u, w)))
    for b in merge:
        for p in combinations(sorted(b), 2):
            need((p, "merged") in rows, f"(i) no row for {p}")
    for a, b in combinations(merge, 2):
        for u in a:
            for w in b:
                ask(u, w, "(ii)")
    tests = 0
    for x, y in edges:
        for u in block_of(merge, x):
            for w in block_of(merge, y):
                ask(u, w, "(iv)")
        if len(block_of(merge, x)) == len(block_of(merge, y)) == 1:
            for b in merge:
                tests += 1
                z = ends.get(((x, y), frozenset(b)))
                need(z in (x, y), f"(iv) no end named for {x}-{y} and {b}")
                for u in b:
                    ask(z, u, "(iv)")
    need(len(ends) == tests, "(iv) a line too many")
    return tests


COLOURS = "abcd"
SPLITS = {"ab | cd": "ab", "ac | bd": "ac", "ad | bc": "ad"}


def standard(w):
    names = {}
    for x in w:
        if x not in names:
            names[x] = COLOURS[len(names)]
    return "".join(names[x] for x in w)


def is_word(w):
    return all(w[i] != w[i - 1] for i in range(len(w)))


# ---------------------------------------------------------------- shapes and placings (section 2)
class Shape:
    """Positions 1..q (int), vertices (str), rows: vertex -> its neighbours in cyclic order, all in one direction."""

    def __init__(self, q, rows):
        self.q, self.rows, self.L = q, {x: tuple(r) for x, r in rows.items()}, tuple(rows)
        self.pos = {i: tuple(x for x in self.L if i in self.rows[x]) for i in range(1, q + 1)}

    def check(self):
        """The conditions of the definition of a shape: a triangulated disc with ring 1..q, no loops, no double edges."""
        q, rows = self.q, self.rows
        need(q >= 3 and rows, "shape: ring")
        for x, row in rows.items():
            need(len(row) >= 3 and len(set(row)) == len(row) and x not in row, f"shape: list of {x}")
            for y in row:
                need((type(y) is int and 1 <= y <= q) or (y in rows and x in rows[y]), f"shape: {x} and {y}")
        need(connected(rows, {x: [y for y in r if type(y) is str] for x, r in rows.items()}), "shape: not connected")
        tri, border = set(), []
        for x, row in rows.items():
            for y, z in zip(row, row[1:] + row[:1]):
                if type(y) is str:                          # the same triangle seen from y: after z comes x
                    need(z in rows[y] and rows[y][(rows[y].index(z) + 1) % len(rows[y])] == x, f"shape: triangle {x} {y} {z}")
                if type(z) is str:
                    need(y in rows[z] and rows[z][(rows[z].index(x) + 1) % len(rows[z])] == y, f"shape: triangle {x} {y} {z}")
                if type(y) is int and type(z) is int:
                    border.append((y, z))
                tri.add(frozenset((x, y, z)))
        up = sorted((i, i % q + 1) for i in range(1, q + 1))
        need(sorted(border) == up or sorted((b, a) for a, b in border) == up, "shape: ring edges")
        inner = sum(type(y) is str for r in rows.values() for y in r) // 2
        leaving = sum(type(y) is int for r in rows.values() for y in r)
        need(len(rows) + q - (inner + leaving + q) + len(tri) == 1, "shape: Euler")
        for i in range(1, q + 1):                          # the triangles at a position follow one another in one stretch
            step = {}
            for x in self.pos[i]:
                k = rows[x].index(i)
                step[x] = rows[x][(k + 1) % len(rows[x])]
            starts = [x for x in step if x not in step.values()]
            need(self.pos[i] and len(starts) == 1, f"shape: position {i}")
            x, n = starts[0], 0
            while x in step:
                x, n = step[x], n + 1
            need(n == len(step) and type(x) is int, f"shape: position {i}")
        return self

    def proper(self, g):
        """Colours of some vertices: neighbours differ."""
        return all(g[x] != g[y] for x in g for y in self.rows[x] if type(y) is str and y in g)

    def fits(self, w, g):
        return self.proper(g) and all(g[x] != w[y - 1] for x in g for y in self.rows[x] if type(y) is int)

    def symmetries(self):
        if not hasattr(self, "_sym"):
            self._sym = {}
            for d in (1, -1):
                for s in range(self.q):
                    t = tuple((s + d * i) % self.q + 1 for i in range(self.q))
                    if placings(self, self, [(x,) for x in t]):
                        self._sym[t] = True
        return self._sym


def placings(small, big, places):
    """All placings mu of `small` in `big` (section 2) with mu(i) in places[i-1].  A placing carries the list of every
    vertex to the list of its image, all in one direction or all reversed; it is one-to-one on the vertices, and no
    position goes to the image of a vertex."""
    out = []
    x0 = small.L[0]
    for direction in (1, -1):
        for y0 in big.L:
            if len(big.rows[y0]) != len(small.rows[x0]):
                continue
            for turn in range(len(big.rows[y0])):
                mu, ok, todo = {x0: y0}, True, [(x0, y0, turn)]
                pos = {}
                done = set()
                while todo and ok:
                    x, y, t = todo.pop()
                    if x in done:
                        continue
                    done.add(x)
                    row, img = small.rows[x], big.rows[y][::direction]
                    if len(row) != len(img):
                        ok = False
                        break
                    img = img[t:] + img[:t]
                    for a, b in zip(row, img):
                        if type(a) is int:
                            if b not in places[a - 1] or pos.setdefault(a, b) != b:
                                ok = False
                        elif type(b) is int or mu.setdefault(a, b) != b:
                            ok = False
                        elif a not in done:
                            back = big.rows[b][::direction]
                            if len(back) != len(small.rows[a]):
                                ok = False
                            else:
                                todo.append((a, b, (back.index(y) - small.rows[a].index(x)) % len(back)))
                        if not ok:
                            break
                if ok and len(mu) == len(small.L) == len(set(mu.values())) and not set(pos.values()) & set(mu.values()):
                    # once more, from the definition alone
                    f = {**mu, **pos}
                    if all(any(tuple(f[a] for a in small.rows[x]) == r[s:] + r[:s] for s in range(len(r)))
                           for x in small.L for r in [big.rows[mu[x]][::direction]]) and f not in out:
                        out.append(f)
    return out


def walk_around(big, part):
    """The ring of a part, with the vertices of the part that see each position: from the leaving edge xy go to the next entry
    at x; if that is z in the part, go on after x at z.  One walk is asked for."""
    leaving = [(x, y) for x in part for y in big.rows[x] if y not in part]
    walk, (x, y) = [], leaving[0]
    while (x, y) not in walk:
        walk.append((x, y))
        z = big.rows[x][(big.rows[x].index(y) + 1) % len(big.rows[x])]
        if z in part:
            k = big.rows[z].index(x)
            z, x = big.rows[z][(k + 1) % len(big.rows[z])], z
            while z in part:
                z, x = big.rows[z][(big.rows[z].index(x) + 1) % len(big.rows[z])], z
        y = z
    need(sorted(map(str, walk)) == sorted(map(str, leaving)), "part: more than one walk around it")
    k = next((i for i in range(len(walk)) if walk[i][1] != walk[i - 1][1]), None)
    need(k is not None, "part: ring")
    groups = []
    for x, y in walk[k:] + walk[:k]:
        if groups and groups[-1][0] == y and x not in groups[-1][1]:
            groups[-1][1].append(x)
        else:
            groups.append((y, [x]))
    return groups


def own_shape(big, part, ring):
    """The shape of a part with its ring in the given order, and its placing in `big`."""
    part = tuple(part)
    groups = walk_around(big, part)
    q = len(groups)
    need(len(ring) == q, f"part: its ring has {q} positions")
    fit = [(s, d) for d in (1, -1) for s in range(q) if [groups[(s + d * i) % q][0] for i in range(q)] == list(ring)]
    need(fit, f"part: its ring is {[g[0] for g in groups]}")
    s, d = fit[0]
    number = {(x, groups[(s + d * i) % q][0]): i + 1 for i in range(q) for x in groups[(s + d * i) % q][1]}
    shape = Shape(q, {x: [y if y in part else number[x, y] for y in big.rows[x]] for x in part}).check()
    mu = {**{x: x for x in part}, **{i + 1: ring[i] for i in range(q)}}
    return shape, mu


# ---------------------------------------------------------------- patterns (L021, section 4)
@lru_cache(None)
def patterns(k):
    def go(e):
        if not e:
            return [()]
        return [((e[0], e[j]),) + a + b for j in range(1, len(e), 2) for a in go(e[1:j]) for b in go(e[j + 1:])]
    return tuple(go(tuple(range(2 * k))))


@lru_cache(None)
def blocks(w, first):
    """For every pattern: the blocks, as sets of positions."""
    q = len(w)
    t = [x in first for x in w]
    ch = [i for i in range(q) if t[i] != t[(i + 1) % q]]
    if not ch:
        return ((frozenset(range(1, q + 1)),),)
    arc = [next((n for n, e in enumerate(ch) if i <= e), 0) for i in range(q)]          # arc n ends at change edge n
    out = []
    for m in patterns(len(ch) // 2):
        d = {}
        for i in range(q):
            d.setdefault(tuple(e < arc[i] <= f for e, f in m), set()).add(i + 1)
        out.append(tuple(frozenset(b) for b in d.values()))
    return tuple(out)


@lru_cache(None)
def swap(w, first, places):
    second = "".join(x for x in COLOURS if x not in first)
    o = dict(zip(first + second, first[::-1] + second[::-1]))
    return "".join(o[x] if i in places else x for i, x in enumerate(w, 1))


# ---------------------------------------------------------------- facts: "this word is bad at this place"
class Lemma:
    def __init__(self, shape, word):
        self.shape, self.word = shape, standard(word)


class Book:
    """The facts known so far, about one shape `top` (a completion S0, or a shape of a library)."""

    def __init__(self, top, library):
        self.top, self.library = top, library                # name -> Lemma, bad at every placing
        self.main = {}                                       # name -> words that are bad for top
        self.places = {}                                     # number -> (shape, placing in top)
        self.local = {}                                      # name -> (place number, word): bad at that place
        self.used = {"E": 0, "K": 0, "P": 0, "R": 0, "reading": 0, "turned": 0, "cell": 0}
        self.cases = 0                              # case steps that stand in a list (L023)
        self.parts = []                                      # (vertices, placing) of every use of Rule P


def as_text(w, v, read):
    """'w (as v)' or 'w (as v, read ...)': the word meant."""
    x = "".join(w[i - 1] for i in read) if read else w
    if v:
        need(standard(v) == standard(x), f"{w} is not {v}")
        need(not read or v == x, f"{w} read {read} is not {v}")
    return standard(x)


def colours_of(shape, letters, order=None):
    order = order or shape.L
    need(len(letters) == len(order), f"colours {letters}")
    return dict(zip(order, letters))


def check_E(book, shape, w, letters):
    book.used["E"] += 1
    need(shape.fits(w, colours_of(shape, letters)), f"{w} does not extend by {letters}")


PART = (r"part (\w+(?: \w+)*), colours (\w+ = [abcd](?:, \w+ = [abcd])*), ring (\w+(?: \w+)*) shows ([abcd]+): ([PQ]\d+)"
        r"(?: turned by (\d+(?: \d+)*))?(?: \(as ([abcd]+)(?:, read (\d+(?: \d+)*))?\))?")


def token(shape, x):
    return int(x) if x.isdigit() and x not in shape.rows else x


def numbers(t):
    return tuple(map(int, t.split())) if t else None


def read_part(book, text, shape, to_top):
    """A line of Rule P in `shape`; the placing of `shape` in book.top is to_top.  Returns the colours, the entries on the
    ring, and the word there."""
    m = re.fullmatch(PART, text)
    need(m, f"format: {text}")
    part, colours, ring, shows, name, turned, renamed, read = m.groups()
    part, ring, read, turned = part.split(), [token(book.top, x) for x in ring.split()], numbers(read), numbers(turned)
    colours = dict(x.split(" = ") for x in colours.split(", "))
    need(set(colours) | set(part) == set(shape.L) and not set(colours) & set(part), f"colours and part: {text}")
    need(shape.proper(colours), f"colours not proper: {text}")
    need(len(shows) == len(ring) and is_word(shows), f"word on the ring: {text}")
    order = read or tuple(range(1, len(ring) + 1))
    need(sorted(order) == list(range(1, len(ring) + 1)), f"reading: {text}")
    word = as_text(shows, renamed, read)
    if read:
        book.used["reading"] += 1
    names = [ring[i - 1] for i in order]                     # what position j of the lemma's shape is called in top
    if name in book.library and name not in book.local:
        need(not turned, f"turned: {text}")
        lemma = book.library[name]
        need(lemma.word == word, f"{name} is about {lemma.word}: {text}")
        small = lemma.shape
        ways = placings(small, shape, [[x for x in list(shape.rows) + list(range(1, shape.q + 1)) if to_top[x] == n] for n in names])
    else:
        need(name in book.local, f"{name} is not known: {text}")
        k, u = book.local[name]
        need(u == word, f"{name} is about {u}: {text}")
        small, mu = book.places[k]
        want = [mu[i] for i in range(1, small.q + 1)]
        verts = {mu[x] for x in small.L}
        if turned:
            book.used["turned"] += 1
            need(turned in book.top.symmetries(), f"no symmetry: {text}")
            sigma = placings(book.top, book.top, [(x,) for x in turned])[0]
            want, verts = [sigma[x] for x in want], {sigma[x] for x in verts}
        need(want == names and verts == set(part), f"{name} is about another place: {text}")
        ways = placings(small, shape, [[x for x in list(shape.rows) + list(range(1, shape.q + 1)) if to_top[x] == n] for n in names])
    ways = [f for f in ways if {f[x] for x in small.L} == set(part)]
    need(ways, f"no placing: {text}")
    book.used["P"] += 1
    book.parts.append((tuple(part), tuple(names)))
    ring_at = [ways[0][list(order).index(i) + 1] for i in range(1, len(ring) + 1)]       # entries of `shape`, in the printed order
    return colours, ring_at, shows


def apply_part(shape, rule, w):
    """The word w (names of the colours as in the rule) on the ring of `shape`: Rule P settles it."""
    colours, ring, shows = rule
    need(is_word(w) and len(w) == shape.q, f"{w} is no word")
    need(shape.fits(w, colours), f"{w} does not fit the colours")
    need(all((colours[x] if type(x) is str else w[x - 1]) == s for x, s in zip(ring, shows)), f"{w} does not show {shows}")


REASON = r"(E [abcd]+|(?:entry|part|step) \d+|[PQ]\d+(?: on \d+(?: \d+)*)?)"


def check_reason(book, where, w, reason, renamed=None, read=None):
    """Word w on the ring of `where` (None: top; a number: that place): it extends, or it is known to be bad there."""
    shape = book.places[where][0] if where else book.top
    need(is_word(w) and len(w) == shape.q, f"{w} is no word")
    if reason.startswith("E "):
        return check_E(book, shape, w, reason[2:])
    if read:
        book.used["reading"] += 1
    if " on " in reason:
        name, read = reason.split(" on ")
        read = numbers(read)
        lemma = book.library[name]
        need(placings(lemma.shape, shape, [(i,) for i in read]), f"{reason}: no placing")
        need(standard("".join(w[i - 1] for i in read)) == lemma.word, f"{reason}: {w}")
        return
    v = as_text(w, renamed, read)
    if reason in book.main:
        need(not where, f"{reason} used in a place")
        need(not read or read in shape.symmetries(), f"{read} is no symmetry")
        return need(v in book.main[reason], f"{w} is not in {reason}")
    if reason in book.local:
        k, u = book.local[reason]
        need(k == where and u == v and not read, f"{reason}: {w}")
        return
    need(reason in book.library, f"{reason} is not known")
    lemma = book.library[reason]
    need(lemma.word == v, f"{reason} is about {lemma.word}, not {v}")
    need(placings(lemma.shape, shape, [(i,) for i in read or range(1, shape.q + 1)]), f"{reason}: no placing")


SWAP = r" {5}(\d+(?: \d+)*) +([abcd]+)  " + REASON + r"(?: \(as ([abcd]+)(?:, read ([\d ]+))?\))?"


def check_list_step(book, w, split, k, lines, where=None):
    """A split and swaps (window, fan, tail family): for every pattern one of them is at a union of blocks."""
    need(split in SPLITS, f"split {split}")
    first = SPLITS[split]
    t = [x in first for x in w]
    need(sum(t[i] != t[i - 1] for i in range(len(w))) == 2 * int(k), f"{w}: k = {k}")
    swaps = []
    for line in lines:
        m = re.fullmatch(SWAP, line)
        need(m, f"format: {line!r}")
        places = frozenset(numbers(m[1]))
        need(swap(w, first, places) == m[2], f"{w}: the swap at {m[1]} does not give {m[2]}")
        check_reason(book, where, m[2], m[3], m[4], numbers(m[5]))
        swaps.append(places)
    for b in blocks(w, first):
        need(any(all(x <= s or not x & s for x in b) for s in swaps), f"{w}: a pattern without a swap")
    book.used["K"] += 1


CASE = r" {5}(always|otherwise|if (\d+) (~|!~|=|!=) (\d+|[abcd])): swap (D\(\d+\)(?: u D\(\d+\))*)"
RESULT = r"([abcd]+)(?: \(as ([abcd]+)(?:, read ([\d ]+))?\))?"


def split_results(text):
    return re.findall(r"[abcd]+(?: \([^)]*\))?", text)


def check_case_step(book, where, words, lines, split="ab | cd"):
    """Lemma 11 (a): every pattern of the split, and the first case that applies to it."""
    need(split in SPLITS, f"split {split}")
    first = SPLITS[split]
    cases = []
    for line in lines:
        if m := re.fullmatch(CASE, line):
            cases.append((m, tuple(map(int, re.findall(r"\d+", m[5]))), {}))
            continue
        need(cases, f"format: {line!r}")
        m = re.fullmatch(r" {8}" + REASON + r": (.*)", line)
        need(m, f"format: {line!r}")
        parts = split_results(m[2])
        need(", ".join(parts) == m[2], f"format: {line!r}")
        for x in parts:
            n = re.fullmatch(RESULT, x)
            check_reason(book, where, n[1], m[1], n[2], numbers(n[3]))
            cases[-1][2][n[1]] = False
    need(cases and cases[-1][0][1] in ("always", "otherwise") and all(c[0][2] for c in cases[:-1]), "the last case")
    for w in words:
        need(is_word(w), f"{w} is no word")
        for b in blocks(w, first):
            def D(p):
                return next(x for x in b if p in x)
            for m, ps, results in cases:
                p, rel, z = m[2] and int(m[2]), m[3], m[4]
                if not p or (rel == "~" and D(p) == D(int(z))) or (rel == "!~" and D(p) != D(int(z))) or \
                        (rel == "=" and w[p - 1] == z) or (rel == "!=" and w[p - 1] != z):
                    new = swap(w, first, frozenset().union(*(D(x) for x in ps)))
                    need(new in results, f"{w}: a pattern leads to {new}, which is not printed")
                    results[new] = True
                    break
    need(all(all(c[2].values()) for c in cases), "a result that does not occur")
    book.used["K"] += 1


def check_R(book, k, u, text):
    """Rule R: all words above u on the ring of a larger place (or of top)."""
    m = re.fullmatch(r"R (?:in place (\d+) )?gives (.*)", text)
    need(m, f"format: {text}")
    big = int(m[1]) if m[1] else None
    shape, up = book.places[big] if big else (book.top, {x: x for x in list(book.top.rows) + list(range(1, book.top.q + 1))})
    small, mu = book.places[k]
    given = set()
    for x in m[2].split(" and "):
        n = re.fullmatch(REASON + " " + RESULT, x)
        need(n, f"format: {x}")
        check_reason(book, big, n[2], n[1], n[3], numbers(n[4]))
        given.add(n[2])
    inside = {mu[x] for x in small.L}
    need(inside < {up[x] for x in shape.L}, "R: the place is not smaller")
    rest = [x for x in shape.L if up[x] not in inside]
    letters = {}
    for i in range(1, small.q + 1):
        for e in list(rest) + list(range(1, shape.q + 1)):
            if up[e] == mu[i]:
                need(letters.setdefault(e, u[i - 1]) == u[i - 1], "R: two letters")
    need({up[e] for e in letters} == {mu[i] for i in range(1, small.q + 1)}, "R: the ring")
    free_v = [x for x in rest if x not in letters]
    free_p = [i for i in range(1, shape.q + 1) if i not in letters]
    above = set()
    for gp in product(COLOURS, repeat=len(free_p)):
        val = {**letters, **dict(zip(free_p, gp))}
        w = "".join(val[i] for i in range(1, shape.q + 1))
        if is_word(w) and any(shape.fits(w, {x: {**letters, **dict(zip(free_v, gv))}[x] for x in rest})
                              for gv in product(COLOURS, repeat=len(free_v))):
            above.add(standard(w))
    need(above == {standard(x) for x in given}, f"R: the words above {u} are {sorted(above)}")
    book.used["R"] += 1


# ---------------------------------------------------------------- libraries
def read_library(text, before=None):
    lemmas, shapes = dict(before or {}), 0
    shape = None
    lines = [x for x in text.splitlines() if x.strip() and not x.startswith("#")]
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if line.startswith("shape "):
            m = re.fullmatch(r"shape (\w+), ring (\d+), (.*)", line)
            need(m, f"format: {line}")
            rows = {}
            for x in m[3].split("; "):
                v, r = x.split(": ")
                rows[v] = [int(y) if y.isdigit() else y for y in r.split()]
            shape = Shape(int(m[2]), rows).check()
            shapes += 1
            continue
        m = re.fullmatch(r"([PQ]\d+)\. ([abcd]+)(?:  (split|part) (.*))?", line)
        need(m and shape and m[1] not in lemmas, f"format: {line!r}")
        name, w = m[1], m[2]
        need(is_word(w) and len(w) == shape.q, f"{name}: {w}")
        body = []
        while i < len(lines) and lines[i].startswith("     "):
            body.append(lines[i])
            i += 1
        book = Book(shape, lemmas)
        if m[3] == "part":
            same = {x: x for x in list(shape.rows) + list(range(1, shape.q + 1))}
            apply_part(shape, read_part(book, "part " + m[4], shape, same), w)
            need(not body, f"{name}: lines")
        elif m[3] == "split":
            n = re.fullmatch(r"(.. \| ..), k = (\d+), (window|fan|tail family)", m[4])
            need(n, f"format: {line}")
            check_list_step(book, w, n[1], n[2], body)
        else:
            check_case_step(book, None, [w], body)
        lemmas[name] = Lemma(shape, w)
    return lemmas, shapes


# ---------------------------------------------------------------- one file
HEADS = ("neighbours", "paths", "condition (b)", "words", "colourings", "sides", "two sides", "left over", "list", "steps",
         "by symmetry", "symmetry", "count")


def sections(text):
    out, now = {"head": []}, "head"
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if line in HEADS:
            need(line not in out, f"twice: {line}")
            now = line
            out[now] = []
        else:
            out[now].append(line)
    return out


def header(sec):
    d = {x.split(" ")[0]: x for x in sec["head"]}
    merge = tuple(tuple(map(int, x.split(", "))) for x in re.findall(r"\{([^}]*)\}", d["merge"]))
    return int(d["configuration"].split()[1]), int(d["ring"].split()[1]), merge, \
        tuple(tuple(map(int, x)) for x in re.findall(r"(\d+)-(\d+)", d["added"]))


def allowed(r, merge, edges):
    """The words that Lemma 7 (or 8) allows, in standard form."""
    first = {x: min(b) for b in merge for x in b}
    out = []

    def go(w):
        i = len(w) + 1
        if i > r:
            if w[0] != w[-1]:
                out.append(w)
            return
        for x in COLOURS[:min(4, len(set(w)) + 1)]:
            if w and w[-1] == x or (i in first and first[i] < i and w[first[i] - 1] != x):
                continue
            if any((a == i and b < i and w[b - 1] == x) or (b == i and a < i and w[a - 1] == x) for a, b in edges):
                continue
            go(w + x)
    go("")
    return out


def completion(c):
    return Shape(c.r, {str(x): [y if y <= c.r else str(y) for y in c.rot[x]] for x in c.K})


def read_words(shape, lines):
    done = set()
    g = None
    for line in lines:
        if m := re.fullmatch(r"([abcd]+)  allows .*", line):
            g = m[1]
        else:
            for w in line.split():
                need(is_word(w) and len(w) == shape.q and shape.fits(w, colours_of(shape, g)), f"words: {w} by {g}")
                done.add(standard(w))
    return done


def read_tables(book, lines):
    """Tables of sides.  Returns the cut, and the sides: (vertices, arc, row -> cells)."""
    cut, sides, two = None, [], False
    for line in lines:
        if m := re.fullmatch(r"(cut|h) (\d+(?: \d+)*)", line):
            cut, two = m[2].split(), m[1] == "h"
        elif m := re.fullmatch(r"side ([\d ]+), arc ([\d ]+)", line):
            sides.append((m[1].split(), numbers(m[2]), {}))
        elif m := re.fullmatch(r"row ([abcd]+)", line):
            row = m[1]
            need(len(row) == len(sides[-1][1]) and row not in sides[-1][2], line)
            sides[-1][2][row] = []
        else:
            m = re.fullmatch(r" {3}(?:h = )?([abcd]+) (with|by) (.*)", line)
            need(m and len(m[1]) == len(cut), f"format: {line!r}")
            sides[-1][2][row].append((m[1], m[2], m[3]))
    S = book.top
    names = [x for s in sides for x in s[0]]
    need(sorted(names + cut) == sorted(S.L), "sides: vertices")
    need(len(cut) == 1 or cut[1] in S.rows[cut[0]], "sides: cut")
    for s in sides:
        need(not any(y in S.rows[x] for x in s[0] for t in sides if t is not s for y in t[0]), "sides: an edge between two")
        need({y for x in s[0] for y in S.rows[x] if type(y) is int} <= set(s[1]), "sides: arc")
    return cut, sides


def renamings(row, letters):
    """All renamings of the four colours that carry the row to the letters."""
    return [p for p in (dict(zip(COLOURS, x)) for x in permutations(COLOURS)) if "".join(p[x] for x in row) == letters]


def settle_by_cells(book, cut, sides, w, cache):
    """The Lemma on sides, for one word: full colours are written down and compared with every edge."""
    S = book.top
    options = []
    for verts, arc, rows in sides:
        letters = "".join(w[i - 1] for i in arc)
        cells = {}
        for row, cs in rows.items():
            if standard(row) != standard(letters):
                continue
            for p in renamings(row, letters):
                for h, kind, text in cs:
                    cells.setdefault("".join(p[x] for x in h), []).append((kind, text, p))
        options.append(cells)
    for h in options[0]:
        if not all(h in o for o in options):
            continue
        for choice in product(*(o[h] for o in options)):
            by = [n for n, x in enumerate(choice) if x[0] == "by"]
            if len(by) > 1:
                continue
            g = dict(zip(cut, h))
            for (verts, _, _), (kind, text, p) in zip(sides, choice):
                if kind == "with":
                    g.update(zip(verts, (p[x] for x in text)))
            if not by:
                if S.fits(w, g) and len(g) == len(S.L):
                    book.used["cell"] += 1
                    return True
                continue
            kind, text, p = choice[by[0]]
            back = {v: k for k, v in p.items()}
            full = {x: back[y] for x, y in g.items()}         # in the letters of the row
            v = "".join(back[x] for x in w)
            key = (text, tuple(sorted(full.items())))
            if key not in cache:
                named = dict(x.split(" = ") for x in re.search(r"colours ([^r]*), ring", text)[1].split(", "))
                need(all(full.get(x, y) == y for x, y in named.items()), f"cell: {text}")
                whole = {**full, **named}
                cache[key] = None
                if S.proper(whole):
                    line = re.sub(r"colours [^r]*, ring", "colours " + ", ".join(f"{a} = {b}" for a, b in sorted(whole.items())) + ", ring", text)
                    cache[key] = read_part(book, line, S, {x: x for x in list(S.rows) + list(range(1, S.q + 1))})
            if cache[key]:
                try:
                    apply_part(S, cache[key], v)
                except Refused:
                    continue
                book.used["cell"] += 1
                return True
    return False


def on_place(book, S, line, body):
    """A line "place k" or "Qn in place k", with the indented lines under it. False for any other line."""
    if m := re.fullmatch(r"place (\d+): ([\d ]+), ring ([\d ]+)", line):
        need(int(m[1]) not in book.places and not body, line)
        book.places[int(m[1])] = own_shape(S, m[2].split(), [token(S, x) for x in m[3].split()])
    elif m := re.fullmatch(r"([PQ]\d+) in place (\d+)\. ([abcd]+)(?:  (.*))?", line):
        k = int(m[2])
        shape, mu = book.places[k]
        need(m[1] not in book.local, line)
        if m[4] and m[4].startswith("R "):
            need(is_word(m[3]) and len(m[3]) == shape.q and not body, line)
            check_R(book, k, m[3], m[4])
        elif m[4] and m[4].startswith("part "):
            need(not body, line)
            apply_part(shape, read_part(book, m[4], shape, mu), m[3])
        elif n := re.fullmatch(r"split (.. \| ..), (?:k = (\d+), (?:window|fan|tail family)|cases)", m[4] or "split ab | cd, cases"):
            if n[2]:
                check_list_step(book, m[3], n[1], n[2], body, k)
            else:
                check_case_step(book, k, [m[3]], body, n[1])
        book.local[m[1]] = (k, standard(m[3]))
    else:
        return False
    return True


def check_file(text, c, library):
    """The whole list.  Returns (book, number of allowed words); every allowed word is shown to be bad for S0."""
    sec = sections(text)
    number, r, merge, edges = header(sec)
    need(c.number == number and c.r == r, "configuration")
    S = completion(c).check()
    printed = {}
    for x in sec["neighbours"]:
        v, row = x.split(": ")
        printed[v] = [int(y) if int(y) <= r else y for y in row.split()]
    P = Shape(r, printed)
    f = placings(P, S, [(i,) for i in range(1, r + 1)])
    need(len(P.L) == len(S.L) and f and all(f[0][x] == x for x in P.L), "the neighbours are not those of the configuration")
    book = Book(S, library)
    same = {x: x for x in list(S.rows) + list(range(1, r + 1))}
    done = read_words(S, sec.get("words", []) + sec.get("colourings", []))
    # list
    rule, entry = None, None
    pending = None

    def finish():
        if pending:
            name, w, split, k, body = pending
            if k:
                check_list_step(book, w, split, k, body)
            else:
                check_case_step(book, None, [w], body, split)
                book.cases += 1
            book.main[name] = {standard(w)}
    listed, spots = [], []                          # the lines on places can stand in the list too (L023, section 11)
    for line in sec.get("list", []):
        if line.startswith("place ") or re.match(r"Q\d+ in place ", line):
            listed.append((line, []))
            spots.append(listed[-1])
        elif spots and listed[-1] is spots[-1] and line.startswith("     "):
            listed[-1][1].append(line)
        else:
            listed.append((line, None))
    for line, body in listed:
        if body is not None:
            finish()
            pending = rule = None
            need(on_place(book, S, line, body), f"format: {line!r}")
        elif line.startswith("part "):
            finish()
            pending = None
            rule = read_part(book, line, S, same)
        elif m := re.fullmatch(r" ?(\d+)\. ([abcd]+)(?:  as ([abcd]+))?(?: \(helper\))?", line):
            finish()
            pending = None
            need(rule, line)
            w = m[3] or m[2]
            need(standard(w) == standard(m[2]), line)
            apply_part(S, rule, w)
            book.main[f"entry {m[1]}"] = {standard(w)}
        elif m := re.fullmatch(r" ?(\d+)\. ([abcd]+)  split (.. \| ..), (?:k = (\d+), (?:window|fan|tail family)|cases)(?: \(helper\))?", line):
            finish()
            need(f"entry {m[1]}" not in book.main, line)
            pending = (f"entry {m[1]}", m[2], m[3], m[4], [])
        else:
            need(pending and line.startswith("     "), f"format: {line!r}")
            pending[4].append(line)
    finish()
    # steps
    lines, i = sec.get("steps", []), 0
    while i < len(lines):
        line = lines[i]
        i += 1
        body = []
        while i < len(lines) and lines[i].startswith("     "):
            body.append(lines[i])
            i += 1
        if on_place(book, S, line, body):
            continue
        if m := re.fullmatch(r"(part \d+)\. (.*)", line):
            need(m[1] not in book.main, line)
            rule = read_part(book, "part " + m[2], S, same)
            words = set()
            for x in " ".join(body).replace(",", " ").split():
                words.add(x)
            for x in ", ".join(b.strip().rstrip(",") for b in body).split(", "):
                n = re.fullmatch(r"([abcd]+)(?: as ([abcd]+))?", x)
                need(n and standard(n[1]) == standard(n[2] or n[1]), f"format: {x!r}")
                apply_part(S, rule, n[2] or n[1])
                book.main.setdefault(m[1], set()).add(standard(n[1]))
        elif m := re.fullmatch(r"(step \d+)\. ([abcd]+(?:, [abcd]+)*)", line):
            need(m[1] not in book.main, line)
            check_case_step(book, None, m[2].split(", "), body)
            book.main[m[1]] = {standard(w) for w in m[2].split(", ")}
        else:
            raise Refused(f"format: {line!r}")
    bad = set().union(*book.main.values()) if book.main else set()
    for line in sec.get("by symmetry", []):
        m = re.fullmatch(r"([abcd]+)(?: is|:) ((?:entry|part|step) \d+) \(as ([abcd]+), read ([\d ]+)\)", line)
        need(m, f"format: {line!r}")
        check_reason(book, None, m[1], m[2], m[3], numbers(m[4]))
        done.add(standard(m[1]))
    turns = [numbers(x) for x in sec.get("symmetry", [])]
    for t in turns:
        need(t in S.symmetries(), f"{t} is no symmetry")
    table = read_tables(book, sec.get("sides") or sec.get("two sides")) if "sides" in sec or "two sides" in sec else None
    words, cache = allowed(r, merge, edges), {}
    for w in words:
        if w in done or w in bad:
            continue
        if any(standard("".join(w[i - 1] for i in t)) in bad for t in turns):
            book.used["reading"] += 1
            continue
        need(table and settle_by_cells(book, *table, w, cache), f"{w} is not settled")
    return book, len(words)


# ---------------------------------------------------------------- the case tables of L014
def check_table(text, c):
    """results/case_tables: "words that extend", "steps" with any split, "extend, read ...", symmetries of S0."""
    sec, now = {"head": []}, "head"
    for line in text.splitlines():
        if line.strip() and not line.startswith("#"):
            if line.startswith("words that extend"):
                now = "extend"
                sec[now] = []
            elif line in ("neighbours", "paths", "condition (b)", "steps", "by symmetry", "count"):
                now = line
                sec[now] = []
            else:
                sec[now].append(line)
    number, r, merge, edges = header(sec)
    need(c.number == number and c.r == r, "configuration")
    S = completion(c).check()
    for x in sec["neighbours"]:
        v, row = x.split(": ")
        a, b = [int(y) if int(y) <= r else y for y in row.split()], list(S.rows[v])
        need(any(a == (b[i:] + b[:i])[::d] for i in range(len(b)) for d in (1, -1)), f"neighbours of {v}")
    book = Book(S, {})
    colourings = [re.match(r"E ([abcd]+)", x)[1] for x in sec["extend"]]
    turns = [t for t in S.symmetries()]
    extends = {standard(p) for g in colourings for p in _words_of(S, g)}
    cases = []

    def finish():
        if not cases:
            return
        n, words, first, rows = cases.pop()
        for w in words:
            for b in blocks(w, first):
                def D(p):
                    return next(x for x in b if p in x)
                for cond, ps, results in rows:
                    m = re.fullmatch(r"(\d+) (~|≁|=|≠) (\d+|[abcd])", cond)
                    if m:
                        p, z = int(m[1]), m[3]
                        yes = D(p) == D(int(z)) if m[2] in "~≁" else w[p - 1] == z
                        if yes != (m[2] in "~="):
                            continue
                    else:
                        need(cond in ("always", "otherwise"), f"format: {cond}")
                    new = swap(w, first, frozenset().union(*(D(x) for x in ps)))
                    need(any(S.fits(new, colours_of(S, x[2:])) if x[0] == "E" else
                             any(standard("".join(new[i - 1] for i in t)) in book.main[x] for t in turns) for x in results),
                         f"step {n}: {w} leads to {new}, not in {results}")
                    break
                else:
                    raise Refused(f"step {n}: no case applies")
        book.main[f"step {n}"] = {standard(w) for w in words}
        book.used["K"] += len(words)
    for line in sec["steps"]:
        if m := re.fullmatch(r" ?(\d+)\. ([abcd ]+?)  split (.. \| ..)", line):
            finish()
            need(all(is_word(w) and len(w) == r for w in m[2].split()), line)
            cases.append((int(m[1]), m[2].split(), SPLITS[m[3]], []))
        else:
            m = re.fullmatch(r"    (\S.*?) {2,}(D\(\d+\)(?: ∪ D\(\d+\))*) {2,}(.*)", line)
            need(m, f"format: {line!r}")
            res = []
            for x in m[3].split(" or "):
                res += [x] if x.startswith("E ") else [f"step {i}" for i in x[5:].split(", ")]
            for x in res:
                need(x[0] == "E" or x in book.main, f"{x} is not known")
            cases[-1][3].append((m[1], tuple(map(int, re.findall(r"\d+", m[2]))), res))
    finish()
    bad = set().union(*book.main.values())
    words = allowed(r, merge, edges)
    for w in words:
        need(any(standard("".join(w[i - 1] for i in t)) in extends | bad for t in turns), f"{w} is not settled")
    return book, len(words)


def _words_of(S, g):
    g = colours_of(S, g)
    allow = [[x for x in COLOURS if all(g[y] != x for y in S.pos[i])] for i in range(1, S.q + 1)]
    need(S.proper(g), "a colouring that is not proper")

    def go(w):
        if len(w) == S.q:
            if w[0] != w[-1]:
                yield w
            return
        for x in allow[len(w)]:
            if not w or w[-1] != x:
                yield from go(w + x)
    yield from go("")
