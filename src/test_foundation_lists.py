"""Damage tests for src/check_foundation_lists.py: one change at a time, and the check must refuse it, for the reason expected where one is named.

Usage: python -m src.test_foundation_lists [show]       (under a minute; exit code 0 only if every test comes out as said)

1. The files with at most 60 by List and the case table of 26: rows of paths, added edges, colours, rings, names of lemmas, cases, swaps.
2. The sets J, the shapes, sets of vertices with two walks around them. 3. The quotations in section 5 of the draft L021b. 4. Its tables
and numbers. The files on disk are not touched. Twelve changes of a list are true and are accepted; with "show" they are printed.
"""
from __future__ import annotations

import random
import re
import sys
from collections import Counter
from itertools import combinations

from src import check_foundation_lists as Ch
from src import foundation_lists as T
from src.foundation import Refused, need

done, accepted = Counter(), {}

# True changes. 10 rows of paths serve only the count of another path, and the program finds the pair again; at 2 tests for two unmerged ends
# either end will do. 9 quotations stand in paragraphs that name no old base, or beside another quotation.
MAY = {"row left out": 10, "two unmerged ends: the other end": 2, "passages: a quotation left out": 9}


def refused(kind, where, f, wanted=None):
    done[kind] += 1
    try:
        f()
    except Refused as e:
        need(not wanted or re.search(wanted, str(e)), f"{kind} {where}: refused for another reason: {e}")
        return True
    accepted.setdefault(kind, []).append(where)
    return False


def change_letter(x, i, rng):
    return x[:i] + rng.choice([y for y in "abcd" if y != x[i]]) + x[i + 1:]


def lists(C, libs, rng):
    for d, k, f in Ch.files():
        text = f.read_text(encoding="utf-8")
        if Ch.printed_list_count(d, text) <= Ch.LIMIT or (d == "case_tables" and "026" in f.name):
            one_list(C, libs, rng, d, k, f.name, text)


