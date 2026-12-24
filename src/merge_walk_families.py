"""Theorems A, B, C, D of the draft L010, gone through step by step for one member of a family at a time.

Used by src/check_merge_walk.py. For a member (given by its units: 1 a six, 2 a pair of neighbouring fives) the program
builds the free completion with the names of the draft, and follows the text: the merge and the path for each pair of
merged positions, the colouring rule for every constant colouring, and for every colouring left over and every pattern
the case that applies, the swap, that what is swapped is a union of blocks, and the new colouring as described.

With by=divisions the Kempe steps are done for all divisions of the arcs into classes (section 9 of the draft) in place
of the patterns only.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from itertools import combinations, product

from .merge_walk import (Extension, along_units, block_of, common_neighbour, constant_words, exchange, forced,
                         forced_to, is_colouring, is_union, named_completion, need, path_shows, pattern_classes,
                         rename_cd, swapped, walk_to, ways)
from .rsst_format import Config
from .stage3_small_identities import partition_is_safe


@dataclass
class Member:
    """A free completion with the names of the text. Ring position 1 is the first name of the ring in the text."""
    units: tuple
    d: int                              # number of rim vertices
    last: int                           # the rim vertices cut into units are x1, ..., x_last
    c: Config
    at: dict                            # name -> vertex
    label: dict                         # j -> name of the ring vertex n_j
    shared: dict                        # j -> name of the ring vertex shared by x_j and x_(j+1)
    counts: dict = field(default_factory=dict)
    failed: list = field(default_factory=list)      # labels of the words left over, in the form each theorem states
    left: set = field(default_factory=set)          # these words
    paths: list = field(default_factory=list)       # (C1, C3 or C4; path; the vertices counted on its sides), for L011

    @property
    def r(self) -> int:
        return self.c.r

    def x(self, j: int) -> int:
        return self.at[f"x{j}"]

    def n(self, j: int) -> int:
        return self.at[self.label[j]]

    def s(self, j: int) -> int:
        return self.at[self.shared[j]]

    def labels(self, word: str, upto: int) -> str:
        return "".join(word[self.n(j) - 1] for j in range(1, upto + 1))

    def count(self, what: str, n: int = 1) -> None:
        self.counts[what] = self.counts.get(what, 0) + n

    def leave(self, word: str, short: str) -> None:
        self.failed.append(short)
        self.left.add(word)

    def coloured(self, word: str, walk: str, **colours) -> None:
        """The colouring with x0, x1, ... coloured by the walk and the other vertices as named."""
        inside = {self.at[k]: x for k, x in colours.items()} | {self.x(j): x for j, x in enumerate(walk)}
        need(is_colouring(self.c, word, inside), "colouring", f"{word} {walk} {colours}")
        self.count("colourings")


def rim_rows(sees: dict, before: str, after: str, count: int) -> dict:
    """Rows for x1, ..., x_count of a rim round h, between the vertices `before` and `after`."""
    names = [before] + [f"x{j}" for j in range(1, count + 1)] + [after]
    return {names[j]: ["h", names[j + 1], *sees[j][::-1], names[j - 1]] for j in range(1, count + 1)}


def rest(start: int, stop: int) -> frozenset[int]:
    """The positions start, ..., stop-1."""
    return frozenset(range(start, stop))


def alone(blocks, places, by) -> bool:
    """For patterns: `places` is one block. For divisions into classes: a union of classes."""
    return frozenset(places) in blocks if by is pattern_classes else is_union(frozenset(places), blocks)


def singles(word: str, pair: str) -> frozenset[int]:
    """The positions with a colour of `pair`; each of them has to be an arc by itself."""
    r = len(word)
    out = frozenset(i for i in range(1, r + 1) if word[i - 1] in pair)
    need(all(word[i % r] not in pair and word[i - 2] not in pair for i in out), "arcs", f"{word}: neighbours in {pair}")
    return out


def cut_by(blocks, inside, sets):
    """A block among the positions `inside` that contains a part of one of the sets, but not all of it."""
    return next((b for b in blocks if b <= inside and any(b & s and s - b for s in sets)), None)


def merge_is_safe(m: Member, merge) -> None:
    pairs = sum(len(b) * (len(b) - 1) // 2 for b in merge) + sum(len(a) * len(b) for a, b in combinations(merge, 2))
    need(m.counts.get("safety pairs") == pairs, "safety", "not every pair has a path")
    need(partition_is_safe(m.c, [[x - 1 for x in b] for b in merge]), "safety", "the repository's own test of Lemma C")


def shown(m: Member, kind: str, *path) -> None:
    """C3 or C4 for the path; the entries are names or vertices."""
    path = [m.at[x] if isinstance(x, str) else x for x in path]
    need(path_shows(m.c, path, kind), "safety", f"{kind} fails for {path}")
    m.count("safety pairs")


def common(m: Member, y: int, z: int) -> None:
    need(common_neighbour(m.c, y, z), "safety", f"{y} and {z} have no common neighbour")
    m.count("safety pairs")


def pairs_round_the_rim(m: Member, js) -> None:
    """C4 for the ring vertices shared by x_j, x_(j+1), for the j given, as in Theorem A (indices round the rim)."""
    d = m.d
    for i, j in combinations(sorted(js), 2):
        g = j - i
        if g > d - 3 and d - g < g:
            i, j, g = j, i, d - g
        x = [m.x(t % d) for t in range(i, i + g + 2)]
        if g == 1:
            need(len(m.c.adj[x[1]]) == 6 or x[1] == m.x(0), "member", "no six between")
            shown(m, "C4", m.s(i), x[1], m.s(j))
        elif g == 2:
            shown(m, "C4", m.s(i), x[1], x[2], m.s(j))
        else:
            shown(m, "C4", m.s(i), x[1], "h", x[-1], m.s(j))


# --------------------------------------------------------------------------
# Theorem A
# --------------------------------------------------------------------------

def member_a(units) -> Member:
    """Rim f = x0, x1, ..., x_(d-1) = g. Ring s, b0, n1, ..., m."""
    d = 1 + sum(units)
    ring, sees, label, shared = along_units(units, "b0", "s")
    rows = {"h": [f"x{j}" for j in range(d - 1, -1, -1)], "x0": ["h", "x1", "b0", "s", f"x{d - 1}"]}
    rows.update(rim_rows(sees, "x0", "x0", d - 1))
    c, at = named_completion(rows, ["s", "b0"] + ring[:-1])
    return Member(tuple(units), d, d - 1, c, at, label, shared)


def theorem_a(units, by=pattern_classes) -> Member:
    m = member_a(units)
    r, d, e = m.r, m.d, m.d - 2
    B = list(range(2, r, 2))
    need(r == 2 * len(units) + 1 and sorted(m.at[v] for k, v in m.shared.items() if v != "s") == B, "member", "B")
    need(m.n(d - 1) == r and all(m.n(j) % 2 for j in m.label), "member", "labels")
    pairs_round_the_rim(m, [j for j, v in m.shared.items() if v != "s"])
    merge_is_safe(m, [B])

    split, cd = "ab|cd", "cd"
    for raw in constant_words(r, [B]):
        names = {raw[1]: "a", raw[0]: "b", raw[r - 1]: "c"}
        need(len(names) == 3, "rule", "B, s, m have three colours")
        w = "".join(names.get(x, "d") for x in raw)
        m.count("constant")
        L = m.labels(w, e)
        need(set(w[i] for i in range(0, r, 2)) <= set("bcd"), "rule", "a label a")
        if not forced_to("c", L, "d"):
            m.coloured(w, walk_to("c", L, "d") + "d", h="a")
            continue
        m.count("Kempe steps")
        walk = forced("c", L)
        places = singles(w, cd)
        times = [j for j in range(e + 1) if walk[j] == "b"]
        if not times:
            need(d % 2 == 1 and set(L) == {"b"}, "times", "no b-time")
            m.leave(w, L)
            continue
        i, last = times[0], times[-1]
        need(last < e and L[:i - 1] == "b" * (i - 1) and L[i - 1] != "b", "times", "first b-time")
        need(all((L[j - 1] in cd) == (j in times or j - 1 in times) for j in range(1, e + 1)), "times", "labels c, d")
        P = m.n(i)
        sets = [{P, r, m.n(last + 1)}] + [{m.n(j + 1), m.n(k)} for j, k in zip(times, times[1:])]
        need(set().union(*sets) == places, "sets", "they do not cover the positions coloured c, d")
        I = rest(1, P)
        need(all(w[x - 1] in "ab" for x in I), "stretch", "I")
        for blocks in ways(w, split, by):
            m.count("patterns")
            D = cut_by(blocks, places, sets)
            if D is not None:
                U = D if r not in D else places - D
                need(U and r not in U and is_union(U, blocks), "swap", "U")
                v = swapped(w, split, U)
                need(not forced_to("c", m.labels(v, e), "d"), "claim", f"{w}: the walk still ends in d")
                m.coloured(v, walk_to("c", m.labels(v, e), "d") + "d", h="a")
                m.count("case 1")
                continue
            need(r in block_of(blocks, P) and alone(blocks, I, by), "block", "I")
            v = swapped(w, split, I)
            delta = walk[i - 1]
            need(delta == exchange(w[P - 1], cd), "claim", "delta is not the old colour")
            tail = walk_to(delta, L[i:], "b")
            if tail is None:
                need(d % 2 == 1, "claim", "case 2 fails for an even d")
                m.leave(w, L)
                continue
            x = "".join(exchange(q, cd) for q in walk[:i]) + tail
            need(len(x) == e + 1 and x[0] == "d", "claim", "x")
            m.coloured(v, x + "b", h="a")
            m.count("case 2")
    need(d % 2 == 1 or not m.failed, "theorem", "a word is left over for an even d")
    for L in m.failed:                  # the form stated in the draft: b...bc...c, an odd number of b's
        n = len(L) - len(L.lstrip("b"))
        need(n % 2 == 1 and L == "b" * n + "c" * (e - n), "theorem", f"unexpected word {L} left over")
    return m


# --------------------------------------------------------------------------
# Theorem B
# --------------------------------------------------------------------------

def member_b(units) -> Member:
    """Rim u, w, f = x0, x1, ..., x_e; z behind the edge uw. Ring q, b0, n1, ..., t, y, p, y'."""
    e = sum(units)
    ring, sees, label, shared = along_units(units, "b0", "t")
    rows = {"h": [f"x{j}" for j in range(e, -1, -1)] + ["w", "u"],
            "u": ["h", "w", "z", "p", "y", "t", f"x{e}"],
            "w": ["h", "x0", "q", "z", "u"],
            "x0": ["h", "x1", "b0", "q", "w"],
            "z": ["u", "w", "q", "y'", "p"]}
    rows.update(rim_rows(sees, "x0", "u", e))
    c, at = named_completion(rows, ["q", "b0"] + ring + ["y", "p", "y'"])
    return Member(tuple(units), e + 3, e, c, at, label, shared)


