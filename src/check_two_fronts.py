"""Check Theorem T of the draft L014 (section 2), step by step, with the tables that stand in the draft.

Usage:
  python -m src.check_two_fronts             everything (about a minute)
  python -m src.check_two_fronts theorem     the paths and the steps, for all members up to a ring size
  python -m src.check_two_fronts members     the table of the nine configurations
  python -m src.check_two_fronts beyond      section 5: the row 6666, and 89 and 90
  python -m src.check_two_fronts print       the table of the nine configurations, as computed

The exit code is 0 only if all is right. Do not run with python -O. What no program checks stands in the draft, section 7.

A *member* is one kind of front (1 or 2) with one row of units. The program builds its free completion from the notation of
the text, goes through all constant colourings with the names of the text, and for each and every pattern reads from the
tables of the draft which case applies, what is swapped and which colours are given. It confirms that exactly one case
applies, that the swapped set is a union of blocks, that the colours form a colouring, that the walk that is claimed
exists, and what the text says in between; the sentences with these reasons (REASONS) must stand in the draft word for
word. A case that ends in another constant colouring is a reference; the references must not run in a circle.
"""
from __future__ import annotations

import re
import sys
import time
from collections import Counter
from itertools import combinations, product
from pathlib import Path

from .check_case_tables import DRAFT, compare, listed, markdown, marked
from .merge_walk import (Extension, Rejected, along_units, arcs, block_of, common_neighbour, constant_words, divisions,
                         forced, is_colouring, is_union, named_completion, need, path_shows, pattern_classes, standard,
                         swapped, third, walk_to, ways)
from .merge_walk_families import rim_rows
from .rsst_format import Config, parse
from .stage3_small_identities import partition_is_safe

NINE = (45, 46, 70, 71, 72, 92, 93, 107, 108)
FRONT = ("h", "y₃", "y₂", "y₁", "s")

# Sentences of the draft that say what is tested at the place with the same name
REASONS = {
    "notation": (
        "K is a hub h of degree m + 1 with the rim s, x₁, …, x_m, and three more vertices y₁, y₂, y₃. The vertex s is a seven.",
        "The vertices y₁, y₂, y₃ are adjacent to each other, and s is adjacent to y₁ and y₂. The vertices y₁ and y₃ are fives; "
        "y₂ is a five (*front of the first kind*) or a six (*front of the second kind*).",
        "1, 2, 3, 4, z, n₁, B, …, B, n_m with z = 5 (first kind), 1, 2, 3, 4, 5, z, n₁, B, …, B, n_m with z = 6 (second kind).",
        "Here y₁ sees 1, 2; y₃ sees 2, 3, 4; y₂ sees 4, z, and in the second kind also 5; s sees z and 1; x₁ sees z; x_m sees 1.",
        "Hence n₁ = z + 1 and n_m = r, the last ring vertex."),
    "theorem": ("**Theorem T.** Let m ≥ 4. If m is odd, or if m = 4 and the row contains a pair, then K does not appear in a "
                "minimal counterexample.", "A = {1, z} ∪ B is one block, {2, 4} the other."),
    "rim paths": (
        "where j is reached from i by g ≤ (m + 1)/2 steps round the rim.",
        "u, R_{i+1}, w if g = 1 (counted on the sides: h; the middle ring vertex of the six R_{i+1}, or y₁ if R_{i+1} = s);",
        "u, R_{i+1}, R_{i+2}, w if g = 2 (h; the ring vertex shared by R_{i+1} and R_{i+2});",
        "u, R_{i+1}, h, R_{j+1}, w if g ≥ 3 (then m ≥ 5, and at least two rim vertices are on each side)."),
    "rule": ("A c-word extends if the walk from b along n₁, …, n_m is not forced to b: take h = a, s = b, y₃ = a, and for y₁, y₂ "
             "the colours c, d in the order for which y₂ ≠ 5 (in the first kind any order).",),
    "W": ("If this walk avoids c, it alternates between b and d; then all labels are c and m is even.",),
    "i and Q": ("The labels before Q are c; Q is b or d; x_{i−1} is the other one of b, d, call it β; and i < m, because the "
                "walk ends in b.",),
    "K1": ("The labels before Q are still c, and Q is unchanged.", "step i is free."),
    "K2": ("If 2 ~ 4, then {3} and Z are blocks by arc fact (i); if not, {3} ∪ Z is a block by arc fact (ii). In both cases "
           "D(z) consists of Z and perhaps 3.",
           "After the swap z and the vertices of B before Q are c, and the labels before Q are a. So x_j with j < i sees a and "
           "c and is b or d; x_i sees c, Q and h = a, so it is β,",
           "compare it with the old walk, which goes from c to b, forced, along the same labels: by the Walk Lemma (b) the ends "
           "{b, d} would be the starts {c, β}, which is false."),
    "K3": ("Between 3 and 5 lies only 4, so {4} is a block. If the walk from d were forced to d, then by the Walk Lemma (b), "
           "applied to the starts b and d, all labels would be c and m would be even.",),
    "K4": ("The block D(3) contains neither 5 nor any position coloured a or b. After the swap 3 = d and 5 = c. This word is "
           "settled: by the rule, as a word W, or by K1 and K2.",),
    "window": ("at single arcs that follow each other on the ring, and there are at least half as many of them as change edges",
               "In the table \"if 5 = d\" speaks of the ring vertex 5 of the second kind; in the first kind the other colours, "
               "after \"and\", are taken.",
               "for P66 with n₁ = n₂ = d the walk b, c, b, d, b is forced."),
    "A1": ("After the swap 2 = d, and 1, 3, 4, 5, z have the colours they had; so the five colours fit. The labels c have "
           "stayed c.",),
    "A2 and A3": ("Under ad | bc the only arc between 4 (or 5) and n₁ is {z}.",
                  "as 2 ≁ 4, the set {3, z} is a block by arc fact (ii). In A2 and A3 the vertex x₁ sees d, b and h = a."),
    "A5": ("*A5.* Here x₁ sees b, d and a.",),
    "first kind": ("If n₁ = b and n_m = b, then (∗) is false,",),
    "left": ("(∗) the walk from c along n₂, …, n_m is forced to n₁.", "So {n₁, n_m} = {b, d}. Also:",
             "(∗∗) The walk from c along n₁, …, n_m is not forced to c."),
    "B1": ("The new word is an a-word with n₁ = n_m, so (∗) fails for it and it is settled by A1 to A6.",),
    "B2 and B3": ("*B2.* No label is in D(2)", "So the labels are unchanged, and by (∗∗) there is a walk.",
                  "The labels are unchanged, and by (∗∗) there is a walk.",
                  "The only position of type bd between 2 and n₁ is 4, and 4 ≁ 2; so {4} is a block."),
    "B4 and B5": ("The only arc between n_m and 2 is {1}, so it is a block. After its swap 1 = c.",
                  "*B4.* Now n₁ = d, n_m = b. In (∗) x_m = n₁ = d; it sees n_m = b, 1 = c and h = a. And x₁ = c differs from s = b.",
                  "*B5.* Now n₁ = b and n_m = d, and n_m becomes b, while n₁ is unchanged. The first step from b is free"),
}


