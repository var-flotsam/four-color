"""Check the proofs of the draft L015 for the configurations of ring size 10: the files in results/case_steps/.

Usage:
  python -m src.check_case_steps            everything (less than a minute)
  python -m src.check_case_steps files      the files only
  python -m src.check_case_steps claims     the claims in words of section 6 and the statement on 36 (section 8)
  python -m src.check_case_steps draft      what the draft prints is what is in the files or is computed
  python -m src.check_case_steps print      the tables of the draft and the sentences with numbers, as computed

The exit code is 0 only if all is right. Do not run with python -O. What no program checks stands in the draft, section 9.

results/case_steps/parts.txt is the library of lemmas on parts. A shape is given by its vertices A, B, ... with the cyclic
lists of their neighbours; numbers are the positions of its ring. Lemma Qn says that its word is never in S(L):

    shape 1, ring 6, A: 1 2 3 B 6; B: A 3 4 5 6
    Q1. acadbc                                         the word; the split is always ab | cd
         if 3 !~ 5: swap D(3)                          a case: a condition and one or two blocks to swap
            E da: acbdbc, bcbdbc                       all results for the patterns that come to this case, each with
         otherwise: swap D(6)                          colours of A, B, ... that fit, or an earlier lemma on this shape
            E bc: acadbd, adadbd
    Q33. ababcacdb  part C D E, colours A = d, B = c, ring B 4 5 6 7 8 9 shows cbcacdb: Q7 (as abacadb)

The cases are read from above; the first whose condition holds is used. p ~ q: the positions p and q are in one block of
the pattern; p !~ q: they are not; p = c, p != c: the letter at p. D(p) is the block of p, "D(p) u D(q)" the union.

results/case_steps/configuration-NNN.txt, in the numbering of data/rsst/unavoidable.conf:

    configuration 11
    ring 10
    merge {1, 9} {2, 4} {5, 7}
    added edges 1-7                                    or: added edges none
    neighbours                                         these sections are as in results/added_edges/
    11: 13 5 14 15 1 12
    paths
    | 1, 9 merged (C4) | 1, 15, 9 | 11; ring 10 |
    condition (b)                                      only if an added edge has two unmerged ends
    words
    abccbda  allows cd ac abc ab bd abd bd bcd cd acd
       cacababdca cacadadbcd                           the words that extend by these colours, renamed to fit
    left over
       ababcacbac                                      the words that do not extend, in standard form
    steps
    part 1. 13 16, colours 11 = d, ..., ring 2 3 4 5 11 12 shows abacdb: Q1
         abcbacabad as cabacbcacd                      the words that Rule P settles with this part, renamed to fit
    step 1. dbabcdcbdb, ababcacdac                     the words of the step, renamed so that the split is ab | cd
         if 4 ~ 8: swap D(2) u D(5)
            part 1: adcdabadac (as adcdacadab, read 5 4 3 2 1 10 9 8 7 6)
            E abdbcca: dabacdcbda                      results with colours, or in an earlier part or step
    symmetry
    5 4 3 2 1 10 9 8 7 6                               a word left over that is in no part or step is settled if the
                                                       letters at these positions form a word that is in one
    by symmetry
    abacadadcd: part 3 (as adacabadcd, read ...)       the same for a single word, with the place named
    count
    List: 13 pairs, 7 colourings, 1 (no word is missing), 3 parts, 41 results, 4 words by symmetry, 12 of lemmas: 81
    Word by word: 13 pairs, 44 words that extend, 1 (no word is missing), 6 words of parts, 41 results, 4 words by symmetry, 12 of lemmas: 121
    kinder count: 13 pairs, 7 colourings, 1 (no word is missing), 29 lines, 4 words by symmetry, 6 lines of lemmas: 60
    lemmas Q1 Q19 Q20

"(as v)" stands after a word whose standard form is v, "(as v, read i1 i2 ...)" after one whose letters at the positions
i1, i2, ... form v; the positions have to be a symmetry. A result is a pair (word of the step, new word), up to the names
of the colours. A line is a part, or one line "E ..." or "part n: ..." under a case.

results/case_steps/two-sides-NNN.txt has a second proof. In place of "words" it has "two sides":

    h 11                                               a vertex; without it K falls into two sides
    side 12 13 16, arc 1 2 3 4 5                       a side and the ring neighbours of the side and of h
    row abcba                                          the word on the arc, in standard form
       h = b with cda                                  colours for h and for the vertices of the side
       h = d by part 12 16, colours 11 = d, 13 = c, ring 1 11 13 4 3 2 shows adcbcb: Q1 (as bcbadc, read 4 5 6 1 2 3)

A word is settled if some colour of h is in the rows of both sides, at least once with "with". Its count has "cells" (a
colour of h in a row) in place of the colourings, and word by word the words that the tables settle.
"""
from __future__ import annotations

