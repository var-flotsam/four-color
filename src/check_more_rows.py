"""Check the draft L022: more families of configurations with a hub and a row of fives, for every size.

Usage:
  python -m src.check_more_rows [k]        the steps that need a size are carried out for rows of 2m fives, m from m0 to m0 + k; default 3

The exit code is 0 only if all is right.  What no program checks stands in the draft, section 9.

Read are the files results/row_families/*.txt named in FILES below (every line), and from the draft what stands between the marks BEGIN
and END; the rest of its prose is not read, and a false change there is accepted.  What is done for each file:
  [END]                the end piece with a row of 2m fives is a configuration ((K1) to (K5) of L021), and which of the 633 it is;
  [REDUCER], [PATHS]   the conditions of Lemma 7 of L021b (drawing in the hole), and for a new vertex those of Lemma N of the draft;
  [SETS]               only for the theorems in words: the sets J of Lemma 4 of L021 or Lemma 8 of L021b;
  head                 the end piece, s, N and the smallest m are those of the tables, and the number of the theorem is right;
  [FRONTS], [LEMMAS]   WITHOUT A SIZE: every swap of every lemma with every set of labels and of other arcs, and the crossing test.
                       The results are computed again and must be the printed ones, letter by letter.
The proofs in words are written out from the same tables by this program (`in_words`) and compared with the draft, and so are the figures.
The table of the theorems at the top and the table of all statements in section 10 are compared as far as section 9 says.
From src/check_row_families.py come small tools for text and plane graphs, from src/foundation.py the test of (K1) to (K5), from
src/check_foundation.py the reader of notes/outside-families.md.
src/test_more_rows.py does the same on the configurations themselves, in another way.
"""
from __future__ import annotations

import itertools
import re
import sys
import textwrap
import time
from functools import lru_cache

from src import foundation
from src.check_foundation import NOTE, read_table
from src.check_row_families import (LABELS, SETS, SPLITS, Rejected, arc_name, arcs_of, canonical, cells, common, compare, connected, in_order,
                                    marked, names, need, show_labels, show_sets, sides)
from src.rsst_format import parse as rsst

ROOT = foundation.REPO
DRAFT = ROOT / "notes" / "draft-L022-more-rows-of-fives.md"
TABLES = ROOT / "results" / "row_families"
MORE = 3
# key: (file, number of the theorem in the draft, members among the 633 by m)
WORDS = {
    "93": ("rim-7666.txt", 2, {1: 93}), "92": ("rim-6766.txt", 3, {1: 92}), "77": ("rim-65576-two-sixes.txt", 4, {0: 77}),
    "38": ("rim-65576-five.txt", 5, {0: 38}), "12": ("rim-66566.txt", 6, {0: 12})}
WHEELS = {
    "6666": ("wheel-6666.txt", 1, {1: 19}), "655666": ("wheel-655666.txt", 1, {0: 19}), "665566": ("wheel-665566.txt", 1, {0: 19}),
    "65566": ("wheel-65566.txt", 1, {0: 8})}
LONG = {                                                         # shorter tables than those of Theorems 7 to 11 and 20 are in L024
    "409": ("long-409.txt", 12, {0: 326, 1: 409}), "117": ("long-117.txt", 13, {0: 117}), "13": ("long-13-366.txt", 14, {0: 13, 1: 366}),
    "17": ("long-17-385.txt", 15, {0: 17, 1: 385}), "424": ("long-424.txt", 16, {0: 424}), "333": ("long-333.txt", 17, {0: 333}),
    "18": ("long-18-386.txt", 18, {0: 18, 1: 386}), "425": ("long-425.txt", 19, {0: 425})}
REPLACED = (7, 8, 9, 10, 11, 20)
FILES = {**WHEELS, **WORDS, **LONG}
PARTS = ("END", "REDUCER", "PATHS", "SETS", "FRONTS", "LEMMAS")
SPECIAL = ("any label", "L₁", "last label")
APART, DIFFER = "not adjacent", "different"


# --------------------------------------------------------------------------
# reading a file
# --------------------------------------------------------------------------
def arcs_with_r(front: str, pair: str) -> list[list]:
    """arc 0 is the arc of r, written "r"; it goes on to the position 1 if that has a colour of the pair with a"""
    arcs = arcs_of(front, pair)
    return [["r"] + arcs[0]] + arcs[1:] if front[0] in pair else [["r"]] + arcs


def name(arc) -> str:
    return "r" + (arc_name(arc[1:]) if len(arc) > 1 else "") if arc[0] == "r" else arc_name(arc)


def read_lemmas(text: str) -> list[dict]:
    lemmas = []
    for ln in text.splitlines():
        m = re.fullmatch(r"(\d+)\. `([abcd]+)`, (.+); (a[bcd] ∣ [abcd]{2}); arcs (.+)", ln)
        if m:
            need(m[3] in LABELS and m[4] in SPLITS, "lemma", ln)
            arcs = arcs_with_r(m[2], SPLITS[m[4]][0])
            need(" · ".join(map(name, arcs)) == m[5], "arcs", ln)
            lemmas.append(dict(n=int(m[1]), front=m[2], labels=LABELS[m[3]], split=m[4], arcs=arcs, lines=[]))
            continue
        m = re.match(r" +- ([r\d. and]+?)(?:, not with (.+?))? → ", ln)
        need(m and lemmas, "line of a lemma", ln)
        at = {name(a): i for i, a in enumerate(lemmas[-1]["arcs"])}
        swap, avoid = m[1].split(" and "), m[2].split(", ") if m[2] else []
        need(all(x in at for x in swap) and all(x in at or x in SPECIAL for x in avoid), "arc", ln)
        lemmas[-1]["lines"].append(dict(swap=[at[x] for x in swap], avoid=[at.get(x, x) for x in avoid]))
    return lemmas


def read_blocks(text: str, s: int) -> list[list]:
    """`{1, 3} and {4, 8, 10, …, r}`; the dots stand for s + 2, s + 4, …, r"""
    out = []
    for b in re.findall(r"\{(.*?)\}", text):
        b = b.replace(f"{s}, {s + 2}, …, r", f"{s}")
        need("…" not in b and "r" not in b, "block", b)
        out.append([int(x) for x in b.split(", ")])
    need(show_blocks(out, s) == text, "blocks", text)
    return out


def show_blocks(blocks, s: int) -> str:
    return " and ".join("{" + ", ".join(map(str, b)) + (f", {s + 2}, …, r" if s in b else "") + "}" for b in blocks)


