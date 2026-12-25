"""Damage tests and second ways of computing, for src/check_added_edges.py and its helpers. The draft is L012.

Usage:  python -m src.test_added_edges        (about two minutes; exit code 0 only if all is right)

1. Every file in results/added_edges/ is damaged at every line, one place at a time; each damage must be refused, for a
   reason expected. A few damages can give another right line (another colouring that fits, say). For these the test
   shows separately that the new line is right, and they are counted as harmless.
2. The draft is damaged: its tables, lists, numbers and formulas; and the formulas of the arguments in words are changed
   in the text and in the program at once, so that it is the changed argument that is followed.
3. The helpers are compared with other ways of computing the same.
"""
from __future__ import annotations

import random
import re
import sys
from collections import Counter
from itertools import combinations, permutations, product

from . import added_edges_words, check_merge_walk, merge_walk
from .added_edges import (Disc, allowed_words, blocks_of, change_edges, every_pattern, kinds, named_families, pairings,
                          readings, standard, swap, walks_around)
from .added_edges_draft import PRINTED, check_draft, compare, folding_table, rounds
from .added_edges_words import ARGUMENTS, Argument, check_arguments, section_of
from .check_added_edges import (DRAFT, FOLDER, RULE, check_all, check_paths, check_proof, disc_of, read_folder,
                                read_lists, read_parts, read_proof)
from .merge_walk import Rejected, need
from .reducibility import canonical_colorings, extendable_ids
from .rsst_format import parse

SEEN: Counter = Counter()
HARMLESS: Counter = Counter()


def refused(run, reasons: set, what: str, right=None) -> None:
    """run() must raise Rejected with one of the reasons; if it does not, right() has to show that nothing is wrong."""
    try:
        run()
    except Rejected as err:
        need(err.reason in reasons, "test", f"{what}: refused because of {err}, expected {sorted(reasons)}")
        SEEN[err.reason] += 1
        return
    need(right is not None and right(), "test", f"{what}: not refused")
    HARMLESS[what.split(":")[0]] += 1


def other(x: str, rng, letters="abcd") -> str:
    return rng.choice([y for y in letters if y != x])


def changed(word: str, rng) -> str:
    j = rng.randrange(len(word))
    return word[:j] + other(word[j], rng) + word[j + 1:]


# --------------------------------------------------------------------------
# 1. files
# --------------------------------------------------------------------------

LIST = {"word", "k", "swap", "result", "family", "kind", "colouring", "earlier", "reading", "part", "colours", "helper",
        "words", "format", "count"}


