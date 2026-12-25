"""Damage tests and second ways of computing, for src/check_fans.py. The draft is L013.

Usage:  python -m src.test_fans        (one to two minutes; exit code 0 only if all is right)

1. The files L013-*.txt in results/added_edges/ are damaged at every line, with the changes of src/test_added_edges.py.
2. The draft is damaged: its tables, the list for 567 and the numbers in sentences. Every changed row of Lemma F is
   carried out by the check and by a second program for Lemma C written here; they have to agree on each.
3. The words of Theorem U and the fans are computed in a second way, and the rounds for k = 3, 4, 5 and for runs of 1 to
   5 fives.
4. Section 8: every entry of the table of the families and every claim "→ E" is changed and the proofs are followed again
   for k = 3, 5, 7; proofs with a wrong family, split or alphabet are refused; the patterns and the words that extend are
   computed in a second way.
"""
from __future__ import annotations

import random
import re
import sys
from itertools import combinations

from . import check_fans as fans
from . import fans_theorem_b as eight
from .added_edges import allowed_words, standard
from .added_edges_draft import marked, rounds
from .check_added_edges import FOLDER, check_proof, disc_of, read_parts
from .merge_walk import Rejected, constant_words, need
from .rsst_format import parse
from .test_case_steps import second_patterns
from .test_added_edges import HARMLESS, SEEN, damage_configuration, damage_parts, refused, rounds_by_patterns

SHORT = range(3, 8)                                 # k for the damaged tables
SUBSCRIPTS = "₀₁₂₃₄₅₆₇₈₉"


# --------------------------------------------------------------------------
# Lemma C once more: sides from the cyclic lists, everything counted here
# --------------------------------------------------------------------------

def sides_by_turning(c, path) -> list[set[int]]:
    """What lies to the left and to the right of the inner vertices of the path, and all that hangs on it."""
    sides = [set(), set()]
    for a, v, b in zip(path, path[1:], path[2:]):
        row = c.adj[v]
        turned = row[row.index(a):] + row[:row.index(a)]
        at = turned.index(b)
        sides[0] |= set(turned[1:at])
        sides[1] |= set(turned[at + 1:])
    for side in sides:
        side -= set(path)
        todo = list(side)
        while todo:
            for y in c.adj[todo.pop()]:
                if y not in path and y not in side:
                    side.add(y)
                    todo.append(y)
    return sides


def second_lemma_c(different: list[str], merged: list[str], k: int) -> bool:
    """Do the rows prove Lemma F for this k?"""
    c = fans.fan(k)
    K = set(range(c.r + 1, c.n + 1))
    meet = lambda x, y: bool(set(c.adj[x]) & set(c.adj[y]) & K)
    apart: set = set()
    for kind, rows in ((3, different), (4, merged)):
        found = set()
        for row in rows:
            for u, w, path, sides in fans.instances(row, k):
                if max(u, w) > c.r or (u - w) % c.r in (0, 1, c.r - 1):
                    return False
                if sides is None:
                    if kind == 4 or path[0] not in K or not {u, w} <= set(c.adj[path[0]]):
                        return False
                    found.add(frozenset((u, w)))
                    continue
                inner = path[1:-1]
                if (path[0], path[-1]) != (u, w) or len(set(path)) < len(path) or not set(inner) <= K \
                        or any(y not in c.adj[x] for x, y in zip(path, path[1:])):
                    return False
                length = len(path) - 1
                if length > (5 if kind == 3 else 4) or length < (3 if kind == 3 else 2):
                    return False
                wanted = 2 if length == (5 if kind == 3 else 4) else 1
                true = sides_by_turning(c, path)
                if not any(set(a) <= x and set(b) <= y for a, b in [sides] for x, y in (true, true[::-1])):
                    return False
                for side in sides:
                    ring = [y for y in side if y not in K]
                    if len(set(side)) < len(side):
                        return False
                    for y in ring:
                        if not set(c.adj[y]) & set(inner):
                            return False
                        ends = [meet(y, z) or kind == 4 and frozenset((y, z)) in apart for z in (u, w)]
                        if not (any(ends) if kind == 3 else all(ends)):
                            return False
                    pair = any(meet(x, y) for x, y in combinations(ring, 2))
                    if len(side) - len(ring) + (2 if pair else len(ring) > 0) < wanted:
                        return False
                found.add(frozenset((u, w)))
        if len(found) != c.r * (c.r - 3) // 2:      # all pairs that are not neighbours on the ring
            return False
        apart = found
    return True


