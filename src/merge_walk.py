"""Tools for src/check_merge_walk.py: words, splits, patterns, walks, Lemma C of L004, and the members of the families.

Ring positions are 1, ..., r. Ring edge i joins the positions i and i+1 (edge r joins r and 1). A word is a string, its
letter number i is the colour of position i. The words used here (arc, pattern, walk, forced, ...) are explained in
section 1 of the draft L010.

Every failed test raises Rejected with a short reason. Nothing here uses `assert`, so python -O would not hide a
failure; the check refuses to run with it all the same.
"""

from __future__ import annotations

from functools import lru_cache
from itertools import combinations, product

from .free_completion import build
from .rsst_format import Config, validate

SPLITS = ("ab|cd", "ac|bd", "ad|bc")


class Rejected(Exception):
    def __init__(self, reason: str, text: str = ""):
        super().__init__(f"{reason}: {text}" if text else reason)
        self.reason = reason


def need(condition, reason: str, text="") -> None:
    if not condition:
        raise Rejected(reason, str(text))


# --------------------------------------------------------------------------
# words, splits, swaps
# --------------------------------------------------------------------------

def standard(word: str) -> str:
    """The same colouring with the colours renamed: a, b, c, d in the order of first appearance."""
    first = "".join(dict.fromkeys(word))
    return "".join("abcd"[first.index(x)] for x in word)


def partner(split: str) -> dict[str, str]:
    """The other colour of the same pair."""
    return {x: y for pair in split.split("|") for x, y in (pair, pair[::-1])}


def swapped(word: str, split: str, places) -> str:
    """The word after the two colours of each pair are exchanged at the given positions."""
    other = partner(split)
    return "".join(other[x] if i in places else x for i, x in enumerate(word, 1))


def change_edges(word: str, split: str) -> list[int]:
    pair, r = split[:2], len(word)
    return [i for i in range(1, r + 1) if (word[i - 1] in pair) != (word[i % r] in pair)]


def exchange(x: str, pair: str) -> str:
    """x after the two colours of `pair` are exchanged."""
    return pair[1 - pair.index(x)] if x in pair else x


def rename_cd(word: str) -> str:
    return "".join(exchange(x, "cd") for x in word)


# --------------------------------------------------------------------------
# patterns and divisions into classes
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def patterns(k: int) -> tuple:
    """All ways to pair up 2k change edges, numbered 0..2k-1 round the ring, without crossing."""
    def go(points):
        if not points:
            yield ()
            return
        for j in range(1, len(points), 2):
            for inside in go(points[1:j]):
                for outside in go(points[j + 1:]):
                    yield ((points[0], points[j]),) + inside + outside
    return tuple(go(tuple(range(2 * k))))


@lru_cache(maxsize=None)
def pattern_classes(k: int) -> tuple:
    """For each pattern its blocks as sets of arcs. Arc i lies between the change edges i-1 and i (mod 2k)."""
    out = []
    for m in patterns(k):
        found: dict[tuple, list[int]] = {}
        for arc in range(2 * k):
            found.setdefault(tuple(e < arc <= f for e, f in m), []).append(arc)
        out.append(tuple(sorted(map(tuple, found.values()))))
    return tuple(out)


@lru_cache(maxsize=None)
def divisions(k: int) -> tuple:
    """All divisions of the 2k arcs into classes such that arcs of one class have the same type and classes do not
    cross. The blocks of each pattern are such a division, but there are more."""
    n = 2 * k
    out = []

    def crosses(p, q) -> bool:
        return any(len({a < x < b for x in q}) == 2 for a, b in combinations(p, 2))

    def go(arc: int, classes: list) -> None:
        if arc == n:
            out.append(tuple(sorted(map(tuple, classes))))
            return
        for j, cl in enumerate(classes):
            if (cl[0] - arc) % 2 == 0:
                new = cl + [arc]
                if not any(crosses(new, q) for i, q in enumerate(classes) if i != j):
                    go(arc + 1, classes[:j] + [new] + classes[j + 1:])
        go(arc + 1, classes + [[arc]])

    go(0, [])
    return tuple(out)


def arcs(word: str, split: str) -> list[frozenset[int]]:
    """The arcs, arc i between the change edges number i-1 and i."""
    ch, r = change_edges(word, split), len(word)
    out = []
    for i, end in enumerate(ch):
        start = ch[i - 1] if i else ch[-1] - r
        out.append(frozenset((x - 1) % r + 1 for x in range(start + 1, end + 1)))
    return out


