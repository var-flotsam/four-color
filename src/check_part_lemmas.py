"""Check lemmas about parts of a configuration, and the proofs that use them (results/part_lemmas/).

Usage:
  python -m src.check_part_lemmas                 the library and the proofs in results/part_lemmas/, and the rows of
                                                  results/part_lemmas.csv about them
  python -m src.check_part_lemmas FOLDER ...      other folders of the same form (library.txt and ring-*.txt)

In one folder a configuration may have one proof only, and the proofs for ring size 7 stand in ring-07.txt and nowhere else.

The last line says how many proofs were accepted and how many rejected; the exit code is 0 only if all is right.
Run without python -O (the evidence for a merge is tested in another module by assert statements).

What is used. notes/draft-L008-parts.md proves, for a part L of a configuration K that appears in a minimal
counterexample, with S(L) the set of colourings of the ring of L shown by the 4-colourings of the rest:

  E  a ring colouring that extends to L is not in S(L);
  X  if a ring colouring of L, continued by colours of the vertices of L outside a smaller part L', gives the ring of
     L' a colouring that is not in S(L'), then it is not in S(L);
  K  if for one split of the colours into two pairs EVERY non-crossing pattern of the change edges allows one of the
     swaps listed, and each of these swaps gives a colouring known not to be in S(L), the colouring is not in S(L).

Whatever is shown this way for L read off a list of neighbours holds for every part with the same lists, in either
direction. So what is shown is a lemma about the lists. This program checks the finite part; the three facts
are not checked by a program. Whether a configuration counts as done is decided in lemmas/.

library.txt. A shape is given by the neighbours of its vertices A, B, ... in cyclic order, all in one direction; 1, 2, ... are
the positions of its ring.

    shape S3
    A 1 2 3 B 6
    B A 3 4 5 6
    E ab                           class of kind E: the colours of A, B
    step abacdb ad W2              lemma S3.1: abacdb is not in S for a part of this shape

ring-NN.txt. "ring 9", then the proofs, in the order of the configuration numbers:

    configuration 25 merge 1~3 4~6 7~9              or  contract 1-9 3-9   (as in results/merge_chains/)
    E abcdcbd                                       the colours of the vertices r+1, ..., n of K
    X a..cbcd S3.1 2,1,10,13,4,3 abacdb             colours of K outside a part (dots: the part), the lemma, the ring of
                                                    the part in the order of the lemma, and the colours there
    step ababcbdcd ab 4-5 4-9                       colouring, split (ab stands for ab | cd), swaps

Files are UTF-8 text, with line ends as Unix or Windows writes them (a checkout may change them); a carriage return anywhere else, a
number of more than four digits, a class that stands twice in one list, or a file name that does not fit the ring size is refused.
Classes come before steps. Edge i joins positions i and i+1 (the last one joins the last and the first). The swap i-j
exchanges the colours of each pair at the positions i+1, ..., j; i-j+k-l does so at i+1, ..., j and k+1, ..., l. With 2m
change edges W4 is a window, the m swaps between neighbours among the m+1 change edges from 4 on, and F4 a fan, the m swaps from
4 to the 1st, 3rd, 5th, ... change edge after 4. The program writes these out and tests them like all others.
The results of the swaps and the reasons why they are settled are not in the file: the program finds them. It tests every
colouring by itself, from the definitions, and every step against every pattern. No code is shared with the search.

Taken from the repository: the reader of the data file, and from src/check_merge_chains.py the tests of a merge and of a contract,
the list of colourings they allow, and the count of the lines that justify them.
"""
from __future__ import annotations

import csv
import hashlib
import io
import re
import sys
import time
from functools import lru_cache
from itertools import permutations
from pathlib import Path

from .check_merge_chains import (Rejected, allowed_by_merge, check_contract, check_merge, contracted_colourings, justification,
                                 need, reducer_text)
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "part_lemmas"
TABLE = ROOT / "results" / "part_lemmas.csv"
MAX_LINES = 300                       # FOLDER has the proofs with at most this many lines (lemmas included, justification not)
COLOURS = "abcd"
SPLITS = {"ab": ("ab", "cd"), "ac": ("ac", "bd"), "ad": ("ad", "bc")}
RENAMINGS = [dict(zip(COLOURS, p)) for p in permutations(COLOURS)]


