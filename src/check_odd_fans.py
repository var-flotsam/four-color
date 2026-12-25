"""Check the draft L016: for odd k no vertex with a path of k fives around it appears in a minimal counterexample.

Usage:
  python -m src.check_odd_fans [kmax]        odd k from 3 to kmax, default 13 (about a minute; 15 takes some minutes)
  python -m src.check_odd_fans print         the tables of the draft that are computed

The exit code is 0 only if all is right. What no program checks stands in the draft, section 9.

The tables of fronts and of families and the claims "`word` → E (v1, v2, v3)" are read from the draft. The cases of the 14
proofs, their colourings written out and the sentences of the lemmas are not read: they are written once more in this file, by
hand, and a false change of them in the draft is accepted. The proofs are followed in the order of the text: for every word of a
family and every pattern of its split the case is found, the swap named there is taken (it has to consist of blocks of one type
without p, and the vertices that the text excludes must not be in it), and the result has to be what the text says. Only the
definitions are used; the graph, "extends", arcs and patterns are written here anew, not taken from src/check_fans.py.
src/test_odd_fans.py does the same in a second way.
"""
from __future__ import annotations

import re
import sys
import time
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "notes" / "draft-L016-odd-fans.md"
KMAX = 13
COLOURS = "abcd"
P, Q, T, X0, X1, X2, X3 = range(7)                  # places in a word p q t x0 x1 ... xk; x_i has the place i + 3
NINE = ("X0", "H1", "H2", "H3", "H4", "G1", "G2", "G3", "G4")
EXTENDING = ("G1", "G3")                            # their words with all labels b extend


class Rejected(Exception):
    pass


def need(ok, reason: str, what: str) -> None:
    if not ok:
        raise Rejected(f"{reason}: {what}")


# --------------------------------------------------------------------------
# the graph
# --------------------------------------------------------------------------

def hub(k: int) -> int:
    return k + 4


def five(k: int, i: int) -> int:
    """v_i; v_0 is t and v_(k+1) is p."""
    return T if i == 0 else P if i == k + 1 else k + 4 + i


@lru_cache(maxsize=None)
def around(k: int) -> dict[int, list[int]]:
    """For h and the fives the neighbours in cyclic order, as in section 1 of the draft."""
    rows = {hub(k): [P, Q, T] + [five(k, i) for i in range(1, k + 1)]}
    for i in range(1, k + 1):
        rows[five(k, i)] = [hub(k), five(k, i - 1), i + 2, i + 3, five(k, i + 1)]
    return rows


@lru_cache(maxsize=None)
def neighbours(k: int) -> dict[int, set[int]]:
    near = {v: set() for v in range(2 * k + 5)}
    for v, row in around(k).items():
        for u in row:
            near[v].add(u)
            near[u].add(v)
    for i in range(k + 4):
        near[i].add((i + 1) % (k + 4))
        near[(i + 1) % (k + 4)].add(i)
    return near


def colouring(w: str, fixed: str = "") -> str | None:
    """A colouring of h, v1, ..., vk that fits the word, by trying; `fixed` prescribes the first of them."""
    k = len(w) - 4
    near, col = neighbours(k), dict(enumerate(w))

    def go(v: int) -> bool:
        if v == 2 * k + 5:
            return True
        n = v - hub(k)
        for c in fixed[n] if n < len(fixed) else COLOURS:
            if all(col.get(u) != c for u in near[v]):
                col[v] = c
                if go(v + 1):
                    return True
                del col[v]
        return False

    return "".join(col[v] for v in range(hub(k), 2 * k + 5)) if go(hub(k)) else None


def step(states: set[str], w: str, i: int, h: str) -> set[str]:
    """The colours that v_i can have if h has the colour h and v_(i-1) one of `states`."""
    return {c for c in COLOURS for s in states if c not in (h, s, w[i + 2], w[i + 3])}


@lru_cache(maxsize=None)
def extends(w: str) -> bool:
    for h in set(COLOURS) - set(w[:3]):
        states = {w[T]}
        for i in range(1, len(w) - 3):
            states = step(states, w, i, h)
        if states - {w[P]}:
            return True
    return False


def standard(w: str) -> str:
    names: dict[str, str] = {}
    return "".join(names.setdefault(c, COLOURS[len(names)]) if c not in names else names[c] for c in w)