import re
import sys
import time
from dataclasses import dataclass, field
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from .added_edges import Disc, allowed_words, blocks_of, change_edges, is_ring_colouring, pairings, readings, standard, swap
from .check_added_edges import check_drawable, check_paths, check_words, lines_of, name_of, read_lists, same_list
from .merge_walk import Rejected, need
from .rsst_format import Config, parse

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "case_steps"

# the 31 configurations of ring size 10 without 36, for which there is no proof here
FIRST = (9, 10, 11, 13, 14, 19, 28, 29, 30, 31, 32, 33, 34, 35, 37, 45, 46, 48, 77, 111, 112, 113, 117, 325, 326, 327, 328,
         329, 344, 567)
SECOND = (30, 31, 45, 46, 325, 326)
SPLIT = "ab | cd"
SECTIONS = ("neighbours", "paths", "condition (b)", "two sides", "words", "left over", "steps", "symmetry",
            "by symmetry", "count")
READ = r"([abcd]+)(?: \(as ([abcd]+)(?:, read (\d+(?: \d+)*))?\))?"
PART = (r"(\w+(?: \w+)*), colours (\w+ = [abcd](?:, \w+ = [abcd])*), ring (\w+(?: \w+)*) shows ([abcd]+): (Q\d+)"
        r"((?: \(as [abcd]+(?:, read [\d ]+)?\))?)")
CASE = r"(always|otherwise|if (\d+) (~|!~|=|!=) (\d+|[abcd])): swap D\((\d+)\)(?: u D\((\d+)\))?"


# --------------------------------------------------------------------------
# reading
# --------------------------------------------------------------------------

@dataclass
class Case:
    text: str
    test: tuple | None                              # (position, sign, position or letter)
    places: tuple                                   # the positions whose blocks are swapped
    lines: list                                     # (E colours | part n | step n | Qn, the words)


@dataclass
class Item:
    name: str                                       # 'part 1', 'step 1' or 'Q1'
    words: list                                     # as printed
    part: str | None = None
    cases: list = field(default_factory=list)


@dataclass
class Proof:
    index: int
    ring: int
    merge: tuple
    edges: tuple
    sections: dict
    items: list


def split_words(text: str) -> list[str]:
    """'w, w (as v, read 1 2), w' at the commas before a word."""
    return re.split(r", (?=[abcd]+(?: |,|$))(?!read)", text)


def read_items(lines, library: bool) -> list[Item]:
    out: list[Item] = []
    kind = r"(Q\d+)" if library else r"((?:part|step) \d+)"
    for ln in lines:
        if ln.startswith("        "):
            need(out and out[-1].cases, "format", ln)
            need(m := re.fullmatch(r" {8}(E [abcd]+|(?:part|step) \d+|Q\d+): (.+)", ln), "format", ln)
            out[-1].cases[-1].lines.append((m[1], split_words(m[2])))
        elif ln.startswith("     "):
            need(out, "format", ln)
            if out[-1].part is not None:
                need(not library and not out[-1].words, "format", ln)
                out[-1].words = ln.strip().split(", ")
                continue
            need(m := re.fullmatch(CASE, ln[5:]), "format", ln)
            test = (int(m[2]), m[3], int(m[4]) if m[4].isdigit() else m[4]) if m[2] else None
            need(test is None or ("~" in test[1]) == isinstance(test[2], int), "format", ln)
            out[-1].cases.append(Case(ln.strip(), test, tuple(int(x) for x in m.groups()[4:] if x), []))
        elif library and (m := re.fullmatch(rf"{kind}\. ([abcd]+)  part (.+)", ln)):
            out.append(Item(m[1], [m[2]], m[3]))
        else:
            need(m := re.fullmatch(rf"{kind}\. (.+)", ln), "format", ln)
            by_part = m[1].startswith("part")
            out.append(Item(m[1], [] if by_part else m[2].split(", "), m[2] if by_part else None))
    for e in out:
        need(e.words and (e.part is None) == bool(e.cases) and all(c.lines for c in e.cases), "format", e.name)
    return out


