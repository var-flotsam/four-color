"""Damage tests for check_two_fronts: the tables, the sentences and the members of section 2 of the draft L014.

Usage: python -m src.test_two_fronts     (about a minute; exit code 0 if every damage is refused for an expected reason)

1. Every cell of the tables of cases and of the table of paths is changed, one at a time, in several ways; the column "For"
   is among them. The steps are then gone through for small members (FEW), the paths for rows with m = 4 and 5. For every
   column the reasons that may be given are fixed (REASON). The few changes that leave the table right stand in HARMLESS,
   each with the reason why, and are not refused.
2. The table of the nine configurations and the numbers of section 5; every sentence of REASONS.
3. The program itself: with a wrong neighbour list, a wrong merge or a wrong walk it must refuse.
4. A second way: the constant colourings that stay when all single Kempe steps are tried without any table. For the members to
   which Theorem T applies none may stay.
Do not run with python -O.
"""
from __future__ import annotations

import re
import sys
import time
from collections import Counter

from . import check_two_fronts as two
from .check_case_tables import DRAFT, marked
from .check_hubs import left_after_steps
from .merge_walk import Rejected, need, swapped
from .rsst_format import parse

SEEN: Counter = Counter()
FEW = [(1, "PP"), (2, "PP"), (1, "6P6"), (2, "6P6"), (1, "66P"), (2, "66P"), (1, "P66"), (2, "P66"), (1, "PP6"), (2, "6PP")]

# column -> the reasons for which a change of it may be refused
REASON = {
    "For": {"case", "table"},
    "Split": {"table", "case", "window", "claim"},
    "If": {"case"},
    "Swap": {"block", "claim", "window", "table", "colouring"},
    "h, y₃, y₂, y₁, s": {"colouring", "table"},
    "The x_j": {"table", "colouring", "walk"},
    "Row": {"window", "colouring"},
    "Result": {"colouring", "window", "table"},
    "Pair": {"pairs", "table"},
    "Path": {"path", "table"},
    "Counted on the two sides": {"count", "table", "path"},
}
# (table and line, or case; column; new text) -> why it is right
SIDE, SAME = "this vertex is on the same side of the path", "this names the same set"
RENAMED = "in the first kind the words with n₁ = d are renamed or belong to A1"
ARC = "under ab | cd the positions 1 and 2 are always in one arc"
COUNT, FIVE, XS = "Counted on the two sides", "h, y₃, y₂, y₁, s", "The x_j"
HARMLESS: dict[tuple, str] = {
    ("PATHS 1", COUNT, "h; ring vertex 3"): SIDE, ("PATHS 1", COUNT, "s; ring vertex 3"): SIDE,
    ("PATHS 1", COUNT, "y₂; ring vertex 3"): SIDE, ("PATHS 4", COUNT, "h; y₃"): SIDE, ("PATHS 5", COUNT, "h; y₃"): SIDE,
    ("PATHS 5", COUNT, "1; y₃"): SIDE,
    ("K1", XS, "x₁ = b, walk on, end not d"): "x₁ = b is a step from d: n₁ is c or d in the new word",
    ("K3", XS, "x₁ = b, walk on, end not d"): "x₁ = b is a step from d: n₁ is c or d",
    ("K3", "If", "3 ~ 5, 1 ~ 2"): ARC, ("K4", "If", "3 ≁ 5, 1 ~ 2"): ARC,
    ("A5", "If", "5 ~ n₁, 1 ~ 2"): ARC, ("A6", "If", "5 ≁ n₁, 1 ~ 2"): ARC,
    ("CASES W 4", "Swap", "the arc of 4"): SAME, ("CASES W 6", "Swap", "{z+1}"): SAME,
    ("CASES W 10", "Swap", "the arc of 1"): SAME, ("CASES W 11", "Swap", "the arc of 4"): SAME,
    ("A0", "Swap", "D(3)"): SAME, ("A2", "Swap", "D(z)"): SAME, ("A3", "Swap", "D(3)"): SAME, ("A3", "Swap", "D(z)"): SAME,
    ("A5", "Swap", "D(z)"): SAME, ("B2", "Swap", "{2}"): SAME, ("B4", "Swap", "D(1)"): SAME,
    ("A2", XS, "walk from b, end not b"): "the program takes x₁ = c first, and this walk exists",
    ("A3", XS, "walk from b, end not b"): "the program takes x₁ = c first, and this walk exists",
    ("B4", XS, "walk from b, end not b"): "from b the first step along n₁ = d is c, and then it is the walk of (∗)",
    ("B4", XS, "x₁ = c, walk on, end not b"): "this is the walk of (∗)",
    ("A5", "For", "n₁ = d"): RENAMED, ("A6", "For", "n₁ = d"): RENAMED,
}


