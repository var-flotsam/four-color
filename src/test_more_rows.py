"""Second ways and damage tests for the draft L022 (more rows of fives).  src/check_more_rows.py is the first way.

Usage:
  python -m src.test_more_rows [rmax]        rmax: largest ring size for the full test of the words, default 17 (19 takes several minutes)

The exit code is 0 only if all is right.  From src/check_more_rows.py come the reading of the files, the lists of neighbours for a given
m, the results without a size and the parts that the damage tests are about.  Patterns, arcs, swaps, "extends" and the test of the drawing
are made here in another way, or taken from src/test_row_families.py.
  1 words    For every ring size up to rmax the configuration itself is taken.  Every word that the reducer allows extends or is a word of
             a lemma.  For every word of every lemma and EVERY pattern of its split some line applies, and every line that applies leads to
             a word that extends (all colours are tried on the whole configuration) or to a word of an earlier lemma.  For larger rings
             the same with words chosen at random, all patterns.
  2 rows     The Row Lemma: words that E, E*, H, R or R' says to extend are tried on the configuration; and the lists of Theorem 1 for the wheels.
  3 merges   The free completions pass `validate`, the merges `partition_is_safe` (Lemma C of L004), and blocks, added edges and the new
             vertex are drawn one after the other into the regions of the disc.
  4 numbers  The crossing test with every number of labels of the other type from 1 to n + 5, for a lemma with n lines (the draft says why
             n + 3 is enough).
  5 damage   False changes of the files, of the lemmas and of the draft are refused.
src/test_hub_label.py uses the functions of 1, 3 and 5 for the draft L024; `A` is then src/check_hub_label.py.
"""
from __future__ import annotations

import itertools
import random
import re
import sys
import time

from src import check_more_rows as C
from src import test_row_families as T
from src.check_more_rows import Rejected, need
from src.rsst_format import Config, validate
from src.stage3_small_identities import partition_is_safe

RMAX = 17
BIG = 21                  # rings above rmax, up to this size, with words chosen at random
SAMPLE = 20               # so many words for each file and size
FILES, LEMMAS, SPOTS = 40, 60, 10


class Whole(T.Whole):
    """the configuration for one m, and which words extend to it (tried as in src/test_row_families.py)"""

    def __init__(self, d, m):
        self.adj, self.r = C.build(d, m)
        self.order = ["h"]
        while len(self.order) < len(self.adj):
            rest = [v for v in self.adj if v not in self.order]
            self.order.append(max(rest, key=lambda v: sum(isinstance(x, int) or x in self.order for x in self.adj[v])))
        self.back = [([x - 1 for x in self.adj[v] if isinstance(x, int)], [self.order.index(x) for x in self.adj[v] if x in self.order[:i]])
                     for i, v in enumerate(self.order)]
        self.known: dict = {}


def allowed_words(d, m):
    """all words that the reducer allows, up to a renaming of the colours"""
    r = d["s"] + 2 * m
    head = {x: min(b) for b in C.blocks_of(d, m) for x in b}
    new = [r if x == "r" else x for x in d["new"]]

    def go(w):
        i = len(w) + 1
        if i > r:
            if w[0] != w[-1] and all(w[x - 1] != w[y - 1] for x, y in d["edges"]) and len({w[x - 1] for x in new}) < 4:
                yield w
            return
        for x in "abcd"[:len(set(w)) + 1]:
            if (not w or x != w[-1]) and (head.get(i, i) == i or x == w[head[i] - 1]):
                yield from go(w + x)
    return go("")


