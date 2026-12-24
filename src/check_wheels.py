"""Check the proof of L009 (wheels whose rim is made of sixes and pairs of fives), step by step.

Usage:
  python -m src.check_wheels                 every member with ring size at most 14, configurations 8, 19 and 100 as
                                             they stand in the data file, and what is printed between the marks
                                             BEGIN TABLE and END TABLE in the lemma file (not its other text)
  python -m src.check_wheels print           print the tables for configuration 100 (they are pasted into the lemma)
  python -m src.check_wheels closure [RING]  second opinion on the conclusion, with src/reducibility.py: for the members
                                             with ring size at most RING (default 10) no colouring constant on the
                                             merge lies in the largest consistent set

The exit code is 0 only if everything was accepted.

A member of the family is given by its free completion (a Config, numbered as in the data file). `write_proof` writes
down what the lemma says about it: the hub, the rim, the units, the sets B and N, a path for each two vertices of B, and
for an odd rim the place and the colours of the Kempe step. `check_proof` does not trust any of this. It recomputes
every statement from the lists of neighbours alone and raises Rejected, with a reason, at the first one that is false:

  wheel      K is a vertex with all its neighbours, and nothing else; its drawing is the one described in the lemma
  units      the rim is cut into single 6-vertices and pairs of adjacent 5-vertices; if d is odd there is a pair
  merge      B and N are as defined; they alternate; every rim vertex has exactly one neighbour in N
  safety     Lemma C of L004 holds for each two vertices of B, with the path written down (`write_proof` writes the one
             of the lemma; another path of the same kind for which C4 of L004 holds is accepted too)
  extension  each colouring constant on the merge extends by the rule of the lemma (hub a, then the rim from lists of
             two colours), except the alternating one when d is odd
  chains     the two cases of the Kempe step cover every non-crossing pattern
  swap       the swap is one that the step may use
  lists      the lists of colours in the second case are as stated, and the colouring made from them is right

Not checked here, because they are arguments and not computations: Facts 1 to 4 of the lemma, the proof of
Lemma C in L004, and the statements (2.1) and (3.3) of RSST.
"""
from __future__ import annotations

import sys
from itertools import combinations, product
from pathlib import Path

from .free_completion import build
from .rsst_format import Config, parse, validate

ROOT = Path(__file__).resolve().parent.parent
LISTED = {8: "55666", 19: "556666", 100: "5566666"}      # the members among the 633, with their rims


class Rejected(Exception):
    def __init__(self, reason: str, text: str):
        super().__init__(text)
        self.reason = reason


def need(condition: bool, reason: str, text: str) -> None:
    if not condition:
        raise Rejected(reason, text)


# --------------------------------------------------------------------------
# the family
# --------------------------------------------------------------------------

def cuttings(rim) -> list[list[tuple[int, ...]]]:
    """All ways to cut the cyclic list of rim degrees into units. A unit is a tuple of positions 0..d-1."""
    d = len(rim)
    out = []

    def go(i: int, end: int, units: list) -> None:
        if i == end:
            out.append(list(units))
            return
        if rim[i % d] == 6:
            go(i + 1, end, units + [(i % d,)])
        elif rim[i % d] == 5 and i + 1 < end and rim[(i + 1) % d] == 5:
            go(i + 2, end, units + [(i % d, (i + 1) % d)])

    go(0, d, [])                                   # no unit runs over the end of the list
    if d >= 3 and rim[0] == rim[-1] == 5:          # the last and the first position form a pair
        go(1, d - 1, [(d - 1, 0)])
    return out


def rims(max_ring: int) -> list[str]:
    """The rims with d >= 5 that can be cut into units and give ring size at most max_ring, up to rotation and
    reflection. The ring size is the number of sixes plus d."""
    seen, out = set(), []
    for d in range(5, max_ring + 1):
        for w in product("56", repeat=d):
            if d + w.count("6") > max_ring or w in seen:
                continue
            seen |= {x[i:] + x[:i] for x in (w, w[::-1]) for i in range(d)}
            if cuttings([int(x) for x in w]):
                out.append("".join(w))
    return out


