"""Check the proofs of the draft L012 (a merge with added edges, lemmas on parts, a list of Kempe steps).

Usage:
  python -m src.check_added_edges             everything (well under a minute)
  python -m src.check_added_edges lists       the files in results/added_edges/
  python -m src.check_added_edges words       the five arguments in words of section 4, with the draft's own rings and words
  python -m src.check_added_edges tables      the tables on the folding merge and on 4, and the example for Lemma 1
  python -m src.check_added_edges draft       what the draft prints is what is in the files or is computed
  python -m src.check_added_edges print       the two tables of the draft, as computed

The exit code is 0 only if all is right. Do not run with python -O. What no program checks stands in the draft, section 9.

results/added_edges/parts.txt has the lemmas on parts. A shape is given by its vertices A, B, ... with the cyclic lists
of their neighbours; numbers are the positions of its ring. Lemma Pn says that its word is never in S(L):

    shape S1, ring 6, A: 1 2 3 B 6; B: A 3 4 5 6
    P1. abacdb  split ad | bc, k = 3, window                    the word, the split, 2k change edges, the family
         3                        abdcdb  E ca                  positions swapped, result, colours of A, B, ...
         4                        abadadb  P3 (as dadabab, read 6 5 4 3 2 1 7)     ... or an earlier lemma, see below
    P3. ababcbc  part B C, colours A = d, ring A 3 4 5 6 7 shows dabcbc: P1 (as bcbadc, read 5 4 3 2 1 6)

results/added_edges/configuration-NNN.txt, in the numbering of data/rsst/unavoidable.conf:

    configuration 6
    ring 9
    merge {2, 4} {6, 8}
    added edges 1-5, 5-9                                        or: added edges none
    neighbours
    10: 12 5 13 14 1 11                                         the cyclic list of each vertex of K
    paths
    | 2, 4 merged (C4) | 2, 15, 4 | ring 3; 10 |                a pair, a path, what is counted on its two sides
    | 1, 4 different (C3) | 1, 10, 12, 4 | 11; 13 |
    | 1, 5 different (C1) | common neighbour 10 | |
    condition (b)                                               only if an added edge has two unmerged ends
    1-5 and {2, 4}: 1                                           the end whose image differs from those of the block
    words
    bcadcdb  allows ad ab abc bc c ac acd ad abd                colours of the vertices of K; letters left at 1, ..., r
       ababcacab ababcacad                                      the words that extend by it, renamed to fit
    left over
       abcbdabab abcbdabac abcbdcbcb                            the words that do not extend, in standard form
    list
    part 13 16, colours 10 = d, 11 = c, 12 = a, 14 = b, 15 = d, ring 7 8 14 10 5 6 shows babdca: P1
     1. abcbcabac (helper)                                      the words that Rule P settles with this part
     3. abcbadcd  as abdbacdc                                   the word, renamed to fit the colours
    10. abcbdabac  split ab | cd, k = 3, window                 as in parts.txt; a helper is not one of the words
         5                        abcbcabac  entry 1
         6                        ababdabad  entry 2 (as ababcabac)                its standard form
    by symmetry
    abcbadbd is entry 1 (as adbdabcb, read 1 8 7 6 5 4 3 2)     the letters at these positions, in this order
    count
    11 pairs, 6 colourings, 1 (no word is missing), 30 lines, 3 lines of P1: 51
    word by word: 79

The files L013-*.txt in the same folder have the same format. They belong to the draft L013 and are checked by
src/check_fans.py, not here; L013-parts.txt goes on from parts.txt.
"""
from __future__ import annotations

import re
import sys
import time
from dataclasses import dataclass, field
from itertools import combinations
from pathlib import Path

from .added_edges import (Disc, allowed_words, border, change_edges, every_pattern, is_ring_colouring, kinds, readings,
                          standard, swap)
from .merge_walk import Rejected, need, path_shows
from .rsst_format import Config, parse
from .stage3_small_identities import merge_is_safe, partition_is_safe, surely_distinct

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "added_edges"
DRAFT = ROOT / "notes" / "draft-L012-added-edges.md"

# in the order of the draft: ring size at most 9, larger, candidates
SMALL = (3, 4, 24, 6, 7, 25, 27, 38, 324)
LARGER = (45, 46, 48, 344, 105, 349, 350, 355, 383)
CANDIDATES = (26, 567, 134, 236, 390)
LIMIT = 60                                          # a list with more things to check is a candidate


