"""Damage tests and second ways of computing, for src/check_hubs.py and src/merge_walk_hubs.py. The draft is L011.

Usage:  python -m src.test_hubs        (about three minutes; exit code 0 only if all is right)

1. The four files in results/merge_walk/, results/hubs.csv and the draft are damaged, one place at a time: each damage must
   be refused, for the reason expected.
2. The formulas of the theorems (paths, rules, names, splits, colours) and the functions the steps use are damaged: a
   theorem must be refused for at least one of a few members.
3. What single Kempe steps leave over, extensions, and the test whether two configurations are the same are computed in a
   second way.
"""

from __future__ import annotations

import random
import re
import sys
from dataclasses import replace

from . import check_hubs, merge_walk_families, merge_walk_hubs
from .check_hubs import (HUBS, MEMBERS, OF, check_draft, check_hub_numbers, check_hub_rows, check_proof, draft_file, hubs_of,
                         left_after_steps, merge_of, read_files, read_hubs, shape)
from .check_merge_walk import member_words, one_kempe_step
from .merge_walk import Extension, Rejected, constant_words, need, standard
from .merge_walk_hubs import THEOREMS, complete_with, good_row, member_e, member_f, member_g, row_of, theorem_f
from .rsst_format import Config, parse
from .test_merge_walk import SEEN, damage_proof, refused

RUNS = {"E": ("666", "6P", "66P6"), "F": ("66P6", "P666"), "G": ("6666", "6P6", "PP66")}


# --------------------------------------------------------------------------
# 1. files, table, draft
# --------------------------------------------------------------------------

def damage_table(rows, cfgs) -> None:
    at = {x["configuration"]: i for i, x in enumerate(rows)}

    def bad(i: str, column: str, new: str, numbers: bool = False) -> None:
        row = dict(rows[at[i]], **{column: new})
        need(row != rows[at[i]], "test", "no change")
        what = f"{i}: {column} is {new!r}"
        if numbers:
            refused(lambda: check_hub_numbers([row], cfgs), "hubs", what)
        else:
            refused(lambda: check_hub_rows(rows[:at[i]] + [row] + rows[at[i] + 1:], cfgs), {"hubs", "merge", "format"}, what)

    check_hub_rows(rows, cfgs)
    for i, x in list(at.items())[::9] + [(j, at[j]) for j in ("105", "307", "396")]:
        row = rows[x]
        refused(lambda: check_hub_rows(rows[:x] + rows[x + 1:], cfgs), "hubs", f"{i} left out")
        bad(i, "ring", str(int(row["ring"]) + 1))
        bad(i, "interior_vertices", str(int(row["interior_vertices"]) + 1))
        for m in re.finditer(r"\d+", row["hubs"]):
            bad(i, "hubs", row["hubs"][:m.start()] + str(int(m[0]) + 1) + row["hubs"][m.end():])
        bad(i, "proof", "L011, Theorem H")
        if row["merge"]:
            bad(i, "merge", "")
            bad(i, "merge", "{1, 2}")
            bad(i, "left_over", "")
        else:
            bad(i, "left_over", "0")
    for i in ("8", "12", "38", "45", "117", "105", "396"):
        for column in ("constant", "not_extending", "left_over", "rounds"):
            for step in (1, -1):
                bad(i, column, str(int(rows[at[i]][column]) + step), True)
    refused(lambda: check_hub_numbers([dict(rows[at["8"]], merge="{1, 3, 5}")], cfgs), "hubs", "another merge of 8")