def standard(word) -> str:
    """The colours renamed so that a, b, c, d appear in this order."""
    word, names = "".join(word), {}
    for x in word:
        if x not in names:
            names[x] = COLOURS[len(names)]
    return "".join(names[x] for x in word)


# --------------------------------------------------------------------------
# a set of vertices with its ring
# --------------------------------------------------------------------------

class Piece:
    """The vertices of K, or of a shape, with the ring. The ring positions are 1, ..., r; the vertices are the numbers
    after r. near[x] is the cyclic list of the neighbours (positions or vertices) of the vertex x."""

    def __init__(self, r: int, near: dict[int, tuple[int, ...]]):
        self.r, self.near, self.vertices = r, near, sorted(near)
        self.check_lists()
        self.symmetries = self.find_symmetries()          # tuples s: position i goes to s[i-1]; the first is the identity

    def check_lists(self) -> None:
        """The lists describe triangles all around every vertex, and one walk around the piece meets the positions 1, ..., r."""
        near, r = self.near, self.r
        need(near and r >= 3, "bad-shape", "no vertices or a ring that is too short")
        for x, row in near.items():
            need(x > r and len(row) >= 3 and len(set(row)) == len(row) and x not in row, "bad-shape", f"list of {x}: {row}")
            need(all(1 <= y <= r or y in near for y in row), "bad-shape", f"list of {x}: {row}")
        for x, row in near.items():
            for y, z in zip(row, row[1:] + row[:1]):       # x, y, z is a triangle, so the same turn is seen at y and at z
                if z > r:
                    need(x in near[z] and after(near[z], x) == y, "bad-shape", f"the lists of {x} and {z} do not fit")
                if y > r:
                    need(x in near[y] and z in near[y] and after(near[y], z) == x, "bad-shape", f"the lists of {x} and {y} do not fit")
        leaving = {(x, y) for x in near for y in near[x] if y <= r}
        need(leaving, "bad-shape", "no edge leaves the piece")
        start = edge = min(leaving, key=lambda e: (e[1], e[0]))
        seen, changes = set(), 0
        while edge not in seen:
            seen.add(edge)
            x, y = edge
            z = after(near[x], y)
            if z <= r:                                      # the next edge at x leaves too: a new position
                need(z == y % r + 1, "bad-shape", f"after position {y} comes {z}")
                changes += 1
                edge = (x, z)
            else:                                           # z is a vertex: its edge after the one to x goes to y again
                edge = (z, y)
        need(edge == start and seen == leaving and changes == r, "bad-shape", "not one walk around the piece")

    def find_symmetries(self) -> list[tuple[int, ...]]:
        """Maps of the piece to itself that keep all cyclic lists or reverse them all, as maps of the positions."""
        near, first = self.near, self.vertices[0]
        found = {tuple(range(1, self.r + 1))}
        for direction in (1, -1):
            for y in near:
                for turn in range(len(near[y])):
                    image = {first: y, near[first][0]: near[y][turn]}
                    if self.spread(image, first, direction):
                        found.add(tuple(image[i] for i in range(1, self.r + 1)))
        identity = tuple(range(1, self.r + 1))
        return [identity] + sorted(found - {identity})

    def spread(self, image: dict[int, int], first: int, direction: int) -> bool:
        """Complete the map from a vertex and one neighbour; False if this is impossible."""
        queue, done = [first], set()
        while queue:
            x = queue.pop()
            if x in done:
                continue
            done.add(x)
            row, there = self.near[x], self.near[image[x]]
            if len(row) != len(there):
                return False
            known = next(i for i, y in enumerate(row) if y in image)
            if image[row[known]] not in there:
                return False
            shift = there.index(image[row[known]])
            for i, y in enumerate(row):
                z = there[(shift + direction * (i - known)) % len(row)]
                if (y > self.r) != (z > self.r) or image.setdefault(y, z) != z:
                    return False
                if y > self.r:
                    queue.append(y)
        return len(set(image.values())) == len(image) == self.r + len(self.near)


def after(row, x):
    return row[(row.index(x) + 1) % len(row)]


def same_cycle(one, two) -> bool:
    return len(one) == len(two) and any(one == two[i:] + two[:i] for i in range(len(two)))