def other_names(name: str) -> list[str]:
    """The names next to this one: a subscript one more or less, or another of p, q, t, h."""
    if name in "pqth":
        return [x for x in "pqth" if x != name]
    letter, rest = name[0], name[1:]
    if rest[-1] in SUBSCRIPTS:
        n = SUBSCRIPTS.index(rest[-1])
        new = [rest[:-1] + SUBSCRIPTS[m] for m in (n - 1, n + 1) if m >= 0]
    else:
        new = [rest + "₊₁"]
    return [letter + x for x in new] + ["xv"["vx".index(letter)] + rest]


def changed_rows(row: str):
    cells = [x.strip() for x in row.strip("|").split("|")]
    make = lambda i, new: "| " + " | ".join(cells[:i] + [new] + cells[i + 1:]) + " |"
    for i in (0, 2, 3):
        for m in re.finditer(r"[xv][₀-₉ᵢⱼ₊]+|\b[pqth]\b", cells[i]):
            for new in other_names(m[0]):
                yield make(i, cells[i][:m.start()] + new + cells[i][m.end():])
            fewer = re.sub(r"^, |, $", "", cells[i][:m.start()] + cells[i][m.end():]).replace(", , ", ", ").replace("; , ", "; ")
            yield make(i, fewer.replace(", ; ", "; "))
    for m in re.finditer(r"\d", cells[1]):
        for n in (int(m[0]) - 1, int(m[0]) + 1):
            if n >= 0:
                yield make(1, cells[1][:m.start()] + str(n) + cells[1][m.end():])


def damage_lemma_f(text: str) -> None:
    tables = [marked(text, name)[2:] for name in ("DIFFERENT", "MERGED")]

    def compare(new, what: str) -> None:
        def run():
            for k in SHORT:
                fans.check_lemma_f(*new, k)

        def second() -> bool:
            try:
                return all(second_lemma_c(*new, k) for k in SHORT)
            except Rejected:                        # the names could not be read
                return False
        good = second()
        try:
            run()
            passed = True
        except Rejected:
            passed = False
        need(good == passed, "test", f"the two programs for Lemma C do not agree: {what}")
        refused(run, {"path", "count", "pairs", "missing", "format"}, f"Lemma F: {what}", lambda: good)

    need(all(second_lemma_c(*tables, k) for k in fans.KS), "test", "Lemma F by the second program")
    for t in (0, 1):
        for j, row in enumerate(tables[t]):
            put = lambda new: [tables[s] if s != t else tables[t][:j] + new + tables[t][j + 1:] for s in (0, 1)]
            compare(put([]), f"deleted: {row}")
            for new in changed_rows(row):
                if new != row:
                    compare(put([new]), f"{row} -> {new}")


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------

