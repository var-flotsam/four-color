"""Second ways and damage tests for the draft L019 (rows of fives).  src/check_row_families.py is the first way.

Usage:
  python -m src.test_row_families [rmax]        rmax: largest ring size for the test of the words, default 17 (19 takes about a minute more)

The exit code is 0 only if all is right.  From src/check_row_families.py come the reading of the files, the lists of neighbours for a
given m, the results without a size and the parts that the damage tests are about.  Patterns, arcs, swaps and "extends" are made here in
another way.
  1 words    For every ring size up to rmax the configuration itself is taken.  Every word that the contraction allows extends or is a
             word of a lemma.  For every word of every lemma and EVERY pattern of its split some line applies, and every line that
             applies leads to a word that extends (all colours are tried on the whole configuration) or to a word of an earlier lemma.
             The first table of Theorem 3, which stands in a file of its own, is tried too.
  2 rows     The Row Lemma: every word with a front as in section 5 that E, E*, H or R says to extend is tried on the configuration.
  3 merges   The merges pass the test `partition_is_safe` of L004 (Lemma C), m = 0 to 2.
  4 damage   False changes of the files, of the lemmas and of the draft are refused.
"""
from __future__ import annotations

import itertools
import random
import re
import sys
import time
from functools import lru_cache

from src import check_row_families as C
from src.check_row_families import Rejected, need
from src.rsst_format import Config, validate
from src.stage3_small_identities import partition_is_safe

RMAX = 17


# --------------------------------------------------------------------------
# words on the configuration
# --------------------------------------------------------------------------
def normal(w: str) -> str:
    """the names a, b, c, d in the order of first use"""
    t: dict = {}
    return "".join(t.setdefault(x, "abcd_"[len(t)]) for x in w)


class Whole:
    """the configuration for one m, and which words extend to it"""

    def __init__(self, d, m):
        self.adj, self.r = C.build(d, m)
        self.order = ["h"]
        while len(self.order) < len(self.adj):
            rest = [v for v in self.adj if v not in self.order]
            self.order.append(max(rest, key=lambda v: sum(isinstance(x, int) or x in self.order for x in self.adj[v])))
        self.back = [([x - 1 for x in self.adj[v] if isinstance(x, int)], [self.order.index(x) for x in self.adj[v] if x in self.order[:i]])
                     for i, v in enumerate(self.order)]
        self.known: dict = {}

    def extends(self, w: str) -> bool:
        w = normal(w)
        if w not in self.known:
            col = []

            def go(i):
                if i == len(self.order):
                    return True
                bad = {w[x] for x in self.back[i][0]} | {col[x] for x in self.back[i][1]}
                for x in "abcd":
                    if x not in bad:
                        col.append(x)
                        if go(i + 1):
                            return True
                        col.pop()
                return False
            self.known[w] = go(0)
        return self.known[w]


@lru_cache(None)
def patterns(k: int):
    """2k arcs, types alternating: the blocks of the arcs 0, 2, 4, .. are any partition of them without crossing, and two arcs of the
    other type are in one block exactly if no block of the first type has arcs on both sides of them"""
    def split(els):
        if not els:
            yield []
            return
        first, rest = els[0], els[1:]
        for n in range(len(rest) + 1):
            for more in itertools.combinations(rest, n):
                b = (first,) + more
                gaps = [[e for e in els if x < e < y] for x, y in zip(b, b[1:] + (els[-1] + 1,))]
                for parts in itertools.product(*(list(split(g)) for g in gaps)):
                    yield [b] + [q for p in parts for q in p]
    out = []
    for P in split(tuple(range(k))):
        name = [0] * (2 * k)
        for no, b in enumerate(P):
            for i in b:
                name[2 * i] = no
        for i in range(k):                 # the arc 2i + 1 lies between the arcs 2i and 2i + 2
            for j in range(i + 1):
                between = set(range(j + 1, i + 1))
                if all(set(b) <= between or not set(b) & between for b in P):
                    name[2 * i + 1] = k + j
                    break
        out.append(tuple(name))
    return out


def words(front, sets, m):
    for t in itertools.product("bcd", repeat=m):
        if "".join(sorted(set(t))) in sets:
            yield front + "".join(x + "a" for x in t)


