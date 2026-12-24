"""Check the proofs of the draft L010 (a merge, a colouring rule, a few Kempe steps).

Usage:
  python -m src.check_merge_walk                  everything except the last two lines of this list (about a minute)
  python -m src.check_merge_walk tools            the small lemmas of section 1 and the label words
  python -m src.check_merge_walk families         Theorems A to D, step by step, for all members up to a ring size
  python -m src.check_merge_walk configurations   the files in results/merge_walk/, the rules in words, the merges
  python -m src.check_merge_walk draft            what the draft prints is what is in the files or is computed
  python -m src.check_merge_walk print            the table of results, as it stands in the draft
  python -m src.check_merge_walk ranking [R]      computes the numbers of results/merge_walk_ranking.csv again, for ring
                                                  size at most R (all 496 rows: about six minutes)

The exit code is 0 only if all is right. Do not run with python -O.

results/merge_walk/configuration-NNN.txt, in the numbering of data/rsst/unavoidable.conf:

    configuration 12
    merge {2, 4, 6, 8}
    paths
    | 2, 4 merged (C4) | 2, 12, 4 | ring 3; 10 |                 a pair, a path, what is counted on its two sides
    | 1, 4 in different blocks (C3) | 1, 9, 10, 4 | ... |
    | 3, 4 in different blocks (C1) | common neighbour 10 | |
    | first: 2 and 4 have different images (C3) | ... | ... |    used by C4 in the lines after it
    list
     1. ababababc  split ac | bd, k = 4, window                  the word, the split, 2k change edges, the family
          7                        abababcbc  E bcdcad           positions swapped, result, colours of the vertices of K
          3                        abcbcacac  entry 2            ... or an earlier entry, "(as w)" its standard form
          3                        abdcbababab  common swap      ... or a swap of section 7 of the draft
     2. abcbcacac  split ab | cd, k = 4, fan (helper)            a helper is not constant on the merge

Not every file has a list. What the programs do not check stands in the draft, section 12.
"""
from __future__ import annotations

import csv
import re
import sys
import time
from dataclasses import dataclass, field
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path

from .merge_walk import (Extension, Rejected, change_edges, constant_words, divisions, forced, forced_to,
                         is_colouring, is_union, need, path_shows, pattern_classes, patterns, reach, rename_cd,
                         standard, swapped, unit_sequences, ways)
from .merge_walk_families import bad_labels, closed_places, label_places, theorem_a, theorem_b, theorem_c, theorem_d
from .merge_walk_rules import FAMILY_1, FAMILY_2, RULES, colour_circuit, common_swaps, own_families, rule
from .rsst_format import Config, parse
from .stage3_small_identities import merge_is_safe, partition_is_safe, surely_distinct

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "merge_walk"
RANKING = ROOT / "results" / "merge_walk_ranking.csv"
DRAFTS = (ROOT / "lemmas" / "L010-merge-and-walk.md", ROOT / "notes" / "draft-L010-merge-and-walk.md")

# The 14 results in the order of the draft, then the candidates of section 8 that have a list
RESULTS = (21, 12, 82, 38, 92, 93, 45, 46, 383, 344, 24, 27, 48, 350)
CANDIDATES = (349, 105, 3)
# 105 has a proof in words by now (draft L011, src/check_hubs.py). The list here is an earlier one, with another merge.
# The files of L011 stand in the same folder.
EARLIER = {105: "configuration-105-earlier-list.txt"}
OF_L011 = tuple(f"configuration-{i}.txt" for i in (105, 107, 108, 396))
# The merges of section 8 of which only the number of words and the depth are said
ONE_STEP = {236: ((1, 7, 9, 11), (2, 4, 6)), 390: ((1, 5, 7, 9, 11), (2, 4))}

# The configurations that are members of a family: the theorem, the units, the position of the first ring vertex of the
# text, and the vertices of K that have a name in the text
MEMBERS = {
    21: (theorem_a, (1, 1, 1, 1, 1), 1, "h 12 x 13 14 15 16 17 18"),
    12: (theorem_a, (1, 1, 1, 1), 1, "h 10 x 11 12 13 14 15"),
    82: (theorem_b, (1, 1, 1), 1, "h 12 u 18 w 13 z 19 x 14 15 16 17"),
    38: (theorem_b, (1, 1), 1, "h 10 u 15 w 11 z 16 x 12 13 14"),
    92: (theorem_c, (1, 2, 1, 1), 1, "h 17 y1 14 y2 15 y3 19 x 13 16 20 22 21 18"),
    93: (theorem_c, (2, 1, 1, 1), 1, "h 17 y1 14 y2 15 y3 19 x 13 16 20 22 21 18"),
    45: (theorem_c, (1, 2, 1), 1, "h 15 y1 12 y2 13 y3 17 x 11 14 18 19 16"),
    46: (theorem_c, (2, 1, 1), 1, "h 15 y1 12 y2 13 y3 17 x 11 14 18 19 16"),
    383: (theorem_d, (1, 1, 1), 1, "h 13 u 19 w 14 z 20 z2 21 x 15 16 17 18"),
    344: (theorem_d, (1, 1), 6, "h 15 u 11 w 14 z 13 z2 12 x 17 18 16"),
}