# --------------------------------------------------------------------------
# section 2: the paths used for T
# --------------------------------------------------------------------------

def check_section_two(k: int) -> int:
    """What the proofs of Lemma 1 (a) to (c) and Lemma 2 say about Fan(k) itself: the order around the fives, the vertices on the two sides
    of each circuit, the ring edges as sides opposite to K, and the set M that is contracted. Returns the number of circuits."""
    rows, n = around(k), 0
    x = lambda i: i + 3
    v = lambda i: five(k, i)

    def sides(path: list[int]) -> tuple[set, set]:
        out = set(), set()
        for a, y, b in zip(path, path[1:], path[2:]):
            row = rows[y]
            i = row.index(a)
            row = row[i:] + row[:i]
            j = row.index(b)
            out[0].update(row[1:j])
            out[1].update(row[j + 1:])
        return out[0] - set(path), out[1] - set(path)

    for i, j in combinations(range(k + 1), 2):
        if j == i + 1:
            need({x(i), x(j)} <= set(rows[v(j)]), "section 2", "neighbours")
            continue
        n += 1
        if j == i + 2:
            path, one, two = [x(i), v(i + 1), v(i + 2), x(j)], {x(i + 1)}, {hub(k)}
            row = rows[v(i + 1)]
            at = row.index(v(i + 2))
            need({row[at - 1], row[(at + 1) % 5]} == {hub(k), x(i + 1)}, "section 2", "the regions at the edge of two fives")
        else:
            path, one, two = [x(i), v(i + 1), hub(k), v(j), x(j)], {x(i + 1), v(i + 2)}, {P, Q, T}
        need(all(b in rows.get(a, ()) or a in rows.get(b, ()) for a, b in zip(path, path[1:])), "section 2", f"k = {k}: path {i}, {j}")
        left, right = sides(path)
        need(not left & right and (one <= left and two <= right or one <= right and two <= left), "section 2",
             f"k = {k}: sides for {i}, {j}")
    for i in range(k + 1):                          # Lemma 1 (a): x_i is a neighbour of v_i (x_0 of v_1), not next to h there
        row = rows[v(max(i, 1))]
        need(row[0] == hub(k) and x(i) in row[2:4], "section 2", "Lemma 1 (a)")
    opposite = set()                                # the sides of triangles at K that do not meet K
    for y, row in rows.items():
        for a, b in zip(row, row[1:] + row[:1]):
            if a < k + 4 and b < k + 4:
                opposite.add(frozenset((a, b)))
    need(opposite == {frozenset((i, (i + 1) % (k + 4))) for i in range(k + 4)}, "section 2", "the ring")
    odd = [i for i in range(1, k + 1, 2)]
    tree = [(hub(k), v(i)) for i in odd] + [(v(1), x(0))] + [(v(i), x(i)) for i in odd[1:]]
    need(all(b in neighbours(k)[a] for a, b in tree), "section 2", "M: edges")
    joined = {hub(k)}
    for a, b in tree:
        need(a in joined and b not in joined, "section 2", "M: a tree")
        joined.add(b)
    need({y - 3 for y in joined if y < k + 4} == set(block(k)), "section 2", "M: ring vertices")
    return n


def block(k: int) -> list[int]:
    """The i with x_i in the merged block."""
    return [0] + list(range(3, k + 1, 2))


# --------------------------------------------------------------------------
# patterns
# --------------------------------------------------------------------------

def pairings(edges: list[int]):
    """All ways to pair the change edges without crossings."""
    if not edges:
        yield []
        return
    for j in range(1, len(edges), 2):
        for a in pairings(edges[1:j]):
            for b in pairings(edges[j + 1:]):
                yield [(edges[0], edges[j])] + a + b


def blocks_of(pairs, n: int) -> tuple[int, ...]:
    """For every arc its block, named by its first arc. Change edge e lies between the arcs e - 1 and e. Two arcs are in one block
    if no pair separates them; that this is an equivalence relation is tested."""
    side = [tuple(i <= u < j for i, j in pairs) for u in range(n)]
    name = tuple(side.index(s) for s in side)
    need(all(name[name[u]] == name[u] and (u - name[u]) % 2 == 0 for u in range(n)), "patterns", "types")
    return name


@lru_cache(maxsize=None)
def patterns(n: int) -> tuple:
    return tuple(blocks_of(p, n) for p in pairings(list(range(n))))


