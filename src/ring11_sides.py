"""For src/check_ring11.py: tables of sides, the catalogue of sides, and rows "different" inside one block. The draft is L018.

A file with a table of sides has the sections of results/added_edges/, but "sides" in place of "words":

    sides
    cut 12 18                                          H: one vertex of K or two adjacent ones
    side 13 14 15, arc 1 2 3 4 5 6                     a union of components of K without H, and all its ring neighbours
    row abacba                                         the letters on the arc, in the order of the arc, in standard form
       cb with dbd                                     colours of H, and colours of the side in the order given
       bc by part 13 14, colours ..., ring ... shows ...: P1 (as ...)        Rule P for a part inside the side

"colourings" may stand before "sides"; it has the form of the section "words" of L012, for some of the words. A word is
settled by the table if for some colours of H, different from those of its ring neighbours, every side has a cell, at most
one of them "by". Whatever is in neither place is left over. Failures raise Rejected.
"""
from __future__ import annotations

import re
from itertools import product

from . import check_added_edges as A
from .added_edges import Disc, allowed_words, readings, standard
from .merge_walk import need, path_shows
from .rsst_format import Config
from .stage3_small_identities import surely_distinct

RULE = A.RULE.replace(r"(?: \(as ([abcd]+), read ([\d ]+)\))?", r"(?: \(as ([abcd]+)(?:, read ([\d ]+))?\))?")
KINDER = "word by word, colourings and cells in place of words: "


# --------------------------------------------------------------------------
# paths
# --------------------------------------------------------------------------

def check_paths(c: Config, merge, edges, rows, ends_b) -> int:
    """As in L012, but a row "different (C3)" may name two positions of one block, if the count of another path needs it. It
    says that their images in T are different; this is before anything is merged (Lemma C of L004)."""
    inside, rest = {}, []
    for row in rows:
        m = re.match(r"\| (\d+), (\d+) different \(C3\) \|", row)
        pair = m and tuple(sorted((int(m[1]), int(m[2]))))
        if not pair or not any(set(pair) <= set(b) for b in merge):
            rest.append(row)
            continue
        need(pair not in inside, "pairs", f"twice: {row}")
        cells = [x.strip() for x in row.strip().strip("|").split("|")]
        need(len(cells) == 3 and re.fullmatch(r"\d+(, \d+)+", cells[1]) and cells[2].count("; ") == 1, "format", row)
        path = [int(x) for x in cells[1].split(", ")]
        need(all(1 <= x <= c.n for x in path) and tuple(sorted((path[0], path[-1]))) == pair, "path", row)
        need(path_shows(c, path, "C3", [A.side_of(c, x) for x in cells[2].split("; ")], []), "count", row)
        need(surely_distinct(c, *pair), "pairs", row)
        inside[pair] = row
    tests = A.check_paths(c, merge, edges, rest, ends_b, inside)
    for pair in inside:                             # each of them is needed
        try:
            A.check_paths(c, merge, edges, rest, ends_b, [p for p in inside if p != pair])
        except A.Rejected:
            continue
        need(False, "pairs", f"not needed: {inside[pair]}")
    return tests


# --------------------------------------------------------------------------
# cells and sides
# --------------------------------------------------------------------------