def read_file(key: str, text: str, files=None, draft="L022") -> dict:
    """`files` and `draft`: the draft L024 (src/check_hub_label.py) has files of the same form"""
    parts = re.split(r"^\[([A-Z]+)\]\n", text, flags=re.M)
    sec = {k: v.strip("\n") for k, v in zip(parts[1::2], parts[2::2])}
    need(tuple(parts[1::2]) == tuple(p for p in PARTS if p in sec) and set(PARTS) - set(sec) <= {"SETS"}, "sections", key, parts[1::2])
    m = re.search(r"^# (.+): s = (\d+), N = (\d+) \+ 2m, r = (\d+) \+ 2m, m ≥ ([01])$", parts[0], re.M)
    need(m and m[2] == m[4], "head", key)
    s = int(m[2])
    end = {a: names(b) for a, b in cells(sec["END"])}
    hub = end.pop("h")
    need(hub[-3:] == ["f₁", "…", "f₂ₘ"], "hub", key)
    red = dict(cells(sec["REDUCER"]))
    need(list(red) == ["one colour", "different ends", "new vertex joined to"], "reducer", key)
    edges = [] if red["different ends"] == "–" else [tuple(map(int, e.split("–"))) for e in red["different ends"].split(", ")]
    new = [] if red["new vertex joined to"] == "–" else names(red["new vertex joined to"])
    need(f"\n# Theorem {(files or FILES)[key][1]} of the draft {draft} (" in parts[0], "number of the theorem", key)
    need(m[1] == "End piece " + end_piece(end, hub[:-3], int(m[5])), "end piece in the head", key, m[1], "is", end_piece(end, hub[:-3], int(m[5])))
    return dict(key=key, draft=draft, title=m[1], s=s, N0=int(m[3]), m0=int(m[5]), end=end, hub=hub[:-3], U=hub[-4], V=hub[0], sec=sec,
                merge=read_blocks(red["one colour"], s), edges=edges, new=new, paths=cells(sec["PATHS"]),
                sets=cells(sec["SETS"]) if "SETS" in sec else [], lemmas=read_lemmas(sec["LEMMAS"]))


def end_piece(end: dict, hub: list, m0: int) -> str:
    """the degrees round the hub, a dot for a ring vertex, and behind the stroke those of the other vertices"""
    # for m = 0 the entries f₁ and f₂ₘ stand for U and V, for m > 0 for two fives: one neighbour each in both cases
    behind = [v for v in end if v not in hub]
    return " ".join(str(len(end[v])) if v in end else "·" for v in hub) + (" / " + " ".join(str(len(end[v])) for v in behind) if behind else "")


def read_tables(files=None, draft="L022") -> dict:
    files = files or FILES
    return {k: read_file(k, (TABLES / f[0]).read_text(encoding="utf-8"), files, draft) for k, f in files.items()}


# --------------------------------------------------------------------------
# the configuration for a given m
# --------------------------------------------------------------------------
def build(d: dict, m: int):
    """inner vertex -> its neighbours in cyclic order; the ring is 1 .. r, the row f1 .. f(2m)"""
    s, r = d["s"], d["s"] + 2 * m
    row = [f"f{i}" for i in range(1, 2 * m + 1)]
    put = {"f₁": row[0] if m else d["V"], "f₂ₘ": row[-1] if m else d["U"], "r": r}
    adj = {v: [put.get(x, x) for x in l] for v, l in d["end"].items()}
    for i, v in enumerate(row):
        adj[v] = ["h", row[i - 1] if i else d["U"], s + i, s + i + 1, row[i + 1] if i < 2 * m - 1 else d["V"]]
    adj["h"] = d["hub"] + row
    for v, l in adj.items():
        need(len(set(l)) == len(l), "neighbours", d["key"], v)
        for x in l:
            need(1 <= x <= r if isinstance(x, int) else x in adj and v in adj[x], "neighbours", d["key"], v, x)
    return adj, r


def ring_rows(adj, r) -> dict:
    """the neighbours of every ring vertex, from the ring neighbour behind it to the one before it"""
    out = {}
    for i in range(1, r + 1):
        after = {}
        for v, l in adj.items():
            if i in l:
                k = l.index(i)
                after[l[(k + 1) % len(l)]] = v
                after[v] = l[k - 1]
        first = [y for y in after if y not in after.values()]
        need(len(first) == 1, "ring vertex", i)
        out[i] = [first[0]]
        while out[i][-1] in after:
            out[i].append(after[out[i][-1]])
    return out


def check_configuration(d: dict, m: int) -> None:
    adj, r = build(d, m)
    need(len(adj["h"]) == d["N0"] + 2 * m >= 5, "hub", d["key"], m)
    need(d["V"] in (1, *d["end"]) and d["U"] in (d["s"] - 1, *d["end"]) and {d["U"], d["V"]} & set(d["end"]), "U and V", d["key"])
    no = {v: r + 1 + i for i, v in enumerate(adj)}
    rot = {no.get(v, v): [no.get(x, x) for x in l] for v, l in {**adj, **ring_rows(adj, r)}.items()}
    try:
        foundation.check_completion(foundation.Conf(r, rot))
    except foundation.Refused as err:
        raise Rejected(f"(K1) to (K5): {d['key']} {m}: {err}") from None


def members(fams: dict, more: int) -> dict:
    by = {canonical({v: c.adj[v] for v in range(c.r + 1, c.n + 1)}): c.index for c in rsst()}
    return {k: {m: no for m in range(d["m0"], d["m0"] + more + 1) if (no := by.get(canonical(build(d, m)[0])))} for k, d in fams.items()}


# --------------------------------------------------------------------------
# the reducer: Lemma 7 of L021b
# --------------------------------------------------------------------------
def blocks_of(d: dict, m: int) -> list[list[int]]:
    """the merge; the block of s has s, s + 2, .., r (for m = 0 it may be s alone and is then no block)"""
    s = d["s"]
    return [b for b in ([x for x in b if x != s] + [s + 2 * i for i in range(m + 1)] if s in b else list(b) for b in d["merge"]) if len(b) > 1]


def place(x, d, m, j):
    s = d["s"]
    if x == "f₁":
        return "f1" if m else d["V"]
    if x == "f₂ₘ":
        return f"f{2 * m}" if m else d["U"]
    return {"f₂ⱼ": f"f{2 * j}", "f₂ⱼ₋₁": f"f{2 * j - 1}", "f₂ⱼ₊₁": f"f{2 * j + 1}", "s + 2j": s + 2 * j, "s + 2j − 1": s + 2 * j - 1,
            "r": s + 2 * m}.get(x, x)


def read_paths(d: dict, m: int):
    """every row of the table PATHS that says something about this m: (kind, u, w, path, one side, other side)"""
    for pair, kind, path, one, other in d["paths"]:
        q = re.fullmatch(r"(\d+), (\d+|s \+ 2j)(?: \((j < m|j = m|m = 0|m > 0)\))?", pair)
        need(q and kind in (APART, DIFFER), "row of PATHS", d["key"], pair)
        js = range(1, m + 1) if q[2] == "s + 2j" else [0]
        js = [j for j in js if {"j < m": j < m, "j = m": j == m, "m = 0": m == 0, "m > 0": m > 0, None: True}[q[3]]]
        for j in js:
            at = lambda t: [place(x, d, m, j) for x in names(t)]
            u, w = at(q[1] + ", " + q[2])
            yield kind, u, w, [u] + at(path) + [w], at(one), at(other)
    s = d["s"]
    for i, j in itertools.combinations(range(m + 1), 2):              # two vertices of the block of the row: section 3 of the draft
        if j == i + 1:
            yield APART, s + 2 * i, s + 2 * j, [s + 2 * i, f"f{2 * i + 1}", f"f{2 * i + 2}", s + 2 * j], [s + 2 * i + 1], ["h"]
        else:
            rest = [v for v in d["end"]][:2]
            yield APART, s + 2 * i, s + 2 * j, [s + 2 * i, f"f{2 * i + 1}", "h", f"f{2 * j}", s + 2 * j], [f"f{2 * i + 2}", f"f{2 * i + 3}"], rest