def read_proof(text: str) -> Proof:
    lines = lines_of(text)
    need(len(lines) > 5, "format", "too short")
    head = [re.fullmatch(p, x) for p, x in zip(
        (r"configuration (\d+)", r"ring (\d+)", r"merge (\{\d+(?:, \d+)+\}(?: \{\d+(?:, \d+)+\})*)",
         r"added edges (none|\d+-\d+(?:, \d+-\d+)*)"), lines)]
    need(all(head), "format", "head of the file")
    merge = tuple(tuple(int(x) for x in b.split(", ")) for b in re.findall(r"\{(.*?)\}", head[2][1]))
    edges = tuple(tuple(int(x) for x in e.split("-")) for e in re.findall(r"\d+-\d+", head[3][1]))
    sections: dict[str, list[str]] = {}
    for ln in lines[4:]:
        if ln in SECTIONS:
            need(ln not in sections, "format", f"section {ln} twice")
            sections[ln] = now = []
        else:
            need(sections, "format", ln)
            now.append(ln)
    need(list(sections) == [s for s in SECTIONS if s in sections], "format", f"sections {list(sections)}")
    optional = {"condition (b)", "symmetry", "by symmetry", "words", "two sides", "steps"}
    need(set(SECTIONS) - set(sections) <= optional and ("words" in sections) != ("two sides" in sections), "format",
         f"sections {list(sections)}")
    return Proof(int(head[0][1]), int(head[1][1]), merge, edges, sections, read_items(sections.get("steps", []), False))


def file_name(index: int, second: bool) -> str:
    return f"{'two-sides' if second else 'configuration'}-{index:03}.txt"


def read_folder(folder: Path = FOLDER) -> dict[tuple[int, bool], Proof]:
    wanted = {file_name(i, s): (i, s) for s, some in ((False, FIRST), (True, SECOND)) for i in some}
    need({f.name for f in folder.glob("*.txt")} == set(wanted) | {"parts.txt"}, "format", "the files in the folder")
    out = {}
    for f, key in wanted.items():
        p = read_proof((folder / f).read_text(encoding="utf-8"))
        need(p.index == key[0] and ("two sides" in p.sections) == key[1], "format", f"file name {f}")
        out[key] = p
    return out


# --------------------------------------------------------------------------
# parts and case steps
# --------------------------------------------------------------------------

@dataclass
class Lemma:
    name: str
    shape: int
    disc: Disc
    word: str                                       # in standard form
    lines: int
    results: int
    uses: frozenset                                 # the lemmas used, directly or by others, and itself


def read_as(disc: Disc, text: str, what: str) -> tuple[str, str]:
    """'w', 'w (as v)' or 'w (as v, read ...)': w, and the standard form of the word that it is read as."""
    need(m := re.fullmatch(READ, text), "format", f"{what}: {text!r}")
    word, name, read = m.groups()
    need(is_ring_colouring(word, disc.q), "word", f"{what}: {word}")
    if read:
        turn = tuple(int(x) for x in read.split())
        need(turn in disc.turns(), "reading", f"{what}: {read} is no symmetry")
        need("".join(word[i - 1] for i in turn) == name, "reading", f"{what}: {text}")
        return word, standard(name)
    need(name == (None if standard(word) == word else standard(word)), "reading", f"{what}: {text}")
    return word, standard(word)


@dataclass
class Part:
    """Rule P, read: the vertices of L, the colours of the others, the ring of L, the word there, the lemma."""
    part: set
    colours: dict
    ring: tuple
    shows: str
    lemma: str


