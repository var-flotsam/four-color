"""Damage tests and second ways of computing, for src/check_ring12.py and its helpers. The draft is L023.

Usage:
  python -m src.test_ring12            about three minutes; exit code 0 only if all is right
  python -m src.test_ring12 largest    only the largest consistent set M of all 175 configurations, by the second way (long: about an hour)

1. Every derivation and every lemma is followed by the second way of src/test_ring11.py, which uses nothing of the checker: patterns
   are non-crossing divisions of the arcs, shapes and symmetries are found by trying maps, extensions by trying colours. It does not read
   "paths" and "condition (b)". These are read by the tools of src/foundation_lists.py, written from the draft L021b; so are the rows
   that src/ring12_limits.py makes for every reducer of the ranking.
2. The numbers of allowed words and of those that do not extend, for every row of the csv, with the same second way. M by a short program of
   its own, for a few configurations and for all shapes of the libraries. The numbers of merges, of words and of largest sets of added
   edges from the sizes of the regions between the blocks.
3. Damage, one place at a time: the files as in src/test_ring11.py, the libraries, the csv, the draft. Each damage must be refused, for a
   reason expected at this place, or the second way has to accept the new file as well; then it is counted as harmless.
"""
from __future__ import annotations

import random
import re
import sys
import time
from collections import Counter
from itertools import combinations
from math import comb

from . import check_ring12 as main
from . import foundation_lists as T
from . import ring12_draft as draft
from . import ring12_limits as limits
from . import test_ring11 as second
from .check_added_edges import read_parts
from .check_ring11 import folder_of, long_lists
from .foundation import Refused
from .merge_walk import Rejected, need
from .rsst_format import parse
from .test_case_steps import Plane, exchanged, form, put, second_patterns, words_of
from .test_ring11 import SPLITS, refused

OFTEN = 0.6                                         # the share of the damages of a file that is tried
SETS_OF = (20, 354)                                 # configurations whose M is computed a second time by default


# --------------------------------------------------------------------------
# 1. the derivations and the paths
# --------------------------------------------------------------------------

def second_ways(cfgs, texts, found) -> dict:
    libraries = {f: second.follow_library(texts[f + "parts.txt"]) for f in main.FOLDERS}
    for name, n in found.items():
        x = second.follow_file(cfgs, texts[name], libraries[folder_of(name)])
        need(all(x[k] == n[k] for k in ("total", "by_word", "words", "stay", "left")) and x["used"] == n["used"], "test", f"{name}: {x}")
    return libraries


def follow_paths(conf, merge, edges, rows, ends) -> None:
    """The conditions of Lemma 7 of L021b, from the rows; ends: the lines of "condition (b)"."""
    named = {}
    for ln in ends:
        x, y, b, z = re.fullmatch(r"(\d+)-(\d+) and \{(.*)\}: (\d+)", ln).groups()
        named[(int(x), int(y)), frozenset(map(int, b.split(", ")))] = int(z)
    try:
        T.check_reducer(conf, merge, edges, T.read_rows(conf, rows), named)
    except Refused as err:
        raise Rejected("test", f"{conf.number}, {merge}: {err}") from err


def paths_again(cfgs, rows, texts, found) -> int:
    confs, n = T.configurations(), 0
    for name, x in found.items():
        t = texts[name].split("\npaths\n")[1].split("\nwords\n")[0].split("\nsides\n")[0].split("\ncolourings\n")[0]
        lines, _, ends = t.partition("\ncondition (b)\n")
        follow_paths(confs[draft_index(name)], x["merge"], x["edges"], lines.split("\n"), ends.split("\n") if ends else [])
        n += 1
    for x in rows:
        if x["kind"] in ("fewest", "more pairs"):
            follow_paths(confs[x["index"]], x["merge"], x["edges"], *limits.rows_for(cfgs[x["index"] - 1], x["merge"], x["edges"]))
            n += 1
    return n


def draft_index(name: str) -> int:
    return int(re.search(r"-(\d{3})", name)[1])


# --------------------------------------------------------------------------
# 2. words, M, merges
# --------------------------------------------------------------------------

def plane_of(c) -> Plane:
    return Plane(c.r, {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)})