# --------------------------------------------------------------------------
# reading the files
# --------------------------------------------------------------------------

@dataclass
class Entry:
    word: str
    split: str
    k: int
    kind: str
    helper: bool
    lines: list = field(default_factory=list)       # (positions, result, reason)


@dataclass
class Proof:
    index: int
    merge: tuple
    paths: list                                     # the lines of the table of paths
    text: list                                      # the lines of the list
    entries: list

    @property
    def lines(self) -> int:
        return sum(x[2] != "common swap" for e in self.entries for x in e.lines)

    @property
    def commons(self) -> int:
        return sum(x[2] == "common swap" for e in self.entries for x in e.lines)

    @property
    def pairs(self) -> int:
        return sum(not x.startswith("| first") for x in self.paths)


HEAD = re.compile(r" ?(\d+)\. ([abcd]+)  split (ab \| cd|ac \| bd|ad \| bc), k = (\d), "
                  r"(window|fan|tail family|own family)( \(helper\))?")
LINE = re.compile(r"      (\d+(?: \d+)*) +([abcd]+)  (E [abcd]+|entry \d+(?: \(as [abcd]+\))?|common swap)")


def read_entries(lines) -> list[Entry]:
    out: list[Entry] = []
    for ln in lines:
        if m := HEAD.fullmatch(ln):
            need(int(m[1]) == len(out) + 1, "format", f"entry number in {ln}")
            out.append(Entry(m[2], m[3].replace(" ", ""), int(m[4]), m[5], bool(m[6])))
        elif (m := LINE.fullmatch(ln)) and out:
            places = [int(x) for x in m[1].split()]
            need(places == sorted(set(places)), "format", ln)
            out[-1].lines.append((frozenset(places), m[2], m[3]))
        else:
            raise Rejected("format", f"not understood: {ln!r}")
    return out


def read_proof(text: str) -> Proof:
    lines = [x for x in text.split("\n") if x.strip() and not x.startswith("#")]
    need(len(lines) > 3 and lines[2] == "paths", "format", "head of the file")
    m = re.fullmatch(r"configuration (\d+)", lines[0])
    b = re.fullmatch(r"merge ((?:\{\d+(?:, \d+)*\} ?)+)", lines[1])
    need(m and b, "format", "configuration, merge")
    merge = tuple(tuple(int(x) for x in s.split(",")) for s in re.findall(r"\{(.*?)\}", b[1]))
    cut = lines.index("list") if "list" in lines else len(lines)
    return Proof(int(m[1]), merge, lines[3:cut], lines[cut + 1:], read_entries(lines[cut + 1:]))


def read_folder(folder: Path = FOLDER) -> dict[int, Proof]:
    out = {}
    for f in sorted(folder.glob("*.txt")):
        if f.name in OF_L011:
            continue
        p = read_proof(f.read_text(encoding="utf-8"))
        need(f.name == EARLIER.get(p.index, f"configuration-{p.index:03}.txt"), "format", f"file name {f.name}")
        out[p.index] = p
    need(sorted(out) == sorted(RESULTS + CANDIDATES), "format", f"the files are for {sorted(out)}")
    return out


# --------------------------------------------------------------------------
# merges and paths
# --------------------------------------------------------------------------

def check_merge(c: Config, merge) -> None:
    """Disjoint, proper, non-crossing, and safe by the repository's own test of Lemma C."""
    places = [x for b in merge for x in b]
    need(
        len(places) == len(set(places)) and all(1 <= x <= c.r for x in places) and all(len(b) > 1 for b in merge),
        "merge",
    )
    for b in merge:
        need(all((x - y) % c.r not in (1, c.r - 1) for x, y in combinations(b, 2)), "merge", f"{merge} is not proper")
    for a, b in combinations(merge, 2):
        for u, v in combinations(sorted(a), 2):
            need(len({u < x < v for x in b}) == 1, "merge", f"{merge} is crossing")
    need(partition_is_safe(c, [[x - 1 for x in b] for b in merge]), "merge", f"{merge} is not safe")


def one_side(c: Config, text: str) -> list[int]:
    """'14, ring 4' or 'ring 6 and 7' -> the vertices."""
    m = re.fullmatch(r"((?:\d+(?:, )?)*)(?:ring (\d+)(?: and (\d+))?)?", text)
    need(m and text and not text.endswith(", "), "format", f"side {text!r}")
    inner = [int(x) for x in re.findall(r"\d+", m[1])]
    ring = [int(x) for x in m.groups()[1:] if x]
    out = inner + ring
    need(all(x > c.r for x in inner) and all(1 <= x <= c.r for x in ring) and len(set(out)) == len(out), "format", text)
    return out


