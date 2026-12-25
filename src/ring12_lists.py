"""For src/check_ring12.py: the files of results/case_steps_12/. The draft is L023.

The files have the form of results/added_edges/ (src/check_added_edges.py), or of results/case_steps_11/ if they have a table of
sides (src/ring11_sides.py). One thing is new: a case step can stand in the section "list" of a configuration, with any split:

    11. abacacadacad  split ad | bc, cases                       "(helper)" may follow, as in L012
         if 2 ~ 4: swap D(3)                                     the cases as in results/case_steps_11/steps/
            E bcdcacabdb: abdcacadacad                           colours of K: the results that extend by them
         otherwise: swap D(11)
            entry 3: dbdcacadacda (as abacbcbdbcbd), ...         results that are entry 3, up to the names of the colours

It counts as one line for each of its results. Lemma 11 (a) of L021b allows every split; src/ring11_places.py knows ab | cd only, so
the colours are renamed for it here. Failures raise Rejected.
"""
from __future__ import annotations

import re

from . import check_added_edges as A
from . import ring11_places as places
from . import ring11_sides as sides
from .added_edges import Disc, allowed_words, standard
from .merge_walk import need
from .rsst_format import Config

STEP = re.compile(r"( ?(\d+)\. [abcd]+  split (?:ab \| cd|ac \| bd|ad \| bc), )cases( \(helper\))?")
RESULT = re.compile(r"([abcd]+)(?: \(as ([abcd]+)(?:, read ([\d ]+))?\))?")


def read_entries(lines, prefix: str) -> tuple[list, int]:
    """As in L012, and case steps in the list of a configuration. The lemmas on parts (with a prefix) have none."""
    if prefix:
        return A.read_entries(lines, prefix)
    rest, cases, now = [], {}, None
    for ln in lines:
        if m := STEP.fullmatch(ln):
            need(m[2] not in cases, "format", ln)
            rest.append(f"{m[1]}k = 0, window{m[3] or ''}")
            now = cases[m[2]] = []
        elif now is not None and re.match(r" {8}\S", ln):
            need(now, "format", ln)
            now[-1][1].append(ln.strip())
        elif now is not None and re.match(r" {5}(?:always|otherwise|if )", ln):
            now.append((ln.strip(), []))
        else:
            now = None
            rest.append(ln)
    entries, groups = A.read_entries(rest, prefix)
    for e in entries:
        if e.name in cases:
            need(e.split and not e.swaps, "format", e.name)
            e.kind, e.cases = "cases", cases[e.name]
    return entries, groups


def check_step(disc: Disc, e, earlier: dict, what: str) -> None:
    """One Kempe step of a list: of L012, or with cases. For a case step e.k becomes the number of its results."""
    if e.kind != "cases":
        A.check_step(disc, e, earlier, what)
        return
    to = str.maketrans(e.split.replace(" | ", ""), "abcd")
    cases = []
    for head, body in e.cases:
        new = []
        for ln in body:
            if m := re.fullmatch(r"E ([abcd]+): ([abcd, ]+)", ln):
                new.append(f"E {m[1].translate(to)}: {m[2].translate(to)}")
                continue
            need(m := re.fullmatch(r"entry (\d+): (.*)", ln), "format", f"{what}: {ln}")
            need(m[1] in earlier, "earlier", f"{what}: {ln}")
            words = []
            for one in re.split(r", (?=[abcd]{4})", m[2]):
                need(z := RESULT.fullmatch(one), "format", f"{what}: {ln}")
                A.read_as(disc, z[1], z[2], A.places_of(z[3]), earlier[m[1]], f"{what}: {ln}")
                w = z[1].translate(to)
                if z[3]:
                    words.append(f"{w} (as {z[2].translate(to)}, read {z[3]})")
                else:
                    words.append(w if standard(w) == w else f"{w} (as {standard(w)})")
            new.append(f"step {m[1]}: {', '.join(words)}")
        cases.append((head, new))
    known = {f"step {k}": {w} for k, w in earlier.items()}
    e.k = places.check_step(disc, e.word.translate(to), cases, known, set(), what)


def check_file(c: Config, text: str, lemmas) -> dict:
    """One derivation. Returns its numbers; "stay": the allowed words that do not extend; "steps": the case steps in it."""
    seen = []

    def step(disc, e, earlier, what):
        check_step(disc, e, earlier, what)
        if e.kind == "cases":
            seen.append(e.split)

    if "\nsides\n" in text:
        n = sides.check_sides(c, text, lemmas, read_entries, step)
        need(not n["unused"], "superfluous", f"{c.index}: a cell")
    else:
        p = A.read_proof(text, read_entries)
        need(z := re.search(r": (\d+)$", p.sections["count"][0]), "format", f"{c.index}: count")
        n = A.check_proof(c, p, lemmas, int(z[1]) > A.LIMIT, sides.check_paths, step)
        n = {**n, "merge": p.merge, "edges": p.edges, "settled": n["settled"] | set(allowed_words(c.r, p.merge, p.edges))}
    disc = A.disc_of(c)
    n["stay"] = sum(not disc.extends(w) for w in allowed_words(c.r, n["merge"], n["edges"]))
    need(n["left"] <= n["stay"] and (n.get("cells") or n["left"] == n["stay"]), "words", f"{c.index}: left over")
    n["steps"] = seen
    return n
