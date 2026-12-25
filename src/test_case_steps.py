"""Damage tests and second ways of computing, for src/check_case_steps.py and its helpers. The draft is L015.

Usage:  python -m src.test_case_steps         (about three minutes; exit code 0 only if all is right)

1. The second way comes first. It reads the files with its own reader and uses nothing of the checker: patterns are
   non-crossing divisions of the arcs, symmetries and shapes are found by trying maps, extensions by trying colours. It
   follows every lemma, part, table and step of every file and counts anew. It does not read the sections "paths" and
   "condition (b)", and does not ask whether something is superfluous.
2. Every file is damaged at every line, one place at a time. Each damage must be refused, for a reason expected. If one is not
   refused, the second way has to accept the new file as well; it is then counted as harmless. A sample of the refused
   ones is given to the second way, which has to refuse them too.
3. The printed parts of the draft are damaged, and the claims of sections 6 and 8 are changed.
4. Which lemmas stand in L012 and which symmetries respect the reducer, in a second way. For configuration 36: the tests C1, C3 and C4 of Lemma C for all pairs, from triangles; the numbers of section 8, by all
   sets of added edges instead of the largest ones; and the statement in italics in the proof of the Remark, for all parts.
"""
from __future__ import annotations

import random
import re
import sys
import time
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product

from . import case_steps_claims as claims
from . import check_case_steps
from . import case_steps_draft as draft
from .added_edges import Disc
from .check_case_steps import (FIRST, FOLDER, SECOND, check_files, check_proof, file_name, read_folder, read_library,
                               read_proof)
from .merge_walk import Rejected, need
from .rsst_format import parse

SEEN: Counter = Counter()
HARMLESS: Counter = Counter()
BOTH: Counter = Counter()
# what the second way does not look at: whether a shape is a disc, whether something is superfluous or settled twice, whether
# the numbers and forms are as the format has them
NOT_SECOND = {"disc", "superfluous", "word", "format", "reading", "symmetry"}


# --------------------------------------------------------------------------
# 1. the second way
# --------------------------------------------------------------------------

EXCHANGE = str.maketrans("abcd", "badc")


def right(x, *what) -> None:
    if not x:
        raise Rejected("second way", " ".join(map(str, what)))


@lru_cache(maxsize=None)
def form(w: str) -> str:
    """The word with its letters named a, b, c, d in the order in which they occur."""
    seen = "".join(dict.fromkeys(w))
    return w.translate(str.maketrans(seen, "abcd"[:len(seen)]))


@lru_cache(maxsize=None)
def divisions(n: int) -> tuple:
    """All ways to divide 0, ..., n-1 into blocks without a crossing, as tuples of block names (the least element)."""
    if n == 0:
        return ((),)
    out = []
    for size in range(1, n + 1):
        for rest in combinations(range(1, n), size - 1):
            block = (0,) + rest
            gaps = [range(a + 1, b) for a, b in zip(block, block[1:] + (n,))]
            for some in product(*(divisions(len(g)) for g in gaps)):
                name = dict.fromkeys(block, 0)
                for g, d in zip(gaps, some):
                    name |= {g[i]: g[x] for i, x in enumerate(d)}
                out.append(tuple(name[i] for i in range(n)))
    return tuple(out)


