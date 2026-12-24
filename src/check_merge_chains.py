"""Check merge-and-chain certificates (results/merge_chains/ring-NN.txt).

Usage:
  python -m src.check_merge_chains                      the certificates in results/merge_chains/: every configuration of
                                                        ring size at most 11 must have one, and results/merge_chains.csv
                                                        must say about each certificate there, and about each
                                                        proof of L002, L003, L005 and L006, what is found now
  python -m src.check_merge_chains PATH ...             only these files, or the files ring-*.txt of these folders
  python -m src.check_merge_chains table [FOLDER ...]   results/merge_chains/ and these folders; writes results/merge_chains.csv

The last line says how many certificates were accepted and how many were rejected; the exit
code is 0 only if none was rejected and nothing is missing.

What a certificate shows. Let K be a configuration of ring size r, T a minimal
counterexample in which K appears, H = T without the vertices of K, and S the
set of ring colourings that the 4-colourings of H give the ring.

  1. No colouring in S extends into K: together the two would colour T.
  2. S is closed under Kempe changes: for a colouring in S and a division of the
     four colours into two pairs there is a non-crossing matching of the change
     edges such that every swap allowed by that matching leads to a colouring in S
     (the statement L002 and L001 call "consistent"; it is RSST's; a proof in this
     language is Theorem 1 of notes/draft-L007-merge-then-chains.md).
  3. S contains a colouring that the *reducer* allows. The reducer is
     - a merge: a partition of the ring positions that is safe in the sense of
       L004, Lemma C; allowed are the colourings constant on it (the proof of
       L004, Theorem B(c)); or
     - a contract in RSST's sense; allowed are the colourings that extend to the
       free completion of K with the edges of the contract collapsed (the proof
       of L004, Theorem B(b)).

So if every colouring the reducer allows can be shown to lie outside S, then K
does not appear in T. A certificate shows this by *settling* colourings:

  extension  a colouring that extends into K is outside S (by 1);
  step       if for one division into pairs EVERY non-crossing matching allows one of
             the swaps listed, and each of these swaps leads to a colouring settled
             earlier, then the colouring is outside S (by 2).

This module checks the finite part. It computes the list of colourings the reducer allows, and
looks itself for the extensions; it carries out every swap; and for every step it goes
through ALL non-crossing matchings of the change edges and sees that each allows a listed
swap (the general facts about windows and fans are used for the statistics only). The
three facts above are what the finite part is used with; they are not checked by
a program. Whether a configuration counts as done is decided in lemmas/.

The file. Lines that start with # and empty lines mean nothing. The first other line is
"ring 8". Then come the certificates, in the order of the configuration numbers. Each starts with

    configuration 3 merge 1~5 2~4 6~8          (ring vertices 1 and 5 are merged, 2 and 4, 6 and 8)   or
    configuration 4 contract 1-9 3-9 5-11      (the edges of the contract)

and goes on with one line for each step, in the order in which the steps are to be read:

    ababab ac 1-2 2-3+5-6 1-6                  colouring, split, swaps
    abcbacdc ad W7                             colouring, split, window: short for the swaps 7-8 1-8 1-4

The split is given by the pair that contains a: ad stands for the pairs ad | bc.
A ring colouring is a word in a, b, c, d: the colours of the ring vertices 1, ..., r,
up to renaming; the word uses a, b, c, d in order of first appearance. Ring edge i joins
ring vertices i and i+1, and edge r joins r and 1; a change edge has ends with colours
from different pairs of the split. The swap i-j, where i < j are change edges, exchanges
the two colours of each pair at the ring vertices i+1, ..., j. The swap i-j+k-l, where i < j < k < l
are change edges, does so at i+1, ..., j and at k+1, ..., l; and so on.
If there are 2m change edges, W7 (window) stands for the m swaps whose ends are neighbours among the
m+1 consecutive change edges that begin with 7, and F7 (fan) for the m swaps with one end 7 and the
other end the 1st, 3rd, 5th, ... change edge after 7. (Consecutive: around the ring, so the last change edge is
followed by the first.) This only saves space: the program writes these swaps out and tests them like all others.
The result of a swap must be the colouring of an earlier step or extend into K. Results and
extensions are not written down, because the program computes them.

Taken from the rest of the repository, and trusted: the reader of the data file
(src.rsst_format), the Lemma C test `partition_is_safe`, and the test
`contract_problems` of RSST's conditions on a contract. All else is written here
from the definitions, separately from the search (src/merge_chain_search.cpp).
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
import time
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from .reducibility import contract_problems
from .rsst_format import Config, parse
from .stage3_small_identities import partition_is_safe

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "merge_chains"
MAX_RING = 11                          # every configuration up to this ring size must have a certificate in FOLDER
MAX_LINES = 500                        # of higher rings, FOLDER has the certificates with at most this many lines
TABLE = ROOT / "results" / "merge_chains.csv"
COLOURS = "abcd"
SPLITS = ("ab|cd", "ac|bd", "ad|bc")


class Rejected(Exception):
    """The certificate is wrong. `reason` is a fixed short name, the message says where."""

    def __init__(self, reason: str, message: str):
        super().__init__(f"{reason}: {message}")
        self.reason = reason


def need(condition, reason: str, message: str) -> None:
    if not condition:
        raise Rejected(reason, message)


# --------------------------------------------------------------------------
# words
# --------------------------------------------------------------------------

def standard(word) -> str:
    """Rename the colours so that a, b, c, d appear in this order."""
    seen: list[str] = []
    out = ""
    for x in word:
        if x not in seen:
            seen.append(x)
        out += COLOURS[seen.index(x)]
    return out


def check_ring_word(word, r: int, where: str) -> None:
    need(isinstance(word, str) and len(word) == r and set(word) <= set(COLOURS), "bad-colouring",
         f"{where}: {word!r} is not a word of length {r} in a, b, c, d")
    need(all(word[i] != word[(i + 1) % r] for i in range(r)), "bad-colouring",
         f"{where}: {word} gives two ring neighbours one colour")
    need(standard(word) == word, "bad-colouring", f"{where}: {word} is not in standard form")


# --------------------------------------------------------------------------
# the file format
# --------------------------------------------------------------------------
# A certificate in memory: dict(configuration, merge or contract: list of lists of vertices,
# steps: list of (colouring, split, swaps)); a swap is a tuple of 2, 4, ... change edges.

NUMBER = "[1-9][0-9]*"
HEAD = re.compile(f"configuration ({NUMBER}) (?:merge((?: {NUMBER}(?:~{NUMBER})+)+)|contract((?: {NUMBER}-{NUMBER})+))")
STEP = re.compile(f"([abcd]+) (ab|ac|ad)((?: [WF]{NUMBER}| {NUMBER}-{NUMBER}(?:\\+{NUMBER}-{NUMBER})*)+)")


def change_edges(word: str, split: str) -> list[int]:
    one = split.split("|")[0]
    r = len(word)
    return [i for i in range(1, r + 1) if (word[i - 1] in one) != (word[i % r] in one)]


def window_or_fan(kind: str, change: list[int], start: int) -> list[tuple[int, int]]:
    """The swaps of a window (kind W) or a fan (kind F) that begins with the change edge number `start` (from 0)."""
    n = len(change)
    around = [change[(start + t) % n] for t in range(n)]
    pairs = zip(around, around[1:n // 2 + 1]) if kind == "W" else ((around[0], x) for x in around[1::2])
    return [(min(q), max(q)) for q in pairs]


def swap_text(swap) -> str:
    return "+".join(f"{i}-{j}" for i, j in zip(swap[::2], swap[1::2]))


def reducer_text(cert) -> str:
    if "merge" in cert:
        return "merge " + " ".join("~".join(map(str, b)) for b in cert["merge"])
    return "contract " + " ".join("-".join(map(str, e)) for e in cert["contract"])


def family_text(word: str, split: str, swaps) -> str:
    """The swaps of a step, a window or a fan in the short form."""
    change = change_edges(word, split)
    for kind in "WF":
        for start, edge in enumerate(change):
            if set(window_or_fan(kind, change, start)) == set(swaps):
                return f"{kind}{edge}"
    return " ".join(map(swap_text, swaps))


def certificate_text(cert) -> str:
    lines = [f"configuration {cert['configuration']} {reducer_text(cert)}"]
    lines += [f"{word} {split[:2]} {family_text(word, split, swaps)}" for word, split, swaps in cert["steps"]]
    return "\n".join(lines) + "\n"


def fingerprint(cert) -> str:
    """Names a certificate in the table: the first 12 hexadecimal digits of the SHA-256 of its lines."""
    return hashlib.sha256(certificate_text(cert).encode("ascii")).hexdigest()[:12]


def certificate_of_lines(lines) -> dict:
    """The certificate written in these lines; every line must have exactly the form described above."""
    head = HEAD.fullmatch(lines[0])
    need(head, "bad-format", f"first line {lines[0]!r}"[:200])
    index, merge, contract = head.groups()
    cert = dict(configuration=int(index), steps=[])
    if merge:
        cert["merge"] = [list(map(int, b.split("~"))) for b in merge.split()]
    else:
        cert["contract"] = [list(map(int, e.split("-"))) for e in contract.split()]
    for number, line in enumerate(lines[1:], 1):
        found = STEP.fullmatch(line)
        need(found, "bad-format", f"step {number}: {line!r}"[:200])
        word, pair, family = found.groups()
        split = next(s for s in SPLITS if s.startswith(pair))
        change = change_edges(word, split)
        swaps = []
        for x in family.split():
            if x[0] in "WF":
                need(int(x[1:]) in change, "bad-swap", f"step {number}: {x}, but the change edges are {change}")
                swaps += window_or_fan(x[0], change, change.index(int(x[1:])))
            else:
                swaps.append(tuple(map(int, re.split("[-+]", x))))
        cert["steps"].append((word, split, swaps))
    return cert


def read(path: Path) -> tuple[int, list[list[str]]]:
    """(ring size, the lines of each certificate) of one file."""
    ring, blocks = None, []
    for line in path.read_text(encoding="utf-8").split("\n"):
        if not line or line[0] == "#":
            continue
        if ring is None:
            need(re.fullmatch(f"ring {NUMBER}", line), "bad-format", f"{path.name}: the first line should give the ring size")
            ring = int(line.split()[1])
        elif line.startswith("configuration"):
            blocks.append([line])
        else:
            need(blocks, "bad-format", f"{path.name}: {line!r} stands before the first certificate"[:200])
            blocks[-1].append(line)
    need(ring is not None, "bad-format", f"{path.name}: no ring size")
    return ring, blocks


def load(index: int, folder: Path = FOLDER) -> dict:
    """The certificate of one configuration from the files of a folder."""
    for path in sorted(folder.glob("ring-*.txt")):
        for lines in read(path)[1]:
            if lines[0].split()[1:2] == [str(index)]:
                return certificate_of_lines(lines)
    raise KeyError(f"no certificate for configuration {index}")


# --------------------------------------------------------------------------
# reducers
# --------------------------------------------------------------------------

def check_merge(c: Config, blocks) -> None:
    need(blocks and all(len(b) > 1 for b in blocks), "bad-merge", "a merge is a list of blocks of at least two ring vertices")
    everything = [v for b in blocks for v in b]
    need(all(1 <= v <= c.r for v in everything), "bad-merge", "not a ring vertex")
    need(len(set(everything)) == len(everything), "bad-merge", "a ring vertex occurs twice")
    need(blocks == sorted(sorted(b) for b in blocks), "bad-format", "blocks and their vertices should be in increasing order")
    for one, two in combinations(blocks, 2):
        for i, j in combinations(sorted(one), 2):
            need(len({i < v < j for v in two}) == 1, "crossing-merge", f"blocks {one} and {two} cross")
    tau = tuple(tuple(sorted(v - 1 for v in b)) for b in blocks)
    need(partition_is_safe(c, tau), "unsafe-merge", f"{blocks} does not pass the test of Lemma C")


def allowed_by_merge(r: int, blocks) -> set[str]:
    """All standard words constant on the blocks, written down letter by letter."""
    first = {v: min(b) for b in blocks for v in b}
    words = [""]
    for v in range(1, r + 1):
        grown = []
        for w in words:
            new = COLOURS[:min(4, len(set(w)) + 1)]
            if first.get(v, v) < v:
                new = w[first[v] - 1]
            grown += [w + x for x in new if not w or x != w[-1]]
        words = grown
    return {w for w in words if w[0] != w[-1]}


def check_contract(c: Config, edges) -> list[tuple[int, int]]:
    need(isinstance(edges, list) and all(isinstance(e, list) and len(e) == 2 for e in edges), "bad-contract",
         "a contract is a list of edges")
    need(all(1 <= v <= c.n for e in edges for v in e), "bad-contract", "not a vertex")
    need(edges == sorted(sorted(e) for e in edges), "bad-format", "edges and their ends should be in increasing order")
    X = [tuple(e) for e in edges]
    problems = contract_problems(c.n, c.r, c.adj, X)
    need(not problems, "bad-contract", "; ".join(problems))
    return X


def contracted_colourings(c: Config, X) -> set[str]:
    """All 4-colourings, up to renaming, of the free completion with the edges of X
    collapsed: words of length n (one letter per vertex of the free completion) with
    equal letters at the ends of an edge of X and different letters at the ends of
    every other edge."""
    same = {frozenset(e) for e in X}
    group = {v: {v} for v in range(1, c.n + 1)}
    for x, y in X:
        joined = group[x] | group[y]
        for v in joined:
            group[v] = joined
    differ = {v: {w for w in c.adj[v] if frozenset((v, w)) not in same} for v in range(1, c.n + 1)}
    if any(w in group[v] for v in group for w in differ[v]):
        return set()                                       # a loop: no colouring at all
    words = [""]
    for v in range(1, c.n + 1):
        grown = []
        for w in words:
            for x in COLOURS[:min(4, len(set(w)) + 1)]:
                if all(w[u - 1] == x for u in group[v] if u < v) and all(w[u - 1] != x for u in differ[v] if u < v):
                    grown.append(w + x)
        words = grown
    return set(words)


# --------------------------------------------------------------------------
# Kempe steps
# --------------------------------------------------------------------------

def bracket_words(m: int) -> set[str]:
    """All balanced words of m brackets."""
    words = {("", 0)}
    for _ in range(m):
        words = {(w + ch, h + d) for w, h in words for ch, d in (("(", 1), (")", -1)) if h + d >= 0}
    return {w for w, h in words if h == 0}


def chords(word: str) -> list[tuple[int, int]]:
    out, open_ = [], []
    for i, ch in enumerate(word):
        if ch == "(":
            open_.append(i)
        else:
            out.append((open_.pop(), i))
    return out


@lru_cache(maxsize=None)
def matchings(n: int) -> list[list[int]]:
    """Every non-crossing matching of n change edges, given by its blocks. The change edges 0, ..., n-1
    cut the ring into n arcs; arc x ends at edge x. Two arcs are in one block if no chord separates
    them. A block is written as a number whose binary digit x says whether arc x is in it."""
    out = []
    for word in sorted(bracket_words(n)):
        cuts = chords(word)
        blocks: dict[tuple, int] = {}
        for x in range(n):                                 # the chord (e, f) separates the arcs e+1, ..., f from the rest
            region = tuple(e < x <= f for e, f in cuts)
            blocks[region] = blocks.get(region, 0) | 1 << x
        out.append(list(blocks.values()))
    return out


def allows(blocks, arcs: int) -> bool:
    """Is this set of arcs a union of blocks?"""
    return all(b & arcs in (0, b) for b in blocks)


@lru_cache(maxsize=None)
def judge(n: int, family: tuple[int, ...]) -> tuple[int | None, int | None]:
    """(a matching that allows no swap of the family, a swap that no matching allows), each None if there is none."""
    every = matchings(n)
    stuck = next((k for k, blocks in enumerate(every) if not any(allows(blocks, arcs) for arcs in family)), None)
    idle = next((k for k, arcs in enumerate(family) if not any(allows(blocks, arcs) for blocks in every)), None)
    return stuck, idle


def shape(n: int, family) -> str:
    """How a reader sees that a family (swaps given by the numbers 0, ..., n-1 of their end edges) is sufficient:
    'window' if it has all n/2 pairs of neighbours among n/2 + 1 consecutive change edges, 'fan' if it has one change
    edge with all n/2 edges at odd distance, otherwise 'list' (compare with the list of matchings)."""
    pairs = {frozenset(d) for d in family if len(d) == 2}
    if any(all(frozenset(((x + t) % n, (x + t + 1) % n)) in pairs for t in range(n // 2)) for x in range(n)):
        return "window"
    if any(all(frozenset((x, (x + t) % n)) in pairs for t in range(1, n, 2)) for x in range(n)):
        return "fan"
    return "list"


def swapped_vertices(swap) -> list[int]:
    return [v for i, j in zip(swap[::2], swap[1::2]) for v in range(i + 1, j + 1)]


def result(word: str, split: str, swap) -> str:
    """The colouring after the swap, renamed."""
    other = {p[i]: p[1 - i] for p in split.split("|") for i in (0, 1)}
    at = set(swapped_vertices(swap))
    return standard([other[x] if v in at else x for v, x in enumerate(word, 1)])


def check_step(step, r: int, settled, number: int = 1) -> tuple[str, list[str]]:
    """One step; returns (shape of its family, results of its swaps). `settled(word)`: may this colouring be used?"""
    word, split, swaps = step
    where = f"step {number}"
    check_ring_word(word, r, where)
    where += f" ({word}, {split})"
    need(split in SPLITS, "bad-split", where)
    change = change_edges(word, split)
    n = len(change)
    need(n, "bad-split", f"{where}: no change edges")
    need(len(set(swaps)) == len(swaps), "repeated-swap", f"{where}: a swap is listed twice")
    number_of = {e: x for x, e in enumerate(change)}
    # the arcs as sets of ring vertices: arc x goes from the edge before change[x] to change[x]
    arcs = [{v for v in range(1, r + 1) if min((e for e in change if e >= v), default=change[0]) == e_end} for e_end in change]
    family, results = [], []
    for swap in swaps:
        name = f"{where}: swap {swap_text(swap)}"
        need(len(swap) > 1 and len(swap) % 2 == 0 and all(a < b for a, b in zip(swap, swap[1:])), "bad-swap",
             f"{name}: the ends should increase")
        need(all(e in number_of for e in swap), "bad-swap", f"{name}: the change edges are {change}")
        need(len(swap) < n, "renaming", f"{name}: a swap ending at all change edges only renames the colours")
        at = set(swapped_vertices(swap))
        need(all(not at & arc or arc <= at for arc in arcs), "bad-swap", f"{name}: cuts an arc")
        family.append(sum(1 << x for x, arc in enumerate(arcs) if arc <= at))
        after = result(word, split, swap)
        need(settled(after), "not-settled-earlier", f"{name} gives {after}, which does not extend and has no earlier step")
        results.append(after)
    stuck, idle = judge(n, tuple(family))
    need(idle is None, "idle-swap", f"{where}: no matching allows " + ("" if idle is None else swap_text(swaps[idle])))
    need(stuck is None, "insufficient-family", f"{where}: a matching of the change edges {change} allows none of the swaps: "
         + ("" if stuck is None else str([(change[a], change[b]) for a, b in chords(sorted(bracket_words(n))[stuck])])))
    return shape(n, [[number_of[e] for e in swap] for swap in swaps]), results


# --------------------------------------------------------------------------
# a whole certificate
# --------------------------------------------------------------------------

def extender(c: Config):
    """A function: ring colouring -> colours of the vertices r+1, ..., n of K that extend it, or None."""
    r = c.r
    order, rest = [], set(range(r + 1, c.n + 1))
    while rest:                                            # next: the vertex with most neighbours coloured before
        v = max(rest, key=lambda v: (sum(w <= r or w in order for w in c.adj[v]), -v))
        order.append(v)
        rest.remove(v)
    known: dict[str, str | None] = {}

    def extend(word: str) -> str | None:
        if word not in known:
            colour = dict(enumerate(word, 1))

            def fill(k: int) -> bool:
                if k == len(order):
                    return True
                v = order[k]
                used = {colour.get(w) for w in c.adj[v]}
                for x in COLOURS:
                    if x not in used:
                        colour[v] = x
                        if fill(k + 1):
                            return True
                        del colour[v]
                return False
            known[word] = None
            if fill(0):
                need(all(colour[v] != colour[w] for v in range(r + 1, c.n + 1) for w in c.adj[v]), "wrong-extension", word)
                known[word] = "".join(colour[v] for v in range(r + 1, c.n + 1))
        return known[word]
    return extend


def check(cert, configs=None) -> dict:
    """Raises Rejected if anything is wrong; otherwise returns the counts, the allowed colourings and
    the extensions used (in the order in which they are first needed: allowed ones first)."""
    configs = configs or parse()
    index = cert["configuration"]
    need(1 <= index <= len(configs), "bad-configuration", f"{index}")
    c = configs[index - 1]
    need(c.index == index, "bad-configuration", f"{index}")
    enumeration = 0
    if "merge" in cert:
        check_merge(c, cert["merge"])
        allowed = allowed_by_merge(c.r, cert["merge"])
    else:
        full = contracted_colourings(c, check_contract(c, cert["contract"]))
        enumeration = len(full)
        allowed = {w[:c.r] for w in full}                  # ring first, so the ring part is in standard form

    extend = extender(c)
    done: set[str] = set()
    used: dict[str, str] = {}

    def settled(word: str) -> bool:
        if word in done:
            return True
        inner = extend(word)
        if inner is None:
            return False
        used[word] = inner
        return True

    steps = [step[0] for step in cert["steps"]]
    for number, word in enumerate(steps, 1):
        check_ring_word(word, c.r, f"step {number}")
    for w in sorted(allowed - set(steps)):
        need(settled(w), "missing-target", f"allowed by the reducer, but there is no step for it and it does not extend: {w}")
    shapes, swaps = dict(window=0, fan=0, list=0), 0
    for number, step in enumerate(cert["steps"], 1):
        need(step[0] not in done, "repeated-step", f"step {number}: {step[0]} was settled before")
        need(extend(step[0]) is None, "needless-step", f"step {number}: {step[0]} extends")
        kind, results = check_step(step, c.r, settled, number)
        shapes[kind] += 1
        swaps += len(results)
        done.add(step[0])
    return dict(index=index, ring=c.r, allowed=allowed, extensions=used, extension_lines=len(used), steps=len(steps),
                swap_lines=swaps, shapes=shapes, contracted_colourings=enumeration)


# --------------------------------------------------------------------------
# line counts, for the table
# --------------------------------------------------------------------------
# The rule, the same for every proof: a line is one statement a reader has to check.
#   extension line   one colouring with its colours in K: the allowed colourings that extend, and
#                    the other colourings that extend and are the result of a swap
#   swap line        one swap of one step
#   justification    for a merge: one line per pair of merged ring vertices (L005 and L006
#                    print them so), and one more for each extra circuit quoted inside such a
#                    line (the square brackets of L005 and L006);
#                    for a contract: one line per edge (it is not a ring edge, and neither of
#                    its triangles has another edge of the contract), one for the triad if there
#                    are four edges, and one per colouring of the contracted free completion,
#                    the table from which the reader sees which ring colourings are allowed.
# Not counted: seeing that the family of a step is sufficient. That is one look for a window or a fan;
# `list_steps` counts the steps for which the family has to be compared with a list of matchings.

def justification(c: Config, cert, contracted: int) -> tuple[int, int]:
    """(lines for the pairs, or for the edges and the triad; further lines)"""
    if "contract" in cert:
        k = len(cert["contract"])
        return k + (k == 4), contracted
    from .lemma_identities import safety, verify_safety
    if not __debug__:
        raise SystemExit("verify_safety works by assert statements: run without python -O")
    evidence = safety(c, cert["merge"])
    verify_safety(c, cert["merge"], evidence)
    return len(evidence), count_nested(evidence)


def count_nested(evidence) -> int:
    """Circuits quoted inside the evidence for another pair (rule C3 inside C4)."""
    def inside(x) -> int:
        if isinstance(x, dict):
            return (x.get("rule") == "C3") + sum(inside(y) for y in x.values())
        return sum(inside(y) for y in x) if isinstance(x, (list, tuple)) else 0
    return sum(inside(item["evidence"]) for item in evidence if item.get("evidence"))


def lemma_rows(configs) -> list[dict]:
    """The hand-readable proofs of L002, L003, L005 and L006 on the same scale, from their certificates."""
    rows = []
    for path in sorted((ROOT / "lemmas" / "certificates").glob("L00[2356]-config-*.json")):
        cert = json.loads(path.read_text(encoding="utf-8"))
        lemma = path.name[:4]
        row = dict(proof=lemma, steps=0, swap_lines=0, list_steps="", other_lines=0, justification_pairs=0,
                   justification_further=0, checker="not run: own checker, see the lemma")
        if lemma in ("L002", "L003"):
            row.update(index=cert["index"], ring=cert["ring"], reducer="none", allowed="",
                       extension_lines=len(cert["extendable"]), steps=len(cert["steps"]),
                       swap_lines=sum(len({tuple(x["swap"]) for x in s["lines"]}) for s in cert["steps"]),
                       other_lines=len(cert["symmetries"]) - 1 + sum(len(s["images"]) for s in cert["steps"]))
        else:
            c = configs[cert["configuration"] - 1]
            row.update(index=c.index, ring=c.r, reducer=reducer_text(cert), justification_pairs=len(cert["safety"]),
                       allowed=len(allowed_by_merge(c.r, cert["merge"])), justification_further=count_nested(cert["safety"]),
                       extension_lines=len(cert["extensions"]))
            if lemma == "L005":
                row["other_lines"] = identity_lines(c.r, cert["entries"])
        rows.append(finish(row))
    return rows


def identity_lines(r: int, entries) -> int:
    """Lines of the table of L005: the non-crossing partitions on which some colouring with an entry is constant."""
    from .counting import proper_noncrossing
    return sum(1 for tau in proper_noncrossing(r)
               if any(all(len({w[v] for v in b}) == 1 for b in tau) for w in entries))


def finish(row) -> dict:
    row["justification_lines"] = row["justification_pairs"] + row["justification_further"]
    row["total"] = row["extension_lines"] + row["swap_lines"] + row["other_lines"]
    row["total_with_justification"] = row["total"] + row["justification_lines"]
    return row


def row_of(c: Config, cert, found, stored: str) -> dict:
    pairs, further = justification(c, cert, found["contracted_colourings"])
    return finish(dict(index=c.index, ring=c.r, proof="merge-chains", reducer=reducer_text(cert), allowed=len(found["allowed"]),
                       extension_lines=found["extension_lines"], steps=found["steps"], swap_lines=found["swap_lines"],
                       list_steps=found["shapes"]["list"], other_lines=0, justification_pairs=pairs,
                       justification_further=further, checker="accepted", stored=stored, fingerprint=fingerprint(cert)))


COLUMNS = ["index", "ring", "proof", "reducer", "allowed", "extension_lines", "steps", "swap_lines", "list_steps",
           "other_lines", "justification_pairs", "justification_further", "justification_lines", "total",
           "total_with_justification", "checker", "stored", "fingerprint"]


def table_text(rows) -> str:
    import io
    f = io.StringIO()
    w = csv.DictWriter(f, COLUMNS, lineterminator="\n", restval="", extrasaction="raise")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


def check_files(files, configs, quiet: bool = False) -> tuple[list[dict], int]:
    """(rows of the accepted certificates, number of certificates or files rejected)"""
    rows, bad, seen = [], 0, set()
    for path in files:
        try:
            ring, blocks = read(path)
            need(path.name == f"ring-{ring:02d}.txt" or path.parent != FOLDER, "bad-format", f"{path.name} is for ring {ring}")
        except (Rejected, UnicodeDecodeError, OSError) as e:
            bad += 1
            print(f"{path}: REJECTED, {e}")
            continue
        before = 0
        for lines in blocks:
            try:
                cert = certificate_of_lines(lines)
                index = cert["configuration"]
                need(index not in seen, "repeated-configuration", f"{index} has two certificates")
                need(index > before, "bad-format", "the configurations should be in increasing order")
                found = check(cert, configs)
                need(found["ring"] == ring, "bad-configuration", f"the ring size of {index} is {found['ring']}, not {ring}")
                before = index
                seen.add(index)
                rows.append(row_of(configs[index - 1], cert, found,
                                   "repository" if path.parent == FOLDER else "separate file"))
            except Rejected as e:
                bad += 1
                print(f"{path.name}, {lines[0][:80]}: REJECTED, {e}", flush=True)
                continue
            if not quiet:
                q = rows[-1]
                print(f"{index}: accepted, ring {ring}, {q['allowed']} allowed, {q['extension_lines']} extensions, {q['steps']} steps "
                      f"with {q['swap_lines']} swaps, {q['total']} lines, {q['total_with_justification']} with justification", flush=True)
    return rows, bad


def main(args) -> int:
    t0 = time.time()
    table = args[:1] == ["table"]
    everything = table or not args
    files = sorted(FOLDER.glob("ring-*.txt")) if everything else []
    for a in map(Path, args[table:]):
        files += sorted(a.glob("ring-*.txt")) if a.is_dir() else [a]
    files = [p.resolve() for p in files]
    configs = parse()
    rows, bad = check_files(files, configs)
    fine = not bad and rows
    if everything:
        here = {q["index"] for q in rows if q["stored"] == "repository"}
        wanted = [c.index for c in configs if c.r <= MAX_RING]
        missing = [i for i in wanted if i not in here]
        print(f"configurations of ring size at most {MAX_RING}: {len(wanted) - len(missing)} of {len(wanted)} have a certificate"
              + (f"; MISSING {missing}" if missing else ""))
        fine = fine and not missing
        rows.sort(key=lambda q: (q["ring"], q["index"]))
    if table and bad:
        print("no table written, because a certificate was rejected")
    elif table:
        TABLE.write_text(table_text(rows + lemma_rows(configs)), encoding="utf-8", newline="\n")
        print("written", TABLE.name)
    elif everything:
        old = list(csv.DictReader(TABLE.read_text(encoding="utf-8").splitlines())) if TABLE.exists() else []
        said = {q["index"]: q for q in old if q["proof"] == "merge-chains"}
        wrong = [q["index"] for q in rows if said.get(str(q["index"])) != {k: str(q[k]) for k in COLUMNS}]
        gone = [int(i) for i, q in said.items() if q["stored"] == "repository" and int(i) not in here]
        elsewhere = sum(q["stored"] != "repository" for q in said.values())
        print(f"{TABLE.name}: {len(rows) - len(wrong)} of {len(rows)} rows agree with what was found now"
              + (f"; WRONG {wrong}" if wrong else "") + (f"; NOT IN THE REPOSITORY {gone}" if gone else "")
              + f"; {elsewhere} further rows are about certificates kept elsewhere and were not checked now")
        fine = fine and not wrong and not gone
        now = list(csv.DictReader(table_text(lemma_rows(configs)).splitlines()))
        there = [q for q in old if q["proof"] != "merge-chains"]
        differ = [f"{q['proof']} {q['index']}" for q in there if q not in now] + [
            f"{q['proof']} {q['index']} (missing)" for q in now if q not in there]
        print(f"{TABLE.name}: rows of the lemmas, {len(there)} there and {len(now)} expected: "
              + (f"WRONG {differ}" if differ else "all agree" if there == now else "WRONG order or repetition"))
        fine = fine and there == now
    print(f"{len(rows)} certificates accepted, {bad} rejected, {time.time() - t0:.0f} s")
    return 0 if fine else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
