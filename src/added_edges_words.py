"""The five arguments in words of the draft L012, section 4 (48, 24, 45, 349, 350), followed for every labelling.

The formulas come from the draft: every colouring ('14 = z, 15 = y, 17 = z'), every part with its ring and word, and
every condition named here has to stand in the text of the configuration, and it is this formula that is carried out.
What the programs do with a formula (which case it belongs to) is written here. The reasons between the formulas are not
read by any program.
"""
from __future__ import annotations

import re
from itertools import product

from .added_edges import Disc, readings, standard, walks_around
from .merge_walk import need


class Argument:
    def __init__(self, text: str, disc: Disc, lemmas: dict):
        self.text = " ".join(text.split())
        self.disc, self.lemmas = disc, lemmas
        self.used: set[str] = set()                 # the phrases found in the text
        self.lemmas_used: set[str] = set()

    def says(self, phrase: str) -> None:
        need(phrase in self.text, "text", f"the draft does not say: {phrase}")
        self.used.add(phrase)

    def put(self, phrase: str, names: dict, col: dict) -> dict:
        """The colouring with the colours of the phrase added. names: what the letters mean."""
        self.says(phrase)
        out = dict(col)
        for part in phrase.split(", "):
            *vertices, value = part.split(" = ")
            for v in vertices:
                need(out.setdefault(int(v), names[value]) == names[value], "colours", f"{phrase}: {v} has a colour")
        return out

    def fits(self, col: dict) -> bool:
        """No two neighbours with the same colour, among those that have one."""
        return all(col[v] != col.get(y) for v in self.disc.lists if v in col for y in self.disc.lists[v])

    def whole(self, col: dict, what: str) -> None:
        need(set(self.disc.lists) <= set(col) and self.fits(col), "colouring", f"{what}: {col}")

    def part(self, part: str, ring: str, word: str, names: dict, col: dict, lemma: str, to=None) -> None:
        """'The part ... has the ring ... with the word ...': the lemma settles it. to: a mirror image of the left side."""
        self.says(f"the part {part} has the ring {ring} with the word {word}")
        to = to or {}
        N = {to.get(int(x), int(x)) for x in part.split(", ")}
        R = [to.get(int(x), int(x)) for x in ring.split(", ")]
        need(set(self.disc.lists) - N <= set(col) and not N & set(col) and self.fits(col), "colouring", f"around {part}")
        need(all(col[x] == names[q] for x, q in zip(R, word.split(), strict=True)), "part", f"{part}: {word}")
        walks = walks_around(self.disc.lists, N)
        ends = [y for y, _ in walks[0]]
        turned = [e[i:] + e[:i] for e in (ends, ends[::-1]) for i in range(len(ends))]
        need(len(walks) == 1 and len(set(ends)) == len(ends) and R in turned, "part", f"{part}: ring {ends}")
        lem = self.lemmas[lemma]
        need(any(standard("".join(col[x] for x in r)) == lem.word for r in readings(lem.disc, self.disc.lists, N)),
             "part", f"{part}: not {lemma}")
        self.lemmas_used |= lem.uses


def others(*colours) -> list[str]:
    return [q for q in "bcd" if q not in colours]


def plain(**names) -> dict:
    return {q: q for q in "abcd"} | names


def ring_colours(merged, **labels) -> dict:
    """labels: l1='b', ... for the ring vertices 1, ...; the merged ones have the colour a."""
    return {i: "a" for i in merged} | {int(k[1:]): q for k, q in labels.items()}


# --------------------------------------------------------------------------

