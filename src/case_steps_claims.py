"""For src/check_case_steps.py: largest consistent sets, the claims in words of section 6 of the draft L015, and the
statement on configuration 36 in section 8; besides, which lemmas stand in L012 as well, and which symmetries respect the reducer. Failures raise Rejected.
"""
from __future__ import annotations

import re
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

from .added_edges import Disc, readings, standard
from .check_merge_walk import consistent
from .merge_walk import need
from .rsst_format import Config
from .stage3_small_identities import merge_is_safe, surely_distinct

TRIANGLES = (11, 29, 30, 31, 45, 46, 326)           # configurations with three fives, all adjacent, as one side
CHAIN = 325                                         # both sides are chains of three fives

# the two sides of section 6, with the positions 1, 2, ... of the arc and the vertex h as the last position
TRIANGLE = Disc(6, {"A": [6, 1, 2, "B", "C"], "B": ["A", 2, 3, 4, "C"], "C": [6, "A", "B", 4, 5]})
CHAIN_OF_FIVES = Disc(7, {"A": [7, 1, 2, 3, "B"], "B": [7, "A", 3, 4, "C"], "C": [7, "B", 4, 5, 6]})


# --------------------------------------------------------------------------
# largest consistent sets
# --------------------------------------------------------------------------

def as_config(disc: Disc) -> Config:
    """The disc with its ring as a configuration: the vertices get the numbers q+1, q+2, ..."""
    q, number = disc.q, {x: disc.q + i for i, x in enumerate(disc.vertices, 1)}
    adj: list[list[int]] = [[] for _ in range(q + len(number) + 1)]
    for x, row in disc.lists.items():
        adj[number[x]] = [number.get(y, y) for y in row]
    for y in range(1, q + 1):
        adj[y] = [y % q + 1, (y - 2) % q + 1] + [v for v in number.values() if y in adj[v]]
    return Config(0, "", q + len(number), q, 0, 0, [], adj, [0] * (q + len(number)))


@lru_cache(maxsize=None)
def _largest(n: int, r: int, adj: tuple) -> frozenset:
    return frozenset(consistent(Config(0, "", n, r, 0, 0, [], [list(x) for x in adj], [0] * n)))


def largest_set(c: Config) -> frozenset:
    """The largest set of words without extensions in which every split of every word has a pattern with all swaps in the
    set, in standard form."""
    return _largest(c.n, c.r, tuple(tuple(x) for x in c.adj))


def check_largest_sets(cfgs, lemmas, found) -> dict[int, int]:
    """No word that a proof settles is in the largest set of its ring, and no word that a reducer allows. This does not use
    the steps at all. Returns the sizes, for all configurations of ring size 10."""
    for x in lemmas.values():
        need(x.word not in largest_set(as_config(x.disc)), "largest set", f"{x.name} {x.word}")
    for (i, second), n in found.items():
        both = largest_set(cfgs[i - 1]) & (n["settled"] | set(n["allowed"]))
        need(not both, "largest set", f"{i}: {sorted(both)}")
    return {i: len(largest_set(c)) for i, c in enumerate(cfgs, 1) if c.r == 10}


# --------------------------------------------------------------------------
# section 6
# --------------------------------------------------------------------------

def sides_like(c: Config, side: Disc) -> list[tuple]:
    """All (h, arc) such that K without h has two pieces and one of them, with h, looks like `side`."""
    lists = {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)}
    out = []
    for h in lists:
        rest, pieces = set(lists) - {h}, []
        while rest:
            piece, todo = set(), [min(rest)]
            while todo:
                x = todo.pop()
                if x not in piece:
                    piece.add(x)
                    todo += [y for y in lists[x] if y in rest]
            pieces.append(piece)
            rest -= piece
        if len(pieces) == 2:
            for piece in pieces:
                out += [(h, ring[:-1]) for ring in readings(side, lists, piece) if ring[-1] == h
                        and set(ring[:-1]) >= {y for y in lists[h] if y <= c.r and y in ring}]
    return out


def refuted_by(side: Disc, word: str, lemma, first: str, colour: str) -> bool:
    """Rule P: the vertex `first` gets the colour, the other two are the part, with the lemma on two adjacent fives."""
    given = {**dict(enumerate(word, 1)), first: colour}
    if any(given.get(y) == colour for y in side.lists[first]):
        return False
    part = set(side.lists) - {first}
    return any(standard("".join(given[y] for y in ring)) == lemma.word for ring in readings(lemma.disc, side.lists, part))


def check_triangle(lemma) -> int:
    """(i) and (ii) for all colours of the arc with p1 = p5 = a and p3 another colour."""
    n = 0
    for arc in map("".join, product("abcd", repeat=5)):
        if arc[0] != "a" or arc[4] != "a" or arc[2] == "a" or any(x == y for x, y in zip(arc, arc[1:])):
            continue
        n += 1
        goes = {h for h in "bcd" if TRIANGLE.colour(dict(enumerate(arc + h, 1)))}
        x, y = arc[1], arc[2]
        if arc[3] != x:
            need(goes == set("bcd"), "triangle", arc)
        else:
            z = next(s for s in "bcd" if s not in (x, y))
            need(x in goes and refuted_by(TRIANGLE, arc + z, lemma, "C", y), "triangle", arc)
    return n