def damage_draft(found, rows, cfgs) -> None:
    text = draft_file().read_text(encoding="utf-8")
    check = lambda new: check_draft(new, found, rows, cfgs)
    check(text)

    def put(start: int, end: int, new: str, what: str) -> None:
        need(text[start:end] != new, "test", "no change")
        refused(lambda: check(text[:start] + new + text[end:]), "draft", f"{what}: {text[start:end]!r} is {new!r}")

    def find(formula: str, start: int, end: int) -> list[re.Match]:
        """All places of a formula, however its lines are broken."""
        words = r"\s+(?:> )?".join(map(re.escape, formula.split(" ")))
        return list(re.compile(words).finditer(text, start, end))

    parts = {}
    for i, name in ((2, "E"), (3, "F"), (4, "G")):
        start = text.index(f"## {i}. Theorem {name}")
        parts[name] = (start, text.index("\n## ", start))
    for name, (start, end) in parts.items():
        t = getattr(merge_walk_hubs, name)
        # the hypothesis, the degree, the place where the parity is used
        for old in ([t.row, t.degree, f"m ≥ {THEOREMS[name][2]}"]
                    + ([f"{t.row.replace(' is ', ' ')} is used"] if name != "F" else ["P6P, PP6", "24 label words"])):
            m = find(old, start, end)[0]
            new = old.translate(str.maketrans("123456", "234567")) if re.search(r"\d", old) else (
                old.replace("odd", "ev√en").replace("even", "odd").replace("ev√en", "even"))
            put(m.start(), m.end(), new, name)
        # the paths: a vertex left out, the sides exchanged, a side left out
        paths = list(t.paths.values()) + (list(merge_walk_hubs.RIM.values()) if name == "E" else [])
        for path, sides in paths:
            hits = find(f"{path} ({sides})", start, end)
            need(len(hits) == 1, "test", f"{name}: {path} stands there {len(hits)} times")
            m, line, two = hits[0], path.split(", "), sides.split("; ")
            for i in range(len(line)):
                put(m.start(), m.end(), f"{', '.join(line[:i] + line[i + 1:])} ({sides})", name)
            put(m.start(), m.end(), f"{path} ({two[1]}; {two[0]})", name)
            put(m.start(), m.end(), f"{path} ({two[0]})", name)
        # every colouring of the front, every letter
        colourings = list(re.finditer(r"[Cc]olour\s+h\s+=[^.;:]*", text[start:end]))
        need(len(colourings) == {"E": 3, "F": 6, "G": 4}[name], "test", f"{name}: {len(colourings)} colourings")
        for m in colourings:
            for x in re.finditer(r"=\s+([abcd])\b", m[0]):
                a = start + m.start() + x.start(1)
                put(a, a + 1, "bcda"["abcd".index(text[a])], f"{name}, colours")
        # the names, the splits, the questions, the triples, the rule
        formulas = list(t.names.values()) + list(t.triples.values()) + [t.condition]
        a = text.index("> **Rule.**", start)
        for x in re.finditer(r"=(?:\s|> )+([eqs])\b", text[a:text.index("\n\n", a)]):
            put(a + x.start(1), a + x.end(1), "eqs"["qse".index(x[1])], f"{name}, rule")
        for old in formulas:
            m = find(old, start, end)[0]
            for x in re.finditer(r"(?<==\s)\w\b|(?<=\()\w(?=,)|≠|\bnot\b", m[0]):
                a = m.start() + x.start()
                new = {"≠": "=", "not": "always"}.get(x[0]) or ("p" if x[0] != "p" else "q")
                put(a, a + len(x[0]), new, f"{name}, {old}")
        for split in re.finditer(r"ake\s+(a[bcd])\s\|\s[bcd]{2}", text[start:end]):
            for other in {"ab | cd", "ac | bd", "ad | bc"} - {" ".join(split[0].split())[4:]}:
                put(start + split.start() + 4, start + split.end(), other, f"{name}, split")
        for old in {f"- *{q.replace('~', s)}.*" for q in t.cases.values() for s in "~≁"}:
            for m in find(old, start, end):
                put(m.start(), m.end(), "- *p ~ t.*", f"{name}, {old}")
        # the configurations: every number, and every number of the sum
        a = text.index("**Configuration", start)
        a = text.index("(ring", a)
        b = text.index("Reader", a)
        for m in re.finditer(r"(?<!\w)\d+\b", re.split("The number m", text[a:b])[0]):
            put(a + m.start(), a + m.end(), str(int(m[0]) + 1), f"{name}, configuration")
        for m in re.finditer(r"(?:(?<=\+\s)|(?<=:\s)|(?<=\*\*))\d+", text[b:text.index("**.", b)]):
            put(b + m.start(), b + m.end(), str(int(m[0]) + 1), f"{name}, the sum")

    # the tables, the numbers of sections 5 and 6
    for name, step in (("TABLE", 1), ("HUBS", 12)):
        start = text.index(f"<!-- BEGIN {name} -->")
        lines = list(re.compile(r"^\|.*\n", re.M).finditer(text, start, text.index(f"<!-- END {name} -->")))
        for m in lines[::step]:
            put(m.start(), m.end(), "", f"a line of {name}")
            for x in list(re.finditer(r"\d+", m[0]))[:6]:
                put(m.start() + x.start(), m.start() + x.end(), str(int(x[0]) + 1), f"a number in {name}")
    a = text.index("## 6. The configurations with a hub")
    for old in ("140 of the 633", "54 of ring", "Of these 17 have", "390, 391, 392", "for 8, 12, 19", "37 have",
                "14 one that", "86 one that", "3 none", "are 107, 108, 396, 400"):
        hits = find(old, a, len(text))
        need(hits, "test", old)
        m = re.search(r"\d+", hits[0][0])
        put(hits[0].start() + m.start(), hits[0].start() + m.end(), str(int(m[0]) + 1), "section 6")
    a = text.index("## 5. Candidates")
    for merge, n in check_hubs.CANDIDATES.values():
        for m in find(merge.replace("} {", "}, {"), a, text.index("\n## 6.")):
            put(m.start(), m.end(), "{1, 3}", "a merge of section 5")
        for m in find(f"leave {n} constant", a, text.index("\n## 6.")) if n else []:
            put(m.start(), m.end(), f"leave {n + 1} constant", "a number of section 5")
    for name, n in (("E", 22), ("F", 46), ("G", 32)):
        row = re.search(rf"^\| \d, Theorem {name}.*\| {n}", text, re.M)
        put(row.end() - 2, row.end(), str(n + 1), "the first table")