def reading(shape: Piece, ring, piece: Piece, part) -> tuple[int, ...] | None:
    """Do the vertices `part` of the piece have this shape, with ring[p-1] at position p? Returns the vertices that stand for A, B, ...
    One assignment has to fit all lists in one direction."""
    if len(ring) != shape.r or len(part) != len(shape.vertices):
        return None
    for order in permutations(part):
        name = dict(zip(shape.vertices, order)) | dict(enumerate(ring, 1))
        lists = [(tuple(name[y] for y in shape.near[x]), piece.near[name[x]]) for x in shape.vertices]
        if all(same_cycle(a, b) for a, b in lists) or all(same_cycle(a[::-1], b) for a, b in lists):
            return order
    return None


# --------------------------------------------------------------------------
# classes: rules E and X
# --------------------------------------------------------------------------
# A class in memory is a dict with exactly these entries:
#   E: kind "E"; colours {vertex: colour}, for every vertex of the piece
#   X: kind "X"; colours {vertex: colour} for the vertices outside the part; lemma, the name; ring, the ring of the part (positions
#      and vertices of the piece) in the order of the lemma; word, the colours on that ring

ENTRIES = {"E": {"kind", "colours"}, "X": {"kind", "colours", "lemma", "ring", "word"}}


def check_class(piece: Piece, k: dict, lemmas: dict) -> list[str]:
    """Refuses a wrong class. Returns for every position the letters it may have."""
    need(isinstance(k, dict) and k.get("kind") in ("E", "X"), "bad-class", "the kind must be E or X")
    need(set(k) == ENTRIES[k["kind"]], "bad-class", f"a class {k['kind']} has the entries {sorted(ENTRIES[k['kind']])}, not {sorted(k)}")
    g = k["colours"]
    need(isinstance(g, dict) and all(v in piece.near and x in tuple(COLOURS) for v, x in g.items()), "bad-class",
         "not colours of vertices of the piece")
    part = [v for v in piece.vertices if v not in g]
    fixed: dict[int, str] = {}
    if k["kind"] == "E":
        need(not part, "uncoloured-vertex", f"a class E colours every vertex, but {part} have no colour")
    else:
        need(part and g, "bad-part", "a class X leaves some vertices without colour, not all")
        need(k["lemma"] in lemmas, "unknown-lemma", f"{k['lemma']} is no earlier lemma")
        shape, settled = lemmas[k["lemma"]]
        need(reading(shape, k["ring"], piece, part), "bad-reading", f"{part} with the ring {k['ring']} is not the shape of {k['lemma']}")
        need(len(k["word"]) == shape.r and standard(k["word"]) == settled, "wrong-word", f"{k['lemma']} is about {settled}, not {k['word']}")
        for y, x in zip(k["ring"], k["word"]):
            if y > piece.r:
                need(g[y] == x, "colours-disagree", f"vertex {y} is {g[y]} in K and {x} on the ring of the part")
            else:
                need(fixed.setdefault(y, x) == x, "colours-disagree", f"position {y} has two colours")
    for x in g:
        for y in piece.near[x]:
            need(g.get(y, fixed.get(y)) != g[x], "same-colour", f"{x} and {y} are neighbours and both {g[x]}")
    sets = ["".join(z for z in fixed.get(i, COLOURS) if all(g[x] != z for x in g if i in piece.near[x])) for i in range(1, piece.r + 1)]
    need(all(sets), "empty-class", "a position has no colour left")
    return sets


def fits(piece: Piece, k: dict, colours, lemmas: dict) -> bool:
    """Rule E or X for one colouring of the ring, from the definition: with the colours g no two neighbours are equal, and the
    ring of the part (if there is one) has a colouring settled by the lemma."""
    g = k["colours"]
    colour = dict(enumerate(colours, 1)) | g
    if any(colour.get(y) == g[x] for x in g for y in piece.near[x]):
        return False
    return k["kind"] == "E" and len(g) == len(piece.near) or \
        k["kind"] == "X" and standard(colour[y] for y in k["ring"]) == lemmas[k["lemma"]][1]


# --------------------------------------------------------------------------
# steps: rule K
# --------------------------------------------------------------------------