def argue_48(t: Argument, proof) -> int:
    n = 0
    t.says("(A) l₁ = l₇ = l₉, and (B) l₁ = l₃ = l₅ = l₇ ≠ l₉")
    for l1, l3, l5, l7, l9 in product("bcd", repeat=5):
        n += 1
        ring = ring_colours((2, 4, 6, 8, 10), l1=l1, l3=l3, l5=l5, l7=l7, l9=l9)
        left = l1 == l7 == l9 or l1 == l3 == l5 == l7 != l9
        need(left == (t.disc.colour(ring) is None), "rule", f"48: {ring}")
        x, hub = l1, ring | {11: "a"}
        done = lambda col: need(any(t.fits(col | {17: q}) and len(col) == 16 for q in "abcd"), "colouring", f"48 {col}")
        if l1 == l7 and not left:                   # the rim from its lists, then 17
            t.says("unless all its lists are equal, l₁ = l₃ = l₅ = l₇")
            rims = [hub | dict(zip(range(12, 17), q)) for q in product("bcd", repeat=5)]
            rims = [col for col in rims if t.fits(col)]
            need(rims and all({col[15], col[16]} == set(others(x)) for col in rims), "rule", f"48 {ring}")
            for col in rims:
                done(col)
        elif l1 != l7:
            y = l7
            z, = others(x, y)
            names = plain(x=x, y=y, z=z)
            if l9 == x:
                for s in others(x, l5):
                    col = t.put("14 = 12 = t", {"t": s}, t.put("15 = x", names, hub)) | {16: others(x, s)[0]}
                    for q in others(l3, s):
                        done(col | {13: q})
            elif l9 == y:
                col = t.put("16 = y, 12 = z", names, hub)
                if l3 != x:
                    col = t.put("13 = x, 15 = x", names, col)
                    need(others(l5, x), "rule", "48")
                    for q in others(l5, x):
                        done(col | {14: q})
                else:
                    col = t.put("13 = y", names, col)
                    need({x, z} - {l5}, "rule", "48")
                    for q in {x, z} - {l5}:
                        done(col | {14: q, 15: x if q == z else z})
            else:
                first = t.put("15 = z, 16 = y, 12 = z", names, hub)
                tries = [col for q, s in ((x, y), (y, x)) if t.fits(col := first | {13: q, 14: s})]
                t.says("this fails only if l₃ = l₅ ∈ {x, y}")
                need(bool(tries) == (not (l3 == l5 and l3 != z)), "rule", f"48 {ring}")
                if not tries:
                    second = t.put("15 = x, 16 = z, 12 = y", names, hub)
                    t.says("13 from x, z and 14 from y, z")
                    tries = [col for q in (x, z) for s in (y, z) if t.fits(col := second | {13: q, 14: s})]
                need(tries, "rule", f"48 {ring}")
                for col in tries:
                    done(col)
        elif l9 == l1:
            for z in others(x, l5):
                y, = others(x, z)
                for s in {x, y} - {l3}:
                    names = plain(x=x, y=y, z=z, t=s)
                    col = t.put("14 = z, 15 = y, 17 = z", names, hub) | {13: s}
                    del col[11]
                    t.part("11, 12, 16", "17, 10, 1, 2, 13, 14, 15", "z a x a t z y", names, col, "P10")
        else:
            y = l9
            z, = others(x, y)
            names = plain(x=x, y=y, z=z)
            col = t.put("14 = y, 15 = z, 16 = y, 17 = x", names, ring)
            t.part("11, 12, 13", "3, 4, 14, 15, 16, 1, 2", "x a y z y x a", names, col, "P9")
    return n