def words_again(cfgs, rows, sets) -> int:
    """Allowed words and those that do not extend. The words of M do not extend, and a reducer that is used allows none of them."""
    planes, n = {}, 0
    for x in rows:
        if x["merge"]:
            plane = planes.setdefault(x["index"], plane_of(cfgs[x["index"] - 1]))
            words = words_of(12, x["merge"], x["edges"])
            stay = {w for w in words if not plane.extends(w)}
            need((len(words), len(stay)) == (x["words"], x["stay"]), "test", f"{x['index']}: {len(words)}, {len(stay)}")
            both = words & sets[x["index"]]
            need(both <= stay and len(both) == x.get("always", 0), "test", f"{x['index']}: words of M")
            n += len(words)
    return n


def largest(plane: Plane) -> set:
    """The largest set of words that do not extend in which every word has for every split a pattern all of whose swaps stay in the set.
    For a word and a split one pattern is remembered, by its number, until one of its swaps has left."""
    have = {w: [0, 0, 0] for w in words_of(plane.q, (), ()) if not plane.extends(w)}
    tables = [(str.maketrans(o, "abcd"), str.maketrans("abcd", o)) for o in SPLITS.values()]

    def stays(w: str, j: int, k: int) -> bool:
        """All swaps of unions of blocks of the k-th pattern stay. The swap of all blocks renames the word, so one block is left out."""
        there, back = tables[j]
        x = w.translate(there)
        p = second_patterns(x)[k]
        names = [min(i for i, y in enumerate(p, 1) if y == b) for b in dict.fromkeys(p)][1:]
        return all(form(exchanged(x, p, some).translate(back)) in have for size in range(1, len(names) + 1) for some in combinations(names, size))

    again = True
    while again:
        again = False
        for w in list(have):
            for j in range(3):
                n = len(second_patterns(w.translate(tables[j][0])))
                while have[w][j] < n and not stays(w, j, have[w][j]):
                    have[w][j] += 1                 # words only leave, so a pattern that failed once fails for ever
                if have[w][j] == n:
                    del have[w]
                    again = True
                    break
    return set(have)


def merges_again() -> tuple[int, int, list]:
    """As in the proof of the Lemma of section 7: from the ring edges on the boundary of each region. Its corners are the ends of
    these edges, and it has as many largest sets of added edges as a polygon with v corners has triangulations."""
    r = 12
    n, sets, low = 0, 0, set()
    for d in second.crossing_free(r):
        edges, sizes = set(range(r)), []
        while edges:
            e = min(edges)
            region = {f for f in edges if all(len({(e < i <= f) for i in range(r) if d[i] == b}) == 1 for b in set(d))}
            edges -= region
            sizes.append((len(region), len(region | {(f + 1) % r for f in region})))
        need(min(sizes)[0] >= 2, "test", "a region with one ring edge")
        ways, many = 4, 1
        for m, v in sizes:
            ways *= 3 * 2 ** (m - 2)
            many *= comb(2 * v - 4, v - 2) // (v - 1)
        n, sets = n + 1, sets + many
        low.add(ways)
    return n, sets, sorted(low)


def numbers_again(few: dict) -> str:
    n, sets, ways = merges_again()
    need((n, sets) == (few["merges"], few["sets"]), "test", f"merges {n}, largest sets {sets}")
    # a word with three or four letters stands for 24 colourings, a word with two letters for 12
    need(ways[:2] == [2916, 3888] and few["low"] == [122, 162], "test", f"fewest words {ways[:2]}")
    need(all(x in (24 * w, 24 * w - 12) for x, w in zip(ways, few["low"])), "test", f"fewest words {ways[:2]}")
    return f"{n} merges with {sets} largest sets of added edges, from the regions; fewest colourings {ways[:2]}"


# --------------------------------------------------------------------------
# 3. damage
# --------------------------------------------------------------------------