# --------------------------------------------------------------------------
# 2. formulas and functions
# --------------------------------------------------------------------------

def damage_formulas() -> None:
    module = merge_walk_hubs

    def bad(name: str, what: str, rows=None, **new) -> None:
        old = getattr(module, name)
        reasons = []
        setattr(module, name, replace(old, **new))
        try:
            for row in rows or RUNS[name]:
                try:
                    THEOREMS[name][0](row_of(row))
                except Rejected as err:
                    reasons.append(err.reason)
        finally:
            setattr(module, name, old)
        need(reasons, "test", f"{name}, {what}: not refused")
        need(set(reasons) <= {"path", "safety", "count", "colouring", "claim", "block", "rule", "walk", "theorem", "order",
                              "arcs", "swap", "stretch"}, "test", f"{name}, {what}: {reasons}")
        SEEN.update(set(reasons))

    for name in RUNS:
        t = getattr(module, name)
        for row in RUNS[name]:
            need(not THEOREMS[name][0](row_of(row)).left, "test", "undamaged")
        for key, (path, sides) in t.paths.items():
            line, two = path.split(", "), sides.split("; ")
            for i in range(1, len(line) - 1):
                new = {**t.paths, key: (", ".join(line[:i] + line[i + 1:]), sides)}
                bad(name, f"path {key} without {line[i]}", paths=new)
            bad(name, f"path {key}, one side twice", paths={**t.paths, key: (path, f"{two[0]}; {two[0]}")})
        for part in ("names", "colours", "triples"):
            for key, old in getattr(t, part).items():
                for m in re.finditer(r"\b[abcd]\b", old):
                    for x in "abcd":
                        if x != m[0]:
                            new = old[:m.start()] + x + old[m.end():]
                            bad(name, f"{part} {key}: {new}", **{part: {**getattr(t, part), key: new}})
        for key, old in t.splits.items():
            for x in {"ab | cd", "ac | bd", "ad | bc"} - {old}:
                bad(name, f"split {key}: {x}", splits={**t.splits, key: x})
        for m in re.finditer(r"(?<== )\w", t.rule):
            for x in "abcd" if name == "F" else "eqs":
                if x != m[0]:
                    bad(name, f"rule {m.start()}: {x}", rule=t.rule[:m.start()] + x + t.rule[m.end():])
        if name != "F":
            for old, new in (("p ≠", "q ≠"), ("from e", "from q"), ("to " + t.condition[-1], "to e")):
                bad(name, f"condition: {new}", condition=t.condition.replace(old, new))
            bad(name, "the other parity", {"E": ["66"], "G": ["666"]}[name],
                row={"m is odd": "m is even", "m is even": "m is odd"}[t.row])


