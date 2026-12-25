"""Damage tests for check_case_tables: the files in results/case_tables/ and the tables of the draft L014.

Usage: python -m src.test_case_tables     (about a minute and a half; exit code 0 if every damage is refused for an expected reason)

1. Files: every entry of every file with a proof, and of 11 and 33, is changed, one at a time (for the other candidates a
   fifth of the changes): the head, the lists of neighbours, the paths, the lines of
   "words that extend", and in the steps every word, split, condition, swap, colouring and reference; lines are left out,
   exchanged and doubled; the list "by symmetry" and all counts. Where a change gives another right line (a colouring that
   fits as well, a swap that gives a word that is settled too), `right` shows this with a program of its own, which goes
   through patterns by colouring arcs and not with the functions of the checker.
2. The draft: every line of the tables and of the printed files, and the sentences with numbers.
3. A second way for all files: every step again with that other program, and no allowed word is left.
Do not run with python -O.
"""
from __future__ import annotations

import random
import re
import sys
import time
from collections import Counter

from . import check_case_tables as case
from .check_case_tables import CANDIDATES, DRAFT, FOLDER, PRINTED, RESULTS
from .merge_walk import Rejected, need
from .rsst_format import parse

SHARE = 0.2                 # of the changes to the files of candidates that are tried, drawn at random with a fixed seed
WHOLE = RESULTS + (11, 33)  # the files that get all changes
SEEN: Counter = Counter()
RIGHT: Counter = Counter()


def refused(run, reasons: set[str], what: str, right=None) -> None:
    """run() must be refused for one of the reasons; if it is not, right() has to show that nothing is wrong."""
    try:
        run()
    except Rejected as err:
        need(err.reason in reasons, "test", f"{what}: refused because of {err}, expected {sorted(reasons)}")
        SEEN[err.reason] += 1
        return
    need(right is not None and right(), "test", f"{what}: not refused")
    RIGHT[what.split(": ")[1]] += 1


# --------------------------------------------------------------------------
# a second program for the steps
# --------------------------------------------------------------------------

def canon(w: str) -> str:
    names: dict[str, str] = {}
    return "".join(names.setdefault(x, "abcde"[len(names)]) for x in w)


def noncrossing(n: int):
    """All ways to put the arcs 0, ..., n-1 into classes that do not cross, as lists of labels, with arcs that follow each
    other in different classes, and such that the classes of the even and of the odd arcs are together n/2 + 1: these are
    the patterns."""
    def grow(done: list[int]):
        i = len(done)
        if i == n:
            if n < 2 or len(set(done)) == n // 2 + 1:
                yield tuple(done)
            return
        for x in range(max(done, default=-1) + 2):
            if x in done and (i - done.index(x)) % 2:
                continue
            last = max((j for j in range(i) if done[j] == x), default=None)
            # nothing between the last member and i may go back before it
            if last is not None and set(done[last + 1:]) & set(done[:last]):
                continue
            yield from grow(done + [x])
    yield from grow([])


PATTERNS: dict[int, list] = {}


def new_words(w: str, split: str, lines) -> list[tuple[int, str]]:
    """(line used, new word) for every pattern. lines: condition and the p of the D(p)."""
    pair = {}
    for part in split.replace(" ", "").split("|"):
        pair[part[0]], pair[part[1]] = part[1], part[0]
    r = len(w)
    kind = [w[p] in split[:2] for p in range(r)]
    cuts = [p for p in range(r) if kind[p] != kind[p - 1]]
    arc = [sum(c <= p for c in cuts) - 1 for p in range(r)]
    arc = [len(cuts) - 1 if a < 0 else a for a in arc] if cuts else [0] * r
    n = len(cuts)
    out = []
    for labels in PATTERNS.setdefault(n, list(noncrossing(n)) if n else [(0,)]):
        block = [labels[a] for a in arc]

        def true(condition: str) -> bool:
            if condition in ("always", "otherwise"):
                return True
            for x in condition.split(" and "):
                p, sign, q = x.split(" ")
                same = block[int(p) - 1] == block[int(q) - 1] if q.isdigit() else w[int(p) - 1] == q
                if same != (sign in "~="):
                    return False
            return True

        i = next(i for i, x in enumerate(lines) if true(x[0]))
        moved = {block[p - 1] for p in lines[i][1]}
        out.append((i, "".join(pair[x] if block[p] in moved else x for p, x in enumerate(w))))
    return out