def check_paths(c: Config, merge, rows) -> None:
    """Every line of a table of paths, counting only the vertices that are named; and that every pair has a line."""
    known, seen = [], []
    for row in rows:
        cells = [x.strip() for x in row.strip().strip("|").split("|")]
        need(len(cells) == 3, "format", row)
        m = re.fullmatch(r"(\d+), (\d+) (merged \(C4\)|in different blocks \(C[13]\))", cells[0])
        first = re.fullmatch(r"first: (\d+) and (\d+) have different images \(C3\)", cells[0])
        need(m or first, "format", row)
        u, w = (int(x) for x in (m or first).groups()[:2])
        kind = "C3" if first else m[3][-3:-1]
        if not first:
            together = any({u, w} <= set(b) for b in merge)
            need(together == (kind == "C4"), "pairs", f"wrong kind: {row}")
            seen.append(frozenset((u, w)))
        if kind == "C1":
            m = re.fullmatch(r"common neighbour (\d+)", cells[1])
            need(m and not cells[2] and int(m[1]) > c.r and {u, w} <= set(c.adj[int(m[1])]) and u != w, "path", row)
            continue
        path = [int(x) for x in cells[1].split(", ")]
        need(all(1 <= x <= c.n for x in path) and (path[0], path[-1]) == (u, w), "path", row)
        sides = [one_side(c, x) for x in cells[2].split("; ")]
        need(len(sides) == 2 and all(sum(x <= c.r for x in s) <= 2 for s in sides), "format", row)
        need(path_shows(c, path, kind, sides, known), "count", row)
        if first:
            known.append({u, w})
    places = [x for b in merge for x in b]
    need(
        len(seen) == len(set(seen)) and set(seen) == {frozenset(p) for p in combinations(places, 2)},
        "pairs",
        "not all",
    )


# --------------------------------------------------------------------------
# lists
# --------------------------------------------------------------------------

def ends(places, r: int) -> frozenset[int]:
    """The ring edges between the positions and the others."""
    return frozenset(i for i in range(1, r + 1) if (i in places) != (i % r + 1 in places))


def families(k: int) -> list[tuple[str, frozenset]]:
    """All windows, fans and tail families for the 2k change edges 0..2k-1: (kind, set of swaps, a swap given by its
    ends)."""
    n, out = 2 * k, []
    for s in range(n):
        out.append(("window", frozenset(frozenset(((s + t) % n, (s + t + 1) % n)) for t in range(k))))
        out.append(("fan", frozenset(frozenset((s, (s + t) % n)) for t in range(1, n, 2))))
        pieces = [{(s + 2 * i) % n, (s + 2 * i + 1) % n} for i in range(k)]
        tails = [frozenset().union(*pieces[j:]) for j in range(1, k)] + [frozenset(((s - 1) % n, s))]
        out.append(("tail family", frozenset(tails)))
    return out