def damages_of_entry(ln: str, disc: Disc, rng):
    """For a line of a list: the damaged line, the reasons expected, what is done, and when it would be right."""
    if m := re.fullmatch(r"( ?P?\d+\. )([abcd]+)(  split )(\w\w \| \w\w)(, k = )(\d)(, )(.*?)( \(helper\))?", ln):
        a, word, _, split, _, k, _, kind, helper = m.groups()
        make = lambda w=word, s=split, n=k, f=kind, h=helper or "": f"{a}{w}  split {s}, k = {n}, {f}{h}"
        yield make(w=changed(word, rng)), LIST, "entry: letter", None
        for s in ("ab | cd", "ac | bd", "ad | bc"):
            if s != split:
                yield make(s=s), {"k", "swap", "result"}, "entry: split", None
        yield make(n=int(k) + 1), {"k"}, "entry: k", None
        for f in ("window", "fan", "tail family"):
            if f != kind:
                yield make(f=f), {"kind"}, f"entry: called {f}", lambda f=f: (word, split, f)
        if "P" not in a:
            yield make(h="" if helper else " (helper)"), {"helper"}, "entry: mark of a helper", None
        yield None, LIST, "entry: deleted", None
    elif m := re.fullmatch(r"( {5})([\d ]*\d)( +)([abcd]+)  (.*)", ln):
        sp, places, gap, result, reason = m.groups()
        make = lambda p=places, r=result, q=reason: f"{sp}{p}{gap}{r}  {q}"
        yield make(r=changed(result, rng)), {"result"}, "swap: letter", None
        yield None, {"k", "format"}, "swap: deleted", None
        one = rng.choice(places.split())
        fewer = " ".join(x for x in places.split() if x != one)
        if fewer:
            yield make(p=fewer), {"swap", "result"}, "swap: position left out", None
        if m := re.fullmatch(r"E ([abcd]+)", reason):
            for j, x in enumerate(m[1]):
                new = m[1][:j] + other(x, rng) + m[1][j + 1:]
                yield make(q=f"E {new}"), {"colouring"}, "swap: colour", \
                    lambda new=new: disc.fits(result, dict(zip(disc.vertices, new)))
            yield make(q=f"E {m[1][:-1]}"), {"colouring"}, "swap: a colour too few", None
        else:
            n = re.search(r"\d+", reason)[0]
            for new in (int(n) + 1, 99):
                yield make(q=reason.replace(n, str(new), 1)), {"earlier", "reading"}, "swap: other entry", None
            if m := re.fullmatch(r"(.*), read ([\d ]+)\)", reason):
                p = m[2].split()
                yield make(q=f"{m[1]}, read {' '.join(p[1:] + p[:1])})"), {"reading"}, "swap: other reading", None
                yield make(q=f"{m[1]})"), {"reading"}, "swap: no reading", None
            elif "(as" in reason:
                yield make(q=reason.split(" (as")[0]), {"reading"}, "swap: no standard form", None
    elif m := re.fullmatch(rf"((?:P\d+\. [abcd]+  )?){RULE}", ln):
        head, part, colours, ring, shows, lemma, renamed, read = m.groups()

        def make(p=part, c=colours, g=ring, s=shows, n=lemma, w=renamed, d=read):
            return f"{head}part {p}, colours {c}, ring {g} shows {s}: {n}" + (f" (as {w}, read {d})" if w else "")
        yield make(s=changed(shows, rng)), {"part"}, "part: letter", None
        g = ring.split()
        yield make(g=" ".join(g[1:] + g[:1])), {"part", "reading"}, "part: ring turned", None
        yield make(g=" ".join([g[1], g[0]] + g[2:])), {"part", "reading"}, "part: ring exchanged", None
        for one in colours.split(", "):
            x, y = one.split(" = ")
            yield make(c=colours.replace(one, f"{x} = {other(y, rng)}")), {"colours", "part"}, "part: colour", None
        x = colours.split(" = ")[0]
        p = part.split()
        yield make(p=" ".join(p[1:] + [x]), c=colours.replace(f"{x} = ", f"{p[0]} = ", 1)), \
            {"part", "colours", "reading"}, "part: other vertices", None
        yield make(p=" ".join(p[1:]) or "9"), {"part"}, "part: a vertex without a colour", None
        n = int(lemma[1:])
        yield make(n=f"P{n + 1}"), {"part", "reading", "earlier"}, "part: other lemma", None
        yield make(n="P99"), {"earlier"}, "part: no such lemma", None
        if read:
            d = read.split()
            yield make(d=" ".join(d[1:] + d[:1])), {"reading"}, "part: other reading", None
        yield None, {"format", "word", "part", "colours", "count", "earlier", "words"}, "part: line deleted", None
    elif m := re.fullmatch(r"( ?\d+\. )([abcd]+)(  as [abcd]+)?( \(helper\))?", ln):
        a, word, fitted, helper = (x or "" for x in m.groups())
        yield f"{a}{changed(word, rng)}{fitted}{helper}", LIST, "word on a part: letter", None
        if fitted:
            yield a + word + helper, {"colours", "part"}, "word on a part: not renamed", None
            yield f"{a}{word}  as {changed(fitted[5:], rng)}{helper}", {"word"}, "word on a part: renamed", None
        yield f"{a}{word}{fitted}{'' if helper else ' (helper)'}", {"helper"}, "word on a part: mark of a helper", None
        yield None, LIST, "word on a part: deleted", None
    else:
        raise Rejected("test", f"no damage for {ln!r}")


def right_kind(ok, entries) -> bool:
    """For small k a family can have two names."""
    if not isinstance(ok, tuple):
        return bool(ok)
    word, split, name = ok
    e = next(e for e in entries if e.word == word and e.split == split)
    return name in check_merge_walk.kinds(word, split.replace(" ", ""), [x[0] for x in e.swaps])