def fan_b(m: Member, w: str):
    """The colouring rule for p = c and p = a: (colours of h, u, z, w; start; forbidden end)."""
    p, y2 = w[m.r - 2], w[m.r - 1]
    if p == "c":
        return dict(h="a", u="d", z="a", w="b"), "d", "d"
    need(p == "a", "rule", "p")
    return (dict(h="a", u="c", z="d", w="b"), "d", "c") if y2 == "b" else (dict(h="a", u="c", z="b", w="d"), "b", "c")


def theorem_b(units, by=pattern_classes) -> Member:
    m = member_b(units)
    r, d, e = m.r, m.d, m.last
    q, y, p, y2 = 1, r - 2, r - 1, r
    B = list(range(2, r - 2, 2))
    need(
        r == 2 * len(units) + 5 and [m.at[k] for k in ("q", "t", "y", "p", "y'")] == [q, r - 3, y, p, y2],
        "member",
        "ring",
    )
    need(sorted(m.at[v] for v in m.shared.values()) == sorted(B + [m.at[v] for v in m.shared.values() if v[0] == "n"])
         and all(m.n(j) % 2 for j in m.label), "member", "B")

    # safety
    js = sorted(j for j, v in m.shared.items() if v[0] != "n")
    need([m.s(j) for j in js] == B, "member", "B")
    X = lambda j: m.x(j) if j <= e else m.at["u"]
    for i, j in combinations(js, 2):
        middle = [X(i + 1)] if j - i == 1 else [X(i + 1), X(i + 2)] if j - i == 2 else [X(i + 1), "h", X(j + 1)]
        shown(m, "C4", m.s(i), *middle, m.s(j))
    shown(m, "C4", "y", "u", "z", "y'")
    for j in js:
        v = m.s(j)
        if j == e:
            common(m, y, v)
            shown(m, "C3", "y'", "z", "u", v)
            continue
        shown(m, "C3", "y", "u", X(e) if j == e - 1 else "h", *([] if j == e - 1 else [X(j)]), v)
        shown(m, "C3", "y'", "z", "w", *(["x0"] if j == 0 else ["h", X(j)]), v)
    merge_is_safe(m, [B, [y, y2]])

    def extends(w: str) -> bool:
        colours, start, end = fan_b(m, w)
        walk = walk_to(start, m.labels(w, e), end)
        need((walk is None) == forced_to(start, m.labels(w, e), end), "walk")
        if walk:
            m.coloured(w, walk, **colours)
        return walk is not None

    split, bd = "ac|bd", "bd"
    for raw in constant_words(r, [B, [y, y2]]):
        names = {raw[1]: "a", raw[y - 1]: "b", raw[q - 1]: "c"}
        need(len(names) == 3, "rule", "B, y, q have three colours")
        w = "".join(names.get(x, "d") for x in raw)
        m.count("constant")
        L = m.labels(w, e)
        if w[p - 1] == "d":
            walk = walk_to("d", L, "c") or walk_to("b", L, "c")
            need(walk, "rule", "two starts")
            m.coloured(w, walk, h="a", u="c", z="a", w=exchange(walk[0], bd))
            continue
        if extends(w):
            continue
        m.count("Kempe steps")
        kind = w[p - 1]
        walk = forced("d", L)
        places = singles(w, bd)
        need({y, y2} <= places and p not in places, "arcs", "y, y'")
        times = [j for j in range(e + 1) if walk[j] == "c"]
        need(times or (d % 2 == 1 and kind == "c" and set(L) == {"c"}), "times", "no c-time")
        if times:
            i, last = times[0], times[-1]
            P, I = m.n(i), rest(1, m.n(i))
            need(L[:i - 1] == "c" * (i - 1) and L[i - 1] != "c" and all(w[x - 1] in "ac" for x in I), "times", "first")
            sets = [{m.n(j + 1), m.n(k)} for j, k in zip(times, times[1:])]
            sets.append({P, y, m.n(last + 1)} if kind == "c" else {P, y2})
            need(kind == "c" or last == e, "times", "the walk ends in c")
            need(set().union(*sets) == places - {y2 if kind == "c" else y}, "sets")
        for blocks in ways(w, split, by):
            m.count("patterns")
            if y2 in block_of(blocks, y):
                need(alone(blocks, {p}, by), "block", "p")
                v = swapped(w, split, {p})
                need(m.labels(v, e) == L and extends(v), "claim", "case 0")
                m.count("case 0")
                continue
            if not times:
                m.leave(w, kind + L)
                continue
            D = cut_by(blocks, places, sets)
            if D is not None:
                U = D if y not in D else places - D
                need(U and y not in U and is_union(U, blocks), "swap", "U")
                need(extends(swapped(w, split, U)), "claim", f"case 1 {w}")
                m.count("case 1")
            elif kind == "c":
                need(alone(blocks, {y2}, by) and alone(blocks, I | {p}, by), "block", "y' and I + p")
                v = swapped(w, split, I | {p, y2})
                x = "".join(exchange(t, bd) for t in walk[:i]) + walk_to(walk[i - 1], L[i:], None)
                u = next(t for t in "cd" if t != x[-1])
                need(x[0] == "b", "claim", "f")
                m.coloured(v, x, h="a", z="b", u=u, w=exchange(u, "cd"))
                m.count("case 2")
            else:
                Y = block_of(blocks, y2)
                need(P in Y and y not in Y and alone(blocks, I, by), "block", "I")
                v = swapped(w, split, I | Y)
                M = m.labels(v, e)
                eps = exchange(walk[i - 1], bd)
                need(eps in bd and eps != M[i - 1], "claim", "eps")
                tail = walk_to(eps, M[i:], "d")
                if tail is None:
                    need(d % 2 == 1, "claim", "case 3 fails for an even d")
                    m.leave(w, kind + L)
                    continue
                need(walk[0] == "d", "claim", "f")
                m.coloured(v, walk[:i] + tail, h="a", u="d", z="b", w="c")
                m.count("case 3")
    need(d % 2 == 1 or not m.failed, "theorem", "a word is left over for an even d")
    for kind, *rest_ in m.failed:       # the form stated in the draft
        L = "".join(rest_)
        n = len(L) - len(L.lstrip("c"))
        tail = L[n + 1:]
        need(L == "c" * e if kind == "c" else
             n % 2 == 1 and L[n:n + 1] == "d" and len(tail) % 2 == 0
             and all(tail[k:k + 2] in ("bb", "dd") for k in range(0, len(tail), 2)),
             "theorem", f"unexpected word {kind} {L} left over")
    return m