def refused(run, reasons: set[str], what: str) -> None:
    try:
        run()
    except Rejected as err:
        need(err.reason in reasons, "test", f"{what}: refused because of {err}, expected {sorted(reasons)}")
        SEEN[err.reason] += 1
        return
    raise Rejected("test", f"{what}: not refused")


# --------------------------------------------------------------------------
# 1. the tables
# --------------------------------------------------------------------------

def others(column: str, cell: str, name: str) -> list[str]:
    """Other texts for a cell."""
    out: list[str] = []
    if column == "For":
        pool = (["first kind, or 5 = d", "5 = c", "5 = d", "first kind", "second kind", "all"] if name == "CASES K" else
                ["all", "first kind", "second kind", "n₁ = b", "n₁ = c", "n₁ = d", "n_m = c", "n₁ = c or n_m = c",
                 "n₁ = c or n_m = b", "second kind, n₁ = d", "first kind, n₁ = d", "second kind, n₁ = b"])
        out = pool + ["", cell.replace("₁", "₂")]
    elif column == "Split":
        out = ["ab | cd", "ac | bd", "ad | bc", "ab | dd"]
    elif column == "If":
        signs = [m.start() for m in re.finditer("[~≁]", cell)]
        out = [cell[:i] + {"~": "≁", "≁": "~"}[cell[i]] + cell[i + 1:] for i in signs]
        out += [cell.replace("n₁ = d", "n₁ = b") if "n₁ = d" in cell else cell.replace("n₁ = b", "n₁ = d"), cell + ", 1 ~ 2"]
    elif column == "Swap":
        out = (["D(3)", "D(z)", "D(1)", "{4}", "{2}", "{3}", "{3, 4}"] if name != "CASES W" else
               ["{2}", "{z+1}", "the arc of 4", "the arc of 1", "{z}", "{3}"]) + ["{9999}"]
    elif column == "h, y₃, y₂, y₁, s":
        if re.fullmatch("[abcd](, [abcd]){4}", cell):
            five = cell.split(", ")
            out = [", ".join(five[:i] + [x] + five[i + 1:]) for i in range(5) for x in "abcd"]
        else:
            out = ["a, a, c, b, d", "a constant colouring"]
    elif column == "The x_j":
        if cell:
            out = [f"walk from {x}, end not {y}" for x in "bcd" for y in "bcd"]
            out += [f"x₁ = {x}, walk on, end not {y}" for x in "bcd" for y in "bcd"] + ["the walk of (∗)", "a walk"]
        else:
            out = ["walk from d, end not d"]
    elif column == "Row":
        out = ["6P6", "P66 or PP", "66P", "6666"]
    elif column == "Result":
        out = ["rule", ""]
        for m in re.finditer(r"(?<=[ =])[abcd](?=[,; ]|$)", cell):
            if not cell[:m.start()].endswith("5 = "):
                out.append(cell[:m.start()] + "abcd"["abcd".index(m[0]) - 1] + cell[m.end():])
    elif column == "Pair":
        out = ["1, 2 merged", "2, 4 different", "1, z merged", cell.replace("different", "merged"), "v, 2 different"]
    else:
        names = [m for m in re.finditer(r"[xyz₁₂₃_{}j+1hs2-4v]+(?=[,;]|$)", cell)]
        out = [cell[:m.start()] + x + cell[m.end():] for m in names for x in ("h", "s", "y₂", "y₃", "1", "9999")]
        out += [cell.rpartition(", ")[0] or "s", cell + ", h"]
    return [x for x in dict.fromkeys(out) if x != cell]