def read_part(text: str, lists: dict, lemmas: dict[str, Lemma], what: str) -> Part:
    """Everything about a part that does not depend on the word on the ring of K."""
    need(m := re.fullmatch(PART, text), "format", f"{what}: {text}")
    names = [name_of(x) for x in m[1].split()]
    pairs = [x.split(" = ") for x in m[2].split(", ")]
    colours, ring = {name_of(x): y for x, y in pairs}, tuple(name_of(x) for x in m[3].split())
    part = set(names)
    need(len(part) == len(names) and len(colours) == len(pairs) and part | set(colours) <= set(lists)
         and not part & set(colours), "part", f"{what}: the vertices")
    need(m[5] in lemmas, "earlier", f"{what}: {m[5]}")
    lemma = lemmas[m[5]]
    need(ring in readings(lemma.disc, lists, part), "part", f"{what}: not the shape of {m[5]}")
    need(read_as(lemma.disc, m[4] + m[6], what)[1] == lemma.word, "reading", f"{what}: not the word of {m[5]}")
    return Part(part, colours, ring, m[4], m[5])


def fits_part(lists: dict, p: Part, word: dict) -> bool:
    """Are the colours of p proper among themselves and with the positions in `word`, and is the word on the ring of the
    part the one that is said?"""
    colour = {**word, **p.colours}
    return all(p.colours[x] != colour.get(y) for x in p.colours for y in lists[x]) \
        and all(y in colour for y in p.ring) and "".join(colour[y] for y in p.ring) == p.shows


@lru_cache(maxsize=None)
def patterns(word: str) -> tuple:
    """For every pattern of the split ab | cd: position -> its block."""
    out = []
    for pattern in pairings(len(change_edges(word, SPLIT))):
        blocks = blocks_of(word, SPLIT, pattern)
        out.append({x: b for b in blocks for x in b})
    return tuple(out)


def applies(test, word: str, block: dict) -> bool:
    if test is None:
        return True
    p, sign, q = test
    return ((q in block[p]) if "~" in sign else word[p - 1] == q) != sign.startswith("!")


def check_step(disc: Disc, e: Item, known: dict[str, set], what: str) -> tuple[int, int, set[str]]:
    """Every word with every pattern goes to the first case that applies; the results are those that are printed, and each
    is settled as said. known: name -> words in standard form, of what stands before. Returns the number of lines, that of
    results, and the names used."""
    need(all(is_ring_colouring(w, disc.q) for w in e.words) and len(set(map(standard, e.words))) == len(e.words),
         "word", what)
    for i, c in enumerate(e.cases):
        last, only = i == len(e.cases) - 1, len(e.cases) == 1
        need(c.text.startswith("always" if only else "otherwise" if last else "if "), "case", f"{what}: {c.text}")
        numbers = c.places + ((c.test[0],) + ((c.test[2],) if isinstance(c.test[2], int) else ()) if c.test else ())
        need(all(1 <= x <= disc.q for x in numbers), "case", f"{what}: {c.text}")
        need(c.test is None or c.test[0] != c.test[2], "case", f"{what}: {c.text}")
    found = [set() for _ in e.cases]
    for w in e.words:
        for block in patterns(w):
            i = next(i for i, c in enumerate(e.cases) if applies(c.test, w, block))
            places = frozenset().union(*(block[p] for p in e.cases[i].places))
            found[i].add((w, swap(w, SPLIT, places)))
    lines, used = 0, set()
    for c, got in zip(e.cases, found):
        seen: list[str] = []
        need(len({name for name, _ in c.lines}) == len(c.lines), "format", f"{what}: a line twice")
        for name, words in c.lines:
            line = f"{what}, {c.text}: {name}"
            if name.startswith("E "):
                need(len(name) - 2 == len(disc.vertices), "colouring", line)
                inside = dict(zip(disc.vertices, name[2:]))
                for w in words:
                    need(re.fullmatch("[abcd]+", w), "format", f"{line}: {w!r}")
                    need(disc.fits(w, inside), "colouring", f"{line}: {w}")
                seen += words
            else:
                need(name in known, "earlier", line)
                used.add(name)
                for text in words:
                    w, v = read_as(disc, text, line)
                    need(v in known[name], "earlier", f"{line}: {v} is not settled there")
                    seen.append(w)
            lines += 1
        need(len(set(seen)) == len(seen) and set(seen) == {v for _, v in got}, "results",
             f"{what}, {c.text}: {sorted(set(seen) ^ {v for _, v in got})}")
    return lines, len({(w, standard(v)) for got in found for w, v in got}), used


