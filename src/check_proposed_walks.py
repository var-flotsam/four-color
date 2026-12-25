"""Check notes/proposed-lemma-short-walks.md: 21 configurations on one foundation.

Usage:
  python -m src.check_proposed_walks [rmax]        families followed for rings with at most rmax vertices, default 13 (about 10 seconds; 15 takes two minutes)

The exit code is 0 only if all is right. The text is looked for in notes/, and after it has been moved as lemmas/L*-short-walks.md.

READ FROM THE TEXT: everything between marks BEGIN and END but the box at the head and the last section. That is: the parts, the numbers
under "Covers" and the tally; for each configuration the lists of neighbours, the merge with the sets J, the paths with what is counted on
their sides, the rule, the list with every split, family, swap, new word, colouring and reference; for 21 also the picture, the walks left
over and the table with all patterns; for Theorems 2 to 4 and section 15 the fronts with their pictures, the lists of 45, 105 and 396, sets J, paths, states, tables of cases and members;
Theorems 1 to 5 word by word. NOT READ, so that a false change is accepted: all other prose, that is, the definitions, the reasons in
the cases, Lemmas 1 to 10 with their proofs, the examples in words, and the pictures in sections 2 to 7 but that of 21.

What is done:
  1 lists      (K1) to (K5); the box is the configuration with this number in data/rsst/unavoidable.conf; each pair of the merge is settled
               by a printed path or by Lemma 8, whose conditions and paths are tried too; J; the rule for every constant word; the words
               left over are the entries that are not helpers; every line of the list, and one swap of an entry for EVERY pattern.
  2 cases      Theorems 2 to 4 for every row of units up to rmax: (K1) to (K5), J, paths, and for every constant word and every pattern the
               case of the table: exactly one holds, the swap is a union of blocks, the colours fit on the whole of K, a word that is
               named instead is of the kind named, and the references do not run in a circle. The members are compared with the file of RSST.
  3 lemmas     Lemmas 6, 7, 9 and 10 for up to 14 change edges and up to 7 labels.
  4 verdict    Without the proofs of the text: single Kempe steps with patterns settle every constant word of the 21, and the checker of
               Stage 1 (src/reducibility.py) finds each of the 21 D-reducible.
Tools: src/foundation.py. src/test_proposed_walks.py has second ways and damage.
"""
from __future__ import annotations

import re
import sys
import time
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product

from .foundation import (REPO, Conf, Extends, Refused, all_blocks, arcs, c4, check_completion, common, connected, constant_words, differ, is_union,
                         need, patterns, read_data, settle, shape_of, sides, standard, swap)

RMAX = 13
LISTS = (21, 12, 82, 38, 24, 27, 48, 350, 383, 344)      # in the order of the text
RULED = LISTS[:8]
ADOPTED = (1, 2, 5, 8, 19, 77, 99)
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉ₑₘ", "0123456789em")
WORDS = {                                               # statements that are compared word by word (blanks and line ends apart)
    1: "**Theorem 1.** *Configuration 21 does not appear in a minimal counterexample.*",
    2: "**Theorem 2.** *Let m ≥ 4. If m is odd, or if m = 4 and the row contains a pair, then the configurations of section 8 with a row of m "
       "vertices do not appear in a minimal counterexample.*",
    3: "**Theorem 3.** *For every odd m ≥ 3 the configurations of section 10 with a row of m vertices do not appear in a minimal "
       "counterexample.*",
    4: "**Theorem 4.** *For every even m ≥ 4 the configurations of section 11 with a row of m vertices do not appear in a minimal "
       "counterexample.*",
    5: "**Theorem 5.** *Configurations 12, 24, 27, 38, 48, 82, 344, 350 and 383 do not appear in a minimal counterexample.*",
    "2 again": "**Theorem 2** says: *if m ≥ 4 is odd, or if m = 4 and the row contains a pair, K does not appear in T.*",
    "3 again": "**Theorem 3** says: *if m ≥ 3 is odd, K does not appear in T.*",
    "4 again": "**Theorem 4** says: *if m ≥ 4 is even, K does not appear in T.*",
}
ALLOWED = {2: lambda m, pair: m >= 4 and m % 2 or m == 4 and pair, 3: lambda m, pair: m >= 3 and m % 2, 4: lambda m, pair: m >= 4 and m % 2 == 0}


def text_path():
    here = REPO / "notes" / "proposed-lemma-short-walks.md"
    found = [here] if here.exists() else sorted((REPO / "lemmas").glob("L*-short-walks.md"))
    need(len(found) == 1, f"text: not one file: {found}")
    return found[0]


# ==================================================================================================
# reading
# ==================================================================================================
def marked(text, name):
    a, b = f"<!-- BEGIN {name} -->\n", f"\n<!-- END {name} -->"
    need(text.count(a) == text.count(b) == 1 and text.index(a) < text.index(b), f"marks: {name}")
    return text[text.index(a) + len(a):text.index(b)]


def table(text, name, head):
    lines = marked(text, name).split("\n")
    return rows_of(lines, name, head)


def rows_of(lines, name, head):
    need(lines[0] == head and len(lines) > 2 and re.fullmatch(r"\|(---\|)+", lines[1]), f"table {name}: head")
    need(all(x.startswith("| ") and x.endswith("|") for x in lines[2:]), f"table {name}: lines")
    out = [[x.strip() for x in line[1:-1].split("|")] for line in lines[2:]]
    need({len(r) for r in out} == {head.count("|") - 1}, f"table {name}: cells")
    return out


def fenced(text, name):
    m = re.fullmatch(r"```\n(.*)\n```", marked(text, name), re.S)
    need(m, f"box {name}")
    return m[1].split("\n")


def numbers(s):
    need(re.fullmatch(r"\d+(, \d+)*", s), f"numbers: {s!r}")
    return [int(x) for x in s.split(", ")]


def closed(r, inner, name=""):
    """The whole free completion from the lists of the vertices of K: a list y, z at x says that at y the vertex x comes after z."""
    after = {i: {} for i in range(1, r + 1)}
    for x, row in inner.items():
        need(len(set(row)) == len(row) and all(1 <= y <= r + len(inner) for y in row), f"{name}: list of {x}")
        for y, z in zip(row, row[1:] + row[:1]):
            if y <= r:
                need(after[y].setdefault(z, x) == x, f"{name}: around {y}")
            if z <= r:
                need(after[z].setdefault(x, y) == y, f"{name}: around {z}")
    rot = dict(inner)
    for i, nxt in after.items():
        start = [z for z in nxt if z not in nxt.values()]
        need(len(start) == 1, f"{name}: around {i}")
        row = start
        while row[-1] in nxt and len(row) <= len(nxt):
            row.append(nxt[row[-1]])
        need(len(row) == len(nxt) + 1, f"{name}: around {i}")
        rot[i] = row
    return Conf(r, dict(sorted(rot.items())), name)


def turned(row):
    i = row.index(min(row))
    return row[i:] + row[:i]


def same_lists(c, d):
    """Equal, or one is the mirror image of the other, with the same numbers."""
    if c.r != d.r or set(c.K) != set(d.K):
        return False
    return any(all(turned(c.rot[x]) == turned(d.rot[x][::s]) for x in c.K) for s in (1, -1))


def read_lists_of(text, i):
    lines = fenced(text, f"LISTS {i}")
    m = re.fullmatch(r"Ring: 1 to (\d+)", lines[0])
    need(m, f"lists {i}: first line")
    inner = {}
    for line in lines[1:]:
        m2 = re.fullmatch(r"(\d+): ([\d, ]+)", line)
        need(m2 and int(m2[1]) not in inner, f"lists {i}: {line}")
        inner[int(m2[1])] = numbers(m2[2])
    return closed(int(m[1]), inner, f"lists {i}")


def read_merge(text, name):
    rows = table(text, name, "| Merged | J |")
    return [numbers(a) for a, _ in rows], [numbers(b) for _, b in rows]


def read_list(text, i, whole=False):
    """Entries (word, split, family, helper, lines). whole: the family with its place, and the sets behind "for"."""
    out, instead = [], {}
    for line in fenced(text, f"LIST {i}"):
        head = re.fullmatch(r" ?(\d+)\. ([abcd]+)  split ([abcd]{2}) ∣ ([abcd]{2}), "
                            r"(window|fan from \d+\|\d+|tail family from \d+ to \d+|own family)( \(helper\))?", line)
        if head:
            need(int(head[1]) == len(out) + 1, f"list {i}: numbers")
            out.append((head[2], f"{head[3]}|{head[4]}", head[5], bool(head[6]), []))
        else:
            m = re.fullmatch(r"      (\d+(?: \d+)*) +([abcd]+)  (E [abcd]+|entry \d+)(?:  for (\d+(?: \d+)*))?", line)
            need(m and out, f"list {i}: line {line!r}")
            u = [int(x) for x in m[1].split()]
            need(u == sorted(set(u)), f"list {i}: {m[1]}")
            out[-1][4].append((frozenset(u), m[2], m[3]))
            if m[4]:
                v = [int(x) for x in m[4].split()]
                need(v == sorted(set(v)), f"list {i}: {m[4]}")
                instead[len(out), frozenset(u)] = frozenset(v)
    if whole:
        return out, instead
    return [(w, split, kind.split(" from ")[0], helper, swaps) for w, split, kind, helper, swaps in out]


# ==================================================================================================
# paths and sets J
# ==================================================================================================
def check_merge(c, merge, sets, what):
    big = [set(b) for b in merge]
    need(all(len(b) >= 2 and len(set(b)) == len(b) and set(b) <= set(range(1, c.r + 1)) for b in merge), f"{what}: merged sets")
    need(not any(a & b for a, b in combinations(big, 2)), f"{what}: merged sets not disjoint")
    need(all(i % c.r + 1 not in b for b in big for i in b), f"{what}: merged neighbours")
    need(not any(set(a) & set(b) for a, b in combinations(sets, 2)), f"{what}: sets J not disjoint")
    for b, J in zip(merge, sets):
        need(J and len(set(J)) == len(J) and set(J) <= set(c.K) and connected(J, c.nb), f"{what}: {J} not connected in K")
        need(all(c.nb[i] & set(J) for i in b), f"{what}: a vertex of {b} sees no vertex of {J}")