def patterns(edges: tuple[int, ...]):
    """All divisions of the change edges into pairs that do not cross."""
    if not edges:
        yield ()
    for i in range(1, len(edges), 2):
        for inside in patterns(edges[1:i]):
            for outside in patterns(edges[i + 1:]):
                yield ((edges[0], edges[i]),) + inside + outside


@lru_cache(maxsize=None)
def blocks_of_patterns(r: int, edges: tuple[int, ...]) -> list[list[frozenset[int]]]:
    """For every pattern its blocks: two positions are in one block if no pair of the pattern separates them."""
    out = []
    for pattern in patterns(edges):
        blocks: dict[tuple, set[int]] = {}
        for i in range(1, r + 1):
            blocks.setdefault(tuple(e < i <= f for e, f in pattern), set()).add(i)
        out.append([frozenset(b) for b in blocks.values()])
    return out


@lru_cache(maxsize=None)
def pattern_without_swap(r: int, edges: tuple[int, ...], places: tuple[frozenset[int], ...]) -> bool:
    """Is there a pattern for which none of these sets of positions is a union of blocks?"""
    return any(not any(all(b <= at or not b & at for b in blocks) for at in places) for blocks in blocks_of_patterns(r, edges))


def change_edges(word: str, split: str) -> tuple[int, ...]:
    one, r = SPLITS[split][0], len(word)
    return tuple(i for i in range(1, r + 1) if (word[i - 1] in one) != (word[i % r] in one))


def written_out(family: str, edges: tuple[int, ...], where: str) -> list[tuple[int, ...]]:
    """'4-5 2-3+7-8' or 'W4' or 'F4' as a list of swaps, each given by its end edges."""
    swaps = []
    for name in family.split():
        if name[0] in "WF":
            start = int(name[1:])
            need(start in edges, "bad-swap", f"{where}: {name}, but the change edges are {edges}")
            around = edges[edges.index(start):] + edges[:edges.index(start)]
            m = len(edges) // 2
            pairs = zip(around[:m], around[1:m + 1]) if name[0] == "W" else ((start, e) for e in around[1::2])
            swaps += [(min(p), max(p)) for p in pairs]
        else:
            swaps.append(tuple(int(e) for e in re.split("[-+]", name)))
    return swaps


def places_of(swap) -> frozenset[int]:
    return frozenset(i for a, b in zip(swap[::2], swap[1::2]) for i in range(a + 1, b + 1))


def swapped(word: str, split: str, at) -> str:
    other = {x: y for pair in SPLITS[split] for x, y in (pair, pair[::-1])}
    return "".join(other[x] if i in at else x for i, x in enumerate(word, 1))


# --------------------------------------------------------------------------
# a list of classes and steps about one piece
# --------------------------------------------------------------------------

class Derivation:
    """Checks classes and steps one after another and remembers what is settled."""

    def __init__(self, piece: Piece, lemmas: dict):
        self.piece, self.lemmas = piece, lemmas
        self.classes: list[tuple[dict, list[str]]] = []    # (class, letters for each position); labels C1, C2, ...
        self.steps: list[tuple[str, str, list]] = []       # (word, split, [(swap, result, reason)]); labels K1, K2, ...
        self.settled: dict[str, int] = {}                  # word of a step -> its number

    def add_class(self, k: dict) -> None:
        self.classes.append((k, check_class(self.piece, k, self.lemmas)))

    def reason(self, word: str):
        """Why `word` is settled: (label, number of the symmetry, the word as it stands in the class or step); None if it is not."""
        for number, s in enumerate(self.piece.symmetries):
            read = "".join(word[i - 1] for i in s)
            for label, (k, sets) in enumerate(self.classes, 1):
                for names in RENAMINGS:
                    if all(names[x] in z for x, z in zip(read, sets)):
                        renamed = "".join(names[x] for x in read)
                        need(fits(self.piece, k, renamed, self.lemmas), "class-mismatch", f"{renamed} is no member of C{label}")
                        return f"C{label}", number, renamed
            if standard(read) in self.settled:
                return f"K{self.settled[standard(read)]}", number, standard(read)
        return None

    def add_step(self, word: str, split: str, family: str) -> None:
        r, where = self.piece.r, f"step {len(self.steps) + 1} ({word}, {split})"
        need(len(word) == r and set(word) <= set(COLOURS) and all(word[i] != word[i - 1] for i in range(r)) and standard(word) == word,
             "bad-colouring", f"{where}: not a ring colouring of length {r} in standard form")
        need(split in SPLITS, "bad-split", where)
        edges = change_edges(word, split)
        need(edges, "bad-split", f"{where}: no change edges")
        swaps = written_out(family, edges, where)
        need(len(set(swaps)) == len(swaps), "repeated-swap", where)
        lines, places = [], []
        for swap in swaps:
            need(len(swap) % 2 == 0 and list(swap) == sorted(set(swap)) and set(swap) <= set(edges), "bad-swap",
                 f"{where}: swap {swap}, but the change edges are {edges}")
            at = places_of(swap)
            result = swapped(word, split, at)
            why = self.reason(result)
            need(why, "not-settled-earlier", f"{where}: swap {swap} gives {result}, which is not settled by a class or an earlier step")
            places.append(at)
            lines.append((swap, result, why))
        need(not pattern_without_swap(r, edges, tuple(places)), "insufficient-family", f"{where}: some pattern allows none of the swaps")
        need(word not in self.settled, "repeated-step", where)
        self.steps.append((word, split, lines))
        self.settled[word] = len(self.steps)