def damage_configuration(c, text: str, lemmas, rng, check=check_proof) -> None:
    lines = text.rstrip("\n").split("\n")
    p = read_proof(text)
    disc = disc_of(c)
    section = "head"

    def bad(i, new, reasons, what, right=None):
        t = lines[:i] + ([] if new is None else [new]) + lines[i + 1:]
        refused(lambda: check(c, read_proof("\n".join(t)), lemmas), reasons, f"{what}: {c.index}: {lines[i]!r} {new!r}",
                right)

    bad(0, "configuration 1", {"format"}, "head")
    for i, ln in enumerate(lines):
        if ln.startswith("#"):
            continue
        if ln in p.sections:
            section = ln
            bad(i, None, {"format", "condition (b)", "words"}, "section: name deleted")
            continue
        if section == "head":
            if ln.startswith("ring "):
                bad(i, f"ring {c.r + 1}", {"ring"}, "head: ring")
            elif ln.startswith("merge"):
                for b in re.findall(r"\{.*?\}", ln):
                    x = b.strip("{}").split(", ")
                    near = int(x[0]) % c.r + 1
                    bad(i, ln.replace(b, "{" + ", ".join(sorted([str(near)] + x, key=int)) + "}"), {"merge"}, "head: merge")
                    fewer = ln.replace(b, "{" + ", ".join(x[1:]) + "}") if len(x) > 2 else ln.replace(b, "").strip()
                    bad(i, " ".join(fewer.split()), {"format", "merge", "pairs", "missing", "crossing"}, "head: merge")
            elif ln.startswith("added edges") and "none" not in ln:
                edges = re.findall(r"\d+-\d+", ln)
                for e in edges:
                    rest = ", ".join(x for x in edges if x != e) or "none"
                    bad(i, f"added edges {rest}", {"condition (b)", "words"}, "head: added edge left out")
                b = p.merge[0]
                bad(i, f"{ln}, {b[0]}-{b[1]}", {"merge"}, "head: edge in a block")
                x = b[0] % c.r + 1
                far = next((y for y in range(1, c.r + 1) if b[0] < x < b[1] < y and (y - x) % c.r not in (1, c.r - 1)
                            and not any({x, y} & set(q) for q in p.merge)), None)
                if far:
                    bad(i, f"{ln}, {x}-{far}", {"crossing", "merge"}, "head: edge across a block")
        elif section == "neighbours":
            a, row = ln.split(": ")
            r = row.split()
            bad(i, f"{a}: {' '.join([r[1], r[0]] + r[2:])}", {"neighbours"}, "neighbours: exchanged")
            bad(i, f"{a}: {' '.join(r[1:])}", {"neighbours"}, "neighbours: left out")
        elif section == "paths":
            pair, path, sides = [x.strip() for x in ln.strip("|").split("|")]
            bad(i, None, {"missing", "count", "condition (b)", "path"}, "paths: row deleted")
            swapped_kind = pair.replace("merged (C4)", "different (C3)") if "C4" in pair else \
                pair.replace("different (C3)", "merged (C4)")
            if swapped_kind != pair:
                bad(i, f"| {swapped_kind} | {path} | {sides} |", {"pairs", "count", "path"}, "paths: other kind")
                v = path.split(", ")
                bad(i, f"| {pair} | {', '.join(v[:-2] + v[-1:])} | {sides} |", {"path", "count"}, "paths: vertex left out")
                one, two = sides.split("; ")
                bad(i, f"| {pair} | {path} | {one}; {one} |", {"path", "count"}, "paths: one side twice")
                on = next(x for x in v[1:-1])
                bad(i, f"| {pair} | {path} | {on}; {two} |", {"path", "count"}, "paths: a vertex of the path named")
                if len(v) == (5 if "C4" in pair else 6):
                    few = re.sub(r", .*", "", one)
                    if few != one:
                        bad(i, f"| {pair} | {path} | {few}; {two} |", {"count"}, "paths: too few named",
                            lambda few=few: not few.startswith("ring") and "and" in one)
            else:
                u, w = (int(x) for x in re.findall(r"\d+", pair)[:2])
                v = next(x for x in range(c.r + 1, c.n + 1) if not {u, w} <= set(c.adj[x]))
                bad(i, f"| {pair} | common neighbour {v} | |", {"path"}, "paths: no common neighbour")
        elif section == "condition (b)":
            bad(i, None, {"condition (b)", "format"}, "condition (b): deleted")
            x, y, z = (int(v) for v in re.fullmatch(r"(\d+)-(\d+) .*: (\d+)", ln).groups())
            b = next(b for b in p.merge if "{" + ", ".join(map(str, b)) + "}" in ln)
            wrong = x + y - z
            different = [set(map(int, re.findall(r"\d+", row)[:2])) for row in p.sections["paths"] if "different" in row]
            bad(i, ln[:-len(str(z))] + str(wrong), {"condition (b)"}, "condition (b): the other end",
                lambda: all({wrong, v} in different or (wrong - v) % c.r in (1, c.r - 1) for v in b))
        elif section == "words":
            if "allows" in ln:
                inside, allows = ln.split("  allows ")
                bad(i, None, {"colouring", "format", "count", "words"}, "words: colouring deleted")
                own, j = [], i + 1
                while lines[j].startswith("   ") and "allows" not in lines[j]:
                    own += lines[j].split()
                    j += 1
                for k in range(len(inside)):
                    new = inside[:k] + other(inside[k], rng) + inside[k + 1:]
                    col = dict(zip(disc.vertices, new))
                    bad(i, f"{new}  allows {allows}", {"colouring"}, "words: colour",
                        lambda col=col: all(disc.fits(w, col) for w in own))
                a = allows.split()
                k = rng.randrange(len(a))
                a[k] = a[k][:-1] or "abcd".replace(a[k], "")
                bad(i, f"{inside}  allows {' '.join(a)}", {"colouring"}, "words: allowed letters")
            else:
                w = ln.split()
                k = rng.randrange(len(w))
                bad(i, "   " + " ".join(w[:k] + w[k + 1:]) if len(w) > 1 else None, {"words"}, "words: word deleted")
                bad(i, "   " + " ".join(w[:k] + [changed(w[k], rng)] + w[k + 1:]), {"colouring", "words"}, "words: letter")
        elif section == "left over":
            w = ln.split()
            for k in range(len(w)):
                bad(i, "   " + " ".join(w[:k] + w[k + 1:]), {"words"}, "left over: word deleted")
        elif section == "list":
            for new, reasons, what, right in damages_of_entry(ln, disc, rng):
                bad(i, new, reasons, what, right and (lambda right=right: right_kind(right(), p.entries)))
        elif section == "by symmetry":
            m = re.fullmatch(r"([abcd]+) is entry (\d+) \(as ([abcd]+), read ([\d ]+)\)", ln)
            bad(i, None, {"words"}, "symmetry: deleted")
            bad(i, ln.replace(f"entry {m[2]}", f"entry {len(p.entries) + 1}"), {"earlier"}, "symmetry: no entry")
            bad(i, ln.replace(f"entry {m[2]}", f"entry {int(m[2]) % len(p.entries) + 1}"), {"reading"}, "symmetry: other entry")
            turn = [int(x) % c.r + 1 for x in range(1, c.r + 1)]        # the word turned by one place: read right, no symmetry
            new = "".join(m[1][x - 1] for x in turn)
            bad(i, f"{m[1]} is entry {m[2]} (as {new}, read {' '.join(map(str, turn))})", {"reading"}, "symmetry: a turn")
        elif section == "count":
            for m in re.finditer(r"\d+", ln):
                bad(i, ln[:m.start()] + str(int(m[0]) + 1) + ln[m.end():], {"count"}, "count: number")
    with_order = [x for x in p.sections["paths"]]
    if c.index == 25:                                   # a pair used for a count has to stand above it
        rows = with_order[1:] + with_order[:1]
        refused(lambda: check_paths(c, p.merge, p.edges, rows, []), {"path", "count"}, "paths: order")


