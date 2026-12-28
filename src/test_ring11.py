"""Damage tests and second ways of computing, for src/check_ring11.py and its helpers. The draft is L018.

Usage:  python -m src.test_ring11         (about two minutes; exit code 0 only if all is right)

1. The second way reads the files with its own reader. It uses nothing of the checker, only a few helpers of the second way
   in src/test_case_steps.py: patterns are non-crossing divisions of the arcs, shapes and symmetries are found by trying
   maps, extensions by trying colours. It follows every lemma, list, table of sides, place, use of Rule R and step, and
   counts anew. It does not read "paths" and "condition (b)", and does not ask whether something is superfluous, whether a
   word is a helper, or what the name of a family is.
2. Every file is damaged at every line, one place at a time. Each damage must be refused, for a reason expected at this place.
   If one is not refused, the second way has to accept the new file as well; it is then counted as harmless. A sample of the
   refused ones is given to the second way, which has to refuse them too.
3. The catalogue, the csv, the sentences and the draft are damaged.
4. The numbers of Lemma 2 from the sizes of the regions, as in its proof; the families of the statement on 116 against
   patterns; the largest consistent set of 116 and 334 by single patterns.
"""
from __future__ import annotations

import random
import re
import sys
import time
from collections import Counter
from itertools import permutations, product

from . import case_steps_claims as claims
from . import check_ring11 as main
from . import ring11_draft as draft
from . import ring11_limits as limits
from . import ring11_sides as sides
from .added_edges import allowed_words
from .merge_walk import Rejected, need
from .rsst_format import parse
from .test_case_steps import (FACES, Plane, changed, divisions, exchanged, form, other, put, right, second_patterns, second_references,
                              shown, words_of)

SEEN: Counter = Counter()
HARMLESS: Counter = Counter()
BOTH: Counter = Counter()


# --------------------------------------------------------------------------
# 1. the second way
# --------------------------------------------------------------------------

def maps(shape: dict, target: dict, places) -> dict | None:
    """A one-to-one map of the vertices that, with position i going to places[i-1], carries the cyclic lists of `shape` to
    those of `target`, all in the same direction or all reversed."""
    names = list(shape)
    if len(shape) != len(target):
        return None
    turned = lambda a, b: len(a) == len(b) and any(a[i:] + a[:i] == b for i in range(len(a)))
    for step in (1, -1):
        def go(to: dict):
            if len(to) == len(names):
                good = all(turned([to[y] if y in shape else places[y - 1] for y in shape[x]], list(target[to[x]])[::step])
                           for x in names)
                return to if good else None
            x = names[len(to)]
            return next((z for y in target if y not in to.values() and len(target[y]) == len(shape[x])
                         and (z := go({**to, x: y}))), None)
        if found := go({}):
            return found
    return None


def vertex(x: str):
    return int(x) if x.isdigit() else x


def reading(plane: Plane, text: str) -> str:
    """What a word is read as, in standard form. In lists a word that is only renamed can stand without "(as v)"."""
    return form(text) if re.fullmatch("[abcd]+", text) and len(text) == plane.q else second_references(plane, text)[0][1]


def follow_part(plane: Plane, text: str, library: dict, spots: dict | None = None):
    """A part with its colours, ring and word, and the lemma or the line on a place. `spots`: the places and their words."""
    m = re.fullmatch(r"([\w ]+), colours (\w+ = [abcd](?:, \w+ = [abcd])*), ring ([\w ]+) shows ([abcd]+): ([PQ]\d+)"
                     r"(?: turned by ([\d ]+))?( \(as .*\))?", text)
    right(m, "part", text)
    part = [vertex(x) for x in m[1].split()]
    colour = {vertex(x[:-4]): x[-1] for x in m[2].split(", ")}
    ring, word, name = [vertex(x) for x in m[3].split()], m[4], m[5]
    right(len(set(part)) == len(part) and len(colour) == m[2].count(" = ") and not set(part) & set(colour)
          and set(part) | set(colour) <= set(plane.lists), "part", text)
    if name[0] == "P":
        right(name in library and not m[6], "lemma", text)
        lemma = library[name]
        right(len(ring) == lemma["plane"].q == len(word), "ring of the part", text)
        key = tuple(sorted((x, tuple(plane.lists[x])) for x in part)), tuple(ring), str(lemma["plane"].lists)
        if key not in FACES:
            FACES[key] = maps(lemma["plane"].lists, {x: plane.lists[x] for x in part}, ring) is not None
        right(FACES[key], "shape", text)
        right(reading(lemma["plane"], word + (m[7] or "")) == lemma["word"], "word of the lemma", text)
    else:
        right(spots and name in spots["lines"], "earlier", text)
        k, u = spots["lines"][name]
        some, around = spots["places"][k]
        if m[6]:
            t = [int(x) for x in m[6].split()]
            right(sorted(t) == list(range(1, plane.q + 1)), "turn", text)
            to = maps(plane.lists, plane.lists, t)
            right(to, "turn", text)
            to |= {i: x for i, x in enumerate(t, 1)}
            some, around = {to[x] for x in some}, [to[x] for x in around]
        right(set(part) == set(some) and ring == list(around), "place", text)
        right(form(word) == u and (m[7] is None) == (form(word) == word) and m[7] in (None, f" (as {u})"), "word of the place", text)
    return set(part), colour, ring, word, name


SPLITS = {"ab | cd": "abcd", "ac | bd": "acbd", "ad | bc": "adbc"}


def follow_step(plane: Plane, words, body, target, library: dict, turns: bool = True, split: str = "ab | cd") -> int:
    """Follows a case step. Returns the number of results. split: always ab | cd in L018, any of the three in L023."""
    there, back = str.maketrans(SPLITS[split], "abcd"), str.maketrans("abcd", SPLITS[split])
    cases: list = []
    for ln in body:
        if ln.startswith("        "):
            right(cases, ln)
            cases[-1][2].append(ln.strip().partition(": "))
        else:
            m = re.fullmatch(r"     (?:if (\d+) (~|!~) (\d+)|otherwise|always): swap (D\(\d+\)(?: u D\(\d+\))*)", ln)
            right(m and ("otherwise" not in ln or cases) and ("always" not in ln or not cases), "case", ln)
            blocks = [int(x) for x in re.findall(r"\d+", m[4])]
            right(all(1 <= x <= plane.q for x in blocks + [int(m[k]) for k in (1, 3) if m[k]]), "position", ln)
            cases.append((m, blocks, []))
    right(cases and all(c[0][1] for c in cases[:-1]) and not cases[-1][0][1], "the last case, and only this one, has no condition")
    got, pairs = [set() for _ in cases], set()
    for w in words:
        for p in second_patterns(w.translate(there)):
            for (m, blocks, _), some in zip(cases, got):
                if not m[1] or (p[int(m[1]) - 1] == p[int(m[3]) - 1]) == (m[2] == "~"):
                    v = exchanged(w.translate(there), p, blocks).translate(back)
                    some.add(v)
                    pairs.add((w, form(v)))
                    break
    for (m, _, lines), some in zip(cases, got):
        said: list = []
        for name, _, rest in lines:
            if name.startswith("E "):
                right(all(plane.fits(w, name[2:]) for w in rest.split(", ")), "colours", name, rest)
                said += rest.split(", ")
            elif z := re.fullmatch(r"(P\d+) on ([\d ]+)", name):
                ring = [int(x) for x in z[2].split()]
                right(z[1] in library and sorted(ring) == list(range(1, plane.q + 1)) and
                      maps(library[z[1]]["plane"].lists, plane.lists, ring), "shape", name)
                right(all(form("".join(w[i - 1] for i in ring)) == library[z[1]]["word"] for w in rest.split(", ")), name, rest)
                target(z[1])
                said += rest.split(", ")
            else:
                right(turns or "read" not in rest, "a reading inside a place", rest)
                for w, v in second_references(plane, rest):
                    right(v in target(name), name, rest)
                    said.append(w)
        right(some and sorted(said) == sorted(some), m[0], "results", sorted(set(said) ^ some))
    return len(pairs)