def check_words(d, m, lemmas=None) -> tuple:
    """the test 1 for one configuration"""
    X, s, r = Whole(d, m), d["s"], d["s"] + 2 * m
    first: dict = {}
    for L in d["lemmas"]:
        for w in words(L["front"], L["labels"], m):
            first.setdefault(normal(w), L["n"])
    allowed = left = 0
    if lemmas is None:
        merge, unequal = C.blocks_of(d, m)
        head = {x: min(b) for b in merge for x in b}

        def go(w):
            nonlocal allowed, left
            i = len(w) + 1
            if i > r:
                if w[0] != w[-1] and all(w[x - 1] != w[y - 1] for x, y in unequal):
                    allowed += 1
                    if not X.extends(w):
                        left += 1
                        need(normal(w) in first, "words", d["key"], m, "allowed, does not extend, in no lemma:", w)
                return
            for x in "abcd"[:len(set(w)) + 1]:
                if (not w or x != w[-1]) and (head.get(i, i) == i or x == w[head[i] - 1]):
                    go(w + x)
        go("")
    pairs = 0
    for L in d["lemmas"] if lemmas is None else lemmas:
        pair = C.SPLITS[L["split"]][0]
        for w in words(L["front"], L["labels"], m):
            cuts = [i for i in range(r) if (w[i] in pair) != (w[i - 1] in pair)]
            need(cuts, "words", "only one arc", w)
            of, arc = [0] * r, len(cuts) - 1                 # the number of the arc of every ring vertex
            for i in range(r):
                if i in cuts:
                    arc = cuts.index(i)
                of[i] = arc
            lines = []
            row = {of[i] for i in range(s + 1, r, 2)} - {of[s - 1]}
            labels = [of[i] for i in range(s, r, 2) if (w[i] in pair) != (w[s - 1] in pair)]
            for li in L["lines"]:
                ops = {of[L["arcs"][q][0] - 1] for q in li["swap"]}
                no = set(row)
                for y in li["avoid"]:
                    no |= set(labels) if y == "any label" else set(labels[:1]) if y == "L₁" else {of[L["arcs"][y][0] - 1]}
                lines.append((ops, no))
            seen: dict = {}
            other = "".join(x for x in "abcd" if x not in pair)
            turn = str.maketrans(pair + other, pair[::-1] + other[::-1])
            for P in patterns(len(cuts) // 2):
                pairs += 1
                some = False
                for ops, no in lines:
                    names = {P[a] for a in ops}
                    block = frozenset(a for a in range(len(cuts)) if P[a] in names)
                    if block & no:
                        continue
                    some = True
                    if block not in seen:
                        v = "".join(x.translate(turn) if of[i] in block else x for i, x in enumerate(w))
                        seen[block] = X.extends(v) or first.get(normal(v), 10 ** 9) < L["n"]
                    need(seen[block], "words", d["key"], m, "lemma", L["n"], "a swap leads nowhere:", w, P, block)
                need(some, "words", d["key"], m, "lemma", L["n"], "no line applies:", w, P)
    return allowed, left, pairs


def check_row_lemma(d, m, rng) -> tuple[int, int]:
    """the Row Lemma against trying, for a random choice of fronts and every row of labels"""
    X, F, s = Whole(d, m), C.Family(d), d["s"]
    fronts = []
    while len(fronts) < 300:
        w = "b"
        while len(w) < s - 1:
            w += rng.choice([x for x in "abcd" if x != w[-1]])
        if w[-1] != "a":
            fronts.append(w + "a")
    n = beginnings = 0
    for f in fronts:
        for t in itertools.product("bcd", repeat=m):
            if F.row(f, "".join(sorted(set(t)))):
                n += 1
                w = f + "".join(x + "a" for x in t)
                need(X.extends(w), "Row Lemma", d["key"], w)
            for e in "bcd":                                          # case R: the front ends with e
                q = next((i for i, x in enumerate(t) if x != e), None)
                if q is None or e == f[0] or e == f[-2] or t[q] not in F.U(f[:-1] + e, "a"):
                    continue
                beginnings += 1
                w = f[:-1] + e + ("a" + e) * q + "".join(x + "a" for x in t[q:])
                need(X.extends(w), "Row Lemma, R", d["key"], w)
    return n, beginnings


def as_config(d, m) -> Config:
    """the free completion with the numbers of the RSST file: ring 1 .. r, then the other vertices"""
    adj, r = C.build(d, m)
    no = {v: r + 1 + i for i, v in enumerate(adj)}
    num = lambda x: x if isinstance(x, int) else no[x]
    rows = [[]] + [[] for _ in range(r)] + [[num(x) for x in l] for l in adj.values()]
    for i in range(1, r + 1):                  # the neighbours of a ring vertex, from one ring neighbour to the other
        after = {}
        for v, l in enumerate(rows[r + 1:], r + 1):
            if i in l:
                k = l.index(i)
                after[l[(k + 1) % len(l)]] = v
                after[v] = l[k - 1]
        x = next(y for y in after if y not in after.values())
        rows[i] = [x]
        while rows[i][-1] in after:
            rows[i].append(after[rows[i][-1]])
    c = Config(0, f"{d['key']} {m}", len(rows) - 1, r, 0, 0, [], rows, [0] * (len(rows) - 1))
    c.coords = []
    faults = validate(c)
    need(not faults, "configuration", d["key"], m, faults[:2])
    return c


# --------------------------------------------------------------------------
# damage
# --------------------------------------------------------------------------
def refused(f, *args) -> bool:
    try:
        f(*args)
    except (Rejected, ValueError, IndexError, KeyError, StopIteration, AttributeError):
        return True
    return False


def lemma_alone(d, L) -> None:
    F = C.Family(d)
    for li in L["lines"]:
        for O in L["labels"]:
            for more, new, N, res in C.outcomes(F, L, li, O):
                need(res, "a swap leads nowhere")
    B = C.SPLITS[L["split"]][1]
    for has in {any(x in B for x in O) for O in L["labels"]}:
        for M in {1, 2, 3, len(L["lines"]) + 2} if has else {0}:
            C.crosses(L, M)


def damage_lemmas(fams, say) -> None:
    lines = arcs = harmless = lemmas = 0
    for k, d in fams.items():
        for L in d["lemmas"]:
            for i, li in enumerate(L["lines"]):
                lines += 1
                need(refused(lemma_alone, d, dict(L, lines=L["lines"][:i] + L["lines"][i + 1:])), "damage", "line removed", k, L["n"], i)
                for j in range(len(li["avoid"])):
                    arcs += 1
                    new = dict(li, avoid=li["avoid"][:j] + li["avoid"][j + 1:])
                    M = dict(L, lines=L["lines"][:i] + [new] + L["lines"][i + 1:])
                    if not refused(lemma_alone, d, M):
                        harmless += 1                                       # then the lemma has to be right on the configurations too
                        for m in range(3 if d["s"] < 10 else 2):
                            check_words(d, m, [M])
        for n in range(1, len(d["lemmas"]) + 1):                            # a lemma removed: somebody needs it
            if len(d["lemmas"]) == 1:
                continue
            e = dict(d, lemmas=[L for L in d["lemmas"] if L["n"] != n])
            printed = re.split(r"\n(?=\d)", d["sec"]["LEMMAS"])
            users = [L for L in e["lemmas"] if re.search(rf"L{n}\b", printed[L["n"] - 1])]
            lemmas += 1
            need(any(refused(lemma_alone, e, L) for L in users) or refused(C.show_fronts, C.Family(e)), "damage", "lemma removed", k, n)
    say(f"damage: {lines} lines removed and {lemmas} lemmas removed, all refused; {arcs} forbidden arcs removed, {arcs - harmless} refused, "
        f"the other {harmless} are harmless on the configurations too, m = 0 to 2 (0 and 1 for the even Heptagon)")


def damage_files(fams, rng, say) -> None:
    """one sign changed in a file: colours, arcs, numbers, cells"""
    n = 0

    def test(key, text):
        d = C.read_family(key, text)
        for m in range(3):
            C.check_configuration(d, m)
            C.check_ring(d, m)
            C.check_blocks(d, m)
            C.check_contraction(d, m)
        C.check_without_size(d)
        need(C.members({key: d}) == C.members({key: fams[key]}), "members")
    for key in ("Fan2odd", "HexTailEven", "HexTailOdd", "HeptagonOdd"):
        text = (C.TABLES / C.FAMILIES[key][0]).read_text(encoding="utf-8")
        test(key, text)
        body = text.index("[LEMMAS]")
        spots = [m for m in re.finditer(r"(?<=[`abcd])[abcd](?=[`abcd])", text)]
        for m in rng.sample(spots, 60):
            new = rng.choice([x for x in "abcd" if x != m[0]])
            n += 1
            need(refused(test, key, text[:m.start()] + new + text[m.end():]), "damage", "a colour", key, m.start(), text[m.start() - 30:m.end() + 10])
        for m in re.finditer(r"^\| .*\|$", text[:body], re.M):               # cells of the tables: an entry left out, and exchanged ones
            row = m[0].strip("| ").split(" | ")
            if row[0] in ("vertex", "one vertex", "one of", "the ring vertex", "pair"):
                continue
            for i, c in enumerate(row):
                if ", " in c and "…" not in c:
                    n += 1
                    cut = row[:i] + [", ".join(c.split(", ")[1:])] + row[i + 1:]
                    ok = refused(test, key, text[:m.start()] + "| " + " | ".join(cut) + " |" + text[m.end():])
                    need(ok, "damage", "an entry left out", key, m[0], "column", i + 1)
    say(f"damage: {n} false changes of the files refused")


def damage_draft(fams, tallies, rng, say) -> None:
    text = C.DRAFT.read_text(encoding="utf-8")
    found = C.members(fams)
    C.check_draft(text, fams, tallies, found)
    n = 0
    for name in re.findall(r"<!-- BEGIN (.+?) -->", text):
        part = C.marked(text, name)
        spots = [m.start() for m in re.finditer(r"[a-d0-9h-z]", part)]
        if name == "MEMBERS":                                                # only the first three columns are compared
            spots = [m.start(1) for m in re.finditer(r"^\| \**(\d)", part, re.M)] + [m.start(1) for m in re.finditer(r"^\|[^|]+\|[^|]+\| (\d)", part, re.M)]
        at = text.index(f"<!-- BEGIN {name} -->\n") + len(f"<!-- BEGIN {name} -->\n")
        for i in rng.sample(spots, min(12, len(spots))):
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
    rmax, t, rng = int(args[0]) if args else RMAX, time.time(), random.Random(19)
    say = lambda x: print(x, f"[{time.time() - t:.0f} s]", flush=True)
    try:
        fams = C.read_tables()
        tallies = C.check(None, fams, 1, lambda x: None)
        total = 0
        for k, d in fams.items():
            for m in range((rmax - d["s"]) // 2 + 1):
                a, b, p = check_words(d, m)
                total += p
                say(f"words, {C.FAMILIES[k][1]}, hub {d['N0'] + 2 * m}, ring {d['s'] + 2 * m}: {a} allowed, {b} of them do not extend; {p} pairs of a word and a pattern")
        first = C.read_first(fams)
        for m in range((rmax - first["s"]) // 2 + 1):
            a, b, p = check_words(first, m)
            say(f"words, first table of {C.FAMILIES[C.FIRST[0]][1]}, ring {first['s'] + 2 * m}: {a} allowed, {b} of them do not extend; {p} pairs of a word and a pattern")
        say(f"words: {total} pairs of a word and a pattern in all")
        n = [check_row_lemma(d, m, rng) for d in fams.values() for m in range(4)]
        say(f"Row Lemma: {sum(x for x, _ in n)} words by E, E*, H and {sum(x for _, x in n)} by R tried")
        for k, d in fams.items():
            for m in range(3):
                need(partition_is_safe(as_config(d, m), [[x - 1 for x in b] for b in C.blocks_of(d, m)[0] if len(b) > 1]), "merge", k, m, "is not safe by Lemma C")
        say("merges: safe by Lemma C of L004 for m = 0 to 2")
        damage_lemmas(fams, say)
        damage_lemmas({C.FIRST[0]: first}, lambda x: say("first table of Theorem 3, " + x))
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