def read_cell(disc: Disc, cut, side, arc, row: str, ln: str, lemmas) -> tuple[str, bool, set]:
    """One line of a row. Returns the letters of the cut, whether the side is continued, and the lemmas used."""
    need(m := re.fullmatch(r"   ([abcd]+) (?:with ([abcd]+)|by (part .*))", ln), "format", ln)
    need(len(m[1]) == len(cut), "cell", ln)
    colour = {**dict(zip(arc, row)), **dict(zip(cut, m[1]))}
    proper = lambda some: all(colour[v] != colour[y] for v in some for y in disc.lists[v] if y in colour)
    if m[2]:
        need(len(m[2]) == len(side), "cell", ln)
        colour |= dict(zip(side, m[2]))
        need(all(y in colour for v in side for y in disc.lists[v]) and proper(side), "cell", f"{ln}: colours")
        return m[1], True, set()
    need(z := re.fullmatch(RULE, m[3]), "format", ln)
    r = A.read_rule(z.groups())
    part = set(r.part)
    need(part and len(part) == len(r.part) and part <= set(side) and set(r.colours) == set(cut) | set(side) - part
         and all(r.colours[v] == x for v, x in zip(cut, m[1])), "cell", f"{ln}: vertices")
    colour |= r.colours
    need(proper(set(side) - part) and set(r.ring) <= set(colour) and "".join(colour[y] for y in r.ring) == r.shows,
         "cell", f"{ln}: colours")
    need(r.lemma in lemmas, "earlier", ln)
    lemma = lemmas[r.lemma]
    need(r.ring in readings(lemma.disc, disc.lists, part), "part", f"{ln}: not the shape of {r.lemma}")
    A.read_as(lemma.disc, r.shows, r.renamed, r.read, lemma.word, ln)
    return m[1], False, set(lemma.uses)


def read_sides(disc: Disc, lines, lemmas) -> tuple[list, list, int, set]:
    """Returns the cut, the sides (vertices, arc, rows), the number of cells and the lemmas used."""
    need(m := re.fullmatch(r"cut (\d+)(?: (\d+))?", lines[0]), "format", lines[0])
    cut = [int(x) for x in m.groups() if x]
    need(set(cut) <= set(disc.lists) and (len(cut) == 1 or cut[1] in disc.lists[cut[0]]), "sides", lines[0])
    sides, row, n, used = [], None, 0, set()
    for ln in lines[1:]:
        if m := re.fullmatch(r"side (\d+(?: \d+)*), arc (\d+(?: \d+)*)", ln):
            side, arc = ([int(x) for x in t.split()] for t in m.groups())
            row = None
            need(len(set(side)) == len(side) and set(side) <= set(disc.lists) - set(cut) and len(set(arc)) == len(arc),
                 "sides", ln)
            touched = {y for v in side for y in disc.lists[v]} - set(side) - set(cut)
            need(touched == set(arc), "sides", f"{ln}: it touches {sorted(touched)}")
            sides.append((side, arc, {}))
        elif m := re.fullmatch(r"row ([abcd]+)", ln):
            need(sides, "format", ln)
            row = m[1]
            need(len(row) == len(sides[-1][1]) and row not in sides[-1][2] and standard(row) == row, "row", ln)
            sides[-1][2][row] = {}
        else:
            need(row, "format", ln)
            side, arc, rows = sides[-1]
            h, goes, uses = read_cell(disc, cut, side, arc, row, ln, lemmas)
            need(standard(row + h) not in {standard(row + x) for x in rows[row]}, "cell", f"{ln}: twice")
            rows[row][h] = goes
            used |= uses
            n += 1
    need(len(sides) >= 2 and all(rows and all(rows.values()) for _, _, rows in sides), "sides", "rows without cells")
    need(sorted(v for side, _, _ in sides for v in side) == sorted(set(disc.lists) - set(cut)), "sides", "the vertices")
    return cut, sides, n, used


def settled_by(disc: Disc, cut, sides, w: str) -> list | None:
    """The cells (side, row, colours of the cut) that settle the word, or None."""
    for h in product("abcd", repeat=len(cut)):
        given = dict(zip(cut, h))
        if any(given[v] == (given.get(y) if y in disc.lists else w[y - 1]) for v in cut for y in disc.lists[v]):
            continue
        cells, by = [], 0
        for i, (_, arc, rows) in enumerate(sides):
            v = standard("".join(w[y - 1] for y in arc) + "".join(h))
            row = v[:len(arc)]
            x = next((x for x in rows.get(row, ()) if standard(row + x) == v), None)
            if x is None:
                break
            by += not rows[row][x]
            cells.append((i, row, x))
        else:
            if by <= 1:
                return cells
    return None


