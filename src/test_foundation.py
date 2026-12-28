"""Damage tests for src/check_foundation.py. Every change below makes something false, and the check named must refuse it for the reason
expected; a few tests compute a number in a second way or see that a harmless change is harmless.

Usage: python -m src.test_foundation             (about a minute)

1. free completions, merges, sets J, rows of paths, lists of L010; 2. patterns, classes and families of swaps; 3. the lemmas on random
triangulations; 4. numbers in a second way, and the admission of ring vertices in C4; 5. the tables of the draft L021 between its marks.
"""
from __future__ import annotations

import random
import re
import sys
from itertools import combinations
from math import comb

from src import check_foundation as F
from src import foundation as G
from src.foundation import (Conf, Extends, Refused, Sphere, all_blocks, arcs, blocks_of, check_completion, close_up, constant_words, divisions,
                            is_pattern, is_union, layered, need, pattern_from, patterns, read_data, settle, shape, shape_of, sides, swap)

DONE = {}

# An icosahedron with one region, 7 8 9, taken as the outer one, and a ring of six around it. (K1), (K2), (K4) and (K5) hold, but the
# triangle 7 8 9 has the other nine vertices inside, so (K3) is false.
SEPARATED = {1: [2, 7, 9, 6], 2: [3, 7, 1], 3: [4, 8, 7, 2], 4: [5, 8, 3], 5: [6, 9, 8, 4], 6: [1, 9, 5], 7: [1, 2, 3, 8, 12, 11, 10, 9],
             8: [17, 12, 7, 3, 4, 5, 9, 13], 9: [5, 6, 1, 7, 10, 14, 13, 8], 10: [11, 15, 14, 9, 7], 11: [12, 16, 15, 10, 7], 12: [8, 17, 16, 11, 7],
             13: [14, 18, 17, 8, 9], 14: [10, 15, 18, 13, 9], 15: [11, 16, 18, 14, 10], 16: [12, 17, 18, 15, 11], 17: [8, 13, 18, 16, 12],
             18: [15, 16, 17, 13, 14]}


def refused(kind, words, f, *args):
    try:
        f(*args)
    except Refused as e:
        need(any(w in str(e) for w in words.split("|")), f"{kind}: refused for another reason: {e}")
        DONE[kind] = DONE.get(kind, 0) + 1
        return
    raise SystemExit(f"NOT REFUSED: {kind} {args[1:] if len(args) > 1 else ''}")


def damaged(c, change):
    d = c.copy()
    change(d.rot)
    return Conf(d.r, d.rot, c.name)


def completions(D):
    refused("completion: a triangle of K with vertices inside", "K3: the triangle 7 8 9", check_completion, Conf(6, SEPARATED))
    for i in F.COVERED:
        c = D[i]
        for x in c.K:
            y = next(v for v in c.rot[x] if v > c.r)

            def drop(rot):
                rot[x].remove(y), rot[y].remove(x)
            refused("completion: an edge of K is missing", "K2|K3|K4", check_completion, damaged(c, drop))

            def turn(rot):
                rot[x][0], rot[x][1] = rot[x][1], rot[x][0]
            refused("completion: two neighbours exchanged", "K2", check_completion, damaged(c, turn))
        for a in range(1, c.r + 1):
            def one_way(rot):
                rot[a] = rot[a][:-1]
            refused("completion: an edge in one list only", "K1|K2", check_completion, damaged(c, one_way))

            def chord(rot):
                b = (a + 2) % c.r + 1
                rot[a].insert(1, b), rot[b].insert(1, a)
            refused("completion: a chord of the ring", "K1", check_completion, damaged(c, chord))


