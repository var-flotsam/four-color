"""For src/check_fans.py: section 8 of the draft L013 (Lemma E, Fact (1), Theorem B, Chain C). Failures raise Rejected.

The families are read from the table FAMILIES of the draft, and so are the claims "`word` → E (v1, v2, v3)". Each proof is
followed: for every word of a family and every pattern of its split the case of the text is found, the swap that the text
names is taken, and its result is compared with what the text says of it. A swap has to be of blocks of one type without p.
"""
from __future__ import annotations

import re
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product

from .added_edges import blocks_of, change_edges, pairings, swap
from .added_edges_draft import marked
from .merge_walk import need

ODD = range(3, 14, 2)                               # k for the lemmas of section 8
BOTH = range(3, 14)                                 # k for Fact (1)
LEMMA_E = range(3, 10, 2)
TWO_LAYERS = range(5, 12, 2)                        # k for Qx
SPLITS = ("ab | cd", "ac | bd", "ad | bc")
P, Q, T = 1, 2, 3                                   # positions of the ring; x_i is i + 4


def x(i: int) -> int:
    return i + 4


# --------------------------------------------------------------------------
# colourings
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def ring_neighbours(k: int) -> tuple:
    """For h, v1, ..., vk the neighbours on the ring, from the fan itself."""
    from .check_fans import fan
    c = fan(k)
    return tuple(tuple(y for y in c.adj[v] if y <= c.r) for v in range(k + 5, 2 * k + 6))


def colourings(w: str, hub: str, n: int) -> list[str]:
    """All colours of v1, ..., vn that fit the word and this colour of the hub."""
    rows = ring_neighbours(len(w) - 4)
    if any(w[y - 1] == hub for y in rows[0]):
        return []
    out = [""]
    for row in rows[1:n + 1]:
        free = [s for s in "abcd" if s != hub and all(w[y - 1] != s for y in row)]
        out = [u + s for u in out for s in free if u[-1:] != s]
    return out


@lru_cache(maxsize=None)
def extends(w: str) -> bool:
    from .added_edges import Disc
    from .check_fans import fan
    k = len(w) - 4
    return _disc(k, Disc, fan).extends(w)


@lru_cache(maxsize=None)
def _disc(k: int, disc, fan):
    c = fan(k)
    return disc(c.r, {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)})


