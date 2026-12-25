"""Check the finite steps of the draft L021 (notes/draft-L021-one-foundation.md): one foundation for L010, L011 and Theorem T of L014.

Usage:
  python -m src.check_foundation [part ...]        about a minute; without a name all parts in this order:

  completions  (K1) to (K5) for all 633 free completions
  merges       for the 21 covered configurations: every pair of the merge is safe by Lemma 3, with a path found here; every printed row
               of paths, with the vertices named; smallest sets J for Lemma 4; the same for the merges of section 8 of L010
  patterns     step 2 of Lemma 5 and all of Lemma 6, for up to 14 change edges
  section9     the finite steps of section 9 of L010 (no longer needed)
  words        without the arguments of the drafts: single Kempe steps remove every constant word; every line of the ten lists of L010
  real         Lemmas 1 to 5 on 840 random triangulations in which a covered configuration appears (tests, not proofs)
  different    section 8: have the ring vertices different images?
  families     (K1) to (K5) and the sets J of section 7 for all members up to ring size 15
  theorems     the step programs of L010, L011 and L014 for the covered members, for all patterns and for all divisions into classes
  credit       the paragraph "Prior work"
  text         the tables of the draft between the marks BEGIN and END

Exit code 0 only if all is right. Only `families` and `theorems` use other programs of src/; all else uses src/foundation.py alone. The
prose of the draft is read by no program, and the general proofs are by hand.
"""
from __future__ import annotations

import random
import re
import sys
import time
from itertools import combinations, product, zip_longest

from src import check_hubs, check_merge_walk, check_two_fronts
from src.foundation import (REPO, SPLITS, Conf, Extends, Drawing, Refused, all_blocks, arcs, blocks_of, c3, c4, check_completion, close_up, common,
                            connected, constant_words, cross, differ, divisions, is_pattern, is_union, k_paths, layered, need, pair_of, path_in,
                            pattern_from, patterns, random_colouring, random_identification, read_data, settle, shape, shape_of, sides, standard,
                            swap)
from src.merge_walk import Rejected, pattern_classes
from src.merge_walk import divisions as src_divisions
from src.merge_walk_families import member_a, member_b, member_c, member_d
from src.merge_walk_hubs import THEOREMS
from src.rsst_format import parse

L010 = (12, 21, 24, 27, 38, 45, 46, 48, 82, 92, 93, 344, 350, 383)
L011 = (105, 107, 108, 396)
L014 = (45, 46, 70, 71, 72, 92, 93, 107, 108)
COVERED = tuple(sorted({*L010, *L011, *L014}))
DRAFT = REPO / "notes" / "draft-L010-merge-and-walk.md"
DRAFT11 = REPO / "notes" / "draft-L011-hubs.md"
DRAFT14 = REPO / "notes" / "draft-L014-two-fronts-and-tables.md"
TEXT = REPO / "notes" / "draft-L021-one-foundation.md"
FOUND: dict = {}                    # what the parts compute for the tables of the draft; part_text compares

# The merges of section 8 of L010, which are no results: configuration, words of that section with the merge, file with the rows of paths
CANDIDATES = (
    (349, "The merge, the colours of 12, 13, 14, 15 and the common swaps are the same.", "configuration-349.txt"),
    (3, "merge {1, 4}, {6, 8}", "configuration-003.txt"),
    (105, "with the merge {1, 3, 5, 7}, {8, 10}", "configuration-105-earlier-list.txt"),
    (236, "merge {1, 7, 9, 11}, {2, 4, 6}", None),
    (390, "merge {1, 5, 7, 9, 11}, {2, 4}", None),
)

# The table of section 7 of the draft: theorem -> its row, and the same for the program: the names of the blocks and of the sets J, one
# for each block. "x" stands for all x_j that are not named otherwise; None: all of K. The program checks the names, and that the row
# of the draft is the one here. That the row says the same as the names is seen by comparing them here.
TREES = {
    "A": ("| A | B | h and the rim | – |", (("h", "x"),)),
    "B": ("| B | B; {y, y′} | h, x₀, …, x_e | u, z |", (("h", "x"), ("u", "z"))),
    "C": ("| C | A; {2, 4} | h, s, x₁, …, x_m | y₃ |", (("h", "x"), ("y3",))),
    "D": ("| D | B ∪ {g}; {q, q₂} | h, u, x₀, …, x_e | z, z₂ |", (("h", "u", "x"), ("z", "z2"))),
    "E": ("| E | B | all of K | – |", (None,)),
    "F": ("| F | A; {2, 4} | h, s, x₁, …, x_m | y₃ |", (("h", "s", "x"), ("y3",))),
    "G": ("| G | B | all of K | – |", (None,)),
    "T": ("| T | A; {2, 4} | h, s, x₁, …, x_m | y₃ |", (("h", "s", "x"), ("y₃",))),
}


# ------------------------------------------------------------------------------------------------ reading
def read_merges():
    """Configuration -> list of (source, merge, rows of paths). Files of L010 and L011, and the members of Theorem T."""
    out = {}
    for f in sorted((REPO / "results" / "merge_walk").glob("configuration-*.txt")):
        t = f.read_text(encoding="utf-8")
        i = int(re.search(r"^configuration (\d+)", t, re.M)[1])
        if "earlier" in f.name or i not in COVERED:
            continue
        merge = [[int(x) for x in b.split(",")] for b in re.findall(r"\{([\d, ]+)\}", re.search(r"^merge.*", t, re.M)[0])]
        rows = [x for x in t.splitlines() if x.startswith("| ")]
        out.setdefault(i, []).append((f.name, merge, rows))
    part = DRAFT14.read_text(encoding="utf-8").split("<!-- BEGIN MEMBERS -->")[1].split("<!-- END MEMBERS -->")[0]
    for line in part.strip().splitlines()[2:]:
        x = [y.strip() for y in line.strip("|").split("|")]
        ring, kind = [int(y) for y in x[4].split()], {"first": 1, "second": 2}[x[1]]
        z = 4 + kind
        A = [ring[0]] + [ring[p - 1] for p in range(z, len(ring) + 1, 2)]
        out.setdefault(int(x[0]), []).append(("Theorem T", [sorted(A), sorted((ring[1], ring[3]))], None))
    need(tuple(sorted(out)) == COVERED, "reading: configurations")
    return out


def read_lists():
    out = {}
    text = DRAFT.read_text(encoding="utf-8")
    for i in L010:
        m = re.search(rf"<!-- BEGIN LIST {i} -->\n```\n(.*?)```\n<!-- END LIST {i} -->", text, re.S)
        if not m:
            continue
        entries = []
        for line in m[1].splitlines():
            head = re.match(r"\s*(\d+)\. ([abcd]+)  split (..) \| (..), k = (\d+), (.*)$", line)
            if head:
                need(int(head[1]) == len(entries) + 1, f"list {i}: numbers")
                entries.append((head[2], f"{head[3]}|{head[4]}", int(head[5]), head[6], []))
            else:
                m2 = re.match(r"\s+([\d ]+?)\s+([abcd]+)  (.*)$", line)
                need(m2, f"list {i}: line {line!r}")
                entries[-1][4].append((frozenset(map(int, m2[1].split())), m2[2], m2[3].strip()))
        out[i] = entries
    return out