def follow_swaps(plane: Plane, w: str, split: str, k: int, body, target, turns: bool = True) -> int:
    """A window, fan or tail family: for every pattern one of the swaps must be a union of blocks. turns: may a word be read through a symmetry?"""
    names = str.maketrans(SPLITS[split], "abcd")
    back = str.maketrans("abcd", SPLITS[split])
    x = w.translate(names)
    swaps = []
    for ln in body:
        m = re.fullmatch(r" {5}(\d+(?: \d+)*) +([abcd]+)  (E [abcd]+|(?:entry \d+|[PQ]\d+)(?: \(as .*\))?)", ln)
        right(m, "swap", ln)
        places = [int(y) for y in m[1].split()]
        right(places == sorted(set(places)) and 1 <= places[0] and places[-1] <= plane.q, "positions", ln)
        moved = "".join(c.translate(str.maketrans("abcd", "badc")) if i in places else c for i, c in enumerate(x, 1))
        right(moved.translate(back) == m[2], "result", ln)
        if m[3].startswith("E "):
            right(plane.fits(m[2], m[3][2:]), "colours", ln)
        else:
            name, _, how = m[3].partition(" (")
            right(turns or "read" not in how, "a reading inside a place", ln)
            right(reading(plane, m[2] + (how and f" ({how}")) in target(name), "earlier", ln)
        swaps.append(set(places))
    right(len(swaps) == k and len({frozenset(y) for y in swaps}) == k, "k", w)
    for p in second_patterns(x):
        blocks: dict = {}
        for i, b in enumerate(p, 1):
            blocks.setdefault(b, set()).add(i)
        right(any(all(b <= s or not b & s for b in blocks.values()) for s in swaps), "a pattern without a swap", w, split)
    return k


def grouped(lines) -> list[tuple[str, list]]:
    out: list = []
    for ln in lines:
        if ln.startswith("     "):
            right(out, ln)
            out[-1][1].append(ln)
        else:
            out.append((ln, []))
    return out


def follow_library(text: str) -> dict:
    library: dict = {}
    plane = None
    for head, body in grouped(x for x in text.split("\n") if x.strip()):
        if m := re.fullmatch(r"shape S\d+, ring (\d+), (.+)", head):
            lists = {ln.split(": ")[0]: [vertex(y) for y in ln.split(": ")[1].split()] for ln in m[2].split("; ")}
            right(len(lists) == m[2].count("; ") + 1 and all(x in lists[y] for x in lists for y in lists[x] if y in lists), "lists", head)
            plane = Plane(int(m[1]), lists)
            continue
        m = re.fullmatch(r"(P\d+)\. ([abcd]+)(?:  part (.+?)|  split (.+), k = (\d+), (window|fan|tail family))?", head)
        right(m and plane and len(m[2]) == plane.q and m[1] not in library, head)
        w, uses = m[2], {m[1]}

        def target(name):
            right(name in library and library[name]["plane"] is plane or " on " in "".join(body) and name in library, name)
            uses.update(library[name]["uses"])
            return {library[name]["word"]}
        if m[3]:
            part, colour, ring, word, lemma = follow_part(plane, m[3], library)
            right(part | set(colour) == set(plane.lists) and shown(plane, dict(enumerate(w, 1)), colour, ring, word) and not body, head)
            uses |= library[lemma]["uses"]
            lines = 1
        elif m[4]:
            lines = follow_swaps(plane, w, m[4], int(m[5]), body, target)
        else:
            lines = follow_step(plane, [w], body, target, library)
        right(not plane.extends(w), w, "extends")
        library[m[1]] = {"plane": plane, "word": form(w), "lines": lines, "uses": uses}
    return library


NAMES = ["".join(t) for t in permutations("abcd")]


def follow_sides(plane: Plane, lines, library: dict, words, lemmas: set) -> tuple[int, set]:
    """Tables of sides. Returns the number of cells and the words that they settle."""
    cut = [int(x) for x in lines[0].split()[1:]]
    right(re.fullmatch(r"cut \d+( \d+)?", lines[0]) and (len(cut) == 1 or cut[1] in plane.lists[cut[0]]), "cut")
    some: list = []
    for ln in lines[1:]:
        if m := re.fullmatch(r"side ([\d ]+), arc ([\d ]+)", ln):
            some.append(([int(x) for x in m[1].split()], [int(x) for x in m[2].split()], {}))
        elif m := re.fullmatch(r"row ([abcd]+)", ln):
            right(some and m[1] not in some[-1][2] and form(m[1]) == m[1] and len(m[1]) == len(some[-1][1]), ln)
            now = some[-1][2][m[1]] = {}
        else:
            m = re.fullmatch(r"   ([abcd]+) (with|by part) (.+)", ln)
            right(m and len(m[1]) == len(cut) and m[1] not in now, ln)
            now[m[1]] = m[2], m[3]
    right(sorted(x for s, _, _ in some for x in s) == sorted(set(plane.lists) - set(cut)), "vertices")
    where = {x: i for i, (s, _, _) in enumerate(some) for x in s}
    right(all(where.get(y, where[x]) == where[x] for x in where for y in plane.lists[x]), "an edge between two sides")
    for side, arc, rows in some:
        right({y for x in side for y in plane.lists[x] if y <= plane.q} == set(arc) and len(set(arc)) == len(arc), "arc", arc)
        for row, cells in rows.items():
            w = dict(zip(arc, row))
            for h, (how, rest) in cells.items():
                if how == "with":
                    have = {**w, **dict(zip(cut, h)), **dict(zip(side, rest))}
                    right(len(rest) == len(side) and all(have[v] != have[y] for v in side for y in plane.lists[v]), row, h)
                else:
                    part, colour, ring, word, lemma = follow_part(plane, rest, library)
                    right(part | set(colour) == {*cut, *side} and part <= set(side) and [colour[x] for x in cut] == list(h)
                          and all(colour[x] != ({**w, **colour}).get(y) for x in colour if x not in cut for y in plane.lists[x])
                          and "".join({**w, **colour}.get(y, "?") for y in ring) == word, row, h)
                    lemmas |= library[lemma]["uses"]
    good = set()
    for w in words:
        choices = []
        for _, arc, rows in some:
            here = "".join(w[y - 1] for y in arc)
            choices.append({(h.translate(str.maketrans("abcd", t)), how) for t in NAMES
                            if form(here).translate(str.maketrans("abcd", t)) == here
                            for h, (how, _) in rows.get(form(here), {}).items()})
        for h in {h for h, _ in choices[0]}:
            have = {**dict(enumerate(w, 1)), **dict(zip(cut, h))}
            if all(have[v] != have.get(y) for v in cut for y in plane.lists[v]):
                kinds = [{how for g, how in c if g == h} for c in choices]
                if all(kinds) and sum("with" not in k for k in kinds) <= 1:
                    good.add(w)
    return sum(len(c) for _, _, rows in some for c in rows.values()), good