# --------------------------------------------------------------------------
# files
# --------------------------------------------------------------------------

NUMBER = "[1-9][0-9]{0,3}"             # far more than is ever needed; longer numbers are refused as bad format
STEP = re.compile(rf"step ([abcd]+) (ab|ac|ad)((?: [WF]{NUMBER}| {NUMBER}-{NUMBER}(?:\+{NUMBER}-{NUMBER})*)+)")
CLASS_E = re.compile(r"E ([abcd]+)")
CLASS_X = re.compile(rf"X ([abcd.]+) (S{NUMBER}\.{NUMBER}) ({NUMBER}(?:,{NUMBER})*) ([abcd]+)")
ROW = re.compile(rf"[A-Z](?: (?:[A-Z]|{NUMBER}))+")
HEAD = re.compile(rf"configuration ({NUMBER}) (merge|contract)((?: [0-9~-]+)+)")


def read_lines(path: Path) -> list[str]:
    need(path.is_file(), "bad-format", f"there is no file {path.name}")
    try:
        text = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
    except UnicodeDecodeError as e:
        raise Rejected("bad-format", f"{path.name} is not UTF-8 text: {e}") from None
    need("\r" not in text, "bad-format", f"{path.name}: a carriage return that is not part of a line end")
    return [line for line in text.split("\n") if line and line[0] != "#"]


def class_of_line(line: str, vertices) -> dict:
    """The class written in one line. The colours stand in the order of the vertices."""
    found = CLASS_E.fullmatch(line) or CLASS_X.fullmatch(line)
    need(found, "bad-format", repr(line)[:200])
    need(len(found[1]) == len(vertices), "bad-format", f"{line!r}: {len(vertices)} vertices need a letter or a dot"[:200])
    k = dict(kind=line[0], colours={v: x for v, x in zip(vertices, found[1]) if x != "."})
    if line[0] == "X":
        k.update(lemma=found[2], ring=[int(y) for y in found[3].split(",")], word=found[4])
    return k


def derive(piece: Piece, lines, lemmas) -> Derivation:
    d, classes = Derivation(piece, lemmas), set()
    for line in lines:
        found = STEP.fullmatch(line)
        if found:
            d.add_step(*found.groups())
        else:
            need(not d.steps, "bad-format", "classes stand before steps")
            need(line not in classes, "repeated-class", line[:200])
            classes.add(line)
            d.add_class(class_of_line(line, piece.vertices))
    return d