# --------------------------------------------------------------------------
# members
# --------------------------------------------------------------------------

def rows_of(m: int):
    """All rows of units with m rim vertices, as '6P66'."""
    if m == 0:
        yield ""
    if m >= 1:
        yield from ("6" + x for x in rows_of(m - 1))
    if m >= 2:
        yield from ("P" + x for x in rows_of(m - 2))


def ring_size(kind: int, row: str) -> int:
    return 3 + kind + 2 * len(row)


class Front:
    """A member with the names of the text."""

    def __init__(self, kind: int, row: str):
        self.kind, self.row = kind, row
        units = [2 if u == "P" else 1 for u in row]
        self.m = m = sum(units)
        ring, sees, label, shared = along_units(units, "z", "1")
        rows = {"h": [f"x{j}" for j in range(m, 0, -1)] + ["s"],
                "s": ["h", "x1", "z", "y₂", "y₁", "1", f"x{m}"],
                "y₁": ["s", "y₂", "y₃", "2", "1"],
                "y₂": ["s", "z"] + ["5"] * (kind == 2) + ["4", "y₃", "y₁"],
                "y₃": ["y₁", "y₂", "4", "3", "2"], **rim_rows(sees, "s", "s", m)}
        names = ["1", "2", "3", "4"] + ["5"] * (kind == 2) + ["z"] + ring[:-1]
        self.c, self.at = c, at = named_completion(rows, names)
        self.r, self.z = c.r, at["z"]
        self.n = [at[label[j]] for j in range(1, m + 1)]
        self.B = [at[shared[j]] for j in range(1, m) if j in shared and shared[j][0] == "b"]
        self.A = sorted({1, self.z, *self.B})
        self.merge = [self.A, [2, 4]]
        # what the text says of it
        degree = lambda x: len(c.adj[at[x]])
        seen = lambda x: {y for y in c.adj[at[x]] if y <= c.r}
        need(degree("h") == m + 1 and degree("s") == 7 and degree("y₁") == degree("y₃") == 5 and degree("y₂") == 4 + kind,
             "member", "degrees")
        need(self.z == 4 + kind and [at[x] for x in names] == list(range(1, c.r + 1)) and c.r == ring_size(kind, row),
             "member", "ring")
        need(seen("h") == set() and seen("s") == {1, self.z} and seen("y₁") == {1, 2} and seen("y₃") == {2, 3, 4}
             and seen("y₂") == set(range(4, self.z + 1)), "member", "front")
        need(self.n[0] == self.z + 1 and self.n[-1] == c.r and self.z in seen("x1") and 1 in seen(f"x{m}"), "member", "row")
        need(all(seen(f"x{j}") - {self.n[j - 1]} <= set(self.A) and self.n[j - 1] in seen(f"x{j}")
                 and self.n[j - 1] not in self.A for j in range(1, m + 1)), "member", "labels")

    def labels(self, word: str) -> str:
        return "".join(word[p - 1] for p in self.n)

    def words(self):
        """All constant colourings with the names of the text: A = a, 2 = 4 = b, 3 is a or c."""
        places = sorted(set(self.n))
        for three in "ca":
            for five in ([""] if self.kind == 1 else ["c", "d"] if three == "c" else ["c"]):
                for some in product("bcd", repeat=len(places)):
                    w = ["a"] * self.r
                    w[1] = w[3] = "b"
                    w[2] = three
                    if five:
                        w[4] = five
                    for p, x in zip(places, some):
                        w[p - 1] = x
                    yield "".join(w)


# --------------------------------------------------------------------------
# the tables of the draft
# --------------------------------------------------------------------------

def cells(line: str) -> list[str]:
    line = line.replace("\\|", "\0").strip()
    return [x.strip().replace("\0", "|") for x in line[1:-1].split("|")]


HEADS = {"PATHS": ("Pair", "Path", "Counted on the two sides"),
         "CASES K": ("Case", "For", "Split", "If", "Swap", "h, y₃, y₂, y₁, s", "The x_j"),
         "CASES W": ("Row", "Split", "Swap", "Result"),
         "CASES A": ("Case", "For", "Split", "If", "Swap", "h, y₃, y₂, y₁, s", "The x_j"),
         "CASES B": ("Case", "If", "Swap", "h, y₃, y₂, y₁, s", "The x_j")}