class Again:
    """One file with the second program."""

    def __init__(self, c, t):
        self.c, self.t = c, t
        self.inner = range(c.r + 1, c.n + 1)
        self.turns = [tuple(range(1, c.r + 1))] + t.symmetries

    def fits(self, w: str, inside: str) -> bool:
        col = {**{p: x for p, x in enumerate(w, 1)}, **dict(zip(self.inner, inside))}
        return len(inside) == len(self.inner) and all(col[v] != col[y] for v in self.inner for y in self.c.adj[v])

    def closed(self, w: str) -> set[str]:
        return {canon("".join(w[i - 1] for i in s)) for s in self.turns}

    def step(self, number: int, st) -> bool:
        """The step is right, and nothing in it is without use, if the steps before it are."""
        used = [set() for _ in st.lines]
        for w in st.words:
            for i, v in new_words(w, st.split, st.lines):
                good = set()
                for kind, names in st.lines[i][2]:
                    if kind == "E":
                        good |= {names[0]} if self.fits(v, names[0]) else set()
                    else:
                        good |= {n for n in names if 0 < n < number and
                                 any(self.closed(u) & self.closed(v) for u in self.t.steps[n - 1].words)}
                if not good:
                    return False
                used[i] |= good
        return all(u == {x for _, names in ln[2] for x in names} for u, ln in zip(used, st.lines))

    def line_right(self, line: str) -> bool:
        """The condition of a line "words that extend" holds exactly for the allowed words, in each way to name c and d,
        that its colours fit."""
        inside, conditions = re.fullmatch(LINE_E, line).groups()
        p, q = self.t.names
        for w in self.allowed():
            for a in RENAMINGS:
                v = "".join(a[ord(x) - 97] for x in w)
                if v[p - 1] + v[q - 1] == "ab":
                    says = all((v[int(n) - 1] in xs.split(", ")) == (sign == "=")
                               for n, sign, xs in (x.split(" ", 2) for x in conditions.split("; ")))
                    if says != self.fits(v, inside):
                        return False
        return True

    def allowed(self) -> list[str]:
        """The words that are constant on the blocks and have two colours at every added edge, one for each naming."""
        out, r = [], self.c.r

        def grow(w: str):
            if len(w) == r:
                if w[0] != w[-1] and all(len({w[x - 1] for x in b}) == 1 for b in self.t.merge) and all(
                        w[x - 1] != w[y - 1] for x, y in self.t.edges):
                    out.append(w)
                return
            for x in "abcd"[:len(set(w)) + 1]:
                if not w or x != w[-1]:
                    grow(w + x)
        grow("")
        return out

    def all_settled(self) -> int:
        """Every step; and every allowed word fits a line or is in a step, up to a symmetry. Returns the number of words."""
        for n, st in enumerate(self.t.steps, 1):
            need(self.step(n, st), "second way", f"{self.t.index}, step {n}")
        inside = [ln.split()[1] for ln in self.t.sections.get("words that extend", [])]
        done = set().union(*(self.closed(w) for st in self.t.steps for w in st.words))
        words = self.allowed()
        for w in words:
            need(canon(w) in done or any(self.fits("".join(a[ord(x) - 97] for x in v), e) for v in self.closed(w)
                                         for e in inside for a in RENAMINGS), "second way", f"{self.t.index}: {w} is left")
        return len(words)