def completion(rim) -> Config:
    """The free completion as the lemma describes it: ring 1..r, hub r+1, rim r+2..r+1+d (clockwise)."""
    d = len(rim)
    r = d + sum(1 for g in rim if g == 6)
    ring, shared, middle = 0, [0] * d, [0] * d         # shared[i] lies between rim vertices i and i+1
    for i, g in enumerate(rim):
        if g == 6:
            ring += 1
            middle[i] = ring
        ring += 1
        shared[i] = ring
    hub = r + 1
    v = [r + 2 + i for i in range(d)]
    adj: list[list[int]] = [[] for _ in range(r + d + 2)]
    adj[hub] = v[:]
    for i in range(d):
        adj[v[i]] = [hub, v[i - 1], shared[i - 1]] + ([middle[i]] if middle[i] else []) + [shared[i], v[(i + 1) % d]]
    for x in range(1, r + 1):
        inner = [v[i] for i in reversed(range(d)) if x in (middle[i], shared[i], shared[i - 1])]
        if x == r:                                     # shared by the last and the first rim vertex
            inner = [v[0], v[d - 1]]
        adj[x] = [x % r + 1] + inner + [(x - 2) % r + 1]
    return Config(0, "wheel " + "".join(map(str, rim)), r + d + 1, r, 0, 0, [], adj, [0] * (r + d + 1))


def same_drawing(c: Config, e: Config) -> bool:
    """Are c and e the same drawing, with vertex r+1+i of c at vertex r+1+i of e? (Ring vertices may be numbered from
    another start.)"""
    if (c.n, c.r) != (e.n, e.r):
        return False
    to = {x: x for x in range(c.r + 1, c.n + 1)}

    def turned(row, first):
        k = row.index(first)
        return row[k:] + row[:k]

    for x in range(c.r + 1, c.n + 1):
        inner = next(y for y in c.adj[x] if y > c.r)
        if inner not in e.adj[x] or len(c.adj[x]) != len(e.adj[x]):
            return False
        for y, z in zip(turned(c.adj[x], inner), turned(e.adj[x], inner)):
            if to.setdefault(y, z) != z:
                return False
    if len(set(to.values())) != c.n or len(to) != c.n:
        return False
    return all([to[y] for y in c.adj[x]] == e.adj[to[x]] for x in range(1, c.r + 1))


def from_library(rim) -> Config:
    """The free completion of the same wheel, made by src/free_completion.py."""
    d = len(rim)
    fresh = iter(range(100, 10000))
    rot = {0: list(range(1, d + 1))}
    for i in range(1, d + 1):
        rot[i] = [0, (i - 2) % d + 1] + [next(fresh) for _ in range(rim[i - 1] - 3)] + [i % d + 1]
    c = build(rot, set(range(d + 1)))
    assert c is not None
    return c


# --------------------------------------------------------------------------
# colours
# --------------------------------------------------------------------------

def shown(word: dict[int, str]) -> str:
    return "".join(word[x] for x in sorted(word))


def standard(word: str) -> str:
    """The same colouring with the colours renamed: a, b, c, d in order of first appearance."""
    first = "".join(dict.fromkeys(word))
    return "".join("abcd"[first.index(x)] for x in word)


def lists(c: Config, rim, word: dict[int, str], hub_colour: str) -> dict[int, str]:
    """For each rim vertex the colours that neither the hub nor a ring neighbour has."""
    return {
        v: "".join(x for x in "abcd" if x != hub_colour and all(word[y] != x for y in c.adj[v] if y <= c.r))
        for v in rim
    }


def two_lists(rim, allowed: dict[int, str]) -> dict[int, str] | None:
    """Fact 5 as a procedure: colour the circuit `rim` when each vertex has exactly two allowed colours.
    None if the circuit is odd and all lists are equal."""
    d = len(rim)
    if len({allowed[v] for v in rim}) == 1:
        two = allowed[rim[0]]
        return {v: two[i % 2] for i, v in enumerate(rim)} if d % 2 == 0 else None
    j = next(i for i in range(d) if allowed[rim[i]] != allowed[rim[i - 1]])
    order = [rim[(j + i) % d] for i in range(d)]               # from x = order[0] away from its neighbour y = order[-1]
    col = {order[0]: next(x for x in allowed[order[0]] if x not in allowed[order[-1]])}
    for before, v in zip(order, order[1:]):
        col[v] = next(x for x in allowed[v] if x != col[before])
    return col


def is_colouring(c: Config, col: dict[int, str]) -> bool:
    return set(col) == set(range(1, c.n + 1)) and all(col[x] != col[y] for x in range(1, c.n + 1) for y in c.adj[x])


def extends_at_all(c: Config, word: dict[int, str]) -> bool:
    """By trying everything."""
    col = dict(word)

    def go(v: int) -> bool:
        if v > c.n:
            return True
        for x in "abcd":
            if all(col.get(y) != x for y in c.adj[v]):
                col[v] = x
                if go(v + 1):
                    return True
                del col[v]
        return False

    return go(c.r + 1)


# --------------------------------------------------------------------------
# writing the proof down
# --------------------------------------------------------------------------