def damage_draft(text: str, proofs, found, said, rng) -> None:
    def bad(new, what, reasons=frozenset({"draft"}), run=None):
        need(new != text, "test", f"nothing changed: {what}")
        refused(lambda: (run or (lambda t: fans.check_draft(t, proofs, found, said)))(new), set(reasons), f"draft: {what}")

    for name in ("STATUS", "LISTS", "PATHS 567", "LIST 567"):
        a, b = text.index(f"<!-- BEGIN {name} -->"), text.index(f"<!-- END {name} -->")
        block = text[a:b].split("\n")
        for j, ln in enumerate(block):
            if j == 0 or not ln.strip() or ln == "```":
                continue
            join = lambda new: text[:a] + "\n".join(block[:j] + new + block[j + 1:]) + text[b:]
            bad(join([]), f"{name}: line deleted: {ln}")
            words = list(re.finditer(r"\w+", ln))
            for m in words if name in ("STATUS", "LISTS") else rng.sample(words, 1) if words else ():
                bad(join([ln[:m.start()] + ("7" if m[0] != "7" else "8") + ln[m.end():]]), f"{name}: {m[0]} in {ln}")
        bad(text.replace(f"<!-- END {name} -->", ""), f"{name}: mark")

    bad(text.replace("| **not proved here** (", "| **proved here** ("), "STATUS: not proved -> proved")

    def uniform(new):
        for k in SHORT:
            fans.check_theorem_u(new, k)

    a, b = text.index("<!-- BEGIN UNIFORM -->"), text.index("<!-- END UNIFORM -->")
    for m in re.finditer(r"[xv][₀-₉]|x_k|\b[qtabcd]\b(?! \|)|\d(?=m)|(?<=\+ )\d", text[a:b]):
        if text[a:b][:m.start()].count("\n") < 3:
            continue                                # the head
        old = m[0]
        new = other_names(old)[1] if old[-1] in SUBSCRIPTS[1:] else "x₁" if old == "x_k" else str(int(old) + 1) \
            if old.isdigit() else "p" if old in "qt" else "abcd"["abcd".index(old) - 1]
        bad(text[:a + m.start()] + new + text[a + m.end():], f"Theorem U: {old} -> {new} at {m.start()}",
            {"format", "merge", "crossing", "missing", "words", "states"}, uniform)

    for old in ("**60** things to check, word by word 96", "word by word 96", "(69, word by word 104)", "has 38 (word by word 54)",
                "for 26 has 78 (word by word 92)", "are left: 56 for 567", "49 for 324", "has 77 (word by word 91)",
                "second 80 (word by word 107)", "list with 106 (word by word 154)", "checked for 3 ≤ k ≤ 12",
                "54 words are allowed", "34 extend", "with 5 colourings", "20 words left over", "*Merge* {1, 3, 5} and {7, 10}",
                "need 4 rounds for k = 3", "3 to 4 for k = 6", "for k = 5 one needs 4 rounds and not 3", "fives 5, 16, 50", "12683", "are 688 cases", "all 625 patterns", "for the 5130 words", "13, 5444 swaps", "in 273687 pairs",
                "9 and 11, 90 words", "in 1 case, and in 7, 49", "`src/test_fans.py`"):
        need(m := re.search(re.escape(old).replace(r"\ ", r"\s+"), text), "test", f"the draft does not have {old!r}")
        at = re.search(r"\d", m[0])
        new = m[0].replace("test_", "tset_") if at is None else \
            m[0][:at.start()] + str((int(at[0]) + 1) % 10) + m[0][at.end():]
        bad(text.replace(m[0], new), old)


# --------------------------------------------------------------------------
# section 8
# --------------------------------------------------------------------------

REASONS = {"format", "family", "claim", "swap", "circle"}


