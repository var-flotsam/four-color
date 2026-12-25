"""Check the draft L013: the vertex with a path of fives around it (a fan), Lemma F, Theorem U, Theorem B and the lists.

Usage:
  python -m src.check_fans             everything (well under a minute)
  python -m src.check_fans print       the table of the lists and the numbers of sections 3 and 8, as computed

The exit code is 0 only if all is right. Do not run with python -O. What no program checks stands in the draft, section 7.

The rows of Lemma F and the table of Theorem U are read from the draft and carried out for every k from 3 to 12. The
lists are the files L013-*.txt in results/added_edges/. Their format is described in src/check_added_edges.py, whose
check of a list is used here. Section 8 (Lemma E, Fact (1), Theorem B, Chain C) is checked by src/fans_theorem_b.py, for k up
to 13. The lemmas on parts are those of parts.txt, followed by those of L013-parts.txt.
"""
from __future__ import annotations

import re
import sys
import time
from functools import lru_cache
from itertools import combinations, permutations, product

from .added_edges import (Disc, allowed_words, blocks_of, change_edges, pairings, standard, swap)
from .added_edges_draft import FANS, compare, folding_merge, marked, rounds, table
from .check_added_edges import (FOLDER, LIMIT, ROOT, check_drawable, check_proof, disc_of, read_parts, read_proof,
                                same_list)
from .fans_theorem_b import section_eight
from .merge_walk import Rejected, named_completion, need, path_shows
from .rsst_format import Config, parse
from .stage3_small_identities import partition_is_safe

DRAFT = ROOT / "notes" / "draft-L013-fans.md"
KS = range(3, 13)
RUNS = range(1, 9)                                  # rings of up to 12 vertices
# file -> has it more than LIMIT things to check? In the order of the table of the draft.
FILES = {"L013-567.txt": False, "L013-567-uniform.txt": True, "L013-324-uniform.txt": True, "L013-026-a.txt": True,
         "L013-026-b.txt": True, "L013-622.txt": True}
UNIFORM = {"L013-567-uniform.txt": 6, "L013-324-uniform.txt": 5}


# --------------------------------------------------------------------------
# the fans
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def fan(k: int) -> Config:
    """Fan(k), from the first lines of section 1. Numbers: p, q, t, x0, ..., xk are 1, ..., k+4; then h, v1, ..., vk."""
    v = ["t"] + [f"v{i}" for i in range(1, k + 1)] + ["p"]
    rows = {"h": ["p", "q", "t"] + v[1:-1]}
    for i in range(1, k + 1):
        rows[v[i]] = ["h", v[i - 1], f"x{i - 1}", f"x{i}", v[i + 1]]
    c, number = named_completion(rows, ["p", "q", "t"] + [f"x{i}" for i in range(k + 1)])
    need(number["h"] == k + 5 and all(number[f"v{i}"] == k + 5 + i for i in range(1, k + 1)), "fan", "numbers")
    return c


def check_fans(cfgs) -> None:
    for k, i in enumerate(FANS, 3):
        a, b = fan(k), cfgs[i - 1]
        lists = [(a.adj[v], b.adj[v]) for v in range(a.r + 1, a.n + 1)]
        need((a.r, a.n) == (b.r, b.n) and (all(same_list(x, y) for x, y in lists)
                                           or all(same_list(x[::-1], y) for x, y in lists)), "fan", f"{k}: not {i}")
    print(f"the fans with k = 3, ..., {len(FANS) + 2} are the configurations {', '.join(map(str, FANS))}")


# --------------------------------------------------------------------------
# Lemma F: the rows of the draft
# --------------------------------------------------------------------------

DOWN = str.maketrans("₀₁₂₃₄₅₆₇₈₉₊ᵢⱼ", "0123456789+ij")


class Outside(Exception):
    """A name that does not exist for this k, i, j."""


def number_of(name: str, k: int, i: int, j: int) -> int:
    """The vertex of Fan(k) with this name; v0 is t and v(k+1) is p."""
    if name in ("p", "q", "t", "h"):
        return {"p": 1, "q": 2, "t": 3, "h": k + 5}[name]
    m = re.fullmatch(r"([xv])(?:(\d)|([ij])(?:\+(\d))?)", name.translate(DOWN))
    need(m, "format", f"name {name!r}")
    n = int(m[2]) if m[2] else {"i": i, "j": j}[m[3]] + int(m[4] or 0)
    if n > k + (m[1] == "v"):
        raise Outside
    if m[1] == "x":
        return 4 + n
    return 3 if n == 0 else 1 if n == k + 1 else k + 5 + n