# --------------------------------------------------------------------------
# reading the files
# --------------------------------------------------------------------------

@dataclass
class Rule:
    """Rule P: a part, the colours of the other vertices, its ring, the word there, the lemma, a reading."""
    part: tuple
    colours: dict
    ring: tuple
    shows: str
    lemma: str
    renamed: str | None
    read: tuple | None


@dataclass
class Entry:
    name: str                                       # '7' or 'P7'
    word: str
    fitted: str                                     # the word renamed to fit the colours of its rule
    helper: bool = False
    rule: Rule | None = None
    split: str = ""
    k: int = 0
    kind: str = ""
    swaps: list = field(default_factory=list)       # (positions, result, reason, colours or name, renamed, read)


@dataclass
class Proof:
    index: int
    ring: int
    merge: tuple
    edges: tuple
    sections: dict                                  # name -> its lines
    entries: list
    groups: int                                     # how many times a part is named


HEAD = r"([abcd]+)  split (ab \| cd|ac \| bd|ad \| bc), k = (\d), (window|fan|tail family)"
RULE = (r"part ([\w ]+), colours ([\w =,]+), ring ([\w ]+) shows ([abcd]+): (P\d+)"
        r"(?: \(as ([abcd]+), read ([\d ]+)\))?")
SWAP = (r" {5}(\d+(?: \d+)*) +([abcd]+)  (?:E ([abcd]+)|(entry \d+|P\d+)"
        r"(?: \(as ([abcd]+)(?:, read ([\d ]+))?\))?)")
SECTIONS = ("neighbours", "paths", "condition (b)", "words", "left over", "list", "by symmetry", "count")


def name_of(text: str):
    return int(text) if text.isdigit() else text


def places_of(text: str | None):
    return tuple(int(x) for x in text.split()) if text else None


def read_rule(groups) -> Rule:
    part, colours, ring, shows, lemma, renamed, read = groups
    pairs = [x.split(" = ") for x in colours.split(", ")]
    need(all(len(p) == 2 and p[1] in set("abcd") for p in pairs), "format", f"colours {colours}")
    need(len({p[0] for p in pairs}) == len(pairs), "format", f"colours {colours}")
    return Rule(tuple(name_of(x) for x in part.split()), {name_of(x): y for x, y in pairs},
                tuple(name_of(x) for x in ring.split()), shows, lemma, renamed, places_of(read))


def read_entries(lines, prefix: str) -> tuple[list[Entry], int]:
    """The entries of a list. With prefix 'P' these are lemmas, and each has its own part."""
    out: list[Entry] = []
    rule, groups = None, 0
    for ln in lines:
        if m := re.fullmatch(rf" ?({prefix}\d+)\. {HEAD}( \(helper\))?", ln):
            out.append(Entry(m[1], m[2], m[2], bool(m[6]), None, m[3], int(m[4]), m[5]))
            rule = None
        elif (m := re.fullmatch(SWAP, ln)) and out and out[-1].split:
            places = places_of(m[1])
            need(list(places) == sorted(set(places)), "format", ln)
            out[-1].swaps.append((frozenset(places), m[2], m[4], m[3], m[5], places_of(m[6])))
        elif prefix and (m := re.fullmatch(rf"({prefix}\d+)\. ([abcd]+)  {RULE}", ln)):
            out.append(Entry(m[1], m[2], m[2], False, read_rule(m.groups()[2:])))
            groups += 1
        elif not prefix and (m := re.fullmatch(RULE, ln)):
            need(rule is None or out and out[-1].rule is rule, "format", "a part without words")
            rule = read_rule(m.groups())
            groups += 1
        elif rule and (m := re.fullmatch(r" ?(\d+)\. ([abcd]+)(?:  as ([abcd]+))?( \(helper\))?", ln)):
            out.append(Entry(m[1], m[2], m[3] or m[2], bool(m[4]), rule))
        else:
            raise Rejected("format", f"not understood: {ln!r}")
    need(rule is None or out and out[-1].rule is rule, "format", "a part without words")
    return out, groups


