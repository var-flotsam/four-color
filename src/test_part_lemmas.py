"""Tests for lemmas about parts of a configuration (src/check_part_lemmas.py, notes/draft-L008-parts.md).

Usage:  python -m src.test_part_lemmas        prints what was tested, and "ok" at the end (some minutes)

  1. parts: for all connected sets of vertices in the 633 configurations the walks around the set are compared with the
     components of the rest; the example that shows why there must be one walk
  2. Theorem 1 of the draft on random triangulations, with parts that need not come from a configuration
  3. the general statements (Theorems 4 to 7) for degrees 5 to 11, with every pattern; for small rings also that nothing else can be shown
  4. the library: every lemma compared with the largest consistent set, and which lemmas follow from a general statement
  5. traps: the shapes that differ only in the direction of single lists, and the class that a weaker rule would accept
  6. damaged proofs, libraries and folders of every kind, each refused for the right reason, and random damage, which must never
     end in another error than a refusal
  7. the tables, the worked example and the numbers in the draft

The largest consistent set of a piece ("closure") is computed here from the definition, without classes, lemmas and lists of swaps. What a
correct derivation settles lies outside this set. A random test is evidence, not proof.
"""
from __future__ import annotations

import contextlib
import copy
import csv
import io
import random
import re
import statistics
import tempfile
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path

from . import check_part_lemmas as checker
from .check_merge_chains import Rejected
from .check_part_lemmas import (FOLDER, RENAMINGS, ROOT, SPLITS, TABLE, Library, Piece, Proof, after, blocks_of_patterns, change_edges,
                                check_class, derive, piece_of, read_lines, reading, split_blocks, standard, swapped)
from .import_part_lemmas import class_line, lists_of
from .rsst_format import parse
from .write_part_lemmas import library_text, proof_text

DRAFT = ROOT / "notes" / "draft-L008-parts.md"


# --------------------------------------------------------------------------
# tools
# --------------------------------------------------------------------------

def shape_of(key: str) -> Piece:
    rows = lists_of(key)
    r = max(y for row in rows for y in row if isinstance(y, int))
    return Piece(r, {r + 1 + x: tuple(y if isinstance(y, int) else r + ord(y) - 64 for y in row) for x, row in enumerate(rows)})


def ring_words(r: int) -> list[str]:
    words = ["a"]
    for _ in range(r - 1):
        words = [w + x for w in words for x in "abcd"[:len(set(w)) + 1] if x != w[-1]]
    return [w for w in words if w[-1] != "a"]


def colourings(near, coloured: dict, vertices):
    """All ways to colour `vertices` so that they differ from all neighbours that have a colour."""
    vertices = list(vertices)
    if not vertices:
        yield dict(coloured)
        return
    v = vertices[0]
    for x in "abcd":
        if all(coloured.get(y) != x for y in near[v]):
            yield from colourings(near, coloured | {v: x}, vertices[1:])


def extends(piece: Piece, word) -> bool:
    return next(colourings(piece.near, dict(enumerate(word, 1)), piece.vertices), None) is not None


def results(word: str, split: str) -> list[set[str]]:
    """For every pattern the words that its allowed swaps give."""
    out = []
    for blocks in blocks_of_patterns(len(word), change_edges(word, split)):
        out.append({standard(swapped(word, split, frozenset().union(*some)))
                    for n in range(len(blocks) + 1) for some in combinations(blocks, n)})
    return out


def closure(piece: Piece) -> set[str]:
    """The words that extend or can be removed by Kempe steps on this ring; the others are the largest consistent set."""
    out = {w for w in ring_words(piece.r) if extends(piece, w)}
    left = {w: [results(w, s) for s in SPLITS] for w in ring_words(piece.r) if w not in out}
    while True:
        new = {w for w, splits in left.items() if any(all(found & out for found in patterns) for patterns in splits)}
        if not new:
            return out
        out |= new
        left = {w: splits for w, splits in left.items() if w not in new}


def walks(near, part) -> list[list[tuple[int, int]]]:
    """The walks around a set of vertices, as lists of leaving edges (inner end, outer end)."""
    left, out = {(x, y) for x in part for y in near[x] if y not in part}, []
    while left:
        edge, walk = min(left), []
        while edge in left:
            left.remove(edge)
            walk.append(edge)
            x, y = edge
            z = after(near[x], y)
            edge = (z, after(near[z], x)) if z in part else (x, z)
        assert edge == walk[0]
        out.append(walk)
    return out


def positions(walk) -> list[int]:
    """The ring: outer ends, equal ones in succession counted once."""
    ends = [y for _, y in walk]
    return [y for i, y in enumerate(ends) if y != ends[i - 1]]


def part_as_shape(near, part) -> tuple[Piece, list[int]]:
    """The shape of a part and the names of its ring positions."""
    walk, = walks(near, part)
    while walk[0][1] == walk[-1][1]:
        walk = walk[1:] + walk[:1]
    number, at = 0, {}
    for i, (x, y) in enumerate(walk):
        number += i == 0 or y != walk[i - 1][1]
        at[x, y] = number
    name = {x: number + 1 + i for i, x in enumerate(sorted(part))}
    ring = [y for i, (_, y) in enumerate(walk) if i == 0 or y != walk[i - 1][1]]
    return Piece(number, {name[x]: tuple(name[y] if y in name else at[x, y] for y in near[x]) for x in part}), ring


def components(near, vertices) -> int:
    left, count = set(vertices), 0
    while left:
        count, queue = count + 1, [left.pop()]
        while queue:
            for y in near[queue.pop()]:
                if y in left:
                    left.remove(y)
                    queue.append(y)
    return count


# --------------------------------------------------------------------------
# 1 and 2: parts
# --------------------------------------------------------------------------

