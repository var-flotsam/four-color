"""Damage tests for src/check_foundation_lists.py: one change at a time, and the check must refuse it, for the reason expected where one is named.

Usage: python -m src.test_foundation_lists [show]       (under a minute; exit code 0 only if every test comes out as said)

1. The files with at most 60 by List and the case table of 26: rows of paths, added edges, colours, rings, names of lemmas, cases, swaps,
Rule R, turned places, lines by symmetry, tables of sides. 2. The sets J, the shapes, sets of vertices with two walks around them. 3. Single
conditions of the tools, for paths, places and readings, that no change of a file shows. 4. The quotations in section 5 of the draft L021b.
5. Its tables and numbers. The files on disk are not touched. Twelve changes of a list are true and are accepted; with "show" they are printed.
6. The same for the files, the libraries, the table and the numbers of L023, counted apart; three changes there are true. 7. The same for the
four files of L023, section 11, again apart, with the swaps and case steps on places.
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
from src.test_foundation import SEPARATED

done, accepted = Counter(), {}

# True changes. 10 rows of paths serve only the count of another path, and the program finds the pair again; at 2 tests for two unmerged ends
# either end will do. 9 quotations stand in paragraphs that name no old base, or beside another quotation.
MAY = {"row left out": 10, "two unmerged ends: the other end": 2, "passages: a quotation left out": 9}
# The lists of L023: one such row (177: 5, 8) and one such end (392: 8-12), and one colour outside a part that can be another one as well
# (93: 21 = d in place of c; its neighbours in K have the colours a and b, and those on the ring too).
MAY_12 = {"row left out": 1, "two unmerged ends: the other end": 1, "Rule P: a colour": 1}

# The four of section 11.
MAY_SECOND: dict = {}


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


def lists(C, libs, rng, files):
    for d, k, f in files:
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
            if (m[4], m[5].count(",")) in (("C3", 5), ("C4", 4)):             # two are asked for on each side: name one only
                for one in T.counted(a):
                    put(row, row.replace(m[6], f"{one}; {b}" if one > c.r else f"ring {one}; {b}"), f"row: one vertex on a side, {m[4]}", "few")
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
    # Rule R: one of the words above left out
    for t in re.finditer(r"^([PQ]\d+ in place \d+\. [abcd]+  R (?:in place \d+ )?gives )(.*)$", text, re.M):
        given = t[2].split(" and ")
        for i in range(len(given)):
            put(t[0], t[1] + " and ".join(given[:i] + given[i + 1:]), "Rule R: a word above left out", "the words above", start=t.start())
    # a place turned by another symmetry of K, or by none
    for t in re.finditer(r"( turned by )([\d ]+)$", text, re.M):
        for s in [None] + [x for x in T.completion(c).symmetries() if x != T.numbers(t[2])]:
            put(t[0], t[1] + " ".join(map(str, s)) if s else "", "place: turned by another symmetry", "another place", start=t.start())
    # lines by symmetry: the reading turned by one, a letter changed
    if d != "case_tables" and "\nby symmetry\n" in text:
        for t in re.finditer(r"^([abcd]+)( is |: ).*, read ([\d ]+)\)$", text[text.index("\nby symmetry\n"):], re.M):
            at, x = text.index("\nby symmetry\n") + t.start(), t[3].split()
            put(t[0], t[0].replace(f"read {t[3]})", f"read {' '.join(x[1:] + x[:1])})"), "by symmetry: reading turned by one", start=at)
            put(t[0], change_letter(t[1], rng.randrange(len(t[1])), rng) + t[0][len(t[1]):], "by symmetry: a letter", start=at)
    # tables of sides: a vertex moved to another side, so that an edge joins two sides; a ring vertex left out of an arc
    if d != "case_tables":
        S = T.completion(c)
        sides = list(re.finditer(r"^side ([\d ]+), arc ([\d ]+)$", text, re.M))
        for s in sides:
            for x in s[1].split():
                if any(y in S.rows[x] for y in s[1].split() if y != x):
                    o = next(z for z in sides if z is not s)
                    new = {s[0]: f"side {' '.join(y for y in s[1].split() if y != x)}, arc {s[2]}", o[0]: f"side {o[1]} {x}, arc {o[2]}"}
                    changed = re.sub(r"^side .*$", lambda z: new.get(z[0], z[0]), text, flags=re.M)
                    refused("sides: a vertex moved to another side", (name, x), lambda: whole(changed), "an edge between two")
            for x in s[2].split():
                put(s[0], f"side {s[1]}, arc {' '.join(y for y in s[2].split() if y != x)}", "sides: a ring vertex less in an arc", start=s.start())
    # sets J: one vertex less; a vertex in two sets
    J = T.find_sets(c, merge, edges)
    if J:
        for b, s in J.items():
            for v in s:
                refused("sets J: a vertex less", (name, b, v), lambda: T.check_sets(c, merge, edges, {**J, b: tuple(x for x in s if x != v)}),
                        r"\(iii\)|\(iv\)")
        if len(J) > 1:
            refused("sets J: a common vertex", name, lambda: T.check_sets(c, merge, edges, {**J, next(iter(J)): tuple(c.K)}), "meet")


def conditions(C, libs, files):
    """Conditions of the tools that no file shows, each by itself, on the first cases that there are."""
    refused("completion: a triangle of K with vertices inside", 0, lambda: T.check_completion(T.Conf(0, 6, SEPARATED)), r"K3: the triangle \(7, 8, 9\)")
    # paths: a ring vertex whose image differs from that of one end only (C4); two ring vertices without a common neighbour (both)
    for kind, edges, name, limit in (("C4", 3, "path: a ring vertex that differs from one end only", 200),
                                     ("C4", 4, "path: two ring vertices without a common neighbour, C4", 100),
                                     ("C3", 5, "path: two ring vertices without a common neighbour, C3", 100)):
        for c in C.values():
            for u, w in combinations(range(1, c.r + 1), 2):
                if w in c.nb[u] or done[name] >= limit:
                    continue
                for path in T.paths(c, u, w, edges):
                    if len(path) != edges + 1:
                        continue
                    s = [sorted(x) for x in T.sides_of(c, path)]
                    for one, other in (s, s[::-1]):
                        inner = [v for v in other if v > c.r]
                        if len(inner) < 2:                       # the other side is in order
                            continue
                        ring = [y for y in one if y <= c.r]
                        if edges == 3:
                            for y in ring:
                                if T.differ(c, y, u) != T.differ(c, y, w):
                                    refused(name, (c.number, path, y), lambda: T.check_printed(c, kind, path, [[y], inner]), "is not admitted")
                        else:
                            ends = (lambda y: T.common(c, y, u) or T.common(c, y, w)) if kind == "C3" else \
                                (lambda y: T.differ(c, y, u) and T.differ(c, y, w))
                            for y, z in combinations([y for y in ring if ends(y)], 2):
                                if not set(c.nb[y]) & set(c.nb[z]) & set(c.K):
                                    refused(name, (c.number, path, y, z), lambda: T.check_printed(c, kind, path, [[y, z], inner]), "too few")
    foreign_facts(C, libs, files)


def foreign_facts(C, libs, files):
    # facts: one that is known at a place, cited at another place; a reading that is no symmetry, for a word that has the letters
    for d, k, f in files:
        if d == "case_tables":
            continue
        text = f.read_text(encoding="utf-8")
        book, _ = Ch.read_file(d, k, text, C[Ch.reducer_of(text)[0]], libs)
        for name, (at, u) in book.local.items():
            T.check_reason(book, at, u, name)
            for other, (shape, _) in book.places.items():
                if other != at and shape.q == len(u):
                    refused("place: a fact of another place", (f.name, name, other), lambda: T.check_reason(book, other, u, name), f"^{name}: ")
        q = book.top.q
        turns = [tuple((s + e * i) % q + 1 for i in range(q)) for s in range(q) for e in (1, -1)]
        for name, words in list(book.main.items())[:1]:
            u = min(words)
            for t in turns:
                w = "".join(u[t.index(i)] for i in range(1, q + 1))
                if t in book.top.symmetries():
                    T.check_reason(book, None, w, name, u, t)
                else:
                    refused("reading: no symmetry", (f.name, name, t), lambda: T.check_reason(book, None, w, name, u, t), "is no symmetry")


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


def walks(C):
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


def text_12(rng, whole, found, name="SETS"):
    """The table and the numbers of L023, section 3 or section 11."""
    part = Ch.marked(whole, name)
    rows = part.split("\n")
    for i, row in enumerate(rows):
        put = lambda new: whole.replace(part, "\n".join(rows[:i] + new + rows[i + 1:]))
        refused("text: a row less", row, lambda: Ch.compare_text(put([]), found), name)
        for m in rng.sample(there := list(re.finditer(r"\d", row)), min(3, len(there))):
            new = row[:m.start()] + str((int(m[0]) + 1) % 10) + row[m.end():]
            refused("text: a digit", row, lambda: Ch.compare_text(put([new]), found), name)
    t = Ch.flat(whole)
    for kind in ("numbers", "real"):
        for want in found[kind]:
            for m in re.finditer(r"\d+", want):
                new = want[:m.start()] + str(int(m[0]) + 1) + want[m.end():]
                refused("text: a number", want, lambda: Ch.compare_text(t.replace(want, new), {kind: found[kind]}), "does not say")


def outcome(may, show):
    """Prints what was done since the last call; True if something is not as expected."""
    bad = False
    for kind, n in done.items():
        a = accepted.get(kind, [])
        print(f"{kind}: {n}, accepted {len(a)}")
        wrong = len(a) != may.get(kind, 0)
        bad |= wrong
        for x in a if show or wrong else ():
            print("   ", x)
    return bad


def main(show):
    C, rng = T.configurations(), random.Random(7)
    every = Ch.libraries()
    ours = [{k for _, k in x} for x in (Ch.FOLDERS_12, Ch.FOLDERS_SECOND)]
    libs_12, libs_second = ({k: v for k, v in every.items() if k in x} for x in ours)
    libs = {k: v for k, v in every.items() if k not in ours[0] | ours[1]}
    try:
        files = list(Ch.files())
        lists(C, every, rng, files), conditions(C, every, files), shapes(C, libs, rng), walks(C), passages(), text(C, rng)
        print("== L012 to L018, L021b")
        bad = outcome(MAY, show)
        n, tests = sum(map(len, accepted.values())), sum(done.values())
        if f"({tests} tests, " not in Ch.TEXT.read_text(encoding="utf-8"):
            print("the draft L021b, section 6, gives another number of tests")
            bad = True
        done.clear(), accepted.clear()
        files = list(Ch.files_12())
        lists(C, every, rng, files), foreign_facts(C, every, files), shapes(C, libs_12, rng)
        whole = Ch.TEXT_12.read_text(encoding="utf-8")
        text_12(rng, whole, Ch.found_12())
        print("== L023")
        bad |= outcome(MAY_12, show)
        n_12, tests_12 = sum(map(len, accepted.values())), sum(done.values())
        done.clear(), accepted.clear()
        files = list(Ch.files_12(Ch.FOLDERS_SECOND))
        lists(C, every, rng, files), foreign_facts(C, every, files), shapes(C, libs_second, rng)
        text_12(rng, Ch.section_second(whole), Ch.found_second(), "SETS SECOND")
        print("== L023, section 11")
        bad |= outcome(MAY_SECOND, show)
    except Refused as e:
        print("FAILED:", e)
        return 1
    n_2 = sum(map(len, accepted.values()))
    print(f"{tests} tests, {tests_12} for L023 and {sum(done.values())} for its section 11, " + ("NOT all as expected" if bad else
          f"all as expected; {n}, {n_12} and {n_2} changes accepted, as listed in MAY, MAY_12 and MAY_SECOND"))
    return int(bad)


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main("show" in sys.argv[1:]))