def read_lists(lines) -> dict:
    out = {}
    for ln in lines:
        need(m := re.fullmatch(r"(\w+): ([\w ]+)", ln), "format", f"list of neighbours {ln!r}")
        need(name_of(m[1]) not in out, "format", f"two lists for {m[1]}")
        out[name_of(m[1])] = [name_of(x) for x in m[2].split()]
    return out


def lines_of(text: str) -> list[str]:
    return [x for x in text.split("\n") if x.strip() and not x.startswith("#")]


def read_proof(text: str, entries_of=read_entries) -> Proof:
    """entries_of: the reader of the section "list"; only src/ring12_lists.py gives another one."""
    lines = lines_of(text)
    need(len(lines) > 5, "format", "too short")
    m = [re.fullmatch(p, x) for p, x in zip(
        (r"configuration (\d+)", r"ring (\d+)", r"merge ((?:\{\d+(?:, \d+)*\} ?)+)",
         r"added edges (none|\d+-\d+(?:, \d+-\d+)*)"), lines)]
    need(all(m), "format", "head of the file")
    merge = tuple(tuple(int(x) for x in b.split(",")) for b in re.findall(r"\{(.*?)\}", m[2][1]))
    edges = tuple(tuple(int(x) for x in e.split("-")) for e in re.findall(r"\d+-\d+", m[3][1]))
    sections: dict[str, list[str]] = {}
    for ln in lines[4:]:
        if ln in SECTIONS:
            need(ln not in sections, "format", f"section {ln} twice")
            sections[ln] = now = []
        else:
            need(sections, "format", ln)
            now.append(ln)
    need(list(sections) == [s for s in SECTIONS if s in sections]
         and set(SECTIONS) - set(sections) <= {"condition (b)", "by symmetry"}, "format", f"sections {list(sections)}")
    entries, groups = entries_of(sections["list"], "")
    return Proof(int(m[0][1]), int(m[1][1]), merge, edges, sections, entries, groups)


def read_folder(folder: Path = FOLDER) -> dict[int, Proof]:
    out = {}
    for f in sorted(folder.glob("configuration-*.txt")):
        p = read_proof(f.read_text(encoding="utf-8"))
        need(f.name == f"configuration-{p.index:03}.txt", "format", f"file name {f.name}")
        out[p.index] = p
    need(sorted(out) == sorted(SMALL + LARGER + CANDIDATES), "format", f"the files are for {sorted(out)}")
    return out


# --------------------------------------------------------------------------
# lemmas on parts, and the steps of a list
# --------------------------------------------------------------------------

@dataclass
class Lemma:
    name: str
    shape: str
    disc: Disc
    word: str
    lines: int
    uses: set                                       # the lemmas used, directly or by others, and itself


def read_as(disc: Disc, shown: str, renamed, read, word: str, what: str) -> None:
    """shown is the word, up to a renaming, after it has been read through a symmetry of the disc if one is given."""
    need(len(shown) == disc.q, "reading", what)
    if read is not None:
        need(read in disc.turns(), "reading", f"{what}: {read} is no symmetry")
        shown = "".join(shown[i - 1] for i in read)
        need(shown == renamed, "reading", f"{what}: this gives {shown}")
    else:
        need(renamed == (None if standard(shown) == shown else standard(shown)), "reading", f"{what}: (as ...)")
    need(standard(shown) == word, "reading", f"{what}: {standard(shown)} is not {word}")


def check_rule(disc: Disc, rule: Rule, word: str, lemmas: dict, what: str) -> None:
    """Rule P for the word, already renamed to fit the colours."""
    part, col = set(rule.part), rule.colours
    need(part and col and len(part) == len(rule.part) and not part & set(col) and part | set(col) == set(disc.lists),
         "part", f"{what}: the part and the vertices with colours")
    colour = lambda y: col[y] if y in col else word[y - 1]
    for x in col:
        for y in disc.lists[x]:
            need(y in part or col[x] != colour(y), "colours", f"{what}: {x} and {y}")
    need(rule.lemma in lemmas, "earlier", f"{what}: {rule.lemma}")
    lemma = lemmas[rule.lemma]
    need(rule.ring in readings(lemma.disc, disc.lists, part), "part", f"{what}: not the shape of {rule.lemma}")
    need("".join(map(colour, rule.ring)) == rule.shows, "part", f"{what}: the word on the part")
    if rule.read is None:
        need(rule.renamed is None and standard(rule.shows) == lemma.word, "reading", f"{what}: {rule.lemma}")
    else:
        read_as(lemma.disc, rule.shows, rule.renamed, rule.read, lemma.word, what)