HEADS = ("neighbours", "paths", "condition (b)", "words", "colourings", "sides", "left over", "list", "steps", "by symmetry", "count")


def above(plane: Plane, small: tuple, large: tuple, u: str) -> dict[str, set]:
    """All words above u on the ring of the larger place, up to names, each with the colours outside the smaller place that
    show it (in the order of the vertices)."""
    some, ring = small
    big, around = large
    rest = sorted(set(big) - set(some))
    right(set(some) < set(big) and len(set(ring)) == len(ring) and len(set(around)) == len(around), "places")
    have = dict(zip(ring, u))
    free = [x for x in dict.fromkeys(rest + list(around)) if x not in have]
    near = lambda x: list(plane.lists[x]) if x in rest else []
    edges = [(x, y) for x in rest for y in near(x) if y not in some] + list(zip(around, around[1:] + around[:1]))
    out: dict[str, set] = {}

    def go(k: int, col: dict) -> None:
        if any(col.get(x) == col.get(y) is not None for x, y in edges):
            return
        if k == len(free):
            out.setdefault(form("".join(col[y] for y in around)), set())
            return
        for c in "abcd":
            go(k + 1, {**col, free[k]: c})
    go(0, have)
    return out


def follow_file(cfgs, text: str, library: dict) -> dict:
    """Follows one file, without paths and condition (b). Returns the numbers, and compares them with "count"."""
    head, *rest = [x for x in text.split("\n") if x.strip()]
    index, q = int(head.split()[1]), int(rest[0].split()[1])
    merge = tuple(tuple(map(int, b.split(", "))) for b in re.findall(r"\{(.*?)\}", rest[1]))
    edges = tuple(tuple(map(int, e)) for e in re.findall(r"(\d+)-(\d+)", rest[2]))
    s: dict[str, list] = {}
    for ln in rest[3:]:
        if ln in HEADS:
            right(ln not in s, ln)
            s[ln] = now = []
        else:
            now.append(ln)
    lists = {int(ln.split(": ")[0]): [int(x) for x in ln.split(": ")[1].split()] for ln in s["neighbours"]}
    c = cfgs[index - 1]
    right(c.r == q and set(lists) == set(range(q + 1, c.n + 1)) and all(set(lists[v]) == set(c.adj[v]) for v in lists), "neighbours")
    plane = Plane(q, lists)
    words = words_of(q, merge, edges)
    left = " ".join(s["left over"]).split()
    right(len(set(left)) == len(left) and all(form(w) == w for w in left), "left over")
    lemmas: set = set()
    said: set = set()
    top = cells = 0
    for ln in s.get("words", s.get("colourings", [])):
        if "allows" in ln:
            colours, now = ln.split("  allows ")
            right(len(colours) == len(lists) and now.split() ==
                  ["".join(x for x in "abcd" if all(colours[v - q - 1] != x for v in lists if i in lists[v])) for i in range(1, q + 1)], ln)
            top += 1
        else:
            right(all(plane.fits(w, colours) for w in ln.split()), ln)
            new = [form(w) for w in ln.split()]
            right(len(set(new)) == len(new) and not said & set(new) and set(new) <= words, "twice", ln)
            said |= set(new)
    settled = set(said)
    if "sides" in s:
        cells, more = follow_sides(plane, s["sides"], library, words, lemmas)
        settled |= more
    right(settled | set(left) == words and not settled & set(left), "words")
    right(not any(plane.extends(w) for w in left), "a word left over extends")

    known: dict[str, set] = {}                      # name of a line on the ring of K -> its words
    spots: dict = {"places": {}, "lines": {}}
    parts = part_words = lines = 0

    def target(name):
        right(name in known, "not earlier:", name)
        return known[name]

    def settle(rule: tuple, w: str) -> None:
        """Rule P for a word as it fits the colours"""
        part, colour, ring, word, name = rule
        right(part | set(colour) == set(lists) and shown(plane, dict(enumerate(w, 1)), colour, ring, word), w)
        if name[0] == "P":
            lemmas.update(library[name]["uses"])

    planes: dict = {}

    def on_place(head: str, body: list) -> bool:
        """A line "place k" or "Qn in place k". They stand in "steps", in L023, section 11, also in "list"."""
        nonlocal lines
        if m := re.fullmatch(r"place (\d+): ([\d ]+), ring ([\d ]+)", head):
            some, ring = ([int(x) for x in t.split()] for t in m.groups()[1:])
            right(not body and int(m[1]) == len(spots["places"]) + 1 and set(some) <= set(lists) and len(set(ring)) == len(ring)
                  and {y for x in some for y in lists[x]} - set(some) == set(ring), head)
            number = {y: i for i, y in enumerate(ring, 1)}
            inner = {x: [y if y in some else number[y] for y in lists[x]] for x in some}
            # vertices of the part get names, positions numbers
            inner = {f"v{x}": [f"v{lists[x][i]}" if lists[x][i] in some else y for i, y in enumerate(r)] for x, r in inner.items()}
            steps = {(row[i] - row[i - 1]) % len(ring) for row in inner.values() for i in range(len(row))
                     if isinstance(row[i], int) and isinstance(row[i - 1], int)}
            right(steps in ({1}, {len(ring) - 1}, set()), "the ring in order", head)
            spots["places"][m[1]], planes[m[1]] = (tuple(some), ring), Plane(len(ring), inner)
        elif m := re.fullmatch(r"(Q\d+) in place (\d+)\. ([abcd]+)(?:  (part|R) (.+)|  split (.+), (?:k = (\d+), "
                                r"(?:window|fan|tail family)|cases))?", head):
            right(m[2] in planes and m[1] not in spots["lines"] and (m[4] is None) == bool(body), head)
            here, (some, ring), u = planes[m[2]], spots["places"][m[2]], m[3]
            right(len(u) == here.q and not here.extends(u), head)
            if m[4] == "part":
                sub = {x: [y for y in lists[x]] for x in some}
                part, colour, around, word, name = follow_part(plane, m[5], library, spots)
                have = {**dict(zip(ring, u)), **colour}
                right(name[0] == "P" and part | set(colour) == set(sub) and "".join(have.get(y, "?") for y in around) == word
                      and all(have.get(y) != colour[x] for x in colour for y in lists[x]), head)
                lemmas.update(library[name]["uses"])
                lines += 1
            elif m[4] == "R":
                z = re.fullmatch(r"(?:in place (\d+) )?gives (.+)", m[5])
                right(z and (z[1] is None or z[1] in planes and z[1] != m[2]), head)
                large = spots["places"][z[1]] if z[1] else (tuple(lists), list(range(1, q + 1)))
                big = planes[z[1]] if z[1] else plane
                wanted = above(plane, (some, ring), large, u)
                found = []
                for x in z[2].split(" and "):
                    if e := re.fullmatch(r"E ([abcd]+) ([abcd]+)", x):
                        right(big.fits(e[2], e[1]), "colours", x)
                        found.append(form(e[2]))
                    else:
                        e = re.fullmatch(r"(Q\d+|part \d+|step \d+|entry \d+) ([abcd]+(?: \(as .+\))?)", x)
                        right(e, "word above", x)
                        w, v = second_references(big, e[2])[0]
                        if e[1][0] == "Q":
                            right(z[1] and "read" not in x and spots["lines"].get(e[1]) == (z[1], v), "earlier", x)
                        else:
                            right(not z[1] and v in target(e[1]), "earlier", x)
                        found.append(form(w))
                right(sorted(found) == sorted(wanted), "the words above", u, sorted(wanted))
                lines += len(found)
            else:
                def to(name):
                    if name[0] == "P":
                        lemmas.update(library[name]["uses"])
                        return {library[name]["word"]}
                    right(spots["lines"].get(name, ("",))[0] == m[2], "earlier", name)
                    return {spots["lines"][name][1]}
                lines += follow_swaps(here, u, m[6], int(m[7]), body, to, False) if m[7] else \
                    follow_step(here, [u], body, to, library, False, m[6] or "ab | cd")
            spots["lines"][m[1]] = m[2], form(u)
        else:
            return False
        return True

    rule = None
    for head, body in grouped(s.get("list", [])):
        if on_place(head, body):
            rule = None
            continue
        if head.startswith("part "):
            rule, parts = follow_part(plane, head[5:], library, spots), parts + 1
            continue
        m = re.fullmatch(r" ?(\d+)\. ([abcd]+)(?:  as ([abcd]+)|  split (.+), (?:k = (\d+), (?:window|fan|tail family)|cases))?( \(helper\))?", head)
        right(m and int(m[1]) == len(known) + 1, head)
        w = m[2]
        right(form(w) == w and len(w) == q and not plane.extends(w) and all({w} != x for x in known.values()), head)
        if m[4]:
            def to(name):
                if name[0] == "P":
                    lemmas.update(library[name]["uses"])
                    right(maps(library[name]["plane"].lists, lists, range(1, q + 1)), "shape", name)
                    return {library[name]["word"]}
                return target(name)
            lines += follow_swaps(plane, w, m[4], int(m[5]), body, to) if m[5] else follow_step(plane, [w], body, target, library, True, m[4])
        else:
            right(rule and form(m[3] or w) == w and not body, head)
            settle(rule, m[3] or w)
            part_words += 1
        known[f"entry {m[1]}"] = {w}

    for head, body in grouped(s.get("steps", [])):
        if not on_place(head, body):
            m = re.fullmatch(r"((part|step) (\d+))\. (.+)", head)
            right(m and int(m[3]) == 1 + sum(x.startswith(m[2]) for x in known), head)
            if m[2] == "part":
                rule, mine = follow_part(plane, m[4], library, spots), []
                for ln in body:
                    for x in ln.strip().split(", "):
                        w, _, v = x.partition(" as ")
                        right(form(v or w) == w, x)
                        settle(rule, v or w)
                        mine.append(w)
                parts, part_words = parts + 1, part_words + len(mine)
            else:
                mine = m[4].split(", ")
                right(all(len(w) == q for w in mine), head)
                lines += follow_step(plane, mine, body, target, library)
            right(mine and len(set(map(form, mine))) == len(mine) and not any(plane.extends(w) for w in mine), head)
            known[m[1]] = set(map(form, mine))
    done = set().union(*known.values())
    more = set()
    for ln in s.get("by symmetry", []):
        m = re.fullmatch(r"([abcd]+) is ((?:entry|part|step) \d+) (\(as [abcd]+, read [\d ]+\))", ln)
        right(m and m[1] in left and m[1] not in done | more, ln)
        right(second_references(plane, f"{m[1]} {m[3]}")[0][1] in target(m[2]), ln)
        more.add(m[1])
    right(set(left) <= done | more, "not settled", sorted(set(left) - done - more))
    pairs, of_lemmas = len(s["paths"]), sum(library[x]["lines"] for x in lemmas)
    total = pairs + top + cells + 1 + parts + lines + len(more) + of_lemmas
    by_word = pairs + len(settled) + 1 + part_words + lines + len(more) + of_lemmas
    first = s["count"][0]
    numbers = [int(x) for x in re.findall(r"\b\d+\b", re.sub(r"P\d+", "", first))]
    right(numbers[-1] == total == sum(numbers[:-1]) and s["count"][1] == f"word by word: {by_word}", "count", index, total, by_word)
    right(set(re.findall(r"P\d+", " ".join(s["count"]))) == lemmas and ("steps" not in s or s["count"][2].startswith("lemmas: ")), "names of lemmas")
    if "sides" in s:
        right(s["count"][2].endswith(f": {pairs + top + cells + 1 + part_words + lines + len(more) + of_lemmas}"), "third number")
    return {"total": total, "by_word": by_word, "words": len(words),
            "stay": sum(not plane.extends(w) for w in words), "left": len(left), "used": lemmas}