# --------------------------------------------------------------------------
# a file with a table of sides
# --------------------------------------------------------------------------

def split_colourings(text: str) -> tuple[str, list[str]]:
    """Takes the section "colourings" out."""
    if "\ncolourings\n" not in text:
        return text, []
    a, b = text.split("\ncolourings\n", 1)
    need("\nsides\n" in b, "format", "colourings stand before sides")
    k = b.index("\nsides\n")
    return a + b[k:], b[:k].split("\n")


def check_colourings(disc: Disc, lines, words, left) -> tuple[int, set]:
    """Some words with colourings of K. Returns the number of colourings and the words."""
    shown, inside, n, empty = set(), None, 0, False
    for ln in lines:
        if m := re.fullmatch(r"([abcd]+)  allows ([abcd ]+)", ln):
            need(len(m[1]) == len(disc.vertices) and not empty, "colouring", ln)
            inside, n, empty = dict(zip(disc.vertices, m[1])), n + 1, True
            free = ["".join(x for x in "abcd" if all(inside[v] != x for v in disc.vertices if y in disc.lists[v]))
                    for y in range(1, disc.q + 1)]
            need(m[2].split(" ") == free, "colouring", f"{ln}: allowed are {free}")
        else:
            need(inside and re.fullmatch(r"   [abcd]+(?: [abcd]+)*", ln), "format", ln)
            for w in ln.split():
                need(len(w) == disc.q and disc.fits(w, inside), "colouring", f"{w} does not fit")
                need(standard(w) in words and standard(w) not in shown and standard(w) not in left, "words", w)
                shown.add(standard(w))
            empty = False
    need(not empty, "colouring", "one without words")
    return n, shown