def check_step(disc: Disc, e: Entry, earlier: dict, what: str) -> None:
    """A Kempe step. earlier: name -> word, for the entries (lemmas) of the same disc before this one."""
    change = change_edges(e.word, e.split)
    need(len(change) == 2 * e.k >= 4 and len(e.swaps) == e.k, "k", what)
    sets = frozenset(U for U, *_ in e.swaps)
    need(len(sets) == e.k, "swap", what)
    for U, result, name, inside, renamed, read in e.swaps:
        line = f"{what}: {sorted(U)} {result}"
        need(U <= set(range(1, disc.q + 1)) and border(U, disc.q) and border(U, disc.q) <= set(change), "swap", line)
        need(swap(e.word, e.split, U) == result, "result", line)
        if inside is not None:
            need(len(inside) == len(disc.vertices) and disc.fits(result, dict(zip(disc.vertices, inside))),
                 "colouring", line)
        else:
            name = name.removeprefix("entry ")
            need(name in earlier, "earlier", f"{line}: {name}")
            read_as(disc, result, renamed, read, earlier[name], line)
    need(every_pattern(e.word, e.split, sets), "family", f"{what}: a pattern allows none of the swaps")
    need(e.kind in kinds(e.word, e.split, sets), "kind", f"{what}: no {e.kind}")


def check_word(disc: Disc, w: str, known, what: str) -> None:
    need(is_ring_colouring(w, disc.q) and standard(w) == w and w not in known, "word", what)
    need(not disc.extends(w), "word", f"{what} extends")


def read_parts(text: str) -> dict[str, Lemma]:
    """Reads and checks the lemmas on parts."""
    lemmas: dict[str, Lemma] = {}
    lines = lines_of(text)
    heads = [i for i, ln in enumerate(lines) if ln.startswith("shape ")] + [len(lines)]
    need(heads[0] == 0, "format", "parts.txt")
    for n, (i, j) in enumerate(zip(heads, heads[1:]), 1):
        need(m := re.fullmatch(rf"shape S{n}, ring (\d+), (.*)", lines[i]), "format", lines[i])
        disc = Disc(int(m[1]), read_lists(m[2].split("; ")))
        need(disc.vertices == list("ABCDEFGH"[:len(disc.vertices)]), "format", lines[i])
        disc.check()
        own: dict[str, str] = {}
        for e in read_entries(lines[i + 1:j], "P")[0]:
            what = f"{e.name} {e.word}"
            need(e.name == f"P{len(lemmas) + 1}", "format", f"number of {what}")
            check_word(disc, e.word, own.values(), what)
            if e.rule:
                check_rule(disc, e.rule, e.word, lemmas, what)
                used = {e.rule.lemma}
            else:
                check_step(disc, e, own, what)
                used = {name for _, _, name, *_ in e.swaps if name}
            uses = {e.name}.union(*(lemmas[x].uses for x in used))
            lemmas[e.name] = Lemma(e.name, f"S{n}", disc, e.word, e.k if e.split else 1, uses)
            own[e.name] = e.word
    return lemmas


# --------------------------------------------------------------------------
# the merge, the added edges and the paths
# --------------------------------------------------------------------------

def check_drawable(r: int, merge, edges) -> None:
    """Proper blocks and added edges that can be drawn without crossing."""
    places = [x for b in merge for x in b]
    ends = [x for e in edges for x in e]
    need(merge and all(len(b) > 1 and list(b) == sorted(b) for b in merge) and len(places) == len(set(places)), "merge")
    need(all(1 <= x <= r for x in places + ends), "merge")
    near = lambda x, y: (x - y) % r in (0, 1, r - 1)
    need(not any(near(x, y) for b in merge for x, y in combinations(b, 2)), "merge", "not proper")
    need(not any(near(x, y) or any({x, y} <= set(b) for b in merge) for x, y in edges)
         and len({frozenset(e) for e in edges}) == len(edges), "merge", "added edge")
    # the hulls and the segments cross exactly if two of their chords do
    chords = [(sorted(p), i) for i, b in enumerate(merge) for p in combinations(b, 2)]
    chords += [(sorted(e), len(merge) + i) for i, e in enumerate(edges)]
    for ((a, b), i), ((x, y), j) in combinations(chords, 2):
        need(i == j or not (a < x < b < y or x < a < y < b), "crossing", f"{a}, {b} and {x}, {y}")