def argue_24(t: Argument, proof) -> int:
    n, last = 0, set()
    turn = (3, 2, 1, 8, 7, 6, 5, 4)
    t.says("By the reflection 1 ↔ 3, 4 ↔ 8, 5 ↔ 7")
    need(turn in t.disc.turns(), "reading", "24: the reflection")

    def settled_by_part(word: str) -> bool:
        """The case 1 ≠ y; word: positions 1..8 with 2 = 6 = a and 3 = 5 = 7."""
        ring = dict(enumerate(word, 1))
        x, y = ring[3], ring[4]
        z, = others(x, y)
        if not ring[2] == ring[6] == "a" or not x == ring[5] == ring[7] or ring[1] == y:
            return False
        names = plain(x=x, y=y, z=z)
        col = t.put("9 = y, 12 = z, 13 = a", names, ring)
        t.part("10, 11", "3, 4, 5, 6, 12, 9", "x y x a z y", names, col, "P1")
        return True

    for l1, l3, l4, l5, l7, l8 in product("bcd", repeat=6):
        if l3 == l4 or l4 == l5 or l7 == l8 or l8 == l1:
            continue
        n += 1
        ring = ring_colours((2, 6), l1=l1, l3=l3, l4=l4, l5=l5, l7=l7, l8=l8)
        by_rule = False
        start = t.put("10 = 13 = a", plain(), ring)
        for q in others(l1, l3):
            u, v = others(q)
            works = [col for s, w in ((u, v), (v, u)) if t.fits(col := start | {9: q, 11: s, 12: w})]
            need(bool(works) == (not (l5 == l7 != q)), "rule", f"24 {ring}")
            for col in works:
                t.whole(col, "24")
            by_rule |= bool(works)
        t.says("5 = 7 = x, and 3 = x or 1 = x")
        need(by_rule == (not (l5 == l7 and l5 in (l1, l3))) == (t.disc.colour(ring) is not None), "rule", f"24 {ring}")
        if by_rule:
            continue
        word = "".join(ring[i] for i in range(1, 9))
        if l3 != l5:
            word = "".join(word[i - 1] for i in turn)
        if not settled_by_part(word):
            need(word[0] == word[3] and word[7] in others(word[2], word[3]), "rule", f"24 {word}")
            last.add(standard(word))
    t.says("in standard form abcacbcd")
    need(last == {"abcacbcd"}, "rule", f"24: {last}")
    # the two entries of the list, whose earlier entries are settled by the words above or by a part
    t.says("the entries 4 and 5 of its list")
    four, five = proof.entries[3], proof.entries[4]
    need((four.name, five.name, five.word) == ("4", "5", "abcacbcd"), "text", "24: entries 4 and 5")
    names = [name for e in (four, five) for _, _, name, *_ in e.swaps if name]
    need(sorted(names) == ["entry 3", "entry 4"] and proof.entries[2].rule.lemma == "P1", "text", "24: their lines")
    t.says("One line of the first leads to abcdcbcd")
    need("abcdcbcd" in [x[1] for x in four.swaps] and settled_by_part("abcdcbcd".translate(str.maketrans("ab", "ba"))),
         "text", "24: abcdcbcd")
    need((len(four.swaps), four.kind, len(five.swaps), five.kind) == (4, "fan", 3, "window"), "text", "24: families")
    t.says("a fan with four and a window with three swaps")
    t.says(f"{len(four.swaps) + len(five.swaps)} lines of its two entries; 1 for entry 3")
    return n


def argue_45(t: Argument, proof) -> int:
    n = 0
    t.says("R contains all of b, c, d if p ≠ t; all but q if p = t ≠ q; only q if p = q = t")
    right: dict[tuple, dict[str, list]] = {}
    for p, q, s in product("bcd", repeat=3):        # s stands for the colour t of 10
        u, v = others(q)
        ring = {5: "a", 1: "a", 7: "a", 9: "a", 6: p, 8: q, 10: s}
        works = {}
        for k in "bcd":
            found = {}
            for order in ((u, v), (v, u)):
                col = t.put("15 = a", plain(), ring) | {11: k, 18: order[0], 19: order[1]}
                found[order] = [new for a, b in product("bcd", repeat=2) if t.fits(new := col | {14: a, 16: b})]
            good = {o for o, f in found.items() if f}
            if k == q:
                t.says("the order u, v needs 14 = v, 16 = u, so p ≠ v, t ≠ u; the order v, u needs p ≠ u, t ≠ v")
                want = {o for o, ok in (((u, v), p != v and s != u), ((v, u), p != u and s != v)) if ok}
            else:
                t.says("this works if t ≠ q")
                t.says("this works if p ≠ q")
                w = v if k == u else u
                want = {o for o, ok in (((k, w), s != q), ((w, k), p != q)) if ok}
            need(good == want, "rule", f"45: {p}{q}{s}, {k}")
            works[k] = [c for f in found.values() for c in f]
        R = {k for k in works if works[k]}
        need(R == (set("bcd") if p != s else set(others(q)) if p != q else {q}), "rule", f"45: R for {p}{q}{s}")
        right[p, q, s] = works
    for l2, l3, l4 in product("bcd", repeat=3):
        if l3 in (l2, l4):
            continue
        for (p, q, s), works in right.items():
            n += 1
            ring = {1: "a", 5: "a", 7: "a", 9: "a", 2: l2, 3: l3, 4: l4, 6: p, 8: q, 10: s}
            R = {k for k in works if works[k]}
            if l2 != l4:
                for k in "bcd":
                    left = [c for a, b in product("bcd", repeat=2)
                            if t.fits(c := t.put("17 = a", plain(), ring) | {11: k, 12: a, 13: b})]
                    need(left, "rule", f"45 {ring}")
                    for c in left[:1]:
                        for e in works[k]:
                            t.whole(c | e, "45")
                need(R, "rule", "45: R is empty")
                continue
            x, y = l2, l3
            z, = others(x, y)
            names = plain(x=x, y=y, z=z)
            for e in works[x]:
                t.whole(t.put("12 = y, 13 = z, 17 = a", names, ring | e), "45")
            for e in works[z]:
                t.part("12, 13, 17", "3, 4, 5, 11, 1, 2", "y x a z a x", names, ring | e, "P16")
            if not R & {x, z}:
                t.says("Otherwise R = {y}, and p = q = t = y")
                need(R == {y} and p == q == s == y, "rule", "45: the last case")
                col = t.put("11 = x, 12 = y, 13 = 14 = 16 = z, 17 = a", names, ring)
                t.part("15, 18, 19", "7, 8, 9, 16, 11, 14", "a y a z x z", names, col, "P16")
            need((t.disc.colour(ring) is not None) == (x in R), "rule", f"45 {ring}")
    return n