# ------------------------------------------------------------------------------------------------ merges
def check_shape_of_merge(c, merge):
    big = [set(b) for b in merge]
    need(all(len(b) >= 2 for b in big), "merge: block with one ring vertex")
    need(not any(a & b for a, b in combinations(big, 2)), "merge: blocks not disjoint")
    need(all(set(b) <= set(range(1, c.r + 1)) for b in big), "merge: ring vertex")
    need(all(i % c.r + 1 not in b for b in big for i in b), "merge: not proper")
    need(not any(cross(a, b) for a, b in combinations(big, 2)), "merge: crossing")


def check_row(c, merge, row):
    """A printed row: the pair, the path, and vertices that are really on the two sides and enough."""
    pair, path, counted = [x.strip() for x in row.strip("|").split("|")]
    first = re.fullmatch(r"first: (\d+) and (\d+) have different images \((C3)\)", pair)      # one row of 350
    m = first or re.fullmatch(r"(\d+), (\d+) (?:merged|in different blocks) \((C\d)\)", pair)
    need(m, f"row {row}: format")
    u, w, kind = int(m[1]), int(m[2]), m[3]
    same = any(u in b and w in b for b in merge)
    need(first or same == (kind == "C4") == ("merged" in pair), f"row {row}: kind")
    if kind == "C1":
        x = int(re.fullmatch(r"common neighbour (\d+)", path)[1])
        need(x > c.r and x in c.nb[u] and x in c.nb[w], f"row {row}: common neighbour")
        return frozenset((u, w))
    p = [int(x) for x in path.split(",")]
    need({p[0], p[-1]} == {u, w}, f"row {row}: ends")
    d = len(p) - 1
    need(2 <= d <= 4 and w not in c.nb[u] if kind == "C4" else 3 <= d <= 5, f"row {row}: length")
    s = sides(c, p)
    vs, ring = [], []
    for x in counted.split(";"):                      # "15, ring 1", "ring 5 and 6"
        vs.append({int(y) for y in re.findall(r"\d+", x)})
        ring.append({int(y) for z in re.findall(r"ring (\d+(?: and \d+)?)", x) for y in re.findall(r"\d+", z)})
    need(len(vs) == 2, f"row {row}: two sides")
    need(any(vs[0] <= s[a] and vs[1] <= s[1 - a] for a in (0, 1)), f"row {row}: sides")
    for side, on_ring in zip(vs, ring):
        need(all((y <= c.r) == (y in on_ring) for y in side), f"row {row}: the word ring")
        need(len(side) >= (2 if d == (4 if kind == "C4" else 5) else 1), f"row {row}: too few")
        for y in on_ring:
            need(any(x in p[1:-1] for x in c.nb[y]), f"row {row}: {y} not at an inner vertex")
            ok = (differ(c, y, u) and differ(c, y, w)) if kind == "C4" else (common(c, y, u) or common(c, y, w))
            need(ok, f"row {row}: {y} is not admitted")
        need(all(common(c, y, z) for y, z in combinations(on_ring, 2)) and len(on_ring) <= 2, f"row {row}: two ring vertices")
    return None if first else frozenset((u, w))


def all_pairs(merge):
    return {frozenset(p): any(set(p) <= set(b) for b in merge) for p in combinations([x for b in merge for x in b], 2)}


def check_safe(c, merge):
    """Lemma 3 for every pair, with a path found here."""
    for p, same in all_pairs(merge).items():
        u, w = sorted(p)
        need(c4(c, u, w) if same else differ(c, u, w), f"safety: pair {u}, {w}")


def check_tree_sets(c, merge, sets):
    """Hypothesis (iii) of Lemma 4: disjoint connected J in K; every ring vertex of the block sees its J."""
    need(len(sets) == len(merge), "trees: one set for each block")
    need(not any(set(a) & set(b) for a, b in combinations(sets, 2)), "trees: not disjoint")
    for b, J in zip(merge, sets):
        need(J and set(J) <= set(c.K) and connected(J, c.nb), f"trees: {J} not connected in K")
        need(all(c.nb[i] & set(J) for i in b), f"trees: a ring vertex of {b} does not see {J}")


def find_tree_sets(c, merge):
    """Smallest sets for the blocks after the first; the first gets the component of the rest that serves it."""
    first, *rest = merge

    def candidates(b, free):
        for m in range(1, len(free) + 1):
            for J in combinations(sorted(free), m):
                if connected(J, c.nb) and all(c.nb[i] & set(J) for i in b):
                    yield set(J)

    def go(blocks, free):
        if not blocks:
            for J in candidates(first, free):
                return [J]
            return None
        for J in candidates(blocks[0], free):
            got = go(blocks[1:], free - J)
            if got:
                return [got[0], J] + got[1:]
        return None
    return go(rest, set(c.K))


def candidates(D):
    """The merges of section 8 of L010: safe, with sets J. FOUND gets them for the table of the draft."""
    section = " ".join(DRAFT.read_text(encoding="utf-8").split("\n## 8. ")[1].split("\n## 9. ")[0].split())
    same = read_merges()[350][0][1]
    n, rows = set(), 0
    for i, words, file in CANDIDATES:
        need(words in section, f"candidate {i}: not in section 8 of L010: {words}")
        blocks = lambda t: [[int(x) for x in b.split(",")] for b in re.findall(r"\{([\d, ]+)\}", t)]
        merge = blocks(words) or same                    # 349 has the merge of 350
        c = D[i]
        check_shape_of_merge(c, merge)
        check_safe(c, merge)
        n |= {(i, p) for p in all_pairs(merge)}
        if file:
            t = (REPO / "results" / "merge_walk" / file).read_text(encoding="utf-8")
            need(blocks(re.search(r"^merge.*", t, re.M)[0]) == merge, f"candidate {i}: the merge of the file")
            got = [p for x in t.splitlines() if x.startswith("| ") and (p := check_row(c, merge, x))]
            need(len(set(got)) == len(got) and set(got) == set(all_pairs(merge)), f"candidate {i}: pairs of the table")
            rows += len(got)
        J = find_tree_sets(c, merge)
        need(J, f"candidate {i}: no sets J")
        check_tree_sets(c, merge, J)
        FOUND.setdefault("candidates", {})[i] = merge, [sorted(j) for j in J]
    print(f"merges of section 8 of L010, no results: {', '.join(str(i) for i, *_ in CANDIDATES)}; {len(n)} pairs safe, {rows} printed rows of "
          "paths right, and sets J for each")