def damage_section_eight(text: str) -> None:
    ks = [k for k in SHORT if k % 2]
    run = lambda new: eight.follow_proofs(new, ks)
    run(text)
    a, b = text.index("<!-- BEGIN FAMILIES -->"), text.index("<!-- END FAMILIES -->")
    lines = text[a:b].split("\n")
    changes = []
    for j, ln in enumerate(lines):
        if j < 3 or not ln.strip():
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", ln)[1:-1]]
        make = lambda i, new: "| " + " | ".join(cells[:i] + [new] + cells[i + 1:]) + " |"
        new = [(None, "row deleted")]
        for m in re.finditer("[abcd]", cells[1]):
            new += [(make(1, cells[1][:m.start()] + y + cells[1][m.end():]), "front") for y in "abcd" if y != m[0]]
        name, open_one = cells[0], "open" in cells[5]
        new.append((make(2, "b, c, d" if cells[2] == "b, c" else "b, c"), "labels"))
        new += [(make(3, y), "split") for y in ("ab \\| cd", "ac \\| bd", "ad \\| bc") if y != cells[3] and not open_one]
        for y in ("D4", "Qd", ""):
            if y != cells[4]:
                new.append((make(4, y), "uses"))
        new.append((make(5, "**open**" if not open_one else "not in S (Lemma B1)"), "result"))
        for line, what in new:
            t = text[:a] + "\n".join(lines[:j] + ([] if line is None else [line]) + lines[j + 1:]) + text[b:]
            changes.append((t, f"section 8, {what}: {name}: {line}"))
    for m in re.finditer(r"`([abcd](?: [abcd]){6}) τ′?`\s→\sE\s\(([abcd]),\s([abcd]),\s([abcd])\)", text):
        for g in (2, 3, 4):
            y = "abcd"["abcd".index(m[g]) - 1]
            changes.append((text[:m.start(g)] + y + text[m.end(g):], f"section 8, claim: {m[0]!r}, {g - 1}"))
        for i in range(m.start(1), m.end(1), 2):
            y = "abcd"["abcd".index(text[i]) - 1]
            changes.append((text[:i] + y + text[i + 1:], f"section 8, claim: {m[0]!r}, letter {(i - m.start(1)) // 2 + 1}"))
        changes.append((text[:m.start()] + text[m.end():], f"section 8, claim: {m[0]!r} deleted"))
    for t, what in changes:
        # Step 3 holds with labels d as well, and Lemma B7 for fewer labels: the proof that was followed shows it
        refused(lambda: run(t), REASONS, what, lambda: what.startswith(("section 8, labels: Qt", "section 8, labels: Y")))

    # a proof on a family, a split or labels that are not its own
    table = eight.families(text)

    def wrong(proof: str, family: str, split: str, labels: str) -> None:
        for tail in ("ba", "ca", "da", "bada", "caba"):
            if set(tail) <= set(labels + "a"):
                for p in eight.patterns(table[family].front + tail, split):
                    eight.PROOFS[proof](p, eight.Log(table))
    for args in (("V2", "V2", "ad | bc", "bc"), ("Wb", "Wc", "ac | bd", "bc"), ("X0", "X0", "ad | bc", "bcd"),
                 ("Z", "Z", "ab | cd", "bcd"), ("V1", "V1", "ab | cd", "bcd"), ("Q", "Q", "ac | bd", "bcd"),
                 ("X1", "X1", "ac | bd", "bcd")):
        refused(lambda: wrong(*args), REASONS, f"section 8, other family: {args}")
    fact = lambda w: eight.check_fact([w], len(w) - 4)
    for w in ("dcdcbcaba", "dcacada"):
        refused(lambda: fact(w), {"facts"}, f"section 8, Fact (1): {w}")


def second_way_for_eight(text: str) -> None:
    """The patterns by non-crossing divisions of the arcs, and extensions by the sets of colours along the path."""
    rename = {s: str.maketrans(s[:2] + s[-2:], "abcd") for s in eight.SPLITS}
    words = pairs = 0
    for k in (3, 5, 7, 9):
        for f in eight.families(text).values():
            for w in f.words(k):
                words += 1
                for split in eight.SPLITS:
                    one = {frozenset(p.block.values()) for p in eight.patterns(w, split)}
                    two = {frozenset(frozenset(i for i, y in enumerate(p, 1) if y == b) for b in set(p))
                           for p in second_patterns(w.translate(rename[split]))}
                    need(one == two, "test", f"patterns of {w} for {split}")
                    for p in eight.patterns(w, split):
                        pairs += 1
                        for y in {min(b) for b in p.block.values() if 1 not in b}:
                            u = p.swap(y)
                            need(eight.extends(u) == extends_along(u, k), "test", u)
    print(f"section 8: {words} words with {pairs} patterns, and all swaps of one block, by a second way", flush=True)


# --------------------------------------------------------------------------
# other ways of computing the same
# --------------------------------------------------------------------------