def check_paths(d: dict, m: int) -> tuple[set, set, int]:
    """the pairs with images that are different, those with images that are not adjacent; and the number of rows used"""
    adj, r = build(d, m)
    link = lambda a, b: frozenset((a, b))
    different = {link(i, i % r + 1) for i in range(1, r + 1)} | {link(*p) for p in itertools.combinations(range(1, r + 1), 2) if common(adj, *p)}
    c1, apart, rows = set(different), set(), list(read_paths(d, m))
    for kind in (DIFFER, APART):                                      # C3 counts by C1 only; C4 by C1 and C3
        for _, u, w, path, one, other in (x for x in rows if x[0] == kind):
            who, n = (d["key"], m, kind, path, one, other), len(path) - 1
            need(3 <= n <= 5 if kind == DIFFER else 2 <= n <= 4 and (u - w) % r not in (1, r - 1), "length of a path", *who)
            need(len(set(path)) == len(path) and path[1] in adj and u in adj[path[1]] and w in adj[path[-2]]
                 and all(b in adj[a] for a, b in zip(path[1:-2], path[2:-1])), "path", *who)
            A, B = sides(adj, r, path)
            need(set(one) <= A and set(other) <= B or set(one) <= B and set(other) <= A, "sides of the counted vertices", *who)
            for W in (one, other):
                ring = [x for x in W if isinstance(x, int)]
                need(len(set(W)) == len(W) >= (2 if n == (5 if kind == DIFFER else 4) else 1), "too few vertices", *who)
                need(len(ring) < 2 or len(ring) == 2 and common(adj, *ring), "two ring vertices", *who)
                for x in ring:
                    seen = [link(x, u) in (c1 if kind == DIFFER else different), link(x, w) in (c1 if kind == DIFFER else different)]
                    need(any(seen) if kind == DIFFER else all(seen), "counted ring vertex", *who)
            (different if kind == DIFFER else apart).add(link(u, w))
    return different, apart, len(rows)


def cross(p, q) -> bool:
    (a, b), (x, y) = sorted(p), sorted(q)
    return a < x < b < y or x < a < y < b


def check_reducer(d: dict, m: int) -> int:
    different, apart, n = check_paths(d, m)
    r, merge, edges = d["s"] + 2 * m, blocks_of(d, m), d["edges"]
    who = (d["key"], "m =", m)
    block = lambda x: next((b for b in merge if x in b), [x])
    diff = lambda x, b: all(frozenset((x, y)) in different for y in b)
    flat = [x for b in merge for x in b]
    need(len(set(flat)) == len(flat) and all(1 <= x <= r for x in flat) and any(d["s"] in b for b in d["merge"]), "blocks", *who)
    for b in merge:
        for p in itertools.combinations(b, 2):
            need(frozenset(p) in apart, "(i)", *who, p)
    for b, c in itertools.combinations(merge, 2):
        need(all(diff(x, c) for x in b), "(ii)", *who, b, c)
    for x, y in edges:
        need(all(diff(u, block(y)) for u in block(x)), "(iv)", *who, x, y)
        if len(block(x)) == len(block(y)) == 1:
            need(all(diff(x, b) or diff(y, b) for b in merge), "(iv), second half", *who, x, y)
    chords = [(p, i) for i, b in enumerate(merge) for p in itertools.combinations(b, 2)] + [(e, ("edge", *e)) for e in edges]
    for (p, i), (q, j) in itertools.combinations(chords, 2):
        need(i == j or not cross(p, q), "(iii)", *who, p, q)
    new = [r if x == "r" else x for x in d["new"]]
    need(len(edges) + len(new) <= r and len(set(edges)) == len(edges) and all(block(x) != block(y) for x, y in edges), "(iii)", *who)
    # Lemma N: the ends of the edges of the new vertex lie on the border of one region left by the blocks and the added edges
    need(len(set(new)) == len(new) and all(1 <= x <= r for x in new), "new vertex", *who)
    for p in itertools.combinations(new, 2):
        for q, i in chords:
            need(not cross(p, q), "new vertex", *who, p, q)
    for b in merge:
        at = [i for i, x in enumerate(sorted(b)) if x in new]
        need(len(at) < 2 or len(at) == 2 and (at[1] - at[0]) % len(b) in (1, len(b) - 1), "new vertex inside a block", *who, b)
    if d["sets"]:
        check_sets(d, m, different)
    return n


def check_sets(d: dict, m: int, different: set) -> None:
    """Lemma 8 of L021b; without added edges it is Lemma 4 of L021"""
    adj, r = build(d, m)
    merge, J = blocks_of(d, m), {}
    who = (d["key"], "sets J", m)
    for b, part in d["sets"]:
        x = read_blocks(b, d["s"])[0]
        x = next((c for c in merge if x[-1] in c), x)
        part = set().union(*([f"f{2 * j}" for j in range(1, m + 1)] if v == "f₂ⱼ" else [v] for v in names(part)))
        need(part <= set(adj) and connected(adj, part) and all(part & {v for v in adj if y in adj[v]} for y in x), "(iii)", *who, b)
        J[tuple(x)] = part
    need({tuple(b) for b in merge} <= set(J) and len(J) == len(d["sets"]), "a block without a set", *who)
    for b, c in itertools.combinations(J, 2):
        need(not J[b] & J[c] and not set(b) & set(c), "two sets meet", *who, b, c)
        need(all(frozenset((x, y)) in different for x in b for y in c), "(ii)", *who, b, c)
    hold = lambda x: next((b for b in J if x in b), (x,))
    for x, y in d["edges"]:
        X, Y = hold(x), hold(y)
        need(any(w in adj[v] for A, B in ((X, Y), (Y, X)) for v in J.get(A, ()) for w in set(B) | J.get(B, set())), "(iv)", *who, x, y)