def read_library(text: str) -> dict[str, Lemma]:
    """Reads and checks parts.txt."""
    lemmas: dict[str, Lemma] = {}
    lines = lines_of(text)
    heads = [i for i, ln in enumerate(lines) if ln.startswith("shape ")] + [len(lines)]
    need(heads[0] == 0, "format", "parts.txt")
    for n, (i, j) in enumerate(zip(heads, heads[1:]), 1):
        need(m := re.fullmatch(r"shape (\d+), ring (\d+), (.*)", lines[i]), "format", lines[i])
        need(int(m[1]) == n, "format", lines[i])
        disc = Disc(int(m[2]), read_lists(m[3].split("; ")))
        need(disc.vertices == list("ABCDEFGH"[:len(disc.vertices)]), "format", lines[i])
        disc.check()
        own: dict[str, set] = {}
        for e in read_items(lines[i + 1:j], True):
            need(e.name == f"Q{len(lemmas) + 1}" and len(e.words) == 1, "format", f"{e.name}: number or words")
            w, what = e.words[0], f"{e.name} {e.words[0]}"
            need(is_ring_colouring(w, disc.q) and {standard(w)} not in own.values(), "word", what)
            if e.part:
                p = read_part(e.part, disc.lists, lemmas, what)
                need(p.part | set(p.colours) == set(disc.lists) and p.colours, "part", what)
                need(fits_part(disc.lists, p, dict(enumerate(w, 1))), "colours", what)
                number, results, used = 1, 1, {p.lemma}
            else:
                number, results, used = check_step(disc, e, own, what)
            need(not disc.extends(w), "word", f"{what} extends")
            uses = frozenset({e.name}.union(*(lemmas[x].uses for x in used)))
            lemmas[e.name] = Lemma(e.name, n, disc, standard(w), number, results, uses)
            own[e.name] = {standard(w)}
    return lemmas


# --------------------------------------------------------------------------
# two sides
# --------------------------------------------------------------------------

def check_two_sides(disc: Disc, lines, lemmas) -> tuple[list, int, set, int]:
    """The tables by themselves. Returns the sides (arc, rows), the number of cells, the lemmas and h."""
    need(m := re.fullmatch(r"h (\d+)", lines[0]), "format", lines[0])
    h, sides, cells, used, row = int(m[1]), [], 0, set(), None
    need(h in disc.lists, "sides", "h")
    touches = {y for y in disc.lists[h] if y <= disc.q}
    for ln in lines[1:]:
        if m := re.fullmatch(r"side (\d+(?: \d+)*), arc (\d+(?: \d+)*)", ln):
            side, arc = ([int(x) for x in t.split()] for t in m.groups())
            need(side == sorted(set(side)) and set(side) <= set(disc.lists) - {h}, "sides", ln)
            need(all((b - a) % disc.q == 1 for a, b in zip(arc, arc[1:])) and
                 set(arc) == touches | {y for v in side for y in disc.lists[v] if y <= disc.q}, "sides", ln)
            sides.append((side, arc, {}))
            row = None
        elif m := re.fullmatch(r"row ([abcd]+)", ln):
            need(sides and len(m[1]) == len(sides[-1][1]) and standard(m[1]) == m[1], "row", ln)
            row = m[1]
            need(row not in sides[-1][2], "row", f"{ln} twice")
            sides[-1][2][row] = {}
        else:
            need(m := re.fullmatch(r"   h = ([abcd]) (with|by part) (.+)", ln), "format", ln)
            need(row, "format", ln)
            side, arc, rows = sides[-1]
            word = dict(zip(arc, row))
            need(m[1] not in rows[row] and all(word[y] != m[1] for y in touches), "cell", ln)
            if m[2] == "with":
                need(re.fullmatch("[abcd]+", m[3]) and len(m[3]) == len(side), "cell", ln)
                colour = {**word, h: m[1], **dict(zip(side, m[3]))}
                need(all(colour[v] != colour[y] for v in side for y in disc.lists[v]), "cell", ln)
            else:
                p = read_part(m[3], disc.lists, lemmas, ln)
                need(p.part <= set(side) and p.part | set(p.colours) == set(side) | {h} and p.colours.get(h) == m[1],
                     "cell", ln)
                need(fits_part(disc.lists, p, word), "cell", ln)
                used |= lemmas[p.lemma].uses
            rows[row][m[1]] = m[2] == "with"
            cells += 1
    need(len(sides) == 2 and all(all(rows.values()) for _, _, rows in sides), "sides", "two sides with rows")
    one, two = (set(s[0]) for s in sides)
    need(not one & two and one | two | {h} == set(disc.lists), "sides", "the vertices")
    need(not any(y in two for v in one for y in disc.lists[v]), "sides", "an edge between the sides")
    return [(arc, rows) for _, arc, rows in sides], cells, used, h


