"""For src/check_second_search.py: the files of results/case_steps_second/. The draft is L023, section 11.

The files have the form of results/added_edges/. In the section "list" stand together what L018 keeps in "steps" (src/ring11_places.py)
and what L023 has in "list" (src/ring12_lists.py):

    place 2: 12 13 15 16 18 19, ring 1 2 3 4 5 14 7 8 9 10 17      a part of K and the names of its ring, in order
    Q3 in place 2. abacababdab  R in place 3 gives E bcdcabd abcabadacac and E dcbcabd abcadadacac
                                                                   Rule R; "entry n" names an earlier line on the ring of K
    Q4 in place 2. abacbabadab  split ab | cd, k = 2, window       a window, fan or tail family on the ring of the place
         4                        abadbabadab  E dccadc
         5 6 7 8                  abacababdab  Q3                  a line before this one on the same place
    Q1 in place 1. abcbcbdadc  part 14 15 16, colours ...: P4       Rule P in the place
    Q2 in place 1. ababcbdadc  split ac | bd, cases                a case step on the ring of the place, any split
         if 2 ~ 4: swap D(3)
            Q1: abcbcbdadc
    part 12 13 14, colours ..., ring ... shows ababcbdadc: Q2      Rule P for K with a line on a place

A line on a place counts like a line on the ring of K: one for each swap, one for each result of a case step, one for each word above with
Rule R, one for a part. No symmetry is used in a place. A row of paths that is not needed, and a part whose words are all settled by parts
before it, are refused. Failures raise Rejected.
"""
from __future__ import annotations

import re
from itertools import permutations

from . import check_added_edges as A
from . import ring11_places as places
from . import ring11_sides as sides
from . import ring12_lists as lists
from .added_edges import Disc, is_ring_colouring, standard
from .merge_walk import Rejected, need
from .rsst_format import Config

PLACE = re.compile(r"place (\d+): ([\d ]+), ring ([\d ]+)")
ON_PLACE = re.compile(r"(Q\d+) in place (\d+)\. ([abcd]+)  (.*)")
ENTRY = re.compile(r" ?(\d+)\. ([abcd]+)(?:  as ([abcd]+)|  (split .*?))?( \(helper\))?")


def blocks(lines, prefix: str = "") -> tuple[list, int]:
    """A line with the indented lines under it. The second value has no use here; src/check_added_edges.py expects a pair."""
    out: list = []
    for ln in lines:
        if ln.startswith("     "):
            need(out, "format", ln)
            out[-1][1].append(ln)
        else:
            out.append((ln, []))
    return out, 0


def kempe_step(disc: Disc, lines: list, earlier: dict, what: str):
    """A window, fan, tail family or case step, read as an entry of a list on this disc. Returns the entry; its k is what it counts."""
    some, groups = lists.read_entries(lines, "")
    need(len(some) == 1 and some[0].split and not groups, "format", what)
    A.check_word(disc, some[0].word, earlier.values(), what)
    lists.check_step(disc, some[0], earlier, what)
    return some[0]


def check_paths(c: Config, merge, edges, rows, ends_b) -> int:
    """The paths, and that every row is needed: if one row is left out, the others are not enough."""
    tests = sides.check_paths(c, merge, edges, rows, ends_b)
    for i, row in enumerate(rows):
        try:
            sides.check_paths(c, merge, edges, rows[:i] + rows[i + 1:], ends_b)
        except Rejected:
            continue
        need(False, "superfluous", f"{c.index}: a row of paths: {row}")
    return tests


def check_parts_needed(groups: list, what: str) -> None:
    """groups: for each part in the list its rule, its line and its words. The parts before it must not settle all its words."""
    for i, (_, head, words) in enumerate(groups):
        as_named = lambda w: (dict(enumerate(w.translate(str.maketrans("abcd", "".join(p))), 1)) for p in permutations("abcd"))
        need(not all(any(rule(v) for rule, _, _ in groups[:i] for v in as_named(w)) for w in words), "superfluous", f"{what}: a part: {head}")


class Second(places.Run):
    """What the lines of one file have settled so far. known: "step n" -> the word of entry n, the name that src/ring11_places.py has."""

    def __init__(self, top: Disc, lemmas: dict):
        super().__init__(top, {n: {"disc": x.disc, "word": x.word, "uses": set(x.uses), "lines": x.lines} for n, x in lemmas.items()})
        self.entries: dict[str, str] = {}
        self.forms: list[str] = []                  # what the lines on places are, and the case steps, for the tables

    def on_place(self, head: str, body: list, m: re.Match, what: str) -> int:
        name, where, w, how = m.groups()
        need(name == f"Q{len(self.lines) + 1}", "format", f"number of {what}")
        need(where in self.places, "place", what)
        place = self.places[where]
        need(standard(w) == w, "word", what)
        if how.startswith("split "):
            # an entry of a list on the disc of the place, whose earlier entries are the lines on this place
            need("entry" not in "".join(body), "earlier", what)
            mine = {x[1:]: v for x, (p, v) in self.lines.items() if p is place}
            under = [re.sub(r"\bQ(\d+)\b", r"entry \1", ln) for ln in body]
            e = kempe_step(place.disc, [f"{name[1:]}. {w}  {how}", *under], mine, what)
            self.used |= {f"Q{x}" for x in re.findall(r"entry (\d+)", "\n".join(under))}
            place.known[name], self.lines[name] = {w}, (place, w)
            self.forms.append(f"{e.kind} on a place")
            return e.k
        need(not re.search(r"\bstep \d", how), "format", what)
        head = head.replace("entry ", "step ")
        need(z := re.fullmatch(r"(Q\d+) in place (\d+)\. ([abcd]+)  (part|R) (.*)", head), "format", what)
        n = places.line_in_place(self, head, body, z)
        self.forms.append("part of a place" if z[4] == "part" else "Rule R into a place" if " R in place " in head else "Rule R")
        return n