def one_list(C, libs, rng, d, k, name, text):
    number, merge, edges, paths, ends = Ch.reducer_of(text)
    c = C[number]

    def whole(t):
        _, m, e, p, z = Ch.reducer_of(t)
        T.check_reducer(c, m, e, T.read_rows(c, p), z)
        Ch.read_file(d, k, t, c, libs)

    def put(old, new, kind, wanted=None, start=0):
        need(old != new, "test: nothing changed")
        i = text.index(old, start)
        return refused(kind, (name, old.strip()[:90], new.strip()[:90]), lambda: whole(text[:i] + new + text[i + len(old):]), wanted)
    # rows of paths: leave one out; name a vertex of the path itself; count one side twice
    for row in paths:
        put(row + "\n", "", "row left out", r"no row|\(iv\)|\(ii\)")
        m = re.match(T.ROW, row)
        if m[4] != "C1":
            a, b = m[6].split("; ")
            put(row, row.replace(m[6], f"{b}; {m[5].split(', ')[1]}"), "row: vertex of the path counted", "side|few")
            put(row, row.replace(m[6], f"{a}; {a}"), "row: one side counted twice", "side|few")
    for (e, b), z in ends.items():
        other = e[0] if z == e[1] else e[1]
        old = f"{e[0]}-{e[1]} and {{{', '.join(map(str, [x for x in merge if frozenset(x) == b][0]))}}}: {z}"
        put(old, old[:old.rindex(" ") + 1] + str(other), "two unmerged ends: the other end")
        put(old + "\n", "", "two unmerged ends: line left out", "no end named")
    # an added edge that crosses a block, or lies inside one
    m = re.search(r"^added edges .*$", text, re.M)[0]
    b = max(merge, key=len)
    put(m, f"added edges {b[0]}-{b[1]}", "added edge inside a block", "inside|format|no row|number")
    x, y = b[0], b[-1]
    within = [p for p in range(x + 1, y) if p not in b]
    outside = [q for q in range(1, c.r + 1) if q < x or q > y]
    if within and outside:
        put(m, f"added edges {within[0]}-{outside[0]}", "added edge that crosses a block", "cross|inside")
    # colours after E, in results and swaps
    for t in re.finditer(r"  E ([abcd]+)", text):
        put(t[0], "  E " + change_letter(t[1], rng.randrange(len(t[1])), rng), "colour after E changed", start=t.start())
    # lines of Rule P
    for t in re.finditer(r"^( *(?:[bcad]+|h = [abcd]) by |.*?)(part [\w ]+, colours .*)$", text, re.M):
        line = t[2]
        g = re.search(r"colours (.*), ring (.*) shows (\w+): ([PQ]\d+)", line)
        ring = g[2].split()
        new_ring = lambda r: line.replace(f"ring {g[2]} shows", "ring " + " ".join(r) + " shows")
        put(line, new_ring(ring[1:] + ring[:1]), "Rule P: ring turned by one", start=t.start())
        i = rng.randrange(len(ring) - 1)
        put(line, new_ring(ring[:i] + [ring[i + 1], ring[i]] + ring[i + 2:]), "Rule P: two of the ring exchanged", start=t.start())
        put(line, line.replace(f"shows {g[3]}", "shows " + change_letter(g[3], rng.randrange(len(g[3])), rng)), "Rule P: letter on the ring",
            start=t.start())
        col = g[1].split(", ")
        i = rng.randrange(len(col))
        put(line, line.replace(g[1], ", ".join(col[:i] + [change_letter(col[i], len(col[i]) - 1, rng)] + col[i + 1:])), "Rule P: a colour",
            start=t.start())
        other = rng.choice([z for z in libs.get(k, {}) if z != g[4]] or ["P99"])
        put(line, line.replace(f": {g[4]}", f": {other}"), "Rule P: another lemma", start=t.start())
    # cases: one result left out; the condition turned round
    for t in re.finditer(r"^( {8}(?:E|part|step|[PQ]\d)[^:\n]*: )(.*)$", text, re.M):
        res = T.split_results(t[2])
        i = rng.randrange(len(res))
        rest = res[:i] + res[i + 1:]
        put(t[0] + "\n", (t[1] + ", ".join(rest) + "\n") if rest else "", "case: a result left out", "leads to|last case", start=t.start())
    for t in re.finditer(r"^     if \d+ (~|!~) \d+", text, re.M):
        put(t[0], t[0].replace(" !~ ", " # ").replace(" ~ ", " !~ ").replace(" # ", " ~ "), "case: condition turned round", start=t.start())
    # swaps of a window, fan or tail family: one left out
    for t in re.finditer(r"^ {5}\d[\d ]*  [abcd]+  .*\n", text, re.M):
        if d != "case_tables":
            put(t[0], "", "family: a swap left out", "without a swap", start=t.start())
    # sets J: one vertex less; a vertex in two sets
    J = T.find_sets(c, merge, edges)
    if J:
        for b, s in J.items():
            for v in s:
                refused("sets J: a vertex less", (name, b, v), lambda: T.check_sets(c, merge, edges, {**J, b: tuple(x for x in s if x != v)}),
                        r"\(iii\)|\(iv\)")
        if len(J) > 1:
            refused("sets J: a common vertex", name, lambda: T.check_sets(c, merge, edges, {**J, next(iter(J)): tuple(c.K)}), "meet")


def shapes(C, libs, rng):
    for lib in libs.values():
        for lname, lemma in lib.items():
            q, rows = lemma.shape.q, lemma.shape.rows
            for x, row in rows.items():
                i = rng.randrange(len(row))
                new = list(row)
                new[i], new[(i + 1) % len(row)] = new[(i + 1) % len(row)], new[i]
                refused("shape: two neighbours exchanged", lname, lambda: T.Shape(q, {**rows, x: new}).check(), "shape")
                refused("shape: a neighbour left out", lname, lambda: T.Shape(q, {**rows, x: row[:i] + row[i + 1:]}).check(), "shape")
    # sets of vertices with two walks around them, for ring sizes up to 11: exactly those whose complement falls apart
    for c in C.values():
        if c.r > 11:
            continue
        S = T.completion(c)
        inner = {str(x): [str(y) for y in c.nb[x] if y > c.r] for x in c.K}
        every = {str(v): [str(w) for w in c.nb[v]] for v in c.rot}
        for n in range(1, len(S.L)):
            for part in combinations(S.L, n):
                if not T.connected(part, inner):
                    continue
                if T.connected(set(every) - set(part), every):
                    T.walk_around(S, part)
                else:
                    refused("sets with two walks around them", (c.number, part), lambda: T.walk_around(S, part), "more than one walk")
    # the example of L008, section 1: the part 10 11 12 13 of configuration 5 has the ring vertex 1 twice on its ring, and is placed
    S = T.completion(C[5])
    s, mu = T.own_shape(S, "10 11 12 13".split(), [2, 3, 4, 5, 6, 7, 8, 1, "9", 1])
    need(s.q == 10 and len(T.placings(s, S, [(mu[i],) for i in range(1, 11)])) == 1, "the example of configuration 5")