def crossing(a, b) -> bool:
    """Whether two disjoint sets of arcs cross."""
    return any(len({i < y < j for y in b}) == 2 for i, j in combinations(sorted(a), 2))


def check_arc_facts(most: int = 14) -> int:
    """(P1), (P2) and (P3) for every pattern of up to `most` arcs."""
    count = 0
    for n in range(2, most + 1, 2):
        for name in patterns(n):
            count += 1
            whole = defaultdict(set)
            for u in range(n):
                whole[name[u]].add(u)
            for u in range(n):
                need((name[u - 1] == name[(u + 1) % n]) == (len(whole[name[u]]) == 1), "patterns", f"(P1) {name}")
            need(not any(crossing(a, b) for a, b in product(whole.values(), repeat=2) if a != b), "patterns", f"(P2), (P3) {name}")
    return count


def divisions(items: list[int]):
    if not items:
        yield []
        return
    for d in divisions(items[1:]):
        yield [[items[0]]] + d
        for i in range(len(d)):
            yield d[:i] + [[items[0]] + d[i]] + d[i + 1:]


def check_pattern_of_chains(most: int = 14) -> int:
    """The pattern built in the proof of Lemma 3: for every division of the arcs of one type into classes that do not cross, the
    chords named there do not cross, its blocks of this type are the classes, and two arcs of the other type are in different
    blocks only if a class separates them."""
    count = 0
    for n in range(2, most + 1, 2):
        known = {frozenset(map(frozenset, p)) for p in pairings(list(range(n)))}
        for d in divisions(list(range(0, n, 2))):
            if any(crossing(a, b) for a, b in combinations(d, 2)):
                continue
            count += 1
            pairs = []                              # the end of A_i is the change edge A_i + 1, its beginning A_i
            for c in map(sorted, d):
                pairs += [tuple(sorted((a + 1, b))) for a, b in zip(c, c[1:] + c[:1])]
            need(frozenset(map(frozenset, pairs)) in known, "patterns", f"Lemma 3: {d} gives crossing pairs")
            name = blocks_of(pairs, n)
            need(all((name[a] == name[b]) == any(a in c and b in c for c in d) for a, b in combinations(range(0, n, 2), 2)),
                 "patterns", f"Lemma 3: {d}, blocks")
            need(all(name[a] == name[b] or any(crossing({a, b}, c) for c in d) for a, b in combinations(range(1, n, 2), 2)),
                 "patterns", f"Lemma 3: {d}, the other type")
    return count


def arcs_of(w: str, split: str) -> list[tuple[int, ...]]:
    low = [c in split[:2] for c in w]
    start = next(i for i in range(len(w)) if low[i] != low[i - 1])
    out = [[start]]
    for i in range(start + 1, start + len(w)):
        i %= len(w)
        if low[i] == low[out[-1][-1]]:
            out[-1].append(i)
        else:
            out.append([i])
    return [tuple(a) for a in out]


def swap(w: str, split: str, places) -> str:
    other = dict(zip("".join(split.split(" | ")), split[1] + split[0] + split[6] + split[5]))
    return "".join(other[c] if i in places else c for i, c in enumerate(w))


class Pattern:
    def __init__(self, w: str, split: str, arcs, name):
        self.w, self.split, self.arcs, self.name = w, split, arcs, name
        self.of = {y: i for i, a in enumerate(arcs) for y in a}

    def block(self, y: int) -> frozenset:
        b = self.name[self.of[y]]
        return frozenset(z for i, a in enumerate(self.arcs) if self.name[i] == b for z in a)

    def same(self, y: int, z: int) -> bool:
        return self.name[self.of[y]] == self.name[self.of[z]]

    def single(self, y: int) -> bool:
        return self.block(y) == frozenset(self.arcs[self.of[y]])

    def alone(self, y: int) -> frozenset:
        need(self.single(y), "swap", f"{self.w}: the arc of place {y} is no block")
        return self.block(y)

    def without(self, y: int, *excluded: int) -> frozenset:
        b = self.block(y)
        need(not b & set(excluded), "swap", f"{self.w}: the block of place {y} has a place that the text excludes")
        return b


# --------------------------------------------------------------------------
# claims
# --------------------------------------------------------------------------