# --------------------------------------------------------------------------
# Theorem C
# --------------------------------------------------------------------------

def member_c(units) -> Member:
    """Rim s = x0, x1, ..., x_m; behind s the three fives y1, y2, y3. Ring 1, 2, 3, 4, 5, n1, ..., n_m."""
    k = sum(units)
    ring, sees, label, shared = along_units(units, "5", "1")
    rows = {"h": [f"x{j}" for j in range(k, -1, -1)],
            "x0": ["h", "x1", "5", "y2", "y1", "1", f"x{k}"],
            "y1": ["x0", "y2", "y3", "2", "1"],
            "y2": ["x0", "5", "4", "y3", "y1"],
            "y3": ["y1", "y2", "4", "3", "2"]}
    rows.update(rim_rows(sees, "x0", "x0", k))
    c, at = named_completion(rows, ["1", "2", "3", "4", "5"] + ring[:-1])
    return Member(tuple(units), k + 1, k, c, at, label, shared)


def label_places(L: str, x: str) -> tuple[int, ...]:
    return tuple(j for j, q in enumerate(L, 1) if q == x)


def closed_places(m: int) -> set[tuple[int, ...]]:
    """The places of the labels c in the label words of length m that force c to c."""
    return {label_places(L, "c") for L in map("".join, product("bcd", repeat=m)) if forced_to("c", L, "c")}