CASES = {"K": [f"K{i}" for i in range(1, 5)], "A": [f"A{i}" for i in range(7)], "B": [f"B{i}" for i in range(1, 6)]}
# cases that end in another constant colouring, and what the table says of it
REFERENCES = {"K4": "a c-word with 5 = d, after the exchange of the names c and d", "A0": "a c-word",
              "A4": "an a-word with n₁ = c", "A6": "an a-word with n₁ = c, after the exchange of the names c and d",
              "B1": "an a-word with n₁ = n_m"}


class Text:
    """The tables of section 2, and its sentences."""

    def __init__(self, text: str):
        self.flat = " ".join(text.replace("\n> ", "\n").split())
        self.table = {}
        for name, head in HEADS.items():
            lines = [cells(x) for x in marked(text, name)]
            need(lines[0] == list(head) and all(len(x) == len(head) for x in lines), "table", name)
            self.table[name] = [dict(zip(head, x)) for x in lines[2:]]
        self.case = {}
        for name in "KAB":
            rows = self.table[f"CASES {name}"]
            need([x["Case"] for x in rows] == CASES[name], "table", f"the cases {name}")
            self.case.update({x["Case"]: x for x in rows})
        self.seen: set[str] = set()
        self.check_references()

    def check_references(self) -> None:
        for i, what in REFERENCES.items():
            need(self.case[i]["h, y₃, y₂, y₁, s"] == what and not self.case[i]["The x_j"], "table", f"result of {i}")

    def says(self, place: str) -> None:
        if place not in self.seen:
            for x in REASONS[place]:
                need(x in self.flat, "sentence", f"{place}: the draft does not say: {x}")
            self.seen.add(place)


# --------------------------------------------------------------------------
# safety
# --------------------------------------------------------------------------

def rim_path(f: Front, u: int, w: int, first: int, g: int) -> tuple[list[int], list[set[int]]]:
    """The path for two vertices of A, and what is counted on its sides. u is shared by the rim vertices number `first` and
    first + 1, w by those g steps further."""
    c, hub = f.c, f.at["h"]
    rim = [f.at["s"]] + [f.at[f"x{j}"] for j in range(1, f.m + 1)]
    R = lambda t: rim[(first + t) % len(rim)]
    ring = lambda x: {y for y in c.adj[x] if y <= c.r}
    if g == 1:
        return [u, R(1), w], [{hub}, {f.at["y₁"]} if R(1) == f.at["s"] else ring(R(1)) - {u, w}]
    if g == 2:
        return [u, R(1), R(2), w], [{hub}, ring(R(1)) & ring(R(2))]
    need(f.m >= 5, "path", "g ≥ 3 for m = 4")
    between = {R(t) for t in range(2, g + 1)}
    beyond = {R(t) for t in range(g + 2, len(rim) + 1)}
    need(len(between) >= 2 and len(beyond) >= 2, "path", "two rim vertices on each side")
    return [u, R(1), hub, R(g + 1), w], [between, beyond]


def check_safety(f: Front, text: Text) -> int:
    """Every pair with the path of the text. Returns the number of pairs."""
    text.says("rim paths")
    c, m = f.c, f.m
    rim = [f.at["s"]] + [f.at[f"x{j}"] for j in range(1, m + 1)]
    place = {}
    for i in range(m + 1):
        for v in set(c.adj[rim[i]]) & set(c.adj[rim[(i + 1) % (m + 1)]]) & set(f.A):
            need(v not in place, "path", f"{v} is shared twice")
            place[v] = i
    need(set(place) == set(f.A), "path", "A is not shared by neighbours on the rim")
    done = set()
    for u, w in combinations(f.A, 2):
        g = (place[w] - place[u]) % (m + 1)
        if g > (m + 1) // 2:
            u, w, g = w, u, m + 1 - g
        path, sides = rim_path(f, u, w, place[u], g)
        need(path_shows(c, path, "C4", sides), "count", f"{path}")
        done.add(frozenset((u, w)))
    for row in text.table["PATHS"]:
        need(m_ := re.fullmatch(r"(\w), (\w) (merged|different)(, for v ∈ B shared by x_j, x_\{j\+1\})?", row["Pair"]),
             "table", row["Pair"])
        for v in f.B if m_[4] else [None]:
            names = dict(f.at)
            if v:
                j = place[v]
                names.update({"v": v, "x_j": f.at[f"x{j}"], "x_{j+1}": f.at[f"x{j + 1}"]})

            def at(name: str) -> int:
                name = name.removeprefix("ring vertex ")
                need(name in names, "table", f"no vertex {name}")
                return names[name]

            u, w = at(m_[1]), at(m_[2])
            need(frozenset((u, w)) not in done, "pairs", row["Pair"])
            done.add(frozenset((u, w)))
            need((m_[3] == "merged") == any({u, w} <= set(b) for b in f.merge), "pairs", row["Pair"])
            if x := re.fullmatch(r"common neighbour (\S+)", row["Path"]):
                need(m_[3] == "different" and not row["Counted on the two sides"] and common_neighbour(c, u, w)
                     and {u, w} <= set(c.adj[at(x[1])]), "path", row["Pair"])
                continue
            path = [at(x) for x in row["Path"].split(", ")]
            need({path[0], path[-1]} == {u, w}, "path", f"ends of {row['Path']}")
            sides = [{at(x) for x in s.split(", ")} for s in row["Counted on the two sides"].split("; ")]
            need(len(sides) == 2, "table", row["Pair"])
            need(path_shows(c, path, "C4" if m_[3] == "merged" else "C3", sides), "count", row["Pair"])
    everything = {frozenset(p) for p in combinations(f.A + [2, 4], 2)}
    need(done == everything, "pairs", f"missing: {[sorted(p) for p in everything - done]}")
    need(partition_is_safe(c, [[x - 1 for x in b] for b in f.merge]), "safety", "the merge")
    return len(done)