def find_hub(c: Config) -> int:
    K = range(c.r + 1, c.n + 1)
    hubs = [h for h in K if set(c.adj[h]) == set(K) - {h}]
    need(len(hubs) == 1, "wheel", "K is not one vertex together with its neighbours")
    return hubs[0]


def second_case(c: Config, rim, B, N, star: int, six: int, five: int) -> dict:
    """The colours of the second case of the Kempe step, as the lemma gives them."""
    i, d = rim.index(six), len(rim)
    walk = [rim[(i + k) % d] for k in range(d)]
    if walk[-1] != five:
        walk = [rim[(i - k) % d] for k in range(d)]
    word = {x: "a" if x in B else "b" for x in range(1, c.r + 1)}
    word[star] = "c"
    colours = {v: "dc"[k % 2] for k, v in enumerate(walk[:-1])}
    colours[five] = "a"
    allowed = {v: "cd" for v in rim}
    allowed[six], allowed[five] = "d", "ad"
    return dict(star=star, six=six, five=five, word=word, hub="b", lists=allowed, colours=colours)


def write_proof(c: Config, cut: int = 0, place: int = 0) -> dict:
    """The proof for one member. `cut` chooses the cutting into units, `place` the place of the Kempe step."""
    hub = find_hub(c)
    rim = list(c.adj[hub])
    d, r = len(rim), c.r
    ways = cuttings([len(c.adj[v]) for v in rim])
    need(len(ways) > cut, "units", "the rim cannot be cut into units")
    units = [tuple(rim[i] for i in u) for u in ways[cut]]
    unit_of = {v: u for u in units for v in u}
    sees = {x: [v for v in rim if x in c.adj[v]] for x in range(1, r + 1)}
    N = [x for x in sees if len(sees[x]) == 1 or unit_of[sees[x][0]] == unit_of[sees[x][1]]]
    B = [x for x in sees if x not in N]
    after = {}                                                 # x in B -> i when x is shared by rim[i] and rim[i+1]
    for i in range(d):
        for x in B:
            if set(sees[x]) == {rim[i], rim[(i + 1) % d]}:
                after[x] = i
    paths = {}
    for u, w in combinations(B, 2):
        g = (after[w] - after[u]) % d
        first, last = (u, w) if g <= d - g else (w, u)
        i, j = after[first], after[last]
        g = min(g, d - g)
        if g <= 2:
            inner = tuple(rim[(i + k) % d] for k in range(1, g + 1))
        else:
            inner = (rim[(i + 1) % d], hub, rim[(j + 1) % d])
        paths[u, w] = (first,) + inner + (last,)
    p = dict(hub=hub, rim=rim, units=units, B=B, N=N, paths=paths, kempe=None)
    if d % 2:
        spots = [
            (x, *sorted(sees[x], key=lambda v: -len(c.adj[v])))
            for x in B
            if {len(c.adj[v]) for v in sees[x]} == {5, 6}
        ]
        need(bool(spots), "units", "d is odd and no pair of fives is next to a six")
        p["places"] = len(spots)
        p["kempe"] = second_case(c, rim, B, N, *spots[place])
    return p


# --------------------------------------------------------------------------
# checking the proof
# --------------------------------------------------------------------------

def check_wheel(c: Config, p: dict) -> None:
    hub, rim, r = p["hub"], p["rim"], c.r
    d = len(rim)
    need(not validate(c), "wheel", "not a free completion")
    need(
        d >= 5 and list(c.adj[hub]) == rim and set(rim) | {hub} == set(range(r + 1, c.n + 1)),
        "wheel",
        "K is not hub and rim",
    )
    for i, v in enumerate(rim):
        inK = {y for y in c.adj[v] if y > r}
        need(inK == {hub, rim[i - 1], rim[(i + 1) % d]}, "wheel", f"wrong neighbours in K at {v}")
        need(len(c.adj[v]) in (5, 6), "wheel", f"rim vertex {v} has degree {len(c.adj[v])}")
    for x in range(1, r + 1):
        need(
            {y for y in c.adj[x] if y <= r} == {x % r + 1, (x - 2) % r + 1},
            "wheel",
            f"an extra edge between ring vertices at {x}",
        )
    need(r >= 6, "wheel", "ring size below 6")
    # the ring in the order s0, [m1], s1, [m2], ... of the lemma
    for i, v in enumerate(rim):
        row = c.adj[v]
        k = row.index(hub)
        row = row[k:] + row[:k]
        on_ring = [y for y in row if y <= r]
        need(
            row[1] > r and row[-1] > r and len(on_ring) == len(row) - 3,
            "wheel",
            f"ring neighbours of {v} not in one stretch",
        )
        need(
            all(y in c.adj[x] for x, y in zip(on_ring, on_ring[1:])),
            "wheel",
            f"ring neighbours of {v} not consecutive",
        )
        ends = [x for x in on_ring if x in (on_ring[0], on_ring[-1])]
        need(
            all(sum(1 for w in rim if x in c.adj[w]) == 2 for x in ends)
            and all(sum(1 for w in rim if x in c.adj[w]) == 1 for x in on_ring if x not in ends),
            "wheel",
            f"shared vertices at {v}",
        )


