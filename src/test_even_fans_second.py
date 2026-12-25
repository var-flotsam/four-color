"""Second ways and damage tests for src/check_even_fans_second.py. The draft is L020.

Usage:
  python -m src.test_even_fans_second [kmax]     words for even k from 8 to kmax, default 14, then the damage tests (one to two minutes;
                                                 16 or 18 takes a little longer)
  python -m src.test_even_fans_second words [kmax]   without the damage tests

1. Second ways, by explicit words and from the definitions. The code of this part shares nothing with src/check_even_fans_second.py, also
   not the reading of the draft. "Extends" along the path of fives against trying all colours; Theorem 1 for every short word with 1 to
   7 labels, both sides of the chord; Lemmas A, B and R against "extends"; every word that Lemma 2 allows, and every front that it
   allows with every label set; every word of every row with every partner, for k = 8 and 10 also with every pattern; the list of cases
   line by line. The merge of Lemma 2, written with added edges, against the tests for L012 and L013.
2. Damage. Changes of the program, of the draft and of the list of cases must be refused; a program error is no refusal. A change of
   the rows or of Theorem 1 that is accepted must be a true statement by the word check of part 1.
"""
from __future__ import annotations

import contextlib
import io
import random
import re
import sys
import time
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

from . import check_even_fans_second as second
from .check_added_edges import check_drawable
from .check_fans import fan
from .merge_walk import Rejected as RejectedThere
from .stage3_small_identities import partition_is_safe

ROOT = Path(__file__).resolve().parent.parent
KMAX = 14


class Wrong(Exception):
    pass


def must(ok, *what) -> None:
    if not ok:
        raise Wrong(" ".join(map(str, what)))


# --------------------------------------------------------------------------
# words p q t x0 .. xk, and short words h t x0 .. xm s
# --------------------------------------------------------------------------

def along(hub, first, x) -> set:
    """The colours of the last five of a path that begins next to a vertex of colour first; the fives see x0 x1, x1 x2, ..."""
    now = {first}
    for u, v in zip(x, x[1:]):
        now = {c for c in "abcd" if c not in (hub, u, v) and now - {c}}
    return now


def extends(w: str) -> bool:
    return any(along(h, w[2], w[3:]) - {w[0]} for h in "abcd" if h not in w[:3])


def short_extends(w: str) -> bool:
    return bool(along(w[0], w[1], w[2:-1]) - {w[-1]})


def by_trying(hub, first, x, last) -> bool:
    def go(i, before):
        if i == len(x):
            return before != last
        return any(go(i + 1, c) for c in "abcd" if c not in (hub, x[i - 1], x[i], before))
    return go(1, first)


def proper(w) -> bool:
    return all(w[i] != w[i - 1] for i in range(len(w)))


def check_extends() -> int:
    pick, n = random.Random(1), 0
    for size in (8, 10, 12):
        for _ in range(10000):
            w = "".join(pick.choice("abcd") for _ in range(size))
            if proper(w):
                n += 1
                must(extends(w) == any(by_trying(h, w[2], w[3:], w[0]) for h in "abcd" if h not in w[:3]), "extends", w)
                must(short_extends(w) == by_trying(w[0], w[1], w[2:-1], w[-1]), "short words", w)
    return n


def in_a(c, split) -> bool:
    return c in ("a", split)


def changes(w, split) -> list[int]:
    """The change edges; edge i joins the places i and i + 1."""
    return [i for i in range(len(w)) if in_a(w[i], split) != in_a(w[(i + 1) % len(w)], split)]


def side(n, e, f) -> set[int]:
    return {(e + i) % n for i in range(1, (f - e) % n + 1)}


def swapped(w, split, places, typ) -> str:
    other = [c for c in "bcd" if c != split]
    to = {"a": split, split: "a", other[0]: other[1], other[1]: other[0]}
    return "".join(to[c] if i in places and in_a(c, split) == (typ == "A") else c for i, c in enumerate(w))


def partners(edges, e) -> list[int]:
    i = edges.index(e)
    return [edges[(i + d) % len(edges)] for d in range(1, len(edges), 2)]


def patterns(edges):
    if not edges:
        yield {}
        return
    for g in range(1, len(edges), 2):
        for a in patterns(edges[1:g]):
            for b in patterns(edges[g + 1:]):
                yield {edges[0]: edges[g], edges[g]: edges[0], **a, **b}


def standard(s) -> str:
    name = {}
    return "".join(name.setdefault(c, "abcd-"[len(name)]) for c in s)


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------

def block(text: str, name: str) -> list[str]:
    a, b = f"<!-- BEGIN {name} -->", f"<!-- END {name} -->"
    must(text.count(a) == text.count(b) == 1, "block", name)
    return [ln for ln in text[text.index(a) + len(a):text.index(b)].splitlines() if ln and ln != "```"]


def true_for(condition: str, s: str, labels) -> bool:
    match condition:
        case "s=b or s a label":
            return s == "b" or s in labels
        case "s=c or s a label":
            return s == "c" or s in labels
        case "s a label, s!=b":
            return s in labels and s != "b"
        case "s=d, d a label":
            return s == "d" and "d" in labels
        case "s=c":
            return s == "c"
    raise Wrong(f"unknown condition {condition}")