def part_merges(D):
    M = read_merges()
    rows, again, pairs = 0, 0, set()
    seen = set()
    print("the sets J of Lemma 4 (for the blocks in the order printed):")
    for i in COVERED:
        c = D[i]
        need(check_completion(c), "")
        for name, merge, table in M[i]:
            check_shape_of_merge(c, merge)
            check_safe(c, merge)
            pairs |= {(i, p) for p in all_pairs(merge)}
            if table is not None:
                got = [p for x in table if (p := check_row(c, merge, x))]
                need(len(set(got)) == len(got) and set(got) == set(all_pairs(merge)), f"{i}: pairs of the table")
                rows += len(got)
            J = find_tree_sets(c, merge)
            need(J, f"{i}: no sets J")
            check_tree_sets(c, merge, J)
            key = (i, tuple(map(tuple, merge)))
            if key not in seen:
                seen.add(key)
                FOUND.setdefault("sets", {})[i] = merge, [sorted(j) for j in J]
                print(f"  {i:3d}  ring {c.r:2d}  " + "  ".join("{" + ", ".join(map(str, b)) + "}: " + ", ".join(map(str, sorted(j)))
                                                              for b, j in zip(merge, J)))
    text = DRAFT.read_text(encoding="utf-8")
    for i in (24, 27, 48, 350):
        block = text.split(f"<!-- BEGIN PATHS {i} -->")[1].split(f"<!-- END PATHS {i} -->")[0]
        merge = M[i][0][1]
        printed = block.strip().splitlines()[2:]
        got = [p for x in printed if (p := check_row(D[i], merge, x))]
        need(set(got) == set(all_pairs(merge)), f"{i}: pairs of the table in L010")
        need(printed == M[i][0][2], f"{i}: the table in L010 is not that of the file")       # so these rows are not counted again
        again += len(got)
    need(len(seen) == len(COVERED), "merges: two merges for one configuration")
    print(f"merges: {len(seen)} for {len(COVERED)} configurations; {len(pairs)} different pairs safe by Lemma 3 with a path found here; "
          f"{rows} different printed rows of paths right, {again} of them printed twice, in a file and in L010")
    candidates(D)


# ------------------------------------------------------------------------------------------------ completions
def part_completions(D):
    for c in D.values():
        check_completion(c)
    print(f"(K1)-(K5) hold for all {len(D)} free completions of the data file")


# ------------------------------------------------------------------------------------------------ combinatorics
def arc_facts(classes, n, pattern):
    """(i) and (ii) for all arcs P ~ Q; for patterns 'one block', for divisions 'a union of classes'."""
    of = {a: cl for cl in classes for a in cl}
    count = 0
    for P in range(n):
        for q in range(2, n, 2):
            Q = (P + q) % n
            if of[P] != of[Q] and q != 0:
                continue
            between = [(P + s) % n for s in range(1, q)]
            if len(between) == 1:
                need(of[between[0]] == {between[0]}, "arc fact (i)")
                count += 1
            if len(between) == 3 and of[between[1]] != of[P]:
                X, Y, Z = between
                need(of[Y] == {Y}, "arc fact (ii): Y")
                need(is_union({X, Z}, classes) and (not pattern or of[X] == {X, Z}), "arc fact (ii): X and Z")
                count += 1
    return count


def families(k):
    """(kind, swaps as sets of arcs)"""
    n = 2 * k
    for s in range(n):
        yield "window", [{(s + t) % n} for t in range(k)]
        yield "fan", [{(s + x) % n for x in range(t)} for t in range(1, n, 2)]
        A = [(s + 2 * i) % n for i in range(k)]
        yield "tail family", [set(A[j:]) for j in range(1, k)] + [{(s - 1) % n}]


def serves(swaps, classes, n):
    """One of the swaps, or its complement within its type or as a whole, is at a union of classes. (A union U and the
    set of all other arcs of the type of U are unions together, so it is enough to look at U.)"""
    return any(is_union(U, classes) for U in swaps)


def part_patterns(D, most=7):
    for k in range(1, most + 1):
        P = patterns(k)
        catalan = 1
        for i in range(k):
            catalan = catalan * 2 * (2 * i + 1) // (i + 2)
        need(len(P) == len(set(P)) == catalan and all(is_pattern(p, k) for p in P), "number of patterns")
        facts = 0
        for p in P:
            B = blocks_of(p, k)
            need(all(len({a % 2 for a in b}) == 1 for b in B), "a block with two types")
            need(not any(cross(a, b) for a, b in combinations(B, 2)) and len(B) == k + 1, "blocks cross")
            facts += arc_facts(B, 2 * k, True)
            for e, f in p:                            # Lemma 6, first sentence
                need(is_union(set(range(e + 1, f + 1)), B), "stretch between two joined change edges")
            if k >= 2:
                need(all(serves(s, B, 2 * k) for _, s in families(k)), "a family fails for a pattern")
        # Lemma 5, step 2: every division into classes gives a pattern whose blocks are unions of classes
        n = 0
        for cl in divisions(k):
            p = pattern_from(cl, k)
            need(is_pattern(p, k), "step 2: not a pattern")
            B = blocks_of(p, k)
            need(all(is_union(b, cl) for b in B), "step 2: a block is not a union of classes")
            need({b for b in B if min(b) % 2 == 0} == {c for c in cl if min(c) % 2 == 0}, "step 2: blocks of the first type")
            n += 1
        need(set(map(frozenset, map(lambda p: blocks_of(p, k), P))) <= set(map(frozenset, divisions(k))), "patterns are divisions")
        print(f"k = {k}: {len(P)} patterns ({facts} uses of the arc facts{'; windows, fans, tail families' if k > 1 else ''}), "
              f"{n} divisions into classes, each with its pattern", flush=True)


def part_section9(D, most=6):
    """The finite steps of section 9 of L010."""
    for k in range(1, most + 1):
        facts = 0
        for cl in divisions(k):
            facts += arc_facts(cl, 2 * k, False)
            if k < 2:
                continue
            for kind, s in families(k):
                need(serves(s, cl, 2 * k), f"section 9: {kind} fails for a division")
            for e in range(2 * k):                    # the member of the fan that its proof names
                X = [(e + t) % (2 * k) for t in range(2 * k)]
                own = next(c for c in cl if X[0] in c)
                m = max(i for i, x in enumerate(X) if x in own) + 1
                need(m % 2 == 1 and is_union(set(X[:m]), cl), "section 9: the fan as proved")
        print(f"section 9, k = {k}: arc facts ({facts} uses), windows, fans, tail families for {len(divisions(k))} divisions",
              flush=True)
    # Separation Lemma: the five sets are disjoint, connected and pairwise joined
    n = 0
    for r in range(4, 15):
        for q in combinations(range(r), 4):
            i, j, i2, j2 = q
            nb = {("z", x): {("z", (x + 1) % r), ("z", (x - 1) % r), "z", ("l", x)} for x in range(r)}
            nb["z"] = {("z", x) for x in range(r)}
            for x in range(r):
                nb["l", x] = {("z", x)}
            nb["l", i].add(("l", i2)), nb["l", i2].add(("l", i))      # a chain seen as an edge between the two images
            nb["l", j].add(("l", j2)), nb["l", j2].add(("l", j))
            Z = [[("z", x) for x in range(r) if a <= x < b] for a, b in ((i, j), (j, i2), (i2, j2))]
            Z.append([("z", x) for x in range(r) if x >= j2 or x < i])
            S = [{"z"}, {*Z[0], ("l", i), ("l", i2)}, {*Z[1], ("l", j), ("l", j2)}, set(Z[2]), set(Z[3])]
            need(all(connected2(s, nb) for s in S), "K5: a set is not connected")
            need(all(any(nb[x] & b for x in a) and not a & b for a, b in combinations(S, 2)), "K5: two sets not joined")
            n += 1
    print(f"section 9, Separation Lemma: the five sets give the complete graph on five vertices, {n} choices of ring vertices, "
          "ring size 4 to 14")
    # Fact 3': the hulls of the blocks of a non-crossing merge are disjoint (exact, ring vertices on a convex curve)
    M = read_merges()
    for i in COVERED:
        for _, merge, _ in M[i]:
            for a, b in combinations(merge, 2):
                need(not any(segments_meet(p, q) for p in combinations(a, 2) for q in combinations(b, 2)), "hulls meet")
    print("section 9, Fact 3': the convex hulls of the blocks are disjoint, for the merges of all configurations")