def merges(D):
    M = F.read_merges()
    for i in F.COVERED:
        c = D[i]
        for name, merge, table in M[i]:
            J = F.find_tree_sets(c, merge)
            for n, b in enumerate(merge):
                for p in b:
                    bad = [sorted(set(x) | {p % c.r + 1}) if m == n else [y for y in x if y != p % c.r + 1]
                           for m, x in enumerate(merge)]
                    refused("merge: two ring neighbours in a block", "proper|one ring vertex", F.check_shape_of_merge, c, bad)
                    refused("merge: ring neighbours can not be safe", "safety", F.check_safe, c, bad)
                for x in J[n]:
                    less = [set(j) - {x} if m == n else j for m, j in enumerate(J)]
                    refused("trees: one vertex less (the sets are smallest)", "trees", F.check_tree_sets, c, merge, less)
            if len(merge) == 2:
                refused("trees: the same set twice", "disjoint", F.check_tree_sets, c, merge, [set(c.K), set(c.K)])
                refused("trees: sets exchanged", "trees", F.check_tree_sets, c, merge, J[::-1])
                a, b = merge
                x = [[a[0], b[0]] + a[2:], [a[1]] + b[1:]]          # exchange one ring vertex of each
                if any(F.cross(set(p), set(q)) for p, q in [x]):
                    refused("merge: crossing blocks", "crossing|proper", F.check_shape_of_merge, c, x)
                    if len(x[0]) == 2 or F.find_tree_sets(c, x) is None:
                        DONE["merge: crossing blocks have no sets J"] = DONE.get("merge: crossing blocks have no sets J", 0) + 1
                    else:
                        raise SystemExit(f"NOT REFUSED: {i} {x}")
            for row in table or []:
                rows(c, merge, row)


def admission(D):
    """C4 of Lemma 3 admits a ring vertex only if its image is known to be different from those of BOTH ends. For all paths with at most 4
    edges in the 633 it makes no difference to ask this for one end only, so no result shows the condition. Here one pair, a ring
    vertex and one end, is made "not known to be different", for each path where the count of a side needs this ring vertex."""
    kind, right = "Lemma 3: a ring vertex counted for C4 that may have the image of one end", G.differ
    for i in F.COVERED:
        c = D[i]
        for u, w in combinations(range(1, c.r + 1), 2):
            for p in G.k_paths(c, u, w, 4):
                if not G.c4_path(c, p):
                    continue
                least = 2 if len(p) == 5 else 1
                for side in sides(c, p):
                    ring = [y for y in side if y <= c.r and c.nb[y] & set(p[1:-1])]
                    if sum(v > c.r for v in side) != least - 1 or len(ring) != 1:
                        continue
                    for end in (u, w):
                        G.differ = lambda c, a, b, bad={ring[0], end}: {a, b} != bad and right(c, a, b)
                        try:
                            need(not G.c4_path(c, p), f"NOT REFUSED: {kind}: {i}, {p}, {ring[0]} and {end}")
                        finally:
                            G.differ = right
                        DONE[kind] = DONE.get(kind, 0) + 1
                    need(G.c4_path(c, p), "admission: not restored")
    paths = 0
    for i, c in D.items():
        for u, w in combinations(range(1, c.r + 1), 2):
            for p in G.k_paths(c, u, w, 4) if w not in c.nb[u] else ():
                paths += 1
                one_end = min(map(sum, G.counts(c, p, lambda y: right(c, y, u) or right(c, y, w)))) >= (2 if len(p) == 5 else 1)
                need(one_end == G.c4_path(c, p), f"admission: one end is not enough for {i}, {p}; the text says that this never occurs")
    need(paths == 146108, f"admission: {paths} paths, not the number in the text")
    DONE["Lemma 3: one end or both, no difference for the paths in the 633"] = 1