def argue_chain(t: Argument, proof) -> int:
    """349 and 350."""
    n, last = 0, 0
    first = proof.index == 349
    exception = ("l₇ = l₁₁ ≠ q and l₉ is q or l₇", "l₉ = l₁₁ ≠ q and l₇ ≠ q")
    for e in exception:
        t.says(e)
    right = {}
    for q, l7, l9, l11 in product("bcd", repeat=4):
        ring = {1: "a", 6: "a", 8: "a", 10: "a", 7: l7, 9: l9, 11: l11, 12: q}
        col = t.put("17 = a", plain(), ring)
        bad = (l7 == l11 != q and l9 in (q, l7)) if first else (l9 == l11 != q and l7 != q)
        found = []
        fit = lambda *new: [c for x in new if t.fits(c := col | x) and set(c) >= set(range(16, 21))]
        if first and l9 == q:
            u, v = others(q)
            t.says("16, 18 must be n, m in the same order")
            found = fit(*({19: m, 20: k, 16: k, 18: m} for m, k in ((u, v), (v, u))))
        elif first:
            m = l9
            k, = others(q, m)
            names = plain(q=q, m=m, n=k)
            one = t.put("19 = q, 20 = n, 18 = m", names, col)
            two = t.put("19 = n, 20 = q, 16 = m", names, col)
            one = [c for x in (m, k) if t.fits(c := one | {16: x})]
            two = [c for x in (m, k) if t.fits(c := two | {18: x})]
            t.says("this needs l₁₁ ≠ m")
            t.says("this needs l₇ ≠ m")
            need(bool(one) == (l11 != m) and bool(two) == (l7 != m), "rule", f"349 {ring}")
            found = one + two
        elif l7 != q:
            t.says("take 19 = q and for 16 the colour other than a, q, l₇")
            u, v = others(q)
            found = fit(*({19: q, 16: others(q, l7)[0], 18: m, 20: k} for m, k in ((u, v), (v, u))))
        else:
            for m in others(q, l11):                # every way of the text must work
                for k in others(l9, m):
                    for x in others(q, k):
                        new = fit({18: m, 20: k, 19: x, 16: others(q, x)[0]})
                        need(new, "rule", f"350 {ring}")
                        found += new
        any_way = any(t.fits(ring | dict(zip(range(16, 21), x))) for x in product("abcd", repeat=5))
        need(bool(found) == (not bad) == any_way, "rule", f"{proof.index} right side {ring}")
        right[q, l7, l9, l11] = found[:1]

    mirror = {1: 6, 6: 1, 2: 5, 5: 2, 3: 4, 4: 3, 13: 15, 15: 13}
    t.says("exchange 1 ↔ 6, 2 ↔ 5, 3 ↔ 4, 13 ↔ 15")
    for (l3, l4), labels in product(("ac", "ca", "cd"), product("bcd", repeat=3)):
        n += 1
        ring = ring_colours((1, 6, 8, 10), l2="b", l5="b", l3=l3, l4=l4, l7=labels[0], l9=labels[1], l11=labels[2])
        good = 0
        for h in "bcd":
            for e in right[(h,) + labels]:
                col, side = ring | e, l3 + l4
                if side in ("ac", "ca") and h == "c":
                    t.whole(t.put("13 = d, 14 = b, 15 = d", plain(), col), "left side")
                elif side == "ac" and h == "b":
                    t.part("13, 14", "4, 15, 12, 1, 2, 3", "c d b a b a", plain(), t.put("15 = d", plain(), col), "P1")
                elif side == "ca" and h == "b":
                    t.part("13, 14", "4, 15, 12, 1, 2, 3", "c d b a b a", plain(), col | {13: "d"}, "P1", mirror)
                elif side == "cd" and h == "b":
                    t.whole(t.put("13 = d, 14 = a, 15 = c", plain(), col), "left side")
                elif side == "cd" and h == "c":
                    t.part("14, 15", "5, 6, 12, 13, 3, 4", "b a c d c d", plain(), t.put("13 = d", plain(), col), "P1")
                elif side == "cd":
                    t.part("14, 15", "5, 6, 12, 13, 3, 4", "b a c d c d", plain(c="d", d="c"), col | {15: "c"}, "P1",
                           mirror)
                else:
                    continue
                good += 1
        if good:
            continue
        last += 1
        t.says("all labels are d, and (3, 4) = (a, c) or (c, a)")
        need(labels == ("d",) * 3 and l3 + l4 in ("ac", "ca"), "rule", f"{proof.index} {ring}")
        col = t.put("12 = c, 13 = d, 14 = b, 15 = d", plain(), ring)
        if first:
            col = t.put("16 = 18 = b, 20 = c", plain(), col)
            t.part("17, 19", "18, 12, 16, 8, 9, 20", "b c b a d c", plain(), col, "P1")
        else:
            col = t.put("18 = 19 = b, 20 = c", plain(), col)
            t.part("16, 17", "20, 18, 12, 6, 7, 19", "c b c a d b", plain(), col, "P1")
    need(last == 2, "rule", f"{proof.index}: {last} last words")
    return n