def check_units(c: Config, p: dict) -> None:
    rim, units = p["rim"], p["units"]
    need(sorted(v for u in units for v in u) == sorted(rim), "units", "the units are not a division of the rim")
    for u in units:
        degrees = [len(c.adj[v]) for v in u]
        need(degrees == [6] or (degrees == [5, 5] and u[1] in c.adj[u[0]]), "units", f"{u} is not a unit")
    need(c.r == 2 * len(units), "units", "the ring size is not twice the number of units")
    need(len(rim) % 2 == 0 or any(len(u) == 2 for u in units), "units", "d is odd and there is no pair")


def check_merge(c: Config, p: dict) -> None:
    rim, B, N, r = p["rim"], p["B"], p["N"], c.r
    unit_of = {v: u for u in p["units"] for v in u}
    need(sorted(B + N) == list(range(1, r + 1)), "merge", "B and N do not divide the ring")
    for x in range(1, r + 1):
        at = [v for v in rim if x in c.adj[v]]
        between = len(at) == 2 and unit_of[at[0]] != unit_of[at[1]]
        need((x in B) == between, "merge", f"ring vertex {x} is on the wrong side of the division")
        need((x in B) != (x % r + 1 in B), "merge", f"B and N do not alternate at {x}")
    for v in rim:
        need(
            sum(1 for x in c.adj[v] if x in N) == 1,
            "merge",
            f"rim vertex {v} does not have exactly one neighbour in N",
        )
    need(all(any(x in c.adj[v] for v in rim) for x in N), "merge", "a vertex of N has no rim neighbour")


def sides(c: Config, path) -> tuple[set[int], set[int]]:
    """The two sides of a path through K: the vertices of K on each side, and the ring vertices next to an inner vertex
    of the path on each side. Read off from the order of the neighbours around the inner vertices."""
    out: tuple[set[int], set[int]] = (set(), set())
    for before, x, then in zip(path, path[1:], path[2:]):
        row = c.adj[x]
        k = row.index(then)
        row = row[k:] + row[:k]
        cut = row.index(before)
        out[0].update(row[1:cut])
        out[1].update(row[cut + 1:])
    for side in out:
        side -= set(path)
        todo = [x for x in side if x > c.r]
        while todo:
            for y in c.adj[todo.pop()]:
                if y > c.r and y not in side and y not in path:
                    side.add(y)
                    todo.append(y)
    need(not out[0] & out[1], "safety", f"the path {path} does not separate")
    return out


def evidence(c: Config, path) -> list[dict]:
    """C4 of L004 for the ends of the path: on each side the vertices of K, and the ring vertices that count (a common
    neighbour in K with each end, by C1). Raises Rejected if a side has too few."""
    u, w, r = path[0], path[-1], c.r
    edges = len(path) - 1
    need(u <= r and w <= r and u != w and w not in c.adj[u], "safety", f"{u} and {w} may not be merged")
    need(
        2 <= edges <= 4
        and len(set(path)) == len(path)
        and all(x > r for x in path[1:-1])
        and all(y in c.adj[x] for x, y in zip(path, path[1:])),
        "safety",
        f"{path} is not a path of 2 to 4 edges through K",
    )

    def differ(y: int, z: int) -> bool:
        return y != z and any(x > r and z in c.adj[x] for x in c.adj[y])

    out = []
    for side in sides(c, path):
        inK = sorted(y for y in side if y > r)
        on_ring = sorted(y for y in side if y <= r and differ(y, u) and differ(y, w))
        more = 0 if not on_ring else 2 if any(differ(y, z) for y, z in combinations(on_ring, 2)) else 1
        need(len(inK) + more >= (1 if edges <= 3 else 2), "safety", f"too few vertices on a side of {path}")
        out.append(dict(K=inK, ring=on_ring))
    return out


def check_safety(c: Config, p: dict) -> None:
    need(len(p["B"]) >= 2, "safety", "nothing is merged")
    for u, w in combinations(p["B"], 2):
        path = p["paths"].get((u, w))
        need(path is not None and {path[0], path[-1]} == {u, w}, "safety", f"no path for {u} and {w}")
        found = evidence(c, path)
        # what the lemma says: the hub alone for 2 or 3 edges, two rim vertices on each side for 4 edges
        if len(path) <= 4:
            hubs = [s for s in found if p["hub"] in s["K"]]
            need(
                len(hubs) == 1 and any(s is not hubs[0] and s["ring"] for s in found),
                "safety",
                f"evidence for {path}",
            )
        else:
            need(path[2] == p["hub"] and all(len([v for v in s["K"] if v in p["rim"]]) >= 2 for s in found), "safety",
                 f"evidence for {path}")