class E:
    """`front τ` → E (v1, v2, v3)"""

    def __init__(self, front: str, *colours: str):
        self.front, self.colours = front, colours


class Written:
    """A colouring written out: the hub, v1, v2; then v3, v4, ... alternate between `other` and `last`, and v_(i-1) = last, where
    x_i is the first label of its kind (place c); v_i = up and v_(i+1) = state; from there the state is `state`, or there are two.
    Without such a label the alternation goes up to v_k = last."""

    def __init__(self, w: str, h: str, v1: str, v2: str, last: str, other: str, c: int | None = None, up: str = "", state: str = ""):
        k = len(w) - 4
        end = k if c is None else c - 4
        self.colours = h + v1 + v2 + "".join(last if (end - i) % 2 == 0 else other for i in range(3, end + 1))
        self.state = "" if c is None else state
        if c is not None:
            self.colours += up + state

    def holds(self, u: str) -> bool:
        if colouring(u, self.colours) is None:
            return False
        if not self.state:
            return True
        states = {self.state}
        for i in range(len(self.colours), len(u) - 3):
            states = step(states, u, i, self.colours[0])
            if i % 2 and states != {self.state} and len(states) != 2:
                return False
        return bool(states - {u[P]})


def sigma(t: str, x: str) -> list[str]:
    """The colours of v1, v2, v3 with hub a, for the word with this t and these x0, x1, x2, x3; p is not looked at."""
    out = []
    for v in product("bcd", repeat=3):
        before = (t, *v)
        if all(before[i] not in ("a", before[i - 1], x[i - 1], x[i]) for i in (1, 2, 3)):
            out.append("".join(v))
    return out


def first(w: str, label: str) -> int | None:
    return next((i for i in range(7, len(w), 2) if w[i] == label), None)


# --------------------------------------------------------------------------
# the lemmas: for a word and a pattern the swap of the text and what it says of the result
# --------------------------------------------------------------------------

def d4(w, p):
    if p.single(X1):
        return p.block(X1), E("dcbdada", "cbc")
    if p.same(X1, T):
        return p.alone(X0), E("dcbcbda", "dcb")
    return p.without(X2, P, Q, T, X0, X1), E("dcbdbca", "cdb")


def z(w, p):
    if p.single(X0):
        return p.block(X0), E("dcbacda", "dbc")
    return p.without(X1, Q, T), ("D4",)


def v2(w, p):
    if p.single(X1):
        return p.block(X1), E("dcdbaba", "cdc")
    if p.same(X1, T):
        return p.alone(X0), E("dcdcdba", "bcd")
    return p.without(X2, Q, X0), E("dcdbdca", "cbd")


def v1(w, p):
    c = first(w, "c")
    if c is None:
        return frozenset(), Written(w, "b", "a", "d", "c", "d")
    if p.single(X0):
        return p.block(X0), E("dcdacba", "bdc")
    if not p.same(X2, X0):
        return p.without(X1, P), ("V2",)
    if p.block(X0) == {X0, *range(X2, c)}:
        return p.block(X0), Written(w, "a", "b", "d", "c", "d", c, "d", "b")
    return p.alone(X1) | p.without(c, P), ("V2",)


def x1(w, p):
    if p.single(X1):
        return p.block(X1), E("dcbdaba", "cdc")
    if p.same(X1, Q):
        return p.alone(T), ("V1",)
    return p.without(X2, P, T), ("Z",)


def x0(w, p):
    if not p.same(Q, X1):
        return p.block(Q), E("dbcacba", "bdc")
    return p.alone(X0), ("X1",)


def g1(w, p):
    if p.single(X0):
        return p.block(X0), E("dcdbada", "cbc")
    return p.without(X2, P), E("dcdabca", "cdb")


def g2(w, p):
    if p.single(X0):
        return p.block(X0), E("dcdcada", "bcb")
    if p.same(X0, Q):
        return p.alone(T), E("dcbacda", "dbc")
    return p.without(X2, T, P), E("dcdacba", "bdc")


def g3(w, p):
    c = first(w, "c")
    if c is None:
        return frozenset(), Written(w, "b", "c", "a", "c", "d")
    if not p.same(X1, P):
        return p.block(X1), E("dcdacba", "bdc")
    if p.single(X2):
        return p.block(X2), Written(w, "a", "c", "b", "c", "d", c, "d", "b")
    return p.without(c, P, X1), E("dcdadba", "bcd")


