"""Second ways and damage tests for src/check_even_fans.py. The draft is L017.

Usage:
  python -m src.test_even_fans [kmax]        second ways for even k from 8 to kmax, default 12 (about two minutes in all; 14 takes
                                             about a minute more)
  python -m src.test_even_fans damage N      only the damage test, with N changes of each kind (default 20; 40 takes some minutes)

1. Second ways. (a) The merge of Lemma 2 with its two added edges is drawable and safe by the tests used for L012 and L013, and it is
   the one that the page docs/fan-n3.html of github.com/jepatti/four-color draws for the same k. (The page itself is not read here:
   page_merge below repeats by hand what its script does.) (b) The plain statement of Theorem T, without the rules: for every
   family and its split every pattern has a single block whose swap gives a word that extends or lies in a family of lower
   level. "Extends" is that of src/check_odd_fans.py; patterns are made from divisions of the arcs of one type that do not cross.
   (c) results/even_fans/cases.txt line by line, as a reader would go through it. Whether lines are missing is not seen here,
   but by src/check_even_fans.py. (d) The table FANS against the tables of L012 and L013.
2. Damage. False changes of the program, of the tables of the draft and of cases.txt must be refused; a program error is no refusal.
"""
from __future__ import annotations

import random
import re
import sys
import time
import types
from functools import lru_cache
from itertools import product
from pathlib import Path

from . import check_even_fans as even
from .check_added_edges import check_drawable
from .check_fans import fan
from .check_odd_fans import cells, extends
from .merge_walk import Rejected as RejectedThere
from .stage3_small_identities import partition_is_safe
from .test_odd_fans import second_arcs, second_patterns

ROOT = Path(__file__).resolve().parent.parent
PER_KIND = 20
SEEN: dict[str, int] = {}                           # reasons of the refusals


# --------------------------------------------------------------------------
# second ways
# --------------------------------------------------------------------------

def page_merge(degree: int) -> tuple[set[int], int]:
    """What the script of the page does for an odd degree >= 11 of the hub (commit c7883e4, MIT licence, Copyright (c) 2026 Jeff Patti),
    written anew: of the places 0, ..., degree - 3 along the fives those merged with the hub, and the one merged with the
    neighbour of the hub that follows the last place."""
    last = degree - 3
    return {0} | {p for p in range(3, last - 2) if p % 2}, last - 1


def check_merge(k: int) -> None:
    """Ring numbers: p, q, t, x0, ..., xk are 1, 2, 3, 4, ..., k + 4."""
    merge, edges = ((1, k + 3), (4, *range(7, k + 2, 2))), ((1, 4), (2, 4))
    check_drawable(k + 4, merge, edges)
    if not partition_is_safe(fan(k), [[x - 1 for x in b] for b in merge]):
        raise even.Rejected(f"second way: k = {k}: the merge is not safe")
    hub, pair = page_merge(k + 3)
    even.need({x - 4 for x in merge[1]} == hub and merge[0] == (1, pair + 4), "second way", f"k = {k}: the merge of the page")


def form(w: str) -> tuple[str, str] | None:
    """Front and label set of a normal word p q t x0 ... xk, with the colour of x3 named a and the others in the order of the front."""
    k = len(w) - 4
    if len({w[i] for i in range(6, k + 1, 2)}) > 1:
        return None
    front = w[k + 1:] + w[:6]
    name = {w[6]: "a"}
    for c in front + "abcd":                        # last the colours that the front does not use
        if c not in name:
            name[c] = "abcd"[len(name)]
    return "".join(name[c] for c in front), "".join(sorted({name[w[i]] for i in range(7, k, 2)}))


def word(k: int, front: str, labels, a: str = "a") -> str:
    return front[3:] + a + "".join(e + a for e in labels) + front[:3]