def constant_words(c: Config, p: dict):
    """All colourings constant on the merge, with colour a on B (they alternate, so N may have any of b, c, d)."""
    for colours in product("bcd", repeat=len(p["N"])):
        word = {x: "a" for x in p["B"]}
        word.update(zip(p["N"], colours))
        yield word


def extend_with_a(c: Config, p: dict, word: dict[int, str]) -> dict[int, str] | None:
    """The rule of the lemma: hub a, rim from the lists. None if the lists are equal and the rim is odd."""
    at = lists(c, p["rim"], word, "a")
    for v in p["rim"]:
        n = next(x for x in c.adj[v] if x in p["N"])
        need(
            at[v] == "bcd".replace(word[n], ""),
            "extension",
            f"the list of {v} is not b, c, d without the colour of {n}",
        )
    col = two_lists(p["rim"], at)
    if col is None:
        return None
    col = {**word, p["hub"]: "a", **col}
    need(is_colouring(c, col), "extension", f"the rule gives a wrong colouring for {shown(word)}")
    return col


def check_extensions(c: Config, p: dict) -> int:
    count = 0
    for word in constant_words(c, p):
        need(all(word[x] != word[x % c.r + 1] for x in word), "extension", "not a ring colouring")
        found = extend_with_a(c, p, word) is not None
        one_colour = len({word[x] for x in p["N"]}) == 1
        need(
            found == (len(p["rim"]) % 2 == 0 or not one_colour),
            "extension",
            f"{shown(word)} should {'not ' * found}extend by the rule",
        )
        if not found:
            need(not extends_at_all(c, word), "extension", f"{shown(word)} extends after all")
        count += 1
    return count


def patterns(places: tuple[int, ...]):
    """All divisions of the places (in ring order) into pairs that do not cross."""
    if not places:
        yield []
        return
    for j in range(1, len(places), 2):
        for inside in patterns(places[1:j]):
            for outside in patterns(places[j + 1:]):
                yield [(places[0], places[j])] + inside + outside


def blocks(r: int, pattern) -> list[set[int]]:
    """Ring edge i joins i and i+1. Two ring vertices are in one block if no pair of the pattern separates them."""
    out: dict[tuple, set[int]] = {}
    for x in range(1, r + 1):
        out.setdefault(tuple(e < x <= f for e, f in pattern), set()).add(x)
    return list(out.values())


def check_first_case(c: Config, p: dict, U: set[int]) -> None:
    """The swap at a part U of N (b to d there) gives a colouring that extends."""
    need(bool(U) and U < set(p["N"]), "swap", f"{sorted(U)} is not a non-empty part of N that leaves something out")
    word = {x: "a" if x in p["B"] else "d" if x in U else "b" for x in range(1, c.r + 1)}
    need(extend_with_a(c, p, word) is not None, "extension", f"{shown(word)} does not extend by the rule")


def check_second_case(c: Config, p: dict) -> None:
    """The swap at the single vertex `star` (a to c there) gives a colouring that extends."""
    k, rim, hub = p["kempe"], p["rim"], p["hub"]
    star, six, five = k["star"], k["six"], k["five"]
    need(star in p["B"], "swap", f"{star} is not in B")
    need({v for v in rim if star in c.adj[v]} == {six, five} and len(c.adj[six]) == 6 and len(c.adj[five]) == 5, "swap",
         f"{star} is not shared by the six {six} and the five {five}")
    word = {x: "c" if x == star else "a" if x in p["B"] else "b" for x in range(1, c.r + 1)}
    need(k["word"] == word, "swap", "the colouring after the swap is not as stated")
    need(k["hub"] == "b", "lists", "the hub does not have the colour b")
    need(k["lists"] == lists(c, rim, word, "b"), "lists", "the lists are not as stated")
    need(
        k["lists"] == {v: "d" if v == six else "ad" if v == five else "cd" for v in rim},
        "lists",
        "the lists are not those of the lemma",
    )
    need(
        set(k["colours"]) == set(rim) and all(k["colours"][v] in k["lists"][v] for v in rim),
        "lists",
        "a colour is not in its list",
    )
    need(is_colouring(c, {**word, hub: "b", **k["colours"]}), "lists", "the colouring made from the lists is wrong")