def ways(word: str, split: str, by=pattern_classes) -> list[list[frozenset[int]]]:
    """For every pattern (by=pattern_classes) or every division (by=divisions) its blocks, as sets of positions."""
    pieces = arcs(word, split)
    if not pieces:
        return [[frozenset(range(1, len(word) + 1))]]
    return [[frozenset().union(*(pieces[a] for a in cl)) for cl in way] for way in by(len(pieces) // 2)]


def is_union(places, blocks) -> bool:
    return all(b <= places or not b & places for b in blocks)


def block_of(blocks, position: int) -> frozenset[int]:
    return next(b for b in blocks if position in b)


# --------------------------------------------------------------------------
# colourings
# --------------------------------------------------------------------------

def is_colouring(c: Config, word: str, inside: dict[int, str]) -> bool:
    """Is the word on the ring together with `inside` (vertex of K -> colour) a 4-colouring of the free completion?"""
    col = {i: x for i, x in enumerate(word, 1)}
    if len(word) != c.r or set(inside) != set(range(c.r + 1, c.n + 1)):
        return False
    col.update(inside)
    return set(col.values()) <= set("abcd") and all(col[x] != col[y] for x in range(1, c.n + 1) for y in c.adj[x])


class Extension:
    """Does a word extend to K? By trying everything."""

    def __init__(self, c: Config):
        self.K = range(c.r + 1, c.n + 1)
        self.ring = {v: [y for y in c.adj[v] if y <= c.r] for v in self.K}
        self.inner = {v: [y for y in c.adj[v] if y > c.r] for v in self.K}
        self.known: dict[str, bool] = {}

    def colour(self, word: str) -> dict[int, str] | None:
        free = {v: set("abcd") - {word[y - 1] for y in self.ring[v]} for v in self.K}
        col: dict[int, str] = {}

        def left(v):
            return free[v] - {col.get(y) for y in self.inner[v]}

        def go() -> bool:
            todo = [v for v in self.K if v not in col]
            if not todo:
                return True
            v = min(todo, key=lambda x: len(left(x)))
            for q in sorted(left(v)):
                col[v] = q
                if go():
                    return True
                del col[v]
            return False

        return dict(col) if go() else None

    def __call__(self, word: str) -> bool:
        key = standard(word)
        if key not in self.known:
            self.known[key] = self.colour(key) is not None
        return self.known[key]


def constant_words(r: int, merge) -> list[str]:
    """All ring colourings, in standard form, that have one colour on each block of the merge."""
    first = {x: min(b) for b in merge for x in b}
    out = []

    def go(word: str) -> None:
        i = len(word) + 1
        if i > r:
            if word[-1] != word[0]:
                out.append(word)
            return
        if first.get(i, i) < i:
            choice = word[first[i] - 1]
        else:
            choice = "abcd"[:min(4, len(set(word)) + 1)]
        for x in choice:
            if not word or x != word[-1]:
                go(word + x)

    go("")
    return out


# --------------------------------------------------------------------------
# walks
# --------------------------------------------------------------------------

def third(x: str, y: str) -> str:
    """The colour among b, c, d that is neither x nor y."""
    return next(z for z in "bcd" if z not in (x, y))


def reach(start, labels) -> list[set[str]]:
    """The sets of colours possible at the times 0, ..., m."""
    out = [set(start)]
    for n in labels:
        out.append({q for q in "bcd" if q != n and any(p != q for p in out[-1])})
    return out


def forced(start: str, labels) -> str | None:
    """The forced walk as a string, or None if some step is free."""
    walk = start
    for n in labels:
        if walk[-1] == n:
            return None
        walk += third(n, walk[-1])
    return walk


def forced_to(start: str, labels, end: str) -> bool:
    walk = forced(start, labels)
    return walk is not None and walk[-1] == end


def walk_to(start: str, labels, avoid: str | None) -> str | None:
    """A walk along the labels whose end is not `avoid`, or None if there is none."""
    def go(walk: str) -> str | None:
        if len(walk) == len(labels) + 1:
            return walk if walk[-1] != avoid else None
        for q in "bcd":
            if q != labels[len(walk) - 1] and q != walk[-1]:
                found = go(walk + q)
                if found:
                    return found
        return None

    return go(start)


# --------------------------------------------------------------------------
# Lemma C of L004, on a path that is named
# --------------------------------------------------------------------------

def joined(c: Config, x: int, y: int) -> bool:
    return y in c.adj[x]


def common_neighbour(c: Config, y: int, z: int) -> bool:
    """C1: y and z have a common neighbour in K."""
    return y != z and any(x > c.r and z in c.adj[x] for x in c.adj[y])


def sides_of(c: Config, path) -> list[set[int]]:
    """The vertices of the free completion on the two sides of a path between two ring vertices; first the side of the
    ring vertices that follow path[0]."""
    r, u, w = c.r, path[0], path[-1]
    first, x = set(), u % r + 1
    while x != w:
        first.add(x)
        x = x % r + 1
    second = set(range(1, r + 1)) - first - {u, w}
    left = set(range(1, c.n + 1)) - set(path)
    sides = []
    for ends in (first, second):
        side, todo = set(ends), list(ends)
        while todo:
            for z in c.adj[todo.pop()]:
                if z in left and z not in side:
                    side.add(z)
                    todo.append(z)
        sides.append(side)
    need(
        not sides[0] & sides[1] and sides[0] | sides[1] == left,
        "path",
        f"{path} does not cut the disc into two sides",
    )
    return sides


def path_shows(c: Config, path, kind: str, named=None, different=()) -> bool:
    """Does the path satisfy the hypothesis of C3 or C4 of L004? With `named` (two sets of vertices, one for each side)
    only these vertices are counted, and each has to lie on its side. `different`: pairs of ring vertices shown before
    to have different images by C3; they are used for C4 only."""
    u, w, r = path[0], path[-1], c.r
    edges = len(path) - 1
    need(u <= r and w <= r and u != w and all(x > r for x in path[1:-1]) and len(set(path)) == len(path)
         and all(joined(c, x, y) for x, y in zip(path, path[1:])), "path", f"{path} is not a path through K")
    want = ({3: 1, 4: 1, 5: 2} if kind == "C3" else {2: 1, 3: 1, 4: 2}).get(edges)
    need(want is not None, "path", f"{path} has {edges} edges, not allowed for {kind}")
    need(kind == "C3" or not joined(c, u, w), "path", f"{u} and {w} are neighbours")

    def differ(y: int, z: int) -> bool:
        return common_neighbour(c, y, z) or (kind == "C4" and {y, z} in different)

    sides = sides_of(c, path)
    if named is not None:
        if not (set(named[0]) <= sides[0] and set(named[1]) <= sides[1]):
            sides.reverse()
        need(
            set(named[0]) <= sides[0] and set(named[1]) <= sides[1],
            "path",
            f"named vertices of {path} on a wrong side",
        )
        sides = [set(x) for x in named]
    for side in sides:
        admitted = []
        for y in side:
            if y <= r and any(joined(c, x, y) for x in path[1:-1]):
                shown = [differ(y, z) for z in (u, w)]
                if any(shown) if kind == "C3" else all(shown):
                    admitted.append(y)
        need(
            named is None or len(admitted) == sum(y <= r for y in side),
            "path",
            f"a ring vertex of {path} does not count",
        )
        more = 2 if any(common_neighbour(c, *p) for p in combinations(admitted, 2)) else min(1, len(admitted))
        if sum(v > r for v in side) + more < want:
            return False
    return True


# --------------------------------------------------------------------------
# free completions with names, and the members of the four families
# --------------------------------------------------------------------------

def named_completion(rows: dict[str, list[str]], ring: list[str]) -> tuple[Config, dict[str, int]]:
    """rows: for each vertex of K its neighbours in cyclic order, all in one direction, ring vertices by their names
    too. ring: the names of the ring vertices in the order of the text. Returns the free completion made by
    src/free_completion.py, with ring position i for ring[i-1], and the number of each name."""
    inner = list(rows)
    number = {v: i for i, v in enumerate(inner)}
    for turn in (1, -1):
        fresh = iter(range(1000, 100000))
        rot = {number[v]: [number[x] if x in number else next(fresh) for x in row[::turn]] for v, row in rows.items()}
        c = build(rot, set(rot))
        if c is None:
            continue
        at = {v: c.r + 1 + i for v, i in number.items()}
        for v, row in rows.items():
            for x, y in zip(row[::turn], c.adj[at[v]]):
                need(at.setdefault(x, y) == y, "member", f"{x} is two vertices")
        break
    else:
        raise Rejected("member", "not a free completion")
    need(len(ring) == c.r and set(ring) | set(inner) == set(at) and len(set(at.values())) == c.n, "member", "names")
    # number the ring as in the text
    order = [at[x] for x in ring]
    step = (order[1] - order[0]) % c.r
    need(step in (1, c.r - 1) and all((y - x) % c.r == step for x, y in zip(order, order[1:])), "member", "ring order")
    new = {y: i for i, y in enumerate(order, 1)}
    new.update({y: y for y in range(c.r + 1, c.n + 1)})
    adj: list[list[int]] = [[] for _ in range(c.n + 1)]
    for x in range(1, c.n + 1):
        row = [new[y] for y in c.adj[x]]
        adj[new[x]] = row if step == 1 else row[::-1]
    out = Config(0, "", c.n, c.r, 0, 0, [], adj, [0] * c.n)
    need(not validate(out), "member", "renumbering")
    return out, {x: new[y] for x, y in at.items()}


def unit_sequences(total: int, largest: int) -> list[tuple[int, ...]]:
    """All sequences of units (1 a six, 2 a pair of fives) with `total` rim vertices and at most `largest` units."""
    return [u for k in range(1, min(total, largest) + 1) for u in product((1, 2), repeat=k) if sum(u) == total]


def along_units(units, first: str, last: str):
    """The rim vertices x1, x2, ... cut into units, from the shared ring vertex `first` to the shared ring vertex
    `last`. Returns the ring names after `first`; for each x_j its ring neighbours in order; the label of each j; and
    the vertices of B, by the j for which they are shared by x_j and x_(j+1)."""
    ring, sees, label, shared, now, j = [], {}, {}, {0: first}, first, 1
    for i, unit in enumerate(units):
        n, after = f"n{j}", last if i == len(units) - 1 else f"b{j + unit - 1}"
        ring += [n, after]
        if unit == 1:
            sees[j], label[j] = [now, n, after], n
        else:
            sees[j], sees[j + 1], label[j], label[j + 1] = [now, n], [n, after], n, n
        j += unit
        shared[j - 1] = now = after
    return ring, sees, label, shared