def side_of(c: Config, text: str) -> set[int]:
    """'14, ring 4' or 'ring 1 and 3' -> the vertices."""
    need(m := re.fullmatch(r"((?:\d+, )*\d+)?(?:(?:^|, )ring (\d+)(?: and (\d+))?)?", text), "format", f"side {text!r}")
    inner = [int(x) for x in (m[1] or "").split(", ") if x]
    ring = [int(x) for x in m.groups()[1:] if x]
    out = set(inner + ring)
    need(out and len(out) == len(inner + ring) and all(c.r < x <= c.n for x in inner)
         and all(1 <= x <= c.r for x in ring), "format", f"side {text!r}")
    return out


def check_paths(c: Config, merge, edges, rows, ends_b, shown_before=()) -> int:
    """Every row by itself, with only the vertices named; then that nothing is missing: the safety of the merge and the
    conditions (a) and (b) of Lemma 1. Returns the number of tests for (b). shown_before: pairs already shown different by
    C3, which a later row may use (only src/ring11_sides.py gives any)."""
    different, together, by_c3 = set(), set(), [set(p) for p in shown_before]
    for row in rows:
        cells = [x.strip() for x in row.strip().strip("|").split("|")]
        need(len(cells) == 3 and (m := re.fullmatch(r"(\d+), (\d+) (merged \(C4\)|different \(C([13])\))", cells[0])),
             "format", row)
        u, w = int(m[1]), int(m[2])
        pair = frozenset((u, w))
        need(1 <= min(u, w) and max(u, w) <= c.r and len(pair) == 2 and pair not in different | together, "pairs", row)
        if m[4] == "1":
            need(x := re.fullmatch(r"common neighbour (\d+)", cells[1]), "format", row)
            need(not cells[2] and c.r < int(x[1]) <= c.n and pair <= set(c.adj[int(x[1])]), "path", row)
        else:
            need(re.fullmatch(r"\d+(, \d+)+", cells[1]) and cells[2].count("; ") == 1, "format", row)
            path = [int(x) for x in cells[1].split(", ")]
            need(all(1 <= x <= c.n for x in path) and (path[0], path[-1]) == (u, w), "path", row)
            sides = [side_of(c, x) for x in cells[2].split("; ")]
            need(path_shows(c, path, "C3" if m[4] else "C4", sides, by_c3), "count", row)
        if m[4]:
            need(not any(pair <= set(b) for b in merge) and surely_distinct(c, u, w), "pairs", row)
            different.add(pair)
            if m[4] == "3":
                by_c3.append(set(pair))
        else:
            need(any(pair <= set(b) for b in merge) and merge_is_safe(c, u, w), "pairs", row)
            together.add(pair)
    need(together == {frozenset(p) for b in merge for p in combinations(b, 2)}, "missing", "a pair in one block")
    apart = lambda x, y: (x - y) % c.r in (1, c.r - 1) or frozenset((x, y)) in different
    for b, d in combinations(merge, 2):
        need(all(apart(x, y) for x in b for y in d), "missing", f"a pair in {b} and {d}")
    need(partition_is_safe(c, [[x - 1 for x in b] for b in merge]), "missing", "the merge is not safe")
    block = lambda x: next((b for b in merge if x in b), (x,))
    wanted = {}
    for x, y in edges:
        need(all(apart(u, w) for u in block(x) for w in block(y)), "missing", f"condition (a) for {x}-{y}")
        if len(block(x)) == len(block(y)) == 1:
            wanted.update({(x, y, b): None for b in merge})
    for ln in ends_b:
        need(m := re.fullmatch(r"(\d+)-(\d+) and \{([\d, ]+)\}: (\d+)", ln), "format", ln)
        b, x = tuple(int(v) for v in m[3].split(", ")), int(m[4])
        key = int(m[1]), int(m[2]), b
        need(key in wanted and wanted[key] is None and x in key[:2], "condition (b)", ln)
        need(all(apart(x, z) for z in b), "condition (b)", ln)
        wanted[key] = x
    need(None not in wanted.values(), "condition (b)", "a line is missing")
    return len(wanted)


