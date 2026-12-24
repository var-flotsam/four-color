"""Computer tests of the statements in notes/draft-L007-merge-then-chains.md.

Usage:  python -m src.test_merge_chain_lemmas        prints what was tested; the last line is "ok"
        python -m src.test_merge_chain_lemmas before PATH ...    checks the certificates in these files, or in the
            files ring-*.txt of these folders, and compares them with the columns "_before" of
            results/merge_chains_contract_search.csv; nothing else is tested

The stored output is results/merge_chain_lemma_tests.txt. The run needs no cache files and
uses fixed random seeds. The tests on random graphs are evidence, not proof; the tests of
Lemmas 4, 8, 10 and 11 list all cases for the numbers of change edges they name.

  1. The facts about the 633 free completions that the draft states as properties of the data.
  2. Lemma 4 for every division of 2k arcs into classes, k = 1, ..., 7, and that every window and
     every fan has a member whose swap takes only whole classes.
  3. Theorem 1 and Lemma 9 on random plane graphs, the ring being the boundary walk of a face.
     Only walks that pass some vertex twice are kept. Controls: random closed walks that bound
     no face; windows and fans with one member left out.
  4. Lemma 6 on internally 6-connected triangulations: every circuit of length 3 to 5 and every
     choice of all but one of its edges as Y. Controls: conditions left out.
  5. The tables of the worked example (configuration 8), read from the draft.
  6. What the draft says about the largest consistent set C' of configurations 3, 4 and 8.
  7. Short steps: end edges and Lemmas 8, 10 and 11 with all patterns, k = 1, ..., 7; the least size of a
     sufficient family; the number of least families of pairs, k = 2, ..., 8, and of all least families, k = 2, ..., 5.
  8. The paragraph of numbers in the draft against results/merge_chains.csv.
  9. The passage on the contract search against results/merge_chains_contract_search.csv.
"""
from __future__ import annotations

import csv
import random
import re
import sys
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path
from statistics import median

from .check_lemma_C import faces_of, generate
from .counting import proper_noncrossing
from .rsst_format import parse
from .stage3_small_identities import partition_is_safe, surely_distinct_simple

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "notes" / "draft-L007-merge-then-chains.md"
TABLE = ROOT / "results" / "merge_chains.csv"
SEARCH = ROOT / "results" / "merge_chains_contract_search.csv"
SPLITS = ("ab|cd", "ac|bd", "ad|bc")


def standard(word) -> str:
    """Rename the colours so that a, b, c, d appear in this order."""
    word = list(word)
    first = list(dict.fromkeys(word))
    return "".join("abcd"[first.index(x)] for x in word)


@cache
def pairings(n: int) -> list[tuple[tuple[int, int], ...]]:
    """All patterns: divisions of 0, ..., n-1 into pairs that do not cross, each pair in increasing order."""
    def grow(points):
        if not points:
            yield ()
            return
        for j in range(1, len(points), 2):
            for inside in grow(points[1:j]):
                for outside in grow(points[j + 1:]):
                    yield ((points[0], points[j]),) + inside + outside
    return list(grow(tuple(range(n))))


def positions(D, n: int) -> list[bool]:
    """U(D) for the end edges D. Edge i lies between the positions (or arcs) i and i + 1; answer for 0, ..., n-1."""
    return [sum(e < i for e in D) % 2 == 1 for i in range(n)]


def fits(D, m) -> bool:
    return all((e in D) == (f in D) for e, f in m)


def windows(k: int) -> list[list[tuple[int, int]]]:
    n = 2 * k
    return [[tuple(sorted(((s + t) % n, (s + t + 1) % n))) for t in range(k)] for s in range(n)]


def fans(k: int) -> list[list[tuple[int, int]]]:
    n = 2 * k
    return [[tuple(sorted((x, (x + t) % n))) for t in range(1, n, 2)] for x in range(n)]


# 1 ------------------------------------------------------------------------

def data_facts(cfgs) -> None:
    for c in cfgs:
        r = c.r
        assert r >= 6
        assert all(abs(u - v) in (1, r - 1) for u in range(1, r + 1) for v in c.adj[u] if v <= r)
        for x in range(r + 1, c.n + 1):
            row = c.adj[x]
            assert all(v == u % r + 1 for u, v in zip(row, row[1:] + row[:1]) if u <= r and v <= r)
    print(f"1. {len(cfgs)} free completions: ring size at least 6, only ring edges between ring vertices, "
          "neighbours listed in the direction of the ring")