def damage_parts(text: str, rng, start: int = 0) -> None:
    """Only the lines from number `start` on are damaged."""
    lines = text.rstrip("\n").split("\n")
    lemmas = read_parts(text)
    disc = None
    for i, ln in enumerate(lines):
        if i < start or not ln or ln.startswith("#"):
            continue

        def bad(new, reasons, what, right=None):
            t = lines[:i] + ([] if new is None else [new]) + lines[i + 1:]
            refused(lambda: read_parts("\n".join(t)), reasons, f"{what}: parts: {ln!r} {new!r}", right)
        if ln.startswith("shape"):
            head, lists = re.fullmatch(r"(shape S\d+, ring \d+, )(.*)", ln).groups()
            disc = Disc(int(re.search(r"ring (\d+)", ln)[1]), read_lists(lists.split("; ")))
            bad(None, LIST | {"disc"}, "shape: deleted")
            for one in lists.split("; "):
                a, row = one.split(": ")
                r = row.split()
                bad(head + lists.replace(one, f"{a}: {' '.join([r[1], r[0]] + r[2:])}"), {"disc"}, "shape: exchanged")
                bad(head + lists.replace(one, f"{a}: {' '.join(r[::-1])}"), {"disc"}, "shape: one list reversed")
                bad(head + lists.replace(one, f"{a}: {' '.join(r[1:])}"), {"disc"}, "shape: neighbour left out")
            continue
        for new, reasons, what, right in damages_of_entry(ln, disc, rng):
            entries = [x for m in [re.search(r"([abcd]+)  split", ln)] if m for x in lemmas.values() if x.word == m[1]]
            if right and entries:
                word, split, name = right()
                e = next(e for e in added_entries(text) if e.word == word and e.split == split)
                bad(new, reasons, what,
                    lambda: name in check_merge_walk.kinds(word, split.replace(" ", ""), [x[0] for x in e.swaps]))
            else:
                bad(new, reasons | {"disc", "lemmas"}, what, right)