# --------------------------------------------------------------------------
# the Row Lemma and the lemmas, without a size
# --------------------------------------------------------------------------
class Family:
    def __init__(self, d: dict):
        self.d, self.s, self.end, self.known = d, d["s"], d["end"], {}
        self.wide = d["draft"] != "L022"                         # with case R_L and lines for both types: section 1 and 2 of L024
        self.hub_ring = [x for x in d["hub"] if isinstance(x, int)]
        self.first: dict = {}
        for L in d["lemmas"]:
            for O in L["labels"]:
                self.first.setdefault((L["front"], O), L["n"])

    def pairs(self, front: str, hub: str, last: str = "a") -> dict:
        """P(hub): (colour of U, colour of V) -> colours of the end piece, without the row; `last` is the colour of r"""
        key = front, hub, last
        if key not in self.known:
            out, vs = {}, list(self.end)
            ring = lambda x: last if x == "r" else front[x - 1]
            if all(front[i - 1] != hub for i in self.hub_ring):
                col = {"h": hub}
                colour = lambda x: ring(x) if x == "r" or isinstance(x, int) else col.get(x)

                def go(i):
                    if i == len(vs):
                        out.setdefault((colour(self.d["U"]), colour(self.d["V"])), "".join(col[v] for v in vs))
                        return
                    bad = {colour(x) for x in self.end[vs[i]] if x not in ("f₁", "f₂ₘ")}
                    for x in "abcd":
                        if x not in bad:
                            col[vs[i]] = x
                            go(i + 1)
                            del col[vs[i]]
                go(0)
            self.known[key] = out
        return self.known[key]

    def row(self, front, O):
        """cases E, E*, H of the Row Lemma, as printed; None if none holds"""
        P = self.pairs(front, "a")
        for (x, p), c in P.items():
            if x != p:
                return "E " + c
        for (x, p), c in P.items():
            if p in O:
                return "E* " + c
        for e in O if len(O) == 1 else "bcd" if not O else "":
            for (x, p), c in self.pairs(front, e).items():
                if x != p:
                    return f"H, hub {e}, {c}"
        return None

    def beginning(self, front, L):
        return next(("R " + c for (x, p), c in self.pairs(front, "a").items() if x == L and p != front[-1]), None)

    def ending(self, front, last, L):
        return next(("R′ " + c for (x, p), c in self.pairs(front, "a", last).items() if p == L and x != last), None)

    def label_hub(self, front, last, O, L):
        """cases R_L and R_L′ of L024: L is the only label, the hub gets it, and just one pair of colours at U and V is of no use"""
        if not self.wide or O != L:
            return None
        bad = last, front[-1]                                    # (a, e) with e at s, (e, a) with e at r
        return next((f"R_L{'′' * (last != 'a')}, hub {L}, " + c for q, c in self.pairs(front, L, last).items() if q != bad), None)

    def earlier(self, front, O, n):
        """a lemma before n with this front and set of labels, after a renaming of b, c, d with as few changes as possible"""
        found = []
        for q in itertools.permutations("bcd"):
            t = dict(zip("abcd", ("a",) + q))
            no = self.first.get(("".join(t[x] for x in front), "".join(sorted(t[x] for x in O))), n)
            moved = [x for x in "bcd" if t[x] != x]
            if no < n:
                found.append((len(moved), no, f" ({moved[0]} ↔ {moved[1]})" if len(moved) == 2 else
                              f" (b, c, d → {t['b']}, {t['c']}, {t['d']})" if moved else ""))
        return f"L{min(found)[1]}{min(found)[2]}" if found else None

    def settle(self, front, O, n):
        return "–" if not O and self.d["m0"] else self.row(front, O) or self.earlier(front, O, n)


def outcomes(F: Family, L: dict, li: dict, O: str):
    """(arcs in the block besides those named, new front, new set of labels, result) for one line and one set of labels O.  With a swapped
    beginning or end the third entry is `first` or `last` and the letter of that label.  Arc 0 is that of r, the last one that of s."""
    A, B = SPLITS[L["split"]]
    arcs, front, last = L["arcs"], L["front"], len(L["arcs"]) - 1
    t = {A[0]: A[1], A[1]: A[0], B[0]: B[1], B[1]: B[0]}
    ops, avoid = set(li["swap"]), {y for y in li["avoid"] if isinstance(y, int)}
    flags, other = set(li["avoid"]) - avoid, [x for x in O if x in B]
    is_row = min(ops) % 2 == 0
    if F.wide and len({q % 2 for q in ops}) == 2:
        yield from outcomes_of_both_types(F, L, li, O)
        return
    need(last % 2 == 0 and all((q % 2 == 0) == is_row for q in ops | avoid) and not avoid & ops and not (is_row and flags), "line", F.d["key"], L["n"], li)
    ends = {0, last}
    if is_row and not other:                                     # s, …, r is one arc, with those of s and of r
        if ops & ends and avoid & ends:
            return                                               # the line asks for `s, not with r', which cannot be
        ops, avoid = (x | ends if x & ends else x for x in (ops, avoid))
    free = [q for q in range(last + 1) if (q % 2 == 0) == is_row and q not in ops | avoid]
    for k in range(len(free) + 1):
        for more in itertools.combinations(free, k):
            Q = ops | set(more)
            if is_row and not other and len(Q & ends) == 1:
                continue
            new = "".join(t[x] if any(i in arcs[q] for q in Q) else x for i, x in enumerate(front, 1))
            if not is_row:
                for im in itertools.product(*([{x}, {t[x]}, {x, t[x]}] for x in other)):
                    if "any label" in flags and any(i != {x} for i, x in zip(im, other)):
                        continue
                    if flags and other and not any(x in i for i, x in zip(im, other)):
                        continue                                 # one label at least is not swapped
                    N = "".join(sorted({x for x in O if x in A}.union(*im)))
                    yield more, new, N, F.settle(new, N, L["n"])
            elif not other and 0 in Q:                           # the whole row is swapped: a is renamed back
                z = {A[0]: A[1], A[1]: A[0]}
                g = "".join(z.get(x, x) for x in new)
                res = F.settle(g, O, L["n"])
                yield more, g, O, "W, " + res if res and res != "–" else res
            elif not Q & ends:
                yield more, new, O, F.settle(new, O, L["n"])
            elif ends <= Q:                                      # never used: both ends of the row, and a label between them
                if not F.wide:
                    yield more, new, O, None                     # in L022 the forbidden arcs of the line have to exclude it
            else:
                for x in other:
                    yield (more, new, "first " + x, F.beginning(new, x) or F.label_hub(new, "a", O, x)) if last in Q else \
                        (more, new, "last " + x, F.ending(new, t["a"], x) or F.label_hub(new, t["a"], O, x))


@lru_cache(None)
def matchings(n: int) -> tuple:
    """the points 0 .. n − 1 on a circle joined in pairs by chords that do not cross"""
    return ((),) if not n else tuple(((0, k),) + tuple((a + 1, b + 1) for a, b in A) + tuple((a + k + 1, b + k + 1) for a, b in B)
                                     for k in range(1, n, 2) for A in matchings(k - 1) for B in matchings(n - k - 1))


@lru_cache(None)
def patterns(n: int, M: int) -> list[tuple]:
    """All patterns of the arcs 0 .. n − 1 of a front (0 is the arc of r, n − 1 that of s), M labels of the other type and the arcs of the row
    between them, made from the chords of L021 between change edges.  For each: the blocks of the front arcs, of the labels, of the row."""
    N, out = n + 2 * M - 1 if M else n - 1, []                   # M = 0: the arcs of r and of s are one
    for chords in matchings(N):
        side = [(i % 2, tuple(a <= i < b for a, b in chords)) for i in range(N)]
        B = [side.index(x) for x in side]
        out.append((tuple(B[:n]) if M else (*B, B[0]), tuple(B[n + 2 * j] for j in range(M)), tuple(B[n + 2 * j + 1] for j in range(M - 1))))
    return out


def stopped(L: dict, li: dict, M: int, pattern) -> tuple[bool, bool]:
    """does this pattern stop the line: by an arc that must not be met; because r and s would both be swapped"""
    front, labels, row = pattern
    S = {front[q] for q in li["swap"]}
    met = bool(S & set(row)) or any(S & ({front[y]} if isinstance(y, int) else set(labels) if y == "any label" else
                                         set(labels[-1:] if y == "last label" else labels[:1])) for y in li["avoid"])
    return met, bool(M) and front[0] in S and front[-1] in S