class Library:
    def __init__(self, lines):
        self.shapes: dict[str, Derivation] = {}
        self.lemmas: dict[str, tuple[Piece, str]] = {}     # name -> (shape, word); filled shape by shape, so only earlier ones are there
        blocks: list[list[str]] = []
        for line in lines:
            if line.startswith("shape "):
                blocks.append([])
            need(blocks, "bad-format", "the library starts with a shape")
            blocks[-1].append(line)
        for number, (head, *rest) in enumerate(blocks, 1):
            name = f"S{number}"
            need(head == f"shape {name}", "bad-format", f"{head!r}: shape {name} expected")
            rows = [line for line in rest if ROW.fullmatch(line) and not CLASS_E.fullmatch(line)]
            need(rest[:len(rows)] == rows and rows, "bad-format", f"{name}: the lists of neighbours come first")
            need([row[0] for row in rows] == [chr(65 + i) for i in range(len(rows))], "bad-format", f"{name}: vertices A, B, ...")
            r = max((int(y) for row in rows for y in row.split()[1:] if y.isdigit()), default=0)
            number_of = lambda y: int(y) if y.isdigit() else r + ord(y) - 64
            piece = Piece(r, {number_of(row[0]): tuple(map(number_of, row.split()[1:])) for row in rows})
            d = derive(piece, rest[len(rows):], self.lemmas)
            need(d.steps, "bad-format", f"{name} has no lemma")
            self.shapes[name] = d
            self.lemmas |= {f"{name}.{i}": (piece, step[0]) for i, step in enumerate(d.steps, 1)}

    def needed(self, names) -> dict[str, set[str]]:
        """The classes and steps of each shape that these lemmas use, directly or not."""
        out: dict[str, set[str]] = {}
        todo = [tuple(n.replace(".", ".K").split(".")) for n in names]
        while todo:
            shape, label = todo.pop()
            if label in out.setdefault(shape, set()):
                continue
            out[shape].add(label)
            d = self.shapes[shape]
            if label[0] == "K":
                todo += [(shape, why[0]) for _, _, why in d.steps[int(label[1:]) - 1][2]]
            else:
                k = d.classes[int(label[1:]) - 1][0]
                if k["kind"] == "X":
                    todo.append(tuple(k["lemma"].replace(".", ".K").split(".")))
        return out


def split_blocks(path: Path) -> tuple[int, list[list[str]]]:
    lines = read_lines(path)
    need(lines and re.fullmatch(f"ring {NUMBER}", lines[0]), "bad-format", f"{path.name}: the first line gives the ring size")
    ring = int(lines[0].split()[1])
    need(path.name == f"ring-{ring:02d}.txt", "bad-format", f"{path.name}: the proofs for ring size {ring} belong in ring-{ring:02d}.txt")
    blocks: list[list[str]] = []
    for line in lines[1:]:
        if line.startswith("configuration"):
            blocks.append([])
        need(blocks, "bad-format", f"{path.name}: {line!r} stands before the first proof"[:200])
        blocks[-1].append(line)
    return ring, blocks


def reducer_of_line(line: str) -> tuple[int, dict]:
    head = HEAD.fullmatch(line)
    need(head, "bad-format", line[:200])
    sign = "~" if head[2] == "merge" else "-"
    need(all(re.fullmatch(f"{NUMBER}(?:{sign}{NUMBER})+", x) for x in head[3].split()), "bad-format", line[:200])
    return int(head[1]), {"configuration": int(head[1]), head[2]: [[int(v) for v in x.split(sign)] for x in head[3].split()]}


def piece_of(c) -> Piece:
    return Piece(c.r, {x: tuple(c.adj[x]) for x in range(c.r + 1, c.n + 1)})


class Proof:
    """One configuration: the reducer, the derivation, and a reason for every colouring that the reducer allows."""

    def __init__(self, lines, library: Library, configs):
        index, self.reducer = reducer_of_line(lines[0])
        need(index <= len(configs) and configs[index - 1].index == index, "bad-configuration", str(index))
        self.config = c = configs[index - 1]
        self.lines, self.library = lines, library
        self.contracted = 0
        if "merge" in self.reducer:
            check_merge(c, self.reducer["merge"])
            self.allowed = allowed_by_merge(c.r, self.reducer["merge"])
        else:
            full = contracted_colourings(c, check_contract(c, self.reducer["contract"]))
            self.contracted = len(full)
            self.allowed = {standard(w[:c.r]) for w in full}
        self.derivation = d = derive(piece_of(c), lines[1:], library.lemmas)
        self.reasons = {}                                   # one colouring of each class under the symmetries -> reason
        covered = set()
        for w in sorted(self.allowed):
            if w not in covered:
                why = d.reason(w)
                need(why, "missing-target", f"{w} is allowed by the reducer and not settled")
                self.reasons[w] = why
                covered |= {standard(w[i - 1] for i in s) for s in d.piece.symmetries}
        self.used = library.needed({k["lemma"] for k, _ in d.classes if k["kind"] == "X"})