# 2 ------------------------------------------------------------------------

def divisions(n: int):
    """Divisions of the arcs 0..n-1 into classes; arcs in one class have the same type (parity)."""
    def grow(labels):
        if len(labels) == n:
            yield tuple(labels)
            return
        for x in range(max(labels, default=-1) + 2):
            if all((j - len(labels)) % 2 == 0 for j, y in enumerate(labels) if y == x):
                yield from grow(labels + [x])
    return grow([])


def non_crossing_divisions(n: int):
    """The same without those in which two classes cross; a crossing is noticed when its last arc is added."""
    def grow(labels):
        if len(labels) == n:
            yield tuple(labels)
            return
        for x in range(max(labels, default=-1) + 2):
            mine = [j for j, y in enumerate(labels) if y == x]
            if all((j - len(labels)) % 2 == 0 for j in mine) and not any(
                    set(labels[:j]) & set(labels[j + 1:]) - {x} for j in mine):
                yield from grow(labels + [x])
    return grow([])


def crosses(label) -> bool:
    return any(label[a] == label[c] != label[b] == label[d] for a, b, c, d in combinations(range(len(label)), 4))


def lemma_4() -> None:
    counts = []
    for k in range(1, 8):
        n = 2 * k
        if k < 7:                                          # the shorter list is right: compare with the definition
            assert list(non_crossing_divisions(n)) == [label for label in divisions(n) if not crosses(label)]
        families = [[positions(D, n) for D in F] for F in windows(k) + fans(k)] if k > 1 else []
        # change edge i lies between arcs i and i + 1; a pair (e, f) separates e+1..f from the rest
        blocks = [[tuple(e < i <= f for e, f in m) for i in range(n)] for m in pairings(n)]
        done = 0
        for label in non_crossing_divisions(n):
            same = [(i, j) for i, j in combinations(range(n), 2) if label[i] == label[j]]
            assert any(all(b[i] == b[j] for i, j in same) for b in blocks), label
            assert all(any(all(U[i] == U[j] for i, j in same) for U in F) for F in families), label
            done += 1
        counts.append(done)
    print("2. Lemma 4 holds for all divisions into non-crossing classes, k = 1, ..., 7:", counts,
          "and each time every window and every fan (k > 1) has a member that cuts no class")


# 3 ------------------------------------------------------------------------

def shown(near, walk) -> set:
    """All colourings that the 4-colourings (colours 0..3) of the graph show on the walk."""
    order, out, f = list(near), set(), {}

    def grow(k):
        if k == len(order):
            out.add(tuple(f[v] for v in walk))
            return
        for x in range(4):
            if all(f.get(u) != x for u in near[order[k]]):
                f[order[k]] = x
                grow(k + 1)
                del f[order[k]]
    grow(0)
    return out


def consistent(S) -> bool:
    """For every colouring and split some pattern has all its allowed swaps inside S."""
    for w in S:
        r = len(w)
        for d in (1, 2, 3):                       # the pairs are {x, x xor d}
            change = [i for i in range(r) if (w[i] in (0, d)) != (w[(i + 1) % r] in (0, d))]
            for m in pairings(len(change)):
                cuts = [(change[a], change[b]) for a, b in m]
                region = [tuple(e < i <= f for e, f in cuts) for i in range(r)]
                names = sorted(set(region))
                assert len(names) == len(change) // 2 + 1
                if all(tuple(x ^ d if z >> names.index(region[i]) & 1 else x for i, x in enumerate(w)) in S
                       for z in range(1 << len(names))):
                    break
            else:
                return False
    return True


def lemma_9(S) -> Counter:
    """For every colouring in S, split, window and fan: some member has its swap in S. Counts, also for the control.
    Colourings that differ by names of the colours count once, and so does a family that is both a window and a fan."""
    out: Counter = Counter()
    for w in S:
        r = len(w)
        if standard(w) != "".join("abcd"[x] for x in w):      # S is closed under renaming
            continue
        for d in (1, 2, 3):
            change = [i for i in range(r) if (w[i] in (0, d)) != (w[(i + 1) % r] in (0, d))]
            k = len(change) // 2
            if k < 2:
                continue
            for F in {frozenset(F) for F in windows(k) + fans(k)}:
                inside = []
                for D in F:
                    U = positions([change[e] for e in D], r)
                    inside.append(tuple(x ^ d if u else x for x, u in zip(w, U)) in S)
                assert any(inside), (w, d, F)
                out["families"] += 1
                out["needed"] += sum(inside) == 1  # leaving that member out would give a false step
    return out