def fillings():
    """The fillings of a hole with 3, 4 or 5 edges in a second way: all triangulations with no inner vertex or with one are reached from one
    of them by flips; those are kept whose inner vertex has degree at least 5."""
    turn = lambda t: min(t[i:] + t[:i] for i in range(3))

    def flips(start):
        seen, todo = set(), [frozenset(map(turn, start))]
        while todo:
            s = todo.pop()
            if s in seen:
                continue
            seen.add(s)
            at = {e: t for t in s for e in (t[:2], t[1:], (t[2], t[0]))}
            for a, b in at:
                if (b, a) in at:
                    x, y = (next(v for v in at[e] if v not in e) for e in ((a, b), (b, a)))
                    if (x, y) not in at and (y, x) not in at and frozenset((x, y)) not in edges:
                        todo.append(s - {at[a, b], at[b, a]} | {turn((x, a, y)), turn((y, b, x))})
        return seen
    for n in (3, 4, 5):
        hole = [f"v{i}" for i in range(n)]
        edges = {frozenset((hole[i], hole[i - 1])) for i in range(n)}
        plain = flips([(hole[0], hole[i], hole[i + 1]) for i in range(1, n - 1)])
        one = flips([(hole[i], hole[(i + 1) % n], "n") for i in range(n)])
        need((len(plain), len(one)) == {3: (1, 1), 4: (2, 5), 5: (5, 21)}[n], f"fillings: numbers for {n}: {len(plain)}, {len(one)}")
        want = plain | {s for s in one if sum("n" in t for t in s) >= 5}
        got = [frozenset(map(turn, x)) for x in G.fillings(hole)]
        need(len(got) == len(set(got)) and set(got) == want, f"NOT REFUSED: the fillings of a hole with {n} edges")
        DONE["second way: the fillings of a hole with n edges"] = DONE.get("second way: the fillings of a hole with n edges", 0) + 1


def rows(c, merge, row):
    cells = [x.strip() for x in row.strip("|").split("|")]
    make = lambda *x: "| " + " | ".join(x) + " |"
    if "C1" in cells[0]:
        for v in c.K:
            ends = [int(x) for x in cells[0].split(" ")[0:2] for x in [x.strip(",")]]
            if not all(v in c.nb[e] for e in ends):
                refused("row: wrong common neighbour", "common", F.check_row, c, merge, make(cells[0], f"common neighbour {v}", ""))
                break
        return
    a, b = cells[2].split("; ")
    refused("row: nothing counted on one side", "too few|two sides", F.check_row, c, merge, make(cells[0], cells[1], f"{a}; "))
    first = a.split(", ")[0]
    refused("row: a vertex counted on the other side too", "sides", F.check_row, c, merge,
            make(cells[0], cells[1], f"{a}; {b}, {first}" if "ring" not in b else f"{a}; {first}, {b}"))
    p = cells[1].split(", ")
    if len(p) > 3:
        refused("row: a path with a vertex left out", "path|too few|length|sides|admitted|inner", F.check_row, c, merge,
                make(cells[0], ", ".join(p[:1] + p[2:]), cells[2])) if int(p[2]) not in c.nb[int(p[0])] else None
    if "merged" in cells[0]:
        refused("row: merged pair called different", "kind", F.check_row, c, merge,
                make(cells[0].replace("merged (C4)", "in different blocks (C3)"), *cells[1:]))