# --------------------------------------------------------------------------
# counts
# --------------------------------------------------------------------------
# Lines: one for each class, one for each swap, one for each allowed colouring (one of each set that the symmetries of K
# carry into each other). "Lines" of a proof include the classes and swaps of the library that it needs.
# Comparisons (of two colours or two neighbours):
#   class E: the edges with an end in the piece. Class X: the edges with an end outside the part, and the ring of the part;
#   for each place where a part is used, once, the sum of the degrees in it (has it the shape?);
#   step: the ring (where are the change edges?). Swap, allowed colouring: the ring, twice if a symmetry is used;
#   for each symmetry used, once, the sum of the degrees of the piece.
# Not counted: seeing that the swaps are enough, that the list of allowed colourings is complete, and
# (in the comparisons) the justification of the reducer. The lines of the justification are counted as in
# results/merge_chains.csv and given separately.

def count(d: Derivation, reasons=(), wanted=None) -> tuple[int, int, int]:
    """(lines, comparisons, swap lines) of the classes and steps in `wanted` (None: all) and of these reasons."""
    near, r = d.piece.near, d.piece.r
    degrees = lambda part: sum(len(near[x]) for x in part)
    lines = comparisons = swap_lines = 0
    places, used = set(), set()
    whys = list(reasons)
    for i, (k, _) in enumerate(d.classes, 1):
        if wanted is None or f"C{i}" in wanted:
            g = k["colours"]
            lines += 1
            comparisons += len({frozenset((x, y)) for x in g for y in near[x]})
            if k["kind"] == "X":
                comparisons += len(k["ring"])
                places.add((tuple(v for v in near if v not in g), k["lemma"].split(".")[0], tuple(k["ring"])))
    for i, (_, _, swaps) in enumerate(d.steps, 1):
        if wanted is None or f"K{i}" in wanted:
            swap_lines += len(swaps)
            comparisons += r
            whys += [why for _, _, why in swaps]
    for _, symmetry, _ in whys:
        comparisons += r * (2 if symmetry else 1)
        if symmetry:
            used.add(symmetry)
    return lines + len(whys), comparisons + sum(degrees(p[0]) for p in places) + len(used) * degrees(near), swap_lines


def lemma_count(library: Library, needed) -> tuple[int, int, int]:
    parts = [count(library.shapes[s], (), labels) for s, labels in needed.items()]
    return tuple(sum(p[i] for p in parts) for i in range(3)) if parts else (0, 0, 0)


def fingerprint(lines) -> str:
    return hashlib.sha256("\n".join(lines).encode("ascii")).hexdigest()[:12]


COLUMNS = ["index", "ring", "reducer", "allowed", "allowed_lines", "classes", "classes_with_lemma", "swap_lines", "own_lines", "lemmas",
           "lemma_lines", "lines", "justification_lines", "lines_with_justification", "own_comparisons", "comparisons", "stored", "fingerprint"]
OTHER = ["lines_0", "comparisons_0", "own_lines_10", "own_comparisons_10", "lines_10", "comparisons_10", "own_lines_40", "own_comparisons_40",
         "lines_40", "comparisons_40", "older_lines", "older_comparisons", "older_justification_lines"]


def row_of(p: Proof) -> dict:
    d, c = p.derivation, p.config
    own, comparisons, swaps = count(d, p.reasons.values())
    more, more_comparisons, _ = lemma_count(p.library, p.used)
    reason_lines = sum(justification(c, p.reducer, p.contracted))
    names = [f"{s}.{x[1:]}" for s in sorted(p.used) for x in sorted(p.used[s]) if x[0] == "K"]
    return dict(index=c.index, ring=c.r, reducer=reducer_text(p.reducer), allowed=len(p.allowed), allowed_lines=len(p.reasons),
                classes=len(d.classes), classes_with_lemma=sum(k["kind"] == "X" for k, _ in d.classes), swap_lines=swaps, own_lines=own,
                lemmas=" ".join(names), lemma_lines=more, lines=own + more, justification_lines=reason_lines,
                lines_with_justification=own + more + reason_lines, own_comparisons=comparisons, comparisons=comparisons + more_comparisons,
                stored="repository" if own + more <= MAX_LINES else "separate file", fingerprint=fingerprint(p.lines))