def mirror(k: int, y: int) -> int:
    """The reflection: p and t, x_i and x_(k-i), v_i and v_(k+1-i)."""
    return {1: 3, 2: 2, 3: 1, k + 5: k + 5}.get(y) or (k + 8 - y if y <= k + 4 else 3 * k + 11 - y)


def cases(condition: str, k: int):
    """The pairs i, j with 0 <= i, j <= k that the second column allows; one pair if it is empty."""
    if not condition:
        return [(0, 0)]
    m = re.fullmatch(r"(i|j) ≥ (\d)|j ≥ i \+ (\d)", condition)
    need(m, "format", f"condition {condition!r}")
    if m[1]:
        return [(n, 0) if m[1] == "i" else (0, n) for n in range(int(m[2]), k + 1)]
    return [(i, j) for i in range(k + 1) for j in range(i + int(m[3]), k + 1)]


def instances(row: str, k: int) -> list[tuple]:
    """(end, end, path or common neighbour, sides or None), for all i, j, and the mirror images."""
    cells = [x.strip() for x in row.strip().strip("|").split("|")]
    need(len(cells) == 4, "format", row)
    pair, condition, path, sides = cells
    out = []
    for i, j in cases(condition, k):
        of = lambda text: [number_of(x, k, i, j) for x in text.split(", ")]
        try:
            u, w = of(pair)
        except Outside:                             # x_(i+2) beyond x_k: no such pair
            continue
        except ValueError:
            raise Rejected("format", row) from None
        try:
            if m := re.fullmatch(r"common neighbour (\S+)", path):
                need(not sides, "format", row)
                out.append((u, w, of(m[1]), None))
            else:
                need(sides.count("; ") == 1, "format", row)
                out.append((u, w, of(path), [of(x) for x in sides.split("; ")]))
        except Outside:
            raise Rejected("path", f"{row}: a vertex that does not exist, k = {k}, i = {i}, j = {j}") from None
    need(k > 3 or out, "format", f"a row without a case for k = 3: {row}")
    flip = lambda ys: [mirror(k, y) for y in ys]
    return out + [(*flip((u, w)), flip(path), sides and [flip(s) for s in sides]) for u, w, path, sides in out]


def check_lemma_f(different: list[str], merged: list[str], k: int) -> int:
    """The rows of (1) by C1 and C3, then those of (2) by C4, which may use (1). Returns the number of pairs."""
    c = fan(k)
    near = lambda x, y: (x - y) % c.r in (1, c.r - 1)
    pairs = {frozenset(p) for p in combinations(range(1, c.r + 1), 2) if not near(*p)}
    shown, by_c3 = {"C3": set(), "C4": set()}, []
    for kind, rows in (("C3", different), ("C4", merged)):
        for row in rows:
            for u, w, path, sides in instances(row, k):
                what = f"k = {k}: {row}"
                need(frozenset((u, w)) in pairs, "pairs", what)
                if sides is None:                   # C1
                    need(kind == "C3" and c.r < path[0] <= c.n and {u, w} <= set(c.adj[path[0]]), "path", what)
                else:
                    need((path[0], path[-1]) == (u, w), "path", what)
                    need(all(len(set(s)) == len(s) for s in sides), "format", f"{what}: a vertex named twice")
                    need(path_shows(c, path, kind, [set(s) for s in sides], by_c3 if kind == "C4" else ()), "count", what)
                shown[kind].add(frozenset((u, w)))
        need(shown[kind] == pairs, "missing", f"k = {k}, {kind}: {sorted(map(sorted, pairs - shown[kind]))}")
        by_c3 = [set(p) for p in shown[kind]]
    return len(pairs)


def lemma_f(text: str) -> list[int]:
    head = ["| Pair | For | Path | Sides |", "|---|---|---|---|"]
    rows = []
    for name in ("DIFFERENT", "MERGED"):
        lines = marked(text, name)
        need(lines[:2] == head, "format", f"table {name}")
        rows.append(lines[2:])
    return [check_lemma_f(*rows, k) for k in KS]