def connected2(vertices, nb):
    vertices = set(vertices)
    seen, todo = set(), [next(iter(vertices))]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo += [x for x in nb[v] if x in vertices]
    return seen == vertices


def segments_meet(p, q):
    """Closed segments between points (i, i*i) of a parabola; for two points sets on a convex curve the hulls meet only
    if two sides do."""
    pt = lambda i: (i, i * i)
    (a, b), (c, d) = map(lambda s: tuple(map(pt, s)), (p, q))
    det = lambda x, y, z: (y[0] - x[0]) * (z[1] - x[1]) - (y[1] - x[1]) * (z[0] - x[0])
    return det(a, b, c) * det(a, b, d) <= 0 and det(c, d, a) * det(c, d, b) <= 0


# ------------------------------------------------------------------------------------------------ words and lists
def check_list(c, merge, entries, ext, i):
    """Every line; every pattern and every division into classes allows one of the swaps. Returns the helpers and the
    number of lines."""
    done, lines = [], 0
    for w, split, k, kind, swaps in entries:
        A = arcs(w, split)
        need(standard(w) == w and len(w) == c.r and w not in done, f"list {i}: {w}")
        need(len(A) == 2 * k, f"list {i}: {w}: k")
        masks = []
        for U, result, why in swaps:
            lines += 1
            need(swap(w, split, U) == result, f"list {i}: {w}: swap at {sorted(U)}")
            cut = [frozenset(a) <= U for a in A]
            need(all(x or not set(a) & U for x, a in zip(cut, A)), f"list {i}: {w}: {sorted(U)} cuts an arc")
            masks.append({n for n, x in enumerate(cut) if x})
            if why.startswith("E "):
                col = dict(enumerate(result, 1)) | dict(zip(c.K, why[2:]))
                need(len(why) - 2 == len(c.K) and set(col.values()) <= set("abcd")
                     and all(col[x] != col[y] for x in c.rot for y in c.nb[x]), f"list {i}: {w}: colouring {why}")
            elif why == "common swap":
                need(i == 350 and ext(result), f"list {i}: {w}: common swap")
            else:
                m = re.fullmatch(r"entry (\d+)(?: \(as [abcd]+\))?", why)
                need(m and int(m[1]) <= len(done) and done[int(m[1]) - 1] == standard(result), f"list {i}: {w}: {why}")
        for name, ways in (("pattern", all_blocks(k)), ("division", divisions(k))):
            need(all(serves(masks, cl, 2 * k) for cl in ways), f"list {i}: {w}: a {name} allows none of the swaps")
        done.append(w)
    return [w for (w, *_), _ in zip(entries, done)], lines


def part_words(D):
    """Independent of the arguments in words: with (S1), (S2), (S3) no constant word is in S."""
    M, L = read_merges(), read_lists()
    need(sorted(L) == [i for i in L010 if i not in (21, 82, 92, 93)], "lists: configurations")
    total = 0
    for i in COVERED:
        c, ext, done = D[i], Extends(D[i]), set()
        for name, merge, _ in M[i]:
            helpers = []
            if name != "Theorem T" and i in L:
                helpers, n = check_list(c, merge, L[i], ext, i)
                total += n
            if tuple(map(tuple, merge)) in done:
                continue
            done.add(tuple(map(tuple, merge)))
            got = []
            for by in ("patterns", "divisions"):
                a, b, left, rounds = settle(c, merge, helpers, by, ext)
                need(not left, f"{i}: {len(left)} constant words stay, by {by}")
                got.append((a, b, rounds))
            need(got[0] == got[1], f"{i}: patterns and divisions differ")
            print(f"  {i:3d}  {name if name == 'Theorem T' else 'L010/L011':10s} constant {got[0][0]:3d}, not extending "
                  f"{got[0][1]:2d}, helpers {sum(1 for h in helpers if h not in set(constant_words(c.r, merge)))}, "
                  f"rounds {got[0][2]}; nothing stays", flush=True)
    print(f"lists: {total} lines of {len(L)} lists right, for every pattern and every division into classes")


# ------------------------------------------------------------------------------------------------ real triangulations
def test_on_sphere(c, s, ell, rng, trees=None, merge=None):
    """Lemmas 1 to 5 on one triangulation. Returns counts."""
    n = dict(paths=0, equal=0, adjacent=0, merges=0, colourings=0, swaps=0, classes=0)
    K, name = set(c.K), lambda v: v if v > c.r else ell[v]
    H = {v: s.nb[v] - K for v in s.nb if v not in K}
    # Lemma 1
    for x in c.K:
        a, b = s.around(x), [name(v) for v in c.rot[x]]
        need(len(set(b)) == len(b), "Lemma 1: neighbours with one image")
        need(any(a == b[t:] + b[:t] for t in range(len(b))) or any(a[::-1] == b[t:] + b[:t] for t in range(len(b))),
             f"Lemma 1: order at {x}")
    need(all(ell[i % c.r + 1] in H[ell[i]] for i in ell), "Lemma 1: ring edges")
    # Lemma 2
    pos = sorted(ell)
    for _ in range(12):
        u, w = rng.sample(pos, 2)
        P = random_k_path(c, u, w, rng)
        R = path_in(H, set(H), ell[u], ell[w], rng)
        if P is None or R is None:
            continue
        need(ell[u] != ell[w] or len(P) >= 4, "Lemma 2: circuit")
        C = list(map(name, P)) + R[::-1][1:-1] if ell[u] != ell[w] else list(map(name, P))[:-1]
        big, small = s.two_sides(C), sides(c, P)
        test_sides(small, big, name, set(C), c.r)
        n["paths"] += 1
    # Lemma 3, read backwards: if the conclusion fails, the circuit named is short
    for u, w in combinations(pos, 2):
        if ell[u] == ell[w]:
            p = c3(c, u, w)
            if p:
                need(min(map(len, s.two_sides([name(v) for v in p[:-1]]))) >= (2 if len(p) == 6 else 1), "Lemma 3: C3")
                n["equal"] += 1
        elif w not in c.nb[u] and ell[w] in s.nb[ell[u]]:
            p = c4(c, u, w)
            if p and all(ell[a] != ell[b] for a, b in combinations(pos, 2) if differ(c, a, b)):
                need(min(map(len, s.two_sides([name(v) for v in p]))) >= (2 if len(p) == 5 else 1), "Lemma 3: C4")
                n["adjacent"] += 1
    # Lemma 4: the contraction
    if merge:
        apart = all(ell[a] != ell[b] for x, y in combinations(merge, 2) for a in x for b in y)
        free = all(ell[a] == ell[b] or ell[b] not in H[ell[a]] for x in merge for a, b in combinations(x, 2))
        if apart and free:
            contract_merge(c, s, ell, merge, trees)
            n["merges"] += 1
    # Lemma 5
    for _ in range(4):
        f = random_colouring(H, H, rng)
        if f is None:
            continue
        n["colourings"] += 1
        for split in SPLITS:
            a, b = test_classes(c, H, ell, f, split, rng)
            n["classes"] += a
            n["swaps"] += b
    return n


def random_k_path(c, u, w, rng):
    ends = [x for x in c.nb[w] if x > c.r]
    start = rng.choice(sorted(x for x in c.nb[u] if x > c.r))
    p = path_in(c.nb, set(c.K), start, rng.choice(sorted(ends)), rng)
    return [u] + p + [w] if p else None