def check_words(d, m, lemmas=None, rng=None, sample=None) -> tuple:
    """the test 1 for one configuration; with `lemmas` only these; with `sample` so many words of lemmas chosen at random"""
    X, s, r = Whole(d, m), d["s"], d["s"] + 2 * m
    first: dict = {}
    for L in d["lemmas"]:
        for w in T.words(L["front"], L["labels"], m):
            first.setdefault(T.normal(w), L["n"])
    allowed = left = pairs = 0
    if lemmas is None and sample is None:
        for w in allowed_words(d, m):
            allowed += 1
            if not X.extends(w):
                left += 1
                need(T.normal(w) in first, "words", d["key"], m, "allowed, does not extend, in no lemma:", w)
    todo = [(L, w) for L in (d["lemmas"] if lemmas is None else lemmas) for w in T.words(L["front"], L["labels"], m)]
    if sample is not None:
        todo = rng.sample(todo, min(sample, len(todo)))
    for L, w in todo:
        pair = C.SPLITS[L["split"]][0]
        cuts = [i for i in range(r) if (w[i] in pair) != (w[i - 1] in pair)]
        need(cuts, "words", "only one arc", w)
        of, arc = [0] * r, len(cuts) - 1                          # the number of the arc of every ring vertex
        for i in range(r):
            if i in cuts:
                arc = cuts.index(i)
            of[i] = arc
        row = {of[i] for i in range(s + 1, r, 2)} - {of[s - 1], of[r - 1]}
        labels = [of[i] for i in range(s, r, 2) if w[i] not in pair]
        where = lambda y: {of[r - 1 if L["arcs"][y][0] == "r" else L["arcs"][y][0] - 1]}
        lines = []
        for li in L["lines"]:
            ops = set().union(*(where(q) for q in li["swap"]))
            no = set(row) if any(of[i] in ops and w[i] in pair for i in range(r)) else set()
            for y in li["avoid"]:
                no |= where(y) if isinstance(y, int) else set(labels) if y == "any label" else set(labels[:1]) if y == "L₁" else set(labels[-1:])
            lines.append((ops, no))
        ends = {of[r - 1], of[s - 1]} if d["draft"] != "L022" and labels else ()        # L024, section 2: never both, if there is such a label
        seen: dict = {}
        other = "".join(x for x in "abcd" if x not in pair)
        turn = str.maketrans(pair + other, pair[::-1] + other[::-1])
        for P in T.patterns(len(cuts) // 2):
            pairs += 1
            some = False
            for ops, no in lines:
                got = {P[a] for a in ops}
                block = frozenset(a for a in range(len(cuts)) if P[a] in got)
                if block & no or ends and ends <= block:
                    continue
                some = True
                if block not in seen:
                    v = "".join(x.translate(turn) if of[i] in block else x for i, x in enumerate(w))
                    seen[block] = X.extends(v) or first.get(T.normal(v), 10 ** 9) < L["n"]
                need(seen[block], "words", d["key"], m, "lemma", L["n"], "a swap leads nowhere:", w, P, block)
            need(some, "words", d["key"], m, "lemma", L["n"], "no line applies:", w, P)
    return allowed, left, pairs


def check_row_lemma(d, m, rng, fronts=60) -> dict:
    """the Row Lemma against trying, for a random choice of fronts and every row of labels"""
    X, F, s = Whole(d, m), C.Family(d), d["s"]
    n = dict.fromkeys(("E", "E*", "H", "R", "R′"), 0)

    def right(case, w):
        n[case] += 1
        need(all(x != y for x, y in zip(w, w[1:] + w[0])) and X.extends(w), "Row Lemma", case, d["key"], w)
    for _ in range(fronts):
        w = rng.choice("bcd")
        while len(w) < s - 1:
            w += rng.choice([x for x in "abcd" if x != w[-1]])
        if w[-1] == "a":
            continue
        f = w + "a"
        for t in itertools.product("bcd", repeat=m):
            if res := F.row(f, "".join(sorted(set(t)))):
                right(re.match(r"[EH]\*?", res)[0], f + "".join(x + "a" for x in t))
            for e in "bcd":
                q = next((i for i, x in enumerate(t) if x != e), None)
                if q is None:
                    continue
                if e != w[-1] and e != t[0] and q == 0 or e != w[-1] and q:                  # R: e at s, s + 2, .., up to the first other label
                    if F.beginning(w + e, t[q]):
                        right("R", w + e + ("a" + e) * q + "".join(x + "a" for x in t[q:]))
                q = max(i for i, x in enumerate(t) if x != e)
                if e != w[0] and F.ending(f, e, t[q]):                                       # R′: e at r, r − 2, .., back to the last other label
                    v = f + "".join(x + "a" for x in t[:q]) + t[q] + e + ("a" + e) * (m - 1 - q)
                    right("R′", v)
    return n


def check_wheels(fams, rng) -> int:
    """the list argument of Theorem 1: the reducer leaves every vertex of the rim a list of two colours, and an even rim has a colouring"""
    n = 0
    for k in C.WHEELS:
        d = fams[k]
        for m in range(d["m0"], d["m0"] + 3):
            X = Whole(d, m)
            rim = X.adj["h"]
            need(all(sum(x not in rim and x != "h" and x not in C.blocks_of(d, m)[0] for x in X.adj[v]) == 1 for v in rim), "wheel", k, "lists")
            for w in allowed_words(d, m):
                n += 1
                same = len(set(w)) == 2
                need(X.extends(w) == (len(rim) % 2 == 0 or not same), "wheel", k, m, w)
    return n


def as_config(d, m) -> Config:
    adj, r = C.build(d, m)
    no = {v: r + 1 + i for i, v in enumerate(adj)}
    num = lambda l: [no.get(x, x) for x in l]
    ring = C.ring_rows(adj, r)
    rows = [[]] + [num(ring[i]) for i in range(1, r + 1)] + [num(l) for l in adj.values()]
    c = Config(0, f"{d['key']} {m}", len(rows) - 1, r, 0, 0, [], rows, [0] * (len(rows) - 1))
    c.coords = []
    faults = validate(c)
    need(not faults, "configuration", d["key"], m, faults[:2])
    return c


def draw(r, blocks, edges, new) -> bool:
    """The disc is cut up step by step.  A region is the cyclic list of the ring vertices on its border.  A block of three or more takes
    a polygon out of one region, two vertices a line; every piece has to lie in one region."""
    regions = [tuple(range(1, r + 1))]
    for shape in [sorted(b) for b in blocks] + [sorted(e) for e in edges]:
        home = [g for g in regions if set(shape) <= set(g)]
        if not home:
            return False
        g = home[0]
        regions.remove(g)
        at = sorted(g.index(x) for x in shape)
        for a, b in zip(at, at[1:] + at[:1]):
            regions.append(g[a:b + 1] if a < b else g[a:] + g[:b + 1])
    return any(set(new) <= set(g) for g in regions)


# --------------------------------------------------------------------------
# damage
# --------------------------------------------------------------------------
def refused(f, *args) -> bool:
    try:
        f(*args)
    except (Rejected, ValueError, IndexError, KeyError, StopIteration, AttributeError, TypeError):
        return True
    return False


def lemma_alone(F, L) -> None:
    for li in L["lines"]:
        for O in L["labels"]:
            for more, new, N, res in C.outcomes(F, L, li, O):
                need(res, "a swap leads nowhere")
    B = C.SPLITS[L["split"]][1]
    for has in {any(x in B for x in O) for O in L["labels"]}:
        for M in {1, 2, 3, len(L["lines"]) + 3} if has else {0}:
            C.crosses(L, M)


def damage_lemmas(fams, rng, say, A=C) -> None:
    lines = arcs = harmless = 0
    for k, d in fams.items():
        F = C.Family(d)
        chosen = d["lemmas"] if len(d["lemmas"]) < 10 else rng.sample(d["lemmas"], min(LEMMAS, len(d["lemmas"])))
        for L in chosen:
            lemma_alone(F, L)                                               # undamaged it passes
            i = rng.randrange(len(L["lines"]))
            for i in range(len(L["lines"])) if k not in A.LONG else [i]:
                li = L["lines"][i]
                lines += 1
                bad = dict(L, lines=L["lines"][:i] + L["lines"][i + 1:])
                if not refused(lemma_alone, F, bad):                        # then it has to be right on the configurations too
                    harmless += 1
                    for m in range(d["m0"], d["m0"] + 2):
                        check_words(d, m, [bad])
                for j in range(len(li["avoid"])):
                    arcs += 1
                    new = dict(li, avoid=li["avoid"][:j] + li["avoid"][j + 1:])
                    M = dict(L, lines=L["lines"][:i] + [new] + L["lines"][i + 1:])
                    if not refused(lemma_alone, F, M):
                        harmless += 1
                        for m in range(d["m0"], d["m0"] + 2):
                            check_words(d, m, [M])
    say(f"damage: {lines} times a line removed, {arcs} times a forbidden arc removed: {lines + arcs - harmless} refused, the other {harmless} are "
        "harmless on the configurations too, m0 and m0 + 1")


def whole_file(key, text, members, A=C) -> None:
    d = A.read_file(key, text)
    for m in range(d["m0"], d["m0"] + 3):
        C.check_configuration(d, m)
        C.check_reducer(d, m)
    C.check_without_size(d)
    need(d["m0"] <= members[0] and C.canonical(C.build(d, members[0])[0]) == members[1], "members")


def damage_files(fams, rng, say, A=C) -> None:
    n = 0
    for key, d in fams.items():
        text = (C.TABLES / A.FILES[key][0]).read_text(encoding="utf-8")
        m = next(iter(A.FILES[key][2]))
        members = m, C.canonical(C.build(d, m)[0])
        whole_file(key, text, members, A)
        many = key not in A.LONG
        if "[LEMMAS]\n1." in text or "[FRONTS]" in text or "[SHORT]" in text:
            spots = list(re.finditer(r"(?<=[`abcd])[abcd](?=[`abcd])", text))
            for m in rng.sample(spots, min(len(spots), FILES if many else 6)):
                new = rng.choice([x for x in "abcd" if x != m[0]])
                n += 1
                need(refused(whole_file, key, text[:m.start()] + new + text[m.end():], members, A), "damage", "a colour", key, text[m.start() - 30:m.end() + 10])
        first, second = [i for i, x in enumerate(text) if x == "\n"][:2]
        for i in [i for i in range(second) if text[i].isdigit() and (i < first or text[first:i].endswith(("Theorem ", "Theorem 1", "Theorem 2")))]:
            n += 1                                                          # a digit of the end piece, s, N, r, m or the number of the theorem
            need(refused(whole_file, key, text[:i] + str((int(text[i]) + 1) % 10) + text[i + 1:], members, A), "damage", "the head", key, text[:second], i)
        body = text.index("[REDUCER]")
        rows = [m for m in re.finditer(r"^\| (?!vertex|pair|the reducer|block|---).*\|$", text[:re.search(r"\[(FRONTS|SHORT)\]", text).start()], re.M)]
        for m in rows if many else rng.sample(rows, 6):                     # one entry of a cell left out
            row = m[0].strip("| ").split(" | ")
            for i, c in enumerate(row):
                if m.start() > body and (i == 0 or row[1] in (C.APART, C.DIFFER) and i == 1) or row[0] in ("one colour", "different ends"):
                    continue
                if row[0].startswith("{"):
                    cut = "–"                                              # a set J left out
                elif ", " in c and "…" not in c:
                    cut = ", ".join(c.split(", ")[1:])
                elif c.isdigit():
                    cut = str(int(c) + 1)
                else:
                    continue
                new = text[:m.start()] + "| " + " | ".join(row[:i] + [cut] + row[i + 1:]) + " |" + text[m.end():]
                n += 1
                if not refused(whole_file, key, new, members, A):              # an entry more than needed was named, or another one does as well
                    need(row[1] in (C.APART, C.DIFFER) or "…" in row[0], "damage", "an entry changed", key, m[0], "->", cut)
                    n -= 1
        for m in rng.sample([m for m in rows if m.start() > text.index("[PATHS]") and not m[0].startswith("| {")], 5 if many else 2):
            n += 1                                                          # a row of PATHS removed
            need(refused(whole_file, key, text[:m.start()] + text[m.end() + 1:], members, A), "damage", "a path removed", key, m[0])
    say(f"damage: {n} false changes of the files refused")


def damage_draft(fams, tallies, rng, say) -> None:
    text = C.DRAFT.read_text(encoding="utf-8")
    found = C.members(fams, 2)
    C.check_draft(text, fams, tallies, found)
    n = 0
    for name in re.findall(r"<!-- BEGIN (.+?) -->", text):
        part = C.marked(text, name)
        spots = [m.start() for m in re.finditer(r"[a-d0-9h-z|/\\]", part)]
        if name in ("STATEMENTS", "THEOREMS"):      # of a row without a file here only the number and the last two columns are compared
            # (rows with a table of L024: src/test_hub_label.py)
            spots, start = [], 0
            for ln in part.split("\n"):
                bars = [i for i, x in enumerate(ln) if x == "|"]
                if re.match(r"\| \**\d", ln):
                    for c in (0,) if "**replaced**" in ln else range(4) if name == "THEOREMS" else range(9) if "| Theorem" in ln else (0, 7, 8):
                        spots.append([start + i for i in range(bars[c], bars[c + 1]) if ln[i].isdigit()])
                start += len(ln) + 1
            spots = [i for x in spots for i in x] if name == "THEOREMS" else [i for x in spots for i in rng.sample(x, min(1, len(x)))]
        at = text.index(f"<!-- BEGIN {name} -->\n") + len(f"<!-- BEGIN {name} -->\n")
        for i in rng.sample(spots, len(spots) if name in ("STATEMENTS", "THEOREMS") else min(SPOTS, len(spots))):
            new = "7" if part[i] != "7" else "8"
            n += 1
            need(refused(C.check_draft, text[:at + i] + new + text[at + i + 1:], fams, tallies, found), "damage", "draft", name, part[max(0, i - 20):i + 20])
        n += 1
        need(refused(C.check_draft, text.replace(f"<!-- END {name} -->", ""), fams, tallies, found), "damage", "draft, mark", name)
    say(f"damage: {n} false changes of the draft between its marks refused")


# --------------------------------------------------------------------------
def main(args: list[str]) -> int:
    if len(args) > 1 or args and not args[0].isdigit():
        print(__doc__)
        return 2
    rmax, t, rng = int(args[0]) if args else RMAX, time.time(), random.Random(22)
    say = lambda x: print(x, f"[{time.time() - t:.0f} s]", flush=True)
    try:
        fams = C.read_tables()
        tallies = C.check(None, fams, 1, lambda x: None)
        total = 0
        for k, d in fams.items():
            done = []
            for m in range(d["m0"], (max(rmax, d["s"] + 2 * d["m0"]) - d["s"]) // 2 + 1):
                a, b, p = check_words(d, m)
                total += p
                done.append(f"ring {d['s'] + 2 * m}: {a} allowed, {b} do not extend, {p} pairs")
            q = [check_words(d, m, None, rng, SAMPLE)[2] for m in range(m + 1, (BIG - d["s"]) // 2 + 1)] if d["lemmas"] else [0]
            say(f"words, {C.FILES[k][0]}: " + "; ".join(done) + f"; at random up to ring {BIG}: {sum(q)} pairs")
        say(f"words: {total} pairs of a word and a pattern in the full test")
        n = [check_row_lemma(d, m, rng) for d in fams.values() for m in range(d["m0"], 4)]
        say("Row Lemma, words tried: " + ", ".join(f"{x[k]} by {k}" for x in [{k: sum(y[k] for y in n) for k in n[0]}] for k in x))
        say(f"wheels: {check_wheels(fams, rng)} words extend exactly as the list argument says")
        for k, d in fams.items():
            for m in range(d["m0"], d["m0"] + 3):
                c = as_config(d, m)
                merge = C.blocks_of(d, m)
                need(partition_is_safe(c, [[x - 1 for x in b] for b in merge]), "merge", k, m, "is not safe by Lemma C")
            for m in range(d["m0"], d["m0"] + 8):
                r = d["s"] + 2 * m
                need(draw(r, C.blocks_of(d, m), d["edges"], [r if x == "r" else x for x in d["new"]]), "drawing", k, m)
        need(not draw(10, [[3, 5, 7]], [[3, 10]], [1, 2, 7, 10]) and not draw(8, [[1, 5], [3, 7]], [], []), "test of the drawing")
        n = 0
        for k, d in fams.items():
            for L in d["lemmas"]:
                if any(x in C.SPLITS[L["split"]][1] for O in L["labels"] for x in O):
                    for M in range(1, len(L["lines"]) + 6):
                        n += 1
                        C.crosses(L, M, k)
        say(f"crossing test: right for {n} pairs of a lemma and a number of labels of the other type")
        say("merges: safe by Lemma C of L004 for m0 to m0 + 2; drawn into the disc for m0 to m0 + 7")
        damage_lemmas(fams, rng, say)
        damage_files(fams, rng, say)
        damage_draft(fams, tallies, rng, say)
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