def counted_enough(c, path, named, kind, what, known=()):
    """The named vertices lie on the two sides and are enough for Lemma 3. known: pairs of ring vertices with different images by Lemma 8 or
    an earlier row; all others have to have a common neighbour."""
    u, w, d = path[0], path[-1], len(path) - 1
    need((2 <= d <= 4 and w not in c.nb[u]) if kind == "not adjacent" else 3 <= d <= 5, f"{what}: length of the path")
    s = sides(c, path)
    need(any(set(named[0]) <= s[a] and set(named[1]) <= s[1 - a] for a in (0, 1)), f"{what}: sides")
    for side in named:
        ring = [y for y in side if y <= c.r]
        need(len(set(side)) == len(side) >= (2 if d == (4 if kind == "not adjacent" else 5) else 1), f"{what}: too few")
        need(len(ring) <= 2 and all(common(c, y, z) for y, z in combinations(ring, 2)), f"{what}: two ring vertices")
        for y in ring:
            ok = [common(c, y, z) or kind == "not adjacent" and frozenset((y, z)) in known for z in (u, w)]
            need(all(ok) if kind == "not adjacent" else any(ok), f"{what}: {y} is not admitted")


def rim_pairs(c):
    """Lemma 8: the pairs that it settles, each with the path of its proof."""
    out = {}
    for h in c.K:
        R = c.rot[h]
        n = len(R)
        if min(R) <= c.r or n < 5:
            continue
        shared = {}
        for i in range(n):
            for y in c.nb[R[i]] & c.nb[R[(i + 1) % n]]:
                if y <= c.r and frozenset((y, R[i], R[(i + 1) % n])) in triangles(c):
                    shared[y] = i
        for u, w in permutations(shared, 2):
            g = (shared[w] - shared[u]) % n
            if not 1 <= g <= n // 2:
                continue
            i, at = shared[u], lambda j: R[j % n]
            if g <= 2:
                path = [u, *[at(i + t) for t in range(1, g + 1)], w]
            else:
                path = [u, at(i + 1), h, at(i + g + 1), w]
            if g == 1:
                between = [y for y in c.nb[at(i + 1)] if y not in (h, u, w, at(i), at(i + 2))]
                named = [h], between[:1]
            elif g == 2:
                named = [h], [y for y in c.nb[at(i + 1)] & c.nb[at(i + 2)] if y != h and frozenset((y, at(i + 1), at(i + 2))) in triangles(c)]
            else:
                named = [at(i + t) for t in range(2, g + 1)], [at(i + t) for t in range(g + 2, n + 1)]
            what = f"Lemma 8, {c.name}: {u}, {w}"
            need(g > 1 or common(c, u, w), what)
            if g > 1:
                counted_enough(c, path, named, "different", what)
            if w not in c.nb[u]:
                counted_enough(c, path, named, "not adjacent", what)
            out[frozenset((u, w))] = path
    return out


@lru_cache(None)
def _triangles(key):
    c = _CONF[key]
    return {frozenset((x, y, z)) for x in c.K for y, z in zip(c.rot[x], c.rot[x][1:] + c.rot[x][:1])}


_CONF = {}


def triangles(c):
    _CONF[id(c)] = c                                    # kept, so that no other object gets this number
    return _triangles(id(c))


def check_paths(c, merge, rows, what):
    """rows: (u, w, kind, path or the vertex seen by both, named). Every pair is settled by one row or by Lemma 8."""
    by_rim, done = rim_pairs(c), set()
    known = set(by_rim)
    inside = {frozenset(p): any(set(p) <= set(b) for b in merge) for p in combinations([x for b in merge for x in b], 2)}
    for n, (u, w, kind, path, named) in enumerate(rows):
        here, pair = f"{what}, pair {u}, {w}", frozenset((u, w))
        need(kind in ("different", "not adjacent") and u != w and {u, w} <= set(range(1, c.r + 1)), f"{here}: kind {kind}")
        need({path} <= set(c.K) if isinstance(path, int) else set(path) | set(named[0]) | set(named[1]) <= set(c.rot), f"{here}: names")
        if pair in inside:
            need(inside[pair] == (kind == "not adjacent"), f"{here}: {kind} is not what is needed")
            need(pair not in by_rim, f"{here}: Lemma 8 settles it")
        else:
            need(c.name.endswith("lists 350") and n == 0, f"{here}: not needed")
        need(pair not in done, f"{here}: twice")
        done.add(pair)
        if isinstance(path, int):
            need(kind == "different" and path > c.r and {u, w} <= c.nb[path] and not any(named), f"{here}: common neighbour")
        else:
            need((path[0], path[-1]) in ((u, w), (w, u)), f"{here}: ends of the path")
            counted_enough(c, path, named, kind, here, known)
        if kind == "different":
            known.add(pair)
    left = {p for p in inside if p not in by_rim and p not in done}
    need(not left, f"{what}: pairs without a path: {sorted(map(sorted, left))}")
    for p, same in inside.items():                      # a second way: a path found by the program
        need(c4(c, *sorted(p)) if same else differ(c, *sorted(p)), f"{what}: {sorted(p)} not safe")
    return len(done), len(inside)


PATHS = "| Pair | Show | Path | One side | Other side |"


def printed_paths(text, name, place=None):
    """place: a cell with names -> a list of numbers"""
    place = place or numbers
    out = []
    for pair, kind, path, a, b in table(text, name, PATHS):
        u, w = place(pair)
        m = re.fullmatch(r"both see (\S+)", path)
        out.append((u, w, kind, place(m[1])[0] if m else place(path), ([], []) if m and not a + b else (place(a), place(b))))
    return out


# ==================================================================================================
# configurations with a list
# ==================================================================================================
def fits(c, w, col, part=False):
    """Do the colours of vertices of K fit with the word?"""
    full = {**dict(enumerate(w, 1)), **col}
    need(set(col) <= set(c.K) and set(col.values()) <= set("abcd"), f"{c.name}: colours {col}")
    return (part or set(col) == set(c.K)) and all(full[x] != full[y] for x in col for y in c.nb[x] if y in full)


def walks(start, labels, others="bcd"):
    out = [(start,)]
    for n in labels:
        out = [x + (y,) for x in out for y in others if y != n and y != x[-1]]
    return [x[1:] for x in out]


def forced(start, labels):
    """The end of the walk, or None if a step is free."""
    for n in labels:
        if n == start:
            return None
        start = next(x for x in "bcd" if x not in (n, start))
    return start


def families(w, split, kind):
    """The families of Lemma 7 for this kind, with their place written as in the lists: exactly the sets that the lemma names."""
    A = arcs(w, split)
    n, k = len(A), len(A) // 2
    join = lambda some: frozenset(x for a in some for x in a)
    out = []
    for e in range(n) if k >= 2 else ():
        if kind == "window":
            out.append(("window", [frozenset(A[(e + j) % n]) for j in range(k)]))
        for turn in (1, -1):
            if kind.startswith("fan"):
                ends = (A[(e - 1) % n][-1], A[e][0]) if turn == 1 else (A[(e + 1) % n][0], A[e][-1])
                out.append(("fan from %d|%d" % ends, [join(A[(e + turn * i) % n] for i in range(t)) for t in range(1, n, 2)]))
            if kind.startswith("tail family"):
                T = [A[(e + 2 * turn * j) % n] for j in range(k)]
                out.append((f"tail family from {T[0][0]} to {T[-1][0]}", [join(T[j:]) for j in range(1, k)] + [frozenset(A[(e - turn) % n])]))
    return out


def is_family(w, split, kind, swaps, instead):
    """Are the sets of the lines, with what stands behind "for" in place of the set of its line, a family of Lemma 7 with the place named?
    A set may stand for another only by the remark after the lemma: for each type, equal or all other arcs of this type."""
    A = arcs(w, split)
    types = [frozenset(x for a in A[t::2] for x in a) for t in (0, 1)]
    for u, v in instead.items():
        need(u != v and u ^ v in (types[0], types[1], types[0] | types[1]), f"family: {sorted(u)} cannot stand for {sorted(v)}")
    sets = Counter(instead.get(u, u) for u in swaps)
    return any(kind == name and Counter(family) == sets for name, family in families(w, split, kind))