# --------------------------------------------------------------------------
# patterns
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def arc_blocks(n: int) -> tuple:
    """The patterns for n arcs, as blocks of the arcs 0, ..., n-1."""
    return tuple(tuple(frozenset(i - 1 for i in b) for b in blocks_of("ac" * (n // 2), SPLITS[0], p)) for p in pairings(n))


def arcs_of(w: str, split: str) -> list[tuple]:
    """The arcs around the ring; arc i and arc i+1 are neighbours."""
    change = change_edges(w, split)
    return [tuple(y % len(w) + 1 for y in range(e, f if f > e else f + len(w))) for e, f in zip(change, change[1:] + change[:1])]


class Pattern:
    """One pattern of one word: blocks as sets of positions."""

    def __init__(self, w: str, split: str, arcs, blocks):
        self.w, self.split = w, split
        self.arc = {y: a for a in arcs for y in a}
        self.block = {}
        for b in blocks:
            whole = frozenset(y for i in b for y in arcs[i])
            self.block.update(dict.fromkeys(whole, whole))

    def single(self, y: int) -> bool:
        return self.block[y] == frozenset(self.arc[y])

    def swap(self, *places) -> str:
        some = frozenset().union(*(self.block[y] for y in places))
        need(P not in some, "swap", f"{self.w}: {sorted(some)} has p")
        need(len({self.w[y - 1] in self.split[:2] for y in some}) == 1, "swap", f"{self.w}: {sorted(some)}: two types")
        return swap(self.w, self.split, some)


def patterns(w: str, split: str):
    arcs = arcs_of(w, split)
    for blocks in arc_blocks(len(arcs)):
        yield Pattern(w, split, arcs, blocks)


def check_arc_facts(most: int = 14) -> int:
    """(P1) and (P2) for every pattern of up to `most` arcs."""
    n = 0
    for arcs in range(2, most + 1, 2):
        for blocks in arc_blocks(arcs):
            n += 1
            of = {i: b for b in blocks for i in b}
            for i in range(arcs):
                need((of[(i - 1) % arcs] == of[(i + 1) % arcs]) == (len(of[i]) == 1), "arc facts", f"(P1): {blocks}")
            for b in blocks:
                for i, j in combinations(sorted(b), 2):
                    for d in blocks:
                        need((min(d) - i) % 2 == 0 or len({i < y < j for y in d}) == 1, "arc facts", f"(P2): {blocks}")
    return n


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------

HEAD = ["| Family | p q t x₀ x₁ x₂ x₃ | Labels | Split | Uses | Result |", "|---|---|---|---|---|---|"]


class Family:
    def __init__(self, line: str):
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        need(len(cells) == 6, "format", line)
        self.name, front, labels, self.split, uses, self.result = cells
        need(re.fullmatch(r"[abcd]( [abcd]){6}", front) and self.split in ("", *SPLITS), "format", line)
        need(m := re.fullmatch(r"(b, c(?:, d)?)(, at least one d)?", labels), "format", line)
        self.front, self.labels, self.must = front.replace(" ", ""), m[1].replace(", ", ""), "d" if m[2] else ""
        self.uses = tuple(uses.split(", ")) if uses else ()

    def words(self, k: int) -> list[str]:
        tails = ["".join(e + "a" for e in es) for es in product(self.labels, repeat=(k - 3) // 2)]
        return [self.front + t for t in tails if self.must in t]


def families(text: str) -> dict[str, Family]:
    lines = marked(text, "FAMILIES")
    need(lines[:2] == HEAD, "format", "table FAMILIES")
    out = {f.name: f for f in map(Family, lines[2:])}
    need(set(out) == set(PROOFS) | {"Qx", "Qd"} and len(out) == len(lines) - 2, "format", "names in the table FAMILIES")
    need({f.name for f in out.values() if f.result == "**open**"} == {"Qx", "Qd"}, "format", "the families that are open")
    shown: set[str] = set()
    for f in out.values():
        if f.result.startswith("not in S"):         # only families above it, shown before
            need(set(f.uses) <= shown, "circle", f"{f.name} uses {f.uses}")
            shown.add(f.name)
        else:
            need(f.result.startswith("leads to " + " or ".join(f.uses) + " (") if f.uses else f.result == "**open**", "format",
                 f"{f.name}: {f.result}")
    return out


# where the proof of a family stands: from this text to the next of these beginnings
PLACES = {"D4": "**Lemma B1 (D4).**", "Z": "**Lemma B2 (Z).**", "V2": "**Lemma B3 (V2).**", "V1": "**Lemma B4 (V1).**",
          "X1": "**Lemma B5 (X1).**", "X0": "**Lemma B6 (X0).**", "Wb": "*Proof of Theorem B.*", "Wc": "- **Step 1 (Wc).**",
          "Q": "- **Step 2 (Q).**", "Qt": "- **Step 3 (Qt).**", "Y": "**Lemma B7 (Y).**"}


def claims_of(text: str) -> dict[str, set]:
    """For every proof the claims "→ E": (front of the word, colours of v1, v2, v3)."""
    starts = {}
    for name, start in PLACES.items():
        need(text.count(start) == 1, "format", f"{start} in the draft")
        starts[name] = text.index(start)
    ends = sorted(starts.values()) + [text.index("*Tried without success*")]
    out = {}
    for name, i in starts.items():
        here = " ".join(text[i:min(e for e in ends if e > i)].split())
        some = re.findall(r"`([abcd](?: [abcd]){6}) τ′?` → E \(([abcd]), ([abcd]), ([abcd])\)", here)
        need(len(some) == here.count("→ E"), "format", f"claims in the proof for {name}")
        out[name] = {(front.replace(" ", ""), y1 + y2 + y3) for front, y1, y2, y3 in some}
    return out


# --------------------------------------------------------------------------
# the proofs, case by case
# --------------------------------------------------------------------------

class Log:
    """What a proof was found to use: claims of the form E, and families."""

    def __init__(self, table: dict[str, Family]):
        self.table, self.claims, self.used, self.cases = table, set(), set(), defaultdict(int)

    def e(self, u: str) -> None:
        """The word extends by Lemma E, with only one choice for v1, v2, v3."""
        k = len(u) - 4
        need("a" not in u[:3] and all(u[x(i) - 1] == "a" for i in range(3, k + 1, 2)), "claim", f"{u}: not of the form")
        ways = colourings(u, "a", 3)
        need(len(ways) == 1, "claim", f"{u}: {ways}")
        s = ways[0][2]
        need(s != u[0] or s in u[7:], "claim", f"{u}: the only state is p")
        need(extends(u), "claim", f"{u} does not extend")
        self.claims.add((u[:7], ways[0]))

    def long(self, u: str, hub: str, want: str) -> None:
        """The word extends with these colours for v1, v2, ..., and with any that Lemma E gives for the rest."""
        need(want in colourings(u, hub, len(want)) and extends(u), "claim", f"{u}: {want}")

    def to(self, u: str, name: str) -> None:
        f, tail = self.table[name], u[7:]
        need(u[:7] == f.front and set(tail[::2]) <= set(f.labels) and set(tail[1::2]) <= {"a"} and f.must in tail, "family",
             f"{u} is no word of {name}")
        self.used.add(name)


def d4(p: Pattern, log: Log) -> None:
    if p.single(x(1)):
        log.e(p.swap(x(1)))
    elif T in p.block[x(1)]:
        need(p.single(x(0)), "swap", p.w)
        log.e(p.swap(x(0)))
    else:
        need(all(y == x(2) or y > x(3) for y in p.block[x(2)]), "swap", p.w)
        log.e(p.swap(x(2)))


def z(p: Pattern, log: Log) -> None:
    if p.single(x(0)):
        log.e(p.swap(x(0)))
    else:
        log.to(p.swap(x(1)), "D4")


def v2(p: Pattern, log: Log) -> None:
    if p.single(x(1)):
        log.e(p.swap(x(1)))
    elif T in p.block[x(1)]:
        need(p.single(x(0)), "swap", p.w)
        log.e(p.swap(x(0)))
    else:
        log.e(p.swap(x(2)))


def three_cases(p: Pattern, log: Log, family: str, after) -> None:
    """(alpha), (beta), (gamma) of Lemma B4 and of Step 2: the block of x0 contains a later arc of the tail."""
    row, block = p.arc[x(2)], p.block[x(0)]
    if x(2) not in block:
        log.cases["α"] += 1
        need(not p.single(x(1)), "swap", p.w)
        log.to(p.swap(x(1)), family)
    elif block != frozenset(row) | {x(0)}:
        log.cases["β"] += 1
        need(p.single(x(1)), "swap", p.w)
        log.to(p.swap(x(1), row[-1] + 1), family)
    else:
        log.cases["γ"] += 1
        after(p.swap(x(0)), row[-1] - 4)            # row ends with x_(2j+1)


def v1(p: Pattern, log: Log) -> None:
    k = len(p.w) - 4
    if "c" not in p.w[7:]:
        log.long(p.w, "b", "ad" + "cd" * ((k - 3) // 2) + "c")
    elif p.single(x(0)):
        log.e(p.swap(x(0)))
    else:
        three_cases(p, log, "V2", lambda u, i: log.long(u, "a", "bd" + "cd" * ((i - 3) // 2) + "c" + "db"))


def x1(p: Pattern, log: Log) -> None:
    if p.single(x(1)):
        log.e(p.swap(x(1)))
    elif Q in p.block[x(1)]:
        need(p.single(T) and p.arc[T] == (T, x(0)), "swap", p.w)
        log.to(p.swap(T), "V1")
    else:
        log.to(p.swap(x(2)), "Z")


def x0(p: Pattern, log: Log) -> None:
    if x(1) not in p.block[Q]:
        log.e(p.swap(Q))
    else:
        need(p.single(x(0)), "swap", p.w)
        log.to(p.swap(x(0)), "X1")


def by_fact(p: Pattern, place: int, log: Log, family: str) -> None:
    """If a block of the type of p does not contain p, Fact (1) gives an extension. Otherwise all arcs of the other type are
    blocks, and the one at `place` is swapped."""
    pair = p.split[-2:]
    away = [y for y in range(1, len(p.w) + 1) if p.w[y - 1] in pair and P not in p.block[y]]
    if away:
        need(extends(p.swap(away[0])), "claim", f"{p.w}: Fact (1)")
        return
    need(all(p.single(y) for y in p.block if p.w[y - 1] not in pair), "swap", p.w)
    log.to(p.swap(place), family)


def q(p: Pattern, log: Log) -> None:
    k = len(p.w) - 4
    if p.single(x(0)):
        log.e(p.swap(x(0)))
    elif Q in p.block[x(0)]:
        need(p.single(T), "swap", p.w)
        log.to(p.swap(T), "Qt")
    else:
        three_cases(p, log, "Qx", lambda u, i: log.long(u, "a", "dc" + "bd" * ((i - 3) // 2) + "b" + "dc" * (i < k)))


def qt(p: Pattern, log: Log) -> None:
    if p.single(x(1)):
        log.e(p.swap(x(1)))
    else:
        log.to(p.swap(x(2)), "Qd")


def y(p: Pattern, log: Log) -> None:
    need(p.arc[x(0)] == (x(0), x(1)), "swap", p.w)
    log.e(p.swap(x(0)) if p.single(x(0)) else p.swap(x(2)))


PROOFS = {"D4": d4, "Z": z, "V2": v2, "V1": v1, "X1": x1, "X0": x0, "Wb": lambda p, log: by_fact(p, x(0), log, "X0"),
          "Wc": lambda p, log: by_fact(p, x(1), log, "Q"), "Q": q, "Qt": qt, "Y": y}


def follow_proofs(text: str, ks=ODD) -> int:
    """All proofs for all k in ks. Returns the number of pairs (word, pattern)."""
    table, claims, n = families(text), claims_of(text), 0
    logs = {name: Log(table) for name in PROOFS}
    for k in ks:
        need(all(not extends(w) for name in ("Wb", "Wc") for w in table[name].words(k)), "family", "Theorem U")
        for name, proof in PROOFS.items():
            f = table[name]
            for w in f.words(k):
                for p in patterns(w, f.split):
                    proof(p, logs[name])
                    n += 1
        for w in table["Qd"].words(k):              # after Lemma B7: {t} alone, for ac | bd
            need((T,) in arcs_of(w, SPLITS[1]), "swap", w)
            logs["Y"].e(swap(w, SPLITS[1], {T}))
    for name, log in logs.items():
        need(log.used == set(table[name].uses), "family", f"{name} uses {sorted(log.used)}")
        need(log.claims == claims[name], "claim", f"{name}: found {sorted(log.claims)}, the draft has {sorted(claims[name])}")
    need(max(ks) < 7 or all(logs[name].cases.keys() == set("αβγ") for name in ("V1", "Q")), "claim", "a case does not occur")
    return n


# --------------------------------------------------------------------------
# Lemma E, Fact (1), and the family Qx
# --------------------------------------------------------------------------

def check_lemma_e(ks=LEMMA_E) -> int:
    """Every word of the form of Lemma E: if one of the three conditions holds, it extends. Returns how many there are."""
    n = 0
    for k in ks:
        tails = ["".join(e + "a" for e in es) for es in product("bcd", repeat=(k - 3) // 2)]
        for front in map("".join, product("bcd", "bcd", "bcd", "abcd", "abcd", "bcd")):
            if any(s == t for s, t in zip(front, front[1:])):
                continue
            for tail in tails:
                w = front + "a" + tail
                states = {u[2] for u in colourings(w, "a", 3)}
                if states - {w[0]} or states & set(tail):
                    need(extends(w), "claim", f"Lemma E: {w}")
                    n += 1
    return n


def check_fact(words, k: int) -> int:
    """Fact (1) for the words of Theorem U: every non-empty set of arcs of the type of p without the arc of p."""
    n = 0
    for w in words:
        for split in SPLITS[:2]:
            arcs = [a for a in arcs_of(w, split) if w[a[0] - 1] in split[-2:] and P not in a]
            for size in range(1, len(arcs) + 1):
                for some in combinations(arcs, size):
                    need(extends(swap(w, split, frozenset().union(*some))), "facts", f"(1), k = {k}, {w}")
                    n += 1
    return n


def swaps_of(p: Pattern):
    """All swaps of blocks of one type; a block and the others of its type give the same up to names."""
    for low in (True, False):
        blocks = [b for b in set(p.block.values()) if (p.w[min(b) - 1] in p.split[:2]) == low]
        for size in range(1, len(blocks) + 1):
            for some in combinations(blocks, size):
                yield swap(p.w, p.split, frozenset().union(*some))


@lru_cache(maxsize=None)
def one_step(w: str) -> bool:
    """Does the word extend, or does one Kempe step with swaps of one type settle it?"""
    return extends(w) or any(all(any(map(extends, swaps_of(p))) for p in patterns(w, split)) for split in SPLITS)


def check_two_layers(text: str, ks=TWO_LAYERS) -> int:
    n = 0
    for k in ks:
        for w in families(text)["Qx"].words(k):
            need(all(any(map(extends, swaps_of(p))) or any(map(one_step, swaps_of(p))) for p in patterns(w, SPLITS[1])),
                 "claim", f"Qx: {w}")
            n += 1
    return n


def block_of_t(text: str, ks) -> list[int]:
    """In how many cases (word of Qd, pattern for ac | bd) the block of t does not contain p and its swap does not extend."""
    return [sum(P not in p.block[T] and not extends(p.swap(T)) for w in families(text)["Qd"].words(k)
                for p in patterns(w, SPLITS[1])) for k in ks]


def section_eight(text: str) -> list[str]:
    """Checks everything and returns the sentences that the draft has to have."""
    from .check_fans import reducer
    table = families(text)
    for k in ODD:
        need(sorted(table["Wb"].words(k) + table["Wc"].words(k)) == sorted(reducer(text, k)[2]), "family", f"Theorem U, k = {k}")
    arcs = check_arc_facts()
    e = check_lemma_e()
    fact = sum(check_fact(reducer(text, k)[2], k) for k in BOTH)
    pairs = follow_proofs(text)
    two = check_two_layers(text)
    bad = block_of_t(text, range(3, 12, 2))
    return [f"(P1) and (P2) for all {arcs} patterns with at most 14 arcs",
            f"Lemma E for the {e} words that have one of its conditions, k = 3, 5, 7, 9",
            f"Fact (1) for {BOTH[0]} ≤ k ≤ {BOTH[-1]}, {fact} swaps",
            f"for odd k from {ODD[0]} to {ODD[-1]} in {pairs} pairs of a word and a pattern",
            f"Qx for k = 5, 7, 9 and 11, {two} words",
            f"in {bad[0]} case, and in {', '.join(map(str, bad[1:]))} cases for k = 5, 7, 9, 11"]