def damage_table(cfgs, found, text: str, sets, rng) -> None:
    lines = text.rstrip("\n").split("\n")
    small = {k: v for k, v in found.items()}

    def whole(new: str) -> None:
        """Only what check_table does without the rows"""
        need(new.split("\n")[0] == ",".join(limits.COLUMNS), "csv", "columns")

    refused(lambda: whole(text.replace("words,", "word,", 1)), {"csv"}, "csv: columns")
    for ln in lines[1:]:
        cells = ln.split(",")
        i, kind = int(cells[0]), cells[1]

        def bad(k: int, new: str, *reasons) -> None:
            row = dict(zip(limits.COLUMNS, cells[:k] + [new] + cells[k + 1:]))
            refused(lambda: limits.check_row(cfgs, small, row, sets[i]), {"csv", *reasons}, f"csv: {limits.COLUMNS[k]}: {ln} -> {new}")
        bad(1, "best")
        if not cells[2]:
            bad(9, "configuration-076.txt")
            continue
        for k in (5, 6):
            bad(k, str(int(cells[k]) + 1))
        m = rng.choice(list(re.finditer(r"\d+", cells[2])))
        bad(2, put(cells[2], m, "13"))
        bad(3, "1-2" if cells[3] == "none" else f"{cells[3]} 1-2", "merge")
        if kind == "none":
            bad(11, str(int(cells[11]) - 1))
        elif cells[4]:
            bad(4, str(int(cells[4]) + 1))
            bad(1, "tried")
        else:
            bad(10, "")
            bad(9, "" if cells[9] else "configuration-092.txt")
            if cells[9]:
                bad(7, str(int(cells[7]) - 1))
                bad(8, str(int(cells[8]) - 1))


def damage_kinds(cfgs, found, rows) -> None:
    """A row left out: the rows that are needed together."""
    for i, x in enumerate(rows):
        if x["kind"] != "tried" or x["total"]:
            less = rows[:i] + rows[i + 1:]
            if x["kind"] in ("fewest", "none"):
                refused(lambda: limits.check_kinds(cfgs, found, less), {"csv"}, f"csv: without {x['index']}, {x['kind']}")
        else:
            continue
        if x["kind"] == "more pairs":
            worse = [y if y is not x else {**x, "stay": x["stay"] + 40} for y in rows]
            refused(lambda: limits.check_kinds(cfgs, found, worse), {"csv"}, f"csv: more words with more pairs, {x['index']}")
        if x["kind"] == "tried":
            refused(lambda: limits.check_kinds(cfgs, found, less), {"csv"}, f"csv: without the file of {x['index']}")


def damage_draft(state: dict, text: str, rng) -> None:
    wanted = {k: [x for x in v if x.strip()] for k, v in draft.everything(state).items()}
    draft.check_draft(state, text)
    for name, lines in wanted.items():
        a, b = text.index(f"<!-- BEGIN {name} -->"), text.index(f"<!-- END {name} -->")
        block = text[a:b].split("\n")
        for j, ln in enumerate(block):
            if j and ln.strip() and not ln.startswith("```"):
                join = lambda new: text[:a] + "\n".join(block[:j] + new + block[j + 1:]) + text[b:]
                refused(lambda: draft.compare(join([]), name, lines), {"draft"}, f"draft: {name}: line deleted")
                for m in (x := list(re.finditer(r"\w+", ln))) and rng.sample(x, min(2, len(x))):
                    new = join([put(ln, m, "7" if m[0] != "7" else "8")])
                    refused(lambda: draft.compare(new, name, lines), {"draft"}, f"draft: {name}: {m[0]}")
        refused(lambda: draft.compare(text.replace(f"<!-- END {name} -->", ""), name, lines), {"draft"}, f"draft: {name}: mark")
    there = draft.flat(text)
    for said in draft.sentences(state):
        for m in re.finditer(r"\d+", said):
            new = there.replace(said, put(said, m, str(int(m[0]) + 1)))
            refused(lambda: draft.check_sentences(state, new), {"draft"}, f"draft: sentence: {said}")
    credit = text.split("**Credit.**")[1]
    for i, name in re.findall(r"\b(\d+) \((F\w+)\)", credit):
        for old, new in ((f"{i} ({name})", f"{int(i) + 1} ({name})"), (f"{i} ({name})", f"{i} (F1)")):
            changed = text.replace("**Credit.**" + credit, "**Credit.**" + credit.replace(old, new))
            refused(lambda: draft.check_credit(state, changed), {"credit"}, f"draft: credit: {old} -> {new}")
    for i in {x["index"] for x in state["rows"]} & set(draft.wheels()):
        for new in ("", f"**{i + 1}** is a wheel"):
            changed = text.replace(f"**{i}** is a wheel", new)
            refused(lambda: draft.check_credit(state, changed), {"credit"}, f"draft: credit: the wheel {i} -> {new!r}")
    refused(lambda: draft.check_draft(state, text.replace("`src/ring12_lists.py`", "`src/ring12_list.py`")), {"draft"}, "draft: name of a file")
    for i, said in draft.EARLIER.items():
        if said and "parts only" not in said:
            try:
                draft.EARLIER[i] = ""
                refused(lambda: draft.check_credit(state, text), {"credit"}, f"draft: earlier drafts of {i}")
            finally:
                draft.EARLIER[i] = said