def damage_functions(cfgs) -> None:
    everything = {"colouring", "claim", "block", "swap", "rule", "times", "arcs", "walk", "theorem", "stretch", "member",
                  "safety", "path", "order", "label words", "sentences", "names", "count"}

    def with_change(module, name: str, new, reasons=everything, runs="EFG") -> None:
        old = getattr(module, name)
        for t in runs:
            units = row_of(RUNS[t][0])
            setattr(module, name, new(old))
            try:
                refused(lambda: THEOREMS[t][0](units), reasons, f"Theorem {t} with a wrong {name}")
            finally:
                setattr(module, name, old)

    hubs = merge_walk_hubs
    with_change(hubs, "walk_to", lambda f: lambda start, labels, avoid: f(start, labels, None))
    with_change(hubs, "walk_to", lambda f: lambda start, labels, avoid: f(start, "a" * len(labels), avoid))
    with_change(hubs, "swapped", lambda f: lambda word, split, places: word)
    with_change(hubs, "swapped", lambda f: lambda word, split, places: f(word, "ab|cd" if split != "ab|cd" else "ac|bd",
                                                                        places))
    with_change(hubs, "forced", lambda f: lambda start, labels: None, runs="EG")
    with_change(hubs, "rename_cd", lambda f: lambda word: word, runs="FG")
    with_change(hubs, "alone", lambda f: lambda blocks, places, by: False)
    with_change(hubs, "block_of", lambda f: lambda blocks, i: blocks[0])
    with_change(hubs, "constant_words", lambda f: lambda r, merge: f(r, merge[1:]))
    with_change(hubs, "path_shows", lambda f: lambda c, path, kind, named: f(c, path, kind, named) and len(path) != 3,
                "safety")
    with_change(hubs, "common_neighbour", lambda f: lambda c, y, z: None, "safety", runs="F")
    with_change(merge_walk_families, "partition_is_safe", lambda f: lambda c, merge: False, "safety")
    with_change(hubs, "last_place", lambda f: lambda case, word, pair: max(f(case, word, pair) - 1, 0), runs="EG")
    with_change(hubs, "goes_to", lambda f: lambda case, word, new: False, {"theorem", "order"})

    # the hypothesis on the row in Theorem F
    old = hubs.good_row
    hubs.good_row = lambda units: True
    try:
        for row in ("66666", "6P66", "6666"):
            need(not old(row_of(row)), "test", row)
            refused(lambda: theorem_f(row_of(row)), {"sentences", "theorem"}, f"F for {row}")
    finally:
        hubs.good_row = old
    need(good_row(row_of("66P6")), "test", "66P6")
    # rows that are too short: the hub would have degree 4
    for member, row in ((member_e, "6"), (member_f, "666"), (member_g, "66")):
        refused(lambda: member(row_of(row)), "member", f"{member.__name__} {row}")

    # a configuration is not the member with another row, other names, or turned
    for i, (theorem, units, start, text) in MEMBERS.items():
        parts = text.split()
        x = parts.index("x")
        wrong = " ".join(parts[:x + 1] + [parts[x + 2], parts[x + 1]] + parts[x + 3:])
        need(not member_words(cfgs[i - 1], i, MEMBERS)[0], "test", str(i))
        others = [(theorem, units, start, wrong), (theorem, units, start + 1, text)]
        if OF[i] == "F":
            others.append((theorem, MEMBERS[215 - i][1], start, text))
        for new in others:
            refused(lambda: member_words(cfgs[i - 1], i, {i: new}), "member", f"{i} {new[1:]}")