def second_way(k: int, rows) -> tuple[int, int]:
    """Theorem T for one k without the rules."""
    m, level, words, count = k // 2 - 3, {}, 0, 0
    families = [(r["front"], P, lev, r["pair"]) for r in rows for P, lev in r["labels"].items()]
    for front, P, lev, _ in families:
        if len(P) <= m:                             # reflect the word itself, not the front
            w = word(k, front, (P * m)[:m])
            for u in (w, w[2::-1] + w[:2:-1]):
                even.need(level.setdefault(form(u), lev) == lev, "second way", "two levels", front, P)
    for front, P, lev, pair in families:
        rest = "".join(c for c in "bcd" if c != pair[1])
        turn = str.maketrans(pair + rest, pair[::-1] + rest[::-1])
        for labels in product(P, repeat=m):
            if set(labels) != set(P):
                continue
            w = word(k, front, labels)
            words += 1
            arcs = second_arcs(w, f"{pair} | {rest}")

            @lru_cache(maxsize=None)
            def good(block) -> bool:
                u = list(w)
                for i in block:
                    for y in arcs[i]:
                        u[y] = w[y].translate(turn)
                u = "".join(u)
                return extends(u) or level.get(form(u), lev) < lev

            for one, two in second_patterns(len(arcs)):
                count += 1
                even.need(any(len(blocks) > 1 and any(good(tuple(b)) for b in blocks) for blocks in (one, two)), "second way",
                          f"k = {k}: {w}, split {pair} | {rest}: a pattern without a good block")
    extends.cache_clear()
    return words, count


def end_colours(hub: str, first: str, x: str, last: str) -> str:
    """The left set (first = t, x = x0 x1 x2, last = x3) or the right one (first = p, x = y0 y1 y2, last = x_(k-3))."""
    out = {w for u, v, w in product("abcd", repeat=3) if hub not in (u, v, w) and u != v != w
           and u not in (first, x[0], x[1]) and v not in (x[1], x[2]) and w not in (x[2], last)}
    return "".join(sorted(out))


def new_label_sets(row, inside: str, block: str) -> set[str]:
    """Every label set that can arise, for some number of labels: if labels are exchanged, each colour of their type may stay, change, or do both."""
    pair = row["pair"]
    rest = "".join(c for c in "bcd" if c not in pair)
    if "all the tail" in block:
        return {"a"}
    out = set()
    for P in row["labels"]:
        if "labels" not in block:
            out.add(P)
            continue
        even.need(not set(inside) & set(pair), "reader", "labels in a block of the type with a", block)
        ways = [[c] if c not in rest else [c, rest, rest[1 - rest.index(c)]] for c in P]
        for some in product(*ways):
            if "(+ labels)" in block or some != tuple(P):
                out.add("".join(sorted(set("".join(some)))))
    return out