# --------------------------------------------------------------------------
# reading conditions, swaps and colours
# --------------------------------------------------------------------------

def place_of(f: Front, name: str, P: int | None = None) -> int:
    """A position with its name in the tables. P is the place of the vertex Q."""
    if name == "Q":
        need(P, "table", "Q")
        return P
    if m := re.fullmatch(r"n([₁₂₃₄])", name):
        return f.n["₁₂₃₄".index(m[1])]
    if m := re.fullmatch(r"z\+(\d)", name):
        return f.z + int(m[1])
    known = {"z": f.z, "n_m": f.r, "r": f.r, "r−1": f.r - 1}
    need(name in known or name.isdigit() and 1 <= int(name) <= f.r, "table", f"position {name!r}")
    return known.get(name) or int(name)


def chain_holds(f: Front, chain: str, word: str, blocks, P) -> bool:
    """'2 ≁ 4 ~ n₁' or 'n₁ = d'."""
    parts = chain.split(" ")
    if len(parts) == 3 and parts[1] == "=":
        need(parts[2] in "abcd", "table", chain)
        return word[place_of(f, parts[0]) - 1] == parts[2]
    need(len(parts) >= 3 and len(parts) % 2 and set(parts[1::2]) <= {"~", "≁"}, "table", f"condition {chain!r}")
    of = [block_of(blocks, place_of(f, x, P)) for x in parts[::2]]
    return all((a == b) == (sign == "~") for a, b, sign in zip(of, of[1:], parts[1::2]))


def condition_holds(f: Front, text: str, word: str, blocks, P=None) -> bool:
    """Parts joined by ', ', ' and ' or ', and ' must all hold; within a part, 'or' joins alternatives."""
    return all(any(chain_holds(f, x, word, blocks, P) for x in part.split(" or "))
               for part in re.split(r", and |, | and ", text))


def swap_set(f: Front, text: str, blocks, P=None) -> frozenset[int]:
    """'{1} ∪ D(2)'."""
    out: frozenset[int] = frozenset()
    for x in text.split(" ∪ "):
        if m := re.fullmatch(r"D\((.*)\)", x):
            out |= block_of(blocks, place_of(f, m[1], P))
        else:
            need(m := re.fullmatch(r"\{(.*)\}", x), "table", f"swap {text!r}")
            out |= {place_of(f, y, P) for y in m[1].split(", ")}
    return out


def rule_colours(f: Front, word: str) -> dict[str, str]:
    """h, s, y₁, y₂, y₃ of the rule."""
    five = word[4] if f.kind == 2 else "c"
    return {"h": "a", "s": "b", "y₃": "a", "y₂": third("b", five), "y₁": five}


def window_colours(f: Front, word: str, result: str) -> tuple[dict[str, str], list[str]] | None:
    """h, s, y₁, y₂, y₃ and the x_j that a line of the table W gives for the word (before the swap); None for "rule"."""
    if result == "rule":
        return None
    need(m := re.fullmatch(r"h = ([abcd]), s = ([abcd]), (?:y as in the rule|y₃, y₂, y₁ = ([abcd], [abcd], [abcd]) "
                           r"if 5 = d and ([abcd], [abcd], [abcd]) if not); x = ([abcd], [abcd], [abcd], [abcd])", result),
         "table", result)
    front = rule_colours(f, word)
    if m[3]:
        front.update(zip(("y₃", "y₂", "y₁"), m[3 if f.kind == 2 and word[4] == "d" else 4].split(", ")))
    front.update({"h": m[1], "s": m[2]})
    return front, m[5].split(", ")


def fits(f: Front, word: str, front: dict[str, str], xs, what: str) -> None:
    need(xs is not None and len(xs) == f.m, "walk", f"{what}: {word}")
    colours = {**front, **{f"x{j}": x for j, x in enumerate(xs, 1)}}
    need(is_colouring(f.c, word, {f.at[k]: x for k, x in colours.items()}), "colouring", f"{what}: {word} with {colours}")


# --------------------------------------------------------------------------
# the steps
# --------------------------------------------------------------------------