def added_entries(text: str):
    from .check_added_edges import lines_of, read_entries
    return [e for block in "\n".join(lines_of(text)).split("shape S")[1:]
            for e in read_entries(block.strip("\n").split("\n")[1:], "P")[0]]


# --------------------------------------------------------------------------
# 2. the draft
# --------------------------------------------------------------------------

class Changed(Argument):
    """An argument in which one formula reads otherwise, in the text and in the program."""
    change: tuple = ()
    met = False

    def put(self, phrase, names, col):
        if self.change[0] == phrase:
            type(self).met = True
            vertices, value = self.change[1]
            super().says(phrase)
            out = dict(col)
            for part in phrase.split(", "):
                *vs, val = part.split(" = ")
                for v in vs:
                    q = names[val]
                    if v == vertices:
                        q = value if value in "abcd" and value not in names else names.get(value, value)
                    need(out.setdefault(int(v), q) == q, "colours", phrase)
            return out
        return super().put(phrase, names, col)

    def part(self, part, ring, word, names, col, lemma, to=None):
        if self.change[0] == (part, ring, word):
            type(self).met = True
            part, ring, word = self.change[1]
            self.text += f" the part {part} has the ring {ring} with the word {word}"
        super().part(part, ring, word, names, col, lemma, to)


def damage_arguments(cfgs, lemmas, proofs, text: str, rng) -> None:
    quiet = lambda i, t: ARGUMENTS[i](t, proofs[i])
    for i in ARGUMENTS:
        section, puts, parts = section_of(text, i), set(), set()

        class Listen(Argument):
            def put(self, phrase, names, col):
                puts.add((phrase, tuple(sorted(names))))
                return super().put(phrase, names, col)

            def part(self, part, ring, word, *rest, **more):
                parts.add((part, ring, word))
                super().part(part, ring, word, *rest, **more)

        t = Listen(section, disc_of(cfgs[i - 1]), lemmas)
        quiet(i, t)
        flat = " ".join(section.split())
        for phrase in sorted(t.used):                   # the text alone: one sign is changed
            k = rng.choice([j for j, x in enumerate(phrase) if x.isalnum()])
            wrong = phrase[:k] + ("Q" if phrase[k] != "Q" else "R") + phrase[k + 1:]
            refused(lambda: quiet(i, Argument(flat.replace(phrase, wrong), disc_of(cfgs[i - 1]), lemmas)), {"text"},
                    f"formula in the text: {i}: {wrong}")
        for phrase, names in sorted(puts):              # text and program
            for one in phrase.split(", "):
                *vs, value = one.split(" = ")
                for v, q in product(vs, sorted(set(names))):
                    if q == value or len(names) > 4 and q in "bcd":
                        continue
                    Changed.change, Changed.met = (phrase, (v, q)), False
                    new = Changed(section, disc_of(cfgs[i - 1]), lemmas)
                    # if it is not refused, every colouring made with it was tested to fit: another right argument
                    refused(lambda: quiet(i, new), {"colours", "colouring", "part", "rule"},
                            f"formula followed: {i}: {phrase}: {v} = {q}", lambda: Changed.met)
        for part, ring, word in sorted(parts):
            r, w = ring.split(", "), word.split()
            for new in ((part, ", ".join(r[1:] + r[:1]), word), (part, ", ".join([r[1], r[0]] + r[2:]), word),
                        (part, ring, " ".join(w[1:] + w[:1])), (part.split(", ", 1)[1], ring, word)):
                Changed.change, Changed.met = ((part, ring, word), new), False
                refused(lambda: quiet(i, Changed(section, disc_of(cfgs[i - 1]), lemmas)), {"part", "colouring"},
                        f"part followed: {i}: {new}")
        begin = text.index(section)
        reader = re.search(r"Reader[^*]*\*\*\d+\*\*", section)
        for m in re.finditer(r"(?<=: )\d+|(?<=; )\d+|(?<=;\n)\d+|(?<=\*\*)\d+", reader[0]):
            k = begin + reader.start() + m.start()
            new = text[:k] + str(int(m[0]) + 1) + text[k + len(m[0]):]
            refused(lambda: check_arguments(cfgs, lemmas, proofs, new), {"text"}, f"Reader: {i}: {m[0]}")