def theorem_1(wanted: int = 400) -> None:
    rng = random.Random(7)
    steps: Counter = Counter()
    tested = twice = control = control_bad = 0
    while tested < wanted:
        near, faces, size = {0: {1}, 1: {0}}, [[0, 1]], rng.randint(4, 8)
        for _ in range(rng.randint(size, 3 * size)):         # a pendant vertex in a corner, or an edge across a face
            k = rng.randrange(len(faces))
            w = faces[k]
            if len(near) < size and rng.random() < 0.6:
                i, v = rng.randrange(len(w)), len(near)
                near[v] = {w[i]}
                near[w[i]].add(v)
                faces[k] = w[:i + 1] + [v] + w[i:]
            else:
                i, j = sorted(rng.sample(range(len(w)), 2))
                if w[i] != w[j] and w[j] not in near[w[i]]:
                    near[w[i]].add(w[j])
                    near[w[j]].add(w[i])
                    faces[k] = w[i:j + 1]
                    faces.append(w[j:] + w[:i + 1])
        walks = [w for w in faces if 6 <= len(w) <= 9 and len(set(w)) < len(w)]
        if not walks:
            continue
        w = rng.choice(walks)
        r = len(w)
        S = shown(near, w)
        assert consistent(S), (near, w)
        steps += lemma_9(S)
        tested += 1
        twice += len({frozenset((w[i], w[i - 1])) for i in range(r)}) < r
        other = [rng.choice(list(near))]
        while len(other) < r:
            other.append(rng.choice(sorted(near[other[-1]])))
        if other[0] in near[other[-1]]:
            control += 1
            control_bad += not consistent(shown(near, other))
    assert control_bad and steps["needed"]
    print(f"3. Theorem 1 holds for {tested} boundary walks chosen because they repeat a vertex ({twice} also use an edge "
          f"twice); control: fails for {control_bad} of {control} random closed walks")
    print(f"   Lemma 9 holds there for all {steps['families']} cases (colouring up to renaming, split, window or fan; none twice); control: in "
          f"{steps['needed']} of them only one member leads into S, so the family without it would be wrong")


# 4 ------------------------------------------------------------------------

def circuits(rot, longest: int = 5):
    def grow(path):
        for z in rot[path[-1]]:
            if z == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield list(path)
            elif z > path[0] and z not in path and len(path) < longest:
                yield from grow(path + [z])
    for s in sorted(rot):
        yield from grow([s])


def lemma_6(walks: int = 40) -> None:
    triangulations = generate(walks, random.Random(1))
    stats: Counter = Counter()
    for rot in triangulations:
        faces = faces_of(rot)
        for C in circuits(rot):
            edges = [frozenset((C[i], C[i - 1])) for i in range(len(C))]
            stats["circuits"] += 1
            for left_out in edges:
                Y = [e for e in edges if e != left_out]
                stats["choices"] += 1
                if any(e | f in faces for e, f in combinations(Y, 2)):
                    stats["control: not sparse"] += 1
                    continue
                assert len(Y) == 4, "a sparse Y of at most 3 edges closes up with one more edge"
                stats["sparse, with 4 edges"] += 1
                for v in rot:
                    if sum(u in C for u in rot[v]) >= 3:
                        faced = all(v not in e and e | {v} in faces for e in Y)
                        assert len(rot[v]) == 5 and faced, "a triad exists"
                        stats["control: would have a triad without the clause on facing"] += 1
    sizes = sorted(len(t) for t in triangulations)
    print(f"4. Lemma 6 holds on {len(triangulations)} internally 6-connected triangulations with {sizes[0]} to {sizes[-1]} "
          "vertices:", "; ".join(f"{k} {v}" for k, v in sorted(stats.items())))


# 5 ------------------------------------------------------------------------