LINE_E = r"E ([abcd]+)  if (.*)"
RENAMINGS = [a + b + c + d for a in "abcd" for b in "abcd" for c in "abcd" for d in "abcd" if len({a, b, c, d}) == 4]


# --------------------------------------------------------------------------
# 1. files
# --------------------------------------------------------------------------

STEP = {"result", "not needed", "count", "words", "by symmetry", "word", "format"}


def damage_file(c, text: str, rng) -> None:
    lines = text.rstrip("\n").split("\n")
    t = case.read_table(text)
    r = c.r

    def check(new_lines) -> None:
        case.check_table(c, case.read_table("\n".join(new_lines)))

    def bad(i: int, new, reasons, what, right=None) -> None:
        """Line i becomes `new`; a list of lines may be put in its place."""
        put = new if isinstance(new, list) else [new]
        need(put != [lines[i]], "test", f"{what}: nothing changed in {lines[i]}")
        if t.index not in WHOLE and rng.random() > SHARE:
            return
        refused(lambda: check(lines[:i] + put + lines[i + 1:]), reasons, f"{t.index}: {what}: {lines[i]!r} -> {new!r}", right)

    check(lines)
    at = {name: next((i for i, x in enumerate(lines) if x.startswith(name)), None) for name in case.SECTIONS}
    order = [n for n in case.SECTIONS if at[n] is not None]
    part = {n: range(at[n] + 1, at[order[k + 1]] if k + 1 < len(order) else len(lines)) for k, n in enumerate(order)}
    other = lambda x, letters="abcd": rng.choice([y for y in letters if y != x])

    # the head
    bad(0, f"configuration {t.index % 633 + 1}", {"neighbours", "ring"}, "head")
    bad(1, f"ring {r + 1}", {"ring"}, "head")
    bad(2, "status " + ("candidate" if t.status == "proof" else "proof"), {"status"}, "head")
    first = t.merge[0]
    bad(3, lines[3].replace("{" + ", ".join(map(str, first)) + "}", "{" + ", ".join(map(str, first[1:])) + "}"),
        {"merge", "pairs", "words", "symmetry"}, "head")
    bad(4, "added edges " + ("1-2" if not t.edges else "none" if len(t.edges) == 1 else lines[4][12:].rpartition(", ")[0]),
        {"merge", "pairs", "words", "symmetry", "colouring", "condition (b)", "names", "result"}, "head")
    bad(5, "symmetries none" if t.symmetries else "symmetries (" + " ".join(str(x % r + 1) for x in range(1, r + 1)) + ")",
        {"symmetry", "words", "count", "result", "by symmetry", "not needed"}, "head")
    if t.symmetries:
        s = list(t.symmetries[0])
        s[0], s[1] = s[1], s[0]
        bad(5, lines[5].replace(" ".join(map(str, t.symmetries[0])), " ".join(map(str, s))), {"symmetry"}, "head")
    for n in order:
        refused(lambda: check([x for j, x in enumerate(lines) if j != at[n]]),
                {"format"}, f"{t.index}: heading {n}")

    # neighbours, paths, condition (b)
    for i in part["neighbours"]:
        v, _, ns = lines[i].partition(": ")
        ns = ns.split(" ")
        bad(i, f"{v}: " + " ".join([ns[1], ns[0], *ns[2:]]), {"neighbours"}, "neighbours")
        bad(i, f"{v}: " + " ".join(ns[:-1]), {"neighbours"}, "neighbours")
        bad(i, [], {"neighbours", "ring"}, "neighbours")
    for i in part["paths"]:
        words = {"pairs", "path", "missing", "format", "condition (b)"}
        bad(i, [], words, "paths")
        bad(i, [lines[i]] * 2, words, "paths")
        cell = [x.strip() for x in lines[i].strip("| ").split("|")]
        if "(C1)" in lines[i]:
            bad(i, re.sub(r"neighbour \d+", f"neighbour {r}", lines[i]), words, "paths")
            continue
        path = cell[1].split(", ")
        bad(i, lines[i].replace(cell[1], ", ".join(path[:1] + path[2:])), words, "paths")
        bad(i, lines[i].replace(cell[1], ", ".join([path[0], path[0], *path[2:]])), words, "paths")
        side = cell[2].split("; ")
        bad(i, lines[i].replace(f"| {cell[2]} |", f"| {side[0]}; {side[0]} |"), words, "paths")
        bad(i, lines[i].replace(f"| {cell[2]} |", f"| {side[0]} |"), words, "paths")
        bad(i, lines[i].replace(f"| {cell[2]} |", f"| {side[0]}, {path[1]}; {side[1]} |"), words, "paths")
        bad(i, lines[i].replace("(C4)", "(C3)") if "(C4)" in lines[i] else lines[i].replace("(C3)", "(C4)"), words, "paths")
        need("; " in cell[2], "test", lines[i])
    for i in part.get("condition (b)", []):
        bad(i, [], {"condition (b)", "pairs"}, "condition (b)")
        bad(i, lines[i].rpartition(": ")[0] + f": {c.n + 1}", {"condition (b)", "format"}, "condition (b)")

    # words that extend
    def still(new_line: str, i: int):
        """The changed line is right, and no allowed word is left over, by the second program."""
        def run() -> bool:
            again = Again(c, case.read_table("\n".join(lines[:i] + [new_line] + lines[i + 1:])))
            return again.line_right(new_line) and again.all_settled() > 0
        return run

    for i in part.get("words that extend", []):
        inside, conditions = re.fullmatch(LINE_E, lines[i]).groups()
        for k, x in enumerate(inside):
            new = f"E {inside[:k] + other(x) + inside[k + 1:]}  if {conditions}"
            bad(i, new, {"colouring"}, "extend, colour", still(new, i))
        parts = conditions.split("; ")
        for k, x in enumerate(parts):
            if len(parts) > 1:
                new = f"E {inside}  if " + "; ".join(parts[:k] + parts[k + 1:])
                bad(i, new, {"colouring"}, "extend, condition", still(new, i))
            new = f"E {inside}  if " + "; ".join(parts[:k] + [x[:-1] + other(x[-1])] + parts[k + 1:])
            bad(i, new, {"colouring"}, "extend, condition", still(new, i))
        bad(i, [], {"words"}, "extend, line")
        bad(i, [lines[i]] * 2, {"not needed"}, "extend, line")

    # steps
    number, step, k = 0, None, 0
    for i in part["steps"]:
        if m := re.fullmatch(r"( ?\d+\. )([abcd ]+)(  split )(.*)", lines[i]):
            number, k = number + 1, 0
            step = t.steps[number - 1]
            for w in step.words:
                for p in rng.sample(range(r), 3):
                    v = w[:p] + other(w[p]) + w[p + 1:]
                    bad(i, lines[i].replace(w, v), {"word", *STEP}, "step, word")
                rest = [x for x in step.words if x != w]
                if rest:
                    bad(i, lines[i].replace(m[2], " ".join(rest)), STEP, "step, word")
                bad(i, lines[i].replace(m[2], m[2] + " " + w), {"words"}, "step, word")
            for x in ("ab | cd", "ac | bd", "ad | bc"):
                if x != m[4]:
                    bad(i, m[1] + m[2] + m[3] + x, STEP, "step, split")
            bad(i, lines[i].replace(m[1], f"{number + 1:2}. "), {"format"}, "step, number")
            continue
        condition, places, result = re.fullmatch(r"    (\S.*?) {2,}(D.*?\)) {2,}(.*)", lines[i]).groups()
        line = lambda a=condition, b=places, d=result: f"    {a:<12} {b:<14} {d}"
        now, at_line = step, k

        def right(new_line: str):
            """The changed step is right by the second program, and so are all later ones."""
            def run() -> bool:
                u = case.read_table("\n".join(lines[:i] + [new_line] + lines[i + 1:]))
                again = Again(c, u)
                return all(again.step(n, s) for n, s in enumerate(u.steps, 1))
            return run

        if condition not in ("always", "otherwise"):
            flip = {"~": "≁", "≁": "~", "=": "≠", "≠": "="}
            j = re.search("[~≁=≠]", condition).start()
            p = int(condition.split(" ")[0])
            for x in (condition[:j] + flip[condition[j]] + condition[j + 1:], f"{p % r + 1}" + condition[len(str(p)):],
                      f"{(p - 2) % r + 1}" + condition[len(str(p)):]):
                if len({y for y in x.split(" ") if y.isdigit()}) + sum(y in "abcd" for y in x.split(" ")) == 2:
                    bad(i, line(a=x), STEP, "step, condition", right(line(a=x)))
            bad(i, line(a="otherwise"), {"format"}, "step, condition")
        else:
            bad(i, line(a="1 ~ 2"), {"format"}, "step, condition")
        ps = [int(x) for x in re.findall(r"\d+", places)]
        for q in {q for p in ps for q in (p % r + 1, (p - 2) % r + 1, (p + 2) % r + 1)} - set(ps):
            x = " ∪ ".join(f"D({y})" for y in [*ps[:-1], q])
            bad(i, line(b=x), STEP, "step, swap", right(line(b=x)))
        if len(ps) > 1:
            x = f"D({ps[0]})"
            bad(i, line(b=x), STEP, "step, swap", right(line(b=x)))
        bad(i, line(b=places + f" ∪ D({ps[0]})"), {"format"}, "step, swap")
        for m in re.finditer(r"E ([abcd]+)", result):
            for q, x in enumerate(m[1]):
                new = line(d=result[:m.start(1)] + m[1][:q] + other(x) + m[1][q + 1:] + result[m.end():])
                bad(i, new, STEP, "step, colouring", right(new))
        if m := re.search(r"step ([\d, ]+)", result):
            steps = m[1].split(", ")
            for q in range(len(steps)):
                rest = steps[:q] + steps[q + 1:]
                if rest:
                    bad(i, line(d=result.replace(m[0], "step " + ", ".join(rest))), {"result"}, "step, reference")
                if int(steps[q]) > 1 and str(int(steps[q]) - 1) not in steps:
                    bad(i, line(d=result.replace(m[0], "step " + ", ".join(steps[:q] + [str(int(steps[q]) - 1)] + steps[q + 1:]))),
                        {"result"}, "step, reference")
            bad(i, line(d=result.replace(m[0], m[0] + f", {number}")), {"earlier"}, "step, reference")
        if " or " in result:
            for x in result.split(" or "):
                bad(i, line(d=x), {"result"}, "step, one of two results")
        if len(now.lines) > 1:
            bad(i, [], STEP, "step, line")
            if at_line + 1 < len(now.lines) - 1:
                refused(lambda: check(lines[:i] + [lines[i + 1], lines[i]] + lines[i + 2:]), STEP,
                        f"{t.index}: step, two lines exchanged: {lines[i]}", right_exchange(c, lines, i))
        k += 1

    # by symmetry, count
    for i in part.get("by symmetry", []):
        head, _, words = lines[i].partition(": ")
        words = words.split(" ")
        for w in words:
            rest = [x for x in words if x != w]
            bad(i, f"{head}: {' '.join(rest)}" if rest else [], {"by symmetry"}, "by symmetry")
            bad(i, f"{head}: {' '.join(words + [w])}", {"by symmetry"}, "by symmetry")
        if head.startswith("step"):
            n = int(head.split(",")[0][5:])
            bad(i, lines[i].replace(f"step {n},", f"step {n % len(t.steps) + 1},", 1), {"by symmetry"}, "by symmetry")
        else:
            bad(i, lines[i].replace("extend", "step 1", 1), {"by symmetry"}, "by symmetry")
        bad(i, re.sub("read [^:]+", "read " + " ".join(map(str, range(1, r + 1))), lines[i]), {"by symmetry"}, "by symmetry")
    for i in part["count"]:
        for m in re.finditer(r"\d+", lines[i]):
            if not lines[i][:m.start()].endswith("L0") and lines[i][m.start() - 1] != "L":
                bad(i, lines[i][:m.start()] + str(int(m[0]) + 1) + lines[i][m.end():], {"count"}, "count")
        bad(i, [], {"count"}, "count")