def damage_draft(cfgs, proofs, found, counts, text: str, fold, rng) -> None:
    run = lambda new: check_draft(new, cfgs, proofs, found, counts)

    def bad(new, what, check=run):
        need(new != text, "test", f"nothing changed: {what}")
        refused(lambda: check(new), {"draft"}, f"draft: {what}")

    names = ["TABLE", "PARTS"] + [f"{n} {i}" for i in PRINTED for n in ("NEIGHBOURS", "PATHS", "WORDS", "LIST")]
    for name in names + ["FOLDING"]:
        check = run if name != "FOLDING" else lambda new: compare(new, "FOLDING", fold)
        a, b = text.index(f"<!-- BEGIN {name} -->"), text.index(f"<!-- END {name} -->")
        block = text[a:b].split("\n")
        for j, ln in enumerate(block):
            if j == 0 or not ln.strip() or ln == "```":
                continue
            join = lambda new: text[:a] + "\n".join(block[:j] + new + block[j + 1:]) + text[b:]
            bad(join([]), f"{name}: line deleted: {ln}", check)
            cells = [m for m in re.finditer(r"\w+", ln)]
            for m in cells if name in ("TABLE", "FOLDING") else rng.sample(cells, 1) if cells else ():
                bad(join([ln[:m.start()] + ("7" if m[0] != "7" else "8") + ln[m.end():]]), f"{name}: {m[0]} in {ln}", check)
        bad(text.replace(f"<!-- END {name} -->", ""), f"{name}: mark", check)
    # numbers in sentences
    for old in ("proofs of 18 configurations", "38, 48 and 324 have", "(79, 87 and 61)", "35\nlemmas", "76 lines",
                "10 tests for (b)", "78 families", "32 windows", "**26** (78, word by word 92)", "**390** (78, word",
                "list has 15 configurations", "here: 3, 4, 6", "2–4 leaves 17", "*Merge* {1, 5}; *added edges*",
                "edges* 1–3 and 5–7", "*Merge* {1, 3} and", "edge* 3–7", "6: 0 7 1 5 9", "`src/test_added_edges.py`"):
        pattern = re.escape(old).replace(r"\ ", r"\s+").replace("\\\n", r"\s+")
        need(m := re.search(pattern, text), "test", f"the draft does not have {old!r}")
        digits = re.search(r"\d", m[0])
        new = m[0].replace("test_", "tset_") if digits is None else \
            m[0][:digits.start()] + str((int(digits[0]) + 1) % 10) + m[0][digits.end():]
        bad(text[:m.start()] + new + text[m.end():] if digits else text.replace(m[0], new), old)


# --------------------------------------------------------------------------
# 3. other ways of computing the same
# --------------------------------------------------------------------------

def readings_by_trying(shape: Disc, lists: dict, part: set) -> set[tuple]:
    """All one-to-one maps of the vertices, each with every way to turn the lists."""
    walk = walks_around(lists, part)[0]
    number = {e: i for i, (_, es) in enumerate(walk) for e in es}
    if len(part) != len(shape.lists) or len(walk) != shape.q:
        return set()
    out = set()
    for image in permutations(part):
        to = dict(zip(shape.lists, image))
        if any(len(shape.lists[x]) != len(lists[to[x]]) for x in to):
            continue
        for step in (1, -1):
            choices = []
            for x, row in shape.lists.items():
                y = to[x]
                target = [("P", number[y, i]) if (y, i) in number else z for i, z in enumerate(lists[y])][::step]
                fits = []
                for s in range(len(target)):
                    pairs = list(zip(row, target[s:] + target[:s]))
                    if all((to[a] == b) if a in to else isinstance(b, tuple) for a, b in pairs):
                        fits.append({a: b[1] for a, b in pairs if a not in to})
                choices.append(fits)
            for some in product(*choices):
                places: dict = {}
                if all(places.setdefault(a, b) == b for one in some for a, b in one.items()) \
                        and len(set(places.values())) == shape.q == len(places):
                    out.add(tuple(walk[places[i]][0] for i in range(1, shape.q + 1)))
    return out


def rounds_by_patterns(disc: Disc) -> dict[str, int | None]:
    """The rounds of Kempe steps, from the definition: blocks of every pattern, all unions of blocks."""
    words = allowed_words(disc.q, (), ())
    when = {w: 0 for w in words if disc.extends(w)}
    options = {}
    for w in words:
        if w not in when:
            options[w] = [[{standard(swap(w, s, frozenset().union(*some)))
                            for n in range(len(blocks) + 1) for some in combinations(blocks, n)}
                           for p in pairings(len(change_edges(w, s))) for blocks in [blocks_of(w, s, p)]]
                          for s in ("ab | cd", "ac | bd", "ad | bc")]
    n = 0
    while True:
        n += 1
        falls = [w for w in options if w not in when
                 and any(all(any(v in when for v in some) for some in split) for split in options[w])]
        if not falls:
            return {w: when.get(w) for w in words}
        when.update(dict.fromkeys(falls, n))


