"""Second ways and damage tests for the draft L024 (the hub takes the colour of all labels; lines for blocks of both types).  src/check_hub_label.py
is the first way.

Usage:
  python -m src.test_hub_label [rmax]        rmax: largest ring size for the full test of the words, default 16

The exit code is 0 only if all is right.  From the checker come the reading of the files, the lists of neighbours and the parts that the damage
tests are about.  Patterns, swaps and "extends" are made in another way in src/test_row_families.py and src/test_more_rows.py.
  1 words      As in src/test_more_rows.py, on the configurations themselves, with lines for both types and every pattern.
  2 case R_L   Words with one label colour and another colour at s or at r are tried on the configuration: they extend if the case says so, and for
               m >= 2 only if it or R (R') says so.  The row alone: every number of fives up to 12, every pair of colours at U and V.
  3 merges     As in src/test_more_rows.py.
  4 crossing   The crossing test against all patterns: for a false list of lines that a test without the second kind of reason accepts, for every
               lemma with 0 or 1 to 4 labels of the other type, and for random lists of lines.  Besides, that test with up to n + 5 labels.
  5 results    What a line for both types can do with 4 labels it does with at most three (the lemma in section 2).
  6 sentences  "Otherwise a chord goes ..." and "It keeps ... apart from ..." are read from the proofs in words and are true for every pattern.
  7 damage     False changes of files, lemmas, of the draft and of the rows of L022 that name a table of L024 are refused.
"""
from __future__ import annotations

import itertools
import random
import re
import sys
import time

from src import check_hub_label as H
from src import check_more_rows as C
from src import test_more_rows as M
from src import test_row_families as T
from src.check_more_rows import Rejected, need

RMAX, BIG, SAMPLE, LISTS, SPOTS = 16, 20, 20, 20000, 10


# --------------------------------------------------------------------------
# case R_L
# --------------------------------------------------------------------------
def check_hub_case(d, m, rng, fronts=60) -> list[int]:
    """[words tried, words that extend by R_L or R_L' and not by R or R', words that extend by none of the cases]"""
    X, F, s, n = M.Whole(d, m), C.Family(d), d["s"], [0, 0, 0]
    for _ in range(fronts):
        w = rng.choice("bcd")
        while len(w) < s - 1:
            w += rng.choice([x for x in "abcd" if x != w[-1]])
        for L in "bcd":
            for e in "bcd".replace(L, ""):
                for at_s in (True, False):
                    if (w[-1] in "a" + e) if at_s else (w[-1] == "a" or w[0] == e):
                        continue
                    front, last = (w + e, "a") if at_s else (w + "a", e)
                    word = front + (L + "a") * (m - 1) + L + last
                    by_hub, by_a = F.label_hub(front, last, L, L), F.beginning(front, L) if at_s else F.ending(front, e, L)
                    truth = X.extends(word)
                    need(truth or not (by_hub or by_a), "case R_L", d["key"], m, word, by_hub, by_a)
                    need(not truth or by_hub or by_a or m == 1, "case R_L: something is left out", d["key"], m, word)
                    n[0] += 1
                    n[1] += bool(by_hub and not by_a)
                    n[2] += truth and not (by_hub or by_a)
    return n


def check_row_alone() -> int:
    """2m fives; hub L; s is e, the other positions a, all labels L: a colouring with x at U and p at V exists unless (x, p) = (a, e)"""
    n = 0
    for m in range(1, 7):
        for L, e in itertools.permutations("bcd", 2):
            ring = e + (L + "a") * m
            for x in set("abcd") - {L, e}:
                for p in set("abcd") - {L, "a"}:
                    state = {x}
                    for i in range(2 * m):
                        state = {y for y in "abcd" if y not in (L, ring[i], ring[i + 1]) and state - {y}}
                    n += 1
                    need(bool(state - {p}) == ((x, p) != ("a", e)), "row alone", m, L, e, x, p)
    return n