def example(cfgs) -> None:
    text = DRAFT.read_text(encoding="utf-8")
    rows = [[x.strip() for x in line.strip("|").split("|")]
            for line in text[text.index("## Worked example"):text.index("## What is known and what is new")].splitlines() if line.startswith("|")]
    number = lambda s: [int(x) for x in re.findall(r"\d+", s)]
    c = cfgs[7]
    r = c.r
    near = {int(q[0]): set(number(q[1]) + number(q[2])) for q in rows if q[0].isdigit()}
    assert near == {v: set(c.adj[v]) for v in range(r + 1, c.n + 1)}
    inner = {frozenset((v, u)) for v in near for u in near[v]}
    assert len(inner) == 23

    block = (1, 3, 5, 7)
    assert partition_is_safe(c, tuple([tuple(v - 1 for v in block)] + [(v - 1,) for v in range(1, r + 1) if v not in block]))
    pairs = [q for q in rows if re.fullmatch(r"\d, \d", q[0])]
    assert [tuple(number(q[0])) for q in pairs] == list(combinations(block, 2))
    for q in pairs:
        u, w = number(q[0])
        path, y = number(q[1]), number(q[2])[0]
        assert (path[0], path[-1]) == (u, w) and len(path) <= 4 and all(frozenset(e) in inner for e in zip(path, path[1:]))
        assert q[3] == "vertex 9" and 9 not in path and set(path[1:-1]) & set(c.adj[y])
        assert surely_distinct_simple(c, y, u) and surely_distinct_simple(c, y, w)
        reach, stack = {9}, [9]
        while stack:
            for z in c.adj[stack.pop()]:
                if z not in path and z not in reach:
                    reach.add(z)
                    stack.append(z)
        assert y not in reach

    known = {}
    for q in rows:
        if re.fullmatch(r"E\d+", q[0]):
            f = " " + q[1] + q[2]
            assert len(f) == c.n + 1 and standard(q[1]) == q[1] and all(q[1][i] != q[1][i - 1] for i in range(r))
            assert all(f[u] != f[v] for u, v in map(tuple, inner))
            assert (len({f[v] for v in block}) == 1) == (q[3] == "yes")
            known[q[0]] = q[1]
    constant = {standard(w) for w in product("abcd", repeat=r)
                if len({w[v - 1] for v in block}) == 1 and all(w[i] != w[i - 1] for i in range(r))}
    assert len(known) == len(constant) == 14 and constant == set(known.values()) - {"abcbabab"} | {"abababab"}

    swap = dict(zip("abcd", "cdab"))
    family, patterns, used = [], pairings(8), []
    for q in rows:
        if not re.fullmatch(r"e\d", q[0]):
            continue
        partner, D, at = number(q[0])[0] - 1, {x - 1 for x in number(q[1])}, set(number(q[2]))
        assert at == {i + 1 for i, u in enumerate(positions(D, r)) if u}
        case = [m for m in patterns if tuple(sorted((1, partner))) in m]
        assert case and all(fits(D, m) for m in case), "the case distinction in the draft"
        used += case
        after = "".join(swap[x] if i + 1 in at else x for i, x in enumerate("abababab"))
        assert after == q[3] and standard(after) == q[4] == known[q[5]]
        family.append(D)
    assert len(family) == 4 and sorted(used) == sorted(patterns) and len(patterns) == 14
    print(f"5. worked example: {len(inner)} edges, {len(pairs)} pairs, {len(known)} extensions correct; the {len(family)} swaps "
          f"are correct and deal with all {len(patterns)} patterns, by the cases named in the draft")


# 6 ------------------------------------------------------------------------

def largest_consistent(c) -> tuple[set, set, set]:
    """(all ring colourings, those that extend, C'), as words in standard form."""
    r = c.r
    words = {standard(w) for w in product("abcd", repeat=r) if w[0] == "a" and all(w[i] != w[i - 1] for i in range(r))}

    def extends(w) -> bool:
        def grow(f):
            v = len(f)
            return v > c.n or any(grow(f + x) for x in "abcd" if all(f[u] != x for u in c.adj[v] if u < v))
        return grow(" " + w)
    ext = {w for w in words if extends(w)}
    left = words - ext

    def options(w):
        """For each split, for each pattern, the results of its allowed swaps."""
        for split in SPLITS:
            pairs = split.split("|")
            other = {p[i]: p[1 - i] for p in pairs for i in (0, 1)}
            change = [i for i in range(r) if (w[i] in pairs[0]) != (w[(i + 1) % r] in pairs[0])]
            rows = []
            for m in pairings(len(change)):
                region = [tuple(change[a] < i <= change[b] for a, b in m) for i in range(r)]
                names = sorted(set(region))
                rows.append({standard("".join(other[x] if z >> names.index(region[i]) & 1 else x for i, x in enumerate(w)))
                             for z in range(1 << len(names))})
            yield rows
    table = {w: list(options(w)) for w in left}
    while True:
        out = {w for w in left if any(all(results - left for results in rows) for rows in table[w])}
        if not out:
            return words, ext, left
        left = left - out