@lru_cache(maxsize=None)
def second_patterns(w: str) -> tuple:
    """For every pattern of the split ab | cd the name of the block at each position. A pattern is a division of the ab arcs
    without a crossing; two cd arcs are in one block if no ab block separates them."""
    kind = [x in "ab" for x in w]
    n = len(w)
    start = next((i for i in range(n) if kind[i] != kind[i - 1]), None)
    if start is None:
        return ((0,) * n,)
    arc, k = {}, -1
    for i in range(start, start + n):
        k += kind[i % n] != kind[i - 1 if i <= n else i - n - 1]
        arc[i % n] = k
    m = (k + 1) // 2                                # the arcs 0, 2, 4, ... are of one kind and 1, 3, 5, ... of the other
    out = []
    for d in divisions(m):
        same = lambda i, j: all(len({i <= x < j for x in range(m) if d[x] == b}) == 1 for b in set(d))
        # arc 2i+1 lies between the even arcs i and i+1; two of them are together if no even block is on both sides
        odd = [next(i for i in range(j + 1) if i == j or same(i + 1, j + 1)) for j in range(m)]
        out.append(tuple(("even", d[a // 2]) if a % 2 == 0 else ("odd", odd[a // 2]) for a in (arc[i] for i in range(n))))
    return tuple(out)


def exchanged(w: str, pattern: tuple, places) -> str:
    some = {pattern[p - 1] for p in places}
    return "".join(x.translate(EXCHANGE) if b in some else x for x, b in zip(w, pattern))


def turned(a: list, b: list) -> bool:
    return len(a) == len(b) and any(a[i:] + a[:i] == b for i in range(len(a)))


def carries(shape: dict, target: dict, places) -> bool:
    """Is there a one-to-one map of the vertices that, with position i going to places[i-1], carries the cyclic lists of `shape`
    to those of `target`, all in the same direction or all reversed?"""
    names = list(shape)
    if len(shape) != len(target):
        return False
    for step in (1, -1):
        def go(k: int, to: dict) -> bool:
            if k == len(names):
                return all(turned([to[y] if y in shape else places[y - 1] for y in shape[x]], list(target[to[x]])[::step])
                           for x in names)
            return any(go(k + 1, {**to, names[k]: y}) for y in target
                       if y not in to.values() and len(target[y]) == len(shape[names[k]]))
        if go(0, {}):
            return True
    return False


class Plane:
    """A disc for the second way: the lists, the ring size, symmetries and extensions, remembered."""

    def __init__(self, q: int, lists: dict):
        self.q, self.lists, self.turn, self.known = q, lists, {}, {}
        self.names = sorted(lists)

    def symmetry(self, places: tuple) -> bool:
        if places not in self.turn:
            self.turn[places] = sorted(places) == list(range(1, self.q + 1)) and carries(self.lists, self.lists, places)
        return self.turn[places]

    def fits(self, w: str, colours: str) -> bool:
        if len(colours) != len(self.names) or len(w) != self.q:
            return False
        inside = dict(zip(self.names, colours))
        return all(inside[x] != (inside[y] if y in inside else w[y - 1]) for x in inside for y in self.lists[x])

    def extends(self, w: str) -> bool:
        if w not in self.known:
            free = {x: [s for s in "abcd" if all(y in self.lists or w[y - 1] != s for y in self.lists[x])] for x in self.lists}

            def go(done: dict) -> bool:
                rest = [x for x in free if x not in done]
                if not rest:
                    return True
                x = min(rest, key=lambda v: sum(all(done.get(y) != s for y in self.lists[v]) for s in free[v]))
                return any(go({**done, x: s}) for s in free[x] if all(done.get(y) != s for y in self.lists[x]))
            self.known[w] = go({})
        return self.known[w]


@lru_cache(maxsize=None)
def words_of(q: int, merge: tuple, edges: tuple) -> frozenset:
    """Tries all colourings of the ring."""
    out = set()

    def go(w: str) -> None:
        i = len(w)
        if i == q:
            if w[0] != w[-1] and all(len({w[x - 1] for x in b}) == 1 for b in merge) and all(w[x - 1] != w[y - 1] for x, y in edges):
                out.add(form(w))
            return
        for s in "abcd"[:len(set(w)) + 1]:
            if w[-1:] != s:
                go(w + s)

    go("")
    return frozenset(out)


REFERENCE = re.compile(r"([abcd]+)(?: \(as ([abcd]+)(?:, read ([\d ]+))?\))?(?:, |$)")
FACES: dict = {}                                    # (lists of the part, ring, name of the lemma) -> is it the shape


def second_references(plane: Plane, text: str) -> list[tuple[str, str]]:
    """(the word, the standard form of what it is read as)"""
    out, end = [], 0
    while end < len(text):
        m = REFERENCE.match(text, end)
        right(m, "reference", text)
        end, (w, v, read) = m.end(), m.groups()
        right(len(w) == plane.q, "length", w)
        if read:
            places = tuple(map(int, read.split()))
            right(plane.symmetry(places) and v == "".join(w[i - 1] for i in places), "symmetry", text)
        else:
            right(v is None and form(w) == w or v is not None and v == form(w) != w, "as", text)
        out.append((w, form(v or w)))
    return out


def second_part(plane: Plane, text: str, library: dict) -> tuple[set, dict, list, str, str]:
    m = re.fullmatch(r"([\w ]+), colours (.+), ring ([\w ]+) shows ([abcd]+): (Q\d+)( \(as .*\))?", text)
    right(m, "part", text)
    name = lambda x: int(x) if x.isdigit() else x
    part = [name(x) for x in m[1].split()]
    colour = {name(x[:-4]): x[-1] for x in m[2].split(", ")}
    ring = [name(x) for x in m[3].split()]
    right(m[5] in library and len(set(part)) == len(part) and not set(part) & set(colour) and set(part) | set(colour) <= set(plane.lists)
          and len(colour) == m[2].count(" = ") and re.fullmatch(r"\w+ = [abcd](, \w+ = [abcd])*", m[2]), "part", text)
    other, word = library[m[5]]["plane"], library[m[5]]["word"]
    right(len(ring) == other.q == len(m[4]), "ring of the part", text)
    key = tuple(sorted((x, tuple(plane.lists[x])) for x in part)), tuple(ring), m[5]
    if key not in FACES:
        FACES[key] = carries(other.lists, {x: plane.lists[x] for x in part}, ring)
    right(FACES[key], "shape", text)
    right(second_references(other, m[4] + (m[6] or ""))[0][1] == word, "word of the lemma", text)
    return set(part), colour, ring, m[4], m[5]


def shown(plane: Plane, w: dict, colour: dict, ring, word: str) -> bool:
    have = {**w, **colour}
    return all(have.get(y) != colour[x] for x in colour for y in plane.lists[x]) and "".join(have.get(y, "?") for y in ring) == word


def second_step(plane: Plane, words, body, target) -> tuple[int, int]:
    """Follows a step; target(name) gives the words settled under this name. Returns lines and results."""
    cases = []
    for ln in body:
        if ln.startswith("        "):
            right(cases, ln)
            name, _, rest = ln.strip().partition(": ")
            cases[-1][1].append((name, rest))
        else:
            m = re.fullmatch(r"     (?:if (\d+) (~|!~|=|!=) (\w+)|otherwise|always): swap D\((\d+)\)(?: u D\((\d+)\))?", ln)
            right(m, "case", ln)
            right("otherwise" not in ln or cases, ln)
            cases.append((m, []))
    right(cases and all(c[0][1] for c in cases[:-1]) and not cases[-1][0][1], "the last case, and only this one, has no condition")
    right(all(1 <= int(x) <= plane.q for m, _ in cases for x in m.groups() if x and x.isdigit()), "position")
    right(all((m[2] in ("=", "!=")) == (m[3] in "abcd") for m, _ in cases if m[1]), "condition")
    got, pairs = [set() for _ in cases], set()
    for w in words:
        for p in second_patterns(w):
            for (m, _), some in zip(cases, got):
                if m[1]:
                    i = int(m[1]) - 1
                    yes = p[i] == p[int(m[3]) - 1] if "~" in m[2] else w[i] == m[3]
                    if yes == ("!" in m[2]):
                        continue
                v = exchanged(w, p, [int(x) for x in (m[4], m[5]) if x])
                some.add(v)
                pairs.add((w, form(v)))
                break
    for (m, lines), some in zip(cases, got):
        said = []
        for name, rest in lines:
            if name.startswith("E "):
                right(all(plane.fits(w, name[2:]) for w in rest.split(", ")), "colours", name, rest)
                said += rest.split(", ")
            else:
                for w, v in second_references(plane, rest):
                    right(v in target(name), name, rest)
                    said.append(w)
        right(some and sorted(said) == sorted(some), m[0], "results", sorted(set(said) ^ some))
    return sum(len(x) for _, x in cases), len(pairs)


def grouped(lines) -> list[tuple[str, list]]:
    out: list = []
    for ln in lines:
        if ln.startswith("     "):
            right(out, ln)
            out[-1][1].append(ln)
        else:
            out.append((ln, []))
    return out


def second_library(text: str) -> dict:
    library: dict = {}
    for head, body in grouped(x for x in text.split("\n") if x.strip()):
        if m := re.fullmatch(r"shape \d+, ring (\d+), (.+)", head):
            lists = {ln.split(": ")[0]: [int(y) if y.isdigit() else y for y in ln.split(": ")[1].split()] for ln in m[2].split("; ")}
            plane = Plane(int(m[1]), lists)
            right(all(x in lists[y] for x in lists for y in lists[x] if y in lists), "lists", head)
            continue
        m = re.fullmatch(r"(Q\d+)\. ([abcd]+)(?:  part (.+))?", head)
        right(m and len(m[2]) == plane.q and m[1] not in library, head)
        w = m[2]
        if m[3]:
            part, colour, ring, word, lemma = second_part(plane, m[3], library)
            right(part | set(colour) == set(plane.lists) and shown(plane, dict(enumerate(w, 1)), colour, ring, word), head)
            lines, results, direct = 1, 1, {lemma}
        else:
            direct = set()

            def target(name):
                right(name in library and library[name]["plane"] is plane, name)
                direct.add(name)
                return {library[name]["word"]}
            lines, results = second_step(plane, [w], body, target)
        right(not plane.extends(w), w, "extends")
        library[m[1]] = {"plane": plane, "word": form(w), "lines": lines, "results": results,
                         "uses": {m[1]}.union(*(library[x]["uses"] for x in direct))}
    return library


PLANES: dict = {}


def second_file(text: str, library: dict) -> tuple[int, int, int]:
    """Follows a file (without paths and condition (b)). Returns List, Word by word and the kinder count, and compares
    them with the section "count"."""
    head, *rest = [x for x in text.split("\n") if x.strip()]
    index = int(head.split()[1])
    q = int(rest[0].split()[1])
    merge = tuple(tuple(map(int, b.split(", "))) for b in re.findall(r"\{(.*?)\}", rest[1]))
    edges = tuple(tuple(map(int, e)) for e in re.findall(r"(\d+)-(\d+)", rest[2]))
    s: dict[str, list] = {}
    for ln in rest[3:]:
        if re.fullmatch(r"neighbours|paths|condition \(b\)|two sides|words|left over|steps|symmetry|by symmetry|count", ln):
            right(ln not in s, ln)
            s[ln] = now = []
        else:
            now.append(ln)
    lists = {int(ln.split(": ")[0]): [int(x) for x in ln.split(": ")[1].split()] for ln in s["neighbours"]}
    plane = PLANES.setdefault((index, str(lists)), Plane(q, lists))
    words = words_of(q, merge, edges)
    left = " ".join(s["left over"]).split()
    right(len(set(left)) == len(left) and set(left) == {w for w in left if form(w) == w}, "left over")
    lemmas: set = set()
    if "words" in s:
        said: set = set()
        top = 0
        for head, body in [(x, None) for x in s["words"]]:
            if "allows" in head:
                colours, now = head.split("  allows ")
                right(all(set(x) == {c for c in "abcd" if all(colours[plane.names.index(v)] != c for v in lists if i in lists[v])}
                          for i, x in enumerate(now.split(), 1)) and len(now.split()) == q, head)
                top += 1
            else:
                right(all(plane.fits(w, colours) for w in head.split()), head)
                right(not said & set(map(form, head.split())), "twice", head)
                said |= set(map(form, head.split()))
        right(said.isdisjoint(left) and said | set(left) == words, "words", sorted((said | set(left)) ^ words))
        right(all(plane.extends(w) for w in said), "extends")
        settled = len(said)
    else:
        settled, top = second_tables(plane, s["two sides"], library, words, left, lemmas)
    right(not any(plane.extends(w) for w in left), "a word left over extends")

    known: dict[str, set] = {}
    parts = part_words = lines = results = 0

    def target(name):
        right(name in known, "not earlier:", name)
        return known[name]
    for head, body in grouped(s.get("steps", [])):
        name, _, rest = head.partition(". ")
        right(name not in known, name)
        if name.startswith("part"):
            part, colour, ring, word, lemma = second_part(plane, rest, library)
            right(part | set(colour) == set(lists) and len(body) == 1, head)
            mine = []
            for x in body[0].strip().split(", "):
                w, _, v = x.partition(" as ")
                right(form(v or w) == w and shown(plane, dict(enumerate(v or w, 1)), colour, ring, word), x)
                mine.append(w)
            lemmas |= library[lemma]["uses"]
            parts, part_words, lines = parts + 1, part_words + len(mine), lines + 1
        else:
            mine = rest.split(", ")
            right(all(len(w) == q for w in mine), head)
            a, b = second_step(plane, mine, body, target)
            lines, results = lines + a, results + b
        right(len(set(map(form, mine))) == len(mine) and not any(plane.extends(w) for w in mine), head)
        known[name] = set(map(form, mine))
    done = set().union(*known.values())
    turns = [tuple(map(int, ln.split())) for ln in s.get("symmetry", [])]
    for t in turns:
        right(plane.symmetry(t) and {form("".join(w[i - 1] for i in t)) for w in words} == words, "symmetry", t)
    more = {w for w in left if w not in done and any(form("".join(w[i - 1] for i in t)) in done for t in turns)}
    for ln in s.get("by symmetry", []):
        w, _, rest = ln.partition(": ")
        name, _, how = rest.partition(" (")
        right(w in left and w not in done | more and second_references(plane, f"{w} ({how}")[0][1] in target(name), ln)
        more.add(w)
    right(set(left) <= done | more, "not settled", sorted(set(left) - done - more))
    pairs = len(s["paths"])
    of_lemmas = [sum(library[x][k] for x in lemmas) for k in ("results", "lines")]
    out = (pairs + top + 1 + parts + results + len(more) + of_lemmas[0],
           pairs + settled + 1 + part_words + results + len(more) + of_lemmas[0], pairs + top + 1 + lines + len(more) + of_lemmas[1])
    right([int(x.split()[-1]) for x in s["count"][:3]] == list(out), "count", index, out)
    for ln in s["count"][:3]:
        numbers = [int(x) for x in re.findall(r"\d+", ln.partition(":")[2])]
        right(sum(numbers[:-1]) == numbers[-1], ln)
    right(set(s["count"][3].split()[1:]) == (lemmas or {"none"}), "lemmas")
    return out


def second_tables(plane: Plane, lines, library, words, left, lemmas) -> tuple[int, int]:
    """Two sides: for every word and every colour of h the rows are read with the colours of this word."""
    h, sides = int(lines[0].split()[1]), []
    for ln in lines[1:]:
        if ln.startswith("side"):
            m = re.fullmatch(r"side ([\d ]+), arc ([\d ]+)", ln)
            right(m, ln)
            sides.append(([int(x) for x in m[1].split()], [int(x) for x in m[2].split()], {}))
        elif ln.startswith("row"):
            right(ln.split()[1] not in sides[-1][2], ln)
            now = sides[-1][2][ln.split()[1]] = {}
        else:
            m = re.fullmatch(r"   h = ([abcd]) (with|by part) (.+)", ln)
            right(m and m[1] not in now, ln)
            now[m[1]] = m[2], m[3]
    right(len(sides) == 2 and sorted(sides[0][0] + sides[1][0] + [h]) == plane.names, "sides")
    right(not any(y in sides[1][0] for x in sides[0][0] for y in plane.lists[x]), "an edge between the sides")
    for side, arc, rows in sides:
        right(all(b == a % plane.q + 1 for a, b in zip(arc, arc[1:]))
              and set(arc) == {y for x in side + [h] for y in plane.lists[x] if y <= plane.q}, "arc", arc)
        for row, cells in rows.items():
            w = dict(zip(arc, row))
            for x, (how, rest) in cells.items():
                right(len(row) == len(arc) and cells and all(w.get(y) != x for y in plane.lists[h] if y <= plane.q), row, x)
                if how == "with":
                    have = {**w, h: x, **dict(zip(side, rest))}
                    right(len(rest) == len(side) and all(have[v] != have[y] for v in side for y in plane.lists[v]), row, x)
                else:
                    part, colour, ring, word, lemma = second_part(plane, rest, library)
                    right(part | set(colour) == {h, *side} and part <= set(side) and colour[h] == x and
                          shown(plane, w, colour, ring, word), row, x)
                    lemmas |= library[lemma]["uses"]
    count = 0
    used = [set(), set()]
    for w in words:
        both = []
        for n, (side, arc, rows) in enumerate(sides):
            here = "".join(w[y - 1] for y in arc)
            right(form(here) in rows, "no row", here)
            used[n].add(form(here))
            # every naming of the colours that turns the row into the word on the arc
            names = [t for t in map("".join, permutations("abcd")) if form(here).translate(str.maketrans("abcd", t)) == here]
            both.append({(t["abcd".index(x)], how) for t in names for x, (how, _) in rows[form(here)].items()})
        good = any(x == y and "with" in (how, how2) for (x, how), (y, how2) in product(*both))
        right(good != (w in left), "tables", w)
        count += good
    right(all(set(rows) == some for (_, _, rows), some in zip(sides, used)), "a row without use")
    right(set(left) <= words, "left over")
    return count, sum(len(c) for _, _, rows in sides for c in rows.values())


# --------------------------------------------------------------------------
# 2. damage
# --------------------------------------------------------------------------

def refused(run, reasons: set, what: str, judge=None, sample: bool = False) -> None:
    """run() must raise Rejected with one of the reasons. If it does not, judge() has to accept. In a sample, judge() has to
    refuse what run() refuses; `judge` is the second way."""
    group = what.split(":")[0]
    try:
        run()
    except Rejected as err:
        need(err.reason in reasons, "test", f"{what}: refused because of {err}, expected {sorted(reasons)}")
        SEEN[err.reason] += 1
        if not (sample and judge):
            return
        try:
            judge()
        except (Rejected, ValueError, IndexError, KeyError, AttributeError, UnboundLocalError, TypeError):
            BOTH["refused twice"] += 1              # the reader of the second way has no messages of its own for bad forms
            return
        # what the second way does not look at
        need(err.reason in NOT_SECOND, "test", f"{what}: only refused once: {err}")
        BOTH[f"only the checker: {err.reason}"] += 1
        return
    need(judge is not None, "test", f"{what}: not refused")
    try:
        judge()
    except Rejected as err:
        raise Rejected("test", f"{what}: not refused, but the second way says {err}") from err
    HARMLESS[group] += 1


def other(x: str, rng, letters="abcd") -> str:
    return rng.choice([y for y in letters if y != x])


def changed(word: str, rng) -> str:
    j = rng.randrange(len(word))
    return word[:j] + other(word[j], rng) + word[j + 1:]


def put(ln: str, m, new: str, group=0) -> str:
    return ln[:m.start(group)] + new + ln[m.end(group):]


REF = {"earlier", "reading", "results", "word", "format"}
STEP = {"results", "colouring", "earlier", "reading", "case", "format"}


def damages_of_step(ln: str, rng, q: int, last: bool):
    """For a line of a step: the damaged line, the reasons expected, what is done."""
    if ln.startswith("        "):
        name, words = ln.strip().split(": ", 1)
        yield None, {"results", "format"}, "line deleted"
        m = rng.choice(list(re.finditer(r"[abcd]{6,}", ln.split(": ", 1)[1])))
        at = ln.index(": ") + 2
        yield ln[:at] + put(words, m, changed(m[0], rng)), REF | {"colouring"}, "result, letter"
        if ", " in re.sub(r"\(.*?\)", "", words):
            yield f"        {name}: {re.split(r', (?=[abcd]{6})', words, maxsplit=1)[1]}", {"results"}, "result left out"
        if name.startswith("E "):
            yield f"        E {changed(name[2:], rng)}: {words}", {"colouring", "format"}, "colour"
        else:
            kind, number = re.fullmatch(r"(\D+)(\d+)", name).groups()
            yield f"        {kind}{int(number) + 60}: {words}", {"earlier"}, "reference to nothing"
            n = rng.randrange(1, 10)
            if n != int(number):
                yield f"        {kind}{n}: {words}", {"earlier", "reading", "format"}, "other reference"
        if m := re.search(r"read (\d+) (\d+)", ln):
            yield put(ln, m, f"read {m[2]} {m[1]}"), {"reading"}, "read in another order"
        return
    yield None, {"case", "results", "format"}, "case deleted"
    for m in re.finditer(r"D\((\d+)\)", ln):
        for x in {int(m[1]) % q + 1, (int(m[1]) + 1) % q + 1}:
            yield put(ln, m, f"D({x})"), {"results"}, "block"
    if " u " in ln:
        yield re.sub(r" u D\(\d+\)", "", ln), {"results"}, "one block instead of two"
    if m := re.search(r"if (\d+) (~|!~|=|!=) (\w+)", ln):
        sign = {"~": "!~", "!~": "~", "=": "!=", "!=": "="}[m[2]]
        yield put(ln, m, sign, 2), {"results"}, "condition turned round"
        yield put(ln, m, str(int(m[1]) % q + 1), 1), {"results", "case"}, "position in a condition"
        new = other(m[3], rng) if m[3] in "abcd" else str(int(m[3]) % q + 1)
        yield put(ln, m, new, 3), {"results", "case"}, "other end of a condition"
        yield put(ln, m, "otherwise"), {"case"}, "condition left out"
    elif last:
        yield re.sub("otherwise|always", "if 1 ~ 3", ln), {"case"}, "last case with a condition"


def damages_of_part(text: str, rng, names):
    """For the text of a part (shape, colours, ring, word, lemma)."""
    m = re.fullmatch(r"(.*?)((?:\w+ )+?)(\w+), colours (.*?), ring (.*?) shows ([abcd]+): Q(\d+)(.*)", text)
    colours = list(re.finditer(r"= ([abcd])", text))
    x = rng.choice(colours)
    yield put(text, x, other(x[1], rng), 1), {"colours", "cell"}, "colour of a vertex"
    yield text.replace(f"shows {m[6]}", f"shows {changed(m[6], rng)}"), {"word", "reading", "colours", "cell"}, "word of the part"
    ring = m[5].split()
    yield text.replace(f"ring {m[5]}", f"ring {' '.join(ring[1:])}"), {"part"}, "ring of the part, shorter"
    yield text.replace(f"ring {m[5]}", f"ring {' '.join(ring[1:] + ring[:1])}"), {"colours", "part", "cell"}, "ring of the part, turned"
    yield text.replace(f": Q{m[7]}", f": Q{int(m[7]) % 34 + 1}"), {"part", "reading", "format", "earlier"}, "other lemma"
    yield text.replace(f": Q{m[7]}", ": Q99"), {"earlier"}, "no such lemma"
    first = m[4].split(", ")
    if len(first) > 1:
        yield text.replace(m[4], ", ".join(first[1:])), {"part", "colours", "cell"}, "vertex without a colour"


def damage_library(text: str, library_text_judge, rng) -> None:
    lines = [x for x in text.split("\n") if x.strip()]
    q = 0

    def bad(i, new, reasons, what):
        t = "\n".join(lines[:i] + ([] if new is None else [new]) + lines[i + 1:])
        refused(lambda: read_library(t), reasons, f"lemma, {what}: {lines[i]!r} {new!r}", lambda: library_text_judge(t),
                rng.random() < 0.3)

    for i, ln in enumerate(lines):
        if ln.startswith("shape"):
            q = int(re.search(r"ring (\d+)", ln)[1])
            everything = {"disc", "lists", "walk", "format", "position"}
            bad(i, ln.replace(f"ring {q}", f"ring {q + 1}"), everything, "ring size")
            row = rng.choice(ln.split("; ")).split(": ")[-1]
            r = row.split()
            bad(i, ln.replace(row, " ".join([r[1], r[0]] + r[2:])), everything, "neighbours exchanged")
            bad(i, ln.replace(row, " ".join(r[1:])), everything, "neighbour left out")
        elif ln.startswith("Q"):
            w = ln.split()[1]
            bad(i, ln.replace(w, changed(w, rng)), STEP | {"word", "colours"}, "word")
            bad(i, None, STEP | {"word", "part"}, "head deleted")
            if "  part " in ln:
                a, b = ln.split("  part ")
                for new, reasons, what in damages_of_part(b, rng, None):
                    bad(i, f"{a}  part {new}", reasons, what)
        else:
            last = i + 1 == len(lines) or not lines[i + 1].startswith("        ") or \
                all(not x.startswith("     ") or x.startswith("        ") for x in lines[i + 1:i + 9])
            for new, reasons, what in damages_of_step(ln, rng, q, last and "if" not in ln):
                bad(i, new, reasons, what)


def damage_file(c, wrong, text: str, lemmas, library, rng) -> None:
    lines = text.rstrip("\n").split("\n")
    p = read_proof(text)
    section = "head"

    def bad(i, new, reasons, what, blind=False):
        """blind: the second way does not look at this place"""
        t = "\n".join(lines[:i] + ([] if new is None else [new]) + lines[i + 1:])
        refused(lambda: check_proof(c, read_proof(t), lemmas), reasons, f"{section}, {what}: {p.index}: {lines[i]!r} {new!r}",
                None if blind else lambda: second_file(t, library), rng.random() < 0.3)

    refused(lambda: check_proof(wrong, p, lemmas), {"neighbours"}, f"head, other configuration: {p.index}")
    for i, ln in enumerate(lines):
        if ln in p.sections:
            section = ln
            bad(i, None, {"format", "path", "words", "condition (b)"}, "name deleted")
            continue
        if section == "head":
            if ln.startswith("ring"):
                bad(i, "ring 9", {"ring"}, "ring size")
            elif ln.startswith("merge"):
                for b in re.findall(r"\{.*?\}", ln):
                    x = b.strip("{}").split(", ")
                    more = ", ".join(sorted([str(int(x[0]) % 10 + 1)] + x, key=int))
                    bad(i, ln.replace(b, "{" + more + "}"), {"merge", "crossing"}, "neighbours merged")
                    if len(x) > 2:
                        bad(i, ln.replace(b, "{" + ", ".join(x[1:]) + "}"), {"pairs", "missing", "merge", "crossing"}, "one less")
            elif ln.startswith("added edges ") and "none" not in ln:
                edges = re.findall(r"\d+-\d+", ln)
                for e in edges:
                    bad(i, "added edges " + (", ".join(x for x in edges if x != e) or "none"),
                        {"pairs", "words", "condition (b)", "row"}, "edge left out")
                b = p.merge[0]
                bad(i, f"{ln}, {b[0]}-{b[1]}", {"merge", "crossing"}, "edge in a block")
        elif section == "neighbours":
            a, row = ln.split(": ")
            r = row.split()
            bad(i, f"{a}: {' '.join([r[1], r[0]] + r[2:])}", {"neighbours"}, "exchanged", True)
            bad(i, f"{a}: {' '.join(r[1:])}", {"neighbours"}, "left out", True)
        elif section == "paths":
            pair, path, sides = [x.strip() for x in ln.strip("|").split("|")]
            bad(i, None, {"missing", "count", "path", "condition (b)"}, "row deleted", True)
            if "C1" in pair:
                u, w = map(int, re.findall(r"\d+", pair)[:2])
                v = next(x for x in range(c.r + 1, c.n + 1) if not {u, w} <= set(c.adj[x]))
                bad(i, f"| {pair} | common neighbour {v} | |", {"path"}, "no common neighbour", True)
                continue
            turn = pair.replace("merged (C4)", "different (C3)") if "C4" in pair else pair.replace("different (C3)", "merged (C4)")
            bad(i, f"| {turn} | {path} | {sides} |", {"pairs", "count", "path"}, "other kind", True)
            v = path.split(", ")
            bad(i, f"| {pair} | {', '.join(v[:-2] + v[-1:])} | {sides} |", {"path", "count"}, "vertex left out", True)
            one, two = sides.split("; ")
            bad(i, f"| {pair} | {path} | {one}; {one} |", {"path", "count"}, "one side twice", True)
            bad(i, f"| {pair} | {path} | {v[1]}; {two} |", {"path", "count"}, "a vertex of the path counted", True)
        elif section == "condition (b)":
            bad(i, None, {"condition (b)", "format"}, "deleted", True)
            bad(i, re.sub(r"\d+$", "11", ln), {"condition (b)"}, "no end of the edge", True)
        elif section == "words":
            if "allows" in ln:
                inside, allows = ln.split("  allows ")
                bad(i, f"{changed(inside, rng)}  allows {allows}", {"colouring"}, "colour")
                a = allows.split()
                k = rng.randrange(len(a))
                a[k] = a[k][:-1] or "abcd".replace(a[k], "")
                bad(i, f"{inside}  allows {' '.join(a)}", {"colouring"}, "allowed letters")
            else:
                w = ln.split()
                k = rng.randrange(len(w))
                bad(i, "   " + " ".join(w[:k] + w[k + 1:]) if len(w) > 1 else None, {"words"}, "word deleted")
                bad(i, "   " + " ".join(w[:k] + [changed(w[k], rng)] + w[k + 1:]), {"colouring", "words"}, "letter")
        elif section == "two sides":
            if ln.startswith("h "):
                bad(i, "h 12", {"sides", "cell"}, "other vertex")
            elif ln.startswith("side"):
                m = re.search(r"side \d+", ln)
                bad(i, put(ln, m, "side"), {"format", "sides", "cell"}, "vertex left out")
                bad(i, re.sub(r" \d+$", "", ln), {"sides"}, "arc too short")
            elif ln.startswith("row"):
                bad(i, f"row {changed(ln[4:], rng)}", {"row", "cell", "words"}, "letter")
                bad(i, None, {"cell", "row", "format"}, "row deleted")
            else:
                bad(i, None, {"words", "sides"}, "cell deleted")
                m = re.search(r"h = ([abcd])", ln)
                bad(i, put(ln, m, other(m[1], rng), 1), {"cell"}, "other colour of h")
                if m := re.search(r"with ([abcd]+)", ln):
                    bad(i, put(ln, m, changed(m[1], rng), 1), {"cell"}, "colour")
                else:
                    a, b = ln.split("by part ")
                    for new, reasons, what in damages_of_part(b, rng, None):
                        bad(i, f"{a}by part {new}", reasons, what)
        elif section == "left over":
            w = ln.split()
            for k in range(len(w)):
                bad(i, "   " + " ".join(w[:k] + w[k + 1:]) if len(w) > 1 else None, {"words"}, "word deleted")
        elif section == "steps":
            if ln.startswith("part "):
                a, b = ln.split(". ", 1)
                for new, reasons, what in damages_of_part(b, rng, None):
                    bad(i, f"{a}. {new}", reasons, what)
            elif ln.startswith("step "):
                a, b = ln.split(". ")
                words = b.split(", ")
                k = rng.randrange(len(words))
                bad(i, f"{a}. " + ", ".join(words[:k] + [changed(words[k], rng)] + words[k + 1:]), STEP | {"word"}, "letter of a word")
                if len(words) > 1:
                    bad(i, f"{a}. " + ", ".join(words[:k] + words[k + 1:]), {"results", "words"}, "word left out")
                bad(i, f"step {int(a.split()[1]) + 1}. {b}", {"format"}, "number")
            elif re.match(r" {5}[abcd]{10}( as|,|$)", ln):
                words = ln.strip().split(", ")
                k = rng.randrange(len(words))
                keep = words[:k] + words[k + 1:]
                m = rng.choice(list(re.finditer(r"[abcd]{10}", ln)))
                bad(i, put(ln, m, changed(m[0], rng)), {"word", "colours"}, "letter in a part")
                bad(i, "     " + ", ".join(keep) if keep else None, {"words", "earlier", "format", "symmetry"}, "word left out of a part")
            else:
                last = ln.strip().startswith("otherwise") or ln.strip().startswith("always")
                for new, reasons, what in damages_of_step(ln, rng, 10, last):
                    bad(i, new, reasons, what)
        elif section == "symmetry":
            bad(i, None, {"words"}, "deleted")
            bad(i, "2 3 4 5 6 7 8 9 10 1", {"symmetry"}, "a turn")
        elif section == "by symmetry":
            bad(i, None, {"words"}, "deleted")
            m = re.search(r"(part|step) (\d+)", ln)
            bad(i, put(ln, m, str(int(m[2]) + 60), 2), {"earlier"}, "reference to nothing")
            m = re.search(r"read (\d+) (\d+)", ln)
            bad(i, put(ln, m, f"read {m[2]} {m[1]}"), {"reading"}, "read in another order")
        elif section == "count":
            for m in re.finditer(r"\d+", ln):
                bad(i, put(ln, m, str(int(m[0]) + 1)), {"count"}, "number")


# --------------------------------------------------------------------------
# 3. the draft and the claims
# --------------------------------------------------------------------------

def damage_draft(wanted: dict, run, text: str, rng) -> None:
    for name, computed in wanted.items():
        a, b = text.index(f"<!-- BEGIN {name} -->"), text.index(f"<!-- END {name} -->")
        block = text[a:b].split("\n")
        check = lambda new: draft.compare(new, name, computed)
        for j, ln in enumerate(block):
            if j == 0 or not ln.strip() or ln == "```":
                continue
            join = lambda new: text[:a] + "\n".join(block[:j] + new + block[j + 1:]) + text[b:]
            refused(lambda: check(join([])), {"draft"}, f"draft, {name}: line deleted: {ln}")
            cells = list(re.finditer(r"\w+", ln))
            some = cells if name in ("TABLE", "NUMBERS", "HEAD", "REACH", "SIZES", "CANDIDATES", "SAME", "OLD", "READINGS", "TRIANGLE") else rng.sample(cells, min(2, len(cells)))
            for m in some:
                refused(lambda: check(join([put(ln, m, "7" if m[0] != "7" else "8")])), {"draft"}, f"draft, {name}: {m[0]} in {ln}")
    # through the whole check once for each mark, and names of files
    for name in wanted:
        refused(lambda: run(text.replace(f"<!-- END {name} -->", "")), {"draft"}, f"draft, {name}: mark")
    refused(lambda: run(text.replace("`src/test_case_steps.py`", "`src/tset_case_steps.py`")), {"draft"}, "draft: name of a file")


def damage_claims(cfgs, lemmas, proofs, found, rng) -> None:
    # a word of the largest set among the settled ones
    for i in (11, 32, 328):
        word = rng.choice(sorted(claims.largest_set(cfgs[i - 1])))
        n = {**found[i, False], "settled": found[i, False]["settled"] | {word}}
        refused(lambda: claims.check_largest_sets(cfgs, {}, {(i, False): n}), {"largest set"}, f"claims: {i}: {word} settled")
    # other sides, other lemmas, other lists of configurations
    keep = claims.TRIANGLE, claims.CHAIN_OF_FIVES, claims.TRIANGLES
    q1, more = lemmas["Q1"], [x for x in lemmas.values() if x.name != "Q1"]
    refused(lambda: claims.check_triangle(more[3]), {"triangle"}, "claims: triangle with another lemma")
    refused(lambda: claims.check_chain(more[3]), {"chain"}, "claims: chain with another lemma")
    try:
        claims.TRIANGLE = Disc(6, {"A": [6, 1, 2, 3, "B", "C"], "B": ["A", 3, 4, "C"], "C": [6, "A", "B", 4, 5]})
        refused(lambda: claims.check_triangle(q1), {"triangle"}, "claims: a triangle with other arcs")
        refused(lambda: claims.check_sides(cfgs, lemmas, proofs), {"triangle"}, "claims: a triangle that is no side")
        claims.TRIANGLE, claims.CHAIN_OF_FIVES = keep[0], Disc(
            7, {"A": [7, 1, 2, "B"], "B": [7, "A", 2, 3, 4, "C"], "C": [7, "B", 4, 5, 6]})
        refused(lambda: claims.check_chain(q1), {"chain"}, "claims: a chain with other arcs")
        claims.CHAIN_OF_FIVES = keep[1]
        for x in keep[2]:
            claims.TRIANGLES = tuple(y for y in keep[2] if y != x)
            refused(lambda: claims.check_sides(cfgs, lemmas, proofs), {"triangle"}, f"claims: without {x}")
    finally:
        claims.TRIANGLE, claims.CHAIN_OF_FIVES, claims.TRIANGLES = keep
    # the rules of section 5, with a word moved
    for i in (329, 31):
        s = proofs[i, False].sections
        short = {**s, "left over": s["left over"][:-1]}
        wrong = {**proofs, (i, False): type("P", (), {"sections": short})}
        refused(lambda: draft.check_rules(wrong, found), {"rule"}, f"claims: rule of {i}")


# --------------------------------------------------------------------------
# 4. configuration 36
# --------------------------------------------------------------------------

class SecondTests:
    """C1, C3 and C4 for all pairs of ring vertices. The sides of a path are found by walking over the triangles without
    crossing the path. Ring vertices are written -1, ..., -r."""

    def __init__(self, r: int, lists: dict):
        self.r = r
        name = lambda x: x if x in lists else -x
        faces = {frozenset((v, name(x), name(y))) for v, row in lists.items() for x, y in zip(row, row[1:] + row[:1])}
        self.beside = defaultdict(set)
        for t in faces:
            for x in t:
                self.beside[x] |= t - {x}
        by_edge = defaultdict(list)
        for t in faces:
            for e in combinations(sorted(t), 2):
                by_edge[frozenset(e)].append(t)
        self.near = {(x, y) for x, y in combinations(range(1, r + 1), 2) if y - x in (1, r - 1)}
        meet = lambda x, y: any(z > 0 for z in self.beside[-x] & self.beside[-y])
        apart = lambda x, y: (min(x, y), max(x, y)) in self.apart

        def count(path, admitted) -> int:
            cut, rest, sides = {frozenset(e) for e in zip(path, path[1:])}, set(faces), []
            while rest:
                side, todo = set(), [next(iter(rest))]
                while todo:
                    t = todo.pop()
                    if t in rest:
                        rest.remove(t)
                        side |= t
                        todo += [u for e in combinations(sorted(t), 2) if frozenset(e) not in cut for u in by_edge[frozenset(e)]]
                sides.append(side - set(path))
            need(len(sides) == 2, "test", f"sides of {path}")
            out = []
            for side in sides:
                ring = [-x for x in side if x < 0 and self.beside[x] & set(path[1:-1]) and admitted(-x)]
                out.append(sum(x > 0 for x in side) + (2 if any(meet(x, y) for x, y in combinations(ring, 2)) else bool(ring)))
            return min(out)

        def paths(u, w, longest):
            todo = [[-u]]
            while todo:
                p = todo.pop()
                for x in self.beside[p[-1]]:
                    if x == -w and len(p) > 1:
                        yield p + [x]
                    elif x > 0 and x not in p and len(p) < longest:
                        todo.append(p + [x])

        pairs = [p for p in combinations(range(1, r + 1), 2)]
        self.apart = {(u, w) for u, w in pairs if (u, w) in self.near or meet(u, w)}
        self.apart |= {(u, w) for u, w in pairs if any(len(p) > 3 and count(p, lambda y: meet(y, u) or meet(y, w)) >= 1 + (len(p) > 5)
                                                       for p in paths(u, w, 5))}
        self.together = {(u, w) for u, w in pairs if (u, w) not in self.near and any(
            count(p, lambda y: apart(y, u) and apart(y, w)) >= 1 + (len(p) > 4) for p in paths(u, w, 4))}


def second_reach(t: SecondTests, words) -> tuple[int, int, int]:
    """The number of merges, of largest sets of edges, and the fewest words left, over all sets of edges without a
    crossing."""
    merges = sets = 0
    fewest = len(words)
    crossing = lambda p, q: len({p[0] < x < p[1] for x in q}) == 2 and not set(p) & set(q)
    for d in divisions(t.r):
        blocks = [tuple(i + 1 for i in range(t.r) if d[i] == b) for b in sorted(set(d))]
        big = [b for b in blocks if len(b) > 1]
        apart = lambda b, e: all((min(x, y), max(x, y)) in t.apart for x in b for y in e)
        if not all(p in t.together for b in big for p in combinations(b, 2)) or not all(apart(b, e) for b, e in combinations(big, 2)):
            continue
        merges += 1
        of = {x: b for b in blocks for x in b}
        edges = [(x, y) for x, y in combinations(range(1, t.r + 1), 2) if (x, y) not in t.near and of[x] is not of[y]
                 and not any(crossing(p, (x, y)) for b in big for p in combinations(b, 2)) and apart(of[x], of[y])
                 and (len(of[x]) > 1 or len(of[y]) > 1 or all(apart((x,), b) or apart((y,), b) for b in big))]
        mine = [w for w in words if all(len({w[x - 1] for x in b}) == 1 for b in big)]
        bad = [sum(1 << j for j, f in enumerate(edges) if crossing(e, f)) for e in edges]
        good = [sum(1 << k for k, w in enumerate(mine) if w[e[0] - 1] != w[e[1] - 1]) for e in edges]
        todo = [(0, 0, 0, (1 << len(mine)) - 1)]    # next edge, edges taken, edges crossed by them, words left
        while todo:
            i, taken, crossed, left = todo.pop()
            if i == len(edges):
                sets += taken | crossed == (1 << len(edges)) - 1
                fewest = min(fewest, left.bit_count())
                continue
            todo.append((i + 1, taken, crossed, left))
            if not crossed >> i & 1:
                todo.append((i + 1, taken | 1 << i, crossed | bad[i], left & good[i]))
    return merges, sets, fewest


def second_sentences(cfgs, lemmas, proofs, found) -> tuple[int, int]:
    """The same lemmas of L012, by trying all maps of the ring; and for every symmetry of K: it respects the reducer exactly if
    it carries the words that the reducer allows to such words."""
    same, others = [], draft.in_l012()
    for x in lemmas.values():
        q = x.disc.q
        rings = [tuple((s * i + k) % q + 1 for i in range(q)) for s in (1, -1) for k in range(q)]
        same += [(x.name, name) for name, (disc, word) in others.items() if disc.q == q and any(
            form("".join(word[i - 1] for i in t)) == form(x.word) and carries(x.disc.lists, disc.lists, t) for t in rings)]
    need(same == claims.same_lemmas(lemmas, others), "test", f"the same lemmas: {same}")
    n = 0
    for (i, second), p in proofs.items():
        c = cfgs[i - 1]
        words = set(found[i, second]["allowed"])
        for t in Disc(c.r, {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)}).turns():
            n += 1
            need(claims.respects(p, t) == ({form("".join(w[y - 1] for y in t)) for w in words} == words), "test", f"{i}: {t}")
    return len(same), n


def walk_around(lists: dict, part: set) -> list | None:
    """The neighbours outside `part` in the order around it, if they form one closed walk with triangles between."""
    step, count = {}, 0
    for v in part:
        n = len(lists[v])
        for i, x in enumerate(lists[v]):
            y = lists[v][(i + 1) % n]
            if x not in part:
                count += 1
                if y not in part:
                    step[v, x] = v, y
                else:                               # past v's neighbour y in the part: there x follows v
                    j = lists[y].index(v)
                    if lists[y][(j + 1) % len(lists[y])] != x:
                        return None
                    step[v, x] = y, x
    start = now = next(iter(step))
    out = []
    while True:
        after = step.get(now)
        if after is None:
            return None
        if after[1] != now[1]:
            out.append(now[1])
        now, count = after, count - 1
        if now == start:
            return out if count == 0 else None


def italic_statement(c) -> tuple[int, int]:
    """In the proof of the Remark: if w is in M and f colours K outside L to fit w, the word on the ring of L is in M_L."""
    lists = {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)}
    words = sorted(claims.largest_set(c))
    parts = cases = 0
    for k in range(1, len(lists)):
        for part in combinations(lists, k):
            ring = walk_around(lists, set(part))
            if ring is None or not 6 <= len(ring) <= 10:
                continue
            need(len(set(ring)) == len(ring), "test", f"a ring that visits a vertex twice: {part}")
            place = {x: i for i, x in enumerate(ring, 1)}
            name = dict(zip(part, "ABCDEFGH"))
            disc = Disc(len(ring), {name[v]: [name.get(x) or place[x] for x in lists[v]] for v in part})
            disc.check()
            inside = claims.largest_set(claims.as_config(disc))
            outside = [v for v in lists if v not in part]
            parts += 1
            for w in words:
                todo = [dict(enumerate(w, 1))]
                for v in outside:
                    todo = [{**f, v: s} for f in todo for s in "abcd" if all(f.get(y) != s for y in lists[v])]
                cases += len(todo)
                need(all(form("".join(f[x] for x in ring)) in inside for f in todo), "test", f"{part}: {w}")
    return parts, cases


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main() -> int:
    rng, t = random.Random(15), time.time()

    def section(name: str, run) -> None:
        before = sum(SEEN.values())
        run()
        print(f"{name}: {sum(SEEN.values()) - before} refusals, all as expected; {time.time() - t:.0f} s", flush=True)

    check_case_steps.allowed_words = lru_cache(maxsize=None)(check_case_steps.allowed_words)     # the same words again and again
    try:
        cfgs = parse()
        parts = (FOLDER / "parts.txt").read_text(encoding="utf-8")
        texts = {(i, s): (FOLDER / file_name(i, s)).read_text(encoding="utf-8") for s, some in ((False, FIRST), (True, SECOND))
                 for i in some}
        lemmas, proofs = read_library(parts), read_folder()
        found = check_files(cfgs, lemmas, proofs)
        library = second_library(parts)
        need({x: (y["word"], y["lines"], y["results"], y["uses"]) for x, y in library.items()}
             == {x.name: (x.word, x.lines, x.results, set(x.uses)) for x in lemmas.values()}, "test", "lemmas in two ways")
        from .check_case_steps import patterns
        words = sorted(words_of(10, (), ()))
        for w in words:
            blocks = lambda p: frozenset(frozenset(i for i in range(1, 11) if p[i - 1] == b) for b in set(p))
            need(sorted(map(sorted, {frozenset(map(tuple, map(sorted, blocks(p)))) for p in second_patterns(w)}))
                 == sorted(map(sorted, {frozenset(map(tuple, map(sorted, p.values()))) for p in patterns(w)})), "test", f"patterns of {w}")
        for key, text in texts.items():
            n = found[key]
            need(second_file(text, library) == (n["list"], n["word by word"], n["kinder"]), "test", f"counts of {key}")
        print(f"second way: patterns of {len(words)} words, {len(library)} lemmas and {len(texts)} files with all counts: the same; "
              f"{time.time() - t:.0f} s", flush=True)

        section("lemmas", lambda: damage_library(parts, second_library, rng))
        section("files", lambda: [damage_file(cfgs[i - 1], cfgs[8 if i != 9 else 9], text, lemmas, library, rng) for (i, _), text in texts.items()])
        sizes = claims.check_largest_sets(cfgs, lemmas, found)
        of_36 = claims.reach(cfgs[35], claims.largest_set(cfgs[35]))
        wanted = draft.everything(lemmas, proofs, found, sizes, of_36)
        text = draft.DRAFT.read_text(encoding="utf-8")
        section("draft", lambda: damage_draft(
            wanted, lambda new: draft.check_draft(lemmas, proofs, found, sizes, of_36, new), text, rng))
        section("claims", lambda: damage_claims(cfgs, lemmas, proofs, found, rng))

        n, m = second_sentences(cfgs, lemmas, proofs, found)
        print(f"sections 2 and 4 in a second way: {n} lemmas of L012, {m} symmetries", flush=True)
        for i in sorted(FIRST + (36,)):
            c = cfgs[i - 1]
            one, two = claims.Tests(c), SecondTests(c.r, {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)})
            need(one.apart == two.apart and one.together == two.together, "test", f"Lemma C for {i}")
        got = second_reach(two := SecondTests(10, {v: list(cfgs[35].adj[v]) for v in range(11, cfgs[35].n + 1)}),
                           sorted(claims.largest_set(cfgs[35])))
        need(got == (of_36["merges"], of_36["sets"], of_36["fewest"]), "test", f"the numbers for 36: {got}")
        print(f"36: Lemma C and the numbers of section 8 in a second way: the same; {time.time() - t:.0f} s", flush=True)
        n, m = italic_statement(cfgs[35])
        print(f"36: the statement in the proof of the Remark: {n} parts, {m} cases; {time.time() - t:.0f} s", flush=True)
        said = [f"{sum(SEEN.values())} changes are refused, each for a reason expected; {sum(HARMLESS.values())} more change nothing "
                f"that matters, and the second way accepts them as well.", f"({n} parts, {m} cases)"]
        for x in said:
            need(x in " ".join(text.split()), "test", f"the draft does not say: {x}")
    except Rejected as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print("harmless:", ", ".join(f"{k} {v}" for k, v in sorted(HARMLESS.items())))
    print("sample:", ", ".join(f"{k} {v}" for k, v in sorted(BOTH.items())))
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