# --------------------------------------------------------------------------
# 3. other ways of computing the same
# --------------------------------------------------------------------------

def turned(c: Config, rng) -> Config:
    """The same configuration turned round, perhaps reflected, with other numbers for the inner vertices."""
    s, turn = rng.randrange(c.r), rng.choice((1, -1))
    inner = list(range(c.r + 1, c.n + 1))
    to = {i: (turn * i + s) % c.r + 1 for i in range(1, c.r + 1)} | dict(zip(inner, rng.sample(inner, len(inner))))
    adj = [()] * (c.n + 1)
    for v in range(1, c.n + 1):
        row = [to[y] for y in c.adj[v]][::turn]
        adj[to[v]] = tuple(row)
    return replace(c, adj=adj)


def second_ways(rows, cfgs, rng) -> None:
    # the rounds, with the step of src/check_merge_walk.py
    n = 0
    for x in rows:
        i = int(x["configuration"])
        if not x["merge"] or int(x["ring"]) > 11 and i not in (107, 396):
            continue
        extends, merge = Extension(cfgs[i - 1]), merge_of(x["merge"])
        left, k = {w for w in constant_words(int(x["ring"]), merge) if not extends(w)}, 0
        stuck = len(left)
        while True:
            now = {w for w in left if one_kempe_step(w, lambda v: extends(v) or (
                standard(v) not in left and all(len({v[y - 1] for y in b}) == 1 for b in merge)))}
            if not now:
                break
            left, k = left - now, k + 1
        need([stuck, len(left), k] == [int(x[y]) for y in ("not_extending", "left_over", "rounds")], "test", f"rounds {i}")
        need(left_after_steps(cfgs[i - 1], merge)[2] == len(left), "test", f"left over {i}")
        n += 1
    print(f"what single Kempe steps leave over: {n} merges with another program", flush=True)
    # extensions
    n = 0
    for member, row, merge in ((member_e, "6P", 1), (member_f, "66P", 1), (member_g, "66P", 1)):
        case = member(row_of(row))
        extends = Extension(case.m.c)
        for w in constant_words(case.m.r, [case.B]):
            need(complete_with(case.m, w) == extends(w), "test", f"extension of {w}")
            n += 1
    print(f"extension: {n} words with another program")
    # configurations that are the same
    codes = {shape(c) for c in cfgs}
    need(len(codes) == len(cfgs) == 633, "test", f"{len(codes)} shapes")
    for c in rng.sample(cfgs, 60):
        d = turned(c, rng)
        need(shape(d) == shape(c) and len(hubs_of(d)) == len(hubs_of(c)), "test", f"{c.index} turned")
    print("the 633 configurations are different from each other; 60 of them turned or reflected are recognised")


def main() -> int:
    rng = random.Random(11)

    def section(name: str, run) -> None:
        before = sum(SEEN.values())
        run()
        print(f"{name}: {sum(SEEN.values()) - before} refusals, all as expected", flush=True)

    try:
        cfgs, files, rows = parse(), read_files(), read_hubs()
        found = {i: check_proof(cfgs[i - 1], files[i]) for i in MEMBERS}
        section("files", lambda: [damage_proof(cfgs, p, check_proof) for p in files.values()])
        section(HUBS.name, lambda: damage_table(rows, cfgs))
        section("draft", lambda: damage_draft(found, rows, cfgs))
        section("formulas", damage_formulas)
        section("functions and members", lambda: damage_functions(cfgs))
        second_ways(rows, cfgs, rng)
    except Rejected as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print("ok")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