def consistent_sets(cfgs) -> None:
    said = []
    for index in (3, 4, 8):
        words, ext, left = largest_consistent(cfgs[index - 1])
        said.append(f"configuration {index}: {len(words)} colourings, {len(ext)} extend, C' has {len(left)}")
        if index == 4:
            assert "abababac" in left and standard("abababad") == "abababac"
            safe = [t for t in proper_noncrossing(8) if any(len(b) > 1 for b in t) and partition_is_safe(cfgs[3], t)]
            hit = sum(any(all(len({w[v] for v in b}) == 1 for b in t) for w in left) for t in safe)
            assert hit == len(safe)
            said.append(f"abababac is in C' of 4, and all {hit} merges that pass Lemma C have a constant colouring there")
        else:
            assert not left
    print("6. " + "; ".join(said))


# 7 ------------------------------------------------------------------------

def least_cover(masks: list[int], count: int) -> int:
    """The least number of masks whose union is 0, ..., count-1; complete search."""
    masks = sorted(set(masks), key=int.bit_count, reverse=True)
    masks = [w for i, w in enumerate(masks) if not any(w & ~x == 0 for x in masks[:i])]
    containing = [[w for w in masks if w >> t & 1] for t in range(count)]
    largest = masks[0].bit_count()

    def possible(left: int, size: int) -> bool:
        if not left:
            return True
        if left.bit_count() > size * largest:
            return False
        t = min((t for t in range(count) if left >> t & 1), key=lambda t: len(containing[t]))
        return any(possible(left & ~w, size - 1) for w in containing[t])
    return next(size for size in range(1, count + 1) if possible((1 << count) - 1, size))


def every_pairing(points):
    if not points:
        yield ()
    for j in range(1, len(points)):
        for rest in every_pairing(points[1:j] + points[j + 1:]):
            yield ((points[0], points[j]),) + rest


def least_families(k: int) -> set[frozenset]:
    """All sufficient families of k pairs. The k patterns m_c of Lemma 11 have no pair in common, so such a family has
    exactly one pair of each m_c; these choices are tried one after another."""
    n = 2 * k
    patterns = pairings(n)
    everything = (1 << len(patterns)) - 1
    mask = {D: 0 for D in combinations(range(n), 2)}
    for t, m in enumerate(patterns):
        for D in m:
            mask[D] |= 1 << t
    classes = [sorted({tuple(sorted((x, (c - x) % n))) for x in range(n)}) for c in range(1, n, 2)]
    rest = [0] * (k + 1)                                   # rest[i]: patterns that some pair of the classes i, i+1, ... fits
    for i in range(k - 1, -1, -1):
        rest[i] = rest[i + 1]
        for D in classes[i]:
            rest[i] |= mask[D]
    largest = max(mask.values(), key=int.bit_count).bit_count()
    out = set()

    def grow(chosen, left):
        i = len(chosen)
        if i == k:
            if not left:
                out.add(frozenset(chosen))
            return
        if left & ~rest[i] or left.bit_count() > (k - i) * largest:
            return
        for D in classes[i]:
            grow(chosen + [D], left & ~mask[D])
    grow([], everything)
    return out


def count_least_families() -> None:
    """Keller and Perles: k * 2^(k-1) least families of pairs. For k <= 5 also by trying every set of k pairs."""
    counts = []
    for k in range(2, 9):
        found = least_families(k)
        assert all(set(F) in map(set, found) for F in windows(k) + fans(k)) and len(found) == k * 2 ** (k - 1), (k, len(found))
        if k <= 5:
            sets = [frozenset(m) for m in pairings(2 * k)]
            assert found == {frozenset(F) for F in combinations(combinations(range(2 * k), 2), k)
                             if all(not m.isdisjoint(F) for m in sets)}
        counts.append(len(found))
    print("   sufficient families of k pairs, k = 2, ..., 8:", counts, "= k * 2^(k-1) each time")