def g4(w, p):
    b = first(w, "b")
    if not p.same(X1, P):
        return p.block(X1), E("dcbabca" if p.same(X1, T) else "dcdabca", "cdb")
    if p.single(X2):
        return p.block(X2), Written(w, "a", "b", "c", "b", "d", b, "d", "c")
    return p.without(b, P, X1, T), E("dcdadca", "cbd")


def h1(w, p):
    if p.same(X2, T):
        return p.alone(X0), E("dcbcaba", "dcd")
    if not p.same(X2, P):
        return p.block(X2), E("dcbacda", "dbc")
    return p.alone(T), E("dcdacba", "bdc")


def h2(w, p):
    if not p.same(X2, Q):
        return p.block(X2), E("dcbadca", "cbd")
    return p.alone(X0), E("dcbdaba", "cdc")


def h3(w, p):
    c = first(w, "c")
    if not p.same(X1, P):
        return p.block(X1), ("H1",) if any(y in p.block(X1) for y in range(7, len(w), 2)) else ("X0",)
    if p.single(X2):
        return p.block(X2), Written(w, "a", "c", "b", "c", "d", c, "d", "b")
    return p.without(c, P, X1), ("H2",)


def h4(w, p):
    if not p.same(X2, Q):
        return p.block(X2), ("H3",)
    return p.alone(X0), E("dcbdaca", "cbd", "cdb")


CASES = {"D4": d4, "Z": z, "V2": v2, "V1": v1, "X1": x1, "X0": x0, "G1": g1, "G2": g2, "G3": g3, "G4": g4, "H1": h1, "H2": h2,
         "H3": h3, "H4": h4}


def outcome(w: str, split: str, p: Pattern, case) -> tuple[frozenset, str, object]:
    """The swap of the text, the word it gives and the claim; the claim is tested unless it names families."""
    places, claim = case(w, p)
    u = swap(w, split, places)
    need(P not in places and len({w[i] in split[:2] for i in places}) < 2, "swap", f"{w}: {sorted(places)}")
    if isinstance(claim, E):
        need(u[:7] == claim.front, "claim", f"{w}: the new word is {u}, the text says {claim.front}")
        need(sigma(u[T], u[3:7]) == sorted(claim.colours), "claim", f"{u}: v1 v2 v3 can be {sigma(u[T], u[3:7])}")
        last = {c[2] for c in claim.colours}
        need(len(last) > 1 or last != {u[P]} or u[P] in u[7::2], "claim", f"{u}: no condition of Lemma E holds")
        need(any(colouring(u, "a" + c) for c in claim.colours), "claim", f"{u} does not extend so")
    elif isinstance(claim, Written):
        need(claim.holds(u), "claim", f"{u}: not the colouring of the text")
    return places, u, claim


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------

def marked(text: str, name: str) -> list[str]:
    a, b = f"<!-- BEGIN {name} -->", f"<!-- END {name} -->"
    need(text.count(a) == text.count(b) == 1, "format", f"marks {name}")
    return [ln for ln in text[text.index(a) + len(a):text.index(b)].split("\n") if ln.strip()]


def cells(line: str) -> list[str]:
    return [x.strip() for x in line.strip().strip("|").split("|")]