def check_chain(lemma) -> tuple[int, set[str]]:
    """The table of one chain and the combination of two. Returns the number of cases and the words not settled."""
    n, one = 0, {}
    for x, p, q in product("bcd", "abcd", "abcd"):
        if p == q or x in (p, q):
            continue
        arc = "a" + x + p + q + x + "a"
        goes = {h for h in "bcd" if CHAIN_OF_FIVES.colour(dict(enumerate(arc + h, 1)))}
        falls = {h for h in "bcd" if any(refuted_by(CHAIN_OF_FIVES, arc + h, lemma, v, s) for v in "AC" for s in "abcd")}
        if "a" in (p, q):
            y = q if p == "a" else p
            need(y in goes and x in falls, "chain", arc)
            need(goes | falls == {x, y}, "chain", f"{arc}: the third colour")
        else:
            need(x in goes and set("bcd") - {x} <= falls, "chain", arc)
        one[x, p, q] = goes, falls
        n += 1
    bad = set()
    for (k, (g, f)), (k2, (g2, f2)) in product(one.items(), repeat=2):
        n += 1
        if not (g & (g2 | f2) or g2 & (g | f)):
            y, y2 = (set(z[1:]) - {"a"} for z in (k, k2))
            need("a" in k and "a" in k2 and k[0] == k2[0] and y != y2, "chain", f"{k} {k2}")
            bad.add(standard("a" + k[0] + k[1] + k[2] + k[0] + "a" + k2[0] + k2[1] + k2[2] + k2[0]))
        else:
            need(not ("a" in k and "a" in k2 and k[0] == k2[0] and set(k) != set(k2)), "chain", f"{k} {k2}")
    return n, bad


def triangle_words(c: Config, words) -> tuple[int, int, int]:
    """How many of the words have p1 = p5 != p3 on the arc of the triangle, p1 = p5 = p3, and p1 != p5."""
    arcs = {min(arc, arc[::-1]) for _, arc in sides_like(c, TRIANGLE)}
    need(len(arcs) == 1, "triangle", f"arcs {arcs}")
    p1, _, p3, _, p5 = arcs.pop()
    out = Counter(2 if w[p1 - 1] != w[p5 - 1] else int(w[p1 - 1] == w[p3 - 1]) for w in words)
    return out[0], out[1], out[2]


def check_sides(cfgs, lemmas, proofs) -> str:
    TRIANGLE.check()
    CHAIN_OF_FIVES.check()
    ring_10 = [i for i, c in enumerate(cfgs, 1) if c.r == 10]
    have = tuple(i for i in ring_10 if sides_like(cfgs[i - 1], TRIANGLE))
    need(have == TRIANGLES, "triangle", f"the configurations with this side are {have}")
    arcs = {tuple(sorted(arc)) for _, arc in sides_like(cfgs[CHAIN - 1], CHAIN_OF_FIVES)}
    need(arcs == {(1, 2, 3, 4, 5, 6), (1, 6, 7, 8, 9, 10)}, "chain", f"{CHAIN}: {arcs}")
    lemma = lemmas["Q1"]
    n = check_triangle(lemma)
    m, bad = check_chain(lemma)
    left = {w for ln in proofs[CHAIN, True].sections["left over"] for w in ln.split()}
    need(bad == left and len(bad) == 4, "chain", f"not settled are {sorted(bad)}")
    return f"section 6: {n} arcs of the triangle, {m} cases of the chain, the four words of {CHAIN}"


# --------------------------------------------------------------------------
# sections 2 and 4
# --------------------------------------------------------------------------

def same_lemmas(lemmas, others) -> list[tuple[str, str]]:
    """The pairs of a lemma here and one of `others` (name -> disc, word) that say the same: the shapes can be read onto each
    other so that one word goes to the other, up to the names of the colours."""
    out = []
    for x in lemmas.values():
        for name, (disc, word) in others.items():
            if disc.q == x.disc.q and len(disc.lists) == len(x.disc.lists) and any(
                    standard("".join(word[i - 1] for i in t)) == x.word for t in readings(x.disc, disc.lists, set(disc.lists))):
                out.append((x.name, name))
    return out


def respects(p, t: tuple) -> bool:
    """Does the symmetry t (position i goes to t[i-1]) carry the blocks of the merge to blocks, and every added edge to an
    edge between the same two blocks as some added edge?"""
    block = lambda x: next((frozenset(b) for b in p.merge if x in b), frozenset({x}))
    image = lambda b: frozenset(t[x - 1] for x in b)
    ends = {frozenset((block(x), block(y))) for x, y in p.edges}
    return {image(b) for b in p.merge} == set(map(frozenset, p.merge)) \
        and {frozenset((image(block(x)), image(block(y)))) for x, y in p.edges} == ends