def all_least_families(k: int) -> set[frozenset]:
    """All sufficient families of k admissible sets, of any even size. Complete: some member fits the pattern chosen in each step."""
    n = 2 * k
    patterns = pairings(n)
    mask = {D: sum(fits(D, m) << t for t, m in enumerate(patterns)) for size in range(2, n, 2) for D in combinations(range(n), size)}
    mask = {D: w for D, w in mask.items() if w}
    fitting = [[D for D in mask if mask[D] >> t & 1] for t in range(len(patterns))]
    largest = max(w.bit_count() for w in mask.values())
    out = set()

    def grow(chosen, left):
        if not left:
            assert len(chosen) == k                            # no family has fewer members
            out.add(frozenset(chosen))
        elif left.bit_count() <= (k - len(chosen)) * largest:
            t = min((t for t in range(len(patterns)) if left >> t & 1), key=lambda t: len(fitting[t]))
            for D in fitting[t]:
                grow(chosen + [D], left & ~mask[D])
    grow([], (1 << len(patterns)) - 1)
    return out


def count_all_least_families() -> None:
    """The sentence of the draft on the least families that contain a larger set."""
    larger = []
    for k in range(2, 6):
        found = all_least_families(k)
        assert {F for F in found if all(len(D) == 2 for D in F)} == least_families(k)
        larger.append(sum(any(len(D) > 2 for D in F) for F in found))
    assert larger[0] == 0
    right = ("With larger sets D there are further families of k members for k = 3, 4 and 5, namely "
             f"{larger[1]}, {larger[2]} and {larger[3]}, and none for k = 2")
    assert right in " ".join(DRAFT.read_text(encoding="utf-8").split()), "the draft should say: " + right
    print("   sufficient families of k members with at least one larger set, k = 2, ..., 5:", larger)


def short_steps() -> None:
    lines = []
    for k in range(1, 8):
        n = 2 * k
        patterns = pairings(n)
        plain = {m for m in every_pairing(tuple(range(n)))
                 if not any(a < c < b < d or c < a < d < b for (a, b), (c, d) in combinations(m, 2))}
        assert {tuple(sorted(m)) for m in patterns} == plain and len(patterns) == len(plain) == comb(n, k) // (k + 1)
        blocks = [[tuple(e < i <= f for e, f in m) for i in range(n)] for m in patterns]
        mask = {}
        for size in range(0, n + 1, 2):                        # Lemma 8, also for no edge and for all edges
            for D in combinations(range(n), size):
                U, w = positions(D, n), 0
                assert D == tuple(i for i in range(n) if U[i] != U[(i + 1) % n])
                for t, (m, b) in enumerate(zip(patterns, blocks)):
                    allowed = not {x for x, u in zip(b, U) if u} & {x for x, u in zip(b, U) if not u}
                    assert allowed == fits(D, m)
                    if size == 2:
                        assert allowed == (D in m)
                    w |= allowed << t
                if 0 < size < n:
                    mask[D] = w
        if k == 1:
            assert not mask                                    # nothing admissible, so no sufficient family
            continue
        for F in windows(k) + fans(k):                         # Lemma 10
            assert len(set(F)) == k and all(any(D in m for D in F) for m in patterns)
        parallel = [{tuple(sorted((x, (c - x) % n))) for x in range(n)} for c in range(1, n, 2)]        # Lemma 11
        known = {frozenset(m) for m in patterns}
        assert len(parallel) == k and all(frozenset(q) in known for q in parallel)
        assert all(not p & q for p, q in combinations(parallel, 2))
        assert least_cover([w for D, w in mask.items() if len(D) == 2], len(patterns)) == k
        among = [[i for i, q in enumerate(parallel) if fits(D, q)] for D in mask]
        if k in (2, 3, 5, 7):                                  # the remark on prime k: then k members are needed
            assert max(map(len, among)) == 1
            least = k
        if k < 7:
            least = least_cover(list(mask.values()), len(patterns))
        lines.append(f"k = {k}: {len(patterns)} patterns, least family {least}")
        assert least == k
    renamed = 0
    for r in range(3, 9):                                      # which swaps only rename the colours
        for w in {standard(q) for q in product("abcd", repeat=r) if all(q[i] != q[i - 1] for i in range(r))}:
            for split in SPLITS:
                other = {a: b for p in split.split("|") for a, b in (p, p[::-1])}
                change = [i for i in range(r) if (w[i] in split[:2]) != (w[(i + 1) % r] in split[:2])]
                for size in range(0, len(change) + 1, 2):
                    for D in combinations(change, size):
                        U = positions(D, r)
                        one, two = (standard(other[x] if u == side else x for x, u in zip(w, U)) for side in (True, False))
                        assert one == two and (one == w) == (size in (0, len(change))), (w, split, D, one, two)
                        renamed += one == w
    assert renamed
    print("7. short steps: Lemma 8 holds for all even sets of change edges, k = 1, ..., 7; all windows and fans are sufficient; "
          "no family of pairs has fewer than k members, and none with larger admissible sets either: " + "; ".join(lines)
          + ". For ring sizes 3 to 8 a swap only renames the colours exactly if it has no end edge or all change edges")
    count_least_families()
    count_all_least_families()