def read_cases(cases: str, rows) -> tuple[int, int]:
    """Each line on its own: block -> new front, reasons, renamings, label sets, levels. Returns the number of lines and of renamings."""
    names, lines, moved, row, at_cells = ["y2", "y1", "y0", "p", "q", "t", "x0", "x1", "x2"], 0, 0, None, False
    for ln in cases.splitlines():
        if not ln.strip() or ln.startswith("# "):
            continue
        if ln[0] == "#":
            at_cells = ln.startswith("#cells")
            row = None if at_cells else rows[int(ln[1:].split()[0]) - 1]
            continue
        lines += 1
        parts = ln.split(" : ")
        if at_cells:
            block, new, before = "", parts[0].replace(" ", ""), set(even.ALLP)
        else:
            block, new = parts[2].split(" -> ")
            new, source = new.replace(" ", ""), row["front"]
            pair = row["pair"] + "".join(c for c in "bcd" if c not in row["pair"])
            turn = str.maketrans(pair, pair[1] + pair[0] + pair[3] + pair[2])
            inside = (re.findall(r"\{(.*?)\}", block) or [""])[0].split()
            even.need(new == "".join(c.translate(turn) if n in inside else c for n, c in zip(names, source)), "reader", "the new front", ln)
            old = "".join(c for n, c in zip(names, source) if n in inside)
            even.need(len({c in row["pair"] for c in old}) <= 1, "reader", "a block of two types", ln)
            before = new_label_sets(row, old, block) if "+ T" not in block else set()
        whole, run = "all the tail" in block, "+ T" in block
        beta = row["pair"][1] if row else ""
        first, last = (beta if whole or run else "a"), (beta if whole else "a")
        used = []
        for result in parts[-1].split("; "):
            what, _, sets = result.partition(" for ")
            sets = sets.split(", ") if sets else sorted(before)
            used += sets
            if what[0] in "ABR":
                hub = sets[0] if what[0] == "B" else "a"
                even.need(len(hub) == 1, "reader", "the hub", ln)
                right, left = end_colours(hub, new[3], new[2::-1], last), end_colours(hub, new[5], new[6:], first)
                even.need(what == f"{what[0]}[{right}|{left}]" and hub not in new[3:6] and right and left, "reader", "the two sets", ln)
                if what[0] == "A":
                    even.need(len(set(right + left)) > 1 or all(right in P for P in sets), "reader", "Lemma A", ln)
                elif what[0] == "B":
                    even.need(len(set(right + left)) > 1 and all(P == hub for P in sets), "reader", "Lemma B", ln)
                else:
                    ells = set("".join(row["labels"])) - set(row["pair"])
                    even.need(run and ells <= set(left) and set(right) - {beta}, "reader", "Lemma R", ln)
                continue
            moved += 1
            no, how = re.fullmatch(r"#(\d+) \[(.*)\]", what).groups()
            goal, seq = rows[int(no) - 1], new
            colour = {c: c for c in "abcd"}
            for step in how.split(", "):
                if step == "mirror":
                    seq = seq[::-1]
                elif step != "as is":
                    ring = step.split("->") if "<->" not in step else step.split("<->") + [step[0]]
                    colour.update(zip(ring, ring[1:]))
            even.need(sorted(colour.values()) == list("abcd") and "".join(colour[c] for c in seq) == goal["front"], "reader", "the renaming", ln)
            to = [goal["labels"].get("".join(sorted(colour[c] for c in P))) for P in sets]
            even.need(None not in to, "reader", "the label sets", ln)
            if row:
                top = max(row["labels"].values())
                even.need(all(lev < top for lev in to), "reader", "the levels", ln)
        even.need(sorted(used) == sorted(before), "reader", "the label sets of the new word", ln, sorted(before))
    return lines, moved


def check_fans_table(text: str) -> None:
    """The counts of 24 and 567 stand in the tables of L012 and L013."""
    def row(note: str, mark: str, start: str) -> list[str]:
        there = even.between((ROOT / "notes" / note).read_text(encoding="utf-8"), mark).splitlines()
        return next(cells(ln) for ln in there if ln.startswith(start))
    want = {"4": ["24", *row("draft-L012-added-edges.md", "TABLE", "| 24 |")[-2:]],
            "6": ["567", *row("draft-L013-fans.md", "LISTS", "| 567 |")[-2:]],
            "3, 5, 7, …": ["2, 324, 622", "–", "–"], "8, 10, 12, …": ["633", "–", "–"]}
    got = {c[0]: [c[1], *c[-2:]] for c in map(cells, even.between(text, "FANS").splitlines()[2:])}
    even.need(got == want, "fans", got)


# --------------------------------------------------------------------------
# damage
# --------------------------------------------------------------------------

# (old, new) in src/check_even_fans.py; each makes a statement of the proofs false
PROGRAM = [
    ("keep_n = [(v[k], 0), (v[k], x(k - 1))]", "keep_n = [(v[k], 0), (v[k], x(k))]"),                  # Lemma 2: x_k for x_(k-1)
    ("odd = list(range(3, k - 2, 2))\n", "odd = list(range(3, k, 2))\n"),                               # Lemma 2: x_(k-1) in M too
    ("gone = {v[i] for i in range(2, k - 1, 2)} | {v[k - 1]}", "gone = {v[i] for i in range(2, k - 1, 2)}"),  # Lemma 2: v_(k-1) forgotten
    ("return len(r | l) >= 2 or (r == l and next(iter(r)) in {w[i] for i in label_places(k)})", "return True"),   # Lemma A
    ("return any(x != y for x in r for y in l)", "return True"),                                       # Lemma B
    ("return ell in l and bool(r - {be})", "return ell in l"),                                         # Lemma R: right set only beta
    ("return ell in l and bool(r - {be})", "return bool(r - {be})"),                                   # Lemma R: l not in the left set
    ("need(blk[e] == blk[(f - 1) % n], ", "need(blk[e] == blk[(f + 1) % n], "),                         # (P4): another arc
    ("need(where[g][1] < lev, ", "need(where[g][1] < lev - 1, "),                                       # the levels
]