def outcomes_of_both_types(F: Family, L: dict, li: dict, O: str):
    """The same as `outcomes` for a line that swaps blocks of both types.  Blocks of different types do not cross, so the patterns are formed.
    Three labels of the other type are enough: the lemma in section 2 of L024."""
    A, B = SPLITS[L["split"]]
    arcs, front, last = L["arcs"], L["front"], len(L["arcs"]) - 1
    t = {A[0]: A[1], A[1]: A[0], B[0]: B[1], B[1]: B[0]}
    ops, other = set(li["swap"]), [x for x in O if x in B]
    types = {q % 2 for q in ops}
    need(not ops & set(li["avoid"]) and all((y % 2 if isinstance(y, int) else 1) in types for y in li["avoid"]), "line", F.d["key"], L["n"], li)
    seen = set()
    for M in (1, 2, 3) if other else (0,):
        for p in patterns(last + 1, M):
            if not any(stopped(L, li, M, p)):
                S = {p[0][q] for q in ops}
                inside = [x in S for x in p[1]]
                seen.add((frozenset(q for q in range(last + 1) if p[0][q] in S), any(inside), *((inside[0], inside[-1]) if M else (False, False))))
    for Q, some, first_in, last_in in sorted(seen, key=lambda z: (len(z[0]), sorted(z[0]), z[1:])):
        more = tuple(sorted(Q - ops))
        new = "".join(t[x] if any(i in arcs[q] for q in Q) else x for i, x in enumerate(front, 1))
        if not other and 0 in Q:                                 # the whole row is swapped: a is renamed back
            g = "".join({A[0]: A[1], A[1]: A[0]}.get(x, x) for x in new)
            res = F.settle(g, O, L["n"])
            yield more, g, O, "W, " + res if res and res != "–" else res
        elif other and last in Q:
            for x in (t[x] if first_in else x for x in other):
                yield more, new, "first " + x, F.beginning(new, x) or (None if some else F.label_hub(new, "a", O, x))
        elif other and 0 in Q:
            for x in (t[x] if last_in else x for x in other):
                yield more, new, "last " + x, F.ending(new, t["a"], x) or (None if some else F.label_hub(new, t["a"], O, x))
        elif not some:
            yield more, new, O, F.settle(new, O, L["n"])
        else:
            for im in itertools.product(*([{x}, {t[x]}, {x, t[x]}] for x in other)):
                if not (first_in and last_in) and not any(x in i for i, x in zip(im, other)):
                    continue                                     # one label at least is not swapped
                N = "".join(sorted({x for x in O if x in A}.union(*im)))
                yield more, new, N, F.settle(new, N, L["n"])


def crosses(L: dict, M: int, who="") -> int:
    """The crossing test with M labels of the other type behind the front; the number of choices looked at.  A reason why a line does not apply is
    one chord to an arc that must not be met; or, with a label of the other type, a chord to r and one to s from arcs of the line, the same or two
    (section 2 of L024; in L022 the forbidden arcs contain r or s wherever this could happen, so nothing is added there)."""
    k, chords = len(L["arcs"]), []
    one = lambda q: 0 if not M and q == k - 1 else q             # without such labels the arcs of s and of r are one
    for li in L["lines"]:
        c, never = set(), False
        rows = {one(q) for q in li["swap"] if q % 2 == 0}
        for q in map(one, li["swap"]):
            for y in li["avoid"]:
                if (y % 2 if isinstance(y, int) else 1) != q % 2:
                    continue                                     # a chord joins arcs of one type
                for x in ([one(y)] if isinstance(y, int) else [k + 2 * j for j in range(M)] if y == "any label" else
                          [k + 2 * (M - 1) if y == "last label" else k][:M]):
                    never |= x == q
                    c.add(((q, x, q % 2),))
            if q % 2 == 0:
                c |= {((q, k + 2 * j + 1, 0),) for j in range(M - 1)}
        if M:
            never |= {0, k - 1} <= rows
            c |= {tuple((q, e, 0) for q, e in ((x, 0), (y, k - 1)) if q != e) for x in rows for y in rows}
        if not never:
            chords.append(sorted(c))
    count = 0

    def crossing(a, b):
        return a[2] != b[2] and (min(a[:2]) < b[0] < max(a[:2])) != (min(a[:2]) < b[1] < max(a[:2]))

    def go(i, chosen):
        nonlocal count
        need(i < len(chords), "crossing test: no two chords cross", who, L["n"], "labels of the other type:", M, "chords", chosen)
        for c in chords[i]:
            count += 1
            if not any(crossing(z, x) for z in c for x in chosen):
                go(i + 1, chosen + list(c))
    go(0, [])
    return count


def results(F: Family, L: dict, li: dict, tally: dict) -> list[tuple]:
    """(other arcs in the block, new front, {result: sets of labels}) in the order of printing"""
    D: dict = {}
    for O in L["labels"]:
        for more, new, N, res in outcomes(F, L, li, O):
            need(res, "a swap leads nowhere", F.d["key"], "lemma", L["n"], "line", li, new, N)
            tally["outcomes"] += 1
            q = tuple(x for x in more if x not in li["swap"])
            D.setdefault((q, new), {}).setdefault(res, set()).add(N)
    tally["fronts"] += len(D)
    need(D, "a line that never applies", F.d["key"], L["n"], li)
    return [(*k, g) for k, g in sorted(D.items(), key=lambda t: (len(t[0][0]), t[0]))]


def condition(Z) -> str:
    ends = sorted(x for x in Z if " " in x)
    if not ends:
        return show_sets(Z)
    return " or ".join(f"{k} label " + ", ".join(x[-1] for x in ends if x.startswith(k)) for k in ("first", "last") if any(x.startswith(k) for x in ends))


def show_result(new, g) -> str:
    return f"`{new}` " + "; ".join(res + (f" for {condition(Z)}" if len(g) > 1 else "") for res, Z in g.items())


def show_lemma(F: Family, L: dict, tally: dict) -> str:
    """the lemma as it has to be printed; every result is computed"""
    arcs = L["arcs"]
    out = [f"{L['n']}. `{L['front']}`, {show_labels(L['labels'])}; {L['split']}; arcs {' · '.join(map(name, arcs))}"]
    for li in L["lines"]:
        parts = [(f"with {', '.join(name(arcs[q]) for q in more)}: " if more else "") + show_result(new, g) for more, new, g in results(F, L, li, tally)]
        avoid = ", ".join(name(arcs[y]) if isinstance(y, int) else y for y in li["avoid"])
        out.append(" " * (len(str(L["n"])) + 2) + f"- {' and '.join(name(arcs[q]) for q in li['swap'])}" + (f", not with {avoid}" if avoid else "")
                   + " → " + "; ".join(parts))
    return "\n".join(out)


def allowed_fronts(d: dict) -> list[str]:
    """the fronts of the words that the reducer gives, with a at s and the letters b, c, d in the order of their first use"""
    out, s = set(), d["s"]
    new = [s if x == "r" else x for x in d["new"]]               # r has the colour of s

    def go(w):
        i = len(w)
        if i and any(max(b) == i and len({w[x - 1] for x in b}) > 1 for b in d["merge"]) or any(max(e) == i and w[e[0] - 1] == w[e[1] - 1] for e in d["edges"]):
            return
        if i == s:
            if w[0] != w[-1] and len({w[x - 1] for x in new}) < 4:
                z = {w[-1]: "a"}
                for x in w:
                    z.setdefault(x, "bcd_"[len(z) - 1])
                out.add("".join(z[x] for x in w))
            return
        for x in "abcd"[:len(set(w)) + 1]:
            if not w or w[-1] != x:
                go(w + x)
    go("")
    return sorted(out)