def second_ways(cfgs, texts, found) -> dict:
    libraries = {f: follow_library(texts[f + "parts.txt"]) for f in ("", "near/", "steps/")}
    for name, n in found.items():
        x = follow_file(cfgs, texts[name], libraries[main.folder_of(name)])
        need(all(x[k] == n[k] for k in ("total", "by_word", "words", "stay", "left")) and x["used"] == n["used"], "test", f"{name}: {x}")
    return libraries


# --------------------------------------------------------------------------
# 2. damage
# --------------------------------------------------------------------------

# what the second way does not look at: whether a shape is a disc, the word "helper", and the form of the lines
NOT_SECOND = {"disc", "helper", "format"}


def refused(run, reasons: set, what: str, judge=None, sample: bool = False) -> None:
    group = what.split(":")[0]
    try:
        run()
    except Rejected as err:
        need(err.reason in reasons, "test", f"{what}: refused because of {err}, expected {sorted(reasons)}")
        SEEN[err.reason] += 1
        if sample and judge:
            try:
                judge()
            except (Rejected, ValueError, IndexError, KeyError, AttributeError, UnboundLocalError, TypeError):
                BOTH["refused twice"] += 1          # the reader of the second way has no messages for bad forms
                return
            need(err.reason in NOT_SECOND, "test", f"{what}: only refused once: {err}")
            BOTH[f"only the checker: {err.reason}"] += 1
        return
    need(judge is not None, "test", f"{what}: not refused")
    try:
        judge()
    except Rejected as err:
        raise Rejected("test", f"{what}: not refused, but the second way says {err}") from err
    HARMLESS[group] += 1