# --------------------------------------------------------------------------
# one configuration
# --------------------------------------------------------------------------

def disc_of(c: Config) -> Disc:
    return Disc(c.r, {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)})


def same_list(a, b) -> bool:
    return any(a == b[i:] + b[:i] for i in range(len(b)))


def check_words(disc: Disc, words: list[str], lines, left) -> tuple[int, int]:
    """The words that are said to extend do, and with those left over they are all. Returns the number of words that
    extend and of colourings."""
    done, inside, allows, colourings = [], None, [], 0
    for ln in lines:
        if m := re.fullmatch(r"([abcd]+)  allows ([abcd ]+)", ln):
            need(len(m[1]) == len(disc.vertices), "colouring", ln)
            inside = dict(zip(disc.vertices, m[1]))
            allows = m[2].split(" ")
            free = ["".join(x for x in "abcd" if all(inside[v] != x for v in disc.vertices if y in disc.lists[v]))
                    for y in range(1, disc.q + 1)]
            need(allows == free, "colouring", f"{ln}: allowed are {free}")
            colourings += 1
        else:
            need(inside and re.fullmatch(r"   [abcd]+(?: [abcd]+)*", ln), "format", ln)
            for w in ln.split():
                need(len(w) == disc.q and all(x in a for x, a in zip(w, allows)) and disc.fits(w, inside),
                     "colouring", f"{w} does not fit")
                done.append(standard(w))
    need(len(set(done)) == len(done) and len(set(left)) == len(left) and not set(done) & set(left), "words", "twice")
    need(sorted(done + left) == words, "words", f"not all words: {sorted(set(words) ^ set(done + left))[:5]}")
    need(not any(disc.extends(w) for w in left), "words", "a word left over extends")
    return len(done), colourings


def check_front(c: Config, p: Proof, paths=check_paths) -> dict:
    """Everything in a file before the list: neighbours, merge, paths, conditions, words. Used by src/second_lists.py too."""
    r, s = c.r, p.sections
    need(p.ring == r >= 6, "ring", str(p.index))
    lists = read_lists(s["neighbours"])
    need(list(lists) == list(range(r + 1, c.n + 1)) and all(same_list(lists[v], list(c.adj[v])) for v in lists),
         "neighbours", f"{p.index}: not the lists of the data file")
    # as section 1 says: the only edges between ring vertices are those of the ring
    need(all({y for y in c.adj[x] if y <= r} == {x % r + 1, (x - 2) % r + 1} for x in range(1, r + 1)), "ring")
    disc = Disc(r, lists)
    disc.check()
    check_drawable(r, p.merge, p.edges)
    tests_b = paths(c, p.merge, p.edges, s["paths"], s.get("condition (b)", []))
    need(("condition (b)" in s) == (tests_b > 0), "condition (b)", "the section")

    words = sorted(allowed_words(r, p.merge, p.edges))
    left = [w for ln in s["left over"] for w in ln.split()]
    extending, colourings = check_words(disc, words, s["words"], left)
    return {"disc": disc, "tests_b": tests_b, "words": words, "left": left, "extending": extending, "colourings": colourings}