class Steps:
    """Goes through the cases for one member. `counts` says how often each case was used."""

    def __init__(self, f: Front, text: Text, by=pattern_classes, windows: bool = True):
        self.f, self.text, self.by, self.windows = f, text, by, windows
        self.counts: Counter = Counter()
        self.open: set[str] = set()                 # the words W, if windows is False

    def forms(self, column: str, word: str) -> bool:
        """The columns "For" of the tables K and A."""
        f, L = self.f, self.f.labels(word)
        value = {"n₁": L[0], "n_m": L[-1], "5": word[4] if f.kind == 2 else None}

        def one(x: str) -> bool:
            if x in ("all", "first kind", "second kind"):
                return x == "all" or (x == "first kind") == (f.kind == 1)
            need((m := re.fullmatch(r"(n₁|n_m|5) = ([bcd])", x)), "table", f"column For: {column!r}")
            return value[m[1]] == m[2]

        return any(all(one(x) for x in part.split(", ")) for part in re.split(r", or | or ", column))

    def cases(self, word: str, names, split: str, P=None):
        """For every pattern: the one case among `names` that applies, the new word, the blocks."""
        f = self.f
        for blocks in ways(word, split, self.by):
            hits = [i for i in names if condition_holds(f, self.text.case[i]["If"], word, blocks, P)]
            need(len(hits) == 1, "case", f"{word}, {split}: {hits} apply")
            i = hits[0]
            U = swap_set(f, self.text.case[i]["Swap"], blocks, P)
            need(U and is_union(U, blocks), "block", f"{i}: {word}, {sorted(U)}")
            self.counts[i] += 1
            yield i, swapped(word, split, U), blocks

    def split_of(self, names) -> str:
        found = {self.text.case[i]["Split"].replace(" ", "") for i in names if i != "A0"}
        need(len(found) == 1 and found <= {"ab|cd", "ac|bd", "ad|bc"}, "table", f"split of {names}")
        return found.pop()

    def colour(self, case: str, word: str, **known) -> None:
        """The colours that the table names for this case fit the word."""
        f, row = self.f, self.text.case[case]
        five, spec, L = row["h, y₃, y₂, y₁, s"].split(", "), row["The x_j"], f.labels(word)
        need(len(five) == 5 and set(five) <= set("abcd"), "table", f"colours of {case}")
        front, xs = dict(zip(FRONT, five)), None
        s = front["s"]
        need(front["h"] == "a", "table", f"{case}: h")
        if m := re.fullmatch(r"walk from ([bcd]), end not ([bcd])", spec):
            need(m[1] == s == m[2], "table", f"{case}: start and end")
            xs = (walk_to(s, L, s) or "")[1:] or None
        elif m := re.fullmatch(r"x₁ = ([bcd]), walk on, end not ([bcd])", spec):
            need(m[2] == s, "table", f"{case}: end")
            xs = walk_to(m[1], L[1:], s)
        elif spec == "d and b in turn from s to x_{i−1}; x_i = β; walk on, end not d":
            need(case == "K2" and s == "d", "table", case)
            k = known["i"]
            tail = walk_to(known["beta"], L[k:], "d")
            xs = tail and "".join("db"[j % 2] for j in range(1, k)) + tail
        elif spec == "the walk of (∗)":
            need(case == "B4", "table", case)
            xs = known["star"]
        else:
            need(spec == "walk from b along n₁, …, n_{m−1}, end not d; x_m = d" and case == "B5" and s == "b", "table",
                 f"the x_j of {case}")
            xs = (w[1:] + "d") if (w := walk_to("b", L[:-1], "d")) else None
        fits(f, word, front, xs, case)

    # ---- c-words
    def c_word(self, w: str) -> list[str]:
        f, L, say = self.f, self.f.labels(w), self.text.says
        walk = forced("b", L)
        if walk is None or walk[-1] != "b":
            say("rule")
            fits(f, w, rule_colours(f, w), (walk_to("b", L, "b") or "")[1:], "rule")
            self.counts["rule"] += 1
            return []
        if "c" not in walk:
            say("W")
            need(set(L) == {"c"} and f.m % 2 == 0, "claim", "words W")
            if self.windows:
                self.window(w)
            else:
                self.open.add(standard(w))
            return []
        say("i and Q")
        i = walk.index("c")
        P, beta = f.n[i - 1], walk[i - 1]
        need(set(L[:i - 1]) <= {"c"} and {L[i - 1], beta} == {"b", "d"} and 0 < i < f.m, "claim", "i and Q")
        names = [k for k in CASES["K"] if self.forms(self.text.case[k]["For"], w)]
        need(names == (["K3", "K4"] if f.kind == 2 and w[4] == "c" else ["K1", "K2"]), "case", f"column For: {names}")
        led = []
        for k, v, blocks in self.cases(w, names, self.split_of(names), P):
            M = f.labels(v)
            if k == "K1":
                say("K1")
                new = "d" + "".join({"b": "d", "d": "b"}[x] for x in walk[1:i])
                need(M[:i - 1] == L[:i - 1] and v[P - 1] == w[P - 1] and set(v[3:f.z - 1]) <= {"b", "d"}
                     and forced("d", M[:i - 1]) == new and new[-1] == M[i - 1], "claim", "K1")
            elif k == "K2":
                say("K2")
                Z, D = frozenset(range(f.z, P)), block_of(blocks, f.z)
                need(D - {3} == Z, "claim", "K2: D(z)")
                if block_of(blocks, 2) == block_of(blocks, 4):
                    need(frozenset({3}) in blocks and Z in blocks, "claim", "K2: arc fact (i)")
                elif self.by is pattern_classes:
                    need(D == Z | {3}, "claim", "K2: arc fact (ii)")
                need(all(v[y - 1] == "c" for y in [f.z, *f.B] if y < P) and set(M[:i - 1]) <= {"a"}, "claim", "K2: Z")
                sees = {v[y - 1] for y in f.c.adj[f.at[f"x{i}"]] if y <= f.r}
                need(sees | {"a"} == set("abcd") - {beta}, "claim", "K2: x_i")
                old = forced("c", L[i:])
                need(old is not None and old[-1] == "b" and M[i:] == L[i:], "claim", "K2: the old walk")
            elif k == "K3":
                say("K3")
                need(frozenset({4}) in blocks and (forced("d", M) or "x")[-1] != "d", "claim", "K3")
            else:
                say("K4")
                D = block_of(blocks, 3)
                need(5 not in D and all(w[y - 1] in "cd" for y in D), "claim", "K4")
                v = swapped(v, "cd|ab", [y for y in range(1, f.r + 1) if v[y - 1] in "cd"])
                need(v[1] + v[2] + v[4] == "bcd" and all(v[y - 1] == "a" for y in f.A) and v[3] == "b", "claim", "K4: result")
                led.append(v)
                continue
            self.colour(k, v, i=i, beta=beta)
        return led

    def window(self, w: str) -> None:
        """The words W, m = 4."""
        f = self.f
        self.text.says("window")
        need(forced("b", "ddcc") == "bcbdb", "claim", "P66 with n₁ = n₂ = d")
        rows = [x for x in self.text.table["CASES W"] if f.row in x["Row"].split(" or ") or
                f.row in ("P66", "PP") and x["Row"] == "P66 or PP"]
        need(f.m == 4 and rows, "window", f"no window for {f.row}")
        need(len({x["Split"] for x in rows}) == 1, "window", "two splits")
        split = rows[0]["Split"].replace(" ", "")
        pieces, found = arcs(w, split), []
        for row in rows:
            for t in re.split(r", | or ", row["Swap"]):
                if m := re.fullmatch(r"the arc of (.*)", t):
                    U = block_of(pieces, place_of(f, m[1]))
                else:
                    need(m := re.fullmatch(r"\{(.*)\}", t), "table", f"swap {t!r}")
                    U = frozenset({place_of(f, m[1])})
                need(U in pieces and U not in found, "window", f"{t} is no arc, or stands twice")
                found.append(U)
                v = swapped(w, split, U)
                self.counts["W"] += 1
                given = window_colours(f, w, row["Result"])
                if given is None:
                    if v[1] == "c":
                        v = "".join({"b": "c", "c": "b"}.get(x, x) for x in v)
                    need(v[1] == v[3] == "b" and v[2] == "c" and all(v[y - 1] == "a" for y in f.A), "window", "c-word")
                    xs = walk_to("b", f.labels(v), "b")
                    need(xs, "walk", f"the rule does not apply after {t}")
                    fits(f, v, rule_colours(f, v), xs[1:], f"window, {t}")
                    continue
                fits(f, v, *given, f"window, {t}")
        n = len(pieces)
        where = sorted(pieces.index(U) for U in found)
        need(2 * len(where) >= n and any({(a + j) % n for j in range(len(where))} == set(where) for a in where), "window",
             f"{f.row}: not enough neighbouring arcs")
        for blocks in ways(w, split, self.by):
            need(any(U in blocks for U in found), "window", "a pattern without a block")

    # ---- a-words
    def a_word(self, w: str) -> list[str]:
        f, L, say = self.f, self.f.labels(w), self.text.says
        first, last, two = L[0], L[-1], f.kind == 2
        for k in CASES["A"]:                        # with the names of c and d as they are: no renaming yet
            need(two or "5" not in self.text.case[k]["If"] or not self.forms(self.text.case[k]["For"], w), "case",
                 f"{k} asks for the ring vertex 5, which only the second kind has, but is for the first kind too")
        if not two and "d" in (first, last) and "c" not in (first, last):
            return self.a_word(swapped(w, "cd|ab", [y for y in range(1, f.r + 1) if w[y - 1] in "cd"]))
        names = [k for k in CASES["A"][1:] if self.forms(self.text.case[k]["For"], w)]
        need(self.forms(self.text.case["A0"]["For"], w), "table", "A0 is for all a-words")
        star = forced("c", L[1:])
        star = star if star and star[-1] == first else None
        led = []
        if not two and first == last == "b":
            say("first kind")
            need(star is None, "claim", "(∗) for n₁ = n_m = b")
        need(("A1" in names) == ("c" in (first, last)), "case", "column For of A1")
        if "A1" in names:
            names = ["A1"]
        elif star is not None:
            say("left")
            need(two and {first, last} == {"b", "d"}, "claim", "who is left")
            need((forced("c", L) or "x")[-1] != "c", "claim", "(∗∗)")
            names = CASES["B"]
        need(names, "case", f"none for {w}")
        split = "ac|bd" if names == CASES["B"] else self.split_of(names)
        if split != "ab|cd":                        # A0 is asked first
            zero = self.text.case["A0"]
            need(split in zero["Split"].replace(" | ", "|").split(" or "), "table", "split of A0")
            names = ["A0"] + list(names)
        for k, v, blocks in self.cases_with_zero(w, names, split):
            M = f.labels(v)
            if k == "A0":
                need(v[1] == v[3] == "b" and v[2] in "cd" and all(v[y - 1] == "a" for y in f.A), "claim", "A0")
            elif k == "A1":
                say("A1")
                need(v[1] == "d" and all(v[y - 1] == w[y - 1] for y in (1, 3, 4, 5, f.z))
                     and all(M[j] == "c" for j in range(f.m) if L[j] == "c"), "claim", "A1")
            elif k in ("A2", "A3"):
                say("A2 and A3")
                need(frozenset({f.z} if k == "A2" else {3, f.z}) in blocks or self.by is not pattern_classes, "claim", k)
                need({v[f.z - 1], M[0]} == {"b", "d"}, "claim", f"{k}: what x₁ sees")
            elif k == "A5":
                say("A5")
                need({v[f.z - 1], M[0]} == {"b", "d"}, "claim", "A5: what x₁ sees")
            elif k in ("A4", "A6"):
                if k == "A6":
                    v = swapped(v, "cd|ab", [y for y in range(1, f.r + 1) if v[y - 1] in "cd"])
                need(v[:4] == "abab" and (not two or v[4] == "c") and f.labels(v)[0] == "c", "claim", k)
            elif k == "B1":
                say("B1")
                need(v[:5] == "ababc" and M[0] == M[-1] == first, "claim", k)
            elif k in ("B2", "B3"):
                say("B2 and B3")
                need(M == L and (k == "B2" or frozenset({4}) in blocks), "claim", k)
            else:
                say("B4 and B5")
                need(frozenset({1}) in blocks and v[0] == "c" and M[0] == first and M[-1] == "b"
                     and star[-1] == first == ("d" if k == "B4" else "b"), "claim", k)
            if k in REFERENCES:
                led.append(v)
            else:
                self.colour(k, v, star=star)
        return led

    def cases_with_zero(self, w: str, names, split: str):
        """As cases(), but A0 comes before the others: they are for the patterns with 2 ≁ 4."""
        if names[0] != "A0":
            yield from self.cases(w, names, split)
            return
        zero, others = self.text.case["A0"], names[1:]
        for blocks in ways(w, split, self.by):
            hits = [i for i in names if condition_holds(self.f, self.text.case[i]["If"], w, blocks)]
            if block_of(blocks, 2) == block_of(blocks, 4):
                need("A0" in hits, "case", f"{w}, {split}: A0 does not apply")
                i = "A0"
            else:
                need(len(hits) == 1 and hits[0] in others, "case", f"{w}, {split}: {hits} apply")
                i = hits[0]
            U = swap_set(self.f, (zero if i == "A0" else self.text.case[i])["Swap"], blocks)
            need(U and is_union(U, blocks), "block", f"{i}: {w}, {sorted(U)}")
            self.counts[i] += 1
            yield i, swapped(w, split, U), blocks

    # ---- all words of the member
    def references(self) -> dict[str, list[set[str]]]:
        """For each constant colouring (standard form) the words it is led to; one set for each way to name c and d."""
        out: dict[str, list[set[str]]] = {}
        for w in self.f.words():
            led = self.c_word(w) if w[2] == "c" else self.a_word(w)
            out.setdefault(standard(w), []).append({standard(v) for v in led})
        need(set(out) == set(constant_words(self.f.r, self.f.merge)), "words", "not all constant colourings")
        need(all(v in out for sets in out.values() for s in sets for v in s), "words", "a reference to no constant word")
        return out

    def theorem(self) -> tuple[int, int]:
        """Returns the number of constant colourings and the length of the longest chain of references."""
        refs = self.references()
        left, rounds = set(refs), 0
        while left:
            now = {w for w in left if not any(s & left for s in refs[w])}
            need(now, "circle", f"{self.f.kind}, {self.f.row}")
            left -= now
            rounds += 1
        return len(refs), rounds