def run_steps(text) -> None:
    text.check_references()
    for x in FEW:
        two.Steps(FRONTS[x], text).theorem()


def run_paths(text) -> None:
    for kind in (1, 2):
        for row in ("66P", "PP", "6PP"):
            two.check_safety(two.Front(kind, row), text)


FRONTS = {x: two.Front(*x) for x in FEW}


def damage_tables(text) -> None:
    shown = set()
    for name, rows in text.table.items():
        run = run_paths if name == "PATHS" else run_steps
        per_column: Counter = Counter()
        for number, row in enumerate(rows, 1):
            for column in two.HEADS[name]:
                if column == "Case":
                    continue
                old = row[column]
                for new in others(column, old, name):
                    what = f"{name}, line {number}, {column}: {old!r} -> {new!r}"
                    row[column] = new
                    if (row.get("Case", f"{name} {number}"), column, new) in HARMLESS:
                        run(text)
                        shown.add((row.get("Case", f"{name} {number}"), column, new))
                    else:
                        try:
                            refused(lambda: run(text), REASON[column], what)
                        except (KeyError, IndexError, ValueError, TypeError, AttributeError) as err:
                            raise Rejected("test", f"{what}: the program breaks with {err!r}") from err
                        per_column[column] += 1
                    row[column] = old
        # a line that is left out, or stands twice
        for i in range(len(rows)):
            text.table[name] = rows[:i] + rows[i + 1:]
            if name in ("PATHS", "CASES W"):
                refused(lambda: run(text), {"pairs", "window"}, f"{name} without line {i + 1}")
                text.table[name] = rows + [rows[i]]
                refused(lambda: run(text), {"pairs", "window"}, f"{name}, line {i + 1} twice")
        text.table[name] = rows
        print(f"{name}: " + ", ".join(f"{k} {v}" for k, v in per_column.items()), flush=True)
        run(text)
    need(shown == set(HARMLESS), "test", f"harmless changes that were not made: {set(HARMLESS) - shown}")
    print(f"{len(shown)} more changes leave the tables right, for reasons that stand in the test")


# --------------------------------------------------------------------------
# 2. members, numbers, sentences
# --------------------------------------------------------------------------

def damage_text(cfgs, draft: str) -> None:
    lines = [x for x in marked(draft, "MEMBERS")][2:]

    def run(new: str):
        text = two.Text(new)
        two.compare(new, "MEMBERS", two.check_members(cfgs, new, text))

    for ln in lines:
        c = two.cells(ln)
        for i, column in enumerate(c):
            changes = {0: ["47", "44"], 1: [{"first": "second", "second": "first"}[c[1]], "third"],
                       2: ["6666", c[2][::-1] if c[2] != c[2][::-1] else "66P", "666"]}.get(i)
            if i in (3, 4):
                n = re.findall(r"\d+", column)
                turned = iter([n[1], n[0], *n[2:]])
                changes = [re.sub(r"\d+", lambda _: next(turned), column), column.replace(n[-1], "1", 1), " ".join(n[:-1])]
            for x in changes or [str(int(column) - 1), str(int(column) + 1)]:
                new = draft.replace(ln, "| " + " | ".join(c[:i] + [x] + c[i + 1:]) + " |")
                need(new != draft, "test", ln)
                refused(lambda: run(new), {"member", "draft"}, f"member {c[0]}, column {i + 1}: {x}")
        refused(lambda: run(draft.replace(ln + "\n", "")), {"member"}, f"without {c[0]}")
    text = two.Text(draft)
    for x in two.beyond_sentences(cfgs, text):
        need(x in text.flat, "test", x)
    for place, all_of in two.REASONS.items():
        for x in all_of:
            text = two.Text(draft)
            text.flat = text.flat.replace(x, x.replace(" ", "  ", 1))
            refused(lambda: text.says(place), {"sentence"}, f"sentence at {place}")
    for name, head in two.HEADS.items():
        refused(lambda: two.Text(draft.replace(f"<!-- BEGIN {name} -->", "")), {"draft"}, f"mark {name}")
        refused(lambda: two.Text(draft.replace("| " + " | ".join(head), "| x | " + " | ".join(head[1:]))), {"table"},
                f"head of {name}") if name != "CASES A" else None