def check_sides(c: Config, text: str, lemmas, entries_of=A.read_entries, step=A.check_step) -> dict:
    """Everything in a file with a table of sides. entries_of, step: as in src/check_added_edges.py."""
    r = c.r
    need("\nsides\n" in text and "\nwords\n" not in text, "format", "sections")
    body, first = split_colourings(text.rstrip("\n"))
    body, _, kinder = body.rpartition("\n")
    need(m := re.fullmatch(re.escape(KINDER) + r"(\d+)", kinder), "format", kinder)
    kinder = int(m[1])
    p = A.read_proof(body.replace("\nsides\n", "\nwords\n"), entries_of)
    s = p.sections
    need(p.ring == r >= 6, "ring", str(p.index))
    lists = A.read_lists(s["neighbours"])
    need(list(lists) == list(range(r + 1, c.n + 1)) and all(A.same_list(lists[v], list(c.adj[v])) for v in lists),
         "neighbours", str(p.index))
    need(all({y for y in c.adj[x] if y <= r} == {x % r + 1, (x - 2) % r + 1} for x in range(1, r + 1)), "ring")
    disc = Disc(r, lists)
    disc.check()
    A.check_drawable(r, p.merge, p.edges)
    tests_b = check_paths(c, p.merge, p.edges, s["paths"], s.get("condition (b)", []))
    need(("condition (b)" in s) == (tests_b > 0), "condition (b)", "the section")

    cut, sides, cells, used = read_sides(disc, s["words"], lemmas)
    words = sorted(allowed_words(r, p.merge, p.edges))
    left = [w for ln in s["left over"] for w in ln.split()]
    colourings, shown = check_colourings(disc, first, set(words), set(left))
    stay, hit = [], set()
    for w in words:
        if w not in shown:
            found = settled_by(disc, cut, sides, w)
            hit |= set(found or ())
            if found is None:
                stay.append(w)
    need(len(set(left)) == len(left) and sorted(left) == stay, "words", f"{p.index}: left over are {stay[:5]} ...")
    need(not any(disc.extends(w) for w in left), "words", "a word left over extends")

    earlier: dict[str, str] = {}
    done, swaps, by_part = set(), 0, 0
    for e in p.entries:
        what = f"{p.index}, entry {e.name} {e.word}"
        need(e.name == str(len(earlier) + 1), "format", f"number of {what}")
        A.check_word(disc, e.word, earlier.values(), what)
        if e.rule:
            need(A.is_ring_colouring(e.fitted, r) and standard(e.fitted) == e.word, "word", what)
            A.check_rule(disc, e.rule, e.fitted, lemmas, what)
            used |= lemmas[e.rule.lemma].uses
            by_part += 1
        else:
            step(disc, e, earlier, what)
            swaps += e.k
        need(e.helper == (e.word not in left), "helper", what)
        earlier[e.name] = e.word
        done |= {e.word} & set(left)
    symmetric = s.get("by symmetry", [])
    for ln in symmetric:
        need(m := re.fullmatch(r"([abcd]+) is entry (\d+) \(as ([abcd]+), read ([\d ]+)\)", ln), "format", ln)
        need(m[1] in left and m[1] not in done, "words", ln)
        need(m[2] in earlier, "earlier", ln)
        A.read_as(disc, m[1], m[3], A.places_of(m[4]), earlier[m[2]], ln)
        done.add(m[1])
    need(done == set(left), "words", f"{p.index}: not settled: {sorted(set(left) - done)}")

    pairs, n = len(s["paths"]), len(symmetric)
    lines, of_parts = swaps + p.groups + n, sum(lemmas[x].lines for x in used)
    total = pairs + colourings + cells + 1 + lines + of_parts
    rest = 1 + swaps + by_part + n + of_parts
    by_word, kind = pairs + len(words) - len(left) + rest, pairs + colourings + cells + rest
    names = ", ".join(sorted(used, key=lambda x: int(x[1:])))
    said = [f"{pairs} pairs, " + f"{colourings} colouring{'s' * (colourings > 1)}, " * (colourings > 0)
            + f"{cells} cells, 1 (no word is missing), {lines} lines" + f", {of_parts} lines of {names}" * bool(used)
            + f": {total}", f"word by word: {by_word}"]
    need(s["count"] == said and kinder == kind, "count", f"{p.index}: computed {said}, {kind}")
    return {"ring": r, "words": len(words), "left": len(left), "total": total, "by_word": by_word, "kinder": kind,
            "pairs": pairs, "cells": cells, "colourings": colourings, "used": used, "merge": p.merge, "edges": p.edges,
            "settled": set(earlier.values()) | set(words), "cut": cut,
            "arcs": [(sorted(side), arc) for side, arc, _ in sides],
            "unused": cells - len(hit)}


# --------------------------------------------------------------------------
# the catalogue
# --------------------------------------------------------------------------

def arc_words(q: int) -> list[str]:
    """All words on q places in a row, with different neighbours, in standard form."""
    out = ["a"]
    for _ in range(1, q):
        out = [w + x for w in out for x in "abcd"[:len(set(w)) + 1] if x != w[-1]]
    return out


def place_of(c: Config, h: int, side, arc, what: str) -> dict:
    """The lists of the side at one place; the arc runs along the ring, and nothing but h and the arc touches the side."""
    r = c.r
    need(len({h, *side, *arc}) == 1 + len(side) + len(arc) and all(r < v <= c.n for v in [h] + side)
         and all(1 <= y <= r for y in arc), "side", what)
    steps = {(b - a) % r for a, b in zip(arc, arc[1:])}
    need(steps in ({1}, {r - 1}), "side", what)
    need({y for v in side for y in c.adj[v]} - {h, *side} == set(arc), "side", what)
    return {v: list(c.adj[v]) for v in side}