def passages():
    Q, P = Ch.quotations(Ch.TEXT.read_text(encoding="utf-8")), {d: Ch.paragraphs(d) for d in Ch.DRAFTS}
    Ch.compare_passages(Q, P)
    for d in Ch.DRAFTS:
        for kind in ("change", "stay"):
            for i, q in enumerate(Q[d][kind]):
                for what, new in (("a quotation left out", []), ("a quotation changed", [q[:-1] + "#"])):
                    R = {**Q, d: {**Q[d], kind: Q[d][kind][:i] + new + Q[d][kind][i + 1:]}}
                    refused("passages: " + what, (d, q), lambda: Ch.compare_passages(R, P), "not named" if not new else "does not say")
        for word in ("L004", "L007", "L008", "(3.3)", "Lemma 1 of L012"):
            refused("passages: a new paragraph with an old base", (d, word),
                    lambda: Ch.compare_passages(Q, {**P, d: P[d] + [f"This uses {word}."]}), "not named")


def text(C, rng):
    whole = Ch.TEXT.read_text(encoding="utf-8")
    Ch.part_text(C)
    for name in ("SETS", "CREDIT"):
        part = Ch.marked(whole, name)
        rows = part.split("\n")
        for i, row in enumerate(rows):
            put = lambda new: whole.replace(part, "\n".join(rows[:i] + new + rows[i + 1:]))
            refused("text: a row less", (name, row), lambda: Ch.compare_text(put([]), Ch.FOUND), name)
            places = [m.start() for m in re.finditer(r"\d", row)]
            for x in rng.sample(places, min(3, len(places))):
                new = str((int(row[x]) + 1) % 10)
                refused("text: a digit", (name, row), lambda: Ch.compare_text(put([row[:x] + new + row[x + 1:]]), Ch.FOUND), name)
    t = Ch.flat(whole)
    for kind in ("numbers", "real", "credit"):
        for want in Ch.FOUND[kind]:
            for m in re.finditer(r"\d+", want):
                new = want[:m.start()] + str(int(m[0]) + 1) + want[m.end():]
                refused("text: a number", want, lambda: Ch.compare_text(t.replace(want, new), {kind: Ch.FOUND[kind]}), "does not say")
    refused("text: a file that does not exist", "", lambda: Ch.compare_text(whole.replace("(draft-L021-one-foundation.md)", "(draft-L021-one.md)"),
                                                                           Ch.FOUND), "does not exist")


def main(show):
    C, rng = T.configurations(), random.Random(7)
    libs = Ch.libraries()
    try:
        lists(C, libs, rng), shapes(C, libs, rng), passages(), text(C, rng)
    except Refused as e:
        print("FAILED:", e)
        return 1
    bad = False
    for kind, n in done.items():
        a = accepted.get(kind, [])
        print(f"{kind}: {n}, accepted {len(a)}")
        wrong = len(a) != MAY.get(kind, 0)
        bad |= wrong
        for x in a if show or wrong else ():
            print("   ", x)
    n = sum(map(len, accepted.values()))
    print(f"{sum(done.values())} tests, " + ("NOT all as expected" if bad else f"all as expected; {n} changes accepted, as listed in MAY"))
    return int(bad)


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main("show" in sys.argv[1:]))