def refusal(run, what: str) -> str:
    try:
        run()
    except Exception as err:
        if type(err).__name__ != "Rejected":        # not even.Rejected: a changed copy of the program has a class of its own
            raise
        reason = str(err).split(":")[0]
        SEEN[reason] = SEEN.get(reason, 0) + 1
        return reason
    raise even.Rejected(f"test: accepted: {what}")


def short_check(mod, text: str, cases: str) -> None:
    """The steps of check, with the rows for k = 8 and 10 before those for k = 12."""
    rules, rows, where = mod.table(text)
    mod.check_rows(rules, rows, where, 8)
    mod.check_rows(rules, rows, where, 10)
    mod.check_without_k(rules, rows, where)
    mod.check_reducer(text, where)
    C = {}
    mod.check_rows(rules, rows, where, 12, C)
    mod.check_results(rows, where, C, cases)
    mod.check_examples(text, rows, C)


def damage_program(text: str, cases: str) -> int:
    source = Path(even.__file__).read_text(encoding="utf-8")
    for old, new in PROGRAM:
        even.need(source.count(old) == 1, "test", f"not once in the program: {old!r}")
        copy = types.ModuleType("changed")
        copy.__file__ = even.__file__
        exec(compile(source.replace(old, new), "changed", "exec"), copy.__dict__)

        def run():
            copy.check_contraction(8)
            copy.check_block_facts(8)
            copy.check_lemmas()
            short_check(copy, text, cases)
        refusal(run, f"{old!r} -> {new!r}")
    return len(PROGRAM)


