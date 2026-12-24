"""Tools for src/check_added_edges.py: discs, walks around a part, readings, patterns, families, words. The draft is L012.

A *disc* is a configuration with its ring, or a shape: positions 1, ..., q on the ring and vertices inside, each with
the cyclic list of its neighbours, all in one direction. A position is an int from 1 to q; a vertex of a shape is a
letter, a vertex of a configuration an int above q. A word is a string; its letter number i is the colour of position i.

Everything is written from the definitions in the drafts L007, L008 and L010 (section 1). Only the exception class and
the test of a path for Lemma C (src/merge_walk.py) are taken from elsewhere. Failures raise Rejected.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import combinations

from .merge_walk import need

COLOURS = "abcd"


# --------------------------------------------------------------------------
# words
# --------------------------------------------------------------------------

def standard(word: str) -> str:
    """The colours renamed so that a, b, c, d appear for the first time in this order."""
    name = dict(zip(dict.fromkeys(word), COLOURS))
    return "".join(name[x] for x in word)


def is_ring_colouring(word: str, q: int) -> bool:
    return len(word) == q and set(word) <= set(COLOURS) and all(word[i] != word[i - 1] for i in range(q))


def other_colour(split: str) -> dict[str, str]:
    """split: 'ac | bd'."""
    p, s = split.split(" | ")
    return {p[0]: p[1], p[1]: p[0], s[0]: s[1], s[1]: s[0]}


def swap(word: str, split: str, places) -> str:
    other = other_colour(split)
    return "".join(other[x] if i in places else x for i, x in enumerate(word, 1))


def allowed_words(r: int, merge, edges) -> list[str]:
    """The ring colourings, in standard form, with one colour on each block and different colours at the ends of every
    added edge."""
    before = [[] for _ in range(r + 1)]             # what an earlier position says about a later one
    for b in merge:
        for x, y in combinations(sorted(b), 2):
            before[y].append((x, True))
    for x, y in [sorted(e) for e in edges] + [[i, i + 1] for i in range(1, r)] + [[1, r]]:
        before[y].append((x, False))
    level = [""]
    for i in range(1, r + 1):
        level = [w + x for w in level for x in COLOURS[:len(set(w)) + 1]
                 if all((w[p - 1] == x) == same for p, same in before[i])]
    return level


# --------------------------------------------------------------------------
# discs
# --------------------------------------------------------------------------

class Disc:
    def __init__(self, q: int, lists: dict):
        self.q, self.lists = q, lists
        self.vertices = list(lists)
        self._turns = None

    def check(self) -> None:
        """The lists fit together: every edge from both sides, every triangle inside, one walk around all vertices, and
        it passes the positions 1, ..., q in this order (or backwards)."""
        L, places = self.lists, set(range(1, self.q + 1))
        for x, row in L.items():
            need(len(set(row)) == len(row) >= 3 and all(y in L or y in places for y in row), "disc", f"list of {x}")
            for i, y in enumerate(row):
                if y in L:
                    need(x in L[y], "disc", f"edge {x} {y} only on one side")
                    z = row[(i + 1) % len(row)]     # x, y, z is a triangle; seen from y the next after z is x
                    after = L[y][L[y].index(x) - 1]
                    need(after == z, "disc", f"triangle {x} {y} {z}")
        walks = walks_around(L, set(L))
        need(len(walks) == 1, "disc", "more than one walk around it")
        ends = [y for y, _ in walks[0]]
        need(self.q >= 3 and sorted(ends) == sorted(places), "disc", f"positions {ends}")
        steps = {(b - a) % self.q for a, b in zip(ends, ends[1:] + ends[:1])}
        need(steps in ({1}, {self.q - 1}), "disc", f"order of the positions {ends}")
        seen, todo = {self.vertices[0]}, [self.vertices[0]]
        while todo:
            for y in L[todo.pop()]:
                if y in L and y not in seen:
                    seen.add(y)
                    todo.append(y)
        need(len(seen) == len(L), "disc", "not connected")

    def fits(self, word: str, inside: dict) -> bool:
        """Is the word with the colours `inside` of all vertices a colouring?"""
        if set(inside) != set(self.lists) or not set(inside.values()) <= set(COLOURS):
            return False
        colour = lambda y: inside[y] if y in self.lists else word[y - 1]
        return is_ring_colouring(word, self.q) and all(
            inside[x] != colour(y) for x, row in self.lists.items() for y in row)

    def colour(self, given: dict) -> dict | None:
        """Colours for all vertices that fit the given ones (positions and vertices), or None. By trying everything."""
        col = dict(given)
        if any(col[x] == col.get(y) for x in self.lists if x in col for y in self.lists[x]):
            return None

        def go() -> bool:
            best = None
            for x in self.lists:
                if x not in col:
                    free = set(COLOURS) - {col.get(y) for y in self.lists[x]}
                    if best is None or len(free) < len(best[1]):
                        best = x, free
            if best is None:
                return True
            for c in sorted(best[1]):
                col[best[0]] = c
                if go():
                    return True
            col.pop(best[0], None)
            return False

        return {x: col[x] for x in self.lists} if go() else None

    def extends(self, word: str) -> bool:
        return self.colour(dict(enumerate(word, 1))) is not None

    def turns(self) -> set[tuple]:
        """The symmetries: tuples t, position i goes to t[i-1]."""
        if self._turns is None:
            self._turns = set(readings(self, self.lists, set(self.lists)))
        return self._turns


def walks_around(lists: dict, part: set) -> list[list]:
    """The walks around a set of vertices, read from the lists alone (L008, sections 1 and 4). After the leaving edge xy
    comes the next entry at x, or, if this is a vertex z of the set, the entry after x in the list of z. Each walk is a
    list of positions (outer end, leaving edges), a leaving edge being (inner end, place in its list)."""
    edges = {(x, i) for x in part for i, y in enumerate(lists[x]) if y not in part}
    out = []
    while edges:
        start = edge = min(edges, key=str)
        walk = []
        while True:
            edges.discard(edge)
            x, i = edge
            y = lists[x][i]
            if walk and walk[-1][0] == y:           # a stay
                walk[-1][1].append(edge)
            else:
                walk.append((y, [edge]))
            i = (i + 1) % len(lists[x])
            while lists[x][i] in part:
                z = lists[x][i]
                i = (lists[z].index(x) + 1) % len(lists[z])
                x = z
            edge = x, i
            if edge == start:
                break
        if len(walk) > 1 and walk[0][0] == walk[-1][0]:
            walk[0][1].extend(walk.pop()[1])
        out.append(walk)
    return out


def readings(shape: Disc, lists: dict, part: set) -> list[tuple]:
    """All ways to read the shape onto the set `part`: one-to-one on vertices and positions, every list carried to the
    list at the image, all in one direction or all reversed. A reading is given by the outer ends at the positions
    1, ..., q of the shape. The set must have one walk around it."""
    walks = walks_around(lists, part)
    need(len(walks) == 1, "part", f"{sorted(part, key=str)}: {len(walks)} walks around it")
    if len(part) != len(shape.lists) or len(walks[0]) != shape.q:
        return []
    number = {edge: ("position", i) for i, (_, es) in enumerate(walks[0]) for edge in es}
    target = {x: [number.get((x, i), ("vertex", y)) for i, y in enumerate(lists[x])] for x in part}
    source = {x: [("vertex", y) if y in shape.lists else ("position", y) for y in row]
              for x, row in shape.lists.items()}
    order = [next(iter(source))]                    # each vertex after a neighbour, so that its image is known
    for x in order:
        order += [y for kind, y in source[x] if kind == "vertex" and y not in order]
    out = []

    def go(k: int, image: dict, step: int) -> None:
        if k == len(order):
            if len(set(image.values())) == len(image):
                out.append(tuple(walks[0][image["position", i][1]][0] for i in range(1, shape.q + 1)))
            return
        x = "vertex", order[k]
        for y in ([image[x]] if x in image else [("vertex", z) for z in part]):
            if y[0] != "vertex" or len(target[y[1]]) != len(source[order[k]]):
                continue
            row = target[y[1]][::step]
            for s in range(len(row)):
                new, good = dict(image), True
                new[x] = y
                for a, b in zip(source[order[k]], row[s:] + row[:s]):
                    if a[0] != b[0] or new.setdefault(a, b) != b:
                        good = False
                        break
                if good:
                    go(k + 1, new, step)

    for step in (1, -1):
        go(0, {}, step)
    return out


# --------------------------------------------------------------------------
# patterns and families
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def pairings(n: int) -> tuple:
    """All ways to pair up 0, ..., n-1 on a circle without crossing."""
    if n == 0:
        return ((),)
    out = []
    for j in range(1, n, 2):
        for left in pairings(j - 1):
            for right in pairings(n - j - 1):
                out.append(((0, j),) + tuple((a + 1, b + 1) for a, b in left)
                           + tuple((a + j + 1, b + j + 1) for a, b in right))
    return tuple(out)


def change_edges(word: str, split: str) -> list[int]:
    """The i for which positions i and i+1 have colours in different pairs."""
    q = len(word)
    return [i for i in range(1, q + 1) if (word[i - 1] in split[:2]) != (word[i % q] in split[:2])]


def border(places, q: int) -> set[int]:
    """The i for which exactly one of the positions i, i+1 is swapped."""
    return {i for i in range(1, q + 1) if (i in places) != (i % q + 1 in places)}


def blocks_of(word: str, split: str, pattern) -> list[frozenset[int]]:
    """Two positions are in one block if no pair of the pattern separates them."""
    change = change_edges(word, split)
    out: dict[tuple, set[int]] = {}
    for x in range(1, len(word) + 1):
        out.setdefault(tuple(change[e] < x <= change[f] for e, f in pattern), set()).add(x)
    return [frozenset(b) for b in out.values()]


@lru_cache(maxsize=None)
def every_pattern(word: str, split: str, swaps: frozenset) -> bool:
    """Has every pattern one of the swaps as a union of its blocks?"""
    for pattern in pairings(len(change_edges(word, split))):
        blocks = blocks_of(word, split, pattern)
        if not any(all(b <= U or not b & U for b in blocks) for U in swaps):
            return False
    return True


def named_families(k: int) -> list[tuple[str, set]]:
    """The windows, fans and tail families for 2k change edges 0, ..., 2k-1 (L010, section 1). A swap is given by the
    change edges at its border."""
    n, out = 2 * k, []
    for s in range(n):
        out.append(("window", {frozenset(((s + j) % n, (s + j + 1) % n)) for j in range(k)}))
        out.append(("fan", {frozenset((s, (s + j) % n)) for j in range(1, n, 2)}))
        # A_1, ..., A_k: the arcs between the change edges s and s+1, s+2 and s+3, ...
        arcs = [{(s + 2 * j) % n, (s + 2 * j + 1) % n} for j in range(k)]
        tails = {frozenset().union(*arcs[j:]) for j in range(1, k)}
        out.append(("tail family", tails | {frozenset(((s - 1) % n, s))}))
    return out


def kinds(word: str, split: str, swaps) -> set[str]:
    """The kinds of family the swaps form. A swap and the swap at the other positions of one type give the same word up
    to renaming; the border of the second consists of the other change edges."""
    number = {e: i for i, e in enumerate(change_edges(word, split))}
    everything = frozenset(number.values())
    name = lambda d: min(tuple(sorted(d)), tuple(sorted(everything - d)))
    family = {name(frozenset(number[e] for e in border(U, len(word)))) for U in swaps}
    return {kind for kind, f in named_families(len(number) // 2) if {name(d) for d in f} == family}
