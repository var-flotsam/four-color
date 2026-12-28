"""Second way and damage tests for src/check_second_search.py and src/second_lists.py. The draft is L023, section 11.

Usage: python -m src.test_second_search        (about a minute; exit code 0 only if all is right)

1. The four derivations and the library are followed by the program of src/test_ring11.py, which uses nothing of the checker: patterns are
   non-crossing divisions of the arcs, shapes are found by trying maps, words above by trying all colours. It does not read "paths" and
   "condition (b)"; these are read by the tools of src/foundation_lists.py, written from the draft L021b. M of the four configurations and
   of the shapes by the small program of src/test_ring12.py.
2. Damage, one place at a time: the files, the library, the section of the draft. Each damage must be refused, for a reason expected at this
   place, or the second way has to accept the new file as well; then it is counted as harmless.
3. Changes that aim at the lines on places: a line that is known on one place used on another, a place left out, a reading through a
   symmetry on a place, a place that does not lie in the larger one.
4. True but useless additions, with all counts mended: a row of paths, and a part printed twice. The second way accepts them, since every
   line is true; the checker has to refuse them.
"""
from __future__ import annotations

import random
import re
import sys
import time

from . import check_second_search as main
from . import foundation_lists as T
from . import test_ring11 as second
from .check_added_edges import read_parts
from .merge_walk import Rejected, need
from .rsst_format import parse
from .test_ring12 import follow_paths, largest, plane_of

refused, put = second.refused, second.put


def second_ways(cfgs, texts, found) -> dict:
    library, confs = second.follow_library(texts["parts.txt"]), T.configurations()
    for i, n in found.items():
        t = texts[main.name_of(i)]
        x = second.follow_file(cfgs, t, library)
        need(all(x[k] == n[k] for k in ("total", "by_word", "words", "stay", "left")) and x["used"] == n["used"], "test", f"{i}: {x}")
        lines, _, ends = t.split("\npaths\n")[1].split("\nwords\n")[0].partition("\ncondition (b)\n")
        follow_paths(confs[i], n["merge"], n["edges"], lines.split("\n"), ends.split("\n") if ends else [])
        need(not largest(plane_of(cfgs[i - 1])) & n["settled"], "test", f"{i}: a word of M")
    for x in library.values():
        need(x["word"] not in largest(x["plane"]), "test", f"a word of M: {x['word']}")
    return library


def aimed(cfgs, texts, lemmas, library) -> int:
    """(configuration, old, new, reasons). Both ways have to refuse each of these."""
    q3 = "R in place 3 gives E bcdcabd abcabadacac and E dcbcabd abcadadacac"
    some = [(368, "       abacababdab  Q3", "       abacababdab  Q2", {"earlier", "reading"}),
            (368, "       abacababdab  Q3", "       abacababdab  entry 1", {"earlier"}),
            (368, q3, q3.replace("in place 3", "in place 1"), {"Rule R", "place", "colouring"}),
            (368, q3, q3.replace("in place 3", "in place 2"), {"Rule R", "place", "colouring"}),
            (368, q3, q3.replace("in place 3", "in place 9"), {"place", "earlier"}),
            (368, q3, q3.replace("R in place 3 ", "R "), {"Rule R", "place", "colouring", "word"}),
            (368, q3, q3.split(" and ")[0], {"Rule R"}),
            (368, "shows abacbabadab: Q4", "shows abacbabadab: Q3", {"part", "reading", "earlier", "word", "place"}),
            (368, "Q4 in place 2.", "Q4 in place 1.", {"word", "swap", "earlier", "k", "place", "format"}),
            (236, "acacadcbabad  Q1 (as ababacbdadac)", "acacadcbabad  Q1 (as ababacbdadac, read 1 2 3 4 5 6 7 8 9 10 11 12)", {"reading", "format"}),
            (236, "and entry 15 abcdadadacac", "and entry 16 abcdadadacac", {"earlier"}),
            (326, "gives entry 12 abacacadbd and entry 16 abacacadcd", "gives entry 12 abacacadbd", {"Rule R"}),
            (326, "abacbcbdbdb  Q1", "abacbcbdbdb  Q3", {"earlier"}),
            (567, "abdadbabab  Q1 (as abcacbabab)", "abdadbabab  Q3 (as abcacbabab)", {"earlier"})]
    for i, old, new, reasons in some:
        name, text = main.name_of(i), texts[main.name_of(i)]
        need(text.count(old) == 1 and old != new, "test", f"{i}: {old!r} stands there {text.count(old)} times")
        t = text.replace(old, new)
        refused(lambda: main.check_file(cfgs, name, t, lemmas), reasons, f"places: {i}: {old!r} -> {new!r}")
        try:
            second.follow_file(cfgs, t, library)
        except (Rejected, KeyError, AttributeError, TypeError, ValueError, IndexError):
            continue
        raise Rejected("test", f"the second way accepts {i}: {old!r} -> {new!r}")
    return len(some)