def check_list(c, entries, i, instead):
    lines = tried = 0
    place, helper_used = {}, set()
    for n, (w, split, kind, helper, swaps) in enumerate(entries, 1):
        what = f"list {i}, entry {n}"
        need(len(w) == c.r and all(a != b for a, b in zip(w, w[1:] + w[:1])), f"{what}: no word")
        need(standard(w) not in place, f"{what}: twice")
        need(split in ("ab|cd", "ac|bd", "ad|bc"), f"{what}: split")
        A = arcs(w, split)
        for u, v, why in swaps:
            lines += 1
            need(is_union(u, [frozenset(a) for a in A]) and u, f"{what}: {sorted(u)} are not arcs")
            need(swap(w, split, u) == v, f"{what}: swap {sorted(u)}")
            if why[0] == "E":
                need(len(why) == 2 + len(c.K) and fits(c, v, dict(zip(sorted(c.K), why[2:]))), f"{what}: colours after {sorted(u)}")
            else:
                need(place.get(standard(v)) == int(why[6:]), f"{what}: reference after {sorted(u)}")
                helper_used.add(int(why[6:]))
        U, here = [u for u, _, _ in swaps], {u: v for (k, u), v in instead.items() if k == n}
        if kind == "own family":
            need(not here and not any(is_family(w, split, name, U, {}) for t in ("window", "fan", "tail family") for name, _ in families(w, split, t)),
                 f"{what}: is a family of Lemma 7")
        else:
            need(is_family(w, split, kind, U, here), f"{what}: no {kind}")
        for blocks in all_blocks(len(A) // 2):
            tried += 1
            B = [frozenset(x for a in b for x in A[a]) for b in blocks]
            need(any(is_union(u, B) for u, _, _ in swaps), f"{what}: pattern without a swap")
        place[standard(w)] = n
    need({n for n, e in enumerate(entries, 1) if e[3]} <= helper_used, f"list {i}: a helper without use")
    return lines, tried


def read_rule(text, i):
    lines = marked(text, f"RULE {i}").split("\n")
    m = re.fullmatch(r"Names: (.*?)\.(?: Row: ([\d, ]+) with labels at ([\d, ]+)\.)?", lines[0])
    need(m and lines[1] == "", f"rule {i}: first line")
    names, first = {}, None
    for x in re.split(r", (?=\d+ = |the first)", m[1]):
        if y := re.fullmatch(r"(\d+) = ([abcd])(?: or ([abcd]))?", x):
            names[int(y[1])] = {y[2], y[3] or y[2]}
        elif y := re.fullmatch(r"the first of (\d+), (\d+) that is not ([abcd]) is ([abcd])", x):
            first = int(y[1]), int(y[2]), y[3], y[4]
        else:
            need(False, f"rule {i}: names {x!r}")
    rows = rows_of(lines[2:], f"RULE {i}", "| If | Colours | Then |")
    return names, first, (numbers(m[2]), numbers(m[3])) if m[2] else None, rows


def condition(s, w, what):
    if s in ("always", "otherwise"):
        return True
    ok = True
    for x in s.split("; "):
        if m := re.fullmatch(r"(\d+) (=|≠) ([abcd])", x):
            need(1 <= int(m[1]) <= len(w), f"{what}: condition {x!r}")
            ok &= (w[int(m[1]) - 1] == m[3]) == (m[2] == "=")
        elif m := re.fullmatch(r"(\d+), (\d+) = ([abcd]), ([abcd])(?: or ([abcd]), ([abcd]))?", x):
            need(1 <= int(m[1]) <= len(w) and 1 <= int(m[2]) <= len(w), f"{what}: condition {x!r}")
            here = (w[int(m[1]) - 1], w[int(m[2]) - 1])
            ok &= here in ((m[3], m[4]), (m[5], m[6]))
        else:
            need(False, f"{what}: condition {x!r}")
    return ok


def colourings(s, what):
    out = [{}]
    for x in s.split("; ") if s else []:
        if m := re.fullmatch(r"(\d+) = ([abcd])", x):
            more = [{int(m[1]): m[2]}]
        elif m := re.fullmatch(r"(\d+), (\d+) = ([abcd]), ([abcd]) or ([abcd]), ([abcd])", x):
            more = [{int(m[1]): m[a], int(m[2]): m[b]} for a, b in ((3, 4), (5, 6))]
        else:
            need(False, f"{what}: colours {x!r}")
        need(not set(out[0]) & set(more[0]), f"{what}: a vertex twice")
        out = [{**a, **b} for a in out for b in more]
    return out


def in_order(c, w, col, order):
    """Each vertex gets any colour that is left; is one always left?"""
    if not order:
        return fits(c, w, col)
    full = {**dict(enumerate(w, 1)), **col}
    free = set("abcd") - {full[y] for y in c.nb[order[0]] if y in full}
    return bool(free) and all(in_order(c, w, {**col, order[0]: x}, order[1:]) for x in sorted(free))


def check_rule(text, c, merge, entries, i):
    names, first, row, rows = read_rule(text, i)
    need(set(names) | set(first[:2] if first else ()) <= set(range(1, c.r + 1)), f"rule {i}: names")
    need(row is None or set(row[0]) <= set(c.K) and set(row[1]) <= set(range(1, c.r + 1)), f"rule {i}: row")
    left, used, n = set(), set(), 0
    for w0 in constant_words(c.r, merge):
        hit = 0
        for p in permutations("abcd"):
            w = "".join(p["abcd".index(x)] for x in w0)
            if any(w[v - 1] not in x for v, x in names.items()):
                continue
            if first:
                z = next((w[v - 1] for v in first[:2] if w[v - 1] != first[2]), None)
                if z not in (None, first[3]):
                    continue
            hit, n = hit + 1, n + 1
            k = next((k for k, r in enumerate(rows) if condition(r[0], w, f"rule {i}")), None)
            need(k is not None, f"rule {i}: no row for {w}")
            used.add(k)
            what, (_, colours, then) = f"rule {i}, row {k + 1}, {w}", rows[k]
            if then == "list":
                need(not colours, f"{what}: colours")
                left.add(standard(w))
                continue
            starts = colourings(colours, what)
            need(all(fits(c, w, x, part=True) for x in starts), f"{what}: colours do not fit")
            if then == "done":
                need(all(fits(c, w, x) for x in starts), f"{what}: a vertex has no colour")
            elif m := re.fullmatch(r"then ([\d, ]+)", then):
                order = numbers(m[1])
                need(set(order) <= set(c.K) and set(order).isdisjoint(starts[0]) and all(in_order(c, w, x, order) for x in starts), f"{what}: no colour left")
            else:
                m = re.fullmatch(r"walk from (\d+), end not (\d+)", then)
                need(m and row, f"{what}: {then!r}")
                a, b = int(m[1]), int(m[2])
                need({a, b} <= set(starts[0]), f"{what}: {then!r}")
                labels = [w[v - 1] for v in row[1]]
                need(len(row[0]) == len(labels) and all(v in c.nb[x] for x, v in zip(row[0], row[1])), f"rule {i}: labels of the row")
                need(all(y in c.nb[x] for x, y in zip([a, *row[0]], [*row[0], b])), f"rule {i}: the row is no path")
                good = [{**x, **dict(zip(row[0], y))} for x in starts for y in walks(x[a], labels) if (y[-1] if y else x[a]) != x[b]]
                need(all(fits(c, w, x) for x in good), f"{what}: a walk that is no colouring")
                if not good:
                    left.add(standard(w))
        need(hit, f"rule {i}: the names do not fit {w0}")
    need(used == set(range(len(rows))), f"rule {i}: a row without use")
    entry = {standard(e[0]) for e in entries if not e[3]}
    need(left == entry, f"rule {i}: left over are {sorted(left)}, entries {sorted(entry)}")
    return n


def check_list_configuration(text, i, D):
    c = read_lists_of(text, i)
    check_completion(c)
    need(same_lists(c, D[i]), f"lists {i}: not the configuration of the file")
    merge, sets = read_merge(text, f"MERGE {i}")
    check_merge(c, merge, sets, f"merge {i}")
    rows = printed_paths(text, f"PATHS {i}") if f"<!-- BEGIN PATHS {i} -->" in text else []
    printed, pairs = check_paths(c, merge, rows, f"paths {i}")
    entries, instead = read_list(text, i, whole=True)
    lines, tried = check_list(c, entries, i, instead)
    n = check_rule(text, c, merge, entries, i) if i in RULED else 0
    return c, merge, entries, (printed, pairs, len(entries), lines, tried, n)


# ==================================================================================================
# configuration 21: picture, walks left over, all patterns
# ==================================================================================================
def draw(c):
    """The picture of configuration 21, cut open at 13, from the lists."""
    step, ring = 6, [*range(1, 12), 1, 2]
    at = [3 + step * k for k in range(13)]
    K = [(13, 6), (14, 15), (15, 27), (16, 39), (17, 51), (18, 63), (13, 72)]
    rows = [[" "] * 78 for _ in range(6)]

    def put(r, col, s):
        rows[r][col:col + len(s)] = s
    put(0, at[0], "-" * (at[-1] - at[0]))
    for v, p in zip(ring, at):
        put(0, p - (p > 3), " " * (p > 3) + f"{v} ")
    for v, x in K:
        for y, p in zip(ring, at):
            if y in c.nb[v] and abs(p - x) <= step:
                for r in (1, 2):
                    rows[r][p + round((x - p) * r / 3)] = "|" if p == x else "\\" if x > p else "/"
    put(3, K[0][1], "-" * (K[-1][1] - K[0][1]))
    put(5, K[0][1], "-" * (K[-1][1] - K[0][1]))
    for v, x in K:
        put(3, x - 1 - (x > 6), " " * (x > 6) + f"{v} ")
        put(4, x, "|")
        put(5, x, "+")
    put(5, 37, " 12 ")
    return ["".join(r).rstrip() for r in rows]


def check_21(text, c, entries):
    need(fenced(text, "FIGURE 21") == draw(c), "figure 21: not the picture of the lists")
    want = {}
    for labels in product("bcd", repeat=4):
        if forced("c", labels) == "d":
            want["b" + "".join("a" + x for x in labels) + "ac"] = labels
    rows, seen = table(text, "LEFT 21", "| Walk from 13 | Labels at 3, 5, 7, 9 | Word |"), []
    for walk, labels, w in rows:
        need(w in want and tuple(labels.split(", ")) == want[w], f"left 21: labels of {w}")
        need([x for x in walks("c", want[w])] == [tuple(walk.split(", ")[1:])] and walk[0] == "c", f"left 21: walk of {w}")
        seen.append(w)
    need(sorted(seen) == sorted(want), "left 21: words")
    need({standard(w) for w in seen} == {standard(e[0]) for e in entries}, "left 21: not the entries of the list")
    w, split, _, _, swaps = entries[0]
    A = arcs(w, split)
    k, ends = len(A) // 2, sorted(a[-1] for a in A)
    name = lambda i: f"e{ends.index(A[i][-1]) + 1}"
    arc = lambda a: f"{a[0]}…{a[-1]}" if len(a) > 1 else str(a[0])
    there = {}
    for p, blocks in zip(patterns(k), all_blocks(k)):
        chords = ", ".join(sorted("–".join(sorted((name(a), name(b)))) for a, b in p))
        B = sorted(sorted((A[a] for a in b), key=lambda a: a[0]) for b in blocks)
        there[chords] = ", ".join("{" + ", ".join(map(arc, b)) + "}" for b in B), B
    rows = table(text, "PATTERNS 21", "| Chords | Blocks | Swap | New word | Colours of 12, …, 18 |")
    need(sorted(r[0] for r in rows) == sorted(there), "patterns 21: not every pattern once")
    for chords, blocks, u, v, colours in rows:
        need(blocks == there[chords][0], f"patterns 21: blocks for {chords}")
        need([[int(u)]] in [[list(a) for a in b] for b in there[chords][1]], f"patterns 21: {u} is no block for {chords}")
        need((frozenset([int(u)]), v, "E " + colours) in swaps, f"patterns 21: {u} is not as in the list")


# ==================================================================================================
# fronts with a row of units
# ==================================================================================================
def rows_of_units(m):
    """All rows of m vertices, as strings of 6 and P."""
    if m < 0:
        return []
    return [""] if m == 0 else ["6" + x for x in rows_of_units(m - 1)] + ["P" + x for x in rows_of_units(m - 2)]


def plain(s):
    return s.replace("₂", "2").translate(SUB)


class Member:
    """A configuration of section 8, 10, 11 or 15: the front of the text with a row of units."""

    def __init__(self, text, sec, kind, row):
        need(kind in (("first", "second") if sec == 2 else ("",)), f"section {sec}: kind {kind!r}")
        self.sec, self.kind, self.units = sec, kind, row
        self.m = m = sum(2 if u == "P" else 1 for u in row)
        X = [f"x{j}" for j in range(1, m + 1)]
        before = {2: ["1", "2", "3", "4"] + ["5"] * (kind == "second") + ["o"], 3: ["o"], 4: ["o"], 5: ["q", "o"]}[sec]
        after = {2: [], 3: ["t", "p", "u", "q", "s"], 4: ["t", "p", "u", "q", "s"], 5: ["t", "p", "u", "q2", "s"]}[sec]
        ring, self.shared, self.label = list(before), [], []       # shared: (name, j) for v shared by x_j and x_(j+1)
        sees, j = {x: [] for x in X}, 0
        last = before[-1]
        need(row and set(row) <= {"6", "P"}, f"section {sec}: row {row!r}")
        for k, u in enumerate(row):
            n = f"n{j + 1}"
            ring.append(n)
            end = {2: "1"}.get(sec, "t") if k == len(row) - 1 else f"v{j + (2 if u == 'P' else 1)}"
            if u == "6":
                sees[X[j]] = [end, n, last]
                self.label.append(n)
                j += 1
            else:
                sees[X[j]], sees[X[j + 1]] = [n, last], [end, n]
                self.label += [n, n]
                j += 2
            if k < len(row) - 1:
                ring.append(end)
                self.shared.append((end, j))
            last = end
        ring += after
        self.ring = {name: i for i, name in enumerate(ring, 1)}
        self.r = len(ring)
        inner, order = {}, []
        for v, near in table(text, f"FRONT {sec}", "| Vertex | Its neighbours in cyclic order |"):
            if m2 := re.fullmatch(r"(\S+) \((first|second) kind\)", v):
                if m2[2] != kind:
                    continue
                v = m2[1]
            v = plain(v)
            need(v not in inner, f"front {sec}: {v} twice")
            for x in X if v == "x_j" else [v]:
                row_ = []
                for y in map(plain, near.split(", ")):
                    row_ += self.expand(y, x, X, sees)
                inner[x] = row_
                order.append(x)
        need({y for row_ in inner.values() for y in row_} == set(inner) | set(self.ring), f"front {sec}: names")
        self.num = {**self.ring, **{x: self.r + i for i, x in enumerate(order, 1)}}
        self.name = {i: x for x, i in self.num.items()}
        self.c = closed(self.r, {self.num[x]: [self.num[y] for y in row_] for x, row_ in inner.items()}, f"front {sec} {kind} {row}")
        check_completion(self.c)
        self.X = [self.num[x] for x in X]
        self.at_label = [self.ring[n] for n in self.label]
        self.B = [self.ring[v] for v, _ in self.shared]

    def expand(self, y, x, X, sees):
        first, last = {2: ("f", "f"), 3: ("f", "g"), 4: ("f", "g"), 5: ("f", "g")}[self.sec]
        j = X.index(x) if x in X else None
        if y == "its ring vertices":
            return sees[x]
        if y in ("x_{j+1}", "x_{j−1}"):
            k = j + (1 if "+" in y else -1)
            return [first if k < 0 else last if k == len(X) else X[k]]
        return [X[-1]] if y == "x_m" else [x for x in X[::-1] if x not in ("x1", X[-1])] if y == "…" else [y]

    # ---- names in the tables
    def place(self, cell, v=None):
        """names of vertices, for the paths; v = (name, j) for the row that speaks of a shared vertex"""
        out = []
        for x in map(plain, cell.split(", ")):
            if v:
                x = {"v": v[0], "x_j": f"x{v[1]}", "x_{j+1}": f"x{v[1] + 1}", "x_m": f"x{self.m}"}.get(x, x)
            need(x in self.num, f"section {self.sec}: the name {x}")
            out.append(self.num[x])
        return out

    def path_rows(self, text):
        out = []
        for pair, kind, path, a, b in table(text, f"PATHS {self.sec}", PATHS):
            m = re.fullmatch(r"(\S+, \S+?)(?:, for v shared by (x_\{m−1\} and x_m|x_j and x_\{j\+1\}, j ≤ m−2))?", pair)
            need(m, f"paths {self.sec}: pair {pair!r}")
            cases = [None]
            if m[2] or re.search(r"\bv\b", m[1]):
                cases = [v for v in self.shared if m[2] is None or (v[1] == self.m - 1) == m[2].startswith("x_{m")]
            for v in cases:
                u, w = self.place(m[1], v)
                both = re.fullmatch(r"both see (\S+)", path)
                named = ([], []) if both and not a + b else (self.place(a, v), self.place(b, v))
                out.append((u, w, kind, self.place(both[1])[0] if both else self.place(path, v), named))
        return out

    def merge(self, text):
        what = {"A": ["1", "o"], "B": {3: ["o", "t", "u"], 4: ["o", "t", "u"]}.get(self.sec)}
        merge, sets = [], []
        for b, J in table(text, f"SETS {self.sec}", "| Merged | J |"):
            merge.append(sorted([self.num[x] for x in what[b]] + self.B) if what.get(b) else self.place(b))
            J = J.replace("x₁, …, x_m", ", ".join(f"x{j}" for j in range(1, self.m + 1)))
            sets.append(list(self.c.K) if J == "all of K" else self.place(J))
        return merge, sets


# ==================================================================================================
# the pictures of the fronts and of configuration 45
# ==================================================================================================
PICTURES = {                                            # section or number: row, the lines with (name, column) in each, what is not drawn
    2: ("66666", {0: "x_m 1, f 27, x₁ 54", 4: "1 9, y₁ 21, y₂ 33, o 45", 8: "2 15, y₃ 27, 4 39", 11: "3 27"}),
    3: ("666", {0: "x_m 1, g 25, k 45, f 61, x₁ 73", 5: "t 10, p 20, u 30, y 40, z 55, o 67", 9: "q 36, s 49"}),
    4: ("6666", {0: "x_m 1, g 30, f 58, x₁ 73", 5: "t 10, p 20, u 30, y 40, z 51, o 66", 9: "q 35, s 46"}),
    5: ("666", {0: "x_m 1, g 30, w 49, f 61, x₁ 75", 5: "t 10, p 20, u 30, z₂ 39, z 48, q 58, o 69", 9: "q₂ 36, s 46"}),
    45: ("", {0: "3 37", 3: "2 23, 17 37, 4 51", 7: "8 1, 9 10, 10 19, 1 26, 12 33, 13 41, 5 48, 6 56, 7 64, 8 73",
              12: "19 5, 16 17, 11 37, 14 56, 18 69"}),
    24: ("", {0: "4 11, 5 25, 6 39, 7 53, 8 67", 4: "3 2, 10 18, 11 32, 12 46, 13 60, 1 76", 9: "9 39", 12: "2 39"}),
    27: ("", {0: "7 48", 4: "4 9, 5 23, 6 36, 15 48, 8 60, 9 71", 8: "3 2, 11 16, 12 30, 13 43, 14 58, 1 76", 13: "10 39", 16: "2 39"}),
    48: ("", {0: "9 58", 4: "2 2, 3 10, 4 18, 5 26, 6 34, 7 42, 8 50, 17 58, 10 66, 1 74", 8: "12 4, 13 15, 14 28, 15 45, 16 63, 12 76"}),
    82: ("", {0: "11 65", 4: "2 2, 3 8, 4 14, 5 20, 6 26, 7 32, 8 38, 9 46, 10 54, 19 63, 1 72", 9: "14 4, 15 12, 16 21, 17 32, 18 49, 13 66, 14 76"}),
    38: ("", {0: "9 60", 4: "2 2, 3 10, 4 18, 5 25, 6 32, 7 40, 8 48, 16 58, 1 69", 9: "12 4, 13 14, 14 26, 15 43, 11 61, 12 74"}),
    350: ("", {0: "2 32, 3 40, 4 48, 5 56", 4: "8 2, 9 9, 10 16, 11 22, 1 28, 13 36, 14 44, 15 52, 6 60, 7 68, 8 76", 9: "20 8, 18 23, 12 43, 16 62, 19 73"}),
}
HIDDEN = {45: {"18", "19"}, 350: {"19", "20"}, 48: {"1", "2"}, 82: {"1", "2"}, 38: {"1", "2"}}     # the edge that is only named in the text


def sketch(lines, edges):
    """A picture with straight edges; an edge joins the nearest copies of its ends."""
    places = {}
    for r, line in lines.items():
        for x in line.split(", "):
            places.setdefault(x.split()[0], []).append((r, int(x.split()[1])))
    rows = [[" "] * 80 for _ in range(max(lines) + 1)]
    for a, b in edges(set(places)):
        (r, c), (s, d) = sorted(min(((x, y) for x in places[a] for y in places[b]), key=lambda q: (abs(q[0][1] - q[1][1]), q)))
        need(r < s or not any(t == r and c < x < d for at in places.values() for t, x in at), f"picture: the edge {a} {b} runs over a vertex")
        for k in range(c, d) if r == s else ():
            rows[r][k] = "-"
        for k in range(r + 1, s):
            rows[k][round(c + (d - c) * (k - r) / (s - r))] = "|" if c == d else "\\" if d > c else "/"
    for name, at in places.items():
        for r, c in at:
            c -= (len(name) - 1) // 2
            for k, x in enumerate(f" {name} ", c - 1):
                if k >= 0:
                    rows[r][k] = x
    return ["".join(x).rstrip() for x in rows]


def check_pictures(text, D):
    """Each picture has exactly the edges of the table of its front (of the lists, for 45) between the vertices that it shows."""
    for n, (row, lines) in PICTURES.items():
        if n < 6:
            M = Member(text, n, "first" if n == 2 else "", row)
            c, number = M.c, lambda name: M.num[f"x{M.m}" if name == "x_m" else plain(name)]
        else:
            c, number = read_lists_of(text, n), int
        edges = lambda names: [(a, b) for a, b in combinations(sorted(names), 2) if number(b) in c.nb[number(a)] and {a, b} != HIDDEN.get(n)]
        need(fenced(text, f"FIGURE {n}") == sketch(lines, edges), f"figure {n}: not the picture of the table")
    for i in (45, 105, 396):
        c = read_lists_of(text, i)
        check_completion(c)
        need(same_lists(c, D[i]), f"lists {i}: not the configuration of the file")


# ==================================================================================================
# the tables of cases
# ==================================================================================================
class Cases:
    """Follows the tables of one theorem for one member. A word is a string of colours for the ring vertices, with the names of the text."""

    def __init__(self, text, M, used):
        self.M, self.c, self.used = M, M.c, used
        self.settled, self.open = set(), set()
        self.pairs, self.Q = 0, None
        self.first, self.last = {2: ("f", "f"), 3: ("f", "g"), 4: ("f", "g"), 5: ("f", "g")}[M.sec]     # before x_1 and after x_m
        if M.sec == 2:
            head = "| Case | For | Split | If | Swap | h, y₃, y₂, y₁, f | The x_j |"
            self.C, self.A = table(text, "CASES C", head), table(text, "CASES A", head)
            self.Bs = table(text, "CASES B", "| Case | If | Swap | h, y₃, y₂, y₁, f | The x_j |")
            self.order = table(text, "ORDER A", "| For | (1) | Split | Rows |")
            self.W = table(text, "CASES W", "| Row | Split | Swap | Result |")
            self.front = ["h", "y3", "y2", "y1", "f"]
        elif M.sec in (3, 4):
            self.front = ["h", "y", "z", "k", "g", "f"] if M.sec == 3 else ["h", "y", "z", "g", "f"]
            self.S = table(text, f"CASES {M.sec}", "| Case | State | Split | If | Swap | " + ", ".join(self.front) + " | The x_j |")
            self.states = table(text, f"STATES {M.sec}", "| State | p, q, s | e | Walk |")
        else:
            self.front = ["h", "g", "w", "z", "z2", "f"]
            self.S = table(text, "CASES 5", "| Case | Split | If | Swap | h, g, w, z, z₂, f | The x_j |")
            self.R = table(text, "RULES 5", "| Words | h, g, w, z, z₂, f | The x_j |")

    # ---- small things
    def at(self, w, name):
        return w[self.M.num[name] - 1]

    def vertex(self, name):
        name = plain(name).strip()
        if m := re.fullmatch(r"(o|r)([+−])(\d)|r", name):
            base = self.M.num["o"] if m[1] == "o" else self.M.r
            return base + (int(m[3] or 0) if m[2] == "+" else -int(m[3] or 0))
        if m := re.fullmatch(r"n(\d)", name):
            return self.M.at_label[int(m[1]) - 1]
        name = self.M.label[-1] if name == "n_m" else name
        if name == "Q":
            need(self.Q, "cases: Q where there is none")
            return self.Q
        need(name in self.M.ring, f"cases: the name {name}")
        return self.M.ring[name]

    def labels(self, w):
        return [w[i - 1] for i in self.M.at_label]

    def complete(self, w, col, xs):
        """Do the colours fit on all of K?"""
        full = {self.M.num[v]: x for v, x in col.items()}
        full.update(zip(self.M.X, xs))
        return fits(self.c, w, full)

    def rename(self, w, old, new):
        return "".join(dict(zip(old, new)).get(x, x) for x in w)

    # ---- relations between arcs
    def holds(self, s, w, D):
        """a condition: parts joined by ', ' or 'and'; a part can be a chain p ~ q ≁ t, 'n₁ = d', or 'x or y'"""
        def part(x):
            if " or " in x:
                return any(part(y) for y in x.split(" or "))
            bits = x.split()
            need(len(bits) >= 3 and len(bits) % 2, f"cases: condition {s!r}")
            ok = True
            for a, rel, b in zip(bits[::2], bits[1::2], bits[2::2]):
                if rel == "=":
                    need(b in "abcd", f"cases: condition {s!r}")
                    ok &= w[self.vertex(a) - 1] == b
                else:
                    need(rel in "~≁", f"cases: condition {s!r}")
                    ok &= (D[self.vertex(a)] == D[self.vertex(b)]) == (rel == "~")
            return ok
        return all([part(x) for x in re.split(r", and |, | and ", s)])

    def swap_set(self, s, D, A):
        out = set()
        for x in s.split(" ∪ "):
            if m := re.fullmatch(r"D\((\S+)\)", x):
                out |= D[self.vertex(m[1])]
            elif m := re.fullmatch(r"\{(.+)\}", x):
                out |= {self.vertex(y) for y in m[1].split(", ")}
            elif m := re.fullmatch(r"the arc of (\S+)", x):
                out |= next(set(a) for a in A if self.vertex(m[1]) in a)
            else:
                need(x == "I", f"cases: swap {s!r}")
                out |= set(range(self.Q + 1, self.M.ring["q"]))
        return frozenset(out)

    def by_pattern(self, w, split):
        split = split.replace(" ∣ ", "|")
        need(split in ("ab|cd", "ac|bd", "ad|bc"), f"cases: split {split}")
        A = arcs(w, split)
        for blocks in all_blocks(len(A) // 2):
            B = [frozenset(x for a in b for x in A[a]) for b in blocks]
            self.pairs += 1
            yield split, A, B, {x: b for b in B for x in b}

    def after(self, w, split, U, A, B, what):
        need(U and is_union(U, [frozenset(a) for a in A]), f"{what}: {sorted(U)} are not arcs ({w})")
        need(is_union(U, B), f"{what}: {sorted(U)} is no union of blocks ({w})")
        return swap(w, split, U)

    # ---- the last column
    def row_colours(self, s, w, col, old, old_w):
        """All rows x_1, ..., x_m that the last column describes. w: the new word; old: the old walk from b; old_w: the old word."""
        n = self.labels(w)
        value = lambda x: x if x in ("b", "c", "d") else col[x] if x in col else need(False, f"cases: {s!r}")
        ends = lambda rows, bad: [x for x in rows if x[-1] != bad]
        if m := re.fullmatch(r"walk from (\w), end not (\w)", s):
            said = (col[self.first], col[self.last]) if self.M.sec == 2 else (self.first, self.last)
            need((m[1], m[2]) == said, f"cases: {s!r} is not the walk between {said}")
            return ends(walks(value(m[1]), n), value(m[2]))
        if m := re.fullmatch(r"x₁ = (\w), walk on, end not (\w)", s):
            need(m[2] == col["f"], f"cases: {s!r}, but f = {col['f']}")
            return ends([(m[1], *x) for x in walks(m[1], n[1:])], m[2])
        if s == "the walk of (1)":
            return [("c", *x) for x in walks("c", self.labels(old_w)[1:])]
        if s == "walk from b along n₁, …, n_{m−1}, end not d; x_m = d":
            return [(*x, "d") for x in ends(walks("b", n[:-1]), "d")]
        if s == "d and b in turn from f to x_{i−1}; x_i = β; walk on, end not d":
            need(col["f"] == "d", f"cases: {s!r}")
            head = tuple("bd"[j % 2] for j in range(self.i - 1))
            return ends([(*head, self.beta, *x) for x in walks(self.beta, n[self.i:])], "d")
        if s == "from x_Q on as before; before x_Q a walk from f":
            q = self.Qnumber
            return [(*x, *old[q - 1:]) for x in walks(col["f"], n[:q - 1])]
        if s == "all as before":
            return [old]
        need(False, f"cases: the last column {s!r}")

    def extends_by(self, w, cell, xs, what, old=None, old_w=None):
        ok = False
        for option in cell.split(" or "):
            letters = option.split(", ")
            need(len(letters) == len(self.front) and set(letters) <= set("abcd"), f"{what}: colours {cell!r}")
            col = dict(zip(self.front, letters))
            need(fits(self.c, w, {self.M.num[v]: x for v, x in col.items()}, part=True), f"{what}: the colours {option} do not fit with {w}")
            ok |= any(self.complete(w, col, x) for x in self.row_colours(xs, w, col, old, old_w))
        return ok

    def settle(self, w):
        if w in self.settled:
            return
        need(w not in self.open, f"cases: a circle at {w}")
        self.open.add(w)
        {2: self.step_2, 3: self.step_34, 4: self.step_34}[self.M.sec](w)
        self.open.discard(w)
        self.settled.add(w)

    def one(self, rows, cond, w, D, name):
        hit = [r for r in rows if self.holds(r[cond], w, D)]
        need(len(hit) == 1, f"case {name}: {len(hit)} rows hold for {w}")
        self.used.add((self.M.sec, hit[0][0]))
        return hit[0]

    # ---- section 8
    def canon(self, w):
        """The names of section 8.  In the first kind c and d play the same part in an a-word."""
        a, b, x3 = w[0], w[1], w[2]
        rest = [x for x in "abcd" if x not in (a, b)]
        c = x3 if x3 != a else self.at(w, "5") if "5" in self.M.ring else rest[0]
        d = next(x for x in rest if x != c)
        w = "".join({a: "a", b: "b", c: "c", d: "d"}[x] for x in w)
        if x3 == a and "5" not in self.M.ring:
            n = self.labels(w)
            if "c" not in (n[0], n[-1]) and "d" in (n[0], n[-1]):
                w = self.rename(w, "cd", "dc")
        return w

    def for_2(self, s, w):
        if s == "all":
            return True
        n = self.labels(w)
        five = self.at(w, "5") if "5" in self.M.ring else None
        test = {"first kind, or 5 = d": five in (None, "d"), "5 = c": five == "c", "n₁ = c or n_m = c": "c" in (n[0], n[-1]),
                "n₁ = b": n[0] == "b", "second kind": five is not None, "second kind, n₁ = d": five is not None and n[0] == "d"}
        need(s in test, f"cases: for {s!r}")
        return test[s]

    def y_rule(self, w):
        """y₃, y₂, y₁ as in the rule"""
        five = self.at(w, "5") if "5" in self.M.ring else None
        return "a", *("cd" if five == "d" else "dc")

    def rule_2(self, w):
        y = self.y_rule(w)
        return self.at(w, "3") == "c" and any(self.complete(w, dict(zip(self.front, ("a", *y, "b"))), x)
                                              for x in walks("b", self.labels(w)) if x[-1] != "b")

    def step_2(self, w):
        need(w[0] == "a" and w[1] == w[3] == "b" and w[2] in "ac" and self.at(w, "o") == "a", f"section 8: names {w}")
        n = self.labels(w)
        if w[2] == "c":
            end = forced("b", n)
            if end != "b":
                need(self.rule_2(w), f"section 8: the rule fails for {w}")
                return
            if set(n) == {"c"}:
                need(self.M.m == 4, "section 8: W with another m")
                return self.step_W(w)
            walk = walks("b", n)[0]
            self.i = walk.index("c") + 1
            i, before = self.i, (("b",) + walk)
            self.beta, self.Q = before[self.i - 1], self.M.at_label[self.i - 1]
            need(i < self.M.m and set(n[:i - 1]) <= {"c"} and {n[i - 1], self.beta} == {"b", "d"}, f"section 8: i and Q for {w}")
            keep = self.i, self.beta, self.Q
            rows = [r for r in self.C if self.for_2(r[1], w)]
            for split, A, B, D in self.same_split(rows, w):
                self.i, self.beta, self.Q = keep
                self.apply_2(self.one(rows, 3, w, D, "C"), w, split, A, B, D)
            return
        one = forced("c", n[1:]) == n[0]                                     # (1)
        five = "5" in self.M.ring
        rows = [r for r in self.A if self.for_2(r[1], w)]
        first = [r for r in rows if r[0] == "A0"]
        need(all(r[1] in ("any", "true", "false") for r in self.order), "order: column (1)")
        choice = next((r for r in self.order if self.for_2(r[0], w) and r[1] in ("any", "true" if one else "false")), None)
        need(choice and first and w[2] == "a", f"section 8: no split for {w}")
        self.used.add((2, "order", choice[0], choice[1]))
        named, table_b = choice[3].split(", "), [r[0] for r in self.Bs]
        if named == ["A0", *table_b]:
            need(one and five and {n[0], n[-1]} == {"b", "d"} and forced("c", n) != "c", f"section 8: what is left for the last table, {w}")
            need(choice[2] == "ac ∣ bd", "order: split of the last table")
            rows = self.Bs
        else:
            rows = [r for r in rows if r[0] in named and r[0] != "A0"]
            need([r[0] for r in rows] == [x for x in named if x != "A0"] and {r[2] for r in rows} == {choice[2]}, f"order: rows and split for {w}")
            need(("A0" in named) == (choice[2] != "ab ∣ cd"), "order: A0")
        for split, A, B, D in self.by_pattern(w, "ac ∣ bd") if rows is self.Bs else self.same_split(rows, w):
            if split in ("ac|bd", "ad|bc") and self.holds(first[0][3], w, D):
                need(first[0][2] == "ac ∣ bd or ad ∣ bc", "case A0: split")
                self.used.add((2, "A0"))
                self.apply_2(first[0], w, split, A, B, D)
            elif rows is self.Bs:
                r = self.one(rows, 1, w, D, "B")
                self.apply_2([r[0], "", "", r[1], *r[2:]], w, split, A, B, D)
            else:
                self.apply_2(self.one(rows, 3, w, D, "A"), w, split, A, B, D)

    def same_split(self, rows, w):
        need(len({r[2] for r in rows}) == 1, f"cases: one split for {w}")
        return self.by_pattern(w, rows[0][2])

    def apply_2(self, row, w, split, A, B, D):
        name, _, _, _, U, colours, xs = row
        what = f"case {name}"
        v = self.after(w, split, self.swap_set(U, D, A), A, B, what)
        if xs:
            need(self.extends_by(v, colours, xs, what, old_w=w), f"{what}: the colours do not fit, {w} to {v}")
            return
        x = v
        if colours.endswith(", after the exchange of the names c and d"):
            x = self.rename(v, "cd", "dc")
        elif name in ("A0", "C4"):
            x = self.canon(v)
        kind = colours.removesuffix(", after the exchange of the names c and d")
        n = self.labels(x)
        five = self.at(x, "5") if "5" in self.M.ring else None
        test = {"a c-word": x[2] == "c", "a c-word with 5 = d": x[2] == "c" and five == "d", "an a-word with n₁ = c": x[2] == "a" and n[0] == "c",
                "an a-word with n₁ = n_m": x[2] == "a" and n[0] == n[-1]}
        need(kind in test and test[kind], f"{what}: {v} is not {colours!r}")
        self.settle(self.canon(x))

    def step_W(self, w):
        five = self.at(w, "5") if "5" in self.M.ring else None
        rows = [r for r in self.W if self.M.units in r[0].split(" or ")]
        need(rows and len({r[1] for r in rows}) == 1, f"cases W: no rows for {self.M.units}")
        A = arcs(w, rows[0][1].replace(" ∣ ", "|"))
        options = []                                                          # (swap, new word); a line can have several swaps
        for row, split, swaps, result in rows:
            self.used.add((2, "W", swaps, result, row))
            for U in re.split(r", (?=\{)| or ", swaps):
                U = self.swap_set(U, {}, A)
                need(U in {frozenset(a) for a in A}, f"cases W: {sorted(U)} is no arc of {w}")
                v = swap(w, split.replace(" ∣ ", "|"), U)
                options.append(U)
                if result == "rule":
                    need(self.rule_2(self.canon(v)), f"cases W: the rule fails for {v}")
                    continue
                m = re.fullmatch(r"h = (\w), f = (\w), (?:(y as in the rule)|y₃, y₂, y₁ = (\w, \w, \w) if 5 = d and (\w, \w, \w) if not); "
                                 r"x = (\w, \w, \w, \w)", result)
                need(m, f"cases W: {result!r}")
                y = self.y_rule(w) if m[3] else (m[4] if five == "d" else m[5]).split(", ")
                need(self.complete(v, dict(zip(self.front, (m[1], *y, m[2]))), m[6].split(", ")), f"cases W: colours for {v}, {result!r}")
        where = sorted(next(i for i, a in enumerate(A) if set(a) == U) for U in options)
        n = len(A)
        need(len(set(where)) == len(where) and 2 * len(where) >= n and
             sum((i + 1) % n not in where for i in where) == 1, f"cases W: no window for {w}")
        for split, A, B, D in self.by_pattern(w, rows[0][1]):
            need(any(U in B for U in options), f"cases W: a pattern without a swap, {w}")

    # ---- sections 10 and 11
    def state(self, w):
        """(state, the word with its names) or None if the word extends by the rule"""
        p, q, s = (self.at(w, x) for x in "pqs")
        e = next(x for x in "bcd" if x not in (q, s))
        for name, letters, e2, walk in self.states:
            need(re.fullmatch("[bcd], [bcd], [bcd]", letters), f"state {name}: {letters}")
            P, Q, S = letters.split(", ")
            if (p == q, p == s) != (P == Q, P == S):
                continue
            old = {q: Q, s: S, e: next(x for x in "bcd" if x not in (Q, S))}
            need(old[e] == e2, f"state {name}: e")
            v = "".join(old.get(x, x) for x in w)
            n = self.labels(v)
            if walk == "any":
                ok = True
            elif m := re.fullmatch(r"that from (\w) is not forced to (\w)", walk):
                ok = forced(m[1], n) != m[2]
            else:
                m = re.fullmatch(r"from (\w), forced to (\w)", walk)
                need(m, f"state {name}: {walk!r}")
                ok = forced(m[1], n) == m[2]
            if ok:
                return name, v
        return None

    def rule_34(self, w):
        p, q, s = (self.at(w, x) for x in "pqs")
        e = next(x for x in "bcd" if x not in (q, s))
        col = ("a", e, q, s, q, e) if self.M.sec == 3 else ("a", e, q, s, e)
        last = q if self.M.sec == 3 else s
        return any(self.complete(w, dict(zip(self.front, col)), x) for x in walks(e, self.labels(w)) if x[-1] != last)

    def settle_34(self, w):
        got = self.state(w)
        if got is None:
            need(self.rule_34(w), f"section {self.M.sec}: the rule fails for {w}, and it has no state")
        else:
            self.used.add((self.M.sec, "state", got[0]))
            self.settle(got[1])

    def step_34(self, w):
        name, v = self.state(w)
        need(v == w, f"section {self.M.sec}: names {w}")
        n = self.labels(w)
        old, keep = None, (None, None)
        if forced("b", n) in ("c", "d"):
            old = walks("b", n)[0]
            q = max(j for j, x in enumerate(n, 1) if x in "cd")
            keep = q, self.M.at_label[q - 1]
        rows = [r for r in self.S if r[1] == name]
        for split, A, B, D in self.same_split(rows, w):
            self.Qnumber, self.Q = keep
            row = self.one(rows, 3, w, D, name)
            what = f"case {row[0]}"
            v = self.after(w, split, self.swap_set(row[4], D, A), A, B, what)
            if row[6]:
                need(self.extends_by(v, row[5], row[6], what, old=old), f"{what}: the colours do not fit, {w} to {v}")
                continue
            m = re.fullmatch(r"state (\w+)(, after the exchange of the names c and d)?", row[5])
            need(m, f"{what}: {row[5]!r}")
            got = self.state(v)
            need(got is None or got[0] == m[1], f"{what}: {v} is of state {got and got[0]}")
            if m[2] and got:
                need(got[1] == self.rename(v, "cd", "dc"), f"{what}: names")
            self.settle_34(v)

    # ---- section 15
    def split_5(self, words, w):
        test = {"p ≠ b, s = a": lambda: self.at(w, "p") != "b" and self.at(w, "s") == "a",
                "p ≠ b, s = c": lambda: self.at(w, "p") != "b" and self.at(w, "s") == "c",
                "p = b, s = c": lambda: self.at(w, "p") == "b" and self.at(w, "s") == "c"}
        need(words in test, f"rules 5: {words!r}")
        return test[words]()

    def rule_5(self, w):
        """True: extends. None: no row speaks of the word."""
        rows = [r for r in self.R if self.split_5(r[0], w)]
        need(len(rows) <= 1, f"rules 5: two rows for {w}")
        if not rows:
            return None
        self.used.add((5, rows[0][0]))
        ok = self.extends_by(w, rows[0][1], rows[0][2], "rules 5")
        need(ok or self.at(w, "p") == "b", f"rules 5: {w} does not extend")
        return ok

    def way_5(self, w, left):
        """Do the cases D1 to D4 settle the a-word w with the split ac | bd?  left: the c-words left over"""
        ok = True
        for split, A, B, D in self.same_split([["", "", r[1], *r[2:]] for r in self.S], w):
            row = self.one(self.S, 2, w, D, "D")
            what = f"case {row[0]}"
            v = self.after(w, split, self.swap_set(row[3], D, A), A, B, what)
            if row[5]:
                ok &= self.extends_by(v, row[4], row[5], what)
            elif row[4] == "a word with p ≠ b":
                need(self.at(v, "p") != "b" and self.rule_5(v), f"{what}: {v}")
            else:
                need(row[4] == "a c-word with the same labels" and self.at(v, "s") == "c" and self.labels(v) == self.labels(w), f"{what}: {v}")
                ok &= v not in left
        return ok


def every_member(text, sec, rmax):
    kinds = ("first", "second") if sec == 2 else ("",)
    for m in range(1, rmax):
        for row in rows_of_units(m):
            for kind in kinds:
                r = {2: 4 + (kind == "second") + 1, 3: 6, 4: 6}[sec] + 2 * len(row) - 1
                if ALLOWED[sec](m, "P" in row) and r <= rmax:
                    yield Member(text, sec, kind, row)


def follow(text, sec, rmax, used):
    count = Counter()
    for M in every_member(text, sec, rmax):
        merge, sets = M.merge(text)
        check_merge(M.c, merge, sets, f"sets {sec}")
        check_paths(M.c, merge, M.path_rows(text), f"paths {sec}, {M.units} {M.kind}")
        T = Cases(text, M, used)
        for w in constant_words(M.r, merge):
            count["words"] += 1
            if sec == 2:
                T.settle(T.canon(w))
            else:
                a = w[merge[0][0] - 1]                  # give the merged vertices the colour a
                T.settle_34("".join({a: "a"}.get(x, x if x != "a" else a) for x in w))
        count["members"] += 1
        count["pairs"] += T.pairs
    return count


def check_used(text, used):
    want = {(2, r[0]) for t in ("C", "A") for r in table(text, f"CASES {t}", "| Case | For | Split | If | Swap | h, y₃, y₂, y₁, f | The x_j |")}
    want |= {(2, r[0]) for r in table(text, "CASES B", "| Case | If | Swap | h, y₃, y₂, y₁, f | The x_j |")}
    want |= {(2, "order", r[0], r[1]) for r in table(text, "ORDER A", "| For | (1) | Split | Rows |")}
    names = {"CASES C": "C1 C2 C3 C4", "CASES A": "A0 A1 A2 A3 A4 A5 A6", "CASES B": "B1 B2 B3 B4 B5", "CASES 3": "E1 E2 E3 E4 E5 E6",
             "STATES 3": "I II III", "CASES 4": "G1 G2 G3 G4 G5 G6 G7 G8", "STATES 4": "I II III IV", "CASES 5": "D1 D2 D3 D4"}
    for t, x in names.items():
        need([line.split(" | ")[0][2:] for line in marked(text, t).split("\n")[2:]] == x.split(), f"cases: names in {t}")
    want |= {(2, "W", r[2], r[3], r[0]) for r in table(text, "CASES W", "| Row | Split | Swap | Result |")}
    for sec, front in ((3, "h, y, z, k, g, f"), (4, "h, y, z, g, f")):
        want |= {(sec, r[0]) for r in table(text, f"CASES {sec}", f"| Case | State | Split | If | Swap | {front} | The x_j |")}
        want |= {(sec, "state", r[0]) for r in table(text, f"STATES {sec}", "| State | p, q, s | e | Walk |")}
    need(used == want, f"cases: not used or unknown: {sorted(map(str, used ^ want))}")


# ==================================================================================================
# members of the file of RSST
# ==================================================================================================
def same_with_numbers(M, there, d, what):
    """there: name -> number in the file. The member with these numbers is the configuration d."""
    need(sorted(there.values()) == list(range(1, d.n + 1)) and set(there) == set(M.num), f"{what}: numbers")
    inner = {there[M.name[x]]: [there[M.name[y]] for y in M.c.rot[x]] for x in M.c.K}
    need(M.r == d.r and set(inner) == set(d.K) and any(
        all(turned(inner[x]) == turned(d.rot[x][::s]) for x in inner) for s in (1, -1)), f"{what}: not the configuration of the file")
    need(shape_of(M.c) == shape_of(d), f"{what}: shape")


def check_members(text, D):
    out, merges = {2: [], 3: [], 4: [], 5: []}, {}
    whole = lambda M, there: [sorted(there[M.name[x]] for x in b) for b in M.merge(text)[0]]
    for num, kind, row, K, ring in table(text, "MEMBERS 2", "| Configuration | Kind | Row | K | Ring |"):
        M = Member(text, 2, kind, row)
        need(ALLOWED[2](M.m, "P" in row), f"member {num}: the row {row} is not in Theorem 2")
        parts = [numbers(x) for x in K.split("; ")]
        need([len(p) for p in parts] == [1, 1, 3, M.m], f"member {num}: K")
        names = ["h", "f", "y1", "y2", "y3"] + [f"x{j}" for j in range(1, M.m + 1)]
        places = [int(x) for x in ring.split()]
        need(len(places) == M.r, f"member {num}: ring")
        there = dict(zip(names, sum(parts, []))) | {M.name[i]: x for i, x in enumerate(places, 1)}
        same_with_numbers(M, there, D[int(num)], f"member {num}")
        out[2].append(int(num))
        merges[int(num)] = whole(M, there)
    heads = {3: "| Configuration | Row | h; f; x₁, …, x_m; g; k; y; z | Ring from o on |",
             4: "| Configuration | Row | h; f; x₁, …, x_m; g; y; z | Ring from o on |",
             5: "| Configuration | Row | h; g; w; f; x₁, …, x_m; z; z₂ | Ring from q on |"}
    for sec, head in heads.items():
        names = plain(head.split(" | ")[2]).split("; ")
        for num, row, K, ring in table(text, f"MEMBERS {sec}", head):
            M = Member(text, sec, "", row)
            need(sec == 5 or ALLOWED[sec](M.m, "P" in row), f"member {num}: the row {row} is not in Theorem {sec}")
            parts = [numbers(x) for x in K.split("; ")]
            need([len(p) for p in parts] == [M.m if "x" in n else 1 for n in names], f"member {num}: K")
            there = {}
            for n, p in zip(names, parts):
                there.update({f"x{j}": x for j, x in enumerate(p, 1)} if "x" in n else {n: p[0]})
            places = [int(x) for x in ring.split()]
            need(len(places) == M.r, f"member {num}: ring")
            there.update({M.name[i]: x for i, x in enumerate(places, 1)})
            same_with_numbers(M, there, D[int(num)], f"member {num}")
            out[sec].append((int(num), M, there))
            if sec < 5:
                merges[int(num)] = whole(M, there)
    return out[2], [x[0] for x in out[3]], [x[0] for x in out[4]], out[5], merges


def check_15(text, members, lists, used):
    """Section 15: the words of 383 and 344 by the tables of the text, and what is left over by the lists."""
    left_rows = {int(r[0]): r[1:] for r in table(text, "LEFT 5", "| Configuration | c is forced to c | d to d | d to b | the last, before the swap in D3 | "
                                                 "c-words left over | a-words left over |")}
    need(set(left_rows) == {i for i, _, _ in members}, "left 5: configurations")
    total = 0
    for i, M, there in members:
        c, merge, entries, _ = lists[i]
        back = {x: n for n, x in there.items()}
        G = [{back[x] for x in b} for b in merge]
        need(G == [{"o", "t", "u"} | {v for v, _ in M.shared}, {"q", "q2"}], f"section 15, {i}: the merge")
        T = Cases(text, M, used)
        entry = {standard(e[0]) for e in entries if not e[3]}
        words = lambda n, s: "".join({"q": "b", "q2": "b", "p": "b", "s": s}.get(M.name[k], "a") if k not in M.at_label else n[M.at_label.index(k)]
                                     for k in range(1, M.r + 1))
        labels = list(product("bcd", repeat=M.m))
        c_left = {n for n in labels if T.rule_5(words(n, "c")) is False}
        c_words = {words(n, "c") for n in c_left}
        other = lambda n: tuple({"c": "d", "d": "c"}.get(x, x) for x in n)
        good = {n for n in labels if T.way_5(words(n, "a"), c_words)}
        a_left = {n for n in labels if n not in good and other(n) not in good}
        ends = {(s, e): {n for n in labels if forced(s, n) == e} for s in "cd" for e in "bcd"}
        cells = [ends["c", "c"], ends["d", "d"], ends["d", "b"], c_left]
        mask = lambda n: ["c" if x == "c" else "b or d" for x in n]
        before = {n for n in labels if any(mask(n) == mask(v) for v in ends["d", "b"])}
        meant = [set(product(*({"x": "bd", "y": "bd"}.get(x, x) for x in form))) for form in left_rows[i][3].split(", ")]
        need(sum(map(len, meant)) == len(set().union(*meant)) and set().union(*meant) == before, f"left 5, {i}, before the swap: should be {sorted(before)}")
        fails = cells[0] | cells[1] | before            # the argument of the text gives the last column
        for name, cell, want in zip(("c to c", "d to d", "d to b", "c-words"), left_rows[i][:3] + left_rows[i][4:5], cells):
            need(cell.split(", ") == sorted("".join(n) for n in want), f"left 5, {i}, {name}: should be {sorted(want)}")
        said = [tuple(x) for x in left_rows[i][5].split(", ")]
        need(not any(other(n) in said[:k] for k, n in enumerate(said)), f"left 5, {i}: twice")
        need(set(said) | set(map(other, said)) == a_left, f"left 5, {i}, a-words: should be {sorted(a_left)}")
        need(a_left == fails & set(map(other, fails)), f"left 5, {i}: the argument gives {sorted(fails & set(map(other, fails)))}")

        def in_file(w):                                 # the word with the numbers of the file
            v = [""] * M.r
            for k, x in enumerate(w, 1):
                v[there[M.name[k]] - 1] = x
            return standard("".join(v))
        need({in_file(words(n, "c")) for n in c_left} | {in_file(words(n, "a")) for n in a_left} == entry, f"section 15, {i}: not the entries of the list")
        for p in "cd":                                  # the first two rows of the rule, for every word
            for y in "ac":
                for n in labels:
                    w = list(words(n, y))
                    w[M.ring["p"] - 1] = p
                    need(T.rule_5("".join(w)), "rules 5")
        mine = {in_file(w) for n in labels for y in "ac" for p in "bcd"
                for w in ["".join(p if M.name[k] == "p" else x for k, x in enumerate(words(n, y), 1))]}
        renamed = {standard(w) for w in constant_words(c.r, merge)}
        need(renamed <= mine | {standard("".join({"c": "d", "d": "c"}.get(x, x) for x in w)) for w in mine}, f"section 15, {i}: a word is missing")
        total += T.pairs
    return total


# ==================================================================================================
# lemmas for small sizes, numbers, verdict
# ==================================================================================================
def check_lemmas(most=7):
    count = 0
    for k in range(1, most + 1):
        n = 2 * k
        for blocks in all_blocks(k):
            count += 1
            of = {a: b for b in blocks for a in b}
            need(all(len({a % 2 for a in b}) == 1 for b in blocks), "a block with two types")
            for p, q in combinations(blocks, 2):
                need(not any(a < x < b and not a < y < b for a, b in combinations(sorted(p), 2) for x in q for y in q), "Lemma 6 (d)")
            for a in range(n):
                for s in (2, 4):
                    if s < n and of[a] == of[(a + s) % n]:
                        mid = [(a + t) % n for t in range(1, s)]
                        if s == 2:
                            need(of[mid[0]] == {mid[0]}, "Lemma 6 (b)")
                        elif of[mid[1]] != of[a]:
                            need(of[mid[1]] == {mid[1]} and of[mid[0]] == {mid[0], mid[2]}, "Lemma 6 (c)")
            for e in range(n) if k >= 2 else ():
                A = [(e + 2 * j) % n for j in range(k)]
                for name, swaps in (("window", [{(e + j) % n} for j in range(k)]),
                                    ("fan", [{(e + j) % n for j in range(t)} for t in range(1, n, 2)]),
                                    ("tail family", [set(A[j:]) for j in range(1, k)] + [{(e - 1) % n}])):
                    need(any(is_union(u, blocks) for u in swaps), f"Lemma 7, {name}")
    for m in range(8):
        for n in product("bcd", repeat=m):
            two = {s: forced(s, n) for s in "bcd"}
            for s in "bcd":
                if two[s] is None:
                    need({x[-1] for x in walks(s, n)} == set("bcd") - {n[-1]}, "Lemma 9 (a)")
            for s, t in combinations("bcd", 2):
                third = next(x for x in "bcd" if x not in (s, t))
                if two[s] and two[t]:
                    need(set(n) <= {third} and (two[s], two[t]) == ((s, t) if m % 2 == 0 else (t, s)), "Lemma 9 (b)")
                if m:
                    need({x[-1] for z in (s, t) for x in walks(z, n)} >= set("bcd") - {n[-1]}, "Lemma 9 (c)")
            if m and two["b"]:
                for j, x in enumerate(walks("b", n)[0], 1):
                    need((x == "b") == (sum(y != "b" for y in n[:j]) % 2 == 0), "Lemma 10")
    return count


def ranges(s):
    """'1 to 8' -> its two numbers"""
    m = re.fullmatch(r"(\d+) to (\d+)", s)
    need(m, f"parts: {s!r}")
    return int(m[1]), int(m[2])


def check_numbers(text, members, lists):
    flat = " ".join(text.split())
    for name, words in WORDS.items():
        need(flat.count(words) == 1, f"Theorem {name}: not word by word")
    two, three, four, five, _ = members
    rows = table(text, "COVERS", "| Theorem | Part | RSST configuration numbers |")
    found = {1: [21], 2: two, 3: three, 4: four, 5: sorted([x for x in LISTS if x != 21])}
    need([r[0] for r in rows] == list("12345") and [r[1] for r in rows] == ["I", "I", "II", "II", "III"], "covers: rows")
    for t, part, nums in rows:
        need(numbers(nums) == found[int(t)], f"covers: Theorem {t}")
    parts = {p: sorted(x for r in rows if r[1] == p for x in numbers(r[2])) for p in ("I", "II", "III")}
    all_ = sorted(sum(parts.values(), []))
    need(len(set(all_)) == len(all_) == 21 and not set(all_) & set(ADOPTED), "covers: 21 new numbers")
    need("These are 21 configurations. None of them is covered in `lemmas/`, where 1, 2, 5, 8, 19, 77 and 99 are covered." in flat, "covers: sentence")
    need([i for i, *_ in five] == [383, 344], "members 5")
    last = 0
    heads = [int(x) for x in re.findall(r"^### (\d+)\. ", text, re.M)]
    need(heads == list(range(1, len(heads) + 1)), "sections: numbers")
    where = {p: [int(x) for x in re.findall(r"^### (\d+)\. ", part, re.M)] for p, part in
             zip(("I", "II", "III"), re.split(r"^## Part I+\. .*$|^## Check$", text, flags=re.M)[1:])}
    for p, sections, nums, _ in table(text, "PARTS", "| Part | Sections | Configurations | Form |"):
        need(numbers(nums) == parts[p], f"parts: configurations of {p}")
        a, b = ranges(sections)
        need(a == last + 1 and where[p] == list(range(a, b + 1)), f"parts: sections of {p}")
        last = b
    need(last == heads[-1], "parts: sections")
    lines = sorted(x[3][3] for i, x in lists.items() if i != 21)
    need(f"a rule and a list of {lines[0]} to {lines[-1]} lines for each" in flat and f"21 with a list of {lists[21][3][3]} lines" in flat,
         f"parts: lines are {lists[21][3][3]}; {lines}")
    other = {2, 8, 324, 344, 622}
    need("(2, 8, 324, 344, 622, of which 2 and 8 are covered already; 344 is in both)" in flat, "tally: the other proposal")
    rows = table(text, "TALLY", "| Adopted | New | Covered then, alone | With the other proposal |")
    names = {"Part I": ("I",), "Parts I and II": ("I", "II"), "Parts I and III": ("I", "III"), "all three": ("I", "II", "III")}
    need([r[0] for r in rows] == list(names), "tally: rows")
    for name, new, alone, both in rows:
        mine = {x for p in names[name] for x in parts[p]}
        need((int(new), int(alone), int(both)) == (len(mine - set(ADOPTED)), len(mine | set(ADOPTED)), len(mine | set(ADOPTED) | other)), f"tally: {name}")
    return all_


def stage_1(numbers_):
    """The verdict of Stage 1, with nothing from the text."""
    from .reducibility import extendable_ids, kempe_orbits, maximal_consistent
    from .rsst_format import parse
    configs = parse(REPO / "data" / "rsst" / "unavoidable.conf")
    for i in numbers_:
        c = configs[i - 1]
        need(c.index == i, "stage 1: numbers")
        need(not maximal_consistent(c.r, extendable_ids(c.n, c.r, c.adj), kempe_orbits(c.r)).any(), f"stage 1: {i} is not D-reducible")


def check(text, rmax=RMAX, say=lambda s: None, verdict=True):
    D = read_data()
    lists = {}
    for i in LISTS:
        lists[i] = check_list_configuration(text, i, D)
        p, pairs, e, lines, tried, n = lists[i][3]
        say(f"configuration {i}: {pairs} pairs of the merge, {p} rows of paths; {e} entries, {lines} lines, {tried} pairs of a word and a pattern"
            + (f"; the rule for {n} words" if n else ""))
    check_21(text, lists[21][0], lists[21][2])
    check_pictures(text, D)
    members = check_members(text, D)
    used5 = set()
    pairs = check_15(text, members[3], lists, used5)
    say(f"section 15: the words of 383 and 344 without a list, {pairs} pairs of a word and a pattern")
    need(used5 == {(5, r[0]) for r in table(text, "CASES 5", "| Case | Split | If | Swap | h, g, w, z, z₂, f | The x_j |")} |
         {(5, r[0]) for r in table(text, "RULES 5", "| Words | h, g, w, z, z₂, f | The x_j |")}, "section 15: a case without use")
    all_ = check_numbers(text, members, lists)
    say(f"21 numbers under Covers, parts and tally: {all_}")
    used, total = set(), 0
    for sec in (2, 3, 4):
        n = follow(text, sec, rmax, used)
        total += n["pairs"]
        say(f"Theorem {sec}, rings up to {rmax}: {n['members']} members, {n['words']} constant words, {n['pairs']} pairs of a word and a pattern")
    check_used(text, used)
    if rmax in (RMAX, 15):
        need(f" {total} pairs" in " ".join(text.split()), f"text: the number of pairs is {total}")
    say(f"Lemmas 6, 7, 9, 10 for {check_lemmas()} patterns and up to 7 labels")
    if verdict:
        for i in all_:
            c = D[i]
            merge, helpers = (lists[i][1], [standard(e[0]) for e in lists[i][2]]) if i in lists else (members[4][i], ())
            _, stuck, stays, rounds = settle(c, merge, helpers)
            need(not stays, f"verdict: {i}: {len(stays)} words stay")
            say(f"  {i}: {stuck} constant words do not extend, settled in {rounds} rounds")
        say("single Kempe steps settle every constant word of the 21; from the text only the merges and the helpers of the lists are used")
        stage_1(all_)
        say("Stage 1: each of the 21 is D-reducible")


def main(args):
    if len(args) > 1 or args and not (args[0].isdigit() and int(args[0]) >= 13):
        print(__doc__)
        return 2
    t = time.time()
    try:
        path = text_path()
        text = path.read_text(encoding="utf-8")
        check(text, int(args[0]) if args else RMAX, lambda s: print(s, f"[{time.time() - t:.0f} s]", flush=True))
        for name in re.findall(r"`((?:src|results|notes)/[\w/.-]+)`", text):
            need((REPO / name).exists() or name.endswith("/"), f"text: {name} does not exist")
    except Refused as err:
        print("REJECTED", err)
        return 1
    print(f"ok: {path.relative_to(REPO).as_posix()}, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