def kinds(word: str, split: str, swaps) -> set[str]:
    """The kinds of families the swaps form. A swap at U and the swap at the other positions of the type of U (whose
    ends are the other change edges) give the same colouring up to renaming."""
    change = change_edges(word, split)
    number = {x: i for i, x in enumerate(change)}
    everything = frozenset(range(len(change)))

    def name(d):
        return min(sorted(d), sorted(everything - d))
    family = sorted(name(frozenset(number[x] for x in ends(U, len(word)))) for U in swaps)
    return {kind for kind, f in families(len(change) // 2) if sorted(map(name, f)) == family}


@lru_cache(maxsize=4096)
def suffices(word: str, split: str, swaps: frozenset) -> bool:
    """For every pattern, and for every division of the arcs into classes, one of the swaps is at a union of blocks."""
    return all(any(is_union(U, blocks) for U in swaps)
               for by in (pattern_classes, divisions) for blocks in ways(word, split, by))


def check_list(c: Config, merge, entries, commons=None) -> set[str]:
    """Every line of a list. Returns the words of the entries that are not helpers. commons(word): the standard forms of
    the results of the common swaps."""
    done: list[str] = []
    extends = Extension(c)
    left = set()
    constant = set(constant_words(c.r, merge))
    for e in entries:
        w, what = e.word, f"entry {len(done) + 1} {e.word}"
        need(len(w) == c.r and standard(w) == w and w not in done, "word", what)
        change = change_edges(w, e.split)
        need(len(change) == 2 * e.k and 2 <= e.k <= 6, "k", what)
        swaps = [U for U, _, _ in e.lines]
        need(swaps and len(set(swaps)) == len(swaps), "swap", what)
        for U, result, reason in e.lines:
            line = f"{what}: {sorted(U)} {result} {reason}"
            need(U <= set(range(1, c.r + 1)) and ends(U, c.r) and ends(U, c.r) <= set(change), "swap", line)
            need(swapped(w, e.split, U) == result, "result", line)
            if reason.startswith("E "):
                need(is_colouring(c, result, dict(enumerate(reason[2:], c.r + 1))), "colouring", line)
            elif reason == "common swap":
                need(commons is not None and standard(result) in commons(w), "common swap", line)
                need(extends(result), "common swap", line)
            else:
                m = re.fullmatch(r"entry (\d+)(?: \(as ([abcd]+)\))?", reason)
                need(
                    int(m[1]) <= len(done) and int(m[1]) >= 1 and done[int(m[1]) - 1] == standard(result),
                    "earlier",
                    line,
                )
                need(m[2] == (None if standard(result) == result else standard(result)), "earlier", line)
        need(suffices(w, e.split, frozenset(swaps)), "family", f"{what}: a pattern allows none of the swaps")
        found = kinds(w, e.split, swaps)
        need(e.kind in found or (e.kind == "own family" and not found), "kind", f"{what}: {found or 'none'}")
        need(e.helper == (w not in constant), "helper", what)
        need(not extends(w), "word", f"{what} extends")
        if not e.helper:
            left.add(w)
        done.append(w)
    return left


# --------------------------------------------------------------------------
# the parts of the check
# --------------------------------------------------------------------------

def check_tools() -> None:
    cases = 0
    for m in range(1, 9):
        for labels in map("".join, product("bcd", repeat=m)):
            both = set("bcd") - {labels[-1]}
            for s in "bcd":
                walk = forced(s, labels)
                need(reach(s, labels)[-1] == (both if walk is None else {walk[-1]}), "Walk Lemma", "(a)")
                cases += 1
            for s, t in combinations("bcd", 2):
                f, g = forced(s, labels), forced(t, labels)
                if f and g:
                    need(set(labels) == set("bcd") - {s, t}, "Walk Lemma", "(b), labels")
                    need((f[-1], g[-1]) == ((s, t) if m % 2 == 0 else (t, s)), "Walk Lemma", "(b), ends")
                need(reach(s + t, labels)[-1] == both, "Walk Lemma", "(c)")
                cases += 1
    print(f"Walk Lemma: {cases} cases with up to 8 labels")

    cases = 0
    two = ["".join(p) for p in combinations("abcd", 2)]
    for m in range(3, 7):
        for lists in product(two, repeat=m):
            can = any(all(q[i] != q[i - 1] for i in range(m)) for q in product(*lists))
            need(can == (not (m % 2 and len(set(lists)) == 1)), "List Lemma", lists)
            if len(set(lists)) > 1:
                q = colour_circuit(list(lists))
                need(all(q[i] != q[i - 1] and q[i] in lists[i] for i in range(m)), "List Lemma", "the way of the proof")
            cases += 1
    print(f"List Lemma: {cases} cases, circuits with 3 to 6 vertices")

    # patterns, counted and made in two ways; arc facts; the three kinds of families
    single = triple = 0
    for k in range(1, 7):
        n = 2 * k
        others = set()
        for p in permutations(range(1, n, 2)):          # the change edge 2i is paired with p[i]
            pairs = [(min(2 * i, q), max(2 * i, q)) for i, q in enumerate(p)]
            if not any(a < x < b < y or x < a < y < b for (a, b), (x, y) in combinations(pairs, 2)):
                others.add(frozenset(pairs))
        need(
            {frozenset(p) for p in patterns(k)} == others and len(others) == (0, 1, 2, 5, 14, 42, 132)[k],
            "patterns",
            k,
        )
        need(set(pattern_classes(k)) <= set(divisions(k)), "patterns", "their blocks are divisions")
        for by in (pattern_classes, divisions):
            for way in by(k):
                of = {arc: set(cl) for cl in way for arc in cl}
                for x in range(n):
                    a1, a2, a3, a4 = ((x + t) % n for t in range(1, 5))
                    if k > 1 and a2 in of[x]:
                        need(of[a1] == {a1}, "arc fact", "(i)")
                        single += 1
                    if k > 2 and a4 in of[x] and a2 not in of[x]:
                        need(of[a2] == {a2} and of[a1] | of[a3] == {a1, a3}, "arc fact", "(ii)")
                        need(by is divisions or of[a1] == {a1, a3}, "arc fact", "(ii), one block")
                        triple += 1
                if k > 1:
                    for kind, family in families(k):
                        need(
                            any(all(is_class_union(d, cl, n) for cl in way) for d in family),
                            "family",
                            f"{kind}, k = {k}",
                        )
    print(
        f"arc facts: {single} and {triple} cases; windows, fans and tail families for k = 2..6: patterns and divisions"
    )

    # the label words named in Theorems C and D
    words = lambda e: ["".join(p) for p in product("bcd", repeat=e)]
    force = lambda a, z, e: {L for L in words(e) if forced_to(a, L, z)}
    need(closed_places(5) == {(2,), (4,), (2, 3, 4)} and closed_places(4) == {(), (2, 3)}, "label words", "Theorem C")
    need(
        {L for L in words(5) if {label_places(L, "c"), label_places(L, "d")} <= closed_places(5)}
        == {"bcbdb", "bdbcb"},
        "label words",
        "both exceptions of Theorem C",
    )
    need((force("c", "c", 3), force("d", "d", 3), force("d", "b", 3))
         == ({"dcb", "bcd"}, {"cdb", "bdc"}, {"ccc", "bbc", "cdd"}), "label words", "Theorem D, three labels")
    need((force("c", "c", 2), force("d", "d", 2), force("d", "b", 2)) == ({"bb", "dd"}, {"bb", "cc"}, {"bd"}),
         "label words", "Theorem D, two labels")
    for e, some in ((3, {"cdb", "cbd", "bcd"}), (2, {"bb", "cc"})):
        need({L for L in bad_labels(e) if rename_cd(L) in bad_labels(e)} == some | {rename_cd(L) for L in some},
             "label words", "T-words of Theorem D")
    print("label words of Theorems C and D: as said")
    print(f"the two families of 344: {own_families()} patterns")


def is_class_union(d: frozenset, cl, n: int) -> bool:
    """Is the class (a tuple of arcs) inside or outside of the positions whose ends are the change edges d? Going
    round, one enters or leaves these positions at each change edge in d; arc a lies between the change edges a-1 and
    a."""
    inside, state = [], False
    for a in range(n):
        inside.append(state)
        state ^= a in d
    return len({inside[a] for a in cl}) == 1


def unit_sequences_ring(ring: int, extra: int, least: int) -> list[tuple[int, ...]]:
    """All sequences of units with 6 <= 2 * len(units) + extra <= ring and at least `least` rim vertices in them."""
    return [u for k in range(1, (ring - extra) // 2 + 1) for u in product((1, 2), repeat=k)
            if sum(u) >= least and 2 * k + extra >= 6]


def check_families(ring: int = 15, small: int = 11) -> None:
    """All members with ring size at most `ring` for A and B, d = 5, 6 for C and d = 5..8 for D, for every pattern; and
    the smaller ones for every division into classes."""
    def run(name, theorem, members, by=pattern_classes):
        t, total, results = time.time(), {}, {}
        for u in members:
            m = theorem(u, by)
            for what, n in m.counts.items():
                total[what] = total.get(what, 0) + n
            results[u] = (m.d, sorted(set(m.failed)))
        even = sum(d % 2 == 0 for d, _ in results.values())
        print(f"Theorem {name}, {'patterns' if by is pattern_classes else 'divisions'}: {len(results)} members "
              f"({even} with d even, {len(results) - even} odd), all steps right; "
              + ", ".join(f"{k} {v}" for k, v in total.items()) + f"; {time.time() - t:.1f} s", flush=True)
        return results

    c_members = [u for d in (5, 6) for u in unit_sequences(d - 1, d)]
    run("A", theorem_a, unit_sequences_ring(ring, 1, 4))
    for k in range(3, (ring - 1) // 2 + 1):             # the remark on rims of fives alone with odd d
        need("Kempe steps" not in theorem_a((2,) * k).counts, "theorem", f"a rim of {2 * k + 1} fives")
    run("B", theorem_b, unit_sequences_ring(ring, 5, 2))
    res_c = run("C", theorem_c, c_members)
    res_d = run("D", theorem_d, [u for d in range(5, 9) for u in unit_sequences(d - 3, d)])
    run("A", theorem_a, unit_sequences_ring(small, 1, 4), divisions)
    run("B", theorem_b, unit_sequences_ring(small, 5, 2), divisions)
    need(run("C", theorem_c, c_members, divisions) == res_c, "theorem", "C with divisions")
    run("D", theorem_d, [u for d in (5, 6) for u in unit_sequences(d - 3, d)], divisions)

    # the sentences about Theorem C and D in sections 4, 5 and 11
    for u, (d, left) in res_c.items():
        if d == 6:
            need(left == ([] if 2 in u else ["abcbdb"]), "theorem", f"C, {u}")
        else:
            some = {"abbbb", "acccc", "ccccc"} | ({"abccb"} if u[0] == u[-1] == 1 else set())
            need(set(left) == some, "theorem", f"C, {u}")
    for u, (d, left) in res_d.items():
        need(bool(left) == (not (d == 6 and 2 in u or u.count(2) == 2 and d == 8)), "theorem", f"D, {u}")
    print(f"rims of 7, 9, ..., {ring} fives alone: every constant colouring extends")
    print(
        "Theorem C, d = 6: words left over only for five sixes. "
        "Theorem D: none for d = 6 with a pair and d = 8 with two"
    )


def member_words(c: Config, index: int, members=MEMBERS) -> tuple[set[str], tuple]:
    """The configuration is the member of the family, with the names of the text; the words left over, in its
    numbering."""
    m = members[index][0](members[index][1])
    to = member_numbers(c, index, m, members)
    back = {v: x for x, v in to.items()}
    left = {standard("".join(w[back[i] - 1] for i in range(1, c.r + 1))) for w in m.left}
    return left, tuple(m.counts.items())


def member_numbers(c: Config, index: int, m, members=MEMBERS) -> dict[int, int]:
    """The numbers in the configuration of the vertices of the member m; refused if the names do not fit."""
    _, _, start, names = members[index]
    at, it = {}, iter(names.split())
    for x in it:
        if x == "x":
            at.update({f"x{j}": int(v) for j, v in enumerate(it)})
        else:
            at[x] = int(next(it))
    to = {m.at[x]: v for x, v in at.items()} | {i: (i + start - 2) % c.r + 1 for i in range(1, c.r + 1)}
    need(m.c.n == c.n and m.r == c.r and set(to) == set(to.values()) == set(range(1, c.n + 1)), "member", index)
    need(all({to[y] for y in m.c.adj[x]} == set(c.adj[to[x]]) for x in to), "member", f"{index} is not this member")
    return to


def one_kempe_step(word: str, good) -> bool:
    """Is there a split such that for every pattern some swap of a union of blocks gives a colouring in `good`?"""
    for split in ("ab|cd", "ac|bd", "ad|bc"):
        if not change_edges(word, split):
            continue
        for blocks in ways(word, split):
            rest = blocks[1:]                           # swapping U or everything else is the same up to renaming
            if not any(good(swapped(word, split, frozenset().union(*(b for i, b in enumerate(rest) if t >> i & 1))))
                       for t in range(1, 1 << len(rest))):
                break
        else:
            return True
    return False


def rounds(words, extends, known) -> int:
    """Removes the words by single Kempe steps into extending words, known words and words removed in an earlier
    round."""
    known, left, n = set(known), set(words), 0
    while left:
        now = {w for w in left if one_kempe_step(w, lambda v: extends(v) or standard(v) in known)}
        need(now, "rounds", f"{len(left)} words are not removed")
        known |= now
        left -= now
        n += 1
    return n


def consistent(c: Config):
    """The largest consistent set, computed by src/reducibility.py, as a set of words."""
    from .reducibility import canonical_colorings, extendable_ids, kempe_orbits, maximal_consistent
    rest = maximal_consistent(c.r, extendable_ids(c.n, c.r, c.adj), kempe_orbits(c.r))
    return {"".join("abcd"[x] for x in w) for w, b in zip(canonical_colorings(c.r), rest) if b}


def check_proof(c: Config, p: Proof) -> dict:
    """One file: merge, paths, list, and that the words the text leaves over are the entries that are not helpers."""
    i = p.index
    check_merge(c, p.merge)
    check_paths(c, p.merge, p.paths)
    extends = Extension(c)
    words = constant_words(c.r, p.merge)
    stuck = {w for w in words if not extends(w)}
    commons = (lambda w: {x[0] for x in common_swaps(i, w)}) if i in (349, 350) else None
    listed = check_list(c, p.merge, p.entries, commons)
    if i in MEMBERS:
        left, _ = member_words(c, i)
    elif i in RULES:
        left = set()
        for w in words:
            v, colours = rule(i, w)
            need(standard(v) == w, "rule", w)
            if colours is None:
                left.add(w)
            else:
                need(is_colouring(c, v, colours), "rule", f"{i}: {v} {colours}")
        need(left == stuck, "rule", f"{i}: a word left over extends")
        if commons:
            for w in left:
                for _, v, colours in common_swaps(i, w):
                    need(is_colouring(c, v, colours), "common swap", f"{i}: {v}")
    else:
        left = stuck                                    # no rule in words is written for 105 and 3
    need(listed == left, "left over", f"{i}: {sorted(listed ^ left)} in the list or left over, not both")
    if i == 344:
        got = {(e.word, e.split, frozenset(x[0] for x in e.lines)) for e in p.entries if e.kind == "own family"}
        need(
            got == {(w, s, frozenset(map(frozenset, f))) for w, s, f in (FAMILY_1, FAMILY_2)},
            "own family",
            "other swaps",
        )
    else:
        need(all(e.kind != "own family" for e in p.entries), "own family", i)
    # a second opinion that does not use the arguments in words
    n = rounds(stuck - {e.word for e in p.entries}, extends, {e.word for e in p.entries})
    need(not consistent(c) & set(words), "consistent set", f"{i}: a constant colouring is in it")
    return dict(ring=c.r, pairs=p.pairs, constant=len(words), stuck=len(stuck), left=len(left), entries=len(p.entries),
                lines=p.lines, commons=p.commons, rounds=n)


def check_configurations(proofs=None) -> dict[int, dict]:
    proofs = proofs or read_folder()
    cfgs = parse()
    out = {}
    for i in RESULTS + CANDIDATES:
        f = out[i] = check_proof(cfgs[i - 1], proofs[i])
        print(
            f"configuration {name_of(i)}: " + ", ".join(f"{k} {v}" for k, v in f.items()),
            flush=True,
        )
    for i, merge in ONE_STEP.items():
        c = cfgs[i - 1]
        check_merge(c, merge)
        extends = Extension(c)
        stuck = {w for w in constant_words(c.r, merge) if not extends(w)}
        need(rounds(stuck, extends, ()) == 1 and len(stuck) == 58, "rounds", i)
        print(f"configuration {i}: {len(stuck)} constant colourings do not extend, each is settled by one Kempe step")
    return out


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------

def name_of(i: int) -> str:
    return f"{i} (earlier list)" if i in EARLIER else f"{i} (candidate)" if i in CANDIDATES else str(i)


def results_table(found: dict[int, dict]) -> list[str]:
    out = ["| Configuration | Ring | Pairs for safety | Constant colourings | Not extending | Left over by the words "
           "| Entries of the list | Lines | Common swaps |", "|---|---|---|---|---|---|---|---|---|"]
    for i in RESULTS + CANDIDATES:
        f = found[i]
        left = "no rule written" if i in (105, 3) else f["left"]
        out.append(
            "| "
            + " | ".join(
                map(
                    str,
                    (
                        name_of(i),
                        f["ring"],
                        f["pairs"],
                        f["constant"],
                        f["stuck"],
                        left,
                        f["entries"],
                        f["lines"],
                        f["commons"],
                    ),
                )
            )
            + " |"
        )
    return out


def marked(text: str, name: str) -> list[str]:
    parts = re.findall(rf"<!-- BEGIN {name} -->\n(.*?)<!-- END {name} -->", text, re.S)
    need(len(parts) == 1, "draft", f"{name} stands there {len(parts)} times")
    return [x for x in parts[0].split("\n") if x.strip() and not x.startswith("```")]


def check_draft(text: str, proofs, found) -> None:
    """The lists, tables and numbers the draft prints."""
    need(marked(text, "TABLE") == results_table(found), "draft", "the table of results")
    names = re.findall(r"<!-- BEGIN ([A-Z]+(?: \d+)?) -->", text)
    lists = [i for i in RESULTS if proofs[i].entries]
    tables = [24, 27, 48, 350]
    need(
        sorted(names) == sorted(["TABLE"] + [f"LIST {i}" for i in lists] + [f"PATHS {i}" for i in tables]),
        "draft",
        names,
    )
    for i in lists:
        need(marked(text, f"LIST {i}") == proofs[i].text, "draft", f"the list of {i} is not that of the file")
        need(re.search(rf"\b{proofs[i].lines} (?:other )?lines", text), "draft", f"number of lines of {i}")
    for i in tables:
        need(marked(text, f"PATHS {i}")[2:] == proofs[i].paths, "draft", f"the paths of {i} are not those of the file")
    # section 8: the table of 350 holds for 349 with two rows changed, and only with them
    c = parse()[348]
    flat = " ".join(text.split())
    new = {(int(a), int(b)): f"| {a}, {b} merged (C4) | {p} | {s} |"
           for a, b, p, s in re.findall(r"for (\d+), (\d+) the path ([\d, ]+) \((?:counted: )?([^)]*)\)", flat)}
    need(set(new) == {(1, 8), (8, 10)}, "draft", "the changed rows for 349")
    rows = []
    for row in proofs[350].paths:
        pair = tuple(int(x) for x in re.findall(r"\d+", row)[:2])
        if pair in new:
            try:
                check_paths(c, (pair,), [row])
            except Rejected as err:
                need(err.reason == "path", "draft", f"349: {err}")
            else:
                raise Rejected("draft", "a row of 350 holds for 349 after all")
        rows.append(new.get(pair, row))
    check_paths(c, proofs[349].merge, rows)
    need(rows == proofs[349].paths, "draft", "the table of 349 is not that of 350 with the changed rows")


def draft_file() -> Path:
    return next(f for f in DRAFTS if f.exists())


# --------------------------------------------------------------------------
# the ranking
# --------------------------------------------------------------------------

def read_ranking() -> list[dict]:
    lines = RANKING.read_text(encoding="utf-8").splitlines()
    need(lines[0].startswith("# "), "ranking", "no line saying how it was computed")
    return list(csv.DictReader(x for x in lines if not x.startswith("#")))


def symmetries(c: Config) -> list[tuple[int, ...]]:
    """The rotations and reflections of the ring that extend to the free completion: position i goes to out[i-1]."""
    out = []
    for turn in (1, -1):
        for s in range(c.r):
            f = {i: (turn * i + s) % c.r + 1 for i in range(1, c.r + 1)}
            # an extension is unique: go round each vertex whose image is known together with that of one neighbour
            todo = [(x, y) for x in range(1, c.r + 1) for y in c.adj[x]]
            good, seen = True, set()
            while todo and good:
                x, y = todo.pop()
                if (x, y) in seen or y not in f:
                    continue
                seen.add((x, y))
                a, b = c.adj[x], c.adj[f[x]]
                if len(a) != len(b) or f[y] not in b:
                    good = False
                    break
                step = turn
                for t in range(len(a)):
                    z, image = a[(a.index(y) + t) % len(a)], b[(b.index(f[y]) + step * t) % len(b)]
                    if f.setdefault(z, image) != image:
                        good = False
                        break
                    todo.append((z, x))
            if good and all({f[y] for y in c.adj[x]} == set(c.adj[f[x]]) for x in range(1, c.n + 1)):
                out.append(tuple(f[i] for i in range(1, c.r + 1)))
    return out


def removal_rounds(c: Config):
    """For every ring colouring in standard form the round in which it is removed if in each round all colourings go
    that one Kempe step removes: 0 for those that extend, 0 as well (and in the set returned second) for those never
    removed.
    """
    import numpy as np
    from .reducibility import canonical_colorings, extendable_ids, kempe_orbits
    r = c.r
    words = canonical_colorings(r)
    inside = np.ones(len(words), dtype=bool)
    inside[extendable_ids(c.n, r, c.adj)] = False
    when = np.zeros(len(words), dtype=np.int64)
    live, n = kempe_orbits(r), 0
    while True:
        n += 1
        three = np.repeat(inside, 3)
        live = [o[three[o].all(axis=1)] for o in live]
        mark = np.zeros(3 * len(words), dtype=bool)
        for o in live:
            mark[o.ravel()] = True
        if r % 2 == 0:                                  # abab...: two of its splits are the same
            mark[1] = mark[2] = mark[1] | mark[2]
        new = inside & mark.reshape(-1, 3).all(axis=1)
        if (new == inside).all():
            break
        when[inside & ~new] = n
        inside = new
    names = ["".join("abcd"[x] for x in w) for w in words]
    return dict(zip(names, when.tolist())), {w for w, b in zip(names, inside) if b}


def safe_merges(c: Config) -> list[list[tuple[int, int]]]:
    """All non-crossing merges that pass Lemma C, each as the list of its merged pairs."""
    r = c.r
    pairs = list(combinations(range(1, r + 1), 2))
    together = {p for p in pairs if merge_is_safe(c, *p)}
    apart = {p for p in pairs if surely_distinct(c, *p)}
    out = []

    def go(i: int, blocks: tuple, open_: tuple) -> None:
        """Positions below i are in blocks; a block in `open_` can still take a position without crossing another
        one."""
        if i > r:
            big = [b for b in blocks if len(b) > 1]
            if big and all(tuple(sorted((x, y))) in apart for a, b in combinations(big, 2) for x in a for y in b):
                out.append([p for b in big for p in combinations(b, 2)])
            return
        go(i + 1, blocks + ((i,),), open_ + (len(blocks),))
        for t, j in enumerate(open_):
            if all((x, i) in together for x in blocks[j]):
                go(i + 1, blocks[:j] + (blocks[j] + (i,),) + blocks[j + 1:], open_[:t + 1])

    go(1, (), ())
    return out


def usable(r: int, merges, words) -> int:
    """The number of merges on which none of the words is constant."""
    import numpy as np
    number = {p: i for i, p in enumerate(combinations(range(1, r + 1), 2))}
    half = lambda ps, h: sum(1 << (number[p] % 40) for p in ps if number[p] // 40 == h)
    have = [np.array([half([p for p in number if w[p[0] - 1] == w[p[1] - 1]], h) for w in words], dtype=np.int64)
            for h in (0, 1, 2)]
    n = 0
    for m in merges:
        hit = np.ones(len(words), dtype=bool)
        for h in (0, 1, 2):
            mask = half(m, h)
            hit &= (have[h] & mask) == mask
        n += not hit.any()
    return n


def check_ranking(max_ring: int) -> None:
    cfgs, t = parse(), time.time()
    rows = [x for x in read_ranking() if int(x["ring"]) <= max_ring]
    order = [c.index for c in sorted(cfgs, key=lambda c: (c.r, c.index)) if c.r <= 13]
    need([int(x["configuration"]) for x in read_ranking()] == order, "ranking", "rows")
    merges = 0
    for x in rows:
        c = cfgs[int(x["configuration"]) - 1]
        need((int(x["ring"]), int(x["interior_vertices"])) == (c.r, c.n - c.r), "ranking", c.index)
        turns = symmetries(c)
        need(int(x["symmetries"]) == len(turns), "ranking", f"{c.index}: symmetries {len(turns)}")
        extends = Extension(c)
        when, never = removal_rounds(c)
        safe = safe_merges(c)
        got = (len(safe), usable(c.r, safe, sorted(never)))
        need(got == (int(x["safe_merges"]), int(x["safe_merges_without_constant_colouring_in_Cprime"])),
             "ranking", f"{c.index}: {got} merges")
        for name in [f"fewest_{i}" for i in range(1, 5)] + ["shallow_1", "shallow_2"]:
            if not x[f"{name}_merge"]:
                continue
            merge = [tuple(int(v) for v in s.split(",")) for s in re.findall(r"\{(.*?)\}", x[f"{name}_merge"])]
            check_merge(c, merge)
            words = constant_words(c.r, merge)
            stuck = {w for w in words if not extends(w)}
            own = [f for f in turns if {frozenset(f[v - 1] for v in b) for b in merge} == set(map(frozenset, merge))]
            classes = {min(standard("".join(w[f[i] - 1] for i in range(c.r))) for f in own) for w in stuck}
            need(not never & set(words), "ranking", f"{c.index} {merge}: a constant colouring is in the consistent set")
            got = (len(words), len(stuck), len(classes), max((when[w] for w in stuck), default=0))
            said = tuple(int(x[f"{name}_{k}"]) for k in
                         ("constant", "not_extending", "not_extending_up_to_symmetry", "least_depth"))
            need(got == said, "ranking", f"{c.index} {merge}: {got}, the table says {said}")
            merges += 1
    print(
        f"ranking: {len(rows)} rows with ring size at most {max_ring}: symmetries, numbers of safe and of "
        f"usable merges as in "
        f"the table; {merges} merges named: safe, usable, their four numbers as in the table; {time.time() - t:.0f} s"
    )
    print("not computed again: the choice of the merges named, the contracts, the lengths of lists")


def main(args: list[str]) -> int:
    parts = ("tools", "families", "configurations", "draft", "print", "ranking")
    if args and args[0] not in parts or len(args) > 1 and args[0] != "ranking":
        print(__doc__)
        return 2
    try:
        if not args or args[0] == "tools":
            check_tools()
        if not args or args[0] == "families":
            check_families()
        if not args or args[0] in ("configurations", "draft", "print"):
            proofs = read_folder()
            found = check_configurations(proofs)
            if args and args[0] == "print":
                print("\n".join(results_table(found)))
            if not args or args[0] == "draft":
                f = draft_file()
                check_draft(f.read_text(encoding="utf-8"), proofs, found)
                print(f"{f.name}: lists, tables of paths and table of results as in the files and as computed")
        if args and args[0] == "ranking":
            check_ranking(int(args[1]) if len(args) > 1 else 13)
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