def settled_by_tables(sides, word: str) -> bool:
    """Is there a colour of h that both rows of the word have, at least one of them with colours of the side? The colours
    of a row are renamed to fit; a colour of h that is not in the row stands for every colour that is not on the arc."""
    have = []
    for arc, rows in sides:
        here = "".join(word[y - 1] for y in arc)
        name = dict(zip(standard(here), here))
        row, cells = rows[standard(here)], {}
        for x, good in row.items():
            for y in [name[x]] if x in name else set("abcd") - set(here):
                cells[y] = cells.get(y, False) or good
        have.append(cells)
    return any(x in have[1] and (good or have[1][x]) for x, good in have[0].items())


# --------------------------------------------------------------------------
# one configuration
# --------------------------------------------------------------------------

def check_symmetries(disc: Disc, p: Proof, words) -> list[tuple]:
    """A symmetry of K that carries blocks to blocks, and an added edge to an edge between the same two blocks as some
    added edge. So it carries allowed words to allowed words; this is tested as well."""
    block = lambda x: next((frozenset(b) for b in p.merge if x in b), frozenset({x}))
    ends = {frozenset((block(x), block(y))) for x, y in p.edges}
    out = []
    for ln in p.sections.get("symmetry", []):
        need(re.fullmatch(r"\d+(?: \d+)*", ln), "format", ln)
        t = tuple(int(x) for x in ln.split())
        need(t in disc.turns() and t != tuple(range(1, disc.q + 1)) and t not in out, "symmetry", ln)
        image = lambda b: frozenset(t[x - 1] for x in b)
        need({image(b) for b in p.merge} == set(map(frozenset, p.merge)), "symmetry", f"{ln}: the merge")
        need({frozenset((image(block(x)), image(block(y)))) for x, y in p.edges} == ends, "symmetry", f"{ln}: the edges")
        need({standard("".join(w[i - 1] for i in t)) for w in words} == set(words), "symmetry", f"{ln}: the words")
        out.append(t)
    return out


def not_asked_for(p: Proof) -> list[str]:
    """The rows of pairs that neither the merge nor an added edge asks for."""
    block = lambda x: next((b for b in p.merge if x in b), (x,))
    asked = {frozenset(q) for b in p.merge for q in combinations(b, 2)}
    asked |= {frozenset((x, y)) for b, d in combinations(p.merge, 2) for x in b for y in d}
    asked |= {frozenset((x, y)) for e in p.edges for x in block(e[0]) for y in block(e[1])}
    pair = lambda row: frozenset(int(x) for x in re.match(r"\| (\d+), (\d+)", row).groups())
    return [row for row in p.sections["paths"] if pair(row) not in asked]


def count_lines(n: dict) -> list[str]:
    """The section "count". List and Word by word are the two columns of L012, the reference counts."""
    second = n["cells"] is not None
    of = lambda some: ", ".join(f"{k} {name}" for k, name in some) + f": {sum(k for k, _ in some)}"
    top = (n["cells"], "cells") if second else (n["colourings"], "colourings")
    return [
        "List: " + of([(n["pairs"], "pairs"), top, (1, "(no word is missing)"), (n["parts"], "parts"),
                       (n["results"], "results"), (n["mirrored"], "words by symmetry"), (n["lemma results"], "of lemmas")]),
        "Word by word: " + of([(n["pairs"], "pairs"),
                               (n["extending"], "words that the tables settle" if second else "words that extend"),
                               (1, "(no word is missing)"), (n["part words"], "words of parts"), (n["results"], "results"),
                               (n["mirrored"], "words by symmetry"), (n["lemma results"], "of lemmas")]),
        "kinder count: " + of([(n["pairs"], "pairs"), top, (1, "(no word is missing)"), (n["lines"], "lines"),
                               (n["mirrored"], "words by symmetry"), (n["lemma lines"], "lines of lemmas")]),
        "lemmas " + (" ".join(sorted(n["lemmas"], key=lambda x: int(x[1:]))) or "none")]