def path_shape(rows: dict) -> Disc:
    """A shape from lists in which every leaving edge is a dot: positions are numbered along the walk."""
    lists = {x: [y if y in rows else (x, i) for i, y in enumerate(row)] for x, row in rows.items()}
    x, i = next((x, i) for x, row in lists.items() for i, y in enumerate(row) if y not in rows)
    start, now, number = (x, i), 1, {}
    while (x, i) not in number:
        number[x, i] = now
        i = (i + 1) % len(lists[x])
        if lists[x][i] in rows:
            while lists[x][i] in rows:
                z = lists[x][i]
                x, i = z, (lists[z].index(x) + 1) % len(lists[z])       # a stay
        else:
            now += 1
    last = number[max(number, key=number.get)]
    # the walk ends at its first edge: if the last step was a stay, first and last position are one
    ends = [e for e, k in number.items() if k == last]
    x, i = ends[-1]
    if (x, i) != start and lists[x][(i + 1) % len(lists[x])] in rows:
        number = {e: 1 if k == last else k for e, k in number.items()}
        last -= 1
    else:
        need((x, i) != start, "test", "path")
        if now > last:
            last = now
    return Disc(max(number.values()), {x: [number.get((x, i), y) for i, y in enumerate(row)] for x, row in lists.items()})