# 8 ------------------------------------------------------------------------

def numbers() -> None:
    """The paragraph of numbers in the draft; contract_search tests the passage after it."""
    with TABLE.open(encoding="utf-8", newline="") as file:
        table = [q for q in csv.DictReader(file) if q["checker"] == "accepted"]
    assert len({q["index"] for q in table}) == len(table)
    rings = [int(q["ring"]) for q in table]
    size = [int(q["total_with_justification"]) for q in table]
    stored = [int(q["total_with_justification"]) for q in table if q["stored"] == "repository"]
    here, apart = len(stored), len(table) - len(stored)
    assert [x for x in size if x <= 500] == [x for x in stored if x <= 500]
    right = (f"{len(table)} configurations of ring sizes {min(rings)} to {max(rings)} have a derivation that the checker accepts; "
             f"{here} of these derivations are stored in the repository. "
             + (f"The other {apart} are in separate files outside it, and their rows can be checked again only with those files. "
                if apart else "")
             + f"With the lines that justify the reducer {sum(x <= 100 for x in size)} proofs have at most 100 lines and "
             f"{sum(x <= 500 for x in size)} at most 500, and all of these are stored in the repository. The shortest proof has "
             f"{min(size)} lines, the longest one in the repository {max(stored)}, and the longest of all {max(size)}.")
    text = " ".join(DRAFT.read_text(encoding="utf-8").split())
    assert right in text, "the numbers in the draft are out of date; the table gives: " + right
    print("8. numbers in the draft agree with results/merge_chains.csv: " + right)


# 9 ------------------------------------------------------------------------