def check_proof(c: Config, p: Proof, lemmas: dict[str, Lemma], counting: bool = True) -> dict:
    """Everything in a file. Returns the numbers. With counting = False the section "count" is not compared."""
    r, s = c.r, p.sections
    need(p.ring == r == 10, "ring", str(p.index))
    lists = read_lists(s["neighbours"])
    need(list(lists) == list(range(r + 1, c.n + 1)) and all(same_list(lists[v], list(c.adj[v])) for v in lists),
         "neighbours", f"{p.index}: not the lists of the data file")
    need(all({y for y in c.adj[x] if y <= r} == {x % r + 1, (x - 2) % r + 1} for x in range(1, r + 1)), "ring")
    disc = Disc(r, lists)
    disc.check()
    check_drawable(r, p.merge, p.edges)
    ends_b = s.get("condition (b)", [])
    tests_b = check_paths(c, p.merge, p.edges, s["paths"], ends_b)
    need(("condition (b)" in s) == (tests_b > 0), "condition (b)", "the section")
    for row in not_asked_for(p):                    # such a pair serves the count of another path, or condition (b)
        try:
            check_paths(c, p.merge, p.edges, [x for x in s["paths"] if x != row], ends_b)
        except Rejected:
            continue
        raise Rejected("pairs", f"{p.index}: not needed: {row}")

    apart = {tuple(int(x) for x in re.match(r"\| (\d+), (\d+)", row).groups()): row for row in not_asked_for(p)}
    for ln in ends_b:                               # those that condition (b) needs are asked for
        x, block = int(ln.split(": ")[1]), [int(z) for z in re.search(r"\{(.*)\}", ln)[1].split(", ")]
        for z in block:
            apart.pop((min(x, z), max(x, z)), None)
    extra = [f"{x}, {y}" for x, y in apart]

    words = sorted(allowed_words(r, p.merge, p.edges))
    left = [w for ln in s["left over"] for w in ln.split()]
    used: set[str] = set()
    if "two sides" in s:
        sides, cells, used, _ = check_two_sides(disc, s["two sides"], lemmas)
        for arc, rows in sides:
            need(set(rows) == {standard("".join(w[y - 1] for y in arc)) for w in words}, "row", f"{p.index}: arc {arc}")
        stay = [w for w in words if not settled_by_tables(sides, w)]
        need(len(set(left)) == len(left) and sorted(left) == stay, "words", f"{p.index}: left over are {stay}")
        need(not any(disc.extends(w) for w in left), "words", "a word left over extends")
        extending, colourings = len(words) - len(left), None
    else:
        extending, colourings = check_words(disc, words, s["words"], left)
        cells = None

    known: dict[str, set] = {}
    done: set[str] = set()
    references: set[str] = set()
    lines = results = parts = part_words = 0
    for e in p.items:
        what = f"{p.index}, {e.name}"
        kind = e.name.split()[0]
        need(e.name == f"{kind} {sum(x.startswith(kind) for x in known) + 1}", "format", f"number of {what}")
        if e.part:
            q = read_part(e.part, lists, lemmas, what)
            need(q.colours and q.part | set(q.colours) == set(lists), "part", f"{what}: the vertices")
            mine = set()
            for text in e.words:
                need(m := re.fullmatch(r"([abcd]+)(?: as ([abcd]+))?", text), "format", f"{what}: {text}")
                w = m[2] or m[1]
                need(is_ring_colouring(w, r) and standard(w) == m[1] and (m[2] is None) == (w == m[1] == text), "word",
                     f"{what}: {text}")
                need(fits_part(lists, q, dict(enumerate(w, 1))), "colours", f"{what}: {text}")
                mine.add(m[1])
            need(len(mine) == len(e.words), "word", f"{what}: a word twice")
            lines, parts, part_words = lines + 1, parts + 1, part_words + len(mine)
            used |= lemmas[q.lemma].uses
        else:
            a, b, names = check_step(disc, e, known, what)
            lines, results, references = lines + a, results + b, references | names
            mine = set(map(standard, e.words))
        need(not mine & done, "word", f"{what}: settled before: {sorted(mine & done)}")
        need(not any(disc.extends(w) for w in mine), "word", f"{what}: a word extends")
        known[e.name] = mine
        done |= mine

    settled = set(left) & done
    mirrored = 0
    turns = check_symmetries(disc, p, words)
    images = lambda w: {standard("".join(w[i - 1] for i in t)) for t in turns}
    by_turn = {w for w in left if w not in settled and images(w) & done}
    need(all(any(standard("".join(w[i - 1] for i in t)) in done for w in by_turn) for t in turns), "symmetry", "without use")
    mirrored += len(by_turn)
    settled |= by_turn
    single = set()
    for ln in s.get("by symmetry", []):
        need(m := re.fullmatch(r"([abcd]+): ((?:part|step) \d+)( \(as [abcd]+, read [\d ]+\))", ln), "format", ln)
        need(m[1] in left and m[1] not in settled, "words", ln)
        need(m[2] in known, "earlier", ln)
        need(read_as(disc, m[1] + m[3], ln)[1] in known[m[2]], "earlier", ln)
        settled.add(m[1])
        single.add(m[2])
        mirrored += 1
    need(settled == set(left), "words", f"{p.index}: not settled: {sorted(set(left) - settled)}")
    direct = set(left) | {v for w in by_turn for v in images(w)}
    need(all(n in references | single or known[n] & direct for n in known), "superfluous", str(p.index))

    n = {"words": len(words), "left": len(left), "pairs": len(s["paths"]), "cells": cells, "colourings": colourings,
         "extending": extending, "parts": parts, "part words": part_words, "lines": lines, "results": results,
         "mirrored": mirrored, "lemmas": used, "lemma lines": sum(lemmas[x].lines for x in used),
         "lemma results": sum(lemmas[x].results for x in used), "settled": done | set(left), "allowed": words,
         "extra": extra, "size": c.n - r}
    said = count_lines(n)
    need(not counting or s["count"] == said, "count", f"{p.index}: computed {said}")
    n["list"], n["word by word"], n["kinder"] = (int(x.rsplit(": ", 1)[1]) for x in said[:3])
    return n