def read_parts(text: str) -> list[dict]:
    parts = []
    for ln in block(text, "ONEEND"):
        a = ln.split(" | ")
        parts.append(dict(n=int(a[0].split()[1]), type=a[1], condition=a[2], split=a[3][-1], ask=a[4].split()[1], A=a[5].split(" -> ")[0],
                          uses=[int(z) for z in a[6].split()[1:]] if len(a) > 6 else []))
    return parts


def read_rows(text: str) -> list[dict]:
    rows = []
    for ln in block(text, "ROWS"):
        if ln.startswith("ROW"):
            a = ln.split(" | ")
            rows.append(dict(n=int(a[0].split()[1]), split=a[3][-1], pieces=[]))
        elif ln.startswith("  FOR"):
            body, ask = ln[6:].split(" ; ask ")
            pairs = [(z.split(":")[0], frozenset(P)) for z in body.split(" | ") for P in z.split(":")[1].split(",")]
            rows[-1]["pieces"].append(dict(pairs=pairs, ask=ask, answers=[]))
        else:
            names, move = ln.strip().split(" : ", 1)
            if move in ("A", "N"):
                rows[-1]["pieces"][-1]["answers"].append((names.split(), move, None))
            else:
                e2, rest = move[4:].split(" : ")
                sub = [(z.split(" -> ")[0].split(), *z.split(" -> ")[1].split()) for z in rest.split(" ; ")]
                rows[-1]["pieces"][-1]["answers"].append((names.split(), e2, sub))
    return rows


# --------------------------------------------------------------------------
# Theorem 1
# --------------------------------------------------------------------------

def short_name(i, n) -> str:
    return {0: "h|t", 1: "t|x0", 2: "x0|x1", 3: "x1|x2", 4: "x2|x3", n - 2: "xm|s", n - 1: "s|h"}.get(i, "tail")


def check_parts(parts, most: int) -> tuple[int, int]:
    done, words, pairs = {}, 0, 0
    for part in parts:
        before = set().union(*(done[u] for u in part["uses"]))
        mine = done[part["n"]] = set()
        for m in range(1, most + 1):
            for labels in product("bcd", repeat=m):
                for s in "bcd":
                    if not true_for(part["condition"], s, labels):
                        continue
                    w = "a" + part["type"] + "a" + "".join(c + "a" for c in labels) + s
                    words += 1
                    mine.add(standard(w))
                    n, edges = len(w), changes(w, part["split"])
                    e, = [i for i in edges if short_name(i, n) == part["ask"]]
                    for f in partners(edges, e):
                        pairs += 1
                        typ = "A" if short_name(f, n) == part["A"] else "N"
                        z, z2 = (swapped(w, part["split"], side(n, *g), typ) for g in ((e, f), (f, e)))
                        must(standard(z) == standard(z2), "Theorem 1: the two sides differ", w)
                        must(short_extends(z) or standard(z) in before, "Theorem 1, part", part["n"], w, short_name(f, n), z)
    return words, pairs


def part_applies(front, labels, parts) -> bool:
    y, (p, q, t), x = front.split()
    for near, xs, far, ys in ((t, x, p, y[::-1]), (p, y[::-1], t, x)):
        name = {"a": "a", near: "b"}
        for c in xs + "bcd":
            name.setdefault(c, "abcd-"[len(name)])
        typ = "b" + "".join(name[c] for c in xs)
        for part in parts:
            if part["type"] == typ and any(true_for(part["condition"], name[s], {name[c] for c in labels}) for s in along("a", far, ys + "a")):
                return True
    return False


# --------------------------------------------------------------------------
# normal words and families
# --------------------------------------------------------------------------

def odd_places(k):
    return range(6, k + 1, 2)            # x3, x5, .., x_{k-3}


def front_of(w) -> str:
    return f"{w[-3:]} {w[:3]} {w[3:6]}"


def family(front, labels) -> str:
    y, m, x = front.split()
    names = []
    for some in permutations("bcd"):
        d = dict(zip("abcd", ("a", *some)))
        for z in ((y, m, x), (x[::-1], m[::-1], y[::-1])):
            names.append(" ".join("".join(d[c] for c in u) for u in z) + ":" + "".join(sorted(d[c] for c in labels)))
    return min(names)


def family_of(w):
    """Front and label set of a normal word whose tail colour is not at p, q, t, with a for the colour of x3; None for other words."""
    k, a = len(w) - 4, w[6]
    if any(w[i] != a for i in odd_places(k)) or a in w[:3]:
        return None
    d = dict(zip([a] + [c for c in "abcd" if c != a], "abcd"))
    w = "".join(d[c] for c in w)
    return front_of(w), frozenset(w[7:k:2])