def extends_along(word: str, k: int) -> bool:
    """For every colour of the hub the sets of colours that v1, v2, ... can have, one after the other."""
    p, q, t, x = word[0], word[1], word[2], word[3:]
    for h in set("abcd") - {p, q, t}:
        now = {t}
        for i in range(1, k + 1):
            now = {y for y in set("abcd") - {h, x[i - 1], x[i]} if now - {y}}
        if now - {p}:
            return True
    return False


def second_ways(cfgs, text: str) -> None:
    n = 0
    for k in fans.KS:
        merge, edges, said = fans.reducer(text, k)
        words = [w for w in constant_words(k + 4, merge) if all(w[x - 1] != w[y - 1] for x, y in edges)]
        need(sorted(words) == sorted(allowed_words(k + 4, merge, edges)), "test", f"words for k = {k}")
        need(sorted(w for w in words if not extends_along(w, k)) == sorted(map(standard, said)), "test", f"k = {k}")
        n += len(words)
    print(f"Theorem U: {n} words by a second way", flush=True)
    for k, i in enumerate(fans.FANS, 3):            # the same edges as in the data file, vertex by vertex
        need([set(x) for x in fans.fan(k).adj] == [set(x) for x in cfgs[i - 1].adj], "test", f"fan {k}")
    refused(lambda: fans.check_fans([cfgs[2]] * 633), {"fan"}, "another configuration for the fans")
    some = [fans.fan(k) for k in (3, 4, 5)] + [fans.run_of_fives(n) for n in range(1, 6)]
    for c in some:
        need(rounds(c) == rounds_by_patterns(disc_of(c)), "test", f"rounds for a ring of {c.r}")
    for k in (3, 5):                                # the swaps of one type, also by the tools of section 8
        for w in map(standard, allowed_words(k + 4, (), ())):
            need([{frozenset(map(standard, eight.swaps_of(p))) for p in eight.patterns(w, s)} for s in eight.SPLITS] ==
                 [set(map(frozenset, x)) for x in fans.one_type(w)], "test", f"swaps of one type: {w}")
    for k in (3, 4, 5):                             # around a word that extends, some run shows a word that is settled
        merge, edges, said = fans.reducer(text, k)
        for w in set(allowed_words(k + 4, merge, edges)) - set(map(standard, said)):
            refused(lambda: fans.check_shown(w, k), {"extends", "rounds"}, f"runs around {w}")
    print("rounds for k = 3, 4, 5 and for runs of 1 to 5 fives, by patterns", flush=True)


def main() -> int:
    rng = random.Random(13)

    def section(name: str, run) -> None:
        before = sum(SEEN.values())
        run()
        print(f"{name}: {sum(SEEN.values()) - before} refusals, all as expected", flush=True)

    try:
        cfgs, text = parse(), fans.DRAFT.read_text(encoding="utf-8")
        parts, proofs = fans.parts_text(), fans.read_files()
        lemmas = read_parts(parts)
        found = fans.check_files(cfgs, proofs, lemmas, text)
        said = fans.section_three(text) + eight.section_eight(text)
        fans.check_draft(text, proofs, found, said)
        section("lemmas on parts", lambda: damage_parts(parts, rng, parts[:parts.index("shape S16")].count("\n")))
        for f, p in proofs.items():
            section(f, lambda: damage_configuration(
                cfgs[p.index - 1], (FOLDER / f).read_text(encoding="utf-8"), lemmas, rng,
                lambda c, q, known: check_proof(c, q, known, fans.FILES[f])))
        section("Lemma F", lambda: damage_lemma_f(text))
        section("draft", lambda: damage_draft(text, proofs, found, said, rng))
        section("section 8", lambda: damage_section_eight(text))
        second_ways(cfgs, text)
        second_way_for_eight(text)
        line = f"{sum(SEEN.values())} changes are refused, each for a reason expected; {sum(HARMLESS.values())} more give"
        for said in (line, f"every changed row for {SHORT[0]} ≤ k ≤ {SHORT[-1]}"):
            need(said in " ".join(text.split()), "test", f"the draft does not say: {said}")
    except Rejected as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print("harmless changes, shown to be right:", ", ".join(f"{k} {v}" for k, v in sorted(HARMLESS.items())))
    print("ok")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