def theorem_c(units, by=pattern_classes) -> Member:
    """m.failed lists the exceptional words, as the colour of position 3 followed by the labels."""
    m = member_c(units)
    c, r, d, k = m.c, m.r, m.d, m.last
    A = [1] + list(range(5, r, 2))
    js = [j for j, v in m.shared.items() if v[0] != "n"]
    need(
        r == 2 * len(units) + 4 and {m.s(j) for j in js} == set(A) and all(m.n(j) % 2 == 0 for j in m.label),
        "member",
        "A",
    )
    need([m.at[str(i)] for i in range(1, 6)] == [1, 2, 3, 4, 5] and (m.s(0), m.s(k)) == (5, 1), "member", "ring")

    # safety
    pairs_round_the_rim(m, js)
    shown(m, "C4", 2, "y3", 4)
    common(m, 1, 2)
    common(m, 4, 5)
    shown(m, "C3", 1, "y1", "y2", 4)
    shown(m, "C3", 5, "y2", "y1", 2)
    for j in js:
        if 1 <= j <= k - 1:
            shown(m, "C3", 2, "y1", "x0", "h", m.x(j), m.s(j))
            shown(m, "C3", 4, "y2", "x0", "h", m.x(j + 1), m.s(j))
    merge_is_safe(m, [A, [2, 4]])

    def put(w: str, x: str, y1: str, y2: str, y3: str) -> None:
        m.coloured(w, x, h="a", y1=y1, y2=y2, y3=y3)

    split, bd = "ac|bd", "bd"
    extends = Extension(c)
    a_words = []
    for raw in constant_words(r, [A, [2, 4]]):
        names = {raw[0]: "a", raw[1]: "b"}
        for x in raw[2:]:
            names.setdefault(x, "c" if "c" not in names.values() else "d")
        w = "".join(names[x] for x in raw)
        m.count("constant")
        if w[2] == "a":
            need(not extends(w), "remark", "an a-word extends")
            m.count("a-words")
            a_words.append(w)
            continue
        need(w[2] == "c", "rule", "position 3")
        L = m.labels(w, k)
        if not forced_to("b", L, "b"):
            put(w, walk_to("b", L, "b"), "c", "d", "a")
            continue
        m.count("c-words left")
        walk = forced("b", L)
        times = [j for j in range(k + 1) if walk[j] == "c"]
        singles(w, bd)
        if not times:
            need(d % 2 == 1 and set(L) == {"c"}, "times", "no c-time")
            m.leave(w, "c" + L)
            continue
        i = times[0]
        P, I = m.n(i), rest(5, m.n(i))
        need(
            L[: i - 1] == "c" * (i - 1) and L[i - 1] != "c" and all(w[x - 1] in "ac" for x in I),
            "times",
            "first c-time",
        )
        for blocks in ways(w, split, by):
            m.count("patterns")
            two = block_of(blocks, 2)
            if 4 not in two:
                v = swapped(w, split, two)
                need((v[1], v[3], v[2]) == ("d", "b", "c"), "claim", "2, 3, 4")
                M = m.labels(v, k)
                start = M[0]
                x = walk_to(start, M, start)
                need(x, "claim", "s = n1 makes step 1 free")
                y1, y2 = {"b": "cd", "c": "bd", "d": "bc"}[start]
                put(v, x, y1, y2, "a")
                m.count("c-word, 2 and 4 apart")
            elif P not in two:
                v = swapped(w, split, block_of(blocks, P))
                x = walk_to("b", m.labels(v, k), "b")
                need(x, "claim", "step i is free")
                put(v, x, "c", "d", "a")
                m.count("c-word, P apart")
            else:
                need(alone(blocks, I, by), "block", "I")
                v = swapped(w, split, I)
                tail = walk_to(walk[i - 1], L[i:], "d")
                need(tail, "claim", "the two walks")
                x = "".join(exchange(t, bd) for t in walk[:i]) + tail
                need(x[0] == "d", "claim", "s")
                put(v, x, "c", "a", "d")
                m.count("c-word, 2, 4, P together")

    kinds = closed_places(k)
    for w in a_words:
        L = m.labels(w, k)
        settled = False
        for v0 in (w, rename_cd(w)):    # the second time: the split ad | bc, with the names c and d exchanged
            M = m.labels(v0, k)
            if label_places(M, "c") in kinds or (d % 2 == 1 and set(M) == {"c"}):
                continue
            for blocks in ways(v0, split, by):
                m.count("patterns")
                two = block_of(blocks, 2)
                if 4 in two:
                    need(alone(blocks, {3}, by), "block", "3")
                    v = swapped(v0, split, {3})
                    need(
                        v[2] == "c" and m.labels(v, k) == M and "c" + M not in m.failed,
                        "claim",
                        "no c-word that is settled",
                    )
                    m.count("a-word, 2 and 4 together")
                else:
                    v = swapped(v0, split, two)
                    N = m.labels(v, k)
                    need(label_places(N, "c") == label_places(M, "c"), "claim", "labels c have moved")
                    x = walk_to("c", N, "c")
                    need(x, "claim", "places of c")
                    put(v, x, "b", "d", "c")
                    m.count("a-word, 2 and 4 apart")
            settled = True
            break
        if not settled:
            m.leave(w, "a" + L)
    return m