def test_sides(small, big, name, on, r):
    """Lemma 2: the two sides of P go into the two sides of C."""
    images = [{name(v) for v in side} - on for side in small]
    need(all(v not in on for side in small for v in side if v > r), "Lemma 2: a vertex of K on the circuit")
    need(any(images[0] <= big[t] and images[1] <= big[1 - t] for t in (0, 1)), "Lemma 2: sides")


def contract_merge(c, s, ell, merge, trees):
    d = Drawing(s)
    need(d.euler() == 0, "Euler of the drawing")
    kept = {x for J in trees for x in J}
    for x in c.K:
        if x not in kept:
            d.delete_vertex(x)
    for b, J in zip(merge, trees):
        # a spanning tree of J and the images of the block; all other edges at J are deleted
        J, ends = set(J), {ell[i] for i in b}
        tree, seen, todo = [], {min(J)}, [min(J)]
        while todo:
            x = todo.pop()
            for y in sorted(s.nb[x], key=str):
                if y not in seen and y in J:
                    seen.add(y), tree.append(frozenset((x, y))), todo.append(y)
        for i in sorted(b):
            if ell[i] not in seen:
                x = min(v for v in c.nb[i] if v in J)
                seen.add(ell[i]), tree.append(frozenset((x, ell[i])))
        need(seen == J | ends and len(tree) == len(seen) - 1, "Lemma 4: tree")
        for e in [e for e in list(d.end) if e % 2 == 0 and (d.end[e] in J or d.end[e ^ 1] in J)]:
            if frozenset((d.end[e], d.end[e ^ 1])) not in tree:
                d.delete_edge(e)
        # contract the tree edges
        left = [e for e in d.end if e % 2 == 0 and frozenset((d.end[e], d.end[e ^ 1])) in tree]
        for e in left:
            d.contract(e)
    need(not d.loops(), "Lemma 4: a loop")
    need(d.euler() == 0, "Lemma 4: not planar")
    need(len(d.rot) < len(s.nb) and len(d.end) < len(s.at), "Lemma 4: not smaller")
    # it is H with the images of each block made into one vertex
    H = [v for v in s.nb if v not in set(c.K)]
    one = {v: v for v in H}
    for n, b in enumerate(merge):
        for i in b:
            one[ell[i]] = f"block{n}"
    want = sorted(tuple(sorted((one[a], one[b]))) for a, b in s.at if a in one and b in one and str(a) < str(b))
    have = sorted(tuple(sorted((one_of(d.end[e], one, c, trees), one_of(d.end[e ^ 1], one, c, trees))))
                  for e in d.end if e % 2 == 0)
    need(want == have, "Lemma 4: not the graph H with blocks made into vertices")


def one_of(v, one, c, trees):
    if v in one:
        return one[v]
    return next(f"block{n}" for n, J in enumerate(trees) if v in J)


def chains(H, f, split):
    first = split.split("|")[0]
    comp, n = {}, 0
    for v in H:
        if v in comp:
            continue
        todo = [v]
        while todo:
            x = todo.pop()
            if x in comp:
                continue
            comp[x] = n
            todo += [y for y in H[x] if y not in comp and (f[y] in first) == (f[x] in first)]
        n += 1
    return comp


def test_classes(c, H, ell, f, split, rng):
    """Lemma 5 for one colouring: classes do not cross and give a pattern; the swap at a union of
    blocks is shown by the colouring with the chains exchanged. Returns (classes with two arcs or more, swaps)."""
    w = "".join(f[ell[i]] for i in range(1, c.r + 1))
    A = arcs(w, split)
    k = len(A) // 2
    if not k:
        return 0, 0
    comp = chains(H, f, split)
    of = [{comp[ell[i]] for i in a} for a in A]
    need(all(len(x) == 1 for x in of), "Lemma 5: an arc in two chains")
    classes = {}
    for a, x in enumerate(of):
        classes.setdefault(min(x), set()).add(a)
    cl = [frozenset(x) for x in classes.values()]
    need(not any(cross(a, b) for a, b in combinations(cl, 2)), "Lemma 5: classes cross")
    p = pattern_from(cl, k)
    B = blocks_of(p, k)
    need(is_pattern(p, k) and all(is_union(b, cl) for b in B), "Lemma 5: pattern")
    other, first = pair_of(split), split.split("|")[0]
    for _ in range(3):
        U = frozenset().union(*(b for b in B if rng.random() < .5))
        moved = {comp[ell[i]] for a in U for i in A[a]}
        g = {v: other[f[v]] if comp[v] in moved else f[v] for v in H}
        need(all(g[v] != g[x] for v in H for x in H[v]), "Lemma 5: not a colouring")
        need("".join(g[ell[i]] for i in range(1, c.r + 1)) == swap(w, split, {i for a in U for i in A[a]}), "Lemma 5: swap")
    return sum(len(x) > 1 for x in cl), 3


def part_real(D, each=40, seed=1):
    M = read_merges()
    rng = random.Random(seed)
    total, repeated, edges = {}, 0, 0
    for i in COVERED:
        c = D[i]
        merge = M[i][0][1]
        trees = find_tree_sets(c, merge)
        for t in range(each):
            block = random_identification(c, rng) if t % 3 else {x: x for x in range(1, c.r + 1)}
            s, ell = close_up(c, block, rng)
            repeated += len(set(ell.values())) < c.r
            edges += len({frozenset((ell[x], ell[x % c.r + 1])) for x in ell}) < c.r
            for x, y in test_on_sphere(c, s, ell, rng, trees, merge).items():
                total[x] = total.get(x, 0) + y
    need(min(total.values()) > 0 and repeated and edges, f"real: a case never occurs: {total}")
    print(f"real triangulations: {each * len(COVERED)} for {len(COVERED)} configurations, {repeated} with ring vertices that share a "
          f"vertex, {edges} with a ring edge used twice (seed {seed}): " + ", ".join(f"{x} {y}" for x, y in total.items()))


# ------------------------------------------------------------------------------------------------ are the ring vertices different?
def not_shown_different(c):
    """Pairs of ring vertices for which Lemma P, part 1, of L019 (used again and again) does not give different images."""
    known = {frozenset(p) for p in combinations(range(1, c.r + 1), 2) if common(c, *p)}
    rest = {p: [(q, sides(c, q)) for q in k_paths(c, *p, 5) if len(q) >= 4]
            for p in combinations(range(1, c.r + 1), 2) if frozenset(p) not in known}
    K = lambda a, b: frozenset((a, b)) in known
    while True:
        new = []
        for (u, w), paths in rest.items():
            for q, ss in paths:
                def enough(s):
                    ring = [y for y in s if y <= c.r and any(x in q[1:-1] for x in c.nb[y]) and (K(y, u) or K(y, w))]
                    add = 2 if any(K(a, b) for a, b in combinations(ring, 2)) else min(1, len(ring))
                    return sum(v > c.r for v in s) + add >= (2 if len(q) == 6 else 1)
                if all(map(enough, ss)):
                    new.append((u, w))
                    break
        if not new:
            return sorted(rest)
        for p in new:
            known.add(frozenset(p))
            del rest[p]