def contract_search(cfgs) -> None:
    """The passage of the draft on the search with more contracts: certificates before and after it."""
    with SEARCH.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    with TABLE.open(encoding="utf-8", newline="") as file:
        now = {q["index"]: q for q in csv.DictReader(file) if q["checker"] == "accepted"}
    assert len(rows) == len(now) == len({q["index"] for q in rows})
    size = lambda q, when: int(q["total_with_justification_" + when])
    kind = lambda q, when: q["reducer_" + when].split()[0]
    for q in rows:
        here = now[q["index"]]
        assert here["ring"] == q["ring"] and int(here["total_with_justification"]) <= size(q, "after")
        if here["fingerprint"] == q["fingerprint_after"]:
            assert all(here[x] == q[x + "_after"] for x in ("reducer", "total", "total_with_justification"))
        assert not q["reducer_before"] or size(q, "after") <= size(q, "before")
        assert (q["fingerprint_before"] == q["fingerprint_after"]) == (q["reducer_before"] != "" and size(q, "before") == size(q, "after"))
    first = [q["index"] for q in rows if not q["reducer_before"]]
    old = [q for q in rows if q["reducer_before"]]
    small, large = ([q for q in old if (int(q["ring"]) < 14) == side] for side in (True, False))
    said = []
    number = lambda x: str(int(x)) if x == int(x) else f"{x:.1f}"      # a median can end in .5
    for group in (small, large):
        for one in ("merge", "contract"):
            part = [q for q in group if kind(q, "before") == one]
            shorter = [q for q in part if size(q, "after") < size(q, "before")]
            another = [q for q in shorter if kind(q, "after") == one and q["reducer_after"] != q["reducer_before"]]
            other_kind = [q for q in shorter if kind(q, "after") != one]
            said.append(f"| {'6 to 13' if group is small else '14'} | {one} | {len(part)} | {len(shorter)} | {len(another)} | {len(other_kind)} | "
                        + " | ".join(f"{number(f(size(q, 'before') for q in part))} | {number(f(size(q, 'after') for q in part))}" for f in (sum, median)) + " |")
    counts = []
    for limit in (128, 200, 300, 500):
        for column in ("total_", "total_with_justification_"):
            before, after = ({q["index"] for q in small if int(q[column + when]) <= limit} for when in ("before", "after"))
            assert before == after, (limit, column)
            counts.append(len(after))
    said.append("At ring sizes 6 to 13 this search brought no further configuration down to 128, 200, 300 or 500 lines or fewer: "
                f"{counts[1]}, {counts[3]}, {counts[5]} and {counts[7]} configurations have at most so many lines before and after, and without the lines "
                f"that justify the reducer {counts[0]}, {counts[2]}, {counts[4]} and {counts[6]}.")
    contracts = [q for q in old if kind(q, "before") == "contract"]
    own = lambda q: "contract " + " ".join("-".join(map(str, e)) for e in sorted(sorted(e) for e in cfgs[int(q["index"]) - 1].contract or ()))
    said.append(f"of the {len(contracts)} contracts it ended with, {sum(own(q) == q['reducer_before'] for q in contracts)} are RSST's.")
    ring = [q for q in rows if q["ring"] == "14"]
    values = sorted(size(q, "after") for q in ring)
    said.append(f"All {len(ring)} configurations of ring size 14 have a certificate now; configurations {' and '.join(first)} had none before. The "
                f"shortest has {values[0]} lines, the median is {number(median(values))} and the longest has {values[-1]}.")
    none = [sum(q["contracts_tried"] == "0" for q in rows if q["ring"] == str(r)) for r in (11, 12, 13, 14)]
    of = [sum(q["ring"] == str(r) for q in rows) for r in (11, 12, 13, 14)]
    said.append("By the logs of the search no contract from the list was tried for "
                + ", ".join(f"{a} of {b}" for a, b in zip(none[:3], of)) + f" and {none[3]} of {of[3]} configurations of ring sizes 11, 12, 13 and 14.")
    text = " ".join(DRAFT.read_text(encoding="utf-8").split())
    missing = [x for x in said if x not in text]
    assert not missing, "the passage on the contract search differs from its table, which gives:\n" + "\n".join(missing)
    print(f"9. the passage on the contract search agrees with {SEARCH.name} ({len(rows)} configurations): " + " ".join(said[4:]))


def before(paths) -> None:
    """Certificates from before the search with more contracts against the columns "_before"."""
    from .check_merge_chains import check_files
    files = []
    for path in map(Path, paths):
        files += sorted(path.glob("ring-*.txt")) if path.is_dir() else [path]
    with SEARCH.open(encoding="utf-8", newline="") as file:
        said = {int(q["index"]): q for q in csv.DictReader(file)}
    found, bad = check_files(files, parse(), quiet=True)
    wrong = [q["index"] for q in found if str(q["ring"]) != said[q["index"]]["ring"]
             or any(str(q[x]) != said[q["index"]][x + "_before"] for x in ("reducer", "total", "total_with_justification", "fingerprint"))]
    here = {q["index"] for q in found}
    print(f"{len(found)} certificates accepted, {bad} rejected; {len(found) - len(wrong)} agree with the columns _before of {SEARCH.name}"
          + (f"; WRONG {wrong}" if wrong else ""))
    for ring in sorted({q["ring"] for q in found}):
        rows = [q for q in said.values() if int(q["ring"]) == ring and q["reducer_before"]]
        print(f"ring size {ring}: {sum(int(q['index']) in here for q in rows)} of {len(rows)} rows with a certificate before the search were compared")
    if bad or wrong or not found:
        raise SystemExit(1)


def main() -> None:
    if not __debug__:
        raise SystemExit("the tests are assert statements: run without python -O")
    cfgs = parse()
    data_facts(cfgs)
    lemma_4()
    theorem_1()
    lemma_6()
    example(cfgs)
    consistent_sets(cfgs)
    short_steps()
    numbers()
    contract_search(cfgs)
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:2] == ["before"]:
        before(sys.argv[2:])
    else:
        main()