class Changes:
    """Random false changes of one line of the draft; each method gives (number of the line, new line) or None."""

    def __init__(self, text: str, pick: random.Random):
        self.lines, self.pick = text.splitlines(), pick
        at = lambda word: next(i for i, ln in enumerate(self.lines) if ln.startswith(f"<!-- {word}"))
        part = lambda name, form_: [i for i in range(at("BEGIN " + name), at("END " + name)) if re.match(form_, self.lines[i])]
        self.rows, self.rules = part("ROWS", r"\| \d+ \|"), part("RULES", r"R\d+:")
        self.cells, self.sets = part("CELLS", r"\| [bd] [bcd] [bcd] \|"), part("SETS", r"\| [bd] ")
        self.examples = part("EXAMPLES", ".*`[abcd]{3} [abcd]{3} [abcd]{3}`")

    def field(self, i: int, j: int, change):
        part = self.lines[i].replace("\\|", "/").split("|")
        old, part[j] = part[j], change(part[j])
        return None if part[j] == old else (i, "|".join(part).replace("/", "\\|"))

    def front(self):
        def change(s):
            j = self.pick.choice([j for j, c in enumerate(s) if c in "abcd"])
            return s[:j] + self.pick.choice("abcd") + s[j + 1:]
        return self.field(self.pick.choice(self.rows), 2, change)

    def level(self):
        def change(s):
            part = s.split()
            j = self.pick.randrange(len(part))
            part[j] = f"{part[j].split(':')[0]}:{self.pick.randrange(1, 22)}"
            return f" {' '.join(part)} "
        return self.field(self.pick.choice(self.rows), 3, change)

    def label_set_left_out(self):
        def change(s):
            part = s.split()
            part.pop(self.pick.randrange(len(part)))
            return f" {' '.join(part)} " if part else s
        return self.field(self.pick.choice(self.rows), 3, change)

    def split(self):
        return self.field(self.pick.choice(self.rows), 4, lambda s: f" {self.pick.choice(['ab / cd', 'ac / bd', 'ad / bc'])} ")

    def rule_of_a_row(self):
        return self.field(self.pick.choice(self.rows), 5, lambda s: f" {self.pick.randrange(1, len(self.rules) + 1)} ")

    def last_column(self):
        def change(s):
            old = self.pick.choice(re.findall(r"\bE\b|\b\d+\b", s))
            return re.sub(rf"\b{old}\b", self.pick.choice(["E", str(self.pick.randrange(1, len(self.rows) + 1))]), s, count=1)
        return self.field(self.pick.choice(self.rows), 6, change)

    def swap(self, i: int, found: list, new: str):
        m = self.pick.choice(found)
        line = self.lines[i][:m.start(1)] + new + self.lines[i][m.end(1):]
        return None if line == self.lines[i] else (i, line)

    def answer_of_a_rule(self):
        i = self.pick.choice(self.rules)
        return self.swap(i, list(re.finditer(r"-> (y0|y1|y2|p|q|t|x0|x1|x2|L)\b", self.lines[i])), self.pick.choice(even.FV + ["L"]))

    def edge_of_a_rule(self):
        i = self.pick.choice(self.rules)
        return self.swap(i, list(re.finditer(r"(\b\w\w?\|\w\w?\b)", self.lines[i])), self.pick.choice([e for e in even.EDGE if e != "T|"]))

    def cell(self):
        new = lambda s: self.pick.choice(["E", str(self.pick.randrange(1, len(self.rows) + 1)), s.strip().split(" (")[0], s.strip().split(",")[0]])
        return self.field(self.pick.choice(self.cells), self.pick.randrange(2, 8), lambda s: f" {new(s)} ")

    def sets_table(self):
        i = self.pick.choice(self.sets)
        return self.swap(i, list(re.finditer(r"(\{[bcd]\}|∅)", self.lines[i])), self.pick.choice(["{b}", "{c}", "{d}", "∅"]))

    def example(self):
        i = self.pick.choice(self.examples)
        m = self.pick.choice(list(re.finditer(r"`[abcd]{3} [abcd]{3} [abcd]{3}`", self.lines[i])))
        j = self.pick.choice([j for j in range(m.start(), m.end()) if self.lines[i][j] in "abcd"])
        line = self.lines[i][:j] + self.pick.choice("abcd") + self.lines[i][j + 1:]
        return None if line == self.lines[i] else (i, line)


KINDS = ("front", "level", "label_set_left_out", "split", "rule_of_a_row", "last_column", "answer_of_a_rule", "edge_of_a_rule", "cell",
         "sets_table", "example")
MATHS = ("rows", "without k", "Theorem L", "words", "table", "rule", "cells", "sets")


def changed_case(lines: list[str], pick: random.Random):
    """A false change of one line of cases.txt: a partner, a block, the new front, a label set, a row, a reason or a renaming."""
    i = pick.choice([j for j, ln in enumerate(lines) if ln.startswith("  ")])
    part = lines[i].split(" : ")
    kind = pick.choice(("partner", "partner left out", "block", "new front", "label set", "row", "reason", "renaming"))
    res = part[-1]

    def one(pattern: str, new: str) -> None:
        nonlocal res
        found = list(re.finditer(pattern, res))
        if found:
            m = pick.choice(found)
            res = res[:m.start()] + new + res[m.end():]

    if kind.startswith("partner") and len(part) == 4:
        some = part[1].split(", ")
        j = pick.randrange(len(some))
        if kind == "partner":
            some[j] = pick.choice([*even.EDGE, "tail"])
        elif len(some) > 1:
            some.pop(j)
        part[1] = ", ".join(some)
    elif kind in ("block", "new front") and len(part) == 4:
        block, new = part[2].split(" -> ")
        if kind == "block":
            m = re.search(r"\{(.*?)\}", block)
            if m:
                block = block.replace(m[0], "{" + " ".join(v for v in even.FV if (v in m[1].split()) != (v == pick.choice(even.FV))) + "}")
        else:
            j = pick.choice([j for j, c in enumerate(new) if c in "abcd"])
            new = new[:j] + pick.choice("abcd") + new[j + 1:]
        part[2] = f"{block} -> {new}"
    elif kind == "label set":
        one(r"(?<= )[bcd]+(?=[,;]|$)", pick.choice(even.ALLP))
    elif kind == "row":
        one(r"#\d+", f"#{pick.randrange(1, 114)}")
    elif kind == "reason":
        one(r"[ABR]\[\w+\|\w+\]", f"{pick.choice('ABR')}[{pick.choice(even.ALLP)}|{pick.choice(even.ALLP)}]")
    elif kind == "renaming":
        one(r"(?<=\d \[)[^\]]+", pick.choice([f"{m}{r}".strip(", ") or "as is" for m in ("", "mirror, ")
                                            for r in ("", "b<->c", "b<->d", "c<->d", "b->c->d->b", "b->d->c->b")]))
    part[-1] = res
    new = " : ".join(part)
    same = lambda ln: [sorted(re.split("[,;] ", x)) for x in ln.split(" : ")]
    return None if same(new) == same(lines[i]) else (i, new)