def check_list(disc: Disc, some: list, left: set, lemmas: dict, what: str) -> dict:
    """The section "list". Every line refers to lines before it only."""
    run = Second(disc, lemmas)
    n = {"steps": 0, "on places": 0, "parts": 0, "by parts": 0}
    rule, waiting = None, False                     # waiting: a part without a word yet
    groups: list = []                               # the parts and the words of each
    for head, body in some:
        t = f"{what}: {head}"
        need(not waiting or ENTRY.fullmatch(head), "format", f"{what}: a part without words")
        if m := PLACE.fullmatch(head):
            need(int(m[1]) == len(run.places) + 1 and not body, "format", t)
            part, ring = (tuple(int(x) for x in y.split()) for y in m.groups()[1:])
            need(list(part) == sorted(part), "place", t)
            run.places[m[1]], rule = places.Place(disc, part, ring), None
        elif m := ON_PLACE.fullmatch(head):
            n["on places"] += run.on_place(head, body, m, t)
            rule = None
        elif head.startswith("part "):
            need(not body, "format", t)
            rule, by = places.read_part(disc, head[5:], run.lemmas, t, disc.lists, run.lines)
            need(" turned by " not in head, "format", t)
            if by[0] == "P":
                run.library |= run.lemmas[by]["uses"]
            else:
                run.used.add(by)
            n["parts"], waiting = n["parts"] + 1, True
            groups.append((rule, head, []))
        else:
            need(m := ENTRY.fullmatch(head), "format", t)
            number, w, fitted, split, helper = m.groups()
            need(int(number) == len(run.entries) + 1, "format", f"number of {t}")
            need(bool(helper) == (w not in left), "helper", t)
            if split:
                need(not waiting, "format", f"{what}: a part without words")
                e = kempe_step(disc, [head, *body], run.entries, t)
                run.used |= set(re.findall(r"\bentry \d+", "\n".join(body)))
                n["steps"], rule = n["steps"] + e.k, None
                run.forms += ["cases"] * (e.kind == "cases")
            else:
                A.check_word(disc, w, run.entries.values(), t)
                v = fitted or w
                need(rule and not body, "format", t)
                need(is_ring_colouring(v, disc.q) and standard(v) == w and fitted != w, "word", t)
                need(rule(dict(enumerate(v, 1))), "colours", t)
                n["by parts"] += 1
                groups[-1][2].append(w)
            waiting = False
            run.entries[number] = w
            run.known[f"step {number}"] = {w}
    need(not waiting, "format", f"{what}: a part without words")
    run.used |= {x.replace("step ", "entry ") for x in run.used if isinstance(x, str)}
    done = left & set(run.entries.values())
    need(done == left, "words", f"{what}: not settled: {sorted(left - done)}")
    need(all(w in left or f"entry {i}" in run.used for i, w in run.entries.items()), "superfluous", f"{what}: a helper")
    check_parts_needed(groups, what)
    need(set(run.lines) <= run.used, "superfluous", f"{what}: a line on a place {sorted(set(run.lines) - run.used)}")
    need({m for p, _ in run.lines.values() for m, q in run.places.items() if p is q} | {
        m for head, _ in some for m in re.findall(r" R in place (\d+) ", head)} == set(run.places), "superfluous", f"{what}: a place")
    return {**n, "used": run.library, "settled": set(run.entries.values()), "forms": run.forms, "places": len(run.places), "lines": len(run.lines)}


def check_file(c: Config, text: str, lemmas: dict) -> dict:
    """One derivation. Returns its numbers; "stay": the allowed words that do not extend."""
    p = A.read_proof(text, blocks)
    need("by symmetry" not in p.sections, "format", f"{c.index}: by symmetry")
    front = A.check_front(c, p, check_paths)
    left = front["left"]
    x = check_list(front["disc"], p.entries, set(left), lemmas, str(c.index))
    pairs, colourings, extending = len(p.sections["paths"]), front["colourings"], front["extending"]
    lines = x["steps"] + x["on places"] + x["parts"]
    of_parts = sum(lemmas[y].lines for y in x["used"])
    total = pairs + colourings + 1 + lines + of_parts
    by_word = pairs + extending + 1 + x["steps"] + x["on places"] + x["by parts"] + of_parts
    names = ", ".join(sorted(x["used"], key=lambda y: int(y[1:])))
    said = [f"{pairs} pairs, {colourings} colouring{'s' * (colourings > 1)}, 1 (no word is missing), {lines} lines"
            + f", {of_parts} lines of {names}" * bool(names) + f": {total}", f"word by word: {by_word}"]
    need(p.sections["count"] == said, "count", f"{c.index}: computed {said}")
    return {"ring": c.r, "merge": p.merge, "edges": p.edges, "pairs": pairs, "words": len(front["words"]), "left": len(left), "stay": len(left),
            "total": total, "by_word": by_word, "used": x["used"], "settled": x["settled"] | set(front["words"]), "forms": x["forms"],
            "places": x["places"], "lines on places": x["lines"]}