ARGUMENTS = {48: argue_48, 24: argue_24, 45: argue_45, 349: argue_chain, 350: argue_chain}


def section_of(draft: str, index: int) -> str:
    """The text of the argument for a configuration."""
    for m in re.finditer(r"^### Configurations? ([\d and]+) \(ring \d+\).*?\n(.*?)(?=^##)", draft, re.M | re.S):
        if str(index) in m[1].split(" and "):
            return m[2]
    need(False, "text", f"no argument for {index}")


def reader_sum(text: str) -> tuple[list[tuple[int, str]], int]:
    """'Reader: 10 pairs; 2 for ...; ...: **25**.' -> the numbers with their words, and the sum printed."""
    need(m := re.search(r"^Reader[^:]*: (.*?): \*\*(\d+)\*\*\.", text, re.M | re.S), "text", "no line for the reader")
    parts = [" ".join(x.split()) for x in m[1].split(";")]
    need(all(re.match(r"\d+ ", x) for x in parts), "text", f"Reader: {parts}")
    return [(int(x.split()[0]), x.split(" ", 1)[1]) for x in parts], int(m[2])


def check_arguments(cfgs, lemmas, proofs, draft: str) -> dict[int, int]:
    """Follows the five arguments. Returns what the reader has to check for each."""
    from .check_added_edges import disc_of
    counts = {}
    for i, argue in ARGUMENTS.items():
        text, p = section_of(draft, i), proofs[i]
        t = Argument(text, disc_of(cfgs[i - 1]), lemmas)
        n = argue(t, p)
        parts, total = reader_sum(text)
        need(sum(x for x, _ in parts) == total, "text", f"{i}: the numbers for the reader do not add up")
        need(parts[0] == (len(p.sections["paths"]), "pairs"), "text", f"{i}: number of pairs")
        named = [x for x, w in parts if re.match(r"lines? of P", w)]
        need(named == [sum(lemmas[x].lines for x in t.lemmas_used)], "text", f"{i}: lines of lemmas {named}")
        counts[i] = total
        print(f"{i} in words: {n} labellings, {len(t.used)} formulas and conditions of the text, "
              f"{', '.join(sorted(t.lemmas_used, key=lambda x: int(x[1:])))}; {total} things to check", flush=True)
    return counts