def show_fronts(F: Family) -> str:
    good, rest = [], []
    for f in allowed_fronts(F.d):
        g: dict = {}
        for O in SETS:
            res = F.settle(f, O, 10 ** 9)
            need(res, "a front that no lemma settles", F.d["key"], f, O)
            if res != "–":
                g.setdefault(re.sub(r"^L(\d+)", r"Lemma \1", res), set()).add(O)
        if len(g) == 1 and next(iter(g)).startswith("E "):
            good.append(f"`{f}` {next(iter(g))}")
        else:
            rest.append(f"- `{f}`: " + "; ".join(f"{t} for {show_sets(Z)}" if len(g) > 1 else f"{t} for every set" for t, Z in g.items()))
    out = [f"{len(good)} fronts always extend: " + ", ".join(good) + "."] if good else []
    if rest:
        out += [("One front is left; by the set of labels:" if len(rest) == 1 else f"{'The other ' if good else ''}{len(rest)} fronts, by the set of labels:"),
                "\n".join(rest)]
    return "\n\n".join(out)


def check_without_size(d: dict) -> dict:
    F = Family(d)
    t = dict(lemmas=len(d["lemmas"]), lines=sum(len(L["lines"]) for L in d["lemmas"]), fronts=0, outcomes=0, choices=0)
    need([L["n"] for L in d["lemmas"]] == list(range(1, t["lemmas"] + 1)), "numbers of the lemmas", d["key"])
    shown = []
    for L in d["lemmas"]:
        w = L["front"]
        need(len(w) == d["s"] and w[-1] == "a" != w[0] and all(x != y for x, y in zip(w, w[1:])) and len(L["arcs"]) > 2
             and not (d["m0"] and "" in L["labels"]), "front", d["key"], L["n"])
        shown.append(show_lemma(F, L, t))
        B = SPLITS[L["split"]][1]
        for has in {any(x in B for x in O) for O in L["labels"]}:
            for M in {1, 2, 3, len(L["lines"]) + 3} if has else {0}:
                t["choices"] += crosses(L, M, d["key"])
    compare(d["sec"]["LEMMAS"], "\n".join(shown), d["key"], "LEMMAS")
    compare(d["sec"]["FRONTS"], show_fronts(F), d["key"], "FRONTS")
    t["allowed"] = len(allowed_fronts(d))
    return t


# --------------------------------------------------------------------------
# the lemmas in words
# --------------------------------------------------------------------------
def join(x: list[str], word: str) -> str:
    return x[0] if len(x) == 1 else ", ".join(x[:-1]) + f" {word} " + x[-1]


def only_both_ends(L: dict, li: dict) -> bool:
    """can it happen that nothing stops this line but that r and s would both be swapped?  Never in L022"""
    return any(x in SPLITS[L["split"]][1] for O in L["labels"] for x in O) and any(q % 2 == 0 for q in li["swap"]) and \
        any(stopped(L, li, M, p) == (False, True) for M in (1, 2, 3) for p in patterns(len(L["arcs"]), M))


def in_words(d: dict) -> str:
    """the lemmas of a table as they stand in the draft, wrapped at 118 signs"""
    F, out = Family(d), []
    said = {"any label": "a label of the other type", "L₁": "the first label of the other type", "last label": "the last label of the other type"}
    both_swapped = "r and s would both be swapped"
    for L in d["lemmas"]:
        arcs, n = L["arcs"], len(L["lines"])
        labels = re.sub(r"(?<=[bcd]), (?=[bcd][,}])", "", show_labels(L["labels"])) if "sets" in show_labels(L["labels"]) else show_labels(L["labels"])
        t = f"**Lemma {L['n']}.** `{L['front']}`, {labels}. *Proof.* Split {L['split']}; the arcs are {join([name(a) for a in arcs], 'and')}."
        before: list = []                                        # for each line so far: how it can fail, and whether by both ends of the row only
        for i, li in enumerate(L["lines"]):
            ops = [name(arcs[q]) for q in li["swap"]]
            part = [[y for y in li["avoid"] if (y % 2 if isinstance(y, int) else 1) == k] for k in (0, 1)]
            to = lambda k: [name(arcs[y]) if isinstance(y, int) else said[y] for y in part[k]] + ["the row"] * (k == 0)
            types = sorted({q % 2 for q in li["swap"]})
            avoid = [name(arcs[y]) if isinstance(y, int) else said[y] for y in li["avoid"]] + ["the row"] * (types[0] == 0)
            single, mixed = len(ops) == 1, len(types) == 2
            block, it = ("the block of " + ops[0], "it") if single else ("the blocks of " + join(ops, "and") + " (both types)" * mixed, "them")
            res = "; ".join((f"with {', '.join(name(arcs[q]) for q in more)} " if more else "") + re.sub(r"\bL(\d+)", r"Lemma \1", show_result(new, g))
                            for more, new, g in results(F, L, li, dict(outcomes=0, fronts=0))) + "."
            free = (f"meet{'s' * single} neither {join(avoid, 'nor')}" if len(avoid) > 1 else f"do{'es' * single} not meet {avoid[0]}") if avoid else ""
            one_end = ", and r and s are not both swapped" if n > 1 and only_both_ends(L, li) else ""
            if n > 1 and i == 0:
                t += f" If {block} {free}, swap {it}: {res}"
            elif i < n - 1:
                t += f" Otherwise, if {block} {free}, swap {it}: {res}"
            elif not avoid:
                need(not one_end, "a sentence is missing", d["key"], L["n"])
                t += f" {'Otherwise swap' if i else 'Swap'} {block}: {res}"
            elif i == 1:
                t += f" Otherwise a chord goes {before[0][0]}" + (f", or {both_swapped}. Each of these keeps" if before[0][1] else ". It keeps") + \
                     f" {join(ops, 'and')} apart from {join(avoid, 'and')}{one_end}. Swap {block}: {res}"
            else:
                t += " Otherwise chords go " + ", and ".join(x + f" (or {both_swapped})" * y for x, y in before) + \
                    f". They do not cross if their types differ, and so they keep {join(ops, 'and')} apart from {join(avoid, 'and')}{one_end}. Swap {block}: {res}"
            how = [f"from {join([name(arcs[q]) for q in li['swap'] if q % 2 == k], 'or')} to {join(to(k), 'or')}" for k in types if to(k)]
            before.append(("either " * (len(how) > 1) + ", or ".join(how), only_both_ends(L, li)))
        out.append(textwrap.fill(t.replace(" ∣ ", "~∣~") + " ∎", 118, break_long_words=False, break_on_hyphens=False).replace("~∣~", " ∣ "))
    return "\n\n".join(out)