def test_parts(configs) -> None:
    sets = one = 0
    several, twice = set(), 0
    for c in configs:
        near = {x: tuple(c.adj[x]) for x in range(1, c.n + 1)}
        inner = range(c.r + 1, c.n + 1)
        found, new = set(), {frozenset([x]) for x in inner}
        while new:
            found |= new
            new = {s | {y} for s in new for x in s for y in near[x] if y > c.r and y not in s} - found
        for part in found:
            around = walks(near, part)
            assert len(around) == components(near, set(near) - part)
            for walk in around:
                ring = positions(walk)
                assert all(b in near[a] for a, b in zip(ring, ring[1:] + ring[:1])) or len(ring) < 2
            if len(around) == 1:
                one += 1
                twice += len(set(ring)) < len(ring)
            else:
                several.add(c.index)
        sets += len(found)
        if c.index % 40 == 1:                              # the lists of a part are a shape again, read in either direction
            part = sorted(found, key=lambda s: (len(s), sorted(s)))[len(found) // 3]
            if len(walks(near, part)) == 1:
                shape, ring = part_as_shape(near, part)
                host = piece_of(c)
                assert reading(shape, ring, host, sorted(part))
    assert (sets, one, len(several), twice) == (136448, 134663, 140, 11539), (sets, one, len(several), twice)
    print(f"parts: {sets} connected sets, {one} of them parts, {twice} with a vertex at two positions; {sets - one} sets with several "
          f"walks in {len(several)} configurations; the walks always correspond to the components of the rest")
    # the example with two walks
    near = {0: (1, 2, 3, 5), 1: (0, 5, 4, 2), 2: (0, 1, 4, 8, 6, 3), 3: (0, 2, 6, 5), 4: (1, 5, 7, 8, 2), 5: (0, 3, 6, 7, 4, 1),
            6: (2, 8, 7, 5, 3), 7: (4, 5, 6, 8), 8: (2, 4, 7, 6)}
    assert all(after(near[z], x) == y and after(near[y], z) == x for x in near for y in near[x] for z in [after(near[x], y)])
    text = DRAFT.read_text(encoding="utf-8")
    assert all(f"| {x} | {', '.join(map(str, near[x]))} |" in text for x in near)
    assert all(x in near[y] for x in near for y in near[x]) and sum(map(len, near.values())) == 2 * (3 * 9 - 6)
    rings = sorted(map(positions, walks(near, {1, 2, 3, 5})), key=len)
    assert rings[0] == [] and rings[1] in [[4, 8, 6, 7][i:] + [4, 8, 6, 7][:i] for i in range(4)], rings
    # a ring with two positions
    assert len(positions(*walks({0: (1, 2, 3), 1: (0, 3, 2), 2: (0, 1, 3), 3: (0, 2, 1)}, {0, 1}))) == 2
    outside = {4: "a", 8: "b", 6: "c", 7: "d"}
    assert all(outside.get(y) != x for v, x in outside.items() for y in near[v])
    ways = [g for g in colourings({v: [y for y in near[v] if y != 0] for v in near}, outside, (1, 2, 3, 5))]
    assert len(ways) == 1 and {ways[0][v] for v in near[0]} == set("abcd")
    assert components(near, {0, 4, 6, 7, 8}) == 2


def random_triangulation(n: int, rng) -> dict[int, tuple[int, ...]]:
    """Vertices put into triangles one after another, then random exchanges of a diagonal."""
    near = {0: [1, 2, 3], 1: [0, 3, 2], 2: [0, 1, 3], 3: [0, 2, 1]}
    for v in range(4, n):
        x = rng.choice(sorted(near))
        y = rng.choice(near[x])
        z = after(near[x], y)
        for a, b in ((x, y), (z, x), (y, z)):              # at a the new vertex comes after b
            near[a].insert(near[a].index(b) + 1, v)
        near[v] = [x, y, z]
    for _ in range(12 * n):
        x = rng.choice(sorted(near))
        y = rng.choice(near[x])
        u, w = after(near[x], y), after(near[y], x)        # the triangles x, y, u and x, y, w
        if len(near[x]) > 3 and len(near[y]) > 3 and u not in near[w]:
            near[x].remove(y)
            near[y].remove(x)
            near[u].insert(near[u].index(x) + 1, w)
            near[w].insert(near[w].index(y) + 1, u)
    for x in near:
        for y in near[x]:
            z = after(near[x], y)
            assert after(near[z], x) == y and after(near[y], z) == x
    return {x: tuple(row) for x, row in near.items()}


def test_consistency() -> None:
    rng, cases, repeated, words, controls = random.Random(8), 0, 0, 0, 0
    while cases < 250:
        near = random_triangulation(rng.randint(8, 12), rng)
        part = {rng.choice(sorted(near))}
        for _ in range(rng.randint(0, 3)):
            part.add(rng.choice(sorted({y for x in part for y in near[x]} - part)))
        around = walks(near, part)
        assert len(around) == components(near, set(near) - part)
        if len(around) > 1 or len(near) - len(part) < 4:
            continue
        ring = positions(around[0])
        if len(ring) > 9:
            continue
        rest = sorted(set(near) - part)
        shown = {standard(f[y] for y in ring) for f in colourings({v: [y for y in near[v] if y not in part] for v in rest}, {}, rest)}
        whole = {standard(f[y] for y in ring) for f in colourings(near, {}, sorted(near))}
        shape, _ = part_as_shape(near, part)
        assert is_consistent(shown)
        first = shape_ring(near, part)
        assert {w for w in shown if extends(shape, reread(w, ring, first))} == whole
        for w in sorted(shown)[:3]:
            controls += not is_consistent(shown - {w})
        cases, repeated, words = cases + 1, repeated + (len(set(ring)) < len(ring)), words + len(shown)
    assert repeated > 20 and controls > 200
    print(f"Theorem 1 on random triangulations: {cases} parts, {repeated} with a vertex at two positions, {words} colourings: S is always consistent, "
          f"and a colouring in S extends exactly if the whole graph shows it; {controls} sets with one colouring taken out are not consistent")


def shape_ring(near, part) -> list[int]:
    return part_as_shape(near, part)[1]


def reread(word: str, ring, first) -> str:
    """A word on `ring`, read in the order `first` of the same walk (a rotation)."""
    n = len(ring)
    shift = next(s for s in range(n) if ring[s:] + ring[:s] == first)
    return word[shift:] + word[:shift]


def is_consistent(words) -> bool:
    return all(any(found <= words for found in results(w, s)) for w in words for s in SPLITS)


# --------------------------------------------------------------------------
# 3: the general statements
# --------------------------------------------------------------------------
# Each function returns the shape and the words that the theorem excludes, with the split used in its proof.

def two(d: int, e: int) -> str:
    return "." * (d - 1) + "B/A" + "." * (e - 1) + "/"


def fill(places, colour: dict, pair: str) -> bool:
    """Colour the places alternately with the two colours, starting from the first, which has a colour; False if this does not fit."""
    for one, following in zip(places, places[1:]):
        if colour[one] not in pair:
            return False
        x = pair[1 - pair.index(colour[one])]
        if colour.setdefault(following, x) != x:
            return False
    return True


def outside(piece: Piece, x: int, start: int) -> list[int]:
    """The neighbours of x in cyclic order after `start`."""
    row = piece.near[x]
    i = row.index(start)
    return list(row[i + 1:] + row[:i])


def word_of(piece: Piece, colour: dict) -> str:
    return "".join(colour[i] for i in range(1, piece.r + 1))


def theorem_4(d: int, e: int) -> tuple[Piece, dict[str, str]]:
    """A, B adjacent, deg A = d, deg B = e in {5, 6}: the neighbours of A have colours a, b and those of B are as in the theorem."""
    piece = shape_of(two(d, e))
    A, B = piece.vertices
    of_a, of_b, words = outside(piece, A, B), outside(piece, B, A), {}
    for seen in product("abcd", repeat=e - 1):
        if any(x == y for x, y in zip(seen, seen[1:])) or set(seen) != set("abcd") or not {seen[0], seen[-1]} <= set("ab"):
            continue
        if e == 6 and seen[0] != seen[-1]:
            continue
        colour = dict(zip(of_b, seen))
        start = of_a if of_a[0] in colour else of_a[::-1]
        if fill(start, colour, "ab"):
            pair = {seen[0], seen[2]}                       # the first and the third neighbour of B are one pair of the split
            words[word_of(piece, colour)] = "a" + min((pair if "a" in pair else set("abcd") - pair) - {"a"})
    return piece, words


def theorem_5(d: int) -> tuple[Piece, dict[str, str]]:
    """The triangle with deg A = 6, deg B = d, deg C = 5."""
    piece = shape_of("....BC/A" + "." * (d - 2) + "C/AB.../")
    A, B, C = piece.vertices
    s, r2, r1, t = [y for y in outside(piece, A, C) if y <= piece.r]
    p, q, last = [y for y in outside(piece, C, B) if y <= piece.r]
    assert last == s
    words = {}
    for (x, y), split in ((("b", "a"), "ac"), (("a", "b"), "ab")):
        colour = {t: "c", r1: x, r2: y, s: "d", q: "b", p: "c"}
        row = [z for z in outside(piece, B, A) if z <= piece.r]
        assert {row[0], row[-1]} == {t, p}
        if fill(row, colour, "ac"):
            words[word_of(piece, colour)] = split
    return piece, words


def theorem_6(d: int) -> tuple[Piece, dict[str, str]]:
    """The path P, M, Q with deg P = d, deg M = deg Q = 5."""
    piece = shape_of("." * (d - 1) + "B/A..C./B..../")
    P, M, Q = piece.vertices
    s1, s2, _, s3 = outside(piece, M, P)
    assert outside(piece, Q, M)[0] == s2 and outside(piece, Q, M)[-1] == s3
    _, q1, q2, _ = outside(piece, Q, M)
    colour = {s1: "a", s2: "c", q1: "a", q2: "d", s3: "b"}
    row = outside(piece, P, M)
    return piece, {word_of(piece, colour): "ab"} if fill(row if row[0] in colour else row[::-1], colour, "ab") else {}


def theorem_7(key: str) -> tuple[Piece, dict[str, str]]:
    """The vertex A of degree 6 with the one neighbour B in W = the other vertices."""
    piece = shape_of(key)
    A, B, *_ = piece.vertices
    five, words = outside(piece, A, B), {}
    walk, = walks(piece.near, set(piece.vertices))
    ring = positions(walk)
    for seen in ("dabcd", "dcbad"):
        colour = dict(zip(five, seen))
        rest = ring[ring.index(five[-1]):] + ring[:ring.index(five[-1])] if after(ring, five[0]) == five[1] else \
            (ring[::-1])[ring[::-1].index(five[-1]):] + (ring[::-1])[:ring[::-1].index(five[-1])]
        rest = rest[:len(ring) - 3]                         # from the last of the five around W back to the first
        assert rest[-1] == five[0]
        if fill(rest, colour, "bd"):
            words[word_of(piece, colour)] = "ac"
    return piece, words


def by_theorem_4(piece: Piece, word: str) -> bool:
    """Does Theorem 4 exclude the word, after the other vertices of the piece have been coloured?"""
    for part in combinations(piece.vertices, 2):
        if part[1] not in piece.near[part[0]]:
            continue
        rest = [v for v in piece.vertices if v not in part]
        for colour in colourings({v: [y for y in piece.near[v] if y not in part] for v in rest}, dict(enumerate(word, 1)), rest):
            for A, B in (part, part[::-1]):
                of_a = {colour[y] for y in piece.near[A] if y != B}
                of_b = [colour[y] for y in outside(piece, B, A)]
                if len(of_a) == 2 and set(of_b) == set("abcd") and (len(of_b) == 4 or len(of_b) == 5 and of_b[0] == of_b[-1]):
                    return True
    return False


def excluded(piece: Piece, word: str, split: str, known) -> bool:
    """Has every pattern an allowed swap to a word that extends or is known?"""
    return all(any(extends(piece, w) or known(w) for w in sorted(found)) for found in results(word, split))


def test_general(library: Library) -> None:
    count, expected = 0, {}
    for d in range(5, 12):
        for e in (5, 6):
            piece, words = theorem_4(d, e)
            expected[d, e] = {standard(w) for w in words}
            assert len(expected[d, e]) == ((1 if d % 2 else 0) if e == 5 else (0 if d % 2 else 3)), (d, e, words)
            both = {frozenset(standard(w[i - 1] for i in t) for t in piece.symmetries[:2]) for w in expected[d, e]}
            assert d == e or len(piece.symmetries) == 2 and len(both) == (len(expected[d, e]) + 1) // 2, (d, e, both)     # 1 of 1, and 2 of 3 if
            # the direction is ignored (for d = e there are more symmetries)
            for w, split in words.items():
                assert not extends(piece, w) and excluded(piece, w, split, lambda _: False), (d, e, w)
                count += 1
        piece, words = theorem_5(d)
        assert len(words) == (2 if d % 2 else 0)
        first = next(iter(words), None)
        for w, split in words.items():
            known = lambda v, w=w: by_theorem_4(piece, v) or w != first and standard(v) == standard(first)
            assert excluded(piece, w, split, known), (d, w)
            count += 1
        piece, words = theorem_6(d)
        assert len(words) == d % 2
        for w, split in words.items():
            assert excluded(piece, w, split, lambda v: by_theorem_4(piece, v)), (d, w)
            count += 1
    seen = set()
    for m in range(5, 12):
        for q in [0] + list(range(5, 12)):
            if q and 6 + m + q - 8 > 14:
                continue
            for i in range(1, m - 2) if q else (0,):       # where W's second vertex stands among the neighbours of the first
                key = ".....B/A" + ("." * i + "C" + "." * (m - 2 - i) + "/B" + "." * (q - 1) if q else "." * (m - 1)) + "/"
                piece, words = theorem_7(key)
                assert len(words) == (2 if (m + q) % 2 == 0 else 0), (key, words)
                for w, split in words.items():
                    assert excluded(piece, w, split, lambda _: False), (key, w)
                    count += 1
                    seen |= {m, q} - {0}
    assert seen == set(range(5, 12)) and theorem_4(5, 5)[1] and theorem_6(5)[1]
    print(f"general statements: {count} words, each degree 5 to 11 of the free vertex, every pattern of the split named in the proof: no exception")
    small = [(5, 5), (6, 5), (7, 5), (8, 5), (6, 6), (7, 6), (7, 7)]
    for d, e in small:
        piece = shape_of(two(d, e))
        can = {w for w in closure(piece) if not extends(piece, w)}
        mine = {w for w in can if by_theorem_4(piece, w)}
        assert can == mine, (d, e, can - mine)
        if (d, e) == (5, 5):
            assert len([w for w in ring_words(6) if not extends(piece, w)]) == 18 and len(can) == 2
        said = expected.get((d, e), set())
        assert said <= can
    print(f"for adjacent vertices of degrees {small} Kempe steps on this ring exclude nothing but the words of Theorem 4")
    # lemmas of the library that follow from a general statement at once
    text = general_table(library)
    print(f"library: {text.count('Theorem')} of {len(library.lemmas)} lemmas follow from a general statement after colouring the other vertices")
    assert text in DRAFT.read_text(encoding="utf-8"), "the table of the lemmas in the draft should be:\n" + text


def general_table(library: Library) -> str:
    out = ["| Lemma | Word | Degrees | Follows from |", "|---|---|---|---|"]
    for name, (piece, word) in library.lemmas.items():
        out.append(f"| {name} | {word} | {', '.join(str(len(piece.near[x])) for x in piece.vertices)} | {general_source(piece, word)} |")
    return "\n".join(out)


@lru_cache(maxsize=None)
def theorems_for(degrees: tuple[int, ...]) -> list[tuple[int, Piece, frozenset[str]]]:
    """The shapes of the general statements with these degrees (sorted)."""
    found = []
    if len(degrees) == 2:
        found += [(4, *theorem_4(d, e)) for d, e in permutations(degrees) if e in (5, 6)]
        found += [(7, *theorem_7(".....B/A" + "." * (m - 1) + "/")) for d, m in permutations(degrees) if d == 6]
    if len(degrees) == 3:
        for a, b, c in set(permutations(degrees)):
            if (a, c) == (6, 5):
                found.append((5, *theorem_5(b)))
            if (b, c) == (5, 5):
                found.append((6, *theorem_6(a)))
            if a == 6:
                found += [(7, *theorem_7(".....B/A" + "." * i + "C" + "." * (b - 2 - i) + "/B" + "." * (c - 1) + "/")) for i in range(1, b - 2)]
    return [(n, piece, frozenset(standard(w) for w in words)) for n, piece, words in found if words]


def general_source(piece: Piece, word: str) -> str:
    """A general statement that excludes the word after the vertices outside a part have been coloured: 'Theorem 4 for A, B; C = a'."""
    letter = lambda v: chr(64 + v - piece.r)
    for size in (2, 3):
        for part in combinations(piece.vertices, size):
            if components(piece.near, set(piece.vertices)) != 1 or components({x: [y for y in piece.near[x] if y in part] for x in part}, part) != 1:
                continue
            around = walks(piece.near, set(part))
            if len(around) != 1:
                continue
            ring = positions(around[0])
            rest = [v for v in piece.vertices if v not in part]
            inner = {v: [y for y in piece.near[v] if y not in part] for v in rest}
            for number, shape, words in theorems_for(tuple(sorted(len(piece.near[v]) for v in part))):
                if shape.r != len(ring):
                    continue
                turned = [row[i:] + row[:i] for row in (ring, ring[::-1]) for i in range(len(ring))]
                for names in (t for t in turned if reading(shape, t, piece, part)):
                    for colour in colourings(inner, dict(enumerate(word, 1)), rest):
                        if standard(colour[y] for y in names) in words:
                            return f"Theorem {number} for {', '.join(map(letter, part))}" + "".join(
                                f"{';' if v == rest[0] else ','} {letter(v)} = {colour[v]}" for v in rest)
    return "–"


# --------------------------------------------------------------------------
# 4 and 5: the library, traps
# --------------------------------------------------------------------------

def test_library(library: Library) -> None:
    for name, d in library.shapes.items():
        can = closure(d.piece)
        for word, _, _ in d.steps:
            assert word in can and not extends(d.piece, word), (name, word)
        for _, sets in d.classes:                          # every member of a class E extends
            for w in product(*sets):
                assert any(x == y for x, y in zip(w, w[1:] + w[:1])) or extends(d.piece, w)
        # the symmetries, found a second time: rotations and reflections of the ring for which the shape reads onto itself
        ring = list(range(1, d.piece.r + 1))
        turned = [row[i:] + row[:i] for row in (ring, ring[::-1]) for i in range(d.piece.r)]
        assert {tuple(t) for t in turned if reading(d.piece, t, d.piece, d.piece.vertices)} == set(d.piece.symmetries)
    print(f"library: each of the {len(library.lemmas)} words lies outside the largest consistent set of its shape and does not extend")


def test_traps(library: Library) -> None:
    # every single list of one shape is a list of the other, some of them reversed
    one, other = shape_of("....B/A.C../B.D../....C/"), shape_of("....B/A.C../B..D./....C/")
    assert one.r == other.r == 8
    ring = list(range(1, 9))
    for row in (ring, ring[::-1]):
        for i in range(8):
            assert reading(one, row[i:] + row[:i], other, other.vertices) is None
    bad = sorted(w for w in closure(one) if not extends(one, w) and extends(other, w))
    assert "ababcdad" in bad and len(bad) == 9, bad
    # a class that passes if a fixed letter is not compared with its neighbours
    piece = shape_of("...B./A..C./B..D./C..../")
    lemma = {"S3.1": library.lemmas["S3.1"]}
    shape, ring = part_as_shape(piece.near, set(piece.vertices[:2]))
    order = [8, 1, 2, 3, 4, piece.vertices[2]]
    assert reading(lemma["S3.1"][0], order, piece, piece.vertices[:2]) or reading(lemma["S3.1"][0], order[::-1], piece, piece.vertices[:2])
    member = "bcdabcba"
    assert member not in {w for w in closure(piece)} and standard(member) not in closure(piece)
    accepted = 0
    for turned in (row[i:] + row[:i] for row in (order, order[::-1]) for i in range(6)):
        if not reading(lemma["S3.1"][0], turned, piece, piece.vertices[:2]):
            continue
        for names in RENAMINGS:
            word = "".join(names[x] for x in "abacdb")
            for x, y in product("abcd", repeat=2):
                k = dict(kind="X", colours={piece.vertices[2]: x, piece.vertices[3]: y}, lemma="S3.1", ring=turned, word=word)
                try:
                    sets = check_class(piece, k, lemma)
                except Rejected:
                    continue
                accepted += 1
                for w in product(*sets):
                    if all(p != q for p, q in zip(w, w[1:] + w[:1])):
                        assert standard(w) in closure_of_trap(piece), (k, w)
    refused(lambda: check_class(piece, trap(piece, lemma), lemma), "same-colour", "the class with a fixed letter next to the same colour")
    print(f"traps: shapes that agree list by list but not in one direction are told apart ({len(bad)} words would become false lemmas); the class that "
          f"a weaker rule accepts is refused; {accepted} classes on that shape accepted, all members outside the largest consistent set")


@lru_cache(maxsize=None)
def closure_of_trap(piece: Piece) -> frozenset[str]:
    return frozenset(closure(piece))


def trap(piece: Piece, lemma) -> dict:
    """Vertex 4 of the shape is a, and so is position 8, whose letter comes from the lemma."""
    third, fourth = piece.vertices[2:]
    for order in ([8, 1, 2, 3, 4, third], [third, 4, 3, 2, 1, 8]):
        for i in range(6):
            turned = order[i:] + order[:i]
            colour = dict(zip([8, 1, 2, 3, 4, third], "abcdad"))
            word = "".join(colour[y] for y in turned)
            if standard(word) == "abacdb" and reading(lemma["S3.1"][0], turned, piece, piece.vertices[:2]):
                return dict(kind="X", colours={third: "d", fourth: "a"}, lemma="S3.1", ring=turned, word=word)
    raise AssertionError("the example of the draft is not there")


# --------------------------------------------------------------------------
# 6: damage
# --------------------------------------------------------------------------

def refused(call, reason: str, what: str) -> None:
    try:
        call()
    except Rejected as e:
        assert e.reason == reason, f"{what}: refused as {e.reason} ({e}), expected {reason}"
        return
    raise AssertionError(f"{what}: accepted")


def test_damage(library: Library, library_lines, blocks, configs) -> None:
    def in_library(old: str, new: str, reason: str, what: str) -> None:
        text = "\n".join(library_lines)
        assert old in text, old
        refused(lambda: Library(text.replace(old, new, 1).split("\n")), reason, what)

    in_library("A 1 2 3 B 6\nB A 3 4 5 6", "A 1 3 2 B 6\nB A 3 4 5 6", "bad-shape", "two neighbours exchanged")
    in_library("A 1 2 3 B 6\nB A 3 4 5 6", "A 1 2 3 B 6\nB A 6 5 4 3", "bad-shape", "one list in the other direction")
    in_library("A 1 2 3 B 6\nB A 3 4 5 6", "A 1 2 3 B 6\nB A 3 4 6", "bad-shape", "a position left out")
    in_library("A 1 2 3 B 6\nB A 3 4 5 6", "A 1 2 3 B 17\nB A 3 4 5 6", "bad-shape", "an entry that the next list does not have")
    in_library("A 1 2 3 B 6\nB A 3 4 5 6", f"A 1 2 3 B {'6' * 5000}\nB A 3 4 5 6", "bad-format", "a very long number")
    in_library("E ab\nstep abacdb", "E ab\nE ab\nstep abacdb", "repeated-class", "a class twice")
    in_library("E ab\nstep abacdb", "E aa\nstep abacdb", "same-colour", "neighbours with one colour")
    in_library("E ab\nstep abacdb", "E a\nstep abacdb", "bad-format", "class E with a vertex left out")
    in_library("E ab\nstep abacdb", "E a.\nstep abacdb", "bad-format", "class E with a dot")
    in_library("E ab\nstep abacdb", "step abacdb", "not-settled-earlier", "class left out")
    in_library("step abacdb ad W2", "step abacdb ad 2-3 3-4", "insufficient-family", "swap left out")
    in_library("step abacdb ad W2", "step abacdb ad 2-3 3-4 4-7", "bad-swap", "swap with an end that is no change edge")
    in_library("step abacdb ad W2", "step abacdb ab W2", "bad-swap", "wrong split")
    in_library("step abacdb ad W2", "step abacdb ad W2 1-4", "not-settled-earlier", "swap to a colouring that is not settled")
    in_library("step ababcdc ac W1\nstep abacabd ad W5\nstep abcacbd ac W7\nstep abcbcad ac W7",
               "step abacabd ad W5\nstep abcbcad ac W7\nstep ababcdc ac W1\nstep abcacbd ac W7", "not-settled-earlier", "steps in the wrong order")
    in_library("step ababcbc ac W6", "step ababcbc ac W6\nstep ababcbc ac W6", "repeated-step", "a step twice")
    in_library("step ababcbc ac W6", "step babacac ac W6", "bad-colouring", "word not in standard form")
    in_library("E ab\nstep abacdb", "X a. S3.1 1,2,3,4,5,6 abacdb\nstep abacdb", "unknown-lemma", "a lemma that uses itself")
    in_library("E ab\nstep abacdb", "X a. S4.1 1,2,3,4,5,6 abacdb\nstep abacdb", "unknown-lemma", "a lemma that uses a later one")
    # all six change edges at once: only renames the colours
    in_library("step abacdb ad W2", "step abacdb ad 1-2+3-4+5-6", "not-settled-earlier", "a swap that only renames the colours")

    def in_proof(index: int, old: str, new: str, reason: str, what: str) -> None:
        text = "\n".join(blocks[index])
        assert old in text, (index, old)
        refused(lambda: Proof(text.replace(old, new, 1).split("\n"), library, configs), reason, what)

    x2 = next(line for line in blocks[2] if line.startswith("X"))
    head, colours, name, ring, word = x2.split()
    turned = ",".join(ring.split(",")[1:] + ring.split(",")[:1])
    in_proof(2, x2, f"X {colours} {name} {turned} {word}", "bad-reading", "ring of the part turned")
    in_proof(2, x2, f"X {colours} S2.1 {ring} {word}", "bad-reading", "lemma about another shape")
    in_proof(2, x2, f"X {colours} S99.1 {ring} {word}", "unknown-lemma", "lemma that does not exist")
    in_proof(2, x2, f"X {colours} {name} {ring} {word[:-1] + word[0]}", "wrong-word", "another word on the ring of the part")
    in_proof(2, x2, f"X {'a' + colours[1:]} {name} {ring} {word}", "colours-disagree", "colour in K and on the ring of the part differ")
    in_proof(2, x2, f"X {colours.replace('.', 'a')} {name} {ring} {word}", "bad-part", "part with all vertices coloured")
    in_proof(2, x2, f"X {'.' * len(colours)} {name} {ring} {word}", "bad-part", "class X without colours outside the part")
    in_proof(2, x2, f"E {colours} {name} {ring} {word}", "bad-format", "class X called E")
    in_proof(2, x2 + "\n", "", "missing-target", "a class left out")
    in_proof(2, x2, x2 + "\n" + x2, "repeated-class", "a class twice")
    in_proof(2, "configuration 2 ", f"configuration {'2' * 5000} ", "bad-format", "a very long number")
    in_proof(2, "merge 1~3 4~7", "merge 1~3 5~7", "missing-target", "another merge")
    in_proof(2, "merge 1~3 4~7", "merge 1~4 3~7", "crossing-merge", "a merge that crosses")
    in_proof(4, "contract 1-9 3-9", "contract 1-9 2-9", "bad-contract", "a contract that is not sparse")
    in_proof(25, "step ababcbdcd", "step ababcbdbd", "not-settled-earlier", "another word in a step")

    # classes in memory, among them the forged one that an earlier checker accepted: kind E with a part, no colours, and all letters everywhere
    c = configs[24]
    piece = piece_of(c)
    forged = dict(kind="E", part=list(piece.vertices), g={}, T=["abcd"] * c.r, label="C1")
    refused(lambda: check_class(piece, forged, library.lemmas), "bad-class", "the forged class as it was")
    refused(lambda: check_class(piece, dict(kind="E", colours={}), library.lemmas), "uncoloured-vertex", "the forged class in the present form")
    refused(lambda: check_class(piece, dict(kind="E", colours={}, ring=[], word="", lemma="S3.1"), library.lemmas), "bad-class", "kind E with a lemma")
    refused(lambda: check_class(piece, dict(kind="F", colours={}), library.lemmas), "bad-class", "an unknown kind")
    refused(lambda: check_class(piece, dict(kind="X", colours={piece.vertices[0]: "a"}), library.lemmas), "bad-class", "kind X without a lemma")
    refused(lambda: check_class(piece, dict(kind="E", colours={v: "e" for v in piece.vertices}), library.lemmas), "bad-class", "a fifth colour")
    line = class_line(dict(forged, kind="E"), piece.vertices, int, {}, library)
    refused(lambda: Proof(blocks[25][:1] + [line], library, configs), "bad-format", "the forged class written in a file")

    # random damage: if a damaged proof is accepted, whatever it settles must lie outside the largest consistent set
    rng, kinds = random.Random(16), {"refused": 0, "accepted": 0}
    reasons: dict[str, int] = {}
    for index in (2, 3, 4, 5, 8, 6, 12, 25):
        right = closure(piece_of(configs[index - 1]))
        for _ in range(120):
            lines = copy.copy(blocks[index])
            i = rng.randrange(1, len(lines))
            where = rng.choice([m.start() for m in re.finditer(r"[a-d1-9.]", lines[i][2:])]) + 2
            lines[i] = lines[i][:where] + rng.choice("abcd" if lines[i][where] in "abcd." else "123456789") + lines[i][where + 1:]
            if lines == blocks[index]:
                continue
            try:
                p = Proof(lines, library, configs)
            except Rejected as e:
                kinds["refused"] += 1
                reasons[e.reason] = reasons.get(e.reason, 0) + 1
                continue
            kinds["accepted"] += 1
            d = p.derivation
            settled = {w for w, _, _ in d.steps} | p.allowed
            for _, sets in d.classes:
                settled |= {standard(w) for w in product(*sets) if all(x != y for x, y in zip(w, w[1:] + w[:1]))}
            assert settled <= right, (index, lines[i])
    print(f"damage: every kind refused for the right reason; of random single changes {kinds['refused']} refused ({len(reasons)} different reasons), "
          f"{kinds['accepted']} accepted, and what these settle is right")


# --------------------------------------------------------------------------
# 7: the draft
# --------------------------------------------------------------------------

def numbers_text(library: Library) -> str:
    """The tables of numbers in the draft, from results/part_lemmas.csv."""
    rows = list(csv.DictReader(TABLE.read_text(encoding="utf-8").splitlines()))
    column = lambda name, some=rows: [int(q[name]) for q in some]
    middle = lambda x: f"{statistics.median(x):,.1f}".replace(".0", "")
    limits = lambda x: " / ".join(str(sum(v <= t for v in x)) for t in (100, 128, 200, 300))
    kinds = [("older proofs", "older_lines", "older_comparisons"), ("no lemmas (control)", "lines_0", "comparisons_0"),
             ("10 lemmas", "lines_10", "comparisons_10"), ("20 lemmas", "lines", "comparisons"), ("40 lemmas", "lines_40", "comparisons_40")]
    out = [f"| All {len(rows)}, without reducer lines | lines, sum | median | comparisons, sum | median | at most 100 / 128 / 200 / 300 lines |",
           "|---|---|---|---|---|---|"]
    for name, a, b in kinds:
        x, y = column(a), column(b)
        out.append(f"| {name} | {sum(x):,} | {middle(x)} | {sum(y):,} | {middle(y)} | {limits(x)} |")
    out += ["", "| All, with reducer lines | lines, sum | median | at most 100 / 128 / 200 / 300 lines |", "|---|---|---|---|"]
    old = [a + b for a, b in zip(column("older_lines"), column("older_justification_lines"))]
    for name, x in (("older proofs", old), ("20 lemmas", column("lines_with_justification"))):
        out.append(f"| {name} | {sum(x):,} | {middle(x)} | {limits(x)} |")
    out += ["", "| Ring | configurations | lines, sum: older / control / 20 lemmas | median | comparisons, sum | median |", "|---|---|---|---|---|---|"]
    for r in sorted({int(q["ring"]) for q in rows}):
        some = [q for q in rows if int(q["ring"]) == r]
        three = lambda f, names: " / ".join(f(column(n, some)) for n in names)
        total = lambda x: f"{sum(x):,}"
        a, b = ("older_lines", "lines_0", "lines"), ("older_comparisons", "comparisons_0", "comparisons")
        out.append(f"| {r} | {len(some)} | {three(total, a)} | {three(middle, a)} | {three(total, b)} | {three(middle, b)} |")
    once = checker.lemma_count(library, {s: {f"C{i}" for i in range(1, len(d.classes) + 1)} | {f"K{i}" for i in range(1, len(d.steps) + 1)}
                                         for s, d in library.shapes.items()})
    longer = [sum(a > b for a, b in zip(column(x), column(y))) for x, y in (("lines", "older_lines"), ("comparisons", "older_comparisons"))]
    out += ["", f"The library itself has {once[0]} lines and {once[1]:,} comparisons. Printed once for all {len(rows)} proofs, it brings the sums to "
            f"{sum(column('own_lines')) + once[0]:,} lines and {sum(column('own_comparisons')) + once[1]:,} comparisons. With the lemmas copied, "
            f"{longer[0]} proofs have more lines than the older one and {longer[1]} more comparisons."]
    return "\n".join(out)


def test_folders(library: Library, library_lines, blocks, configs) -> None:
    """Whole folders: what a file may be called, what may stand in it, and that no configuration is counted twice."""
    seven, eight = "\n".join(["ring 7"] + blocks[2]) + "\n", "\n".join(["ring 8"] + blocks[3] + blocks[4]) + "\n"
    good = {"library.txt": "\n".join(library_lines) + "\n", "ring-07.txt": seven, "ring-08.txt": eight}

    def look(changes: dict) -> tuple[int, int, str]:
        with tempfile.TemporaryDirectory() as name:
            for file, text in (good | changes).items():
                if text is not None:
                    (Path(name) / file).write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
            said = io.StringIO()
            with contextlib.redirect_stdout(said):
                _, proofs, bad = checker.check_folder(Path(name), configs)
            return len(proofs), bad, said.getvalue()

    assert look({})[:2] == (3, 0)
    for changes, proofs, bad, reason in (
            ({"ring-07b.txt": seven}, 3, 1, "belong in ring-07.txt"),
            ({"ring-7.txt": seven}, 3, 1, "belong in ring-07.txt"),
            ({"ring-07.txt": None, "ring-99.txt": seven}, 2, 1, "belong in ring-07.txt"),
            ({"ring-07.txt": seven + "\n".join(blocks[2])}, 3, 1, "not in increasing order"),
            ({"ring-07.txt": seven + "\n".join(blocks[3])}, 3, 1, "wrong file"),
            ({"ring-07.txt": seven.encode() + b"\xff"}, 2, 1, "not UTF-8"),
            ({"ring-07.txt": seven.replace("ring 7", "ring " + "7" * 5000)}, 2, 1, "bad-format"),
            ({"ring-07.txt": seven.replace("\n", "\r")}, 2, 1, "carriage return"),
            ({"ring-07.txt": seven.replace("\n", "\r\n")}, 3, 0, ""),           # a Windows checkout
            ({"ring_09.txt": seven}, 3, 0, "NOT READ, since the names are not of the form ring-NN.txt: ring_09.txt"),
            ({"library.txt": None}, 0, 1, "there is no file library.txt"),
            ({"library.txt": b"\xff"}, 0, 1, "not UTF-8")):
        found = look(changes)
        assert found[:2] == (proofs, bad) and reason in found[2], (list(changes), found)
    # random damage to the library and to first lines: a refusal or an accepted text, never another error
    rng, refusals, accepted = random.Random(17), {}, 0
    can: dict = {}                                          # lists of a shape -> its impossible words
    text, heads = "\n".join(library_lines), [blocks[i] for i in (2, 3, 4, 5)]
    for number in range(4000):
        if number % 4:
            old = text
            check = Library
        else:
            lines = rng.choice(heads)
            old = lines[0]
            check = lambda new, lines=lines: Proof(new + lines[1:], library, configs)
        at, kind = rng.randrange(len(old)), rng.randrange(3)
        letters = rng.choice(["0123456789", "ABCDabcd", " ~-+,.WFESX\n"])
        new = old[:at] + (rng.choice(letters) if kind else "") + old[at + (kind != 1):]
        try:
            result = check(new.split("\n"))
            accepted += 1
            if check is Library:                            # what an accepted library says is still right
                for piece, word in result.lemmas.values():
                    lists = tuple(piece.near.items())
                    can[lists] = can.get(lists) or closure(piece)
                    assert word in can[lists] and not extends(piece, word), (new, word)
        except Rejected as e:
            refusals[e.reason] = refusals.get(e.reason, 0) + 1
    print(f"folders: files with a wrong name, in another code, with a proof twice are refused; {sum(refusals.values())} random changes of the library "
          f"and of first lines refused ({len(refusals)} different reasons), {accepted} accepted, with true lemmas only, none ended in another error")


def test_draft(library: Library, blocks, configs) -> None:
    text = DRAFT.read_text(encoding="utf-8")
    assert "\n".join(library_text(library)).strip() in text, "the library in the draft is not that of results/part_lemmas/"
    example = "\n".join(proof_text(Proof(blocks[2], library, configs)))
    for piece in re.split(r"\n\n", example):               # each table and each paragraph of the example stands in the draft
        if piece.startswith("|") or piece.startswith("- "):
            assert piece in text, piece
    assert numbers_text(library) in text, "the numbers are not those of results/part_lemmas.csv:\n" + numbers_text(library)
    rows = list(csv.DictReader(TABLE.read_text(encoding="utf-8").splitlines()))
    fall = lambda new, old: round(100 - 100 * sum(int(q[new]) for q in rows) / sum(int(q[old]) for q in rows))
    said = (f"become {fall('lines', 'older_lines')} % shorter in lines and {fall('comparisons', 'older_comparisons')} % in comparisons; against a control "
            f"without lemmas, made with the same search and the same time, {fall('lines', 'lines_0')} % and {fall('comparisons', 'comparisons_0')} %.")
    assert said in " ".join(text.split()), said
    row = next(q for q in rows if q["index"] == "2")
    assert (row["own_comparisons"], row["comparisons"]) == ("103", "136") and "Together 16 + 32 + 20 + 35 = 103." in " ".join(text.split())
    print("draft: the library, the worked example and the tables of numbers agree with the files")


def main() -> None:
    if not __debug__:
        raise SystemExit("these tests are assert statements: run without python -O")
    configs = parse()
    library_lines = read_lines(FOLDER / "library.txt")
    library = Library(library_lines)
    blocks = {}
    for path in sorted(FOLDER.glob("ring-*.txt")):
        blocks |= {int(lines[0].split()[1]): lines for lines in split_blocks(path)[1]}
    test_damage(library, library_lines, blocks, configs)
    test_folders(library, library_lines, blocks, configs)
    test_traps(library)
    test_library(library)
    test_consistency()
    test_general(library)
    test_draft(library, blocks, configs)
    test_parts(configs)
    assert checker.main([]) == 0
    print("ok")


if __name__ == "__main__":
    main()