def right_row(m: int, row: str) -> bool:
    """The hypothesis of Theorem T."""
    return m >= 4 and (m % 2 == 1 or m == 4 and "P" in row)


def check_theorem(text: Text, most=(14, 15), small=(10, 11), longest: int = 10) -> None:
    text.says("notation")
    text.says("theorem")
    start, total = time.time(), Counter()
    for by, limits in ((pattern_classes, most), (divisions, small)):
        members = words = chain = 0
        for kind in (1, 2):
            for m in range(4, 12):
                for row in rows_of(m):
                    if right_row(m, row) and ring_size(kind, row) <= limits[kind - 1]:
                        steps = Steps(Front(kind, row), text, by)
                        n, k = steps.theorem()
                        total += steps.counts
                        members, words, chain = members + 1, words + n, max(chain, k)
        print(f"Theorem T, {'patterns' if by is pattern_classes else 'divisions into classes'}: {members} members with ring "
              f"size up to {limits[0]} and {limits[1]}, {words} constant colourings, chains of at most {chain} references; "
              f"{time.time() - start:.0f} s", flush=True)
    need(set(total) == {"rule", "W"} | {x for v in CASES.values() for x in v}, "case", "a case never occurs")
    print("cases used: " + ", ".join(f"{k} {total[k]}" for k in sorted(total)))
    rows = [(kind, row) for kind in (1, 2) for m in range(4, longest + 1) for row in rows_of(m)]
    pairs = {check_safety(Front(*x), text) for x in rows}
    print(f"safety: {len(rows)} members with 4 to {longest} rim vertices in the row, {min(pairs)} to {max(pairs)} pairs; "
          f"{time.time() - start:.0f} s", flush=True)