def one_vertex(c, u, w):
    """Positions u and w share a vertex, no others do. Goes through all fillings of a hole with at most 5 edges (one with
    more inner vertices makes the hole itself a short circuit). For each: a short circuit among K, the ring and this hole,
    counting only vertices there, so that it is short whatever the rest is; or a complete example without a short circuit.
    Returns (reasons, example)."""
    block = {x: x for x in range(1, c.r + 1)}
    block[w] = u
    n, why = 0, []
    while True:
        got = layered(c, block, 1, small=n)
        if got is None:
            return why, None
        s, ell = got
        far = {v for v in s.nb if isinstance(v, str) and v[0] in "wm"}
        known = set(s.nb) - far
        inside_far = {e for e in s.at if known >= set(e)
                      and set(s.t[s.at[e]]) & far and set(s.t[s.at[e[1], e[0]]]) & far}
        nb = {v: {x for x in s.nb[v] if x in known and (v, x) not in inside_far} for v in known}
        p = s.short_circuit(known, nb)
        if p is None:
            need(s.short_circuit() is None and min(map(len, s.nb.values())) >= 5, f"{c.name}: {u}, {w}: undecided")
            return why, (s, ell)
        why.append(", ".join(str(v).replace("o", "ring ") for v in p))
        n += 1


def part_different(D):
    """Where the way of L019 (all ring vertices are different) works for the covered configurations and where not."""
    yes, circuits, false = [], [], []
    for i in COVERED:
        c = D[i]
        rest = not_shown_different(c)
        need(not any(set(p) & set(q) == set() for p, q in combinations(rest, 2)), f"{i}: two pairs at once")
        # two of the pairs together would make two images equal that are known to be different
        for p, q in combinations(rest, 2):
            x, y = set(p) ^ set(q)
            need(differ(c, x, y), f"{i}: {p} and {q} together")
        if not rest:
            yes.append(i)
            continue
        open_ = []
        for p in rest:
            why, example = one_vertex(c, *p)
            if example is None:
                FOUND.setdefault("circuits", []).append((i, p))
                print(f"  {i}: {p[0]} and {p[1]} have different images: a short circuit in each of {len(why)} fillings, for example "
                      + why[0])
            else:
                s, ell = example
                test_on_sphere(c, s, ell, random.Random(5))
                print(f"  {i}: {p[0]} and {p[1]} HAVE ONE IMAGE in a triangulation with {len(s.nb)} vertices in which {i} "
                      "appears and which has no short circuit")
                open_.append(p)
                FOUND.setdefault("one image", {})[i, p] = len(s.nb)
        (false if open_ else circuits).append(i)
    print(f"all ring vertices different by Lemma P of L019: {yes}; by further circuits: {circuits}; "
          f"does not follow from RSST (2.1): {false}")
    FOUND["different"] = yes, circuits, false


# ------------------------------------------------------------------------------------------------ the theorems, with the programs of src/
def conf(c):
    return Conf(c.r, {v: list(c.adj[v]) for v in range(1, c.n + 1)}, "member")


def merge_of(name, at, r, kind=0):
    """The merge as the text of the theorem names it; ring vertices as in the text, 1 = first name of the ring."""
    shared = [v for k, v in at.items() if k[0] == "b" and k[1:].isdigit()]
    if name == "A":
        return [sorted(shared)]
    if name == "B":
        return [sorted(shared + [at["t"]]), sorted((at["y"], at["y'"]))]
    if name == "C":
        return [sorted(shared + [1, 5]), [2, 4]]
    if name == "D":
        return [sorted(shared + [at["t"], at["g"]]), sorted((at["q"], at["q2"]))]
    if name in "EG":
        return [sorted(shared + [at["o"], at["t"], at["u"]])]
    return [sorted(shared + [1, 6 if name == "F" else 4 + kind]), [2, 4]]


def sets_of(name, at, r):
    out = []
    for J in TREES[name][1]:
        if J is None:
            out.append([v for v in at.values() if v > r])
        else:
            named = [at[x] for x in J if x != "x"]
            rim = [v for k, v in at.items() if k[0] == "x" and k[1:].isdigit()] if "x" in J else []
            out.append(sorted(set(named + rim)))
    return out