# --------------------------------------------------------------------------
# Theorem D
# --------------------------------------------------------------------------

def member_d(units) -> Member:
    """Rim u, w, f = x0, x1, ..., x_e; z behind uw, z2 behind uz. Ring q, b0, n1, ..., t, p, g, q2, y."""
    e = sum(units)
    ring, sees, label, shared = along_units(units, "b0", "t")
    rows = {"h": [f"x{j}" for j in range(e, -1, -1)] + ["w", "u"],
            "u": ["h", "w", "z", "z2", "g", "p", "t", f"x{e}"],
            "w": ["h", "x0", "q", "z", "u"],
            "x0": ["h", "x1", "b0", "q", "w"],
            "z": ["u", "w", "q", "y", "z2"],
            "z2": ["u", "z", "y", "q2", "g"]}
    rows.update(rim_rows(sees, "x0", "u", e))
    c, at = named_completion(rows, ["q", "b0"] + ring + ["p", "g", "q2", "y"])
    return Member(tuple(units), e + 3, e, c, at, label, shared)


def bad_labels(e: int) -> set[str]:
    """Called bad in Theorem D: force c to c, or d to d, or labels c at the same places as in a word forcing d to b."""
    words = ["".join(L) for L in product("bcd", repeat=e)]
    places = {label_places(L, "c") for L in words if forced_to("d", L, "b")}
    return {L for L in words if forced_to("c", L, "c") or forced_to("d", L, "d") or label_places(L, "c") in places}