# --------------------------------------------------------------------------

def check_folder(folder: Path, configs, quiet: bool = False) -> tuple[Library | None, list[Proof], int]:
    """(library, accepted proofs, number of rejected ones)"""
    try:
        library = Library(read_lines(folder / "library.txt"))
    except Rejected as e:
        print(f"{folder.name}/library.txt: REJECTED, {e}")
        return None, [], 1
    proofs, bad, seen = [], 0, set()
    unread = sorted(path.name for path in folder.iterdir() if path.name != "library.txt" and not path.match("ring-*.txt"))
    if unread:
        print(f"{folder.name}: NOT READ, since the names are not of the form ring-NN.txt: {', '.join(unread)}")
    for path in sorted(folder.glob("ring-*.txt")):
        try:
            ring, blocks = split_blocks(path)
        except Rejected as e:
            print(f"{path.name}: REJECTED, {e}")
            bad += 1
            continue
        last = 0
        for lines in blocks:
            try:
                p = Proof(lines, library, configs)
                need(p.config.r == ring and p.config.index > last, "bad-format", "wrong file, or not in increasing order")
                need(p.config.index not in seen, "repeated-proof", f"configuration {p.config.index} has a proof already")
                last = p.config.index
                seen.add(last)
                proofs.append(p)
            except Rejected as e:
                bad += 1
                print(f"{path.name}, {lines[0][:80]}: REJECTED, {e}", flush=True)
        if not quiet:
            print(f"{path.name}: {len(blocks)} proofs read", flush=True)
    return library, proofs, bad


def table_text(rows) -> str:
    out = io.StringIO()
    w = csv.DictWriter(out, COLUMNS + OTHER, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


def main(args) -> int:
    if not __debug__:
        raise SystemExit("the evidence for a merge is tested by assert statements elsewhere: run without python -O")
    t0, configs = time.time(), parse()
    total = wrong = 0
    for folder in map(Path, args or [FOLDER]):
        library, proofs, bad = check_folder(folder, configs)
        total, wrong = total + len(proofs), wrong + bad
        if library is None:
            continue
        lines, comparisons, swaps = lemma_count(library, {s: {f"C{i}" for i in range(1, len(d.classes) + 1)} | {
            f"K{i}" for i in range(1, len(d.steps) + 1)} for s, d in library.shapes.items()})
        print(f"{folder.name}: library of {len(library.lemmas)} lemmas about {len(library.shapes)} shapes, {lines} lines ({swaps} swaps), "
              f"{comparisons} comparisons")
        rows = [row_of(p) for p in proofs]
        print(f"{folder.name}: {len(rows)} proofs, {sum(q['lines'] for q in rows)} lines, {sum(q['comparisons'] for q in rows)} comparisons")
        if not args:
            table = list(csv.DictReader(TABLE.read_text(encoding="utf-8").splitlines()))
            said = {q["index"]: q for q in table}
            twice = sorted({q["index"] for q in table if sum(q["index"] == o["index"] for o in table) > 1})
            differ = [q["index"] for q in rows if {k: said.get(str(q["index"]), {}).get(k) for k in COLUMNS} != {k: str(q[k]) for k in COLUMNS}]
            here = {str(q["index"]) for q in rows}
            gone = [i for i, q in said.items() if (q["stored"] == "repository") != (i in here)]
            print(f"{TABLE.name}: {len(rows) - len(differ)} of {len(rows)} rows agree with what was found now; WRONG {differ}, MISSING {gone}, TWICE {twice}; "
                  f"{len(said) - len(here)} further rows, and the columns {OTHER[0]} to {OTHER[-1]}, rest on files kept elsewhere and were not checked now")
            wrong += len(differ) + len(gone) + len(twice)
    print(f"{total} proofs accepted, {wrong} rejected or wrong, {time.time() - t0:.0f} s")
    return 0 if total and not wrong else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