class Family:
    def __init__(self, row: str):
        c = cells(row.replace("\\|", "/"))
        need(len(c) == 6, "format", row)
        self.name, front, labels, split, uses, self.lemma = c
        self.front, self.split = front.replace(" ", ""), split.replace("/", "|")
        m = re.fullmatch(r"([bcd](?:, [bcd])*)(?:, at least one (d))?", labels)
        need(m and re.fullmatch(r"[abcd]{7}", self.front) and self.split in ("ab | cd", "ac | bd", "ad | bc"), "format", row)
        self.labels, self.must = m[1].split(", "), m[2]
        self.uses = uses.split(", ") if uses else []

    def words(self, k: int) -> list[str]:
        return [self.front + "".join(e + "a" for e in es) for es in product(self.labels, repeat=(k - 3) // 2)
                if not self.must or self.must in es]


def families(text: str) -> dict[str, Family]:
    rows = marked(text, "FAMILIES")
    need(rows[:2] == ["| Family | p q t x₀ x₁ x₂ x₃ | Labels | Split | Uses | Lemma |", "|---|---|---|---|---|---|"], "format", "FAMILIES")
    out = {}
    for row in rows[2:]:
        f = Family(row)
        need(f.name in CASES and f.name not in out, "format", row)
        need(set(f.uses) <= set(out), "circle", f"{f.name} uses {f.uses}")
        out[f.name] = f
    need(list(out) == list(CASES), "format", f"families {list(out)}")
    return out


CLAIM = re.compile(r"`([abcd](?: [abcd]){6}) τ′?`\s+→\s+E\s+\(([bcd]), ([bcd]), ([bcd])\)(?:\s+or\s+\(([bcd]), ([bcd]), ([bcd])\))?")


def claims(text: str, f: Family) -> set:
    """The claims "→ E" in the proof of the lemma of this family."""
    m = re.search(rf"\*\*Lemma {f.lemma} \({f.name}\)\.\*\*.*?∎", text, re.S)
    need(m, "format", f"Lemma {f.lemma} ({f.name}) is not there")
    flat = " ".join(m[0].split())
    found = [(c[1].replace(" ", ""), tuple("".join(x) for x in (c.group(2, 3, 4), c.group(5, 6, 7)) if x[0])) for c in CLAIM.finditer(flat)]
    need(len(found) == flat.count("→ E"), "format", f"Lemma {f.lemma}: a claim → E is not readable")
    return set(found)


def fronts(text: str) -> dict[str, tuple[str, list[str]]]:
    """p q t x1 x2 -> Sigma and the families named, from the table FRONTS."""
    rows, out = marked(text, "FRONTS"), {}
    need(rows[:2] == ["| p q t x₁ x₂ | Σ | Extends | Left over |", "|---|---|---|---|"], "format", "FRONTS")
    for row in rows[2:]:
        c = cells(row)
        need(len(c) == 4 and c[0] not in out, "format", row)
        out[c[0].replace(" ", "")] = ("" if c[1] == "∅" else c[1].strip("{}"), c[2], c[3].split(", ") if c[3] else [])
    return out


# --------------------------------------------------------------------------
# Theorem J
# --------------------------------------------------------------------------

def check_fronts(text: str, table: dict[str, Family]) -> dict:
    said, seen = fronts(text), set()
    for f in product("bcd", repeat=5):
        if f[0] == f[1] or f[1] == f[2] or f[3] == f[4]:
            continue
        name = dict(zip(f[:2], "dc"))
        name[next(c for c in "bcd" if c not in name)] = "b"
        g = "".join(name[c] for c in f)
        seen.add(g)
        need(g in said, "fronts", f"{g} is missing")
        now = "".join(sorted({v[2] for v in sigma(g[2], "a" + g[3:] + "a")}))
        need(now == said[g][0], "fronts", f"{g}: Σ is {now or 'empty'}")
        want = "always" if set(now) - {"d"} else "if a label is d" if now else "–"
        need(said[g][1] == want, "fronts", f"{g}: extends {want}")
    need(seen == set(said) and len(seen) == 12, "fronts", "the fronts")
    named = [n for _, _, ns in said.values() for n in ns]
    need(sorted(named) == sorted(NINE), "fronts", f"the families named are {named}")
    for g, (now, _, ns) in said.items():
        need(all(table[n].front == g[:3] + "a" + g[3:] + "a" for n in ns), "fronts", f"{g}: {ns}")
    return said


def check_theorem_j(k: int, said: dict, table: dict[str, Family]) -> tuple[int, int, int]:
    """All words that the reducer allows. Those that do not extend are in the nine families; these are the words that the proof leaves
    over; and exactly two of them extend, with the colouring of the text."""
    free = [y for y in range(k + 4) if y - 3 not in block(k)]
    allowed, not_extending = set(), set()
    for some in product("bcd", repeat=3):
        for rest in product(COLOURS, repeat=len(free) - 3):
            w = ["a"] * (k + 4)
            for y, c in zip(free, (*some, *rest)):
                w[y] = c
            w = "".join(w)
            if any(w[i] == w[i - 1] for i in range(k + 4)):
                continue
            allowed.add(standard(w))
            now = extends(w)
            if k <= 9:
                need((colouring(w) is not None) == now, "extends", w)
            if not now:
                not_extending.add(standard(w))
    left = set()
    for g, (now, _, _) in said.items():
        if now in ("", "d"):
            for es in product("bc" if now else "bcd", repeat=(k - 3) // 2):
                left.add(standard(g[:3] + "a" + g[3:] + "a" + "".join(e + "a" for e in es)))
    nine = {standard(w) for n in NINE for w in table[n].words(k)}
    need(left == nine, "Theorem J", f"k = {k}: what is left over is not the nine families")
    need(nine <= allowed, "Theorem J", f"k = {k}: a word of the nine families is not allowed")
    need(not_extending <= nine, "Theorem J", f"k = {k}: a word is missing")
    two = [table[n].front + "ba" * ((k - 3) // 2) for n in EXTENDING]
    need(nine - not_extending == {standard(w) for w in two}, "Theorem J", f"k = {k}: the words that extend")
    need(all(colouring(w, "bca" + "cd" * ((k - 3) // 2) + "c") for w in two), "Theorem J", f"k = {k}: their colouring")
    return len(allowed), len(not_extending), len(nine)


# --------------------------------------------------------------------------
# the lemmas
# --------------------------------------------------------------------------

def follow(k: int, table: dict[str, Family], made: dict, used: dict) -> tuple[int, int]:
    """All words of all families and all patterns. Collects the claims made and the families used."""
    settled, words, pairs = {}, 0, 0
    for name, f in table.items():
        mine = f.words(k)
        for w in mine:
            words += 1
            arcs = arcs_of(w, f.split)
            for blocks in patterns(len(arcs)):
                pairs += 1
                _, u, claim = outcome(w, f.split, Pattern(w, f.split, arcs, blocks), CASES[name])
                if isinstance(claim, E):
                    made[name].add((claim.front, claim.colours))
                elif isinstance(claim, tuple):
                    need(all(n in f.uses for n in claim), "family", f"{name} does not say that it uses {claim}")
                    need(standard(u) in settled[claim[0]], "family", f"{w}: {u} is not in {claim[0]}")
                    used[name].update(claim)
        settled[name] = {standard(w) for w in mine}
    return words, pairs


# --------------------------------------------------------------------------
# the example
# --------------------------------------------------------------------------

EXAMPLE = "dcbadcaca"
LETTERS = ["p", "q", "t", "x₀", "x₁", "x₂", "x₃", "x₄", "x₅"]


def example(table: dict[str, Family]) -> list[str]:
    """The example of section 7 (k = 5): the word, then every word that its proof leads to; one row for every pattern."""
    find = {standard(w): (n, w) for n, f in table.items() for w in f.words(5)}
    todo, done, rows = [EXAMPLE], [], []
    while todo:
        w = todo.pop(0)
        done.append(w)
        n = find[standard(w)][0]
        split, arcs = table[n].split, arcs_of(w, table[n].split)
        if colouring(w):
            c = colouring(w)
            rows.append(f"| {' '.join(w)} | {n} | none | – | none | it extends itself | hub {c[0]}, v = {', '.join(c[1:])} |")
            continue
        merged: dict[tuple, int] = {}
        for blocks in patterns(len(arcs)):
            p = Pattern(w, split, arcs, blocks)
            places, u, claim = outcome(w, split, p, CASES[n])
            merged[places, u, isinstance(claim, tuple)] = merged.get((places, u, isinstance(claim, tuple)), 0) + 1
            if isinstance(claim, tuple):
                same = find[standard(u)][1]
                need(same == u, "example", f"{u} is {same} in the table")
                if u not in done + todo:
                    todo.append(u)
        for (places, u, goes_on), number in merged.items():
            if goes_on:
                end = f"in {find[standard(u)][0]}"
            else:
                c = colouring(u, "a")
                need(c, "example", f"{u} does not extend with hub a")
                end = f"hub a, v = {', '.join(c[1:])}"
            rows.append(f"| {' '.join(w)} | {n} | {split.replace('|', '/')} | {number} | {', '.join(LETTERS[y] for y in sorted(places))} | "
                        f"{' '.join(u)} | {end} |")
    return ["| Word | Family | Split | Patterns | Swap | New word | Then |", "|---|---|---|---|---|---|---|"] + rows


def example_patterns(table: dict[str, Family]) -> list[str]:
    """For the first word of the example every pattern, with its blocks."""
    n = next(n for n, f in table.items() if EXAMPLE in f.words(5))
    split = table[n].split
    arcs, rows = arcs_of(EXAMPLE, split), []
    name = lambda b: "{" + ", ".join(LETTERS[y] for y in sorted(b)) + "}"
    for blocks in patterns(len(arcs)):
        p = Pattern(EXAMPLE, split, arcs, blocks)
        places, u, claim = outcome(EXAMPLE, split, p, CASES[n])
        some = sorted({p.block(y) for y in range(9)}, key=min)
        low = [name(b) for b in some if EXAMPLE[min(b)] in split[:2]]
        high = [name(b) for b in some if EXAMPLE[min(b)] in split[5:]]
        rows.append(f"| {' '.join(low)} | {' '.join(high)} | {'1' if isinstance(claim, tuple) else '2'} | {name(places)} | {' '.join(u)} |")
    return ["| Blocks of type ad | Blocks of type bc | Case | Swap | New word |", "|---|---|---|---|---|"] + sorted(rows, key=lambda r: cells(r)[2])


# --------------------------------------------------------------------------

def compare(text: str, name: str, lines: list[str]) -> None:
    there = marked(text, name)
    for a, b in zip(there + [""] * len(lines), lines + [""] * max(0, len(there) - len(lines))):
        need(a == b, "draft", f"{name}: the draft has {a!r}, computed is {b!r}")


def check(text: str, kmax: int, quiet: bool = False) -> None:
    say = (lambda s: None) if quiet else (lambda s: print(s, flush=True))
    t, flat = time.time(), " ".join(text.split())
    a, b = check_arc_facts(10 if quiet else 14), check_pattern_of_chains(10 if quiet else 14)
    say(f"(P1), (P2), (P3) for {a} patterns; the pattern of Lemma 3 for {b} divisions of the arcs")
    table = families(text)
    said = check_fronts(text, table)
    say("Theorem J: the 12 fronts and Σ")
    made, used, count, total = defaultdict(set), defaultdict(set), {}, 0
    for k in range(3, kmax + 1, 2):
        n = check_section_two(k)
        count[k] = check_theorem_j(k, said, table)
        words, pairs = follow(k, table, made, used)
        total += pairs
        say(f"k = {k}: {n} circuits; {count[k][0]} words allowed, {count[k][1]} do not extend, {count[k][2]} in the nine families; "
            f"14 lemmas, {words} words, {pairs} patterns; {time.time() - t:.0f} s")
    if kmax >= 7:                                   # then every case occurs
        for name, f in table.items():
            need(made[name] == claims(text, f), "claim", f"Lemma {f.lemma}: the text says {claims(text, f)}, computed is {made[name]}")
            need(used[name] == set(f.uses), "family", f"{name} uses {used[name]}, the table says {f.uses}")
    rows = marked(text, "COUNTS")
    for i, title in enumerate(("Words allowed", "of them do not extend", "Words of the nine families")):
        c = cells(rows[i + 2])
        need(c[0] == title, "format", rows[i + 2])
        need(len(c) == len(cells(rows[0])), "format", rows[i + 2])
        said_there = dict(zip(cells(rows[0])[1:], c[1:]))
        for k, n in count.items():
            if k <= KMAX or str(k) in said_there:   # for longer fans the draft has no numbers
                need(said_there.get(str(k)) == str(n[i]), "draft", f"COUNTS: {title}, k = {k}: {n[i]}")
    compare(text, "PATTERNS", example_patterns(table))
    compare(text, "EXAMPLE", example(table))
    if kmax == KMAX:
        for s in (f"{a} patterns", f"{b} divisions", f"{total} pairs of a word and a pattern"):
            need(s in flat, "draft", f"the draft does not say: {s}")
    for name in re.findall(r"`((?:src|results|notes)/[\w/.-]+)`", text):
        need((ROOT / name).exists(), "draft", f"{name} does not exist")
    say(f"{total} pairs of a word and a pattern; the tables, the claims and the example of the draft agree")


def main(args: list[str]) -> int:
    if len(args) > 1 or args and args[0] != "print" and not (args[0].isdigit() and int(args[0]) >= 3):
        print(__doc__)
        return 2
    t = time.time()
    try:
        text = DRAFT.read_text(encoding="utf-8")
        if args == ["print"]:
            table = families(text)
            print("\n".join([*example_patterns(table), "", *example(table)]))
            return 0
        check(text, int(args[0]) if args else KMAX)
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