def check_proof(c: Config, p: Proof, lemmas: dict[str, Lemma], candidate: bool | None = None, paths=check_paths,
                step=check_step) -> dict:
    """Everything in a file. Returns the numbers for the table. candidate: is it said to have more than LIMIT things to
    check? If this is not given, the lists CANDIDATES of L012 decide. paths: the check of the section "paths". step: the check
    of one Kempe step of the list."""
    r, s = c.r, p.sections
    front = check_front(c, p, paths)
    disc, tests_b, words, left, extending, colourings = (front[k] for k in ("disc", "tests_b", "words", "left", "extending", "colourings"))

    earlier: dict[str, str] = {}
    settled, used = set(), set()
    swaps = in_groups = 0
    for e in p.entries:
        what = f"{p.index}, entry {e.name} {e.word}"
        need(e.name == str(len(earlier) + 1), "format", f"number of {what}")
        check_word(disc, e.word, earlier.values(), what)
        if e.rule:
            need(is_ring_colouring(e.fitted, r) and standard(e.fitted) == e.word, "word", f"{what}: as {e.fitted}")
            check_rule(disc, e.rule, e.fitted, lemmas, what)
            used |= lemmas[e.rule.lemma].uses
            in_groups += 1
        else:
            step(disc, e, earlier, what)
            swaps += e.k
        need(e.helper == (e.word not in left), "helper", what)
        if not e.helper:
            settled.add(e.word)
        earlier[e.name] = e.word
    symmetric = s.get("by symmetry", [])
    for ln in symmetric:
        need(m := re.fullmatch(r"([abcd]+) is entry (\d+) \(as ([abcd]+), read ([\d ]+)\)", ln), "format", ln)
        need(m[1] in left and m[1] not in settled, "words", ln)
        need(m[2] in earlier, "earlier", ln)
        read_as(disc, m[1], m[3], places_of(m[4]), earlier[m[2]], f"{p.index}: {ln}")
        settled.add(m[1])
    need(settled == set(left), "words", f"{p.index}: not settled: {sorted(set(left) - settled)}")

    lines = swaps + p.groups + len(symmetric)
    of_parts = sum(lemmas[x].lines for x in used)
    pairs = len(s["paths"])
    total = pairs + colourings + 1 + lines + of_parts
    by_word = pairs + extending + 1 + swaps + in_groups + len(symmetric) + of_parts
    names = ", ".join(sorted(used, key=lambda x: int(x[1:])))
    said = [f"{pairs} pairs, {colourings} colouring{'s' * (colourings > 1)}, 1 (no word is missing), {lines} lines"
            + f", {of_parts} lines of {names}" * bool(used) + f": {total}", f"word by word: {by_word}"]
    need(s["count"] == said, "count", f"{p.index}: computed {said}")
    need((total > LIMIT) == (p.index in CANDIDATES if candidate is None else candidate), "count", f"{p.index}: result or candidate")
    return {"ring": r, "words": len(words), "left": len(left), "total": total, "by_word": by_word, "tests_b": tests_b,
            "pairs": pairs, "kinds": [e.kind for e in p.entries if e.split], "used": used, "settled": set(earlier.values())}


def check_all(cfgs, proofs, lemmas) -> dict[int, dict]:
    found = {i: check_proof(cfgs[i - 1], p, lemmas) for i, p in proofs.items()}
    need(set().union(*(f["used"] for f in found.values())) == set(lemmas), "lemmas", "a lemma is not used")
    return found


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main(args: list[str]) -> int:
    from . import added_edges_draft as draft
    from .added_edges_words import check_arguments
    if len(args) > 1 or args and args[0] not in ("lists", "words", "tables", "draft", "print"):
        print(__doc__)
        return 2
    part = args[0] if args else ""
    t = time.time()
    try:
        cfgs = parse()
        lemmas = read_parts((FOLDER / "parts.txt").read_text(encoding="utf-8"))
        shapes = {x.shape for x in lemmas.values()}
        print(f"parts: {len(shapes)} shapes, {len(lemmas)} lemmas, {sum(x.lines for x in lemmas.values())} lines")
        found = check_all(cfgs, read_folder(), lemmas)
        for i, f in found.items():
            print(f"{i}: ring {f['ring']}, {f['words']} words, {f['left']} left over, {f['total']} things to check, "
                  f"word by word {f['by_word']}" + ", candidate" * (i in CANDIDATES))
        print(f"{len(found)} files, {sum(f['tests_b'] for f in found.values())} tests for condition (b); "
              f"{time.time() - t:.1f} s", flush=True)
        text = DRAFT.read_text(encoding="utf-8")
        if part in ("", "words", "draft", "print"):
            counts = check_arguments(cfgs, lemmas, read_folder(), text)
        if part in ("", "tables", "print"):
            fold = draft.folding_table(cfgs)
            draft.check_four(cfgs)
            draft.check_example()
        if part in ("", "tables"):
            draft.compare(text, "FOLDING", fold)
        if part in ("", "draft"):
            draft.check_draft(text, cfgs, read_folder(), found, counts)
        if part == "print":
            print("\n".join(draft.results_table(read_folder(), found, counts) + [""] + fold))
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