def check_files(cfgs, lemmas, proofs) -> dict[tuple[int, bool], dict]:
    found = {key: check_proof(cfgs[key[0] - 1], p, lemmas) for key, p in proofs.items()}
    need(set().union(*(n["lemmas"] for n in found.values())) == set(lemmas), "lemmas", "a lemma is not used")
    return found


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main(args: list[str]) -> int:
    from . import case_steps_draft as draft
    if len(args) > 1 or args and args[0] not in ("files", "claims", "draft", "print"):
        print(__doc__)
        return 2
    part, t = args[0] if args else "", time.time()
    try:
        cfgs = parse()
        need(sorted(FIRST + (36,)) == [i for i, c in enumerate(cfgs, 1) if c.r == 10], "ring", "the list of ring size 10")
        lemmas = read_library((FOLDER / "parts.txt").read_text(encoding="utf-8"))
        print(f"library: {max(x.shape for x in lemmas.values())} shapes, {len(lemmas)} lemmas, "
              f"{sum(x.lines for x in lemmas.values())} lines, {sum(x.results for x in lemmas.values())} results")
        proofs = read_folder()
        found = check_files(cfgs, lemmas, proofs)
        for (i, second), n in found.items():
            print(f"{i}{' by two sides' if second else ''}: {n['words']} words, {n['left']} left over; List {n['list']}, "
                  f"Word by word {n['word by word']}; kinder count {n['kinder']}")
        print(f"{len(found)} files; {time.time() - t:.0f} s", flush=True)
        if part == "files":
            print("ok")
            return 0
        from . import case_steps_claims as claims
        sizes = claims.check_largest_sets(cfgs, lemmas, found)
        print(f"no word settled and no word of a lemma is in the largest consistent set; {time.time() - t:.0f} s", flush=True)
        if part in ("", "claims", "print"):
            print(claims.check_sides(cfgs, lemmas, proofs))
            of_36 = claims.reach(cfgs[35], claims.largest_set(cfgs[35]))
            print(f"36: {of_36}; {time.time() - t:.0f} s", flush=True)
        if part == "print":
            for name, lines in draft.everything(lemmas, proofs, found, sizes, of_36).items():
                print("\n".join([f"--- {name}", *lines]))
        elif part in ("", "draft"):
            draft.check_draft(lemmas, proofs, found, sizes, of_36 if part == "" else None)
            print("draft: tables, printed proofs and the numbers named: as in the files or as computed")
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