# --------------------------------------------------------------------------
# the nine configurations
# --------------------------------------------------------------------------

def things(f: Front, text: Text, pairs: int) -> tuple[int, int]:
    """The two counts of the draft."""
    first = f.kind == 1
    rows = [x for x in text.table["CASES W"] if f.row in x["Row"].split(" or ")] if f.m == 4 else []
    count = pairs + 2 + (2 if first else 4) + (1 + len(rows) if rows else 0) + (5 + 1 if first else 7 + 2 + 5)
    used = ["K1", "K2", "A1", "A2", "A3"] + ([] if first else ["K3", "A5", "B2", "B3", "B4", "B5"])
    new = {text.case[k]["h, y₃, y₂, y₁, s"] for k in used}
    # the choices of the words W: the same choice in two lines, or in one line for 5 = c and another for 5 = d, counts once
    words = [w for w in f.words() if w[2] == "c" and set(f.labels(w)) == {"c"}]
    choices = {tuple(given[0][k] for k in FRONT) for x in rows for w in words if (given := window_colours(f, w, x["Result"]))}
    need(not choices & {tuple(x.split(", ")) for x in new}, "count", "a choice of the words W stands in the other tables")
    return count, count + len(new) + len(choices)


def place_in(f: Front, c: Config, K: str, ring: str) -> bool:
    """Are the vertices named in the table of members in the parts of the member f? All lists of neighbours must agree, all
    in one direction."""
    names = ["h", "s", "y₁", "y₂", "y₃"] + [f"x{j}" for j in range(1, f.m + 1)]
    inner, outer = [int(x) for x in re.findall(r"\d+", K)], [int(x) for x in ring.split()]
    if len(inner) != len(names) or len(outer) != f.r != c.r or f.c.n != c.n:
        return False
    to = {f.at[x]: v for x, v in zip(names, inner)} | dict(enumerate(outer, 1))
    if sorted(to.values()) != list(range(1, c.n + 1)):
        return False
    turned = lambda a, b: any(a == b[i:] + b[:i] for i in range(len(b)))
    return any(all(turned([to[y] for y in f.c.adj[f.at[x]]][::step], list(c.adj[v])) for x, v in zip(names, inner))
               for step in (1, -1))