# --------------------------------------------------------------------------
# the figures
# --------------------------------------------------------------------------
# vertex: (row, column) or (row, first column, last column); four steps to the right are one step down along a diagonal
LAYOUT = {
    "6666": {"f₂ₘ": (0, 0), "v": (0, 8), "x": (0, 16), "y": (0, 24), "u": (0, 32), "f₁": (0, 40),
             "r": (4, 4), 1: (4, 8), 2: (4, 12), 3: (4, 16), 4: (4, 20), 5: (4, 24), 6: (4, 28), 7: (4, 32), 8: (4, 36)},
    "12": {"f₂ₘ": (0, 0), "v": (0, 8), "x": (0, 16), "y": (0, 24), "z": (0, 32), "u": (0, 40), "f₁": (0, 48),
           "r": (4, 4), 1: (4, 8), 2: (4, 12), 3: (4, 16), 4: (4, 20), 5: (4, 28), 6: (4, 32), 7: (4, 36), 8: (4, 40), 9: (4, 44)},
    "38": {"f₂ₘ": (0, 0), "v": (0, 8), "x": (0, 16), "y": (0, 24), "z": (0, 32, 40), "u": (0, 48), "f₁": (0, 56),
           "r": (4, 4), 1: (4, 8), 2: (4, 12), 3: (4, 20), "w": (4, 28), 5: (4, 32), 6: (4, 40), 7: (4, 44), 8: (4, 48), 9: (4, 52), 4: (8, 24, 28)},
    "77": {"f₂ₘ": (0, 0), "v": (0, 8), "x": (0, 16), "y": (0, 24), "z": (0, 32, 40), "u": (0, 48), "f₁": (0, 56),
           "r": (4, 4), 1: (4, 8), 2: (4, 12), "w": (4, 20), "t": (4, 28), 6: (4, 32), 7: (4, 40), 8: (4, 44), 9: (4, 48), 10: (4, 52),
           3: (8, 16), 4: (8, 24), 5: (8, 28)},
    "93": {"f₂ₘ": (0, 0), "v": (0, 8, 16), "x": (0, 24), "y": (0, 32), "u": (0, 40), "f₁": (0, 48),
           "r": (4, 4), "z": (4, 8), "w": (4, 16), 4: (4, 20), 5: (4, 24), 6: (4, 28), 7: (4, 32), 8: (4, 36), 9: (4, 40), 10: (4, 44),
           1: (8, 4), "t": (8, 12), 3: (8, 20), 2: (12, 8, 16)},
    "92": {"f₂ₘ": (0, 0), "v": (0, 8), "x": (0, 16, 24), "y": (0, 32), "u": (0, 40), "f₁": (0, 48),
           "r": (4, 4), 1: (4, 8), 2: (4, 12), "z": (4, 16), "w": (4, 24), 6: (4, 28), 7: (4, 32), 8: (4, 36), 9: (4, 40), 10: (4, 44),
           3: (8, 12), "t": (8, 20), 5: (8, 28), 4: (12, 16, 24)},
}