def combinatorics():
    rng = random.Random(3)
    for k in range(1, 8):
        need(len(divisions(k)) == comb(3 * k, k) // (2 * k + 1), "number of divisions")
        need(len(set(map(frozenset, divisions(k)))) == len(divisions(k)), "divisions twice")
        DONE["second way: number of divisions"] = k
    for k in range(2, 6):
        for kind, s in F.families(k):
            for x in range(len(s)):
                less = s[:x] + s[x + 1:]
                need(any(not F.serves(less, b, 2 * k) for b in all_blocks(k)), f"{kind} with a swap less still serves")
                DONE["families: a swap less fails for some pattern"] = DONE.get("families: a swap less fails for some pattern", 0) + 1
        for cl in divisions(k):
            for p, q in combinations(cl, 2):
                # two classes made into one: refused as a union of classes if the pattern joins them, else it crosses or not
                if min(p) % 2 != min(q) % 2:
                    new = [c for c in cl if c not in (p, q)] + [p | q]
                    B = blocks_of(pattern_from(cl, k), k)
                    need(not all(is_union(b, new) for b in B), "a class with two types passes")
                    DONE["step 2: a class with two types"] = DONE.get("step 2: a class with two types", 0) + 1
    # crossing classes do not give a pattern, or its blocks are not unions
    for k in range(3, 6):
        for _ in range(200):
            n = 2 * k
            cl = {}
            for a in range(n):
                cl.setdefault((a % 2, rng.randrange(2)), set()).add(a)
            cl = [frozenset(x) for x in cl.values()]
            if any(F.cross(a, b) for a, b in combinations(cl, 2)):
                p = pattern_from(cl, k)
                need(not (is_pattern(p, k) and all(is_union(b, cl) for b in blocks_of(p, k))), "crossing classes pass")
                DONE["step 2: crossing classes"] = DONE.get("step 2: crossing classes", 0) + 1


def lists(D):
    L, M = F.read_lists(), F.read_merges()
    for i, entries in L.items():
        c, merge, ext = D[i], M[i][0][1], Extends(D[i])
        check = lambda e: F.check_list(c, merge, e, ext, i)
        for n, (w, split, k, kind, swaps) in enumerate(entries):
            put = lambda s, w=w, k=k: entries[:n] + [(w, split, k, kind, s)] + entries[n + 1:]
            refused("list: k changed", ": k", check, put(swaps, k=k + 1))
            for m, (U, result, why) in enumerate(swaps):
                one = lambda *x: put(swaps[:m] + [x] + swaps[m + 1:])
                refused("list: a line less", "allows none", check, put(swaps[:m] + swaps[m + 1:]))
                bad = result[:-1] + next(x for x in "abcd" if x != result[-1])
                refused("list: a letter of the result", "swap at", check, one(U, bad, why))
                refused("list: a ring vertex less in the swap", "swap at", check, one(U - {min(U)}, result, why))
                if why.startswith("E "):
                    for p in range(len(c.K)):
                        v = c.K[p]
                        ring = {result[y - 1] for y in c.nb[v] if y <= c.r} | {why[2:][y - c.r - 1] for y in c.nb[v] if y > c.r}
                        x = sorted(ring)[0]
                        refused("list: a colour of a neighbour", "colouring", check, one(U, result, "E " + why[2:][:p] + x + why[2:][p + 1:]))
                elif why.startswith("entry"):
                    refused("list: an entry that is not earlier", "entry", check, one(U, result, f"entry {n + 1}"))
        if any(w.startswith("entry") for e in entries for _, _, w in e[4]):
            for n in range(len(entries)):
                used = any(why.startswith(f"entry {n + 1}") and not why[7:].strip()[0:1].isdigit() for e in entries for _, _, why in e[4])
                if used:
                    gone = entries[:n] + entries[n + 1:]
                    refused("list: an entry that is used is missing", "entry", check, gone)


def real(D):
    M = F.read_merges()
    rng = random.Random(7)
    for i in F.COVERED:
        c = D[i]
        for t in range(6):
            block = {x: x for x in range(1, c.r + 1)}
            s, ell = close_up(c, block, rng)
            name = lambda v: v if v > c.r else ell[v]
            # the two sides exchanged for one vertex
            u, w = 1, 1 + c.r // 2
            P = F.random_k_path(c, u, w, rng)
            K = set(c.K)
            H = {v: s.nb[v] - K for v in s.nb if v not in K}
            R = F.path_in(H, set(H), ell[u], ell[w], rng)
            C = [name(v) for v in P] + R[::-1][1:-1]
            small, big = sides(c, P), s.two_sides(C)
            F.test_sides(small, big, name, set(C), c.r)
            a, b = [sorted(v for v in x if name(v) not in C) for x in small]
            if len(a) > 1:
                refused("Lemma 2: a vertex on the wrong side", "sides", F.test_sides,
                        [set(a[1:]), set(b) | {a[0]}], big, name, set(C), c.r)
            # two names of the outside exchanged
            wrong = dict(ell)
            wrong[1], wrong[4] = ell[4], ell[1]
            refused("Lemma 1: two images exchanged", "Lemma 1", F.test_on_sphere, c, s, wrong, rng)
        # merging two ring neighbours gives a loop
        J = F.find_tree_sets(c, M[i][0][1])
        s, ell = close_up(c, {x: x for x in range(1, c.r + 1)}, rng)
        b = M[i][0][1][0]
        q = b[0] % c.r + 1
        if q not in [x for m in M[i][0][1] for x in m] and c.nb[q] & set(J[0]):
            refused("Lemma 4: ring neighbours merged", "loop", F.contract_merge, c, s, ell, [b + [q]] + M[i][0][1][1:], J)
        # swaps at arcs that are not unions of classes do not give colourings
        H = {v: s.nb[v] - set(c.K) for v in s.nb if v not in set(c.K)}
        for _ in range(10):
            f = F.random_colouring(H, H, rng)
            if f:
                word = "".join(f[ell[x]] for x in range(1, c.r + 1))
                A = arcs(word, "ab|cd")
                comp = F.chains(H, f, "ab|cd")
                for a in range(len(A)):
                    for b_ in range(a + 2, len(A), 2):
                        if comp[ell[A[a][0]]] == comp[ell[A[b_][0]]]:
                            moved = {comp[ell[A[a][0]]]}
                            g = "".join(({"a": "b", "b": "a", "c": "d", "d": "c"}[f[ell[x]]] if comp[ell[x]] in moved
                                         else f[ell[x]]) for x in range(1, c.r + 1))
                            need(g != swap(word, "ab|cd", set(A[a])), "one arc of a class swapped alone")
                            DONE["Lemma 5: one arc of a longer class"] = DONE.get("Lemma 5: one arc of a longer class", 0) + 1
    # crossing identifications can not be drawn
    c = D[107]
    try:
        close_up(c, {**{x: x for x in range(1, 14)}, 9: 3, 12: 6}, rng)
    except Refused:
        DONE["sphere: crossing identification"] = 1
    else:
        raise SystemExit("NOT REFUSED: crossing identification")
    # a sphere with a triangle missing
    s, ell = layered(D[45], {x: x for x in range(1, 11)}, 1)
    for t in range(0, len(s.t), 7):
        refused("sphere: a triangle missing", "sphere|not", lambda: Sphere(s.t[:t] + s.t[t + 1:]).check())
    # a short circuit put into the examples for 107 is found
    s, ell = layered(c, {**{x: x for x in range(1, 14)}, 9: 3}, 1)
    need(s.short_circuit() is None, "the example")
    for t in range(0, len(s.t), 5):
        z = Sphere(s.t)
        z.insert(t, "new")
        need(z.short_circuit(), "a vertex of degree 3 is not found")
        DONE["short circuits: a vertex of degree 3"] = DONE.get("short circuits: a vertex of degree 3", 0) + 1


def second_ways(D):
    for i in F.COVERED:
        c = D[i]
        if c.r <= 11:
            ext = Extends(c)
            n = sum(ext(w) for w in constant_words(c.r, []))
            need(n == c.extendable, f"{i}: {n} words extend, RSST print {c.extendable}")
            DONE["second way: number of words that extend, as RSST print it"] = \
                DONE.get("second way: number of words that extend, as RSST print it", 0) + 1
    # with a list shortened to its non-helpers something stays (12 and 24)
    M = F.read_merges()
    for i in (12, 24, 27, 38, 48):
        need(settle(D[i], M[i][0][1])[2], f"{i}: helpers are not needed")
        DONE["words: without helpers something stays"] = DONE.get("words: without helpers something stays", 0) + 1


def shapes(D):
    """The standard form: the same after renumbering and reflecting, another one after a change of a degree or of the drawing."""
    rng = random.Random(3)
    need(len({shape_of(c) for c in D.values()}) == len(D), "two of the 633 with one shape")
    for i in F.COVERED:
        c = D[i]
        degree = {x: len(c.rot[x]) for x in c.K}
        rot = {x: [y for y in c.rot[x] if y > c.r] for x in c.K}
        new = dict(zip(c.K, rng.sample(range(100, 200), len(c.K))))
        for turn in (1, -1):
            other = {new[x]: [new[y] for y in row][::turn] for x, row in rng.sample(sorted(rot.items()), len(rot))}
            need(shape({new[x]: d for x, d in degree.items()}, other) == shape_of(c), f"{i}: renumbered")
            DONE["shape: renumbered or reflected, the same"] = DONE.get("shape: renumbered or reflected, the same", 0) + 1
        for x in c.K:
            need(shape({**degree, x: degree[x] + 1}, rot) != shape_of(c), f"{i}: another degree at {x}")
            DONE["shape: another degree"] = DONE.get("shape: another degree", 0) + 1
            if len(rot[x]) > 3:
                row = [rot[x][1], rot[x][0]] + rot[x][2:]
                need(shape(degree, {**rot, x: row}) != shape_of(c), f"{i}: another order at {x}")
                DONE["shape: another order around a vertex"] = DONE.get("shape: another order around a vertex", 0) + 1


def text(D):
    """Every row of every marked table gone, doubled, or with one letter or digit changed; every mark gone."""
    for part in (F.part_merges, F.part_different, F.part_families, F.part_credit):
        part(D)
    whole, want = F.TEXT.read_text(encoding="utf-8"), F.tables(D)
    F.compare_text(whole, want)
    rng = random.Random(5)
    for name in [*want, "RESTS"]:
        mark = f"<!-- BEGIN {name} -->\n"
        part = F.marked(whole, name)
        at = whole.index(mark) + len(mark)
        put = lambda new, at=at, part=part: whole[:at] + new + whole[at + len(part):]
        refused("text: a mark is gone", "marks", F.compare_text, whole.replace(mark, ""), want)
        rows = part.split("\n")
        for n, row in enumerate(rows):
            if name == "RESTS" and n < 2:
                continue                                          # only the configurations are read there
            if row:
                refused("text: a row less", name, F.compare_text, put("\n".join(rows[:n] + rows[n + 1:])), want)
                refused("text: a row twice", name, F.compare_text, put("\n".join(rows[:n + 1] + rows[n:])), want)
            places = [m.start() for m in re.finditer(r"\w", row)]
            if name == "RESTS":
                a = row.index("|", 1)
                places = [x for x in places if a < x < row.index("|", a + 1)]
            for x in rng.sample(places, min(len(places), 6)):
                new = rng.choice([y for y in ("0123456789" if row[x].isdigit() else "abcdxyz") if y != row[x]])
                refused("text: a letter or a digit", name, F.compare_text, put("\n".join(rows[:n] + [row[:x] + new + row[x + 1:]] + rows[n + 1:])), want)
    rests = F.marked(whole, "RESTS")
    for old, new in (("Walk Lemma for 48 and 350", "Walk Lemma for 350"), ("List Lemma for 48, ", ""), ("Walk Lemma, Parity fact", "Walk Lemma"),
                     ("| 1–5, 6 (b) | Walk Lemma |", "| 1–5, 6 (b) | Parity fact |"), ("Walk Lemma for 48 and 350", "Walk Lemma for 27, 48 and 350")):
        need(old in rests, f"the test of RESTS is out of date: {old}")
        refused("text: RESTS: a tool too few or a wrong one", "tools", F.compare_text, whole.replace(rests, rests.replace(old, new, 1)), want)
    refused("text: a file that does not exist", "does not exist", F.compare_text, whole.replace("draft-L016-odd-fans.md", "draft-L016-odd.md"), want)


def main():
    D = read_data()
    completions(D), merges(D), admission(D), fillings(), combinatorics(), lists(D), real(D), second_ways(D), shapes(D), text(D)
    for k, v in DONE.items():
        print(f"  {k}: {v}")
    print(f"{sum(DONE.values())} tests, all as expected")


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    main()