def run() -> int:
    t = time.time()
    said = lambda *x: print(*x, f"({time.time() - t:.0f} s)", flush=True)
    rng = random.Random(12)
    cfgs, texts = parse(), main.read_texts()
    libraries, found, sizes = main.check_files(cfgs, texts)
    table = main.TABLE.read_text(encoding="utf-8")
    rows, sets = limits.check_table(cfgs, found, table)
    others = second_ways(cfgs, texts, found)
    said(f"second way: {len(found)} derivations and {sum(map(len, others.values()))} lemmas, the same counts")
    said(f"paths and conditions of {paths_again(cfgs, rows, texts, found)} reducers by the tools of L021b")
    said(f"second way: {words_again(cfgs, rows, sets)} allowed words of the rows of the csv")
    few = limits.fewest_words()
    said(f"second way: {numbers_again(few)}")
    for f, library in others.items():
        shapes = {id(x["plane"]): x["plane"] for x in library.values()}
        for k, plane in shapes.items():
            need(not largest(plane) & {x["word"] for x in library.values() if id(x["plane"]) == k}, "test", f"{f}parts.txt: a word of M")
    for i in SETS_OF:
        need(largest(plane_of(cfgs[i - 1])) == sets[i], "test", f"{i}: M")
    said(f"second way: M for all shapes of the libraries, and for {', '.join(f'{i} ({len(sets[i])} words)' for i in SETS_OF)}")
    for f in main.FOLDERS:
        second.damage_library(texts[f + "parts.txt"], read_parts, rng, f)
    said("lemmas damaged")
    for name in found:
        f = folder_of(name)
        second.damage_file(cfgs, name, texts[name], libraries[f], others[f], rng, OFTEN, main.check_file)
    said("files damaged")
    damage_table(cfgs, found, table, sets, rng)
    damage_kinds(cfgs, found, rows)
    said("csv damaged")
    damage_draft({"texts": texts, "found": found, "rows": rows, "sizes": sizes, "long": long_lists(), "fewest": few},
                 draft.DRAFT.read_text(encoding="utf-8"), rng)
    show = lambda c: f"{sum(c.values())} ({', '.join(f'{k} {n}' for k, n in c.most_common())})"
    print(f"refused: {show(second.SEEN)}")
    print(f"harmless, accepted by the second way too: {show(second.HARMLESS)}")
    print(f"a sample of the refused ones for the second way: {show(second.BOTH)}")
    said("ok")
    return 0


def all_largest() -> int:
    t = time.time()
    sizes: Counter = Counter()
    for c in parse():
        if c.r == 12:
            m = largest(plane_of(c))
            need(m == limits.claims.largest_set(c), "test", f"{c.index}: M")
            sizes[bool(m)] += 1
            print(f"{c.index}: {len(m)} words; {time.time() - t:.0f} s", flush=True)
    print(f"ok: M is the same for all {sum(sizes.values())}; not empty for {sizes[True]}")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    if sys.argv[1:] not in ([], ["largest"]):
        sys.exit(__doc__)
    try:
        sys.exit(all_largest() if sys.argv[1:] else run())
    except Rejected as error:
        print("FAILED", error)
        sys.exit(1)