def check_kempe(c: Config, p: dict) -> tuple[int, int]:
    """The Kempe step for odd d. Returns the number of parts U of N and the number of patterns looked at."""
    B, N, r = p["B"], p["N"], c.r
    need(p["kempe"] is not None, "chains", "d is odd and there is no Kempe step")
    parts = 0
    for size in range(1, len(N)):
        for U in combinations(N, size):
            check_first_case(c, p, set(U))
            parts += 1
    check_second_case(c, p)
    # the fact used in the second case: star and any other vertex of B are separated on both sides by vertices of N
    star = p["kempe"]["star"]
    for x in B:
        if x != star:
            low, high = sorted((x, star))
            need(
                any(low < y < high for y in N) and any(y < low or y > high for y in N),
                "chains",
                f"{star} and {x} are not separated by N",
            )
    # the same with patterns: N lies in at least two blocks, or every vertex of B is a block by itself
    seen = 0
    for pattern in patterns(tuple(range(1, r + 1))):
        cut = blocks(r, pattern)
        need(len(cut) == r // 2 + 1 and all(b <= set(B) or b <= set(N) for b in cut), "chains", "blocks")
        first = [b for b in cut if b <= set(N)]
        need(len(first) >= 2 or {star} in cut, "chains", f"the two cases do not cover {pattern}")
        seen += 1
    return parts, seen


def check_proof(c: Config, p: dict) -> dict:
    check_wheel(c, p)
    check_units(c, p)
    check_merge(c, p)
    check_safety(c, p)
    words = check_extensions(c, p)
    parts, seen = (0, 0) if len(p["rim"]) % 2 == 0 else check_kempe(c, p)
    return dict(d=len(p["rim"]), ring=c.r, pairs=len(p["paths"]), words=words, parts=parts, patterns=seen)


# --------------------------------------------------------------------------
# the 633 configurations
# --------------------------------------------------------------------------

def members_inside(cfgs) -> list[tuple[int, int, str]]:
    """(configuration, hub, rim) for each vertex h of a configuration such that h and its neighbours form a member of
    the family, of whatever ring size. This looks at every place where a member could be a part of a configuration."""
    out = []
    for c in cfgs:
        for h in range(c.r + 1, c.n + 1):
            rim = c.adj[h]
            d = len(rim)
            if d < 5 or any(v <= c.r or len(c.adj[v]) not in (5, 6) for v in rim):
                continue
            if any(
                rim[j] in c.adj[rim[i]] and (j - i) % d not in (1, d - 1)
                for i in range(d)
                for j in range(d)
                if i != j
            ):
                continue                                       # an edge between rim vertices that are not neighbours
            degrees = [len(c.adj[v]) for v in rim]
            if cuttings(degrees) and (d % 2 == 0 or 5 in degrees):
                out.append((c.index, h, "".join(map(str, degrees))))
    return out


# --------------------------------------------------------------------------
# the tables for configuration 100 in the lemma file
# --------------------------------------------------------------------------

def tables(c: Config, p: dict) -> str:
    role = {p["hub"]: "hub"}
    for u in p["units"]:
        for v in u:
            role[v] = "six" if len(u) == 1 else "five, pair with " + str(next(x for x in u if x != v))
    lines = [
        "| Vertex of K | Degree | Role | Neighbours, in order around it | Its neighbour in N |",
        "|---|---|---|---|---|",
    ]
    for v in range(c.r + 1, c.n + 1):
        n = next((str(x) for x in c.adj[v] if x in p["N"]), "none (no ring neighbour)")
        lines.append(f"| {v} | {len(c.adj[v])} | {role[v]} | {', '.join(map(str, c.adj[v]))} | {n} |")
    lines += ["", "| Pair | Path | Edges | On one side | On the other side |", "|---|---|---|---|---|"]
    for (u, w), path in sorted(p["paths"].items(), key=lambda t: (len(t[1]), t[0])):
        cells = []
        for side in sorted(evidence(c, path), key=lambda s: p["hub"] not in s["K"]):
            if len(path) <= 4 and p["hub"] in side["K"]:
                cells.append(f"hub {p['hub']}")
            elif len(path) <= 4:
                y = side["ring"][0]
                through = [next(x for x in path[1:-1] if y in c.adj[x] and e in c.adj[x]) for e in (path[0], path[-1])]
                cells.append(
                    f"ring vertex {y} (C1 with {path[0]} through {through[0]}, with {path[-1]} through {through[1]})"
                )
            else:
                cells.append("rim vertices " + ", ".join(str(v) for v in p["rim"] if v in side["K"]))
        lines.append(f"| {u}, {w} | {', '.join(map(str, path))} | {len(path) - 1} | {cells[0]} | {cells[1]} |")
    words = list(constant_words(c, p))
    classes = {standard(shown(w)): w for w in words}
    bad = [w for w, word in sorted(classes.items()) if extend_with_a(c, p, word) is None]
    lines += [
        "",
        f"Colourings constant on the merge, with a on it: {len(words)}. Up to renaming colours: {len(classes)}. "
        f"Not extended by the rule: {len(bad)}, namely {', '.join(bad)}.",
    ]
    k = p["kempe"]
    word = {x: "a" if x in p["B"] else "d" if x == 2 else "b" for x in range(1, c.r + 1)}
    col = extend_with_a(c, p, word)
    lines += ["", f"Ring {', '.join(map(str, range(1, c.r + 1)))}: {shown(word)}. Hub {p['hub']}: a.", ""]
    lines += [
        "| Rim vertex | " + " | ".join(map(str, p["rim"])) + " |",
        "|---" * (len(p["rim"]) + 1) + "|",
        "| Colours still allowed (not a) | "
        + " | ".join(", ".join(lists(c, p["rim"], word, "a")[v]) for v in p["rim"])
        + " |",
        "| Colour chosen | " + " | ".join(col[v] for v in p["rim"]) + " |",
    ]
    lines += [
        "",
        f"Ring {', '.join(map(str, range(1, c.r + 1)))}: {shown(k['word'])}. Hub {p['hub']}: {k['hub']}.",
        "",
        "| Rim vertex | " + " | ".join(map(str, p["rim"])) + " |",
        "|---" * (len(p["rim"]) + 1) + "|",
        "| Colours on its ring neighbours | "
        + " | ".join(", ".join(f"{x}={k['word'][x]}" for x in c.adj[v] if x <= c.r) for v in p["rim"])
        + " |",
        "| Colours still allowed (not b) | " + " | ".join(", ".join(k["lists"][v]) for v in p["rim"]) + " |",
        "| Colour chosen | " + " | ".join(k["colours"][v] for v in p["rim"]) + " |",
    ]
    lines += [""] + size_lines(c, p) + [""] + comparison(c, p)
    return "\n".join(lines)


def size_lines(c: Config, p: dict) -> list[str]:
    """The number of things a reader has to check."""
    edges = [len(path) - 1 for path in p["paths"].values()]
    kinds = ", ".join(f"{edges.count(k)} with {k} edges" for k in sorted(set(edges)))
    seen = {frozenset((x, y)) for x in range(c.r + 1, c.n + 1) for y in c.adj[x]}
    inside = sum(1 for e in seen if min(e) > c.r)
    d = len(p["rim"])
    return [
        f"- {len(edges)} pairs for the safety of the merge: {kinds};",
        f"- {d} rim vertices, each with exactly one neighbour among {', '.join(map(str, sorted(p['N'])))};",
        f"- {d} rim vertices in the last table: the colours left, and the colour chosen "
        f"(there are {len(seen)} edges at",
        f"  vertices of K, {inside} of them inside K).",
        "",
        f"Together {len(edges) + 2 * d} short checks and no list of ring colourings.",
    ]


def comparison(c: Config, p: dict) -> list[str]:
    """The proof of the same configuration in results/merge_chains/, checked again and counted."""
    from .check_merge_chains import check, justification, load
    cert = load(c.index)
    need(sorted(map(sorted, cert["merge"])) == [sorted(p["B"])], "merge", "the certificate has another merge")
    found = check(cert)
    pairs, further = justification(c, cert, found["contracted_colourings"])
    need(further == 0, "merge", "the certificate needs further circuits")
    words = set(found["extensions"])
    constant = {w for w in words if len({w[x - 1] for x in p["B"]}) == 1}
    need(len(words - constant) == 1 and found["steps"] == 1, "merge", "the certificate is not of the form described")
    return [
        f"For comparison: the certificate with the same merge in `results/merge_chains/` has {len(words)} extensions,",
        f"{found['swap_lines']} swaps in one Kempe step and the same {pairs} pairs, "
        f"{len(words) + found['swap_lines'] + pairs} lines.",
        f"Of its extensions {len(constant)} are colourings constant on the merge; "
        f"the other is {min(words - constant)},",
        "the result of a swap.",
        f"The remaining constant colouring, {cert['steps'][0][0]}, is the one its Kempe step treats.",
    ]


def lemma_file() -> Path | None:
    for f in (ROOT / "lemmas" / "L009-wheels.md", ROOT / "notes" / "draft-L009-wheels.md"):
        if f.exists():
            return f
    return None


def printed_tables(text: str) -> str:
    """What stands between the marks in the lemma file, put together."""
    parts = [x.split("<!-- END TABLE -->")[0].strip() for x in text.split("<!-- BEGIN TABLE -->")[1:]]
    return "\n\n".join(parts)


# --------------------------------------------------------------------------

def every_proof(c: Config):
    """The proof for every cutting into units and every place of the Kempe step."""
    degrees = [len(c.adj[v]) for v in c.adj[find_hub(c)]]
    for cut in range(len(cuttings(degrees))):
        place = 0
        while True:
            p = write_proof(c, cut, place)
            yield p
            place += 1
            if place >= p.get("places", 1):
                break


def main(max_ring: int = 14) -> int:
    from .stage3_small_identities import partition_is_safe
    cfgs = parse()
    accepted, excluded, proofs, cut_twice = 0, [], 0, []
    print("rim              d ring  proofs  pairs  colourings  parts of N  patterns")
    for name in rims(max_ring):
        rim = [int(x) for x in name]
        c = completion(rim)
        assert same_drawing(c, from_library(rim)), name
        if len(rim) % 2 and 5 not in rim:
            excluded.append(name)
            continue
        found = []
        for p in every_proof(c):
            found.append(check_proof(c, p))
            assert partition_is_safe(c, [[x - 1 for x in p["B"]]]), name      # the repository's own test of Lemma C
        if len(cuttings(rim)) > 1:
            cut_twice.append(name)
        accepted += 1
        proofs += len(found)
        f = found[0]
        print(
            f"{name:15} {f['d']:2} {f['ring']:4} {len(found):7} {f['pairs']:6} {f['words']:11} {f['parts']:11} "
            f"{f['patterns']:9}"
        )
    print(
        f"members with ring size at most {max_ring}: {accepted}, all accepted "
        f"({proofs} proofs: every cutting, every place of the Kempe step)"
    )
    print(f"rims that can be cut in more than one way: {' '.join(cut_twice)}")
    print(f"rims of sixes only with odd d, which the lemma leaves out: {' '.join(excluded)}")

    inside = members_inside(cfgs)
    print("members in the list of 633, as parts or as the whole (configuration, hub, rim):", inside)
    assert [(i, sorted(w)) for i, _, w in inside] == [(i, sorted(w)) for i, w in LISTED.items()]
    assert all(cfgs[i - 1].adj[h] and cfgs[i - 1].n - cfgs[i - 1].r == len(w) + 1 for i, h, w in inside)
    for i in LISTED:
        c = cfgs[i - 1]
        found = [check_proof(c, p) for p in every_proof(c)]
        print(f"configuration {i} from the data file: accepted, {found[0]}")

    c = cfgs[99]
    f = lemma_file()
    if f is None:
        print("the lemma file was not found")
        return 1
    same = printed_tables(f.read_text(encoding="utf-8")) == tables(c, write_proof(c, 0, place_of_three(c)))
    print(
        f"tables and counts for configuration 100 in {f.name}: "
        f"{'as computed' if same else 'DIFFERENT from what is computed'}"
    )
    return 0 if same else 1


def place_of_three(c: Config) -> int:
    """The lemma makes the Kempe step of configuration 100 at ring vertex 3."""
    return next(k for k in range(write_proof(c)["places"]) if write_proof(c, 0, k)["kempe"]["star"] == 3)


def closure(max_ring: int) -> int:
    from .reducibility import canonical_colorings, extendable_ids, kempe_orbits, maximal_consistent
    bad = 0
    for name in rims(max_ring):
        c = completion([int(x) for x in name])
        left = maximal_consistent(c.r, extendable_ids(c.n, c.r, c.adj), kempe_orbits(c.r))
        words = [w for w, inside in zip(canonical_colorings(c.r), left) if inside]
        left_out = len(name) % 2 == 1 and "5" not in name
        if left_out:                                           # only sixes: B consists of the shared ring vertices
            B = [x for x in range(1, c.r + 1) if len(c.adj[x]) == 4]
        else:
            B = write_proof(c)["B"]
        hit = sum(1 for w in words if len({w[x - 1] for x in B}) == 1)
        bad += 0 if left_out else hit
        print(
            f"{name}{' (left out by the lemma)' * left_out}: ring {c.r}, "
            f"largest consistent set {len(words)}, of these constant on the merge {hit}",
            flush=True,
        )
    print("ok" if not bad else "FAILED")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    if sys.argv[1:2] == ["print"]:
        c100 = parse()[99]
        sys.stdout.reconfigure(encoding="utf-8")
        print(tables(c100, write_proof(c100, 0, place_of_three(c100))))
    elif sys.argv[1:2] == ["closure"]:
        sys.exit(closure(int(sys.argv[2]) if len(sys.argv) > 2 else 10))
    else:
        sys.exit(main())