def readings_used(p) -> tuple[int, int, int, int]:
    """How many references to a part or step inside the steps, and how many lines "by symmetry", are read by a symmetry; and
    of each how many by one that does not respect the reducer."""
    turn = lambda text: tuple(int(x) for x in re.search(r", read ([\d ]+)\)", text)[1].split())
    inside = [turn(w) for e in p.items for c in e.cases for name, words in c.lines if not name.startswith("E ")
              for w in words if ", read " in w]
    single = [turn(ln) for ln in p.sections.get("by symmetry", [])]
    bad = lambda some: sum(not respects(p, t) for t in some)
    return len(inside), bad(inside), len(single), bad(single)


# --------------------------------------------------------------------------
# the statement on 36
# --------------------------------------------------------------------------

def cross(p, q) -> bool:
    (a, b), (c, d) = sorted(p), sorted(q)
    return a < c < b < d or c < a < d < b


class Tests:
    """Lemma C (C1, C3, C4) for all pairs of ring vertices, every vertex on a side counted."""

    def __init__(self, c: Config):
        self.r = c.r
        pairs = list(combinations(range(1, c.r + 1), 2))
        self.near = {p for p in pairs if (p[0] - p[1]) % c.r in (1, c.r - 1)}
        self.apart = {p for p in pairs if p in self.near or surely_distinct(c, *p)}
        self.together = {p for p in pairs if p not in self.near and merge_is_safe(c, *p)}


def merges(t) -> list[tuple]:
    """All non-crossing merges, the empty one included, with pairs in one block safe and pairs in two blocks different."""
    out = []

    def go(i: int, blocks: tuple) -> None:
        if i > t.r:
            big = tuple(b for b in blocks if len(b) > 1)
            if all((min(x, y), max(x, y)) in t.apart for a, b in combinations(big, 2) for x in a for y in b):
                out.append(big)
            return
        go(i + 1, blocks + ((i,),))
        for j, b in enumerate(blocks):
            if all((x, i) in t.together for x in b) and not any(
                    cross((b[-1], i), p) for d in blocks if d != b for p in combinations(d, 2)):
                go(i + 1, blocks[:j] + (b + (i,),) + blocks[j + 1:])

    go(1, ())
    return out


def edges_allowed(t, merge) -> list[tuple]:
    """The added edges that are drawable with the merge and have (a) and (b) of Lemma 1 of L012."""
    block = {x: b for b in merge for x in b}
    of = lambda x: block.get(x, (x,))
    apart = lambda x, y: (min(x, y), max(x, y)) in t.apart
    hulls = [p for b in merge for p in combinations(b, 2)]
    return [(x, y) for x, y in combinations(range(1, t.r + 1), 2)
            if (x, y) not in t.near and of(x) != of(y) and not any(cross((x, y), p) for p in hulls)
            and all(apart(a, b) for a in of(x) for b in of(y))
            and (len(of(x)) + len(of(y)) > 2 or all(any(all(apart(z, v) for v in b) for z in (x, y)) for b in merge))]


def fewest_left(edges, words) -> tuple[int, int, tuple]:
    """Over all largest sets of edges without a crossing: how many there are, the fewest words that have different colours at
    the ends of all edges of the set, and a set with so few. More edges never allow more words."""
    n = len(edges)
    free = [sum(1 << j for j in range(n) if j != i and not cross(edges[i], edges[j])) for i in range(n)]
    keeps = [sum(1 << k for k, w in enumerate(words) if w[x - 1] != w[y - 1]) for x, y in edges]
    sets, best = 0, (len(words) + 1, ())

    def go(chosen: tuple, left: int, may: int, seen: int) -> None:
        nonlocal sets, best
        if not may:
            if not seen:
                sets += 1
                best = min(best, (left.bit_count(), chosen))
            return
        pivot = max((i for i in range(n) if (may | seen) >> i & 1), key=lambda i: (free[i] & may).bit_count())
        for i in range(n):
            if (may & ~free[pivot]) >> i & 1:
                go(chosen + (i,), left & keeps[i], may & free[i], seen & free[i])
                may &= ~(1 << i)
                seen |= 1 << i

    go((), (1 << len(words)) - 1, (1 << n) - 1, 0)
    return sets, best[0], tuple(edges[i] for i in best[1])


def reach(c: Config, words, t=None) -> dict:
    """For every safe merge the words that are constant on it, and what added edges can exclude of them."""
    t = t or Tests(c)
    found, total, best = Counter(), 0, None
    every = merges(t)
    for merge in every:
        some = sorted(w for w in words if all(w[x - 1] == w[y - 1] for b in merge for x, y in combinations(b, 2)))
        sets, least, edges = fewest_left(edges_allowed(t, merge), some)
        total += sets
        found[least] += 1
        best = min(best or (least, merge, edges), (least, merge, edges))
    return {"words": len(words), "merges": len(every), "sets": total, "fewest": best[0], "merge": best[1],
            "edges": best[2], "work": found[0]}