# --------------------------------------------------------------------------
# 3. the program
# --------------------------------------------------------------------------

def damage_program(text) -> None:
    f = two.Front(2, "6P6")
    right = f.c.adj
    for x in ("h", "s", "y₁", "y₂", "y₃", "x1", "x3"):
        v = f.at[x]
        broken = [list(a) for a in right] if isinstance(right, (list, tuple)) else {k: list(a) for k, a in right.items()}
        gone = broken[v][1]
        broken[v][1] = next(y for y in range(1, f.c.n + 1) if y != v and y not in broken[v])
        f.c.adj = broken
        refused(lambda: (two.check_safety(f, text), two.Steps(f, text).theorem(), need(gone in f.c.adj[v], "neighbours")),
                {"path", "count", "safety", "colouring", "neighbours"}, f"neighbour of {x}")
        f.c.adj = right
    for merge in ([[1, 6, 8], [2, 4]], [f.A, [2, 3]], [f.A]):
        g = two.Front(2, "6P6")
        g.merge = merge
        refused(lambda: (two.Steps(g, text).theorem(), two.check_safety(g, text)), {"words", "pairs"}, f"merge {merge}")
    kept = two.walk_to
    for name, wrong in (("the start", lambda s, L, avoid: kept("bcd"["bcd".index(s) - 1], L, avoid)),
                        ("the end", lambda s, L, avoid: (w := kept(s, L, avoid)) and w[:-1] + avoid)):
        two.walk_to = wrong
        refused(lambda: run_steps(text), {"colouring", "walk"}, f"walks with a wrong {name}")
        two.walk_to = kept
    kept = two.swapped
    two.swapped = lambda w, split, U: kept(w, split, set(U) - {max(U)})
    refused(lambda: run_steps(text), {"claim", "colouring", "words", "window", "walk"}, "a swap that forgets a position")
    two.swapped = kept
    kept = two.pattern_classes, two.block_of
    two.block_of = lambda blocks, p: frozenset({p})
    refused(lambda: run_steps(text), {"block", "case", "claim", "window"}, "blocks that are single positions")
    two.block_of = kept[1]
    # a hypothesis that is too wide: the row 6666
    refused(lambda: two.Steps(two.Front(1, "6666"), text).theorem(), {"window"}, "the row 6666")
    # a reference that runs in a circle
    old = two.Steps.a_word
    two.Steps.a_word = lambda self, w: old(self, w) and [w]
    refused(lambda: run_steps(text), {"circle"}, "a word that is led to itself")
    two.Steps.a_word = old
    need(swapped("abcd", "ab|cd", {1}) == "bbcd", "test", "swap")
    run_steps(text)


# --------------------------------------------------------------------------
# 4. without the tables
# --------------------------------------------------------------------------

def second_way() -> None:
    rows = [(k, r) for k in (1, 2) for r in ("PP", "6P6", "66P", "P66", "6666", "6PP", "66P6")]
    said = []
    for kind, row in rows:
        f = two.Front(kind, row)
        words, stuck, left = left_after_steps(f.c, tuple(tuple(b) for b in f.merge))[:3]
        if two.right_row(f.m, row):
            need(left == 0, "test", f"{kind}, {row}: {left} words are left")
        said.append(f"{row}/{kind}: {words}, {stuck}, {left}")
    print("constant words, not extending, left by single steps without tables: " + "; ".join(said))


def main() -> int:
    start = time.time()

    def section(name: str, run) -> None:
        before = sum(SEEN.values())
        run()
        print(f"{name}: {sum(SEEN.values()) - before} refusals, all as expected; {time.time() - start:.0f} s", flush=True)

    try:
        cfgs, draft = parse(), DRAFT.read_text(encoding="utf-8")
        text = two.Text(draft)
        run_steps(text)
        run_paths(text)
        section("tables", lambda: damage_tables(text))
        section("members, numbers, sentences", lambda: damage_text(cfgs, draft))
        section("program", lambda: damage_program(text))
        second_way()
        said = f"`test_two_fronts` makes {sum(SEEN.values())} changes"
        need(said in " ".join(draft.split()), "test", f"the draft does not say: {said}")
    except Rejected as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print(f"ok, {time.time() - start:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