def window_sentence(text: Text) -> str:
    """How many swaps the window of each configuration with m = 4 has."""
    swaps = {}
    for i, row in (("45", "6P6"), ("46", "P66"), ("70", "66P"), ("71", "P66"), ("72", "6P6")):
        n = sum(len(re.split(r", | or ", x["Swap"])) for x in text.table["CASES W"] if row in x["Row"].split(" or "))
        swaps.setdefault(n, []).append(i)
    name = {3: "three", 4: "four", 5: "five", 6: "six"}
    most, *rest = sorted(swaps, reverse=True)
    return f"{name.get(most)} swaps for {listed(swaps[most])}, " + ", ".join(f"{name.get(n)} for {listed(swaps[n])}" for n in rest)


def check_members(cfgs, draft: str, text: Text) -> list[str]:
    """Returns the table of the nine configurations, as computed from its first five columns."""
    from .check_hubs import shape
    rows = [cells(x) for x in marked(draft, "MEMBERS")][2:]
    need([x[0] for x in rows] == [str(i) for i in NINE] and all(len(x) == 8 for x in rows), "member", "the nine")
    out = []
    for row in rows:
        kind = {"first": 1, "second": 2}.get(row[1])
        need(kind and re.fullmatch("[6P]+", row[2]), "member", row[0])
        f, c = Front(kind, row[2]), cfgs[int(row[0]) - 1]
        need(right_row(f.m, f.row) and place_in(f, c, row[3], row[4]), "member", f"{row[0]} is not this member")
        pairs = check_safety(f, text)
        out.append(row[:5] + [pairs, *things(f, text, pairs)])
    # no other configuration of the list is a member
    sizes = {(c.n, c.r) for c in cfgs}
    found = {}
    for kind in (1, 2):
        for m in range(4, 12):
            for row in rows_of(m):
                f = Front(kind, row) if ring_size(kind, row) <= 14 else None
                if f and (f.c.n, f.r) in sizes:
                    found.setdefault((f.c.n, f.r), {})[shape(f.c)] = (kind, row)
    hits = {c.index: found[c.n, c.r][shape(c)] for c in cfgs if (c.n, c.r) in found and shape(c) in found[c.n, c.r]}
    need(sorted(hits) == list(NINE), "member", f"members in the list: {hits}")
    return markdown(["Configuration", "Kind", "Row", "K", "Ring", "Pairs for safety", "Things to check",
                     "By the rule of L011"], out)


# --------------------------------------------------------------------------
# section 5: where the cases stop
# --------------------------------------------------------------------------

def resting_on_w(kind: int, text: Text) -> tuple[int, int, int]:
    """Row 6666. The number of constant colourings, and of those that are W or whose cases lead to W: with the worse and with
    the better way to name c and d."""
    refs_of = Steps(Front(kind, "6666"), text, windows=False)
    refs = refs_of.references()
    out = [len(refs)]
    for all_or_any in (any, all):
        stuck = set(refs_of.open)
        while new := {w for w in refs if w not in stuck and all_or_any(bool(s & stuck) for s in refs[w])}:
            stuck |= new
        out.append(len(stuck))
    return out[0], out[1], out[2]


def beyond_sentences(cfgs, text: Text) -> list[str]:
    from .check_hubs import left_after_steps
    first, second = resting_on_w(1, text), resting_on_w(2, text)
    need(second[1] == second[2], "claim", "6666, second kind")
    merge = ((1, 3, 5, 7), (9, 11))
    left = set()
    for i in (89, 90):
        need(partition_is_safe(cfgs[i - 1], [[x - 1 for x in b] for b in merge]), "safety", str(i))
        left.add(left_after_steps(cfgs[i - 1], merge)[:3])
    need(len(left) == 1, "claim", "89 and 90")
    words, stuck, rest = left.pop()
    return [f"For the row 6666 these are, W included, {first[1]} of the {first[0]} constant words in the first kind and "
            f"{second[1]} of {second[0]} in the second.", f"{first[2]} words are left instead of {first[1]}",
            f"of the {words} constant colourings {stuck} do not extend, and single Kempe steps through constant colourings leave "
            f"{rest} of them"]


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main(args: list[str]) -> int:
    if len(args) > 1 or args and args[0] not in ("theorem", "members", "beyond", "print"):
        print(__doc__)
        return 2
    part, start = args[0] if args else "", time.time()
    try:
        cfgs, draft = parse(), DRAFT.read_text(encoding="utf-8")
        text = Text(draft)
        if part in ("", "members", "print"):
            table = check_members(cfgs, draft, text)
            if part == "print":
                print("\n".join(table + beyond_sentences(cfgs, text)))
                return 0
            compare(draft, "MEMBERS", table)
            need((x := window_sentence(text)) in text.flat, "sentence", f"the draft does not say: {x}")
            print(f"the nine configurations {listed(NINE)}: names, rings, pairs and counts agree; no other configuration of "
                  f"the list is a member; {time.time() - start:.0f} s", flush=True)
        if part in ("", "theorem"):
            check_theorem(text)
            need(text.seen == set(REASONS), "sentence", f"never tested: {set(REASONS) - text.seen}")
        if part in ("", "beyond"):
            for x in beyond_sentences(cfgs, text):
                need(x in text.flat, "sentence", f"the draft does not say: {x}")
            print("section 5: the row 6666 and the configurations 89 and 90 agree")
        if part in ("", "theorem"):
            from .check_merge_walk import consistent
            for i in NINE[:5]:
                row = next(cells(x) for x in marked(draft, "MEMBERS")[2:] if cells(x)[0] == str(i))
                f, c, ring = Front(1 + (row[1] == "second"), row[2]), cfgs[i - 1], [int(x) for x in row[4].split()]
                merge = [[ring[x - 1] for x in b] for b in f.merge]
                need(not consistent(c) & set(constant_words(c.r, merge)), "largest set", str(i))
            print(f"{listed(NINE[:5])}: no constant word is in the largest set with (S3)")
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - start:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