def right_exchange(c, lines, i):
    def run() -> bool:
        u = case.read_table("\n".join(lines[:i] + [lines[i + 1], lines[i]] + lines[i + 2:]))
        again = Again(c, u)
        return all(again.step(n, s) for n, s in enumerate(u.steps, 1))
    return run


# --------------------------------------------------------------------------
# 2. the draft
# --------------------------------------------------------------------------

def damage_draft(draft: str, tables, found) -> None:
    run = lambda new: case.check_draft(new, tables, found)
    run(draft)
    for name in ["TABLES", "COUNTS"] + [f"FILE {i}" for i in PRINTED]:
        begin = draft.index(f"<!-- BEGIN {name} -->")
        end = draft.index(f"<!-- END {name} -->")
        block = draft[begin:end]
        for ln in case.marked(draft, name):
            digits = list(re.finditer(r"[\da]", ln))
            new = [ln[:m.start()] + ("b" if m[0] == "a" else str((int(m[0]) + 1) % 10)) + ln[m.end():] for m in digits] or [ln + " "]
            for x in new + [""]:
                changed = block.replace("\n" + ln + "\n", "\n" + x + "\n", 1)
                need(changed != block, "test", ln)
                refused(lambda: run(draft[:begin] + changed + draft[end:]), {"draft"}, f"{name}: {ln!r} -> {x!r}")
        refused(lambda: run(draft.replace(f"<!-- END {name} -->", "")), {"draft"}, f"mark {name}")
    for x in [*case.sentences(found), *case.RULES]:
        refused(lambda: run(re.sub(r"\s+".join(map(re.escape, x.split())), "", draft)), {"draft"}, f"sentence {x}")
    refused(lambda: run(draft + "\n`src/no_such_file.py`\n"), {"draft"}, "a file that does not exist")


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main() -> int:
    rng, start = random.Random(14), time.time()

    def section(name: str, run) -> None:
        before, also = sum(SEEN.values()), sum(RIGHT.values())
        run()
        print(f"{name}: {sum(SEEN.values()) - before} refusals, {sum(RIGHT.values()) - also} changes shown to be right; "
              f"{time.time() - start:.0f} s", flush=True)

    try:
        cfgs, tables, draft = parse(), case.read_folder(), DRAFT.read_text(encoding="utf-8")
        need([len(list(noncrossing(2 * n))) for n in range(1, 6)] == [1, 2, 5, 14, 42], "test", "patterns")
        words = sum(Again(cfgs[i - 1], t).all_settled() for i, t in tables.items())
        print(f"second way: {words} allowed words of {len(tables)} files are settled; {time.time() - start:.0f} s", flush=True)
        for i in RESULTS + CANDIDATES:
            text = (FOLDER / f"configuration-{i:03d}.txt").read_text(encoding="utf-8")
            section(str(i), lambda: damage_file(cfgs[i - 1], text, rng))
        section("draft", lambda: damage_draft(draft, tables, {i: case.check_table(cfgs[i - 1], t) for i, t in tables.items()}))
        said = f"`test_case_tables` makes {sum(SEEN.values()) + sum(RIGHT.values())} changes, of which {sum(RIGHT.values())} "
        need(said in " ".join(draft.split()) + " ", "test", f"the draft does not say: {said}")
    except Rejected as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print("shown to be right:", ", ".join(f"{k} {v}" for k, v in sorted(RIGHT.items())))
    print(f"ok, {time.time() - start:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