# --------------------------------------------------------------------------
# patterns against the crossing test
# --------------------------------------------------------------------------
def patterns(k: int, m: int):
    """the patterns of src/test_row_families.py, as (blocks of the k arcs of the front, of the m labels, of the row between them)"""
    n = k + 2 * m - 1 if m else k - 1
    for P in T.patterns(n // 2):
        yield (tuple(P[:k]) if m else (*P[:k - 1], P[0]), tuple(P[k + 2 * j] for j in range(m)), tuple(P[k + 2 * j + 1] for j in range(m - 1)))


def met(li, p) -> bool:
    front, labels, row = p
    blocks = {front[q] for q in li["swap"]}
    no = set(row) | {front[y] for y in li["avoid"] if isinstance(y, int)}
    no |= set(labels) if "any label" in li["avoid"] else set()
    no |= set(labels[:1]) if "L₁" in li["avoid"] else set()
    return bool(blocks & (no | (set(labels[-1:]) if "last label" in li["avoid"] else set())))


def both_ends(li, p) -> bool:
    return bool(p[1]) and {p[0][0], p[0][-1]} <= {p[0][q] for q in li["swap"]}


def applies(li, p) -> bool:
    return not met(li, p) and not both_ends(li, p)


def some_line(L, m) -> bool:
    return all(any(applies(li, p) for li in L["lines"]) for p in patterns(len(L["arcs"]), m))


def by_crossing(L, m) -> bool:
    try:
        C.crosses(L, m)
        return True
    except Rejected:
        return False


def numbers(L, top) -> list[int]:
    """the numbers of labels of the other type that a lemma allows: 0, or 1 to top"""
    B = C.SPLITS[L["split"]][1]
    has = {any(x in B for x in O) for O in L["labels"]}
    return [0] * (False in has) + list(range(1, top + 1)) * (True in has)


def check_crossing(fams, rng, say) -> None:
    line = lambda swap, *avoid: dict(swap=swap, avoid=list(avoid))
    false = dict(n=1, front="bababa", labels=["b"], split="ac ∣ bd", arcs=C.arcs_with_r("bababa", "ac"), lines=[line([2, 4]), line([3], "L₁"), line([3], "last label")])
    need(not any(some_line(false, m) or by_crossing(false, m) for m in (1, 2, 3, 6)), "the false lemma is accepted")
    n = 0
    for k, d in fams.items():
        for L in d["lemmas"]:
            for m in numbers(L, 4):
                n += 1
                need(some_line(L, m) and by_crossing(L, m), "crossing test", k, L["n"], m)
            for m in range(5, len(L["lines"]) + 6) if max(numbers(L, 4)) else ():
                C.crosses(L, m, k)
    count = [0, 0]
    for _ in range(LISTS):
        front = rng.choice("bcd")
        while len(front) < rng.randint(3, 7):
            front += rng.choice([x for x in "abcd" if x != front[-1]])
        front += "a" * (front[-1] != "a")
        L = dict(n=1, front=front, split=rng.choice(list(C.SPLITS)), lines=[])
        L["arcs"] = C.arcs_with_r(front, C.SPLITS[L["split"]][0])
        k, m = len(L["arcs"]), rng.choice((0, 1, 1, 2, 2, 3))
        if k < 3:
            continue
        for _ in range(rng.randint(1, 5)):
            swap = rng.sample(range(k), min(k, rng.choice((1, 1, 2, 2, 3))))
            types = {q % 2 for q in swap}
            avoid = [q for q in range(k) if q not in swap and q % 2 in types and rng.random() < .2]
            L["lines"].append(line(swap, *avoid, *([rng.choice(("any label", "L₁", "last label"))] if 1 in types and rng.random() < .4 else [])))
        truth = some_line(L, m)
        count[truth] += 1
        need(truth == by_crossing(L, m), "crossing test and patterns differ", truth, m, L)
    say(f"crossing test: a false lemma refused; right for {n} pairs of a lemma and a number of labels; {sum(count)} random lists of lines, {count[1]} right "
        f"and {count[0]} false, the same by patterns")


def check_results(fams) -> int:
    """a line for both types with 4 labels does nothing that it does not do with 1 to 3"""
    n = 0
    for k, d in fams.items():
        for L in d["lemmas"]:
            for li in L["lines"]:
                if len({q % 2 for q in li["swap"]}) == 1 or 4 not in numbers(L, 4):
                    continue
                n += 1
                did = [set(), set()]
                for m in (1, 2, 3, 4):
                    for p in patterns(len(L["arcs"]), m):
                        if applies(li, p):
                            S = {p[0][q] for q in li["swap"]}
                            did[m == 4].add((tuple(b in S for b in p[0]), any(b in S for b in p[1]), p[1][0] in S, p[1][-1] in S))
                need(did[1] <= did[0], "results", k, L["n"], li)
    return n


# --------------------------------------------------------------------------
# the sentences on chords
# --------------------------------------------------------------------------
def check_sentences(d) -> tuple[int, int]:
    """the printed sentences are read again and asked of every pattern with 0, or 1 to 3, labels of the other type"""
    texts, count = C.in_words(d).replace("\n", " ").replace("  ", " ").split("∎"), [0, 0]
    either = "r and s would both be swapped"
    for L, t in zip(d["lemmas"], texts):
        of = {C.name(a): i for i, a in enumerate(L["arcs"])}
        names = lambda x: [y for y in re.split(r", | or | and ", x) if y]
        if len(L["lines"]) == 1:
            continue
        part = re.search(r"Otherwise (?:a chord goes|chords go) (.*?)(?:, and so they keep|\. It keeps|\. Each of these keeps) (.*?) apart from (.*?)"
                         r"(, and r and s are not both swapped)?\. Swap", t)
        need(part, "sentences", d["key"], L["n"], t[-300:])
        said = part[1].removesuffix(". They do not cross if their types differ")
        said = [said] if len(L["lines"]) == 2 else re.split(r", and (?=from|either)", said)
        need(len(said) == len(L["lines"]) - 1, "sentences", d["key"], L["n"], said)

        def group(x, p):
            front, labels, row = p
            return {front[of[x]]} if x in of else {"the row": set(row), "a label of the other type": set(labels), "the first label of the other type": set(labels[:1]),
                                                   "the last label of the other type": set(labels[-1:])}[x]
        joined = lambda X, Y, p: any(group(x, p) & group(y, p) for x in X for y in Y)
        chords = []
        for x in said:
            also = either in x
            x = re.sub(rf"(, or {either}| \(or {either}\))$", "", x).removeprefix("either ")
            chords.append((also, [tuple(map(names, re.fullmatch(r"from (.+?) to (.+)", y).groups())) for y in re.split(r", or (?=from)", x)]))
        for m in numbers(L, 3):
            for p in patterns(len(L["arcs"]), m):
                if any(applies(li, p) for li in L["lines"][:-1]):
                    continue
                for li, (also, ch) in zip(L["lines"], chords):
                    count[0] += 1
                    need(any(joined(X, Y, p) for X, Y in ch) or also and both_ends(li, p), "a sentence is false", d["key"], L["n"], m, p, ch)
                count[1] += 1
                need(not joined(names(part[2]), names(part[3]), p), "not kept apart", d["key"], L["n"], m, p)
                need(not both_ends(L["lines"][-1], p), "r and s are both swapped", d["key"], L["n"], m, p)
        last = any(both_ends(L["lines"][-1], p) and not met(L["lines"][-1], p) for m in numbers(L, 3) for p in patterns(len(L["arcs"]), m))
        need(last == bool(part[4]), "the sentence on r and s", d["key"], L["n"])
    return tuple(count)


# --------------------------------------------------------------------------
# damage
# --------------------------------------------------------------------------
def damage_short(fams, rng, say) -> None:
    """a number in the lines of a short file changed: refused, or the lemma is right on the configurations too"""
    n = harmless = 0
    for k, d in fams.items():
        text = H.stored(k)
        m = next(iter(H.FILES[k][2]))
        who = m, C.canonical(C.build(d, m)[0])
        spots = [x for x in re.finditer(r"(?<= )\d+(?=[ ;\n])", text) if x.start() > text.index("[SHORT]")]
        for x in rng.sample(spots, min(12, len(spots))):
            new = text[:x.start()] + rng.choice([str(i) for i in range(1, d["s"] + 1) if str(i) != x[0]]) + text[x.end():]
            n += 1
            if not M.refused(M.whole_file, k, new, who, H):
                harmless += 1
                bad = H.read_file(k, new)
                for m in (d["m0"], d["m0"] + 1):
                    M.check_words(bad, m)
    k = 0
    for key in H.WORDS:                                                     # the full form is read as well, and a false colour in it is refused
        text = H.in_full(key, H.stored(key))
        m = next(iter(H.FILES[key][2]))
        who = m, C.canonical(C.build(fams[key], m)[0])
        M.whole_file(key, text, who, H)
        spots = [x.start() for x in re.finditer(r"(?<=[`abcd])[abcd](?=[`abcd])", text) if x.start() > text.index("[FRONTS]")]
        for i in rng.sample(spots, min(20, len(spots))):
            k += 1
            new = text[:i] + rng.choice([y for y in "abcd" if y != text[i]]) + text[i + 1:]
            need(M.refused(M.whole_file, key, new, who, H), "damage", "a colour in the full form", key, text[i - 20:i + 10])
    say(f"damage: {k} colours changed in the full form of Theorems 1 to 5, all refused")
    say(f"damage: {n} numbers in short files changed: {n - harmless} refused, the other {harmless} harmless on the configurations too")


def places(name: str, part: str, rng) -> list[int]:
    """the places between two marks that are changed, one after the other"""
    if name not in ("STATEMENTS", "THEOREMS"):
        spots = [m.start() for m in re.finditer(r"[a-d0-9h-z|/\\]", part)]
        return rng.sample(spots, min(SPOTS, len(spots)))
    out, start = [], 0
    for ln in part.split("\n"):
        bars = [i for i, x in enumerate(ln) if x == "|"]
        if re.match(r"\| \**\d", ln):
            for c in range(4) if name == "THEOREMS" else (*range(9), 10) if "| Theorem" in ln else (0, 10):
                out += [start + i for i in range(bars[c], bars[c + 1]) if ln[i].isdigit()]
            for x in re.finditer(r"\d+ / \d+(?= \(L)|L022, \d+ lemmas|only, \d+ and \d+", ln if name == "STATEMENTS" else ""):
                out += [start + x.start() + i for i, y in enumerate(x[0]) if y.isdigit() and x[0][max(0, i - 3):i + 1] not in ("L0", "L02", "L022")]
        start += len(ln) + 1
    return out


def damage_draft(fams, tallies, rng, say) -> None:
    text, found, n = H.DRAFT.read_text(encoding="utf-8"), C.members(fams, 2), 0
    H.check_draft(text, fams, tallies, found)
    for name in re.findall(r"<!-- BEGIN (.+?) -->", text):
        part, mark = C.marked(text, name), f"<!-- BEGIN {name} -->\n"
        at = text.index(mark) + len(mark)
        for i in places(name, part, rng):
            new = "7" if part[i] != "7" else "8"
            n += 1
            need(M.refused(H.check_draft, text[:at + i] + new + text[at + i + 1:], fams, tallies, found), "damage", "draft", name, part[max(0, i - 30):i + 20])
        n += 1
        need(M.refused(H.check_draft, text.replace(f"<!-- END {name} -->", ""), fams, tallies, found), "damage", "draft, mark", name)
    part = re.search(r"these\s+are\s+all:\s+(.*?\d)\.\n", text, re.S)
    for x in re.finditer(r"\d+", part[1]):
        i, n = part.start(1) + x.start(), n + 1
        need(M.refused(H.check_draft, text[:i] + str(int(x[0]) + 1) + text[i + len(x[0]):], fams, tallies, found), "damage", "results that cannot occur", x[0])
    for a, b in (("words (L009, L019, L022)", "words (L009, L022)"), ("words (L012, L014)", "words (L012)"), ("words (L012); 34", "34")):
        n += 1
        need(a in text and M.refused(H.check_draft, text.replace(a, b, 1), fams, tallies, found), "damage", "a proof in words left out", a)
    old, k = C.DRAFT.read_text(encoding="utf-8"), 0
    H.check_l022(fams, old)
    for a, b in (("three in L024", "four in L024"), ("Theorems 6, 7 and 10.", "Theorems 6, 7 and 11.")):
        need(a in old and M.refused(H.check_l022, fams, old.replace(a, b)), "damage", "L022", a)
    for ln in re.findall(r"^\| \d+ \| .*(?:\*\*replaced\*\*|\| L024, Theorem).*$", old, re.M):
        cell = ln.split(" | ")
        for c in (1, 2, 4) if "replaced" in ln else (1, 6):
            for i in [i for i, x in enumerate(cell[c]) if x.isdigit() and not re.search(r"L0?\d?$|draft-L\d*$|Theorem \d?\d? of L0\d*$|m ≥ $|m = $", cell[c][:i])]:
                if c == 4 and i > cell[c].index("lemmas") and "configuration" not in cell[c][:i] or c == 4 and re.search(r"Theorem \d*$", cell[c][:i]) and "configuration" in cell[c][:i]:
                    continue
                bad = [*cell[:c], cell[c][:i] + ("7" if cell[c][i] != "7" else "8") + cell[c][i + 1:], *cell[c + 1:]]
                k += 1
                need(M.refused(H.check_l022, fams, old.replace(ln, " | ".join(bad))), "damage", "L022", cell[c], i)
    say(f"damage: {n} false changes of the draft between its marks and in what else is compared refused, and {k} in the rows of L022 that name a table of L024")


# --------------------------------------------------------------------------
def main(args: list[str]) -> int:
    if len(args) > 1 or args and not args[0].isdigit():
        print(__doc__)
        return 2
    rmax, t, rng = int(args[0]) if args else RMAX, time.time(), random.Random(24)
    say = lambda x: print(x, f"[{time.time() - t:.0f} s]", flush=True)
    try:
        fams = H.read_tables()
        tallies = H.check(None, fams, 1, lambda x: None)
        total = [0] * 4
        for k, d in fams.items():
            top = (max(rmax, d["s"] + 2 * d["m0"]) - d["s"]) // 2
            for m in range(d["m0"], top + 1):
                total = [x + y for x, y in zip(total, (*M.check_words(d, m), 0))]
            for m in range(top + 1, (BIG - d["s"]) // 2 + 1):
                total[3] += M.check_words(d, m, None, rng, SAMPLE)[2]
        say(f"words, rings up to {rmax}: {total[0]} allowed by the reducers, {total[1]} of them do not extend and are in lemmas; {total[2]} pairs of a word of a "
            f"lemma and a pattern; at random up to ring {BIG}: {total[3]} pairs")
        n = [check_hub_case(d, m, rng) for d in fams.values() for m in (1, 2, 3)]
        say(f"case R_L: {sum(x[0] for x in n)} words tried, {sum(x[1] for x in n)} extend by it and not by R; {sum(x[2] for x in n)} words with m = 1 extend "
            f"in no named case, none with m = 2, 3; the row alone: {check_row_alone()} cases")
        for k, d in fams.items():
            for m in range(d["m0"], d["m0"] + 3):
                need(M.partition_is_safe(M.as_config(d, m), [[x - 1 for x in b] for b in C.blocks_of(d, m)]), "merge", k, m, "is not safe by Lemma C")
            for m in range(d["m0"], d["m0"] + 8):
                r = d["s"] + 2 * m
                need(M.draw(r, C.blocks_of(d, m), d["edges"], [r if x == "r" else x for x in d["new"]]), "drawing", k, m)
        say("merges: safe by Lemma C of L004 for m0 to m0 + 2; drawn into the disc for m0 to m0 + 7")
        check_crossing(fams, rng, say)
        say(f"results: {check_results(fams)} lines for both types do nothing new with a fourth label")
        n = [check_sentences(d) for d in fams.values()]
        say(f"sentences on chords: true for {sum(x[0] for x in n)} patterns, those on what is kept apart for {sum(x[1] for x in n)}")
        M.damage_lemmas(fams, rng, say, H)
        M.damage_files(fams, rng, say, H)
        damage_short(fams, rng, say)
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