def useless(cfgs, texts, lemmas, found, library) -> int:
    """True lines that nothing needs, with the counts mended: only the checker looks for these."""
    row, name, n = "| 4, 7 different (C3) | 4, 14, 15, 7 | ring 5; 11 |", main.name_of(326), 0
    old = texts[name]
    count = "9 pairs, 4 colourings, 1 (no word is missing), 34 lines, 3 lines of P1: 51\nword by word: 106"
    part = next(ln for ln in old.split("\n") if ln.startswith("part 12 13, "))
    for edits in (((" 7. abacadabdb", f"{part}\n 7. abacadabdb"), (count, count.replace("34 lines", "35 lines").replace(": 51", ": 52"))),
                  (("| 5, 9 different", f"{row}\n| 5, 9 different"), (count, count.replace("9 pairs", "10 pairs").replace(": 51", ": 52").replace("106", "107")))):
        t = old
        for a, b in edits:
            need(t.count(a) == 1, "test", f"useless: {a!r} stands there {t.count(a)} times")
            t = t.replace(a, b)
        x = second.follow_file(cfgs, t, library)
        need(x["total"] == 52, "test", f"useless: the second way counts {x['total']}")
        lines, _, ends = t.split("\npaths\n")[1].split("\nwords\n")[0].partition("\ncondition (b)\n")
        follow_paths(T.configurations()[326], found[326]["merge"], found[326]["edges"], lines.split("\n"), ends.split("\n") if ends else [])
        refused(lambda: main.check_file(cfgs, name, t, lemmas), {"superfluous"}, f"useless: 326: {edits[0][1]!r}")
        n += 1
    return n


def damage_draft(texts, lemmas, found, rng) -> None:
    text, pointer = main.DRAFT.read_text(encoding="utf-8"), main.POINTER.read_text(encoding="utf-8")
    start = text.index(main.SECTION)
    check = lambda new, there=pointer: main.check_draft(texts, lemmas, found, new, there)
    check(text)
    # every number of the table SECOND, and of the columns that are compared in the other two
    for mark, columns in (("SECOND", None), ("ONLY COPIED", (0, 1, 2, 3)), ("NOT IMPROVED", (0, 1, 2))):
        a, b = text.index(f"<!-- BEGIN {mark} -->"), text.index(f"<!-- END {mark} -->")
        lines = text[a:b].split("\n")
        for j, ln in enumerate(lines):
            if not ln.startswith("| ") or not re.search(r"\d", ln):
                continue
            cells = ln.split("|")
            for k in range(1, len(cells) - 1):
                if (columns is None or k - 1 in columns) and not (k == 1 and "not tried" in ln):   # its number is only copied
                    for m in re.finditer(r"\d+", cells[k].split(" (second: ")[0]):   # the second reducer of 242 is only copied
                        new = "|".join([*cells[:k], put(cells[k], m, str(int(m[0]) + 1)), *cells[k + 1:]])
                        t = text[:a] + "\n".join([*lines[:j], new, *lines[j + 1:]]) + text[b:]
                        refused(lambda: check(t), {"draft"}, f"draft: {mark}: {ln} -> {new}", None)
        for j, ln in enumerate(lines):
            if mark != "NOT IMPROVED" and ln.startswith("| ") and re.search(r"\d", ln):
                t = text[:a] + "\n".join(lines[:j] + lines[j + 1:]) + text[b:]
                refused(lambda: check(t), {"draft"}, f"draft: {mark}: row deleted: {ln}")
        refused(lambda: check(text.replace(f"<!-- END {mark} -->", "")), {"draft"}, f"draft: {mark}: mark")
    flat = text[:start] + main.SECTION + "\n" + " ".join(text[start + len(main.SECTION):].split())
    for said in [*main.sentences(lemmas, found), main.not_tried(text[start:])]:
        for m in re.finditer(r"\d+", said):
            # the sentences only: the tables need their lines
            wrong = put(said, m, str(int(m[0]) + 1))
            need(said in flat, "test", said)
            t = text[:start] + re.sub(r"\s+".join(map(re.escape, said.split())), lambda _: wrong, text[start:])
            refused(lambda: check(t), {"draft"}, f"draft: sentence: {said} -> {wrong}")
    refused(lambda: check(text.replace("`src/second_lists.py`", "`src/second_list.py`")), {"draft"}, "draft: name of a file")
    for i, n in found.items():
        if n["ring"] < 12:
            t = pointer.replace(f"{i} ({n['total']} / {n['by_word']})", f"{i} ({n['total'] + 1} / {n['by_word']})")
            refused(lambda: check(text, t), {"draft"}, f"draft: L018: {i}")


def run() -> int:
    t = time.time()
    said = lambda *x: print(*x, f"({time.time() - t:.0f} s)", flush=True)
    rng = random.Random(33)
    cfgs, texts = parse(), main.read_texts()
    lemmas, found = main.check_files(cfgs, texts)
    library = second_ways(cfgs, texts, found)
    said(f"second way: {len(found)} derivations and {len(library)} lemmas, the same counts; paths by the tools of L021b; M")
    said(f"{aimed(cfgs, texts, lemmas, library)} changes that aim at places, refused by both ways")
    said(f"{useless(cfgs, texts, lemmas, found, library)} true but useless additions, accepted by the second way and refused by the checker")
    for _ in range(3):
        second.damage_library(texts["parts.txt"], read_parts, rng, "second")
    for i in found:
        second.damage_file(cfgs, main.name_of(i), texts[main.name_of(i)], lemmas, library, rng, 1, main.check_file)
    said("files and library damaged")
    damage_draft(texts, lemmas, found, rng)
    show = lambda c: f"{sum(c.values())} ({', '.join(f'{k} {n}' for k, n in c.most_common())})"
    print(f"refused: {show(second.SEEN)}")
    print(f"harmless, accepted by the second way too: {show(second.HARMLESS)}")
    print(f"a sample of the refused ones for the second way: {show(second.BOTH)}")
    said("ok")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    if sys.argv[1:]:
        sys.exit(__doc__)
    try:
        sys.exit(run())
    except Rejected as error:
        print("FAILED", error)
        sys.exit(1)