def check_folding() -> None:
    for k in KS:
        c, merge = fan(k), folding_merge(k + 4)
        check_drawable(c.r, merge, ())
        need(partition_is_safe(c, [[x - 1 for x in b] for b in merge]), "missing", f"folding merge, k = {k}")
        free = set(range(4, c.r + 1)) - {x for b in merge for x in b}
        need(sorted(free) == ([(c.r + 3) // 2, (c.r + 5) // 2] if k % 2 else [k // 2 + 4]), "merge", f"k = {k}: {free}")


# --------------------------------------------------------------------------
# Theorem U
# --------------------------------------------------------------------------

def reducer(text: str, k: int) -> tuple[tuple, tuple, list[str]]:
    """The merge, the added edges and the words for this k, from the table of the draft; words begin with p, q, t."""
    lines = marked(text, "UNIFORM")
    need(len(lines) == 4, "format", "table UNIFORM")
    for line, first in zip(lines[2:], (1, 2)):
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        need(len(cells) == 4 and cells[0] == f"2m + {first}", "format", line)
        if (k - first) % 2 == 0:
            break
    m = (k - first) // 2

    def of(name: str) -> int:
        try:
            return number_of(name, k, 0, 0)
        except Outside:
            raise Rejected("merge", f"k = {k}: no {name}") from None

    merge = []
    for b in re.findall(r"\{(.*?)\}", cells[1]):
        names = b.split(", ")
        if "…" in names:                            # every second x from the first one named to x_k
            a, b2 = of(names[0]), of(names[1])
            need(names[2:] == ["…", "x_k"], "format", line)
            merge.append(tuple(range(a, k + 5, max(b2 - a, 1))))
            need(b2 > a and merge[-1][-1:] == (k + 4,), "merge", f"k = {k}: {line}")
        else:
            merge.append(tuple(of(x) for x in names))
    edges = tuple(tuple(of(x) for x in e.split("–")) for e in cells[2].split(", "))
    f = re.fullmatch(r"([abcd](?: [abcd])*), then m times e a", cells[3])
    need(f, "format", line)
    start = f[1].replace(" ", "")
    return tuple(merge), edges, [start + "".join(e + "a" for e in es) for es in product("bc", repeat=m)]


def follow(word: str, k: int) -> bool:
    """Steps (i) to (iv) of the proof with the hub in the colour a of x_k. After every step the states it states are
    compared with the colours that the five can really have. Returns whether the word extends in this way."""
    p, q, t, x = word[0], word[1], word[2], word[3:]
    a = x[k]
    need(a not in (p, q, t), "states", f"{word}: the hub cannot have the colour of x_k")
    others = lambda *used: {y for y in "abcd" if y not in used}
    true, now = [None], {t}
    for i in range(1, k + 1):
        now = {y for y in others(a, x[i - 1], x[i]) if now - {y}}
        true.append(now)
    if k % 2:
        need(len({a, t, x[0]}) == 3, "states", word)
        i, states = 1, others(a, t, x[0])
    else:
        i, states = 2, others(a, t) if x[0] == a else {x[0]}
    need(true[i] == states, "states", f"{word}: (i)")
    while i < k:
        e = x[i + 1]
        need(x[i] == x[i + 2] == a != e, "states", f"{word}: labels of v{i + 1}, v{i + 2}")
        new = set().union(*({s} if s != e else others(a, e) for s in states))
        need(true[i + 2] == new, "states", f"{word}: (ii) at v{i + 1}, v{i + 2}")
        need(len(states) < 2 or len(new) >= 2, "states", f"{word}: (iii)")
        i, states = i + 2, new
    need(i == k and states, "states", word)
    return bool(states - {p})


def check_theorem_u(text: str, k: int) -> tuple[int, list[str]]:
    c = fan(k)
    merge, edges, said = reducer(text, k)
    check_drawable(c.r, merge, edges)               # with Lemma F this is all that Lemma 1 of L012 needs
    need(partition_is_safe(c, [[x - 1 for x in b] for b in merge]), "missing", f"k = {k}: the merge is not safe")
    disc = disc_of(c)
    words = allowed_words(c.r, merge, edges)
    left = [w for w in words if not disc.extends(w)]
    for w in words:
        need(follow(w, k) == (w not in left), "states", f"k = {k}: {w}")
    said = sorted(map(standard, said))
    need(len(set(said)) == len(said) == 2 ** ((k - 1) // 2) and said == sorted(left), "words",
         f"k = {k}: left over are {sorted(left)}")
    return len(words), said


# --------------------------------------------------------------------------
# section 3: what is known for all words on the ring
# --------------------------------------------------------------------------

def run_of_fives(n: int) -> Config:
    """A run of n fives as a part. Ring: the hub, the left neighbour, x0, ..., xn, the right neighbour."""
    r = n + 4
    adj: list[list[int]] = [[] for _ in range(r + n + 1)]
    for i in range(1, n + 1):
        adj[r + i] = [1, 2 if i == 1 else r + i - 1, 2 + i, 3 + i, r if i == n else r + i + 1]
    for y in range(1, r + 1):
        adj[y] = [y % r + 1, (y - 2) % r + 1] + [v for v in range(r + 1, r + n + 1) if y in adj[v]]
    Disc(r, {v: adj[v] for v in range(r + 1, r + n + 1)}).check()
    return Config(0, "", r + n, r, 0, 0, [], adj, [0] * (r + n))


def check_rounds(text: str) -> str:
    """Every word on the ring falls; the rounds that the words of Theorem U need, as the draft says it."""
    out = []
    for k in range(3, len(FANS) + 3):
        when = rounds(fan(k))
        need(None not in when.values(), "rounds", f"k = {k}: a word never falls")
        own = {when[standard(w)] for w in reducer(text, k)[2]}
        out.append(" to ".join(map(str, sorted({min(own), max(own)}))) + " rounds" * (k == 3) + f" for k = {k}")
    return "The words of Theorem U need " + ", ".join(out[:-1]) + " and " + out[-1] + "."


def one_type(w: str) -> list[list[set]]:
    """For every split and every pattern the words that come from w by swapping blocks of one type only."""
    out = []
    for split in ("ab | cd", "ac | bd", "ad | bc"):
        out.append([])
        for pattern in pairings(len(change_edges(w, split))):
            blocks = blocks_of(w, split, pattern)
            types = [[b for b in blocks if (w[min(b) - 1] in split[:2]) == low] for low in (True, False)]
            out[-1].append({standard(swap(w, split, frozenset().union(*some))) for bs in types
                            for n in range(1, len(bs) + 1) for some in combinations(bs, n)})
    return out


def check_one_type(text: str) -> str:
    """The same rounds if a step swaps blocks of one type only, for k = 3, 4, 5: which words of Theorem U need more."""
    out = []
    for k in (3, 4, 5):
        c, disc = fan(k), disc_of(fan(k))
        words = [standard(w) for w in allowed_words(k + 4, (), ())]
        when = {w: 0 for w in words if disc.extends(w)}
        left, n = {w: one_type(w) for w in words if w not in when}, 0
        while left:
            n += 1
            now = [w for w, splits in left.items() if any(all(any(v in when for v in some) for some in pats) for pats in splits)]
            need(now, "rounds", f"k = {k}: {len(left)} words never fall by swaps of one type")
            for w in now:
                when[w] = n
                del left[w]
        mixed = rounds(c)
        out.append([(mixed[w], when[w]) for w in map(standard, reducer(text, k)[2]) if mixed[w] != when[w]])
    need(out == [[], [(3, 4)], [(3, 4)]], "rounds", f"swaps of one type: {out}")
    return "for k = 3 no word of Theorem U needs more, for k = 4 and for k = 5 one needs 4 rounds and not 3"


@lru_cache(maxsize=None)
def rounds_of_run(n: int) -> dict:
    return rounds(run_of_fives(n))


def check_shown(w: str, k: int) -> int:
    """That no run of fives with the hub coloured refutes w directly, and that no word shown on the ring of a run extends
    to it (then w would extend to K). Returns the number of pairs of a run and a word shown there."""
    c, seen = fan(k), set()
    ring, fives = dict(enumerate(w, 1)), range(k + 6, 2 * k + 6)
    for h in sorted(set("abcd") - set(w[:3])):
        for first, last in combinations(range(k + 6, 2 * k + 7), 2):
            run = range(first, last)                # the other fives get all colours that fit
            rest = [v for v in fives if v not in run]
            for some in product("abcd", repeat=len(rest)):
                col = {**ring, k + 5: h, **dict(zip(rest, some))}
                if any(col[v] == col.get(y) for v in rest for y in c.adj[v]):
                    continue
                n, i = len(run), first - (k + 5)
                left = col[first - 1] if i > 1 else col[3]
                right = col[last] if last < 2 * k + 6 else col[1]
                shown = standard(h + left + "".join(col[4 + y] for y in range(i - 1, i + n)) + right)
                when = rounds_of_run(n)[shown]      # 0: it extends; None: it neither extends nor ever falls
                need(when is None, "extends" if when == 0 else "rounds", f"k = {k}: {w}, a run shows {shown}: {when}")
                seen.add((first, last, shown))
    return len(seen)


def check_runs(text: str) -> tuple[list[int], int]:
    """The numbers of words that neither extend nor ever fall, for runs of 1, 2, ... fives; and the number of cases in
    which a run shows a word around a word of Theorem U, none of them refuted or extending."""
    never = [sum(v is None for v in rounds_of_run(n).values()) for n in RUNS]
    return never, sum(check_shown(w, k) for k in KS if k <= max(RUNS) for w in reducer(text, k)[2])


def section_three(text: str) -> list[str]:
    """What the draft has to say on rounds and runs."""
    never, cases_shown = check_runs(text)
    return [check_rounds(text), check_one_type(text), f"for runs of 1, …, {RUNS[-1]} fives {', '.join(map(str, never))}.",
            f"For {KS[0]} ≤ k ≤ {RUNS[-1]} these are {cases_shown} cases"]


def check_facts(text: str) -> None:
    """Section 3, fact (2) for odd k up to 11, and the belief in the record that was wrong. Fact (1) is in section 8."""
    for k in (3, 5, 7, 9, 11):
        disc = disc_of(fan(k))
        for ls in product("bcd", repeat=(k + 1) // 2):
            w = "dca" + "".join(x + "a" for x in ls)
            need(disc.extends(w) == (set(ls[1:]) == {"b"} and ls[0] != "c"), "facts", f"(2), k = {k}, {w}")
    disc, w, wrong = disc_of(fan(3)), "dcacaca", 0
    for pattern in pairings(len(change_edges(w, "ab | cd"))):
        blocks = blocks_of(w, "ab | cd", pattern)
        if not any({3, 7} <= b for b in blocks):    # t and x_3 in different blocks
            wrong += not any(disc.extends(swap(w, "ab | cd", frozenset().union(*some)))
                             for n in range(1, len(blocks) + 1) for some in combinations(blocks, n))
    need(wrong, "facts", "the belief that was wrong")


# --------------------------------------------------------------------------
# the lists
# --------------------------------------------------------------------------

def fewest_colourings(c: Config, p) -> int:
    """A set of words that extend, as large as possible, no two of them by one colouring of K (up to renaming the
    colours). So many colourings are needed at least."""
    disc, ways = disc_of(c), [dict(zip("abcd", x)) for x in permutations("abcd")]
    words = [w for w in allowed_words(c.r, p.merge, p.edges) if disc.extends(w)]
    free = set()

    def go(col: dict) -> None:
        if len(col) == len(disc.vertices):
            free.add(tuple(frozenset("abcd") - {col[v] for v in disc.vertices if y in disc.lists[v]}
                           for y in range(1, c.r + 1)))
            return
        v = disc.vertices[len(col)]
        for x in "abcd"[:len(set(col.values())) + 1]:
            if all(col.get(y) != x for y in disc.lists[v]):
                go({**col, v: x})

    go({})
    near = [{i} for i in range(len(words))]
    for f in free:
        together = {i for i, w in enumerate(words) if any(all(g[x] in s for x, s in zip(w, f)) for g in ways)}
        for i in together:
            near[i] |= together
    best = 0

    def grow(n: int, rest: set) -> None:
        nonlocal best
        best = max(best, n)
        if n + len(rest) > best and rest:
            i = min(rest, key=lambda i: (len(near[i] & rest), i))
            for j in sorted(near[i] & rest):        # i or one of its neighbours is in every largest set
                grow(n + 1, rest - near[j])

    grow(0, set(range(len(words))))
    return best


def parts_text() -> str:
    return "".join((FOLDER / f).read_text(encoding="utf-8") for f in ("parts.txt", "L013-parts.txt"))


def read_files() -> dict:
    names = {f.name for f in FOLDER.glob("L013-*.txt")} - {"L013-parts.txt"}
    need(names == set(FILES), "format", f"the files are {sorted(names)}")
    proofs = {}
    for f in FILES:
        proofs[f] = read_proof((FOLDER / f).read_text(encoding="utf-8"))
        need(f.startswith(f"L013-{proofs[f].index:03}"), "format", f"file name {f}")
    return proofs


def check_files(cfgs, proofs, lemmas, text: str) -> dict:
    found = {}
    for f, p in proofs.items():
        c = cfgs[p.index - 1]
        found[f] = check_proof(c, p, lemmas, FILES[f])
        found[f]["colourings"] = sum("allows" in ln for ln in p.sections["words"])
        found[f]["fewest"] = fewest_colourings(c, p)
        need(found[f]["fewest"] == found[f]["colourings"], "count", f"{f}: colourings")
        if f in UNIFORM:
            merge, edges, words = reducer(text, UNIFORM[f])
            left = [w for ln in p.sections["left over"] for w in ln.split()]
            need((p.merge, p.edges, sorted(left)) == (merge, edges, sorted(map(standard, words))), "words",
                 f"{f}: not the reducer of Theorem U")
    used = set().union(*(x["used"] for x in found.values()))
    need({x for x in lemmas if int(x[1:]) > 35} <= used, "lemmas", "a lemma of L013-parts.txt is not used")
    return found


def lists_table(proofs, found) -> list[str]:
    rows = []
    for f, p in proofs.items():
        x, m = found[f], re.search(r", (\d+) lines(?:, (\d+) lines of)?", p.sections["count"][0])
        rows.append([str(p.index) + " (candidate)" * (f in ("L013-026-a.txt", "L013-026-b.txt", "L013-622.txt")),
                     f"`{f}`", str(x["words"]), str(x["left"]), str(x["pairs"]), str(x["colourings"]), m[1], m[2],
                     str(x["total"]), str(x["by_word"])])
    return table(["Configuration", "File", "Words", "Not extending", "Pairs", "Colourings", "Lines", "Lines of lemmas",
                  "List", "Word by word"], rows)


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------

def status_table(x: dict) -> list[str]:
    """The table at the head of the draft. Computed are only the range of k and the numbers for 567; the rest is a copy,
    there so that a change of a status in the draft does not go unnoticed."""
    checked = f"checked for {KS[0]} ≤ k ≤ {KS[-1]}"
    return table(["What", "Statement", "Status"], [
        ["Lemma F", "for every k ≥ 3 all ring vertices of Fan(k) have different images, and every proper non-crossing merge "
         "is safe", f"hand proof for all k; every row {checked}"],
        ["Theorem U", "for every k ≥ 3, S contains one of 2^m explicit words, m = ⌊(k − 1)/2⌋",
         f"hand proof for all k; {checked}"],
        ["Fact (1)", "in a word of Theorem U, for two of the splits, any non-empty swap of arcs of the type of p without that of p gives "
         "a word that extends", "hand proof for all k (section 8)"],
        ["Theorem B", "for every odd k ≥ 3, no word of Theorem U that begins with e₁ = b is in S", "hand proof for all odd k "
         "(section 8)"],
        ["Chain C", "for every odd k ≥ 3, S contains a word of the family Qx or of the family Qd", "hand proof for all odd k "
         "(section 8); that neither family has a word in S is **not proved**, and by L016 no longer needed"],
        ["**567**", "not in a minimal counterexample",
         f"list with **{x['total']}** things to check, word by word {x['by_word']} (section 4)"],
        ["324", "the same", "proved in L012, and in words in the later draft L016; here a second list, longer (section 5)"],
        ["26, 622", "the same, by complete lists above the limit", "**the lists are candidates only** (section 5); 622 is proved "
         "in words in the later draft L016"],
        ["633", "the same, by a machine check only: every word on the ring extends or falls (section 3)",
         "**no proof for a reader here**, and no list is kept; proved in the later draft L017, by cases checked by program"],
        ["all fans", "reducible for every k", "**not proved here** (sections 3 and 8); proved in the later drafts "
         "L016 for all odd k and L017 for all even k ≥ 8, and by the lists for 24 and 567"]])


def check_draft(text: str, proofs, found, computed: list[str]) -> None:
    compare(text, "STATUS", status_table(found["L013-567.txt"]))
    compare(text, "LISTS", lists_table(proofs, found))
    p = proofs["L013-567.txt"]
    s = p.sections
    compare(text, "PATHS 567", ["| Pair | Path | Counted on the two sides |", "|---|---|---|"] + s["paths"])
    compare(text, "LIST 567", s["list"] + ["count"] + s["count"])
    flat = " ".join(text.split())
    x, y, z = (found[f] for f in ("L013-567.txt", "L013-567-uniform.txt", "L013-324-uniform.txt"))
    a, b, six = (found[f] for f in ("L013-026-a.txt", "L013-026-b.txt", "L013-622.txt"))
    first = lambda i, end="": read_proof((FOLDER / f"configuration-{i:03}.txt").read_text(encoding="utf-8")).sections["count"]
    older = {i: (first(i)[0].split(": ")[-1], first(i)[1].split(": ")[-1]) for i in (26, 324, 567)}
    without = lambda q: q["total"] - q["pairs"] - q["colourings"] - 1
    need("by symmetry" not in s, "draft", "567: symmetry")
    need(p.merge == ((1, 3, 5), (7, 10)) and not p.edges, "draft", "the merge for 567")
    for said in (
        f"**{x['total']}** things to check, word by word {x['by_word']}",
        "*Merge* {1, 3, 5} and {7, 10}; no added edges.",
        f"({older[567][0]}, word by word {older[567][1]})",
        f"has {older[324][0]} (word by word {older[324][1]})",
        f"candidate of L012 for 26 has {older[26][0]} (word by word {older[26][1]})",
        f"only the lines are left: {without(y)} for 567 and {without(z)} for 324",
        f"The shortest list kept here for 26 has {a['total']} (word by word {a['by_word']})",
        f"the second {b['total']} (word by word {b['by_word']})",
        f"For 622 there is a list with {six['total']} (word by word {six['by_word']})",
        f"checked for {KS[0]} ≤ k ≤ {KS[-1]}",
        f"{x['words']} words are allowed by the merge; {x['words'] - x['left']} extend, with {x['colourings']} colourings",
        f"and the {x['left']} words left over stand in `results/added_edges/L013-567.txt`",
        *computed,
    ):
        need(said in flat, "draft", f"the draft does not say: {said}")
    need(x["by_word"] > LIMIT >= x["total"], "draft", "567 is within the limit by the first count only")
    for name in re.findall(r"`(src/\w+\.py|results/[\w/.-]+)`", text):
        need((ROOT / name).exists(), "draft", f"{name} does not exist")


def main(args: list[str]) -> int:
    if args not in ([], ["print"]):
        print(__doc__)
        return 2
    t = time.time()
    try:
        cfgs, text = parse(), DRAFT.read_text(encoding="utf-8")
        check_fans(cfgs)
        pairs = lemma_f(text)
        print(f"Lemma F: the rows of the draft give all pairs, {pairs[0]} for k = {KS[0]} to {pairs[-1]} for k = {KS[-1]}")
        check_folding()
        print(f"the folding merge is proper, drawable and safe for the same k; {time.time() - t:.1f} s", flush=True)
        for k in KS:
            words, left = check_theorem_u(text, k)
            print(f"Theorem U, k = {k}: {words} words, {len(left)} do not extend, as said; steps (i) to (iv) followed")
        print(f"{time.time() - t:.1f} s", flush=True)
        check_facts(text)
        print("section 3: fact (2) for odd k up to 11")
        said = section_three(text)
        print(f"section 3: rounds for k up to 8, runs of up to {RUNS[-1]} fives; {time.time() - t:.1f} s", flush=True)
        said += section_eight(text)
        print(f"section 8: {'; '.join(said[4:])}; {time.time() - t:.1f} s", flush=True)
        lemmas, proofs = read_parts(parts_text()), read_files()
        found = check_files(cfgs, proofs, lemmas, text)
        for f, x in found.items():
            print(f"{f}: {x['words']} words, {x['left']} left over, {x['total']} things to check, word by word "
                  f"{x['by_word']}; {x['colourings']} colourings, fewer are not possible")
        if args:
            print("\n".join(["", *lists_table(proofs, found), "", *said]))
            return 0
        check_draft(text, proofs, found, said)
        print("draft: tables, the list for 567 and the numbers named: as in the files or as computed")
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