PLACE_OF_PART = {"part", "colours", "cell", "earlier", "word", "reading", "format", "place", "walk"}
LINE = {"results", "result", "swap", "colouring", "earlier", "reading", "case", "format", "word", "family", "k", "kind", "part", "place",
        "colours", "helper"}


def damages(section: str, ln: str, rng):
    """For a line of a file: the damaged line (None: deleted), the reasons expected, what is done."""
    if section == "neighbours":
        a, row = ln.split(": ")
        r = row.split()
        yield f"{a}: {' '.join([r[1], r[0]] + r[2:])}", {"neighbours"}, "exchanged"
        yield f"{a}: {' '.join(r[1:])}", {"neighbours"}, "left out"
    elif section == "paths":
        pair, path, two = [x.strip() for x in ln.strip("|").split("|")]
        yield None, {"missing", "count", "path", "condition (b)", "pairs"}, "deleted"
        if "C1" not in pair:
            turn = pair.replace("merged (C4)", "different (C3)") if "C4" in pair else pair.replace("different (C3)", "merged (C4)")
            yield f"| {turn} | {path} | {two} |", {"pairs", "count", "path", "missing", "superfluous"}, "other kind"
            v = path.split(", ")
            yield f"| {pair} | {', '.join(v[:-2] + v[-1:])} | {two} |", {"path", "count"}, "vertex left out"
            one, last = two.split("; ")
            yield f"| {pair} | {path} | {one}; {one} |", {"path", "count"}, "one side twice"
            yield f"| {pair} | {path} | {v[1]}; {last} |", {"path", "count"}, "a vertex of the path counted"
    elif section == "condition (b)":
        yield None, {"condition (b)", "format"}, "deleted"
        yield re.sub(r"\d+$", "13", ln), {"condition (b)"}, "no end of the edge"
    elif section in ("words", "colourings"):
        if "allows" in ln:
            a, b = ln.split("  allows ")
            yield f"{changed(a, rng)}  allows {b}", {"colouring", "words"}, "colour"
            m = rng.choice(list(re.finditer(r"[abcd]+", b)))
            yield f"{a}  allows {put(b, m, changed(m[0], rng))}", {"colouring", "format"}, "allowed letters"
        else:
            m = rng.choice(list(re.finditer(r"[abcd]+", ln)))
            yield put(ln, m, changed(m[0], rng)), {"colouring", "words"}, "letter"
            w = ln.split()
            # a word left out of "colourings" can still be settled by the table of sides
            yield "   " + " ".join(w[1:]) if len(w) > 1 else None, {"words", "colouring", "count"}, "word left out"
    elif section == "left over":
        w = ln.split()
        yield "   " + " ".join(w[1:]) if len(w) > 1 else None, {"words", "helper"}, "word left out"
        yield f"{ln} {w[0]}", {"words"}, "word twice"
        m = rng.choice(list(re.finditer(r"[abcd]+", ln)))
        yield put(ln, m, changed(m[0], rng)), {"words"}, "letter"
    elif section == "count":
        for m in re.finditer(r"\b\d+", ln):
            yield put(ln, m, str(int(m[0]) + 1)), {"count"}, "number"
        yield None, {"count", "format"}, "deleted"
    elif section == "by symmetry":
        yield None, {"words", "format", "count"}, "deleted"
        m = re.search(r"(entry|part|step) (\d+)", ln)
        yield put(ln, m, str(int(m[2]) + 90), 2), {"earlier"}, "reference to nothing"
        m = re.search(r"read (\d+) (\d+)", ln)
        yield put(ln, m, f"read {m[2]} {m[1]}"), {"reading"}, "read in another order"
    elif " colours " in ln:                         # Rule P: in a list, a cell, a step, a lemma or a line on a place
        front, m = ln[:ln.index(" colours ")], re.search(r", ring ([\w ]+) shows ([abcd]+): ([PQ])(\d+)", ln)
        more = {"words", "row", "sides"} if section == "sides" else {"words"}
        x = rng.choice(list(re.finditer(r"= ([abcd])", ln)))
        yield put(ln, x, other(x[1], rng), 1), PLACE_OF_PART | more, "colour of a vertex"
        yield put(ln, m, changed(m[2], rng), 2), PLACE_OF_PART, "word of the part"
        ring = m[1].split()
        yield put(ln, m, " ".join(ring[1:]), 1), PLACE_OF_PART, "ring of the part, shorter"
        yield put(ln, m, " ".join(ring[1:] + ring[:1]), 1), PLACE_OF_PART, "ring of the part, turned"
        yield put(ln, m, "99", 4), {"earlier"}, "no such lemma"
        yield put(ln, m, str(int(m[4]) % 9 + 1), 4), PLACE_OF_PART, "other lemma"
        yield front + "," * (not front.endswith(",")) + " colours " + ln[ln.index(" colours ") + 9:].split(", ", 1)[1], \
            PLACE_OF_PART, "vertex without a colour"
    elif section == "sides":
        if ln.startswith("cut"):
            yield ln + " 12", {"sides", "format", "cell"}, "another vertex"
        elif ln.startswith("side"):
            yield re.sub(r"side \d+ ?", "side ", ln), {"sides", "format", "cell"}, "vertex left out"
            yield re.sub(r" \d+$", "", ln), {"sides"}, "arc too short"
        elif ln.startswith("row"):
            yield f"row {changed(ln[4:], rng)}", {"row", "cell", "words", "colours"}, "letter"
            yield None, {"cell", "row", "format", "words"}, "deleted"
        else:
            yield None, {"words", "sides", "count", "superfluous"}, "cell deleted"
            for m in list(re.finditer(r"\b[abcd]+\b", ln)):
                yield put(ln, m, changed(m[0], rng)), {"cell", "words"}, "letter of a cell"
    elif section == "head":
        if ln.startswith("ring"):
            yield "ring 8", {"ring", "index", "path", "merge", "neighbours"}, "ring size"
        elif ln.startswith("merge"):
            for b in re.findall(r"\{.*?\}", ln):
                x = b.strip("{}").split(", ")
                yield ln.replace(b, "{" + ", ".join(sorted([str(int(x[0]) % 9 + 1)] + x, key=int)) + "}"), \
                    {"merge", "crossing"}, "neighbours merged"
                if len(x) > 2:
                    yield ln.replace(b, "{" + ", ".join(x[1:]) + "}"), {"pairs", "missing", "merge", "crossing", "superfluous"}, "one less"
        elif re.match(r"added edges \d", ln):
            e = re.search(r"\d+-\d+(, )?", ln)
            yield re.sub(", $", "", put(ln, e, "")) if "," in ln else "added edges none", \
                {"pairs", "words", "condition (b)", "missing", "superfluous"}, "edge left out"
    elif " R " in ln:
        yield ln.split(" and ")[0] if " and " in ln else re.sub(r"  R .*", "", ln), {"Rule R", "case", "format"}, "word above left out"
        for m in list(re.finditer(r"\b[abcd]{2,}\b", ln)):
            yield put(ln, m, changed(m[0], rng)), {"Rule R", "colouring", "word", "reading", "earlier"}, "letter"
        if m := re.search(r"(step|part|entry|gives Q|and Q) ?(\d+)", ln):
            yield put(ln, m, str(int(m[2]) + 90), 2), {"earlier"}, "reference to nothing"
    elif ln.startswith("place"):
        a, b = ln.split(", ring ")
        r = b.split()
        yield f"{a}, ring {' '.join(r[1:])}", {"place", "part", "walk"}, "ring, shorter"
        yield f"{a}, ring {' '.join([r[1], r[0]] + r[2:])}", {"place", "part", "walk"}, "ring, exchanged"
        yield re.sub(r": \d+", ":", a) + f", ring {b}", {"place", "part", "walk", "format"}, "vertex left out"
    else:                                           # lines of lists, steps and lemmas
        if ln.startswith("     ") or "split" in ln:
            yield None, LINE | {"disc", "earlier"}, "deleted"
        for m in list(re.finditer(r"\b[abcd]{2,}\b", ln.split(" split")[0])):
            yield put(ln, m, changed(m[0], rng)), LINE | {"words"}, "letter"
        if m := re.search(r"\b(entry|part|step|Q|P) ?(\d+)(?=[: ]|$)", ln[4:]):
            m = re.compile(r"\b(entry|part|step|Q|P) ?(\d+)(?=[: ]|$)").search(ln, 4)
            yield put(ln, m, str(int(m[2]) + 90), 2), {"earlier", "format"}, "reference to nothing"
        if m := re.search(r"read (\d+) (\d+)", ln):
            yield put(ln, m, f"read {m[2]} {m[1]}"), {"reading"}, "read in another order"
        if m := re.search(r"split (\S+ \| \S+)", ln):
            yield put(ln, m, rng.choice([x for x in SPLITS if x != m[1]]), 1), LINE, "other split"
        if m := re.search(r"k = (\d+)", ln):
            yield put(ln, m, str(int(m[1]) + 1), 1), {"k"}, "k"
        if m := re.search(r"if (\d+) (~|!~) (\d+)", ln):
            yield put(ln, m, "~" if m[2] == "!~" else "!~", 2), {"results"}, "condition turned round"
            yield put(ln, m, "otherwise"), {"case", "format"}, "condition left out"
        for m in re.finditer(r"D\((\d+)\)", ln):
            yield put(ln, m, str(int(m[1]) % 6 + 1), 1), {"results", "case"}, "block"
        if " u D" in ln:
            yield re.sub(r" u D\(\d+\)", "", ln, count=1), {"results"}, "one block less"
        if m := re.match(r"     (\d+)((?: \d+)*)  ", ln):
            yield put(ln, m, str(int(m[1]) % 8 + 1), 1), {"swap", "family", "result", "format", "kind"}, "position of a swap"
        if " (helper)" in ln:
            yield ln.replace(" (helper)", ""), {"helper"}, "not marked as a helper"