def words_of(front, labels, k):
    y, m, x = front.split()
    for some in product(sorted(labels), repeat=k // 2 - 3):
        if set(some) == set(labels):
            yield m + x + "a" + "".join(c + "a" for c in some) + y


def lemma_a(w) -> bool:
    a = w[6]
    left, right = along(a, w[2], w[3:7]), along(a, w[0], w[:-5:-1])
    return a not in w[:3] and bool(left and right) and (len(left | right) > 1 or left <= set(w[7:-4:2]))


def lemma_b(w) -> bool:
    s = w[7]
    return set(w[7:-4:2]) == {s} and s not in w[:3] and any(u != v for u in along(s, w[2], w[3:7]) for v in along(s, w[0], w[:-5:-1]))


def lemma_r(w, hub) -> bool:
    """The conditions of Lemma R, from the left end."""
    x, k = w[3:], len(w) - 4
    if hub in w[:3] or x[3] == hub or x[k - 3] != hub:
        return False
    beta, j = x[3], 2
    while x[2 * j + 1] == beta:
        j += 1
    return (all(x[i] == hub for i in range(4, 2 * j - 1, 2)) and all(x[i] == hub for i in range(2 * j + 1, k - 2, 2)) and x[2 * j] not in (hub, beta)
            and x[2 * j] in along(hub, w[2], x[:4]) and bool(along(hub, w[0], x[:-5:-1]) - {beta}))


def colourings(n):
    """Colourings of a circuit with n vertices, names of the first two colours fixed."""
    def go(w):
        if len(w) == n:
            if w[-1] != w[0]:
                yield w
            return
        for c in "abcd":
            if c != w[-1]:
                yield from go(w + c)
    yield from go("ab")


def check_lemmas(ks) -> str:
    count = Counter()
    for k in ks:
        for w in colourings(k + 4):
            if len({w[i] for i in odd_places(k)}) == 1:
                count["normal"] += 1
                must(extends(w) == (lemma_a(w) or lemma_b(w)), "Lemmas A and B", w)
            for z in (w, w[2::-1] + w[:2:-1]):
                for hub in "abcd":
                    if lemma_r(z, hub):
                        count["r"] += 1
                        must(extends(w), "Lemma R", w)
    return f"{count['normal']} normal words extend exactly if A or B applies, {count['r']} times Lemma R"


# --------------------------------------------------------------------------
# the reducer
# --------------------------------------------------------------------------

def check_merge(k: int) -> None:
    """In the language of L012: the merge x3, x5, .., x_{k-3}, x_k with the edges q-x_k, t-x3, t-x2, x0-x2. Ring numbers: p, q, t, x0, .., xk
    are 1, .., k + 4."""
    merge, edges = ((*range(7, k + 2, 2), k + 4),), ((2, k + 4), (3, 7), (3, 6), (4, 6))
    check_drawable(k + 4, merge, edges)
    must(partition_is_safe(fan(k), [[x - 1 for x in b] for b in merge]), "the merge is not safe", k)


def check_reducer_words(k, parts, settled) -> tuple:
    count = Counter()
    odd = set(odd_places(k)) | {k + 3}

    def go(w):
        i = len(w)
        if i == k + 4:
            count["allowed"] += 1
            if extends(w):
                count["extend"] += 1
                return
            front, labels = family_of(w)
            if part_applies(front, labels, parts):
                count["Theorem 1"] += 1
            else:
                must(family(front, labels) in settled, "Lemma L: word without a row", w)
                count["rows"] += 1
            return
        for c in "bcd" if i in (1, 2) else "a" if i in odd else "abcd":
            if c != w[-1] and not (i == k + 3 and c == w[0]) and not (i == 5 and c in (w[2], w[3])):
                go(w + c)
    go("b")                                             # p = b, x3 = a
    return k, count["allowed"], count["extend"], count["Theorem 1"], count["rows"]


def check_reducer_fronts(parts, settled) -> Counter:
    count = Counter()
    for y2, y1, p, q, t, x0, x1, x2 in product("bcd", "bcd", "bcd", "bcd", "bcd", "abcd", "abcd", "bcd"):
        front = f"{y2}{y1}a {p}{q}{t} {x0}{x1}{x2}"
        if not proper(front.replace(" ", "") + "a") or x2 in (t, x0):
            continue
        for labels in (set(z) for r in (1, 2, 3) for z in combinations("bcd", r)):
            w = next(words_of(front, labels, 12))
            count["all"] += 1
            if part_applies(front, labels, parts):
                count["Theorem 1"] += 1
            elif family(front, labels) in settled:
                count["rows"] += 1
            else:
                must(lemma_a(w) or lemma_b(w), "Lemma L", front, labels)
                count["A" if lemma_a(w) else "B"] += 1
    return count


# --------------------------------------------------------------------------
# the rows, word by word
# --------------------------------------------------------------------------

def edge_name(i, w, split) -> str:
    k = len(w) - 4
    fixed = {0: "p|q", 1: "q|t", 2: "t|x0", 3: "x0|x1", 4: "x1|x2", 5: "x2|x3", k: "xe|y2", k + 1: "y2|y1", k + 2: "y1|y0", k + 3: "y0|p"}
    if i in fixed:
        return fixed[i]
    tail = [j for j in changes(w, split) if 5 < j < k]
    return "T1" if i == tail[0] else "T2" if i == tail[-1] else "tail"


def edge_called(name, w, split, but=()) -> int:
    found = [i for i in changes(w, split) if i not in but and edge_name(i, w, split) == name]
    must(len(found) == 1, "the edge asked about", name, w)
    return found[0]


def inside(n, e, f, e2) -> set[int]:
    """The side of the chord e f on which the edge e2 lies."""
    one = side(n, e, f)
    return one if e2 in one and (e2 + 1) % n in one else side(n, f, e)


def moves(piece, split, w, e, f, seconds):
    """What the piece says for the partner f of e: what is swapped and the new word (two for a rule with one question, with and without
    p), one entry for each second partner. seconds(e2) gives the second partners to look at."""
    n = len(w)
    found = [z for z in piece["answers"] if edge_name(f, w, split) in z[0]]
    must(len(found) == 1, "partner not named, or twice", edge_name(f, w, split), w)
    _, move, sub = found[0]
    if sub is None:
        yield edge_name(f, w, split), {f"{move} {'with' if 0 in side(n, *g) else 'without'} p": swapped(w, split, side(n, *g), move)
                                       for g in ((e, f), (f, e))}
        return
    e2 = edge_called(move, w, split, (e, f))
    near = inside(n, e, f, e2)
    for g in seconds(e2):
        found = [z for z in sub if edge_name(g, w, split) in z[0]]
        must(len(found) == 1, "second partner not named, or twice", edge_name(g, w, split), w)
        beyond = next(z for z in (side(n, e2, g), side(n, g, e2)) if z <= near)
        places = {"beyond-e2": beyond, "between": near - beyond}
        must(found[0][2] in places, "unknown region", found[0][2])
        yield (f"{edge_name(f, w, split)}+{edge_name(g, w, split)}",
               {f"{found[0][1]} {found[0][2]}": swapped(w, split, places[found[0][2]], found[0][1])})


def second_partners(w, split, e, f):
    def some(e2):
        near = inside(len(w), e, f, e2)
        return partners([c for c in changes(w, split) if c not in (e, f) and c in near and (c + 1) % len(w) in near], e2)
    return some


def check_rows(rows, parts, ks) -> tuple[dict, Counter]:
    settled, count = {}, Counter()

    def good(z) -> bool:
        if extends(z):
            return True
        some = family_of(z)
        return some is not None and (family(*some) in settled or part_applies(*some, parts))

    for row in rows:
        split, mine = row["split"], []
        for piece in row["pieces"]:
            for front, labels in piece["pairs"]:
                must(not part_applies(front, labels, parts), "row", row["n"], front, "is a case of Theorem 1")
                mine.append(family(front, labels))
                for k in ks:
                    for w in words_of(front, labels, k):
                        must(proper(w) and not extends(w), "row", row["n"], w, "is no word, or extends")
                        count["words"] += 1
                        e, edges = edge_called(piece["ask"], w, split), changes(w, split)
                        for f in partners(edges, e):
                            for name, new in moves(piece, split, w, e, f, second_partners(w, split, e, f)):
                                count["cases"] += 1
                                must(len({standard(z) for z in new.values()}) == 1, "the two sides differ", w)
                                must(all(map(good, new.values())), "row", row["n"], w, name, new)
                        for pattern in patterns(edges) if k <= 10 else ():
                            count["patterns"] += 1
                            for _, new in moves(piece, split, w, e, pattern[e], lambda e2: [pattern[e2]]):
                                must(all(map(good, new.values())), "row", row["n"], w, "pattern", pattern)
        for z in mine:
            must(z not in settled, "a family stands in two rows", z)
            settled[z] = row["n"]
    return settled, count


# --------------------------------------------------------------------------
# the list of cases, line by line: is the printed reason true of the new word?
# --------------------------------------------------------------------------

def shown(S) -> str:
    return "".join(sorted(set(S))) or "-"


def reason_true(why, z, no, families, parts) -> bool:
    k, x = len(z) - 4, z[3:]
    odd, labels = {x[i] for i in range(3, k - 2, 2)}, set(x[4:k - 3:2])
    if m := re.fullmatch(r"([AB])\[(\w+)\|(\w+)\]", why):
        hub = x[3] if m[1] == "A" else x[4]
        sets = shown(along(hub, z[2], x[:4])), shown(along(hub, z[0], x[:-5:-1]))
        return len(odd) == 1 and sets == (m[2], m[3]) and (lemma_a(z) if m[1] == "A" else lemma_b(z))
    if m := re.fullmatch(r"R\[(\w+)\|(\w+)\] (left|right) end, hub = (\w), beta = (\w), l = (\w)", why):
        left, right = along(m[4], z[2], x[:4]), along(m[4], z[0], x[:-5:-1])
        u = z if m[3] == "left" else z[2::-1] + z[:2:-1]
        end = [i for i in range(3, k - 2, 2) if u[3 + i] == m[4]]
        return (shown(left), shown(right)) == (m[1], m[2]) and lemma_r(u, m[4]) and u[6] == m[5] and u[3 + end[0] - 1] == m[6]
    if m := re.fullmatch(r"Th1\.(\d) (left|right) end, s = (\w)", why):
        if len(odd) != 1 or odd & set(z[:3]):
            return False
        t, xs, p, ys = (z[2], x[:3], z[0], x[:-4:-1]) if m[2] == "left" else (z[0], x[:-4:-1], z[2], x[:3])
        a, = odd
        name = {a: "a", t: "b"}
        for c in xs + "abcd":
            name.setdefault(c, "abcd-"[len(name)])
        part = next(q for q in parts if q["n"] == int(m[1]))
        return (part["type"] == "b" + "".join(name[c] for c in xs) and m[3] in along(a, p, ys + a)
                and true_for(part["condition"], name[m[3]], {name[c] for c in labels}))
    if m := re.fullmatch(r"#(\d+) (\w{3} \w{3} \w{3}) (same colours|\w>\w(?: \w>\w)*)( reflected)?", why):
        d = {c: c for c in "abcd"} | dict(u.split(">") for u in m[3].split() if ">" in u)
        u = "".join(d[c] for c in (z[2::-1] + z[:2:-1] if m[4] else z))
        return (len(odd) == 1 and sorted(d.values()) == list("abcd") and u[6] == "a" and front_of(u) == m[2] and int(m[1]) < no
                and (m[2], frozenset(d[c] for c in labels)) in families.get(int(m[1]), ()))
    return False


def read_cases(cases: str) -> tuple[dict, int]:
    """(row, front, edge asked about, label sets) -> [split, lines]"""
    out, now, n = {}, None, 0
    for ln in cases.rstrip("\n").split("\n"):
        if ln.startswith("ROW"):
            a = ln.split(" | ")
            front, sets = a[1].split(" : ")
            key = int(a[0].split()[1]), front, a[3].split()[1], frozenset(shown(z) for z in sets.split(","))
            must(key not in out, "list of cases: twice", ln)
            now = out[key] = [a[2], []]
        else:
            m = re.fullmatch(r"  (\S+(?: \S+)*), ([AN] \S+(?: p)?) -> (\w{3} \w{3} \w{3})(?: tail (.))?(?:, labels ([a-d,]+))? : (.*)", ln)
            must(m, "list of cases: no such line", ln)
            names, how, shape, tail, labels, why = m.groups()
            n += 1
            reasons = [(u.split(" for ")[0], set(u.split(" for ")[1].split(",")) if " for " in u else None) for u in why.split(" ; ")]
            now[1].append((n, set(names.split()), how, shape, tail or "a", labels.split(",") if labels else [], reasons))
    return out, n


def check_cases(rows, parts, cases: str, ks) -> tuple[int, int]:
    listed, lines = read_cases(cases)
    families = {row["n"]: {z for piece in row["pieces"] for z in piece["pairs"]} for row in rows}
    used, swaps = set(), 0
    keys = set()
    for row in rows:
        split = row["split"]
        for piece in row["pieces"]:
            for front, labels in piece["pairs"]:
                key = row["n"], front, piece["ask"], frozenset(shown(z) for u, z in piece["pairs"] if u == front)
                keys.add(key)
                must(key in listed and listed[key][0] == "a" + split, "list of cases: no entry", row["n"], front)
                for k in ks:
                    for w in words_of(front, labels, k):
                        e = edge_called(piece["ask"], w, split)
                        for f in partners(changes(w, split), e):
                            for name, new in moves(piece, split, w, e, f, second_partners(w, split, e, f)):
                                swaps += 1
                                found = 0
                                for no, names, how, shape, tail, sets, reasons in listed[key][1]:
                                    if name not in names or how not in new:
                                        continue
                                    z = new[how]
                                    odd = {z[i] for i in odd_places(k)}
                                    Q = shown(z[7:k:2])
                                    if front_of(z) != shape or (odd.pop() if len(odd) == 1 else "*") != tail or (tail != "*" and Q not in sets):
                                        continue
                                    found += 1
                                    used |= {(no, name)} | {(no, "labels", Q) for _ in range(tail != "*")}
                                    given = [i for i, (_, some) in enumerate(reasons) if some is None or Q in some]
                                    must(given, "list of cases: row", row["n"], front, w, name, "gives", z, "and no reason is given")
                                    for i in given:                          # every reason that is printed for this word has to be true
                                        used.add((no, i))
                                        must(reason_true(reasons[i][0], z, row["n"], families, parts), "list of cases: row", row["n"], front, w,
                                             name, "gives", z, "false reason", reasons[i][0])
                                must(found == 1, "list of cases: row", row["n"], front, w, name, "gives", new, "lines:", found)
    must(keys == set(listed), "list of cases: other entries")
    if max(ks) >= 12:
        want = {z for _, some in listed.values() for no, names, _, _, _, sets, reasons in some
                for z in [*((no, x) for x in [*names, *range(len(reasons))]), *((no, "labels", Q) for Q in sets)]}
        must(want == used, "list of cases: never needed", sorted(want - used, key=str)[:5])
    return lines, swaps


# --------------------------------------------------------------------------

def words(text: str, cases: str, kmax: int, say) -> None:
    say(f"extends: along the path and by trying the same for {check_extends()} random words, also as short words")
    for k in range(8, 21, 2):
        check_merge(k)
    say("Lemma 2: the merge with its four added edges is drawable and safe by the tests for L012 and L013, k = 8 to 20")
    parts, rows = read_parts(text), read_rows(text)
    n, pairs = check_parts(parts, 7)
    say(f"Theorem 1, 1 to 7 labels: {n} short words, {pairs} pairs of a word and a partner")
    say(f"Lemmas, k = 8, 10: {check_lemmas((8, 10))}")
    ks = range(8, kmax + 1, 2)
    settled, count = check_rows(rows, parts, ks)
    say(f"rows, k = 8 to {kmax}: {len(settled)} families, {count['words']} words, {count['cases']} cases, {count['patterns']} patterns for k = 8, 10")
    for k in ks:
        if k <= 14:
            say("Lemma L, k = {}: {} words allowed, {} extend, {} by Theorem 1, {} in rows".format(*check_reducer_words(k, parts, settled)))
    c = check_reducer_fronts(parts, settled)
    say(f"Lemma L, all fronts in all colours: {c['all']} pairs of a front and a label set, Theorem 1 {c['Theorem 1']}, rows {c['rows']}, A {c['A']}, B {c['B']}")
    small = [k for k in ks if k <= 14]
    lines, swaps = check_cases(rows, parts, cases, small)
    say(f"list of cases, k = 8 to {small[-1]}: {lines} lines, {swaps} swaps of words, each in one line and all its reasons true; nothing in it is idle")


# --------------------------------------------------------------------------
# damage
# --------------------------------------------------------------------------

EDGES = second.NAMES


def refused(run) -> str | None:
    """The reason of the refusal, None if the change is accepted. Any other error stops the test."""
    try:
        run()
    except (second.Rejected, Wrong) as err:
        return str(err)
    return None


class Text:
    """The draft with one block changed."""

    def __init__(self, text: str, name: str):
        a, b = f"<!-- BEGIN {name} -->\n", f"<!-- END {name} -->"
        self.before, rest = text.split(a)
        self.lines, self.after = rest.split(b)[0].split("\n"), rest.split(b)[1]
        self.a, self.b = a, b

    def make(self, new) -> str:
        return self.before + self.a + "\n".join(new) + self.b + self.after


def one_row(text: str, no: int) -> None:
    """The changed row alone, after the rows before it. (The other rows depend on it only through its families, which stay.)"""
    second.check_rows(second.read_rows(text), second.read_parts(text), no)


def all_rows(text: str) -> None:
    parts, uses = second.read_parts(text), set()
    second.check_parts(parts)
    settled, printed = second.check_rows(second.read_rows(text), parts, uses=uses)
    second.left_over(parts, settled, printed)


def damage_rows(text: str, cases: str, pick: random.Random):
    """Yields (kind, description, what to run, the changed draft)."""
    T = Text(text, "ROWS")
    L = T.lines
    row_of = lambda i: int([z for z in L[:i + 1] if z.startswith("ROW")][-1].split()[1])

    def put(i, line):
        return T.make(L[:i] + [line] + L[i + 1:])
    both = lambda new, no: ((lambda: one_row(new, no)), new)
    for i, ln in enumerate(L):
        for m in re.finditer(r"(?: : |-> )([AN])\b", ln):
            yield "a swap letter", f"row {row_of(i)}: {ln.strip()}: letter {ln[:m.start(1)].count(' : ')}", \
                *both(put(i, ln[:m.start(1)] + ("N" if m[1] == "A" else "A") + ln[m.end(1):]), row_of(i))
        if ln.startswith("ROW"):
            for c in "bcd":
                if c != ln[-1]:
                    yield "another split", f"row {row_of(i)}: a{c}", *both(put(i, ln[:-1] + c), row_of(i))
        if ln.startswith("  FOR"):
            body, e = ln.split(" ; ask ")
            f = pick.choice([z for z in EDGES if z != e])
            yield "another first question", f"row {row_of(i)}: ask {f} for {e}", *both(put(i, f"{body} ; ask {f}"), row_of(i))
    for i in range(len(L) - 1):
        if all(re.fullmatch(r"    .* : [AN]", L[j]) for j in (i, i + 1)):
            for a, b in ((i, i + 1), (i + 1, i)):
                names, x = L[a].strip().split(" : ")
                if len(names.split()) > 1:
                    f = pick.choice(names.split())
                    new = L[:]
                    new[a] = f"    {' '.join(z for z in names.split() if z != f)} : {x}"
                    new[b] = L[b].replace(" : ", f" {f} : ")
                    yield "a partner moved", f"row {row_of(i)}: {f} to: {L[b].strip()}", *both(T.make(new), row_of(i))
    starts = [i for i, z in enumerate(L) if z.startswith("ROW")]
    ends = starts[1:] + [max(i for i, z in enumerate(L) if z.startswith("    ")) + 1]
    of = {row_of(i): L[i:j] for i, j in zip(starts, ends)}
    use, no = set(), 0
    for ln in cases.splitlines():
        no = int(ln.split()[1]) if ln.startswith("ROW") else no
        use |= {(no, int(m)) for m in re.findall(r"#(\d+)", ln)}
    for n, m in sorted(use):
        order = [z for z in of if z != n]
        order.insert(order.index(m), n)
        new = L[:starts[0]] + [z for r in order for z in of[r]] + L[ends[-1]:]
        yield "a row before one that it uses", f"row {n} before {m}", *both(T.make(new), n)


def damage_families(text: str, pick: random.Random, many: int):
    """A family left out: some row, or Lemma L, needs it."""
    T = Text(text, "ROWS")
    some = [(i, m) for i, ln in enumerate(T.lines) if ln.startswith("  FOR") for m in re.finditer(r"(?<=[:,])[bcd]+,|,[bcd]+(?=[ ,])", ln)]
    for i, m in pick.sample(some, many):
        ln = T.lines[i]
        new = T.lines[:i] + [ln[:m.start()] + ln[m.end():]] + T.lines[i + 1:]
        yield "a label set left out", f"{ln.strip()[:40]}: {m[0]}", (lambda new=new: all_rows(T.make(new))), T.make(new)


def damage_parts(text: str):
    T = Text(text, "ONEEND")
    other = {1: ["bacb", "bcbc", "bcdb", "bcdc", "babc"], 2: list(second.CONDITIONS), 3: ["split ab", "split ac", "split ad"],
             4: ["ask t|x0", "ask x0|x1", "ask x1|x2"], 5: [f"{z} -> A ; else N" for z in ("h|t", "t|x0", "x0|x1", "x1|x2")]}
    for i, ln in enumerate(T.lines):
        if ln.startswith("PART"):
            x = ln.split(" | ")
            for j, some in other.items():
                for v in some:
                    if v != x[j]:
                        new = T.lines[:i] + [" | ".join(x[:j] + [v] + x[j + 1:])] + T.lines[i + 1:]
                        yield "Theorem 1", f"{x[0].lower()}: {v} for {x[j]}", (lambda new=new: all_rows(T.make(new))), T.make(new)


def damage_cases(text: str, cases: str, pick: random.Random, many: int):
    """Changes in the list of cases, by the word check for k = 8, 10, 12."""
    rows, parts, L = read_rows(text), read_parts(text), cases.rstrip("\n").split("\n")
    at = [i for i, ln in enumerate(L) if ln.startswith("  ")]
    n = 0
    while n < many:
        i, kind = pick.choice(at), ("new front", "reason", "row", "partner", "label set", "swap", "labels")[n % 7]
        left, why = L[i].split(" : ", 1)
        names, new = left.strip().split(" -> ")
        names, how = names.split(", ")
        if kind == "new front":
            j = pick.choice([j for j in range(11) if new[j] != " "])
            new = new[:j] + pick.choice([c for c in "abcd" if c != new[j]]) + new[j + 1:]
        elif kind == "swap":
            how = pick.choice([z for z in ("A with p", "A without p", "A between", "A beyond-e2", "N with p", "N without p", "N between", "N beyond-e2")
                               if z != how])
        elif kind == "labels":
            if ", labels " not in new:
                continue
            new, sets = new.split(", labels ")
            sets = sets.split(",")
            z = pick.choice(["a", "b", "c", "d", "bc", "bd", "cd", "bcd"])
            sets = [u for u in sets if u != z] if z in sets and len(sets) > 1 else sets + [z] if z not in sets else ["ab"]
            new += ", labels " + ",".join(sets)
        elif kind == "partner":
            f = pick.choice(names.split())
            g = pick.choice([z for z in EDGES if z not in names.split()])
            names = " ".join(g if z == f else z for z in names.split())
        else:
            found = list(re.finditer({"reason": r"(?<=[\[|>])[bcd]|(?<== )[bcd]", "row": r"(?<=#)\d+", "label set": r"(?<= for )[bcd,]+"}[kind], why))
            if not found:
                continue
            m = pick.choice(found)
            old = m[0]
            put = pick.choice([c for c in "bcd" if c != old]) if kind == "reason" else pick.choice([str(z) for z in range(1, 35) if str(z) != old]) \
                if kind == "row" else old.split(",", 1)[1] if "," in old else pick.choice([z for z in ("cd", "bcd", "d") if z != old])
            why = why[:m.start()] + put + why[m.end():]
        n += 1
        line = f"  {names}, {how} -> {new} : {why}"
        yield f"list of cases: {kind}", line.strip(), \
            (lambda i=i, line=line: check_cases(rows, parts, "\n".join(L[:i] + [line] + L[i + 1:]), (8, 10, 12))), None


def damage_reasons(text: str, cases: str):
    """A second reason of Lemma R that holds for some tails only. The list had one until the second reader found it: row 7, y0|p."""
    rows, parts, L = read_rows(text), read_parts(text), cases.rstrip("\n").split("\n")
    old = "  y0|p, A without p -> acb cdc acb tail * : R[c|cd] right end, hub = a, beta = b, l = d"
    i, = [i for i, ln in enumerate(L) if ln == old]
    false = "R[cd|c] left end, hub = b, beta = a, l = d"
    for line in (f"{old.split(' : ')[0]} : {false} ; {old.split(' : ')[1]}", f"{old} ; {false}", f"{old.split(' : ')[0]} : {false}"):
        yield "list of cases: a reason that holds for some tails", line.strip(), \
            (lambda line=line: check_cases(rows, parts, "\n".join(L[:i] + [line] + L[i + 1:]), (8, 10, 12))), None


def damage_sentences(text: str):
    """Every number in the sentences of the draft that are compared, one higher (a factor: one in the last digit)."""
    value = {}
    real = second.check_sentences
    second.check_sentences = lambda draft, v: value.update(v)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            second.check(text, second.CASES.read_text(encoding="utf-8"))
    finally:
        second.check_sentences = real
    flat = " ".join(text.split())
    for form, x in zip(second.SENTENCES, second.sentences(value), strict=True):
        at = 0
        for fixed, name in re.findall(r"([^{}]*)\{(\w+)\}", form):
            at = x.index(fixed, at) + len(fixed)
            old = re.match(r"[\d.]*\d", x[at:])[0]
            new = f"{float(old) + 0.1:.1f}" if "." in old else str(int(old) + 1)
            changed = flat.replace(x, x[:at] + new + x[at + len(old):])
            at += len(old)
            must(changed != flat, "test", "nothing changed", x)
            yield "a number in the text", f"{name}: {new} for {old}: {x}", (lambda changed=changed: real(changed, value)), None


def damage_left(text: str, pick: random.Random, many: int):
    """Changes of a letter or number in the tables LEFT and RESULTS; they only have to be noticed."""
    rows, parts = second.read_rows(text), second.read_parts(text)
    table = []
    settled, printed = second.check_rows(rows, parts, table=table)
    want = {"LEFT": second.left_over(parts, settled, printed)[1], "RESULTS": table}
    for n in range(many):
        name = ("LEFT", "RESULTS")[n % 2]
        T = Text(text, name)
        i = pick.choice([i for i, ln in enumerate(T.lines) if re.match(r"\w{3} \w{3}|\| \d", ln)])
        ln = T.lines[i]
        j = pick.choice([j for j, c in enumerate(ln) if c in "abcd123456789"])
        ln = ln[:j] + pick.choice([c for c in ("abcd" if ln[j] in "abcd" else "123456789") if c != ln[j]]) + ln[j + 1:]
        new = T.make(T.lines[:i] + [ln] + T.lines[i + 1:])

        def run(new=new, name=name):
            second.need(second.block(new, name)[2 * (name == "RESULTS"):] == want[name], "draft", "the table", name, "differs")
        yield f"table {name}", ln, run, None


def damage_program():
    """Other sets in the contraction of Lemma 2."""
    real = second.contraction
    m, n = lambda k: real(k)[0], lambda k: real(k)[1]
    hv = lambda i: [("h", f"v{i}"), (f"v{i}", f"x{i}")]
    changed = {
        "x0 in M": lambda k: (m(k) + [("h", "v1"), ("v1", "x0")], [("v2", "x2")]),
        "x2 in M": lambda k: (m(k) + hv(2), [("v1", "x1")]),
        "without v1 in N": lambda k: (m(k), n(k)[1:]),
        "without v2 in N": lambda k: (m(k), n(k)[:1]),
        "x_{k-1} for x_k": lambda k: (m(k)[:-2] + hv(k - 1), n(k)),
        "x_{k-1} and x_k": lambda k: (m(k) + hv(k - 1), n(k)),
        "without h": lambda k: ([e for e in m(k) if "h" not in e], n(k)),
        "t in N": lambda k: (m(k), n(k) + [("v1", "t")])}
    for name, new in changed.items():
        def run(new=new):
            second.contraction = new
            try:
                second.check_contraction(10)
            finally:
                second.contraction = real
        yield "Lemma 2", name, run, None


def true_by_words(new: str) -> None:
    """A change that was accepted: is the changed statement true all the same? By the other program, for k = 8, 10, 12."""
    parts = read_parts(new)
    check_parts(parts, 5)
    settled, _ = check_rows(read_rows(new), parts, (8, 10, 12))
    check_reducer_fronts(parts, settled)


def damage(text: str, cases: str, say) -> tuple[int, list[str]]:
    pick = random.Random(13)
    total, accepted, per_kind = 0, [], Counter()
    for source in (damage_program(), damage_rows(text, cases, pick), damage_families(text, pick, 12), damage_parts(text),
                   damage_cases(text, cases, pick, 84), damage_reasons(text, cases), damage_left(text, pick, 40), damage_sentences(text)):
        for kind, what, run, new in source:
            total += 1
            per_kind[kind] += 1
            if refused(run) is None:
                must(new is not None, "a false change is accepted:", kind, what)
                true_by_words(new)
                accepted.append(f"{kind}: {what}")
    say("false changes tried: " + ", ".join(f"{kind} {n}" for kind, n in per_kind.items()))
    return total, accepted


def main(args: list[str]) -> int:
    only = args[:1] == ["words"]
    args = args[only:]
    if len(args) > 1 or args and not (args[0].isdigit() and int(args[0]) >= 12 and int(args[0]) % 2 == 0):
        print(__doc__)
        return 2
    t = time.time()
    say = lambda x: print(f"{x}; {time.time() - t:.0f} s", flush=True)
    try:
        text, cases = second.DRAFT.read_text(encoding="utf-8"), second.CASES.read_text(encoding="utf-8")
        words(text, cases, int(args[0]) if args else KMAX, say)
        if not only:
            total, accepted = damage(text, cases, say)
            say(f"{total - len(accepted)} of {total} changes refused; accepted, and true by words for k = 8, 10, 12: {'; '.join(accepted)}")
            sentence = f"{total - len(accepted)} of {total} changes of the program, the rows,"
            must(" ".join(text.split()).count(sentence) == 1, "the draft does not say:", sentence)
    except (second.Rejected, Wrong, RejectedThere) as err:
        print("FAILED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
