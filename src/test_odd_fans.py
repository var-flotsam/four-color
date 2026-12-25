"""Second ways and damage tests for src/check_odd_fans.py. The draft is L016.

Usage:
  python -m src.test_odd_fans [kmax]         second ways for odd k from 3 to kmax, default 11 (about two minutes in all)

1. Second ways. (a) The merge of Theorem J with its added edge is drawable and safe by the tests used for L012 and L013 (Lemma C,
   conditions (a) and (b) of Lemma 1); so Lemma 2 of L016 follows from these drafts too. (b) The plain statements, with
   the graph and the test "extends" of src/check_fans.py and src/added_edges.py, and with patterns made from divisions of the arcs of one type
   that do not cross: every pattern of every word of a family has a swap of blocks of one type that gives a word that extends
   or is in an earlier family. Theorem J is recomputed from all words that the reducer allows. (c) The merge of Theorem J is
   the one that the page docs/fan-n3.html of github.com/jepatti/four-color draws for the same k.
2. Damage. False changes of the program and of the draft must be refused, with k up to 7; a program error is no refusal.
"""
from __future__ import annotations

import re
import sys
import time
import types
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

from . import check_odd_fans as odd
from .added_edges import allowed_words, standard
from .check_added_edges import check_drawable, disc_of
from .check_fans import fan
from .merge_walk import Rejected as RejectedThere
from .stage3_small_identities import partition_is_safe

SHORT = 7
SEEN: dict[str, int] = {}                           # reasons of the refusals


# --------------------------------------------------------------------------
# second ways
# --------------------------------------------------------------------------

def reducer(k: int) -> tuple:
    """Theorem J: x0, x3, x5, ..., xk have the ring numbers 4, 7, 9, ..., k + 4; the added edge is q-x0."""
    return ((4, *range(7, k + 5, 2)),), ((2, 4),)


def page_merge(degree: int) -> set[int]:
    """What the script of the page does for an even degree >= 8 of the hub (commit c7883e4, MIT licence, Copyright (c) 2026 Jeff
    Patti), written anew: of the places 0, ..., degree - 3 along the fives those merged with the hub."""
    last = degree - 3
    return {0} | {p for p in range(3, last + 1) if p % 2}


@lru_cache(maxsize=None)
def second_patterns(n: int) -> tuple:
    """For n arcs all pairs (classes of the even arcs, classes of the odd arcs): the even arcs are divided without crossings, and two
    odd arcs belong together if no class of even arcs separates them."""
    out = []
    even = list(range(0, n, 2))

    def apart(i, j, c):
        return any(i < y < j for y in c) and any(y < i or y > j for y in c)

    def grow(classes, rest):
        if not rest:
            if any(apart(i, j, d) for c in classes for d in classes if c is not d for i, j in combinations(c, 2)):
                return
            others: list[list[int]] = []
            for y in range(1, n, 2):
                for o in others:
                    if not any(apart(o[0], y, c) for c in classes):
                        o.append(y)
                        break
                else:
                    others.append([y])
            out.append((tuple(map(tuple, classes)), tuple(map(tuple, others))))
            return
        for i in range(len(classes)):
            grow(classes[:i] + [classes[i] + [rest[0]]] + classes[i + 1:], rest[1:])
        grow(classes + [[rest[0]]], rest[1:])

    grow([], even)
    return tuple(out)