def one_line(lines: list, i: int, new: str | None) -> str:
    return "\n".join(lines[:i] + ([] if new is None else [new]) + lines[i + 1:])


def damage_file(cfgs, name: str, text: str, lemmas, library, rng, often: float, check=main.check_file) -> None:
    """check: the checker of the file; src/test_ring12.py gives its own."""
    lines = text.rstrip("\n").split("\n")
    section = "head"
    blind = {"paths", "condition (b)", "neighbours", "head"}
    for i, ln in enumerate(lines):
        if ln in HEADS:
            section = ln
            t = one_line(lines, i, None)
            refused(lambda: check(cfgs, name, t, lemmas), {"format", "words", "path", "count", "sides", "condition (b)", "index",
                                                                    "colouring", "row", "neighbours", "pairs"},
                    f"{section}: name deleted: {name}")
            continue
        for new, reasons, what in damages(section, ln, rng):
            if new == ln or section not in blind and rng.random() > often:
                continue
            t = one_line(lines, i, new)
            refused(lambda: check(cfgs, name, t, lemmas), reasons, f"{section}: {what}: {name}: {ln!r} -> {new!r}",
                    None if section in blind else lambda: follow_file(cfgs, t, library), rng.random() < 0.15)
    wrong = name.replace(re.search(r"\d{3}", name)[0], "001")
    refused(lambda: check(cfgs, wrong, text, lemmas), {"format"}, f"head: name of the file: {name}")


def damage_library(text: str, read, rng, name: str) -> None:
    lines = [x for x in text.split("\n") if x.strip()]
    for i, ln in enumerate(lines):
        if ln.startswith("shape"):
            q = int(re.search(r"ring (\d+)", ln)[1])
            row = rng.choice(ln.split("; ")).split(": ")[-1]
            r = row.split()
            some = [(ln.replace(f"ring {q}", f"ring {q + 1}"), "ring size"), (ln.replace(row, " ".join([r[1], r[0]] + r[2:])), "exchanged"),
                    (ln.replace(row, " ".join(r[1:])), "left out")]
            some = [(new, {"disc", "lists", "walk", "format", "position", "part", "shape", "index"}, what) for new, what in some]
        else:
            some = damages("list", ln, rng)
        for new, reasons, what in some:
            if new != ln and rng.random() < 0.6:
                t = one_line(lines, i, new)
                refused(lambda: read(t), reasons, f"lemmas: {what}: {name}: {ln!r} -> {new!r}", lambda: follow_library(t), rng.random() < 0.3)