def figure(d: dict, layout=None) -> str:
    """the end piece with the first and the last five of the row; h, joined to the whole first line, is left out"""
    at, s = (layout or LAYOUT)[d["key"]], d["s"]
    pairs = {frozenset((v, x)) for v, l in d["end"].items() for x in l if x != "h"} | {frozenset((i, i + 1)) for i in range(1, s)}
    pairs |= {frozenset(p) for p in ((1, "r"), ("f₁", s), ("f₂ₘ", "r"))}
    need(set().union(*pairs) == set(at), "figure", d["key"], "vertices")
    g = [[" "] * 62 for _ in range(max(p[0] for p in at.values()) + 1)]
    span = lambda v: range(at[v][1], at[v][-1] + 1)
    used = set()

    def put(y, x, c):
        need((y, x) not in used, "figure", d["key"], "two things at", y, x)
        used.add((y, x))
        g[y][x + 2] = c
    for v in at:
        text = str(v)
        for i, x in enumerate(span(v)):
            put(at[v][0], x, "=")
        x = (at[v][1] + at[v][-1]) // 2
        for i, c in enumerate(text):
            if (at[v][0], x + i) not in used:
                used.add((at[v][0], x + i))
            g[at[v][0]][x + i + 2] = c
    def ways(p):
        """the possible straight lines: the columns at the upper and at the lower end; vertical ones first"""
        a, b = sorted(p, key=lambda v: at[v])
        y, dy = at[a][0], at[b][0] - at[a][0]
        out = [(abs(x - z), x, z) for x in span(a) for z in span(b) if dy and abs(x - z) in (0, dy)]
        return y, dy, [w for w in sorted(out) if not any((y + i, w[1] + (w[2] - w[1]) // dy * i) in used for i in range(1, dy))]
    for p in sorted(pairs, key=lambda p: (len(ways(p)[2]), sorted(map(str, p)))):
        a, b = sorted(p, key=lambda v: at[v])
        y, dy, lines = ways(p)
        if not dy:
            for x in range(at[a][-1] + 1, at[b][1]):
                if g[y][x + 2] == " ":
                    put(y, x, "-")
            continue
        need(lines, "figure", d["key"], "no line for", a, b)
        _, x, z = lines[0]
        for i in range(1, dy):
            put(y + i, x + (z - x) // dy * i, {0: "|", 1: "\\", -1: "/"}[(z - x) // dy])
    return "\n".join("".join(ln).rstrip() for ln in g)


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------
def show_counts(fams: dict, tallies: dict, found: dict, keys) -> str:
    out = ["| Theorem | File | s | Hub N | Members among the 633 | Lemmas | Lines | New fronts | Fronts allowed |", "|---|---|---|---|---|---|---|---|---|"]
    for k in keys:
        d, t = fams[k], tallies[k]
        hub = f"{d['N0'] + 2 * d['m0']}, {d['N0'] + 2 * d['m0'] + 2}, …"
        out.append(f"| {FILES[k][1]} | `{FILES[k][0]}` | {d['s']} | {hub} | {', '.join(f'{no} (m = {m})' for m, no in found[k].items())} | "
                   f"{t['lemmas']} | {t['lines']} | {t['fronts']} | {t['allowed']} |")
    if keys is LONG:
        n = [sum(tallies[k][x] for k in keys) for x in ("lemmas", "lines", "fronts")]
        out.append(f"| 12 to 19 | {len(keys)} files | | | {len({no for k in keys for no in found[k].values()})} configurations | {n[0]} | {n[1]} | {n[2]} | |")
    return "\n".join(out)


def pieces(fams: dict, tallies: dict, found: dict) -> dict:
    """everything that stands between marks in the draft and is computed"""
    out = {"COUNTS WORDS": show_counts(fams, tallies, found, {**WHEELS, **WORDS}), "COUNTS LONG": show_counts(fams, tallies, found, LONG)}
    for k in LAYOUT:
        out[f"FIGURE {k}"] = "```\n" + figure(fams[k]) + "\n```"
    for k in WORDS:
        for p in ("END", "REDUCER", "PATHS", "SETS", "FRONTS"):
            out[f"{p} {k}"] = fams[k]["sec"][p] if p != "FRONTS" else "\n\n".join(
                x if x.startswith("- ") else textwrap.fill(x.replace("` E ", "`~E~"), 118, break_on_hyphens=False).replace("~", " ") for x in fams[k]["sec"][p].split("\n\n"))
        out[f"LEMMAS {k}"] = in_words(fams[k])
    out["LEMMAS 65566"] = in_words(fams["65566"])
    out["ENDS 1"] = "\n\n".join(f"*({x})* `{FILES[k][0]}`\n\n{fams[k]['sec']['END']}" for x, k in zip("abcd", WHEELS))
    return out


def check_draft(text: str, fams: dict, tallies: dict, found: dict) -> None:
    want = pieces(fams, tallies, found)
    have = set(re.findall(r"<!-- BEGIN (.+?) -->", text))
    need(have == set(want) | {"STATEMENTS", "THEOREMS"}, "draft", "marks", have ^ (set(want) | {"STATEMENTS", "THEOREMS"}))
    for k, x in want.items():
        compare(marked(text, k), x, "draft", k)
    check_theorems(marked(text, "THEOREMS"), fams, tallies, found)
    said = re.search(r"17 of their members had, .*? These are ([\d,\s]+) and (\d+)\.", text, re.S | re.M)
    need(said, "draft", "section 7: the 17 members")
    check_statements(marked(text, "STATEMENTS"), fams, tallies, found, {int(x) for x in re.findall(r"\d+", said[1] + " " + said[2])})
    check_links(text)


def check_links(text: str) -> None:
    for x in re.findall(r"`((?:src|results|notes)/[\w/.-]+)`", text) + ["notes/" + x for x in re.findall(r"\]\(([\w.-]+\.md)\)", text)]:
        need((ROOT / x).exists(), "draft", f"{x} does not exist")


def check_theorems(part: str, fams: dict, tallies: dict, found: dict, files=FILES, long=LONG) -> None:
    """The table at the top: end pieces, hubs, members, lemmas and kind of proof.  The rows of L022 whose tables L024 has replaced are compared
    with the files there by src/check_hub_label.py."""
    rows = {}
    for k, (_, no, _) in files.items():
        rows.setdefault(no, []).append(k)
    table = {int(r[0].strip("*")): r for r in cells(part)}
    gone = [no for no, r in table.items() if r[4].startswith("**replaced** by Theorem ") and r[3] == "–"]
    need(gone == (list(REPLACED) if files is FILES else []) and list(table) == sorted([*rows, *gone]) and len(cells(part)) == len(table),
         "draft", "THEOREMS", "numbers")
    for no, keys in rows.items():
        hubs: dict = {}
        for k in keys:
            d = fams[k]
            hubs.setdefault(f"N = {d['N0']} + 2m" + (", m ≥ 1" if d["m0"] else ""), []).append(d["title"].removeprefix("End piece "))
        who = ", ".join(map(str, sorted({i for k in keys for i in found[k].values()})))
        r = table[no]
        need(r[1] == "; ".join(" and ".join(x) + ", " + hub for hub, x in hubs.items()), "draft", "THEOREMS", "end piece and hub", r)
        need(r[2] == who and r[3] == ", ".join(str(tallies[k]["lemmas"]) for k in keys), "draft", "THEOREMS", "members or lemmas", r)
        need(r[4].startswith("table, section 7" if files is FILES else "table, section 5") if keys[0] in long else r[4].startswith("**in words**, section"), "draft", "THEOREMS", "kind of proof", r)


def outside_wheel(piece: str) -> str:
    """the theorem of the outside repository that has this family of wheels: no odd run of fives and a pair, or just one odd run"""
    if re.fullmatch(r"[56 ]+", piece) is None:
        return ""
    rim = piece.replace(" ", "") + "55"                          # the row: any even number of fives
    rim = rim[rim.index("6"):] + rim[:rim.index("6")]
    odd = sum(len(x) % 2 for x in rim.split("6"))
    return {0: "all, `Wheels.reducible_pair`", 1: "all, `Wheels.reducible_one`"}.get(odd, "")


def check_outside(r: list[str], families: dict) -> None:
    """The column "Reported outside": a wheel is named; and for every member and every family of the note that has it, the family stands
    there, or this member with it, and nothing else does.  That a family named alone is the same family is not tested."""
    who, items = [int(x) for x in re.findall(r"\d+", r[3])], [] if r[8] == "–" else r[8].split("; ")
    wheel = outside_wheel(r[1])
    need((items[:1] == [wheel]) if wheel else not any("Wheels" in x for x in items), "draft", "STATEMENTS", "wheel outside", r)
    said = set()
    for x in items[1:] if wheel else items:
        m = re.fullmatch(r"(?:(\d+) in )?([\w, ]+)", x)
        need(m, "draft", "STATEMENTS", "outside", r)
        for f in m[2].split(", "):
            for i in [int(m[1])] if m[1] else who:
                need(f in families and (i, f) not in said, "draft", "STATEMENTS", "outside", f, r)
                said.add((i, f))
    need(said == {(i, f) for f, (_, there) in families.items() for i in who if i in there}, "draft", "STATEMENTS", "outside", r)


def check_statements(part: str, fams: dict, tallies: dict, found: dict, short_of: set) -> None:
    """the table of all statements: numbers in order; the rows that name a theorem here agree with its file; the members without a short
    proof before are those of section 7, each in one row with a file; the column on the outside repository agrees with the note"""
    rows = cells(part)
    need([int(r[0]) for r in rows] == list(range(1, len(rows) + 1)), "draft", "STATEMENTS", "numbers")
    sizes = [int(r[4]) for r in rows]
    need(sizes == sorted(sizes), "draft", "STATEMENTS", "order")
    here = {}
    for r in rows:
        if m := re.fullmatch(r"Theorem \d+(?: \([a-d]\))?, `(.+)`", r[6]):
            here[m[1]] = r
    need(set(here) == {f[0] for f in FILES.values()}, "draft", "STATEMENTS", "files", set(here) ^ {f[0] for f in FILES.values()})
    for k, (file, no, _) in FILES.items():
        r, t = here[file], tallies[k]
        need(r[6].startswith(f"Theorem {no}") and (int(r[4]), int(r[5])) == (t["lemmas"], t["lines"]), "draft", "STATEMENTS", file, r)
        need([int(x) for x in re.findall(r"\d+", r[3])] == list(found[k].values()), "draft", "STATEMENTS", "members", file, r)
        need((r[1], r[2]) == (fams[k]["title"].removeprefix("End piece "), f"{fams[k]['N0']} + 2m, m ≥ {fams[k]['m0']}"),
             "draft", "STATEMENTS", "end piece or hub", file, r)
    none = [(int(x), r) for r in rows for x in re.findall(r"\d+", r[7])]
    need(sorted(i for i, _ in none) == sorted(short_of) and len(short_of) == 17, "draft", "STATEMENTS", "members without a short proof")
    need(all(r[6] != "–" and str(i) in r[3].split(", ") for i, r in none), "draft", "STATEMENTS", "members without a short proof, rows")
    families = read_table(NOTE.read_text(encoding="utf-8"))
    for r in rows:
        check_outside(r, families)


def check(text, fams: dict, more: int, say=print) -> dict:
    tallies, found = {}, members(fams, more)
    for k, d in fams.items():
        need(found[k] == FILES[k][2], "members", k, found[k])
        for m in range(d["m0"], d["m0"] + more + 1):
            check_configuration(d, m)
            n = check_reducer(d, m)
        t = tallies[k] = check_without_size(d)
        say(f"{FILES[k][0]}: m = {d['m0']} to {d['m0'] + more}: reducer right, {n} paths for the last; without a size: {t['lemmas']} lemmas, {t['lines']} lines, "
            f"{t['outcomes']} swaps with sets of labels, {t['choices']} choices of chords; members {found[k]}")
    if text is not None:
        check_draft(text, fams, tallies, found)
        say("the draft has the same tables, figures and proofs")
    return tallies


def main(args: list[str]) -> int:
    if len(args) > 1 or args and not args[0].isdigit():
        print(__doc__)
        return 2
    t = time.time()
    try:
        check(DRAFT.read_text(encoding="utf-8"), read_tables(), max(1, int(args[0])) if args else MORE)
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