def damage(text: str, cases: str, per_kind: int) -> tuple[int, int]:
    """Returns how many changes were refused, and how many of them already by the tests of Theorems L and T alone."""
    pick, total, maths = random.Random(17), 0, 0
    made = Changes(text, pick)
    for kind in KINDS:
        seen, before = set(), dict(SEEN)
        while len(seen) < per_kind:
            change = getattr(made, kind)()
            if change is None or change in seen:
                continue
            seen.add(change)
            i, line = change
            new = "\n".join(made.lines[:i] + [line] + made.lines[i + 1:]) + "\n"
            maths += refusal(lambda: short_check(even, new, cases), f"{kind}: {line}") in MATHS
        total += len(seen)
        print(f"  {kind}: {len(seen)} refused: {', '.join(f'{x} {n - before.get(x, 0)}' for x, n in SEEN.items() if n > before.get(x, 0))}", flush=True)
    rules, rows, where = even.table(text)
    C, lines, seen = {}, cases.splitlines(), set()
    even.check_rows(rules, rows, where, 12, C)
    while len(seen) < 10 * per_kind:
        change = changed_case(lines, pick)
        if change is None or change in seen:
            continue
        seen.add(change)
        i, line = change
        refusal(lambda: even.check_results(rows, where, C, "\n".join(lines[:i] + [line] + lines[i + 1:])), f"cases.txt: {line}")
    print(f"  cases.txt: {len(seen)} refused")
    return total + len(seen), maths


# --------------------------------------------------------------------------

def main(args: list[str]) -> int:
    only = args[:1] == ["damage"]
    args = args[only:]
    if len(args) > 1 or args and not args[0].isdigit() or only and not args or args and not only and int(args[0]) < 8:
        print(__doc__)
        return 2
    t = time.time()
    try:
        text, cases = even.DRAFT.read_text(encoding="utf-8"), even.CASES.read_text(encoding="utf-8")
        rules, rows, where = even.table(text)
        if not only:
            for k in range(8, (int(args[0]) if args else 12) + 1, 2):
                check_merge(k)
                words, count = second_way(k, rows)
                print(f"k = {k}: merge safe, the merge of the page; {words} words, {count} patterns, each with a good block; "
                      f"{time.time() - t:.0f} s", flush=True)
            lines, moved = read_cases(cases, rows)
            check_fans_table(text)
            print(f"cases.txt read in a second way: {lines} lines, {moved} times a row with its renaming; {time.time() - t:.0f} s", flush=True)
        short_check(even, text, cases)
        n = damage_program(text, cases)
        print(f"{n} false changes of the program refused; {time.time() - t:.0f} s", flush=True)
        total, maths = damage(text, cases, int(args[0]) if only else PER_KIND)
        print(f"{total} false changes of the draft and of cases.txt refused, {maths} of them by the tests of Theorems L and T alone; "
              f"{time.time() - t:.0f} s")
        if not args:
            for s in (f"{n} false changes of the program", f"{total} false changes of the tables", f"{maths} of them are refused by"):
                even.need(s in " ".join(text.split()), "test", f"the draft does not say: {s}")
    except (even.Rejected, RejectedThere) as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