def theorem_d(units, by=pattern_classes) -> Member:
    """m.failed lists the words of the two kinds of the theorem, as the colour of y followed by the labels."""
    m = member_d(units)
    r, e = m.r, m.last
    q, t, p, g, q2, y = 1, r - 4, r - 3, r - 2, r - 1, r
    B = list(range(2, r - 3, 2))
    need(
        r == 2 * len(units) + 6 and [m.at[k] for k in ("q", "t", "p", "g", "q2", "y")] == [q, t, p, g, q2, y],
        "member",
        "ring",
    )
    js = sorted(j for j, v in m.shared.items() if v[0] != "n")
    need([m.s(j) for j in js] == B and all(m.n(j) % 2 for j in m.label), "member", "B")

    # safety
    X = lambda j: m.x(j) if j <= e else m.at["u"]
    for i, j in combinations(js, 2):
        middle = [X(i + 1)] if j - i == 1 else [X(i + 1), X(i + 2)] if j - i == 2 else [X(i + 1), "h", X(j + 1)]
        shown(m, "C4", m.s(i), *middle, m.s(j))
    for j in js:
        shown(m, "C4", m.s(j), *([] if j == e else [X(e)] if j == e - 1 else [X(j), "h"]), "u", "g")
    shown(m, "C4", "q", "z", "z2", "q2")
    for j in js:
        if j == 0:
            common(m, q, m.s(0))
        else:
            shown(m, "C3", "q", *(["z", "u"] if j == e else ["w", "h", X(j + 1)]), m.s(j))
        shown(m, "C3", "q2", "z2", "u", *([] if j == e else [X(e)] if j == e - 1 else ["h", X(j + 1)]), m.s(j))
    shown(m, "C3", "q", "z", "z2", "g")
    common(m, q2, g)
    merge = [B + [g], [q, q2]]
    merge_is_safe(m, merge)

    def put(w: str, x: str, u: str, w_: str, z: str, z2: str) -> None:
        m.coloured(w, x, h="a", u=u, w=w_, z=z, z2=z2)

    def first_rule(w: str) -> None:
        """p is not b, y = a: two starts."""
        L = m.labels(w, e)
        x = walk_to("c", L, "b") or walk_to("d", L, "b")
        need(x, "rule", "two starts")
        put(w, x, "b", exchange(x[0], "cd"), x[0], exchange(x[0], "cd"))

    split = "ac|bd"
    extends = Extension(m.c)
    t_words = []
    for raw in constant_words(r, merge):
        names = {raw[1]: "a", raw[0]: "b"}
        for x in raw[y - 1] + raw:
            names.setdefault(x, "c" if "c" not in names.values() else "d")
        w = "".join(names[x] for x in raw)
        m.count("constant")
        L = m.labels(w, e)
        need(w[y - 1] in "ac" and w[p - 1] in "bcd", "rule", "y, p")
        if w[p - 1] != "b":
            if w[y - 1] == "a":
                first_rule(w)
            else:
                x = walk_to("c", L, "b") or walk_to("d", L, "b")
                need(x, "rule", "two starts")
                put(w, x, "b", exchange(x[0], "cd"), "a", "d")
        elif w[y - 1] == "a":
            need(not extends(w), "remark", "a T-word extends")
            m.count("T-words")
            t_words.append(w)
        elif not forced_to("c", L, "c"):
            put(w, walk_to("c", L, "c"), "c", "d", "a", "d")
        else:
            m.count("C-words left")
            m.count("C-words left that extend with another hub colour", int(extends(w)))
            m.leave(w, "c" + L)

    bad = bad_labels(e)
    for w in t_words:
        settled = False
        for v0 in (w, rename_cd(w)):    # the second time: the split ad | bc, with the names c and d exchanged
            M = m.labels(v0, e)
            if M in bad:
                continue
            for blocks in ways(v0, split, by):
                m.count("patterns")
                D = block_of(blocks, p)
                if q not in D and q2 not in D:
                    v = swapped(v0, split, D)
                    need((v[p - 1], v[q - 1], v[q2 - 1], v[y - 1]) == ("d", "b", "b", "a"), "claim", "first case")
                    first_rule(v)
                    m.count("p alone")
                elif q in D and q2 in D:
                    need(alone(blocks, {y}, by), "block", "y")
                    v = swapped(v0, split, {y})
                    need(m.labels(v, e) == M, "claim", "labels")
                    x = walk_to("c", M, "c")
                    need(x, "claim", "c to c")
                    put(v, x, "c", "d", "a", "d")
                    m.count("p with q and q2")
                elif q2 in D:
                    v = swapped(v0, split, D)
                    need((v[p - 1], v[q2 - 1], v[q - 1]) == ("d", "d", "b"), "claim", "third case")
                    x = walk_to("d", m.labels(v, e), "b")
                    need(x, "claim", "d to b")
                    put(v, x, "b", "c", "d", "c")
                    m.count("p with q2")
                else:
                    need(alone(blocks, {q2}, by) and alone(blocks, {g, y}, by), "block", "q2 and g, y")
                    v = swapped(v0, split, {g, q2, y})
                    x = walk_to("d", M, "d")
                    need(x and m.labels(v, e) == M, "claim", "d to d")
                    put(v, x, "d", "c", "a", "b")
                    m.count("p with q")
            settled = True
            break
        if not settled:
            m.leave(w, "a" + m.labels(w, e))
    need({x[1:] for x in m.failed if x[0] == "a"} <= {L for L in bad if rename_cd(L) in bad}, "theorem", "bad labels")
    return m