def second_arcs(w: str, split: str) -> list[list[int]]:
    side = [split.index(c) // 4 for c in w]
    starts = [i for i in range(len(w)) if side[i] != side[i - 1]]
    return [[y % len(w) for y in range(a, b if b > a else b + len(w))] for a, b in zip(starts, starts[1:] + starts[:1])]


def refuted(w: str, split: str, good) -> bool:
    """Every pattern has a union of blocks of one type, not all of them, whose swap gives a good word."""
    arcs = second_arcs(w, split)
    pair = {a: b for x in split.split(" | ") for a, b in (x, x[::-1])}

    def result(blocks) -> str:
        u = list(w)
        for b in blocks:
            for i in b:
                for y in arcs[i]:
                    u[y] = pair[w[y]]
        return "".join(u)

    return all(any(good(result(some)) for blocks in both for n in range(1, len(blocks)) for some in combinations(blocks, n))
               for both in second_patterns(len(arcs)))


def second_way(k: int, table) -> tuple[int, int]:
    c, disc = fan(k), disc_of(fan(k))
    ext = lru_cache(maxsize=None)(lambda w: disc.extends(w))
    merge, edges = reducer(k)
    check_drawable(c.r, merge, edges)
    if not partition_is_safe(c, [[x - 1 for x in b] for b in merge]):
        raise odd.Rejected(f"second way: k = {k}: the merge is not safe")
    odd.need({x - 4 for x in merge[0]} == set(odd.block(k)), "second way", "the merge")
    if k >= 5:                                      # the page has no merge for degree 6
        odd.need(page_merge(k + 3) == set(odd.block(k)), "second way", f"k = {k}: the merge of the page")
    settled, words, nine = set(), 0, set()
    for f in table.values():
        mine = [f.front + "".join(e + "a" for e in es) for es in product("bcd", repeat=(k - 3) // 2)
                if set(es) <= set(f.labels) and (f.must is None or f.must in es)]
        for w in mine:
            words += 1
            odd.need(ext(w) or refuted(w, f.split, lambda u: standard(u) in settled or ext(u)), "second way", f"{f.name}: {w}")
        settled |= {standard(w) for w in mine}
        if f.name in odd.NINE:
            nine |= {standard(w) for w in mine}
    left = {standard(w) for w in allowed_words(c.r, merge, edges) if not ext(w)}
    odd.need(left <= nine and len(nine - left) == 2, "second way", f"k = {k}: Theorem J")
    return words, len(left)


# --------------------------------------------------------------------------
# damage
# --------------------------------------------------------------------------

# (old, new) in src/check_odd_fans.py; each makes a statement of the proofs false
PROGRAM = [
    ('E("dcbdada", "cbc")', 'E("dcbdada", "cdc")'),                                         # B1: wrong colours
    ('return p.alone(X0), E("dcbcbda", "dcb")', 'return p.block(X1), E("dcbcbda", "dcb")'),  # B1: another block
    ('E("dcbacda", "dbc")\n    return p.without(X1, Q, T)', 'E("dcbacba", "dbc")\n    return p.without(X1, Q, T)'),  # B2: word
    ('return p.alone(X1) | p.without(c, P), ("V2",)', 'return p.alone(X1), ("V2",)'),       # B4 (β): one block only
    ('Written(w, "a", "b", "c", "b", "d", b, "d", "c")', 'Written(w, "a", "c", "b", "b", "d", b, "d", "c")'),  # J4 (2)
    ('return p.alone(X0), E("dcbdaca", "cbd", "cdb")', 'return p.alone(X0), E("dcbdaca", "cbd")'),  # J8: a colouring missing
    ('states != {self.state} and len(states) != 2', 'states != {self.state}'),              # "the state stays to the end"
    ('EXTENDING = ("G1", "G3")', 'EXTENDING = ("G1",)'),                                    # the words that extend
    ('EXTENDING = ("G1", "G3")', 'EXTENDING = ("G1", "G3", "G4")'),
    ('return [0] + list(range(3, k + 1, 2))', 'return [0] + list(range(5, k + 1, 2))'),     # another merge
    ('pairs += [tuple(sorted((a + 1, b)))', 'pairs += [tuple(sorted((a, b)))'),             # Lemma 3: another pairing
    ('{x(i + 1), v(i + 2)}, {P, Q, T}', '{x(i + 1), v(i)}, {P, Q, T}'),                     # (T2): a vertex on the wrong side
    ('    if p.same(X2, T):\n        return p.alone(X0), E("dcbcaba", "dcd")\n', ''),           # J5: a case left out
]


def refusal(run, what: str) -> None:
    try:
        run()
    except Exception as err:
        if type(err).__name__ != "Rejected":        # not odd.Rejected: a changed copy of the program has a class of its own
            raise
        reason = str(err).split(":")[0]
        SEEN[reason] = SEEN.get(reason, 0) + 1
        return
    raise odd.Rejected(f"test: accepted: {what}")


def damage_program(text: str) -> int:
    source = Path(odd.__file__).read_text(encoding="utf-8")
    for old, new in PROGRAM:
        odd.need(source.count(old) == 1, "test", f"not once in the program: {old!r}")
        copy = types.ModuleType("changed")
        copy.__file__ = odd.__file__
        sys.modules["changed"] = copy
        exec(compile(source.replace(old, new), "changed", "exec"), copy.__dict__)
        refusal(lambda: copy.check(text, SHORT, quiet=True), f"{old!r} -> {new!r}")
    return len(PROGRAM)


def changed_letters(line: str):
    for m in re.finditer(r"\b[abcd]\b", line):
        yield line[:m.start()] + "abcd"["abcd".index(m[0]) - 1] + line[m.end():], m.start()


def damage_draft(text: str) -> dict[str, int]:
    count = {}

    def section(name: str, changes) -> None:
        for new, what in changes:
            odd.need(new != text, "test", f"nothing changed: {what}")
            refusal(lambda: odd.check(new, SHORT, quiet=True), f"{name}: {what}")
            count[name] = count.get(name, 0) + 1

    def rows(name: str, change):
        a, b = text.index(f"<!-- BEGIN {name} -->"), text.index(f"<!-- END {name} -->")
        lines = text[a:b].split("\n")
        for j, ln in enumerate(lines):
            if j > 2 and ln.strip():
                for new in change(ln):
                    yield text[:a] + "\n".join(lines[:j] + ([] if new is None else [new]) + lines[j + 1:]) + text[b:], f"{ln} -> {new}"

    def family(ln):
        c = odd.cells(ln.replace("\\|", "/"))
        yield None
        yield from (new for new, at in changed_letters(ln) if at < ln.index(c[2]))          # the front
        for split in {"ab \\| cd", "ac \\| bd", "ad \\| bc"} - {c[3].replace("/", "\\|")}:
            yield ln.replace(c[3].replace("/", "\\|"), split)
        for use in filter(None, c[4].split(", ")):
            left = ", ".join(u for u in c[4].split(", ") if u != use)
            yield ln.replace(f"| {c[4]} |", f"| {left} |")

    def front(ln):
        c = odd.cells(ln)
        yield None
        yield from (new for new, at in changed_letters(ln))
        yield ln.replace("∅", "{b}") if c[1] == "∅" else ln.replace(c[1], "∅")
        for name in filter(None, c[3].split(", ")):
            yield ln.replace(name, "X1")

    def counts(ln):
        c = odd.cells(ln)
        for i in range(1, (SHORT + 1) // 2):
            yield "| " + " | ".join(c[:i] + [str(int(c[i]) + 1)] + c[i + 1:]) + " |"

    def entry(ln):
        yield None
        yield from (new for new, at in list(changed_letters(ln))[::4])

    def said():
        for m in odd.CLAIM.finditer(text):
            for i in [i for g in range(1, 8) if m[g] for i in range(m.start(g), m.end(g)) if text[i] in "abcd"]:
                yield text[:i] + "abcd"["abcd".index(text[i]) - 1] + text[i + 1:], f"{m[0]!r}, place {i - m.start()}"
            yield text[:m.start()] + text[m.end():], f"{m[0]!r} deleted"

    section("families", rows("FAMILIES", family))
    section("fronts", rows("FRONTS", front))
    section("counts", rows("COUNTS", counts))
    section("claims", said())
    section("example", (x for name in ("PATTERNS", "EXAMPLE") for x in rows(name, entry)))
    return count


def main(args: list[str]) -> int:
    if len(args) > 1 or args and not (args[0].isdigit() and int(args[0]) >= 3):
        print(__doc__)
        return 2
    t = time.time()
    try:
        text = odd.DRAFT.read_text(encoding="utf-8")
        table = odd.families(text)
        for k in range(3, (int(args[0]) if args else 11) + 1, 2):
            words, left = second_way(k, table)
            print(f"k = {k}: merge safe{", the merge of the page" * (k >= 5)}; {words} words refuted in a second way; {left} words left over; "
                  f"{time.time() - t:.0f} s", flush=True)
        odd.check(text, SHORT, quiet=True)
        n = damage_program(text)
        print(f"{n} false changes of the program refused; {time.time() - t:.0f} s", flush=True)
        count = damage_draft(text)
        print(f"{sum(count.values())} false changes of the draft refused: {', '.join(f'{k} {v}' for k, v in count.items())}")
        if not args:
            for s in (f"{n} false changes of the program", f"{sum(count.values())} false changes of this text"):
                odd.need(s in " ".join(text.split()), "test", f"the draft does not say: {s}")
    except (odd.Rejected, RejectedThere) as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