def members(most):
    """Members of the eight families with ring size at most `most`."""
    for n in range(1, most // 2 + 1):
        for u in product((1, 2), repeat=n):
            m = sum(u)
            for name, make, least in (("A", member_a, 4), ("B", member_b, 2), ("C", member_c, 4), ("D", member_d, 2)):
                if m >= least and {"A": 1, "B": 5, "C": 4, "D": 6}[name] + 2 * n - 1 <= most:
                    x = make(u)
                    if x.r <= most:
                        yield name, x.c, x.at, 0
            for name in "EFG":
                make, least = THEOREMS[name][1:]
                if m >= least and 2 * n + 5 <= most:
                    x = make(u)
                    x = getattr(x, "m", x)
                    if x.r <= most:
                        yield name, x.c, x.at, 0
            for kind in (1, 2):
                if m >= 4 and 2 * n + 3 + kind <= most:
                    f = check_two_fronts.Front(kind, "".join("6P"[y - 1] for y in u))
                    yield "T", f.c, f.at, kind


def part_families(D, most=15):
    n, shapes = {}, {}
    for name, c, at, kind in members(most):
        if c.r < 6:
            need(name == "A" and c.r == 5, "a small ring")      # the rim of five fives, left out in the text
            continue
        k = conf(c)
        check_completion(k)
        merge = merge_of(name, at, c.r, kind)
        check_shape_of_merge(k, merge)
        if c.r <= 13:
            check_safe(k, merge)
        check_tree_sets(k, merge, sets_of(name, at, c.r))
        n[name] = n.get(name, 0) + 1
        shapes.setdefault(name, set()).add(shape_of(k))
        if len(merge) == 2:                              # damage: the two sets exchanged
            try:
                check_tree_sets(k, merge, sets_of(name, at, c.r)[::-1])
            except Refused:
                n["damage"] = n.get("damage", 0) + 1
            else:
                need(False, "damage: the sets J exchanged are not refused")
    damage = n.pop("damage")
    need(set(n) == set(TREES), "a family without members")
    print(f"(K1)-(K5) and the sets J of the table, ring size up to {most}; every pair safe by Lemma 3 up to ring size 13: "
          + ", ".join(f"{k} {v} members" for k, v in sorted(n.items()))
          + f"; with the two sets exchanged refused {damage} times", flush=True)
    different = set().union(*shapes.values())
    print(f"of these {sum(n.values())} members, up to isomorphism and reflection {len(different)} are different: "
          + ", ".join(f"{k} {len(v)}" for k, v in sorted(shapes.items())), flush=True)
    FOUND["members"] = {k: (n[k], len(shapes[k])) for k in TREES}, len(different)
    need(shapes["C"] | shapes["F"] == shapes["T"] and not shapes["C"] & shapes["F"], "T is not C and F together")
    need(len(different) == sum(len(v) for k, v in shapes.items() if k not in "CF"), "a member of two other theorems")


def part_theorems(D):
    cfgs = parse()
    for table, where in ((check_merge_walk.MEMBERS, "L010"), (check_hubs.MEMBERS, "L011")):
        for i, row in table.items():
            left = []
            for by in (pattern_classes, src_divisions):
                t = time.time()
                m = row[0](row[1], by)
                left.append((set(m.left), sorted(set(m.failed))))
                n = m.counts
                print(f"  {where} {i:3d} {row[0].__name__[-1].upper()} {'patterns ' if by is pattern_classes else 'divisions'}: "
                      f"ways gone through {n.get('patterns', n.get('ways', 0))}, colourings {n.get('colourings', 0)}, "
                      f"words left over {len(m.left)}; {time.time() - t:.0f} s", flush=True)
            need(left[0] == left[1], f"{i}: divisions leave other words than patterns")
            need(where == "L010" or not left[0][0], f"{i}: words left over")
            # the member is the configuration, and what is left over is in its list
            check_merge_walk.member_numbers(cfgs[i - 1], i, row[0](row[1]), table)
            if where == "L010" and left[0][0]:
                words, _ = check_merge_walk.member_words(cfgs[i - 1], i)
                need(words <= {e[0] for e in read_lists()[i]}, f"{i}: a word left over is not in the list")
    # the colouring rules of 24, 27, 48 and 350, and that what they leave over is in the lists
    proofs = check_merge_walk.read_folder()
    for i in (24, 27, 48, 350):
        found = check_merge_walk.check_proof(cfgs[i - 1], proofs[i])
        print(f"  L010 {i:3d} rule in words and list: {found}", flush=True)
    draft = (REPO / "notes" / "draft-L014-two-fronts-and-tables.md").read_text(encoding="utf-8")
    text = check_two_fronts.Text(draft)
    check_two_fronts.check_members(cfgs, draft, text)
    part = draft.split("<!-- BEGIN MEMBERS -->")[1].split("<!-- END MEMBERS -->")[0]
    for line in part.strip().splitlines()[2:]:
        i, kind, row = [x.strip() for x in line.strip("|").split("|")][:3]
        got = []
        for by in (pattern_classes, src_divisions):
            t = time.time()
            s = check_two_fronts.Steps(check_two_fronts.Front({"first": 1, "second": 2}[kind], row), text, by)
            got.append(s.theorem())
            print(f"  L014 {i:>3s} T {'patterns ' if by is pattern_classes else 'divisions'}: {got[-1][0]} words, chains of at most "
                  f"{got[-1][1]}, uses of cases {sum(s.counts.values())}; {time.time() - t:.0f} s", flush=True)
        need(got[0][0] == got[1][0], f"{i}: words")
    print("Theorems A to G and T: every step for the covered members, for all patterns and for all divisions into classes")


# ------------------------------------------------------------------------------------------------ the credit
NOTE = REPO / "notes" / "outside-families.md"


def read_table(text):
    """Name of the family -> (first hub degree, members in order)."""
    out = {}
    for line in text.split("## 1. ")[1].split("## 2. ")[0].splitlines():
        x = [y.strip() for y in line.strip().strip("|").split("|")]
        if len(x) != 3 or not re.match(r"F|Hex|Hept", x[0]):
            continue
        names = re.sub(r"\(.*?\)", "", x[0]).split("/")
        members, size = re.fullmatch(r"(.*)\((\d+)(?: to \d+)?\)", x[2]).groups()
        rows = members.split("/")
        need(len(names) == len(rows), f"names and members: {line}")
        for name, row in zip(names, rows):
            out[name.strip()] = int(size), [int(y) for y in row.split(",")]
    return out


def inside(c):
    return {x: len(c.rot[x]) for x in c.K}, {x: [y for y in c.rot[x] if y > c.r] for x in c.K}


def put_five(degree, rot, h, u, v):
    """A new five x of the row round h, after its neighbour u: between u and v, where v follows u at h, or, if v is None,
    at the end of the row, which is then u."""
    x = max(rot) + 1
    degree, rot = dict(degree), {y: list(row) for y, row in rot.items()}
    rot[h].insert(rot[h].index(u) + 1, x)
    if v is None:
        rot[u].insert(rot[u].index(h), x)
        rot[x] = [h, u]
    else:
        rot[u][rot[u].index(v)] = x
        rot[v][rot[v].index(u)] = x
        rot[x] = [v, h, u]
    degree[x], degree[h] = 5, degree[h] + 1
    return degree, rot, x


def grows(D, size, members):
    """A hub h of the first member and a place in the row round it that give the other members: (h, u, v) as in put_five."""
    c = D[members[0]]
    degree, rot = inside(c)
    for turn in (1, -1):                                 # as drawn, and reflected
        whole = {x: c.rot[x][::turn] for x in c.K}
        start = {x: row[::turn] for x, row in rot.items()}
        for h in c.K:
            if degree[h] != size:
                continue
            for u, v in zip(whole[h], whole[h][1:] + whole[h][:1]):
                if u <= c.r or (v > c.r and not any(p <= c.r for p in c.nb[u] & c.nb[v])):
                    continue
                d, t, w, good = degree, start, u, True
                for i in members[1:]:
                    d, t, w = put_five(d, t, h, w, v if v > c.r else None)
                    good = good and shape(d, t) == shape(*inside(D[i]))
                if good:
                    return h, u, v
    return None


def part_credit(D):
    """Which covered configurations belong to families of the outside repository. The members are read from the table in section 1 of
    notes/outside-families.md. In each family all others must arise from the first by putting fives into the row round one hub, always
    at one place. This tests that the members named are one family, not what the outside repository says."""
    table = read_table(NOTE.read_text(encoding="utf-8"))
    need(len(table) == 17, f"credit: {len(table)} families")
    named = {i for _, row in table.values() for i in row}
    need(len(named) == 49, f"credit: {len(named)} members")
    hit = {i: [name for name, (_, row) in table.items() if i in row] for i in COVERED if i in named}
    refused = 0
    for name, (size, row) in table.items():
        need(grows(D, size, row), f"credit: {name}: the members {row} do not arise by putting in fives")
        if len(row) > 1:                                 # damage: another configuration in the place of the last member
            for i in set(COVERED) - set(row):
                need(not grows(D, size, row[:-1] + [i]), f"credit: {name} with {i} at the end is not refused")
                refused += 1
    FOUND["credit"] = hit
    print(f"credit: 17 families of the note, {len(named)} members; in each family all arise from the first by fives at one place of the row; "
          f"{refused} wrong members refused")
    print(f"covered configurations in them, {len(hit)} of {len(COVERED)}: " + "; ".join(f"{i} ({', '.join(x)})" for i, x in sorted(hit.items())))


# ------------------------------------------------------------------------------------------------ the text
def marked(text, name):
    a, b = f"<!-- BEGIN {name} -->\n", f"\n<!-- END {name} -->"
    need(text.count(a) == text.count(b) == 1 and text.index(a) < text.index(b), f"text: marks of {name}")
    return text.split(a)[1].split(b)[0]


def example(D):
    """The example of section 4: entry 7 of the list of 24 in L010, every pattern with its blocks and the swap."""
    merge = read_merges()[24][0][1]
    entries, ext = read_lists()[24], Extends(D[24])
    w, split, k, _, swaps = entries[6]
    A = arcs(w, split)
    name = lambda a: "{" + "".join(map(str, sorted(a, key=lambda x: (x - A[0][0]) % 8))) + "}"
    out = ["| Chords | Blocks | Swap | New word | Not in S, because |", "|---|---|---|---|---|"]
    for p in patterns(k):
        B = blocks_of(p, k)
        U, new, why = next(s for s in swaps if is_union({n for n, a in enumerate(A) if set(a) <= s[0]}, B))
        need(swap(w, split, U) == new, "example: swap")
        blocks = ", ".join("{" + ", ".join(name(A[a])[1:-1] for a in sorted(b)) + "}" for b in sorted(B, key=min))
        reason = f"it extends, 9 to 13 being {why[2:]}" if why.startswith("E ") else f"it is `{standard(new)}`, entry {re.search(r'[0-9]+', why)[0]} there"
        out.append(f"| {', '.join(f'{e + 1}–{f + 1}' for e, f in p)} | {blocks} | {name(U)} | `{new}` | {reason} |")
    check_list(D[24], merge, entries, ext, 24)
    return f"`{w}`, split {split.replace('|', ' ∣ ')}, arcs " + " · ".join(name(a)[1:-1] for a in A) + ":\n\n" + "\n".join(out)


def tables(D):
    """The tables of the draft between marks, as they have to be."""
    out = {"EXAMPLE": example(D)}
    out["SETS"] = "\n".join(["| Theorem | Blocks | J of the first block | J of the second block |", "|---|---|---|---|"] + [x[0] for x in TREES.values()])
    b = lambda x: "{" + ", ".join(map(str, x)) + "}"
    out["SMALL"] = "\n".join(["| Configuration | Blocks | Sets J |", "|---|---|---|"] + [
        f"| {i} | {'; '.join(map(b, FOUND['sets'][i][0]))} | {'; '.join(', '.join(map(str, j)) for j in FOUND['sets'][i][1])} |" for i in (24, 27, 48, 350)])
    out["CANDIDATES"] = "\n".join(["| Configuration | Blocks | Sets J |", "|---|---|---|"] + [
        f"| {i} | {'; '.join(map(b, m))} | {'; '.join(', '.join(map(str, j)) for j in J)} |" for i, (m, J) in FOUND["candidates"].items()])
    yes, circuits, false = FOUND["different"]
    say = lambda i: ", ".join(f"{u} and {w} ({n} vertices)" for (x, (u, w)), n in FOUND["one image"].items() if x == i)
    out["DIFFERENT"] = "\n".join(["| Configuration | Have the ring vertices different images? |", "|---|---|",
                                  f"| {', '.join(map(str, yes))} | yes, by Lemma P of L019 |",
                                  f"| {', '.join(map(str, circuits))} | yes, by Lemma P and other short circuits, found by the program |"] + [
                                  f"| {i} | **not by (∗) alone.** One image in an example: {say(i)} |" for i in false])
    each, all_ = FOUND["members"]
    out["MEMBERS"] = "\n".join(["| Theorem | " + " | ".join(each) + " | all |", "|---" * (len(each) + 2) + "|",
                                "| Rows | " + " | ".join(str(x) for x, _ in each.values()) + f" | {sum(x for x, _ in each.values())} |",
                                "| Different configurations | " + " | ".join(str(x) for _, x in each.values()) + f" | {all_} |"])
    hit = FOUND["credit"]
    out["CREDIT"] = "\n".join(["| Configuration | Family there |", "|---|---|"] + [f"| {i} | {', '.join(x)} |" for i, x in sorted(hit.items())]
                               + [f"| {', '.join(str(i) for i in COVERED if i not in hit)} | in none of the 17 families of the note |"])
    return out


TOOLS = {"Walk Lemma": r"\bwalks?\b|Walk Lemma", "List Lemma": r"List Lemma", "Parity fact": r"[Pp]arity fact"}
# Row of RESTS (its first cell) -> draft and the sections with its proof
PLACES = {
    "L010, A, even degree": (DRAFT, "2"), "L010, B, even degree": (DRAFT, "3"), "L010, C, with a pair": (DRAFT, "4"),
    "L010, A, B, C and lists": (DRAFT, "234"), "L010, D": (DRAFT, "5"), "L010, sections 6 and 7": (DRAFT, "67"),
    "L011, E": (DRAFT11, "2"), "L011, F": (DRAFT11, "3"), "L011, G": (DRAFT11, "4"),
    "L014, T, m odd": (DRAFT14, "2"), "L014, T, m = 4": (DRAFT14, "2"),
}


def tools_in(text):
    return [name for name, x in TOOLS.items() if re.search(x, text)]


def check_tools(rows):
    """The column "Besides" of RESTS names a tool exactly if the sections with the proof do; for 24, 27, 48 and 350 one by one."""
    need([x[0].strip() for x in rows] == list(PLACES), "text: RESTS: first column")
    for row in rows:
        file, numbers = PLACES[row[0].strip()]
        text = file.read_text(encoding="utf-8")
        parts = [re.search(rf"^## {n}\. .*?(?=^## )", text, re.M | re.S)[0] for n in numbers]
        said = row[3]
        if numbers == "67":
            for i in (24, 27, 48, 350):
                own = re.search(rf"^\*\*Configuration {i}\*\*.*?(?=^\*\*Configuration |\Z)", "".join(parts), re.M | re.S)[0]
                there = [name for name, y in re.findall(r"(\w+ (?:Lemma|fact)) for ([\d, and]+)", said) if str(i) in re.findall(r"\d+", y)]
                need(sorted(there) == sorted(tools_in(own)), f"text: RESTS: tools for {i}: {there}, the proof has {tools_in(own)}")
        else:
            there = [name for name in TOOLS if name in said]
            need(there == tools_in("".join(parts)), f"text: RESTS: tools for {row[0].strip()}: {there}")


def compare_text(text, want):
    for name, x in want.items():
        for a, b in zip_longest(marked(text, name).split("\n"), x.split("\n")):
            need(a == b, f"text: {name}: stands there {a!r}, should be {b!r}")
    rows = [x.strip("|").split("|") for x in marked(text, "RESTS").split("\n")[2:]]
    for draft, those in (("L010", L010), ("L011", L011), ("L014", L014)):
        said = [int(i) for x in rows if x[0].strip().startswith(draft) for i in re.findall(r"\d+", x[1])]
        need(sorted(said) == sorted(those), f"text: RESTS: configurations of {draft}")
    check_tools(rows)
    names = set(re.findall(r"<!-- (?:BEGIN|END) ([A-Z]+) -->", text))
    need(names == {*want, "RESTS"}, f"text: marks {names}")
    for name in re.findall(r"`((?:src|results|notes)/[\w/.-]+)`", text) + ["notes/" + x for x in re.findall(r"\]\(([\w.-]+\.md)\)", text)]:
        need((REPO / name).exists(), f"text: {name} does not exist")


def part_text(D):
    for part, name in ((part_merges, "sets"), (part_different, "different"), (part_families, "members"), (part_credit, "credit")):
        if name not in FOUND:
            part(D)
    want = tables(D)
    compare_text(TEXT.read_text(encoding="utf-8"), want)
    print(f"the draft has these tables: {', '.join(want)}, and RESTS names the covered configurations and the tools of their proofs")


PARTS = dict(completions=part_completions, merges=part_merges, patterns=part_patterns, section9=part_section9, words=part_words, real=part_real,
             different=part_different, families=part_families, theorems=part_theorems, credit=part_credit, text=part_text)


def main(names):
    if any(x not in PARTS for x in names):
        print(__doc__)
        return 2
    start = time.time()
    try:
        D = read_data()
        for name in names or PARTS:
            t = time.time()
            print(f"== {name}", flush=True)
            PARTS[name](D)
            print(f"   {time.time() - t:.0f} s", flush=True)
    except (Refused, Rejected) as e:
        print("REFUSED:", e)
        return 1
    print(f"all right, {time.time() - start:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