def damage_catalogue(cfgs, text: str, lemmas, rng) -> None:
    for block in text.rstrip("\n").split("\n\n"):
        lines = block.strip("\n").split("\n")
        h, side, arc = (re.search(x, lines[0])[1] for x in (r"h = (\d+)", r"side ([\d ]+),", r"arc ([\d ]+)"))
        c = cfgs[int(re.search(r"configuration (\d+)", lines[0])[1]) - 1]
        row = ""

        def fits(ln: str) -> None:
            """Another colouring of the side can fit as well."""
            m = re.fullmatch(r"   ([abcd]) with ([abcd]+)", ln)
            have = {h: m[1], **dict(zip(arc.split(), row)), **dict(zip(side.split(), m[2]))}
            right(len(m[2]) == len(side.split()) and all(have[v] != have[str(y)] for v in side.split() for y in c.adj[int(v)]), row, ln)

        def bad(i, new, reasons, what, judge=None):
            refused(lambda: sides.check_catalogue(one_line(lines, i, new), cfgs, lemmas), reasons,
                    f"catalogue: {what}: {lines[i]!r} -> {new!r}", judge and (lambda: judge(new)))
        for i, ln in enumerate(lines):
            if ln.startswith(("side", "also")):
                m = re.search(r"h = (\d+)", ln)
                bad(i, put(ln, m, str(int(m[1]) + 1), 1), {"side", "cell"}, "other h")
                m = re.search(r"arc ((?:\d+ ?)+)", ln)
                r = m[1].split()
                bad(i, put(ln, m, " ".join(r[1:] + r[:1]), 1), {"side"}, "arc turned")
            elif ln.startswith("row"):
                row = ln[4:]
                bad(i, None, {"format", "cell", "row"}, "row deleted")
            elif rng.random() < 0.4:
                bad(i, None, {"row", "format"}, "line deleted")
                if m := re.search(r"with ([abcd]+)", ln):
                    bad(i, put(ln, m, changed(m[1], rng), 1), {"cell"}, "colour", fits)
                    bad(i, re.sub(" with .*", " no", ln), {"cell"}, "no in place of colours")
                elif " no" in ln:
                    size = len(re.search(r"side ([\d ]+),", lines[0])[1].split())
                    bad(i, ln.replace(" no", " with " + "".join(rng.choice("abcd") for _ in range(size))), {"cell"}, "colours in place of no")


def damage_table(cfgs, found, text: str, sets, rng) -> None:
    lines, long = text.rstrip("\n").split("\n"), main.long_lists()
    refused(lambda: main.check_table(cfgs, found, one_line(lines, 5, None)), {"csv"}, "csv: row deleted")
    refused(lambda: main.check_table(cfgs, found, one_line(lines, 0, lines[0].replace("words", "word"))), {"csv"}, "csv: columns")
    for ln in lines[1:]:
        c = ln.split(",")

        def bad(k, new, reasons=()):
            row = dict(zip(main.COLUMNS, c[:k] + [new] + c[k + 1:]))
            refused(lambda: main.check_row(cfgs, found, row, long, sets[int(c[0])]), {"csv", *reasons}, f"csv: {main.COLUMNS[k]}: {ln} -> {new}")
        for k in (1, 9, 10):
            bad(k, str(int(c[k]) + 1))
        bad(11, "" if c[11] else "configuration-021.txt")
        if c[2]:
            bad(4, str(int(c[4]) + 27))
            bad(3, "1-2" if c[3] == "none" else f"{c[3]} 1-2", ("merge",))
            bad(2, put(c[2], re.search(r"\d+", c[2]), "12"))
            bad(5, str(int(c[5]) + 1))
            bad(6, str(int(c[5]) + 1))
            bad(8, c[7])
        if c[11]:
            for k in (6, 7, 8):
                bad(k, str(int(c[k]) + 1))


def damage_sentences(cfgs, some, texts, found, libraries, sets, rng) -> None:
    both = {i: main.left_over(texts[f"{f}configuration-{i:03}.txt"]) for i, f in {21: "", 134: "", 26: "steps/"}.items()}
    left, words = {i: x[0] for i, x in both.items()}, {i: x[1] for i, x in both.items()}
    limits.check_rules(left, words)
    for i, rule in limits.RULES.items():
        one = rng.choice(words[i])
        refused(lambda: limits.check_rules(left, words, {i: lambda w: rule(w) != (w == one)}), {"sentence"}, f"sentences: rule for {i}")
    old = limits.says
    for what, say in (("V4 and V5 exchanged", lambda n, w, q: old({"V4": "V5", "V5": "V4"}[n], w, q)),
                      ("V4 without its second half", lambda n, w, q: old(n, w, q) if n == "V5" else not (w[1] == w[3] != q)),
                      ("V5 without its second half", lambda n, w, q: old(n, w, q) if n == "V4" else not (w[1] == w[5] != q))):
        refused(lambda: limits.check_sentences(cfgs, some, say), {"sentence"}, f"sentences: {what}")
    refused(lambda: limits.check_places(cfgs, [{**some[0], "places": some[0]["places"][:-1]}]), {"side"}, "sentences: a place left out")
    for i, name in ((334, "configuration-134.txt"), (116, "configuration-021.txt")):
        c = {334: 15, 116: 116}[i]
        word = rng.choice(sorted(sets[c]))
        file = f"near/configuration-{c:03}.txt"
        n = {**found[name], "settled": found[name]["settled"] | {word}}
        refused(lambda: main.check_largest_sets(cfgs, {}, {file: n}), {"largest set"}, f"sentences: {word} of M of {c} settled")
    turned = {k: n for k, n in found.items() if k.startswith("one-table")}
    k = "one-table-045.txt"
    refused(lambda: main.check_one_table({**turned, k: {**turned[k], "cut": [12]}}, some), {"sides"}, "sentences: another cut for 45")