def check_catalogue(text: str, cfgs, lemmas) -> dict:
    """One side: a table that is complete for all words on the arc (with equal letters at the places named) and all colours of
    h. A cell has colours of the side, a part, or "no": no colours fit. Then the other places with the same lists."""
    lines = text.split("\n")
    numbers = lambda x: [int(y) for y in x.split()]
    spot = r"(\d+): h = (\d+), side ([\d ]+), arc ([\d ]+)"
    need(m := re.fullmatch(rf"side (V\d) in configuration {spot}(?:, equal letters at places ([\d ]+))?", lines[0]),
         "format", lines[0])
    name, h, side, arc, equal = m[1], int(m[3]), numbers(m[4]), numbers(m[5]), numbers(m[6] or "")
    c = cfgs[int(m[2]) - 1]
    lists = place_of(c, h, side, arc, lines[0])
    disc = Disc(c.r, {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)})
    rows, row, used, places = {}, None, set(), [(int(m[2]), h, side, arc)]
    for ln in lines[1:]:
        if z := re.fullmatch(rf"also in {spot}", ln):
            need(row is None, "format", ln)
            i, k, x, a = int(z[1]), int(z[2]), numbers(z[3]), numbers(z[4])
            need(1 <= i <= len(cfgs) and len(x) == len(side) and len(a) == len(arc), "side", ln)
            other = place_of(cfgs[i - 1], k, x, a, ln)
            to = dict(zip([h] + side + arc, [k] + x + a))
            need(any(all(A.same_list([to[y] for y in lists[v]], other[to[v]][::e]) for v in side) for e in (1, -1)),
                 "side", f"{ln}: other lists")
            need((i, k, sorted(x)) not in [(j, g, sorted(y)) for j, g, y, _ in places], "side", f"{ln}: twice")
            places.append((i, k, x, a))
        elif z := re.fullmatch(r"row ([abcd]+)", ln):
            row = z[1]
            need(row not in rows, "row", ln)
            rows[row] = {}
        elif z := re.fullmatch(r"   ([abcd]) no", ln):
            need(row and z[1] not in rows[row], "cell", ln)
            given = {**dict(zip(arc, row)), h: z[1]}
            for some in product("abcd", repeat=len(side)):
                colour = {**given, **dict(zip(side, some))}
                need(any(colour[v] == colour[y] for v in side for y in lists[v]), "cell", f"{ln}: {''.join(some)} fits")
            rows[row][z[1]] = "no"
        else:
            need(row and len(row) == len(arc), "format", ln)
            x, goes, uses = read_cell(disc, [h], side, arc, row, ln, lemmas)
            need(x not in rows[row], "cell", ln)
            rows[row][x] = ln.split(" with ")[1] if goes else re.search(r": (P\d+)", ln)[1]
            used |= uses
    need(set(rows) == {w for w in arc_words(len(arc)) if len({w[i - 1] for i in equal}) <= 1}, "row", f"{name}: the rows")
    for w, cells in rows.items():
        need(all(standard(w + x) == w + x for x in cells) and set(w + x for x in cells) == {standard(w + x) for x in "abcd"},
             "row", f"{name} {w}: the colours of h")
    seen = [{i for i, y in enumerate(a, 1) if y in cfgs[k - 1].adj[g]} for k, g, _, a in places]
    need(all(x == {1, len(arc)} for x in seen), "side", f"{name}: h sees the places {seen}")
    flat = [(w, x, v) for w, cells in rows.items() for x, v in cells.items()]
    return {"name": name, "places": places, "rows": rows, "equal": equal, "used": used,
            "with": sum(v[0] not in "nP" for *_, v in flat), "by": sum(v[0] == "P" for *_, v in flat),
            "no": sum(v == "no" for *_, v in flat), "idle": sum(x in (w[0], w[-1]) for w, x, _ in flat),
            "degrees": [len(lists[v]) for v in side], "sees": [[arc.index(y) + 1 for y in lists[v] if y in arc] for v in side],
            "lists": [lists[v] for v in side]}
