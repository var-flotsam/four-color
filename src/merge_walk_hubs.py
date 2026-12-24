"""Theorems E, F, G of the draft L011, gone through step by step for one member of a family at a time.

Used by src/check_hubs.py. The way of working is that of src/merge_walk_families.py: for a member (given by its row of
units: 1 a six, 2 a pair of neighbouring fives) the program builds the free completion with the names of the draft, and
follows the text for every constant colouring and every pattern (or, with by=divisions, every division of the arcs into
classes, section 9 of the draft L010).

What the text says in formulas (paths with the vertices counted on their sides, rules, names of the colours, colours of
the front) stands in E, F and G below as it is printed. The steps use these formulas, and src/check_hubs.py looks for
them in the draft, so a formula that is wrong here or there is noticed.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from itertools import combinations, product

from .merge_walk import (Extension, along_units, block_of, common_neighbour, constant_words, exchange, forced,
                         forced_to, named_completion, need, path_shows, pattern_classes, rename_cd, standard, swapped,
                         third, walk_to, ways)
from .merge_walk_families import Member, alone, closed_places, label_places, merge_is_safe, rest, rim_rows


@dataclass(frozen=True)
class Text:
    """The formulas of one theorem. A path is given as (path, what is counted on its two sides)."""
    first: str                          # the name of the front vertex before x1; its colour is the start of the walks
    row: str                            # the hypothesis on the row
    degree: str
    paths: dict
    rule: str
    condition: str = ""
    names: dict = field(default_factory=dict)       # state -> how the colours are named
    splits: dict = field(default_factory=dict)
    cases: dict = field(default_factory=dict)       # state (and step) -> the question
    colours: dict = field(default_factory=dict)     # state (and step), case -> colours of the front
    triples: dict = field(default_factory=dict)


# the paths for two vertices v, v′ of the block, shared by R_i, R_{i+1} and by R_j, R_{j+1}, i < j
RIM = {
    1: ("v, R_{i+1}, v′", "h; the middle ring vertex of R_{i+1}"),
    2: ("v, R_{i+1}, R_{i+2}, v′", "h; the ring vertex shared by R_{i+1} and R_{i+2}"),
    3: ("v, R_i, h, R_j, v′", "the rim vertices between R_i and R_j; the other rim vertices"),
}

E = Text(
    first="f", row="m is odd", degree="d = m + 3",
    paths={"o t": ("t, g, k, f, o", "h, x1; y, z"), "u t": ("t, g, u", "h; ring vertex p"),
           "u o": ("u, y, z, o", "k; ring vertex s"), "u last": ("u, g, x_m, v", "h; ring vertex t"),
           "u v": ("u, g, h, x_j, v", "x_{j+1}, x_m; k, y")},
    rule="y = e, z = q, k = s, g = q, f = e",
    condition="p ≠ q and the walk from e along n1, …, n_m is not forced to q",
    names={"e": "p = b, q = c, s = d, e = b", "q": "p = q = b, s = c, e = d", "s": "p = b, q = c, s = b, e = d"},
    splits={"e": "ab | cd", "q": "ac | bd", "s": "ad | bc"},
    cases={"e": "q ~ Q", "q": "p ~ q", "s": "p ~ q"},
    colours={"e": "h = a, y = a, g = d, f = d", "q": "h = a, y = a, g = d", "s": "h = a, y = a, g = c"},
    triples={"q": "(b, c, d), (d, b, c) or (d, c, b)", "s": "(c, b, d), (c, d, b) or (d, b, c)"},
)

F = Text(
    first="s", row="m = 5 and let the row contain a pair which is not x2x3", degree="d = m + 1",
    paths={"6 v": ("v′, R_m, R_{m+1}, v", "h; ring vertex 1"), "1 v": ("v′, R_0, R_1, v", "h; ring vertex 6"),
           "6 1": ("6, s, 1", "h; y1"), "2 4": ("2, y3, 4", "y1; ring vertex 3"),
           "1 4": ("1, y1, y3, 4", "s; ring vertex 2"), "6 2": ("6, y2, y3, 2", "s; ring vertex 4"),
           "2 v": ("2, y1, s, h, x_j, v", "y2, y3; x_{j+1}, ring vertex 1"),
           "4 v": ("4, y2, s, h, x_{j+1}, v", "y1, y3; x_j, ring vertex 6")},
    rule="h = a, y3 = a, s = b",
    condition="the walk from b along n1, …, n_m is not forced to b",
    splits={"d": "ac | bd", "c": "ab | cd", "a1": "ac | bd", "a2": "ab | cd"},
    cases={"d": "2 ~ P", "c": "3 ~ 5", "a1": "2 ~ 4", "a2": "5 ~ P"},
    colours={"d apart": "h = y3 = a, y2 = c, y1 = b, s = d", "d": "h = a, y2 = a, y3 = d, y1 = c, s = d",
             "c": "h = a, y2 = b, y3 = d, y1 = c, s = d", "a1 apart": "h = a, y3 = c, y2 = d, y1 = b, s = c",
             "a2": "h = a, y2 = a"},
)

G = Text(
    first="f", row="m is even", degree="d = m + 2",
    paths={"o t": ("t, g, f, o", "h; w"), "u t": ("t, g, u", "h; ring vertex p"), "u o": ("u, g, f, o", "h; w"),
           "u last": ("u, g, x_m, v", "h; ring vertex t"), "u v": ("u, g, h, x_j, v", "x_{j+1}, x_m; f, w")},
    rule="z = e, w = q, g = s, f = e",
    condition="p ≠ s and the walk from e along n1, …, n_m is not forced to s",
    names={"e": "p = b, q = c, s = d, e = b", "q": "p = q = b, s = c, e = d", "s": "p = b, q = c, s = b, e = d"},
    splits={"e": "ab | cd", "q": "ac | bd", "s": "ad | bc", "s2": "ab | cd"},
    cases={"e": "q ~ Q", "q": "p ~ q", "s": "p ~ q", "s2": "q ~ Q"},
    colours={"e": "h = a, z = a, g = c, w = b, f = d", "q": "h = a, z = a, g = d, w = b, f = c",
             "s": "h = a, z = a, g = c, w = d, f = b", "s2": "h = a, z = a, g = d, w = c, f = b"},
)
PARITY = {"m is odd": 1, "m is even": 0}


# --------------------------------------------------------------------------
# reading the formulas
# --------------------------------------------------------------------------

def equations(text: str) -> dict[str, str]:
    """'h = y3 = a, s = d' -> {'h': 'a', 'y3': 'a', 's': 'd'}"""
    out = {}
    for piece in text.split(", "):
        *names, value = piece.split(" = ")
        out |= dict.fromkeys(names, value)
    return out


def split_of(text: str) -> str:
    return text.replace(" ", "")


def triples_of(text: str) -> list[tuple[str, ...]]:
    return re.findall(r"\((\w), (\w), (\w)\)", text)


def shown(m: Member, kind: str, path: tuple[str, str], **env) -> None:
    """C3 or C4 for a path of the text, counting on its sides only the vertices that the text names."""
    def vertices(text: str) -> list[int]:
        if not text:
            return []
        if text in env:
            return env[text] if isinstance(env[text], list) else [env[text]]
        if ", " in text:
            return [x for part in text.split(", ") for x in vertices(part)]
        name = text.removeprefix("ring vertex ")
        need(name in m.at and (name == text or m.at[name] <= m.r), "safety", f"{text} is not a name")
        return [m.at[name]]

    line = [vertices(x)[0] for x in path[0].split(", ")]
    sides = [vertices(x) for x in path[1].split("; ")]
    need(path_shows(m.c, line, kind, sides), "safety", f"{kind} fails for {path}")
    m.paths.append((kind, line, sides))
    m.count("safety pairs")


def common(m: Member, y: str, z: str, x: str) -> None:
    need(common_neighbour(m.c, m.at[y], m.at[z]) and {m.at[y], m.at[z]} <= set(m.c.adj[m.at[x]]), "safety", (y, z, x))
    m.paths.append(("C1", [m.at[y], m.at[x], m.at[z]], []))
    m.count("safety pairs")


def rename(raw: str, named: dict[int, str]) -> str:
    """The word with the colours renamed so that the positions given get the letters given; what is left over gets the
    other letters."""
    to: dict[str, str] = {}
    for i, x in named.items():
        need(to.setdefault(raw[i - 1], x) == x, "rule", f"names in {raw}")
    need(len(set(to.values())) == len(to), "rule", f"names in {raw}")
    for x in raw:
        if x not in to:
            to[x] = next(y for y in "abcd" if y not in to.values())
    return "".join(to[x] for x in raw)


def complete_with(m: Member, word: str, **allowed) -> bool:
    """Is there a colouring of K that extends the word and gives each vertex named one of the colours allowed?"""
    c = m.c
    free = {v: set("abcd") - {word[y - 1] for y in c.adj[v] if y <= c.r} for v in range(c.r + 1, c.n + 1)}
    for name, colours in allowed.items():
        free[m.at[name]] &= set(colours)
    col: dict[int, str] = {}

    def go() -> bool:
        todo = [v for v in free if v not in col]
        if not todo:
            return True
        left = {v: free[v] - {col.get(y) for y in c.adj[v]} for v in todo}
        v = min(todo, key=lambda x: len(left[x]))
        for q in left[v]:
            col[v] = q
            if go():
                return True
            del col[v]
        return False

    return go()


def front_colourings(m: Member, word: str, names: str, hub: str) -> list[dict[str, str]]:
    """All colourings of the front vertices named that fit the ring, each other and the hub coloured `hub`."""
    out: list[dict[str, str]] = [{}]
    for name in names.split():
        row = set(m.c.adj[m.at[name]])
        seen = {word[y - 1] for y in row if y <= m.r} | ({hub} if m.at["h"] in row else set())
        out = [old | {name: x} for old in out for x in "abcd"
               if x not in seen and all(old[y] != x for y in old if m.at[y] in row)]
    return out


# --------------------------------------------------------------------------
# what the three theorems share
# --------------------------------------------------------------------------

@dataclass
class Case:
    """A member, its merge, and the words settled so far (in standard form)."""
    m: Member
    text: Text
    B: list[int]                                    # the block with the vertices shared by the row
    R: list[int]                                    # the rim: R[0] before x1, then x1, ..., x_m, then the rest
    settled: set = field(default_factory=set)

    @property
    def k(self) -> int:
        """The number m of the text."""
        return self.m.last

    def labels(self, word: str) -> str:
        return self.m.labels(word, self.k)

    def pos(self, name: str) -> int:
        return self.m.at[name]

    def put(self, word: str, walk: str, colours: dict[str, str]) -> None:
        """The colouring with the colours of the front and the walk, whose first member is the front vertex before
        x1."""
        colours = dict(colours)
        need(colours.pop(self.text.first, walk[0]) == walk[0], "claim", f"start of the walk {walk} for {word}")
        self.m.coloured(word, walk, **colours)

    def alone(self, word: str, block, by, places) -> bool:
        """Is what the text calls a block one? (With divisions: is it a union of classes?)"""
        return alone(block, places, by)


def interval(first: int, last: int) -> frozenset[int]:
    return rest(first, last + 1)


def check_row(case: Case, hub_rest: int) -> None:
    """The row: each x_j sees one ring vertex outside the block, and only the block between; the block is made of the
    vertices shared; RSST's conditions as far as the draft names them; the only edges between ring vertices are those of
    the ring."""
    m, c = case.m, case.m.c
    X = [m.x(j) for j in range(1, case.k + 1)]
    need(m.r >= 6 and len(c.adj[m.at["h"]]) == m.d == case.k + hub_rest >= 5, "member", "ring size, hub degree")
    need(set(c.adj[m.at["h"]]) == set(case.R) and len(case.R) == m.d, "member", "rim")
    for j, x in enumerate(X, 1):
        need([y for y in c.adj[x] if y <= m.r and y not in case.B] == [m.n(j)], "member", f"x{j} sees one label")
        need({y for y in c.adj[x] if y > m.r} == {m.at["h"], case.R[j - 1], case.R[(j + 1) % m.d]}, "member", f"x{j}")
    for i in range(1, m.r + 1):
        need({y for y in c.adj[i] if y <= m.r} == {i % m.r + 1, (i - 2) % m.r + 1}, "member", "ring edges")
    inner = set(range(m.r + 1, c.n + 1))
    for v in inner:
        inside = set(c.adj[v]) & inner
        need(inside == set(c.adj[v]) or len(inside) < len(c.adj[v]), "member", "degree")
        left, parts = inner - {v}, 0
        while left:
            todo, parts = [left.pop()], parts + 1
            while todo:
                for y in c.adj[todo.pop()]:
                    if y in left:
                        left.remove(y)
                        todo.append(y)
        cut = case.text is F and v == m.at["x0"]
        need(parts == (2 if cut else 1) and (not cut or (len(inside), len(c.adj[v])) == (5, 7)), "member", "connected")


def rim_paths(case: Case, js, special) -> None:
    """C4 for the vertices shared by R_j, R_{j+1}, for the j given. special(i, j): a path of the text for this pair."""
    m, R = case.m, case.R
    for i, j in combinations(sorted(js), 2):
        v, w, g = m.s(i), m.s(j), j - i
        other = special(i, j)
        if other:
            shown(m, "C4", other, **{"v": v, "v′": w, "R_0": R[0], "R_1": R[1], "R_m": R[case.k],
                                     "R_{m+1}": R[(case.k + 1) % m.d]})
            continue
        env = {"v": v, "v′": w, "R_i": R[i], "R_{i+1}": R[i + 1], "R_j": R[j]}
        if g == 1:
            need(len(m.c.adj[R[i + 1]]) == 6, "member", "no six between")
            env["the middle ring vertex of R_{i+1}"] = m.n(i + 1)
        elif g == 2:
            both = [y for y in m.c.adj[R[i + 1]] if y <= m.r and y in m.c.adj[R[i + 2]]]
            need(len(both) == 1, "member", "shared vertex")
            env |= {"R_{i+2}": R[i + 2], "the ring vertex shared by R_{i+1} and R_{i+2}": both}
        else:
            between = R[i + 1:j]
            env |= {"the rim vertices between R_i and R_j": between,
                    "the other rim vertices": [x for x in R if x not in between and x not in (R[i], R[j])]}
        shown(m, "C4", RIM[min(g, 3)], **env)


def u_paths(case: Case, js) -> None:
    """C4 for u and the other vertices of the block, Theorems E and G."""
    m, k, paths = case.m, case.k, case.text.paths
    for j in js:
        key = "u o" if j == 0 else "u t" if j == k else "u last" if j == k - 1 else "u v"
        shown(m, "C4", paths[key], v=m.s(j), x_m=m.x(k), x_j=m.x(j), **{"x_{j+1}": m.x(min(j + 1, k))})


def shared_places(m: Member) -> list[int]:
    return sorted(j for j, v in m.shared.items() if v[0] != "n")


def last_place(case: Case, word: str, pair: str) -> int:
    """The number of the last label with a colour of `pair`, 0 if there is none."""
    return max((j for j, x in enumerate(case.labels(word), 1) if x in pair), default=0)


def stretch_i(case: Case, word: str, Q: int) -> frozenset[int]:
    """The positions between the label Q and q, all coloured a or b; x1, ..., x_(Q-1) see none of them."""
    m = case.m
    I = rest(m.n(Q) + 1, case.pos("q"))
    need(I and all(word[i - 1] in "ab" for i in I), "stretch", "I")
    need(all(not I & set(m.c.adj[m.x(j)]) for j in range(1, Q)), "stretch", "a vertex before x_Q sees I")
    sees = [y for y in m.c.adj[m.x(Q)] if y <= m.r]
    need(sorted("in" if y in I else "Q" if y == m.n(Q) else word[y - 1] for y in sees)
         == sorted(["in", "Q"] + ["a"] * (len(sees) - 2)), "stretch", "what x_Q sees")
    return I


def same_after_q(case: Case, word: str, new: str, walk: str, Q: int) -> str | None:
    """The parity fact in use: Q is kept, and if the walk from b is forced in the new word too, it has the old colours
    from x_Q on. Returns the forced walk."""
    L, M = case.labels(word), case.labels(new)
    need(M[Q - 1:] == L[Q - 1:], "claim", "Q and the labels after it are kept")
    need(all((x in "cd") == (y in "cd") for x, y in zip(L, M)), "claim", "places with label c or d")
    f = forced("b", M)
    need(f is None or f[Q:] == walk[Q:], "claim", "forced again: other colours from x_Q on")
    if f:
        case.m.count("forced again" + (", Q = m" if Q == case.k else ""))
    return f


def state(case: Case, word: str) -> str:
    p, q, s = (word[case.pos(x) - 1] for x in "pqs")
    return "q" if p == q else "s" if p == s else "e"


def named_state(case: Case, raw: str) -> tuple[str, str]:
    """The state of a constant colouring and the word with the colours named as in the text."""
    kind = state(case, raw)
    names = equations(case.text.names[kind])
    w = rename(raw, {case.B[0]: "a", **{case.pos(x): names[x] for x in "pqs"}})
    need(third(w[case.pos("q") - 1], w[case.pos("s") - 1]) == names["e"], "rule", "e")
    return kind, w


def check_rule(case: Case, raw: str, names: str) -> str | None:
    """The colouring rule of Theorems E and G for one constant colouring: the colours of the front are forced, and it
    extends with hub colour a exactly under the condition. Returns the name of its state if it does not."""
    m, text = case.m, case.text
    kind, w = named_state(case, raw)
    value = {x: w[case.pos(x) - 1] for x in "pqs"}
    value["e"] = third(value["q"], value["s"])
    hit = re.fullmatch(r"(\w) ≠ (\w) and the walk from (\w) along n1, …, n_m is not forced to (\w)", text.condition)
    need(hit, "rule", "condition")
    one, two, start, end = (value[x] for x in hit.groups())
    colours = {x: value[y] for x, y in equations(text.rule).items()}
    order = [x for x in names.split()]
    fronts = front_colourings(m, w, " ".join("x0" if x == text.first else x for x in order), "a")
    want = [{("x0" if x == text.first else x): colours[x] for x in order}] if one != two else []
    need(fronts == want, "rule", f"the front of {w} is not forced as said")
    walk = walk_to(start, case.labels(w), end) if one != two else None
    need((walk is None) == (one == two or forced_to(start, case.labels(w), end)), "walk")
    need(complete_with(m, w, h="a") == (walk is not None), "rule", f"{w}: extends with hub a")
    if walk is None:
        return kind
    case.put(w, walk, colours | {"h": "a"})
    case.settled.add(standard(raw))
    m.count("extend by the rule")
    return None


def goes_to(case: Case, word: str, new: str) -> bool:
    """The new word is constant on the block and was settled before. If it is one of the words left over (outside the
    hypotheses only), the old one is left over with it."""
    need(len({new[i - 1] for i in case.B}) == 1, "claim", f"{new} is not constant")
    if standard(new) in case.settled:
        return True
    need(standard(new) in {standard(x) for x in case.m.left}, "order", f"{word} leads to {new}, not settled before")
    return False


def finish(case: Case, w: str, right: bool, before: bool, short: str) -> None:
    """The word is settled if every case is right and leads only to words settled before. If a case itself fails, it is
    listed in m.failed; if it only leads to a word left over, it is left over too, but not listed."""
    if right and before:
        case.settled.add(standard(w))
    elif right:
        case.m.left.add(w)
        case.m.count("lead to a word left over")
    else:
        case.m.leave(w, short)


def swap_u(case: Case, w: str, split: str, by, blocks) -> str:
    """p ~ q: {u} is the only arc between them, so a block; the word after its swap."""
    u = case.pos("u")
    need(case.pos("p") + 1 == u == case.pos("q") - 1 and alone(blocks, {u}, by), "block", "u")
    return swapped(w, split, {u})


# --------------------------------------------------------------------------
# Theorem E
# --------------------------------------------------------------------------

def member_e(units) -> Case:
    """Rim f = x0, x1, ..., x_m, g, k; behind it y and z. Ring o, n1, ..., t, p, u, q, s."""
    k = sum(units)
    ring, sees, label, shared = along_units(units, "o", "t")
    rows = {"h": [f"x{j}" for j in range(k, -1, -1)] + ["k", "g"],
            "x0": ["h", "x1", "o", "z", "k"],
            "k": ["h", "x0", "z", "y", "g"],
            "g": ["h", "k", "y", "u", "p", "t", f"x{k}"],
            "y": ["g", "k", "z", "s", "q", "u"],
            "z": ["k", "x0", "o", "s", "y"]}
    rows.update(rim_rows(sees, "x0", "g", k))
    c, at = named_completion(rows, ["o"] + ring + ["p", "u", "q", "s"])
    m = Member(tuple(units), k + 3, k, c, at, label, shared)
    at["f"] = at["x0"]
    js = shared_places(m)
    case = Case(m, E, [m.s(j) for j in js] + [at["u"]], [m.x(j) for j in range(k + 1)] + [at["g"], at["k"]])
    need(m.r == 2 * len(units) + 5 and case.B == list(range(1, m.r - 1, 2)), "member", "B")
    check_row(case, 3)
    rim_paths(case, js, lambda i, j: E.paths["o t"] if (i, j) == (0, k) else None)
    u_paths(case, js)
    merge_is_safe(m, [case.B])
    return case


def theorem_e(units, by=pattern_classes) -> Member:
    """m.failed lists the labels (in state p = e, named as in the text) of the words that the cases do not settle."""
    case = member_e(units)
    m, k = case.m, case.k
    left = {"e": [], "q": [], "s": []}
    for raw in constant_words(m.r, [case.B]):
        m.count("constant")
        kind = check_rule(case, raw, "y z k g f")
        if kind:
            left[kind].append(named_state(case, raw)[1])

    split = split_of(E.splits["e"])
    colours = equations(E.colours["e"])
    for w in left["e"]:
        L = m.labels(w, k)
        walk = forced("b", L)
        need(walk and walk[-1] == "c", "claim", "state p = e: b is forced to c")
        Q = last_place(case, w, "cd")
        need(Q and set(L[Q:]) <= {"b"} and walk[Q] == third("b", L[Q - 1]), "claim", "Q")
        m.count("state p = e")
        good = True
        for blocks in ways(w, split, by):
            m.count("patterns")
            D = block_of(blocks, case.pos("q"))
            need(case.pos("s") in D, "arcs", "q and s are one arc")
            if m.n(Q) not in D:
                v = swapped(w, split, D)
                need([v[case.pos(x) - 1] for x in "opqs"] == list("abdc"), "claim", "q = d, s = c")
                same_after_q(case, w, v, walk, Q)
                x = walk_to("b", m.labels(v, k), "d")
                need(x, "claim", "the new walk does not end in d")
                case.put(v, x, {"h": "a", "y": "b", "z": "d", "k": "c", "g": "d", "f": "b"})
                m.count("p = e, q and Q apart")
                continue
            I = stretch_i(case, w, Q)
            need(alone(blocks, I, by), "block", "I")
            v = swapped(w, split, I)
            head = walk_to("d", L[:Q - 1], walk[Q])
            if head is None:
                need(k % 2 == 0 and Q % 2 == 1 and set(L[:Q]) == {"c"}, "claim", "p = e, q ~ Q")
                good = False
                continue
            for z, k_ in ("bc", "cb"):
                case.put(v, head + walk[Q:], colours | {"z": z, "k": k_})
            m.count("p = e, q and Q together")
        finish(case, w, good, True, L)

    for kind, end, other in (("q", "d", "e"), ("s", "c", "q")):
        split = split_of(E.splits[kind])
        colours = equations(E.colours[kind])
        need(colours["g"] == end, "claim", "g")
        for w in left[kind]:
            m.count(f"state p = {kind}")
            good = True
            for blocks in ways(w, split, by):
                m.count("patterns")
                D = block_of(blocks, case.pos("p"))
                if case.pos("q") in D:
                    v = swap_u(case, w, split, by, blocks)
                    fits = [(x["z"], x["k"], x["x0"]) for x in front_colourings(m, v, "y g z k x0", "a")
                            if all(x[y] == q for y, q in colours.items() if y != "h")]
                    need(sorted(fits) == sorted(triples_of(E.triples[kind])), "claim", f"(z, k, f) can be {fits}")
                    some = 0
                    for z, k_, f in triples_of(E.triples[kind]):
                        x = walk_to(f, m.labels(v, k), end)
                        front = colours | {"z": z, "k": k_}
                        need(complete_with(m, v, x0=f, **front) == (x is not None), "claim", (z, k_, f))
                        if x:
                            case.put(v, x, front)
                            some += 1
                    need(some and len({t[2] for t in triples_of(E.triples[kind])}) >= 2, "claim", "f has two colours")
                    m.count(f"p = {kind}, p and q together")
                else:
                    v = swapped(w, split, D)
                    need(case.pos("s") not in D and state(case, v) == other, "claim", f"state p = {other}")
                    good &= goes_to(case, w, v)
                    m.count(f"p = {kind}, p and q apart")
            finish(case, w, True, good, "")
    need(k % 2 == PARITY[E.row] and not m.left or k % 2 != PARITY[E.row], "theorem", "a word is left over for m odd")
    if k % 2 == 0:                      # the form stated in the draft: every word of that form that the row allows
        form = {"c" * n + "b" * (k - n) for n in range(1, k, 2) if n in m.shared}
        need(set(m.failed) == form, "theorem", f"left over: {sorted(m.failed)}")
        need(bool(form) == (1 in units) and bool(form) == bool(m.left), "theorem", "rows of pairs only")
    return m


# --------------------------------------------------------------------------
# Theorem F
# --------------------------------------------------------------------------

def member_f(units) -> Case:
    """Rim s = x0, x1, ..., x_m; behind s the vertices y1, y2, y3. Ring 1, ..., 6, n1, ..., n_m."""
    k = sum(units)
    ring, sees, label, shared = along_units(units, "6", "1")
    rows = {"h": [f"x{j}" for j in range(k, -1, -1)],
            "x0": ["h", "x1", "6", "y2", "y1", "1", f"x{k}"],
            "y1": ["x0", "y2", "y3", "2", "1"],
            "y2": ["x0", "6", "5", "4", "y3", "y1"],
            "y3": ["y1", "y2", "4", "3", "2"]}
    rows.update(rim_rows(sees, "x0", "x0", k))
    c, at = named_completion(rows, [str(i) for i in range(1, 7)] + ring[:-1])
    m = Member(tuple(units), k + 1, k, c, at, label, shared)
    at["s"] = at["x0"]
    js = shared_places(m)
    case = Case(m, F, sorted(m.s(j) for j in js), [m.x(j) for j in range(k + 1)])
    need(m.r == 2 * len(units) + 5 and [at[str(i)] for i in range(1, 7)] == list(range(1, 7)), "member", "ring")
    need(case.B == [1] + list(range(6, m.r, 2)), "member", "A")
    check_row(case, 1)
    paths = F.paths

    def special(i, j):
        if j - i == k:
            return paths["6 1"]
        if j - i == k - 1:              # v is 6 or v′ is 1
            return paths["6 v"] if i == 0 else paths["1 v"]
        return None

    rim_paths(case, js, special)
    shown(m, "C4", paths["2 4"])
    common(m, "1", "2", "y1")
    common(m, "4", "6", "y2")
    shown(m, "C3", paths["1 4"])
    shown(m, "C3", paths["6 2"])
    for j in js:
        if 0 < j < k:
            for key in ("2 v", "4 v"):
                shown(m, "C3", paths[key], v=m.s(j), x_j=m.x(j), **{"x_{j+1}": m.x(j + 1)})
    merge_is_safe(m, [case.B, [2, 4]])
    return case


def good_row(units) -> bool:
    """The hypothesis of Theorem F: five rim vertices and a pair other than x2, x3."""
    start = [1 + sum(units[:i]) for i in range(len(units))]
    return sum(units) == 5 and any(u == 2 and s != 2 for u, s in zip(units, start))


def two_sentences(units, L: str) -> str:
    """The proof of the two sentences of Theorem F, case by case, for the labels L of an a-word. Returns the case."""
    n, x = " " + L, {}
    places = label_places(L, "c")
    need(good_row(units) and places in {(2, 3, 4), (4,), (2,)}, "sentences", "hypothesis")
    pieces, j = [], 1
    for u in units:
        pieces.append(tuple(range(j, j + u)))
        j += u
    need(all(len({n[a] for a in q}) == 1 for q in pieces), "sentences", "a pair has one label")
    i = next(j for j in range(1, 6) if n[j] in "cd")
    x[i] = third("b", n[i])
    for j in range(i - 1, -1, -1):
        x[j] = third("b", x[j + 1])
    s, free = x[0], None
    need(s == (x[i] if i % 2 == 0 else n[i]), "sentences", "the colour of s")
    for j in range(i + 1, 6):
        if x[j - 1] == n[j]:
            free = j
            break
        x[j] = third(n[j], x[j - 1])

    if n[1] == "d":
        name = "n1 = d"
        need((i, x[1], s) == (1, "c", "d"), "sentences", name)
        if n[2] == "c":
            need(free == 2, "sentences", name)
        elif n[2] != n[3]:
            need(places == (4,) and free == 3 and x[2] == n[3], "sentences", name)
        else:
            need(places == (4,) and free == 4 and x[3] == "c", "sentences", name)
    elif n[2] == "c":
        name = "n1 = b, n2 = c"
        need((i, x[2], s) == (2, "d", "d") and places != (4,), "sentences", name)
        if places == (2, 3, 4):
            need(x[3] == "b" and x[4] == "d" and (free == 5 if n[5] == "d" else x[5] == "c"), "sentences", name)
        elif n[3] == "d":
            need(free == 3, "sentences", name)
        else:
            need(x[3] == "c" and x[4] == third("c", n[4]) and (free == 5 or x[5] == "c"), "sentences", name)
    else:
        name = "n1 = n2 = b"
        need(n[2] == "b", "sentences", "n1 = b, n2 = d does not occur")
        need(places == (4,), "sentences", name)
        if n[3] == "d":
            need(x[3] == "c" and free == 4, "sentences", name)
        else:
            need((i, x[4], s) == (4, "d", "d") and (free == 5 or x[5] == "c"), "sentences", name)
    need(free or x[5] != s, "sentences", "sentence 1")

    # sentence 2: any of the other labels c, d may be exchanged, a pair as one, but not P
    others = [q for q in pieces if i not in q and n[q[0]] in "cd"]
    for size in range(len(others) + 1):
        for some in combinations(others, size):
            changed = {a for q in some for a in q}
            new = tuple(j for j in range(1, 6) if n[j] in "cd" and (n[j] == "d") != (j in changed))
            if name == "n1 = d":
                right = 1 in new
            elif name == "n1 = b, n2 = c":
                right = 2 not in new and new != (4,)
            else:
                right = 2 not in new and (3 in new if n[3] == "d" else 4 not in new)
            need(right and new not in closed_places(5), "sentences", "sentence 2")
    return name


def theorem_f(units, by=pattern_classes) -> Member:
    """m.failed lists the words for which a case itself fails: the colours of 3 and 5, then the labels."""
    case = member_f(units)
    m, r, k = case.m, case.m.r, case.k
    extends = Extension(m.c)
    words = {"d": [], "c": [], "a": []}
    for raw in constant_words(r, [case.B, [2, 4]]):
        m.count("constant")
        w = rename(raw, {1: "a", 2: "b", **({3: "c"} if raw[2] != raw[0] else {5: "c"})})
        L = m.labels(w, k)
        need(w[4] not in "ab" and w[2] in "ac", "rule", "3 and 5")
        if w[2] == "a":
            for y in ("y1", "y2", "y3"):
                need({"a", "b"} <= {w[i - 1] for i in m.c.adj[m.at[y]] if i <= r}, "rule", f"{y} sees a and b")
                need(all(m.at[x] in m.c.adj[m.at[y]] for x in ("y1", "y2", "y3") if x != y), "rule", "a triangle")
            need(not extends(w), "rule", "an a-word extends")
            m.count("a-words")
            words["a"].append(w)
            continue
        m.count("c-words")
        x = walk_to("b", L, "b")
        need(("the walk from b along n1, …, n_m is not forced to b" == F.condition) and
             (x is None) == forced_to("b", L, "b"), "rule", "condition")
        need(complete_with(m, w, h="a") == (x is not None), "rule", f"{w}: extends with hub a")
        if x:
            y2 = "d" if w[4] == "c" else "c"
            case.put(w, x, equations(F.rule) | {"y2": y2, "y1": exchange(y2, "cd")})
            case.settled.add(standard(w))
            m.count("extend by the rule")
        else:
            words[w[4]].append(w)

    # c-words with 5 = d
    split = split_of(F.splits["d"])
    for w in words["d"]:
        L = m.labels(w, k)
        walk = forced("b", L)
        i = walk.find("c")
        if i < 0:
            need(k % 2 == 0 and set(L) == {"c"}, "times", "the walk does not pass c")
            m.leave(w, "cd" + L)
            continue
        P = m.n(i)
        need(set(L[:i - 1]) <= {"c"} and L[i - 1] in "bd" and walk[i - 1] == exchange(L[i - 1], "bd") and i < k, "times")
        X, Y, Z = frozenset({3}), frozenset({4, 5}), rest(6, P)
        need(all(w[j - 1] in "ac" for j in X | Z) and all(w[j - 1] in "bd" for j in Y), "arcs", "X, Y, Z")
        for blocks in ways(w, split, by):
            m.count("patterns")
            D = block_of(blocks, 2)
            if P not in D:
                v = swapped(w, split, D)
                need((v[1], v[3], v[4]) == (("d", "b", "d") if 4 not in D else ("d", "d", "b")), "claim", "2, 4, 5")
                M = m.labels(v, k)
                need(M[:i] == L[:i] and exchange(walk[i - 1], "bd") == M[i - 1], "claim", "step i is free")
                x = walk_to("d", M, "d")
                need(x, "claim", "the walk from d")
                case.put(v, x, equations(F.colours["d apart"]))
                m.count("5 = d, 2 and P apart")
                continue
            if 4 in D:
                need(alone(blocks, X, by) and alone(blocks, Z, by), "block", "X, Z")
            else:
                need(alone(blocks, Y, by) and alone(blocks, X | Z, by), "block", "X and Z")
            U = block_of(blocks, 6)
            need(U in (Z, X | Z), "block", "the block of 6")
            v = swapped(w, split, U)
            beta = walk[i - 1]
            tail = walk_to(beta, L[i:], "d")
            need(tail and m.labels(v, k)[i - 1:] == L[i - 1:], "claim", "the walk from beta")
            case.put(v, "".join(exchange(q, "bd") for q in walk[:i]) + tail, equations(F.colours["d"]))
            m.count("5 = d, 2 and P together")
        case.settled.add(standard(w))

    # c-words with 5 = c
    split = split_of(F.splits["c"])
    for w in words["c"]:
        L = m.labels(w, k)
        good = before = True
        for blocks in ways(w, split, by):
            m.count("patterns")
            D = block_of(blocks, 3)
            if 5 in D:
                need(alone(blocks, {4}, by), "block", "4")
                v = swapped(w, split, {4})
                x = walk_to("d", L, "d")
                if x is None:
                    need(k % 2 == 0 and set(L) == {"c"}, "claim", "5 = c, 3 ~ 5")
                    good = False
                    continue
                case.put(v, x, equations(F.colours["c"]))
                m.count("5 = c, 3 and 5 together")
            else:
                v = rename_cd(swapped(w, split, D))
                need((v[2], v[4]) == ("c", "d"), "claim", "a c-word with 5 = d")
                before &= goes_to(case, w, v)
                m.count("5 = c, 3 and 5 apart")
        finish(case, w, good, before, "cc" + L)

    # a-words
    kinds = closed_places(k)
    need(k != 5 or kinds == {(2, 3, 4), (4,), (2,)}, "label words", "places of c")
    second = []
    for w in words["a"]:
        L = m.labels(w, k)
        if label_places(L, "c") in kinds:
            second.append(w)
            continue
        good = True
        for blocks in ways(w, split_of(F.splits["a1"]), by):
            m.count("patterns")
            D = block_of(blocks, 2)
            if 4 in D:
                need(alone(blocks, {3}, by), "block", "3")
                v = swapped(w, split_of(F.splits["a1"]), {3})
                need((v[2], v[4]) == ("c", "c"), "claim", "a c-word with 5 = c")
                good &= goes_to(case, w, v)
                m.count("a-word, 2 and 4 together")
            else:
                v = swapped(w, split_of(F.splits["a1"]), D)
                M = m.labels(v, k)
                need(v[1:5] == "dabc" and label_places(M, "c") == label_places(L, "c"), "claim", "2, 3, 4, 5, labels c")
                x = walk_to("c", M, "c")
                need(x, "claim", "places of c")
                case.put(v, x, equations(F.colours["a1 apart"]))
                m.count("a-word, 2 and 4 apart")
        finish(case, w, True, good, "")
    split = split_of(F.splits["a2"])
    ready = set(case.settled)               # the second step leads only to a-words settled by the first
    for w in second:
        L = m.labels(w, k)
        m.count("a-words for the second step")
        if good_row(units):
            m.count("sentences: " + two_sentences(units, L))
        i = next((j for j, x in enumerate(L, 1) if x in "cd"), 0)
        good = bool(i)
        for blocks in ways(w, split, by) if i else ():
            m.count("patterns")
            P, D = m.n(i), block_of(blocks, 5)
            if P in D:
                Z = rest(6, P)
                need(all(w[j - 1] in "ab" for j in Z) and alone(blocks, Z, by), "block", "Z")
                v = swapped(w, split, Z)
                head = [third("b", L[i - 1])]
                while len(head) <= i:
                    head.insert(0, third("b", head[0]))
                s = head[0]
                tail = walk_to(head[-1], L[i:], s)
                if tail is None:
                    good = False
                    continue
                case.put(v, "".join(head[:-1]) + tail,
                         equations(F.colours["a2"]) | {"y3": s, "y1": exchange(s, "cd")})
                m.count("a-word, 5 and P together")
            else:
                v = rename_cd(swapped(w, split, D))
                need((v[2], v[4]) == ("a", "c") and m.labels(v, k)[i - 1] == exchange(L[i - 1], "cd"), "claim", "P")
                need(len({v[j - 1] for j in case.B}) == 1 and v[1] == v[3] == "b", "claim", "constant")
                if standard(v) not in ready:
                    good = False
                m.count("a-word, 5 and P apart")
        finish(case, w, good, True, "ac" + L)
    need(not good_row(units) or not m.left, "theorem", "a word is left over")
    return m


# --------------------------------------------------------------------------
# Theorem G
# --------------------------------------------------------------------------

def member_g(units) -> Case:
    """Rim f = x0, x1, ..., x_m, g; behind it w and z. Ring o, n1, ..., t, p, u, q, s."""
    k = sum(units)
    ring, sees, label, shared = along_units(units, "o", "t")
    rows = {"h": [f"x{j}" for j in range(k, -1, -1)] + ["g"],
            "x0": ["h", "x1", "o", "w", "g"],
            "g": ["h", "x0", "w", "z", "u", "p", "t", f"x{k}"],
            "w": ["g", "x0", "o", "s", "z"],
            "z": ["g", "w", "s", "q", "u"]}
    rows.update(rim_rows(sees, "x0", "g", k))
    c, at = named_completion(rows, ["o"] + ring + ["p", "u", "q", "s"])
    m = Member(tuple(units), k + 2, k, c, at, label, shared)
    at["f"] = at["x0"]
    js = shared_places(m)
    case = Case(m, G, [m.s(j) for j in js] + [at["u"]], [m.x(j) for j in range(k + 1)] + [at["g"]])
    need(m.r == 2 * len(units) + 5 and case.B == list(range(1, m.r - 1, 2)), "member", "B")
    check_row(case, 2)
    rim_paths(case, js, lambda i, j: G.paths["o t"] if (i, j) == (0, k) else None)
    u_paths(case, js)
    merge_is_safe(m, [case.B])
    return case


def theorem_g(units, by=pattern_classes) -> Member:
    """m.failed lists, for the states p = e and p = q, the state and the labels of the words for which a case
    fails."""
    case = member_g(units)
    m, k = case.m, case.k
    left = {"e": [], "q": [], "s": []}
    for raw in constant_words(m.r, [case.B]):
        m.count("constant")
        kind = check_rule(case, raw, "z w g f")
        if kind:
            left[kind].append(named_state(case, raw)[1])

    split = split_of(G.splits["e"])
    for w in left["e"]:
        L = m.labels(w, k)
        walk = forced("b", L)
        need(walk and walk[-1] == "d", "claim", "state p = e: b is forced to d")
        Q = last_place(case, w, "cd")
        need(Q and set(L[Q:]) <= {"b"} and walk[Q] == third("b", L[Q - 1]), "claim", "Q")
        m.count("state p = e")
        good = True
        for blocks in ways(w, split, by):
            m.count("patterns")
            D = block_of(blocks, case.pos("q"))
            need(case.pos("s") in D, "arcs", "q and s are one arc")
            if m.n(Q) not in D:
                v = swapped(w, split, D)
                need([v[case.pos(x) - 1] for x in "opqs"] == list("abdc"), "claim", "q = d, s = c")
                same_after_q(case, w, v, walk, Q)
                x = walk_to("b", m.labels(v, k), "c")
                need(x, "claim", "the new walk does not end in c")
                case.put(v, x, {"h": "a", "z": "b", "w": "d", "g": "c", "f": "b"})
                m.count("p = e, q and Q apart")
                continue
            I = stretch_i(case, w, Q)
            need(alone(blocks, I, by), "block", "I")
            head = walk_to("d", L[:Q - 1], walk[Q])
            if head is None:
                need(k % 2 == 1 and Q % 2 == 1 and set(L[:Q]) == {"c"}, "claim", "p = e, q ~ Q")
                good = False
                continue
            case.put(swapped(w, split, I), head + walk[Q:], equations(G.colours["e"]))
            m.count("p = e, q and Q together")
        finish(case, w, good, True, "e" + L)

    split = split_of(G.splits["q"])
    for w in left["q"]:
        L = m.labels(w, k)
        need(forced_to("d", L, "c"), "claim", "state p = q: d is forced to c")
        m.count("state p = q")
        good = before = True
        for blocks in ways(w, split, by):
            m.count("patterns")
            D = block_of(blocks, case.pos("p"))
            if case.pos("q") in D:
                v = swap_u(case, w, split, by, blocks)
                x = walk_to("c", L, "d")
                if x is None:
                    need(k % 2 == 1 and set(L) == {"b"}, "claim", "p = q, p ~ q")
                    good = False
                    continue
                case.put(v, x, equations(G.colours["q"]))
                m.count("p = q, p and q together")
            else:
                v = swapped(w, split, D)
                need(case.pos("s") not in D and state(case, v) == "e", "claim", "state p = e")
                before &= goes_to(case, w, v)
                m.count("p = q, p and q apart")
        finish(case, w, good, before, "q" + L)

    split = split_of(G.splits["s"])
    second = []
    for w in left["s"]:
        L = m.labels(w, k)
        m.count("state p = s")
        stuck, good = forced_to("b", L, "c"), True
        for blocks in ways(w, split, by):
            m.count("patterns")
            D = block_of(blocks, case.pos("p"))
            if case.pos("q") in D:
                v = swap_u(case, w, split, by, blocks)
                front = equations(G.colours["s"])
                need(complete_with(m, v, **{x: y for x, y in front.items() if x != "f"}, x0=front["f"]) == (not stuck),
                     "claim", "p = s: works unless b is forced to c")
                if not stuck:
                    case.put(v, walk_to("b", L, "c"), front)
                m.count("p = s, p and q together")
            else:
                v = swapped(w, split, D)
                need(case.pos("s") not in D and state(case, v) == "q", "claim", "state p = q")
                good &= goes_to(case, w, v)
                m.count("p = s, p and q apart")
        if stuck:
            second.append(w)
        else:
            finish(case, w, True, good, "")
    split = split_of(G.splits["s2"])
    ready = set(case.settled)                   # the second step leads only to words settled by the first
    for w in second:
        walk, Q, good = forced("b", m.labels(w, k)), last_place(case, w, "cd"), True
        need(Q and set(m.labels(w, k)[Q:]) <= {"b"} and walk[Q] == third("b", m.labels(w, k)[Q - 1]), "claim", "Q")
        m.count("state p = s, second step")
        for blocks in ways(w, split, by):
            m.count("patterns")
            D = block_of(blocks, case.pos("q"))
            if m.n(Q) not in D:
                v = swapped(w, split, D)
                same_after_q(case, w, v, walk, Q)
                v = rename_cd(v)
                need([v[case.pos(x) - 1] for x in "opqs"] == list("abcb"), "claim", "again p = s")
                need(not forced_to("b", m.labels(v, k), "c"), "claim", "the first step applies")
                need(standard(v) in ready or k % 2 == 1, "order", f"{v} is not settled by the first step")
                good &= standard(v) in ready
                m.count("p = s, q and Q apart")
            else:
                I = stretch_i(case, w, Q)
                need(alone(blocks, I, by), "block", "I")
                case.put(swapped(w, split, I), walk, equations(G.colours["s2"]))
                m.count("p = s, q and Q together")
        finish(case, w, True, good, "")
    need(k % 2 == PARITY[G.row] and not m.left or k % 2 != PARITY[G.row], "theorem", "a word is left over for m even")
    if k % 2 == 1:                      # the form stated in the draft: every word of that form that the row allows
        form = {"q" + "b" * k} | {"e" + "c" * n + "b" * (k - n) for n in range(1, k + 1, 2) if n in m.shared}
        need(set(m.failed) == form, "theorem", f"left over: {sorted(m.failed)}")
    return m


THEOREMS = {"E": (theorem_e, member_e, 2), "F": (theorem_f, member_f, 4), "G": (theorem_g, member_g, 3)}


def rows_of(m: int):
    """All rows of units with m rim vertices."""
    return [u for n in range((m + 1) // 2, m + 1) for u in product((1, 2), repeat=n) if sum(u) == m]


def row_name(units) -> str:
    return "".join("6P"[u - 1] for u in units)


def row_of(name: str) -> tuple[int, ...]:
    return tuple("6P".index(x) + 1 for x in name)