def damage_draft(state: dict, text: str, rng) -> None:
    wanted = draft.everything(state)
    draft.check_draft(state, text)
    for name, lines in wanted.items():
        a, b = text.index(f"<!-- BEGIN {name} -->"), text.index(f"<!-- END {name} -->")
        block = text[a:b].split("\n")
        for j, ln in enumerate(block):
            if j and ln.strip() and ln != "```":
                join = lambda new: text[:a] + "\n".join(block[:j] + new + block[j + 1:]) + text[b:]
                refused(lambda: draft.compare(join([]), name, lines), {"draft"}, f"draft: {name}: line deleted")
                for m in (x := list(re.finditer(r"\w+", ln))) and rng.sample(x, min(3, len(x))):
                    new = join([put(ln, m, "7" if m[0] != "7" else "8")])
                    refused(lambda: draft.compare(new, name, lines), {"draft"}, f"draft: {name}: {m[0]}")
        refused(lambda: draft.compare(text.replace(f"<!-- END {name} -->", ""), name, lines), {"draft"}, f"draft: {name}: mark")
    for name, said in limits.SAID.items():
        a = re.search(r"\s+".join(map(re.escape, said.split())), text)
        for m in rng.sample(list(re.finditer(r"\w+|[≠=]", a[0])), 6):
            new = text[:a.start()] + put(a[0], m, {"≠": "=", "=": "≠"}.get(m[0], "7" if m[0] != "7" else "8")) + text[a.end():]
            refused(lambda: draft.check_said(state["found"], new), {"draft"}, f"draft: the sentence on {name}: {m[0]}")
    for folder, i in draft.PRINTED:
        m = re.search(rf"### Configuration {i} .*?(\d+) /", text)
        new = text[:m.start(1)] + str(int(m[1]) - 1) + text[m.end(1):]
        refused(lambda: draft.check_said(state["found"], new), {"draft"}, f"draft: the heading of {i}")
    refused(lambda: draft.check_draft(state, text.replace("`src/test_ring11.py`", "`src/tset_ring11.py`").replace(
        "`src/ring11_sides.py`", "`src/ring11_side.py`")), {"draft"}, "draft: name of a file")


# --------------------------------------------------------------------------
# 4. second ways for the limits
# --------------------------------------------------------------------------

def crossing_free(r: int):
    """All divisions of the ring positions into blocks without crossing and without two neighbours in one block."""
    for d in divisions(r):
        if all(d[i] != d[i - 1] for i in range(r)):
            yield d


def fewest_by_regions(r: int) -> tuple[int, set]:
    """Lemma 2: 4 times the product of 3 * 2^(m-2) over the regions, divided by the 24 ways to name the colours."""
    n, low = 0, set()
    for d in crossing_free(r):
        n += 1
        # ring edge i lies between the positions i and i+1; two edges are in one region if no block separates them
        edges, sizes = set(range(r)), []
        while edges:
            e = min(edges)
            region = {f for f in edges if all(len({(e < i <= f) for i in range(r) if d[i] == b}) == 1 for b in set(d))}
            edges -= region
            sizes.append(len(region))
        need(min(sizes) >= 2, "test", "a region with one ring edge")
        ways = 4
        for m in sizes:
            ways *= 3 * 2 ** (m - 2)
        need(ways % 24 == 0, "test", "colourings")
        low.add(ways // 24)
    return n, low


def limits_again(cfgs, sets, rng) -> str:
    for r in (5, 7, 9, 11):
        n, _, low = limits.fewest_words(r)
        need((n, low) == fewest_by_regions(r), "test", f"Lemma 2 for a ring of {r}")
    # every family that the statement on 116 uses has a union of blocks for every pattern
    words = rng.sample(allowed_words(11, (), ()), 120)
    n = 0
    for w in words:
        for split, order in SPLITS.items():
            x = w.translate(str.maketrans(order, "abcd"))
            change = [i for i in range(1, 12) if (x[i - 1] in "ab") != (x[i % 11] in "ab")]
            need(sorted(change) == sorted(limits.change_edges(w, split)), "test", f"change edges of {w}")
            k = len(change) // 2
            if k < 2:
                continue
            blocks = []
            for p in second_patterns(x):
                blocks.append([{i for i, y in enumerate(p, 1) if y == b} for b in set(p)])
            for f in limits.numbered_families(k):
                swaps = [{y for y in range(1, 12) if sum(change[i] < y for i in border) % 2} for border in f]
                need(all(any(all(b <= s or not b & s for b in bs) for s in swaps) for bs in blocks), "test", f"family for {w}")
                n += 1
    # M: every word of it keeps, for every split, a pattern all of whose swaps stay in it
    for i in (334, 116):
        some = sets[i]
        plane = Plane(11, {v: list(cfgs[i - 1].adj[v]) for v in range(12, cfgs[i - 1].n + 1)})
        for w in rng.sample(sorted(some), 60):
            need(not plane.extends(w), "test", f"{i}: {w} of M extends")
            for order in SPLITS.values():
                x = w.translate(str.maketrans(order, "abcd"))
                stays = False
                for p in second_patterns(x):
                    names = [min(i for i, y in enumerate(p, 1) if y == b) for b in dict.fromkeys(p)]
                    stays = stays or all(form(exchanged(x, p, [y for y, t in zip(names, take) if t]) if any(take) else x) in some
                                         for take in product((0, 1), repeat=len(names)))
                need(stays, "test", f"{i}: {w} of M")
    return f"Lemma 2 for ring sizes 5 to 11 from the regions; {n} families against all patterns; 120 words of M of 334 and 116"


def run() -> int:
    t = time.time()
    rng = random.Random(18)
    cfgs = parse()
    texts = main.read_texts()
    libraries, found, some, sizes = main.check_files(cfgs, texts)
    table = main.TABLE.read_text(encoding="utf-8")
    rows, sets = main.check_table(cfgs, found, table)
    second = second_ways(cfgs, texts, found)
    print(f"second way: {len(found)} derivations and {sum(map(len, second.values()))} lemmas, the same counts; {time.time() - t:.0f} s", flush=True)
    print(f"second way: {limits_again(cfgs, sets, rng)}; {time.time() - t:.0f} s", flush=True)
    for f, read in (("", main.A.read_parts), ("near/", main.A.read_parts), ("steps/", main.places.read_library)):
        damage_library(texts[f + "parts.txt"], read, rng, f)
    print(f"lemmas damaged; {time.time() - t:.0f} s", flush=True)
    for name in found:
        f = main.folder_of(name)
        damage_file(cfgs, name, texts[name], libraries[f], second[f], rng, OFTEN)
    print(f"files damaged; {time.time() - t:.0f} s", flush=True)
    damage_catalogue(cfgs, texts["catalogue.txt"], libraries[""], rng)
    damage_table(cfgs, found, table, sets, rng)
    damage_sentences(cfgs, some, texts, found, libraries, sets, rng)
    damage_draft({"texts": texts, "found": found, "sides": some, "rows": rows, "libraries": sizes},
                 draft.DRAFT.read_text(encoding="utf-8"), rng)
    print(f"refused: {sum(SEEN.values())} ({', '.join(f'{k} {n}' for k, n in SEEN.most_common())})")
    print(f"harmless, accepted by the second way too: {sum(HARMLESS.values())} ({', '.join(f'{k} {n}' for k, n in HARMLESS.most_common())})")
    print(f"a sample of the refused ones for the second way: {', '.join(f'{k} {n}' for k, n in BOTH.most_common())}")
    print(f"ok, {time.time() - t:.0f} s")
    return 0


OFTEN = 0.75                                        # the share of the damages that is tried

if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    try:
        sys.exit(run())
    except Rejected as error:
        print("FAILED", error)
        sys.exit(1)