def second_ways(cfgs, proofs, lemmas, rng) -> None:
    # symmetries of the 633 configurations, with the program of L010
    n = 0
    for c in cfgs:
        if c.r <= 11 or rng.random() < 0.1:
            need(disc_of(c).turns() == set(check_merge_walk.symmetries(c)), "test", f"symmetries of {c.index}")
            n += 1
    print(f"symmetries: {n} configurations with another program", flush=True)
    # readings of the shapes onto random parts, by trying all maps; walks and the components outside (L008, Lemma 2)
    shapes = list({x.shape: x.disc for x in lemmas.values()}.values())
    n = some = several = 0
    for _ in range(4000):
        c = rng.choice(cfgs)
        lists = {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)}
        part = {rng.choice(list(lists))}
        for _ in range(rng.randint(1, 12)):
            part.add(rng.choice([y for x in part for y in lists[x] if y > c.r]))
        walks = walks_around(lists, part)
        outside = set(range(1, c.n + 1)) - part
        # around a single vertex outside, the walk has one position
        need(all(len(ends) == 1 or ends[i][0] in c.adj[ends[i - 1][0]] for ends in walks for i in range(len(ends))),
             "test", "walk")
        pieces = 0
        while outside:
            todo = [outside.pop()]
            pieces += 1
            while todo:
                for y in c.adj[todo.pop()]:
                    if y in outside:
                        outside.discard(y)
                        todo.append(y)
        need(len(walks) == pieces, "test", f"{c.index} {part}: {len(walks)} walks, {pieces} pieces outside")
        several += pieces > 1
        if pieces == 1 and len(part) <= 5:
            for s in shapes:
                got = set(readings(s, lists, part))
                need(got == readings_by_trying(s, lists, part), "test", f"readings onto {part} of {c.index}")
                n, some = n + 1, some + bool(got)
    need(several and some > 50, "test", "the random parts are too easy")
    print(f"walks: 4000 sets, {several} with several walks; readings: {n} by trying all maps, {some} exist", flush=True)
    # L008, section 4, "A trap": every list agrees up to reversal, but there is no reading
    one = path_shape({"A": "....M", "M": "A.N..", "N": "M.B..", "B": "....N"})
    two = path_shape({"A": "....M", "M": "A.N..", "N": "M..B.", "B": "....N"})
    one.check()
    two.check()
    need(one.q == two.q and readings(one, one.lists, set("AMNB")) and not readings(one, two.lists, set("AMNB")),
         "test", "the trap")
    # words, extension, swaps, blocks, families: the tools of L010
    for r in (6, 7, 8, 9):
        need(allowed_words(r, (), ()) == sorted("".join("abcd"[x] for x in w) for w in canonical_colorings(r)), "test",
             f"words for ring {r}")
    for i, p in proofs.items():
        words = merge_walk.constant_words(p.ring, p.merge)
        words = sorted(w for w in words if all(w[x - 1] != w[y - 1] for x, y in p.edges))
        need(words == sorted(allowed_words(p.ring, p.merge, p.edges)), "test", f"words of {i}")
    for i in (3, 4, 24, 27, 38):
        c = cfgs[i - 1]
        all_words = ["".join("abcd"[x] for x in w) for w in canonical_colorings(c.r)]
        ids, disc = set(extendable_ids(c.n, c.r, c.adj)), disc_of(c)
        need(all(disc.extends(w) == (k in ids) for k, w in enumerate(all_words)), "test", f"extensions for {i}")
    n = 0
    for e in [e for p in proofs.values() for e in p.entries if e.split]:
        s, swaps = e.split.replace(" ", ""), [x[0] for x in e.swaps]
        old = [set(b) for b in merge_walk.ways(e.word, s)]
        new = [set(blocks_of(e.word, e.split, p)) for p in pairings(2 * e.k)]
        need(sorted(map(repr, map(sorted, (map(sorted, x) for x in old))))
             == sorted(map(repr, map(sorted, (map(sorted, x) for x in new)))), "test", f"blocks of {e.word}")
        need(kinds(e.word, e.split, swaps) == check_merge_walk.kinds(e.word, s, swaps), "test", f"kinds of {e.word}")
        for U in swaps:
            need(merge_walk.swapped(e.word, s, U) == swap(e.word, e.split, U), "test", "swap")
            fewer = frozenset(swaps) - {U}              # k is least (L007, after Lemma 11)
            need(not every_pattern(e.word, e.split, fewer), "test", f"{e.word}: a swap is not needed")
        n += 1
    for k in range(2, 6):
        need(len({(name, frozenset(f)) for name, f in named_families(k)}) >= 4 * k, "test", "families")
    print(f"words, extensions; {n} entries: blocks, swaps, kinds with the tools of L010, and that no swap is superfluous",
          flush=True)
    # rounds, and no word of a list is in the largest consistent set
    for i in (2, 3, 4, 24):
        need(rounds(cfgs[i - 1]) == rounds_by_patterns(disc_of(cfgs[i - 1])), "test", f"rounds for {i}")
    n = 0
    for i, p in proofs.items():
        when = rounds(cfgs[i - 1])
        need(all(when[e.word] for e in p.entries), "test", f"{i}: an entry extends or never falls")
        n += len(p.entries)
    for disc in shapes:
        when = rounds_by_patterns(disc)
        for x in lemmas.values():
            if x.disc is disc:
                need(when[x.word], "test", f"{x.name} extends or never falls")
    print(f"rounds for 2, 3, 4, 24 by patterns; no word of the {n} entries and {len(lemmas)} lemmas is in the largest "
          "consistent set", flush=True)


def main() -> int:
    rng = random.Random(12)

    def section(name: str, run) -> None:
        before = sum(SEEN.values())
        run()
        print(f"{name}: {sum(SEEN.values()) - before} refusals, all as expected", flush=True)

    try:
        cfgs, proofs = parse(), read_folder()
        parts = (FOLDER / "parts.txt").read_text(encoding="utf-8")
        lemmas = read_parts(parts)
        found = check_all(cfgs, proofs, lemmas)
        text = DRAFT.read_text(encoding="utf-8")
        counts, fold = check_arguments(cfgs, lemmas, proofs, text), folding_table(cfgs)
        check_draft(text, cfgs, proofs, found, counts)
        added_edges_words.print = lambda *a, **k: None       # the arguments are followed very often now
        section("lemmas on parts", lambda: damage_parts(parts, rng))
        section("configurations", lambda: [
            damage_configuration(cfgs[i - 1], (FOLDER / f"configuration-{i:03}.txt").read_text(encoding="utf-8"), lemmas, rng)
            for i in proofs])
        section("arguments in words", lambda: damage_arguments(cfgs, lemmas, proofs, text, rng))
        section("draft", lambda: damage_draft(cfgs, proofs, found, counts, text, fold, rng))
        second_ways(cfgs, proofs, lemmas, rng)
        said = f"{sum(SEEN.values())} changes are refused, each for a reason expected; {sum(HARMLESS.values())} more give"
        need(said in " ".join(text.split()), "test", f"the draft does not say: {said}")
    except Rejected as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print("harmless changes, shown to be right:", ", ".join(f"{k} {v}" for k, v in sorted(HARMLESS.items())))
    print(f"{sum(SEEN.values())} refusals")
    print("ok")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
