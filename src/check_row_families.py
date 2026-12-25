"""Check the draft L019: four families of configurations with a hub and a row of fives, for every size.

Usage:
  python -m src.check_row_families [mmax]       the steps that need a size are carried out for rows of 2m fives, m from 0
                                                to mmax; default 3

The exit code is 0 only if all is right.  What no program checks stands in the draft, section 9.

Read are the files results/row_families/*.txt (every line; heptagon-odd-first-table.txt is a second table for Theorem 3) and from the draft what stands between the marks BEGIN and END.  The
prose of the draft is not read: a false change there is accepted.  The proof of Theorem 1 and the text of the general lemmas are
followed by copies made by hand (PROSE below).  What is done, for each of the seven families:
  members        the end piece with a row of 2m fives is a configuration, and which of the 633 it is;
  RING, ARMS     the paths and counted vertices which show that the ring vertices have different images (C1 and C3 of L004);
  BLOCKS         the same for "not adjacent" (C4 of L004);
  CONTRACTION    the contracted edges form trees, no edge known from the configuration becomes a loop, and the merge and the
                 inequalities follow;
  FRONTS, LEMMAS WITHOUT A SIZE: every swap of every lemma with every set of labels and of other arcs, and the crossing test.  The
                 results are computed again and must be the printed ones, letter by letter.
Nothing is imported but the reader of the RSST file.  src/test_row_families.py does the same on the configurations themselves.
"""
from __future__ import annotations

import itertools
import re
import sys
import time
from functools import lru_cache
from pathlib import Path

from src.rsst_format import parse as rsst

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "notes" / "draft-L019-rows-of-fives.md"
TABLES = ROOT / "results" / "row_families"
MMAX = 3
FAMILIES = {  # key: (file, title, theorem)
    "Fan2odd": ("fan2-odd.txt", "Fan2, odd hub", 0), "HexTailEven": ("hextail-even.txt", "HexTail, even hub", 1),
    "HexTailOdd": ("hextail-odd.txt", "HexTail, odd hub", 2), "HeptagonOdd": ("heptagon-odd.txt", "Heptagon, odd hub", 3),
    "HexFanEven": ("hexfan-even.txt", "HexFan, even hub", 4), "HexFanOdd": ("hexfan-odd.txt", "HexFan, odd hub", 5),
    "HeptagonEven": ("heptagon-even.txt", "Heptagon, even hub from 8 on", 6)}
FIRST = ("HeptagonOdd", "heptagon-odd-first-table.txt")       # the longer table that Theorem 3 had first, a second way
ALL = ("END", "CONTRACTION", "RING", "ARMS", "BLOCKS", "FRONTS", "LEMMAS")
IN_DRAFT = {0: ALL, 1: ALL, 2: ("END", "CONTRACTION", "FRONTS", "LEMMAS"), 3: ("END", "CONTRACTION", "FRONTS", "LEMMAS"),
            4: ("END",), 5: ("END",), 6: ("END",)}
SETS = ["".join(c) for n in range(4) for c in itertools.combinations("bcd", n)]


class Rejected(Exception):
    pass


def need(ok, reason: str, *what) -> None:
    if not ok:
        raise Rejected(reason + ": " + " ".join(map(str, what)))


# --------------------------------------------------------------------------
# reading a file
# --------------------------------------------------------------------------
def cells(section: str) -> list[list[str]]:
    rows = [ln for ln in section.splitlines() if ln.startswith("|")]
    return [[x.strip() for x in ln.strip().strip("|").split("|")] for ln in rows[2:]]


def vertex(x: str):
    return int(x) if x.isdigit() else x


def names(x: str) -> list:
    return [vertex(y.strip()) for y in x.split(",") if y.strip()]


def subsets(al: str) -> set[str]:
    return {"".join(c) for n in range(len(al) + 1) for c in itertools.combinations(al, n)}


def show_labels(S) -> str:
    """the words that say which sets of labels a lemma is about"""
    S = set(S)
    al = "".join(sorted(set("".join(S))))
    listed = ", ".join(al)
    if S == {""}:
        return "no labels"
    if S == subsets(al):
        return "labels " + listed
    for x in al:
        if S == {z for z in subsets(al) if x in z}:
            return f"labels {listed}, at least one {x}" if len(al) > 1 else f"all labels {x}, m ≥ 1"
    if S == subsets(al) - {""}:
        return f"labels {listed}, m ≥ 1"
    return "sets of labels " + ", ".join("{" + ", ".join(z) + "}" if z else "∅" for z in in_order(S))


def in_order(S):
    return sorted(S, key=lambda z: (len(z), z))


LABELS = {show_labels(c): in_order(c) for n in range(1, 9) for c in itertools.combinations(SETS, n)}
SPLITS = {"ab ∣ cd": ("ab", "cd"), "ac ∣ bd": ("ac", "bd"), "ad ∣ bc": ("ad", "bc")}


def arcs_of(front: str, pair: str) -> list[list[int]]:
    out = [[1]]
    for i in range(2, len(front) + 1):
        if (front[i - 1] in pair) == (front[i - 2] in pair):
            out[-1].append(i)
        else:
            out.append([i])
    return out


def arc_name(a) -> str:
    return "".join(map(str, a)) if max(a) < 10 else ".".join(map(str, a))


def read_lemmas(text: str) -> list[dict]:
    lemmas = []
    for ln in text.splitlines():
        if not ln.strip():
            continue
        m = re.fullmatch(r"(\d+)\. `([abcd]+)`, (.+); (a[bcd] ∣ [abcd]{2}); arcs (.+)", ln)
        if m:
            need(m[3] in LABELS and m[4] in SPLITS, "lemma", ln)
            arcs = arcs_of(m[2], SPLITS[m[4]][0])
            need(" · ".join(map(arc_name, arcs)) == m[5], "arcs", ln)
            lemmas.append(dict(n=int(m[1]), front=m[2], labels=LABELS[m[3]], split=m[4], arcs=arcs, lines=[]))
            continue
        m = re.match(r" +- ([\d. and]+?)(?:, not with (.+?))? → ", ln)
        need(m and lemmas, "line of a lemma", ln)
        at = {arc_name(a): i for i, a in enumerate(lemmas[-1]["arcs"])}
        swap = m[1].split(" and ")
        avoid = m[2].split(", ") if m[2] else []
        need(all(x in at for x in swap) and all(x in at or x in ("any label", "L₁") for x in avoid), "arc", ln)
        lemmas[-1]["lines"].append(dict(swap=[at[x] for x in swap], avoid=[at.get(x, x) for x in avoid]))
    return lemmas


def read_family(key: str, text: str) -> dict:
    parts = re.split(r"^\[([A-Z]+)\]\n", text, flags=re.M)
    sec = {k: v.strip("\n") for k, v in zip(parts[1::2], parts[2::2])}
    need(tuple(parts[1::2]) == ALL, "sections", key, parts[1::2])
    m = re.search(r"^# (.+): s = (\d+), N = (\d+) \+ 2m, r = (\d+) \+ 2m$", parts[0], re.M)
    need(m and m[1] == FAMILIES[key][1] and m[2] == m[4], "head", key)
    end = {a: names(b.replace("f₁", "f")) for a, b in cells(sec["END"])}
    hub = end.pop("h")
    need(hub[-3:] == ["f", "…", "f₂ₘ"], "hub", key)
    rows = cells(sec["CONTRACTION"])
    return dict(key=key, s=int(m[2]), N0=int(m[3]), end=end, hub=hub[:-3], hub_ring=[x for x in hub if isinstance(x, int)],
                trees=[r for r in rows if r[0] != "gives"], gives=next(r for r in rows if r[0] == "gives"), sec=sec,
                lemmas=read_lemmas(sec["LEMMAS"]))


# --------------------------------------------------------------------------
# the configuration for a given m
# --------------------------------------------------------------------------
def build(d: dict, m: int):
    """inner vertex -> its neighbours in cyclic order; the ring is 1 .. r, the row f1 .. f(2m)"""
    s, r = d["s"], d["s"] + 2 * m
    row = [f"f{i}" for i in range(1, 2 * m + 1)]
    adj = {v: [(row[0] if m else 1) if x == "f" else x for x in l] for v, l in d["end"].items()}
    for i, v in enumerate(row):
        adj[v] = ["h", row[i - 1] if i else "u", s + i, s + i + 1, row[i + 1] if i < 2 * m - 1 else 1]
    adj["h"] = d["hub"] + row
    for v, l in adj.items():
        need(len(set(l)) == len(l), "neighbours", d["key"], v)
        for x in l:
            need(1 <= x <= r if isinstance(x, int) else x in adj and v in adj[x], "neighbours", d["key"], v, x)
    return adj, r


def connected(adj, part) -> bool:
    part = set(part)
    todo = [next(iter(part))]
    seen = set(todo)
    while todo:
        for y in adj[todo.pop()]:
            if y in part and y not in seen:
                seen.add(y)
                todo.append(y)
    return seen == part


def check_configuration(d: dict, m: int) -> None:
    """a near-triangulation of a disc, and the inside is a configuration in the sense of RSST"""
    adj, r = build(d, m)
    who = f"{d['key']}, m = {m}"
    edges = {frozenset((v, x)) for v, l in adj.items() for x in l} | {frozenset((i, i % r + 1)) for i in range(1, r + 1)}
    tri = set()
    for v, l in adj.items():
        for x, y in zip(l, l[1:] + l[:1]):
            need(frozenset((x, y)) in edges, "no triangle", who, v, x, y)
            tri.add(frozenset((v, x, y)))
        need(len(l) >= 5 and (v[0] != "f" or len(l) == 5), "degree", who, v)
        ring = [isinstance(x, int) for x in l]
        need(sum(a != b for a, b in zip(ring, ring[1:] + ring[:1])) <= 2, "ring neighbours in two places", who, v)
        need(connected(adj, set(adj) - {v}), "cut vertex", who, v)
    need(len(adj) + r - len(edges) + len(tri) == 1, "Euler", who)
    need(len(adj["h"]) == d["N0"] + 2 * m and r >= 6, "hub", who)
    for i in range(1, r + 1):
        need(any({i, i % r + 1} < t for t in tri), "ring edge", who, i)


def code(rot, start, first, step):
    num, row0, out, todo = {start: 1}, {start: first}, [], [start]
    for v in todo:
        row = rot[v]
        out.append(-len(row))
        for j in range(len(row)):
            x = row[(row0[v] + step * j) % len(row)]
            if x not in rot:
                out.append(0)
                continue
            if x not in num:
                num[x] = len(num) + 1
                row0[x] = rot[x].index(v)
                todo.append(x)
            out.append(num[x])
    return tuple(out)


def canonical(rot):
    """the same for two configurations exactly if they agree as plane graphs with degrees, up to a reflection"""
    return min(code(rot, v, i, s) for v in rot for i in range(len(rot[v])) if rot[v][i] in rot for s in (1, -1))


def members(fams) -> dict:
    by = {canonical({v: c.adj[v] for v in range(c.r + 1, c.n + 1)}): c.index for c in rsst()}
    return {k: {d["N0"] + 2 * m: by.get(canonical(build(d, m)[0])) for m in range(4)} for k, d in fams.items()}


# --------------------------------------------------------------------------
# paths: the ring vertices are different, blocks are not adjacent
# --------------------------------------------------------------------------
def sides(adj, r, path):
    """the vertices strictly on the two sides of a path from ring vertex to ring vertex; first the side after path[0]"""
    u, w = path[0], path[-1]
    nb = {v: set(l) for v, l in adj.items()}
    for i in range(1, r + 1):
        nb[i] = {i % r + 1, (i - 2) % r + 1} | {v for v, l in adj.items() if i in l}
    first, i = set(), u % r + 1
    while i != w:
        first.add(i)
        i = i % r + 1
    out = []
    for S in (first, set(range(1, r + 1)) - first - {u, w}):
        todo = list(S)
        while todo:
            for y in nb[todo.pop()]:
                if y not in S and y not in path:
                    S.add(y)
                    todo.append(y)
        out.append(S)
    need(not out[0] & out[1] and len(out[0] | out[1]) + len(path) == len(nb), "sides", path)
    return out


def common(adj, x, y) -> bool:
    return any(x in l and y in l for l in adj.values())


def counted(adj, r, path, one, other, least, differs, who) -> None:
    """`one` and `other` lie on different sides of the path; at least `least` vertices in each; ring vertices only if they are joined to
    an inner vertex of the path and `differs` allows them, two of them only with a common neighbour"""
    need(len(set(path)) == len(path) and path[1] in adj and path[0] in adj[path[1]] and path[-1] in adj[path[-2]]
         and all(b in adj[a] for a, b in zip(path[1:-2], path[2:-1])), "path", who, path)
    A, B = sides(adj, r, path)
    need(set(one) <= A and set(other) <= B or set(one) <= B and set(other) <= A, "sides of the counted vertices", who, path, one, other)
    for W in (one, other):
        need(len(set(W)) == len(W) >= least, "too few vertices", who, path, W)
        ring = [x for x in W if isinstance(x, int)]
        need(all(any(x in adj[v] for v in path[1:-1]) and differs(x) for x in ring), "counted ring vertex", who, path, W)
        need(len(ring) <= 2 and (len(ring) < 2 or common(adj, *ring)), "two counted ring vertices", who, path, W)


def place(x, s, j):
    return {"f₂ⱼ": f"f{2 * j}", "s + 2j": s + 2 * j}.get(x, x)


def check_ring(d: dict, m: int) -> int:
    """all ring vertices have different images: Lemma D"""
    adj, r = build(d, m)
    s, n = d["s"], 0
    known = {frozenset(p) for p in itertools.combinations(range(1, r + 1), 2) if common(adj, *p)}      # C1

    def different(u, w, path, one, other):
        nonlocal n
        n += 1
        edges = len(path) - 1
        need(3 <= edges <= 5, "length of a path", path)
        counted(adj, r, path, one, other, 1 if edges <= 4 else 2,
                lambda x: frozenset((x, u)) in known or frozenset((x, w)) in known, (d["key"], m))
        known.add(frozenset((u, w)))

    f = lambda i: f"f{i}" if i else "u"
    # two vertices behind the front
    for i, j in itertools.combinations(range(2 * m + 1), 2):
        if j == i + 2:
            different(s + i, s + j, [s + i, f(i + 1), f(i + 2), s + j], [s + i + 1], ["h"])
        elif j > i + 2:
            different(s + i, s + j, [s + i, f(i + 1), "h", f(j), s + j], [f(i + 2)], ["u"])
    # a neighbour of the hub and a vertex behind s; first 1, then the others
    for c in d["hub_ring"]:
        for i in range(1, 2 * m + 1):
            if frozenset((c, s + i)) not in known:
                different(c, s + i, [c, "h", f(i), s + i], ["u"], [f(i + 1)] if c == 1 else [1])
    # 1 and s
    if m:
        different(1, s, [1, "h", "u", s], ["f1"], [d["hub"][len(d["hub_ring"])]])
    # the table ARMS: the other vertices of the front and a vertex behind s
    done = set()
    for c, arm, witness in cells(d["sec"]["ARMS"]):
        for x in names(c):
            done.add(x)
            for i in range(1, 2 * m + 1):
                path = [x] + names(arm) + [f(i), s + i]
                need(path[-3] == "h" and "u" not in path[:-2], "arm", d["key"], path)
                different(x, s + i, path, names(witness), [1, 2])
    need(done == set(range(max(d["hub_ring"]) + 1, s)), "ARMS", d["key"], "is not complete", done)
    # the table RING: two vertices of the front
    for one, two, inner, left, right in cells(d["sec"]["RING"]):
        for u in names(one):
            for w in names(two):
                different(u, w, [u] + names(inner) + [w], names(left), names(right))
    missing = [p for p in itertools.combinations(range(1, r + 1), 2) if frozenset(p) not in known]
    need(not missing, "RING", d["key"], m, "nothing said about", missing[:5])
    return n


def blocks_of(d: dict, m: int) -> tuple[list, list]:
    """the merge and the inequalities, read from the row `gives`"""
    s = d["s"]
    row = [s + 2 * i for i in range(m + 1)]
    merge = []
    for b in re.findall(r"\{([^}]*)\}", d["gives"][1]):
        if "…" in b:
            t = b.split(", ")
            i = t.index("…")
            need(t[i:] == ["…", "r"] and list(map(int, t[i - 2:i])) == [s, s + 2], "merge", d["key"], b)
            merge.append([int(x) for x in t[:i - 2]] + row)
        else:
            merge.append([int(x) for x in b.split(", ")])
    need(any(s in b for b in merge), "merge", d["key"])
    return merge, [tuple(map(int, re.fullmatch(r"(\d+) ≠ (\d+)", x.strip()).groups())) for x in d["gives"][2].split(",")]


def check_blocks(d: dict, m: int) -> int:
    """two vertices of a block of the merge are not adjacent in T: Lemma N.  All ring vertices are different by Lemma D."""
    adj, r = build(d, m)
    s, known, n = d["s"], set(), 0

    def apart(u, w, path, one, other):
        nonlocal n
        n += 1
        edges = len(path) - 1
        need(2 <= edges <= 4 and (u - w) % r not in (1, r - 1), "length of a path", path)
        counted(adj, r, path, one, other, 1 if edges <= 3 else 2, lambda x: x not in (u, w), (d["key"], m))
        known.add(frozenset((u, w)))

    for i, j in itertools.combinations(range(m + 1), 2):
        u, w = s + 2 * i, s + 2 * j
        if j == i + 1:
            apart(u, w, [u, f"f{2 * i + 1}", f"f{2 * j}", w], [u + 1], ["h"])
        else:
            apart(u, w, [u, f"f{2 * i + 1}", "h", f"f{2 * j}", w], [f"f{2 * i + 2}", f"f{2 * i + 3}"], [1, 2])
    for u, w, inner, left, right in cells(d["sec"]["BLOCKS"]):
        for j in range(1, m + 1) if w == "s + 2j" else [0]:
            path = [place(x, s, j) for x in [vertex(u)] + names(inner) + [vertex(w)]]
            apart(path[0], path[-1], path, names(left), names(right))
    merge, _ = blocks_of(d, m)
    for b in merge:
        for p in itertools.combinations(b, 2):
            need(frozenset(p) in known, "BLOCKS", d["key"], m, "nothing said about", p)
    return n


def check_contraction(d: dict, m: int) -> None:
    """Lemma M: which edges are contracted and deleted, and what the word then has"""
    adj, r = build(d, m)
    s, who = d["s"], f"{d['key']}, m = {m}"
    link = lambda e: frozenset(e)

    def edge_list(x):
        out = []
        for e in ([] if x == "–" else x.split(", ")):
            a, b = e.split("–")
            for j in range(1, m + 1) if "ⱼ" in e else [0]:
                out.append(link(place(vertex(z), s, j) for z in (a, b)))
        return out

    sets, gone = [], set()
    for _, verts, contract, delete in d["trees"]:
        V = {place(vertex(x), s, j) for x in verts.split(", ") for j in (range(1, m + 1) if x in ("f₂ⱼ", "s + 2j") else [0])}
        tree, cut = edge_list(contract), edge_list(delete)
        for e in tree + cut:
            need(any(not isinstance(v, int) and set(e) - {v} <= set(adj[v]) for v in e) and e <= V, "edge", who, *e)
        need(len(tree) == len(V) - 1, "number of contracted edges", who)
        part = {next(iter(V))}
        for _ in tree:
            part |= {x for e in tree if e & part for x in e}
        need(part == V, "the contracted edges do not connect the set", who)
        inside = {link((v, x)) for v in V if v in adj for x in adj[v] if x in V}
        need(inside == set(tree) | set(cut) and not set(tree) & set(cut), "an edge would become a loop, or a deleted edge is wrong", who)
        gone |= set(cut)
        sets.append(V)
    need(len(set().union(*sets)) == sum(map(len, sets)), "the sets are not disjoint", who)
    merge, unequal = blocks_of(d, m)
    need(sorted(map(sorted, merge)) == sorted(sorted(x for x in V if isinstance(x, int)) for V in sets), "merge", who)
    B = lambda x: next((V for V in sets if x in V), {x})
    for x, y in unequal:
        need(any(v in adj and w in adj[v] and link((v, w)) not in gone for a, b in ((x, y), (y, x)) for v in B(a) for w in B(b)),
             "inequality", who, x, y)


# --------------------------------------------------------------------------
# the Row Lemma and the lemmas, without a size
# --------------------------------------------------------------------------
class Family:
    def __init__(self, d: dict):
        self.d, self.s, self.end = d, d["s"], d["end"]
        self.order = sorted(self.end)

        @lru_cache(None)
        def colours_of_u(front, hub):
            return self._colours_of_u(front, hub)
        self.U = colours_of_u

    def _colours_of_u(self, front, hub):
        """colour of u -> colours of the end piece; f1 (and with it the ring vertex 1, if m = 0) is left out"""
        out = {}
        if any(front[i - 1] == hub for i in self.d["hub_ring"]):
            return out
        col = {"h": hub}

        def go(i):
            if i == len(self.order):
                out.setdefault(col["u"], "".join(col[v] for v in self.end))
                return
            v = self.order[i]
            for x in "abcd":
                if all(x != (front[y - 1] if isinstance(y, int) else col.get(y)) for y in self.end[v] if y != "f"):
                    col[v] = x
                    go(i + 1)
                    del col[v]
        go(0)
        return out

    def row(self, front, O):
        """cases E, E*, H of the Row Lemma, as printed; None if none holds"""
        p, U = front[0], self.U(front, "a")
        for x in "bcd":
            if x in U and x != p:
                return "E " + U[x]
        if p in U and p in O:
            return "E* " + U[p]
        for e in O if len(O) == 1 else "bcd" if not O else "":
            U = self.U(front, e)
            for x in "abcd":
                if x in U and x != p:
                    return f"H, hub {e}, {U[x]}"
        return None

    def earlier(self, front, O, n):
        """the first lemma before n with this front and set of labels, after a renaming of b, c, d"""
        for L in self.d["lemmas"]:
            if L["n"] >= n:
                break
            for q in itertools.permutations("bcd"):
                t = dict(zip("abcd", ("a",) + q))
                if "".join(t[x] for x in front) == L["front"] and "".join(sorted(t[x] for x in O)) in L["labels"]:
                    moved = [x for x in "bcd" if t[x] != x]
                    return f"L{L['n']}" + (f" ({moved[0]} ↔ {moved[1]})" if len(moved) == 2 else
                                           f" (b, c, d → {t['b']}, {t['c']}, {t['d']})" if moved else "")
        return None

    def settle(self, front, O, n):
        return self.row(front, O) or self.earlier(front, O, n)


def outcomes(F: Family, L: dict, li: dict, O: str):
    """(front arcs in the block, new front, new set of labels, result) for one line and one set of labels O.
    With a swapped beginning the third entry is the letter of the first label, after the word `first`."""
    A, B = SPLITS[L["split"]]
    arcs, front, s = L["arcs"], L["front"], F.s
    last = len(arcs) - 1
    ops = set(li["swap"])
    avoid = {y for y in li["avoid"] if isinstance(y, int)}
    t = {A[0]: A[1], A[1]: A[0], B[0]: B[1], B[1]: B[0]}
    other = [x for x in O if x in B]
    is_row = (min(ops) - last) % 2 == 0
    need(all((q - last) % 2 == (0 if is_row else 1) for q in ops) and not avoid & ops, "line", F.d["key"], L["n"], li)
    wrap = front[0] in A                              # the arc of 1 goes on from the end of the row
    free = [q for q in range(last + 1) if (q - last) % 2 == (0 if is_row else 1) and q not in ops | avoid]
    for n in range(len(free) + 1):
        for more in itertools.combinations(free, n):
            Q = ops | set(more)
            if is_row and wrap and (0 in Q if other else (0 in Q) != (last in Q)):
                continue                              # the arc of 1 is `the row', or the arc of s
            new = "".join(t[x] if any(i + 1 in arcs[q] for q in Q) else x for i, x in enumerate(front))
            if not is_row:
                images = [[{x}, {t[x]}, {x, t[x]}] for x in other]
                for im in itertools.product(*images):
                    if "any label" in li["avoid"] and any(i != {x} for i, x in zip(im, other)):
                        continue
                    if "L₁" in li["avoid"] and other and not any(x in i for i, x in zip(im, other)):
                        continue
                    N = "".join(sorted({x for x in O if x in A}.union(*im)))
                    yield more, new, N, F.settle(new, N, L["n"])
            elif last not in Q:
                yield more, new, O, F.settle(new, O, L["n"])
            elif other:
                for x in other:                       # case R
                    U = F.U(new, "a")
                    yield more, new, "first " + x, "R " + U[x] if x in U and new[s - 1] != new[0] else None
            else:                                     # the whole row is swapped: a is renamed back
                z = {A[0]: A[1], A[1]: A[0]}
                g = "".join(z.get(x, x) for x in new)
                need(g[s - 1] == "a", "row", F.d["key"], L["n"])
                res = F.settle(g, O, L["n"])
                yield more, g, O, "W, " + res if res else None


def crosses(L: dict, M: int) -> int:
    """the crossing test with M labels of the other type behind the front; the number of choices looked at"""
    A, _ = SPLITS[L["split"]]
    k = len(L["arcs"])
    wrap = L["front"][0] in A
    chords = []
    for li in L["lines"]:
        c = set()
        for q in li["swap"]:
            is_row = (q - (k - 1)) % 2 == 0
            need(not (is_row and wrap and q == 0), "crossing test: the arc of 1 is part of the row", L["n"])
            for y in li["avoid"]:
                c |= {(q, x, is_row) for x in ([y] if isinstance(y, int) else [k + 2 * j for j in range(M if y == "any label" else min(M, 1))])}
            if is_row:
                c |= {(q, 0 if wrap and j == M - 1 else k + 2 * j + 1, True) for j in range(M)}
        chords.append(sorted(c))
    count = 0

    def cross(a, b):
        return a[2] != b[2] and (min(a[:2]) < b[0] < max(a[:2])) != (min(a[:2]) < b[1] < max(a[:2]))

    def go(i, chosen):
        nonlocal count
        need(i < len(chords), "crossing test: no two chords cross", L["n"], "labels of the other type:", M, "chords", chosen)
        for c in chords[i]:
            count += 1
            if not any(cross(c, x) for x in chosen):
                go(i + 1, chosen + [c])
    go(0, [])
    return count


def show_sets(Z) -> str:
    return ", ".join("{" + z + "}" if z else "∅" for z in in_order(Z))


def show_lemma(F: Family, L: dict, tally: dict) -> str:
    """the lemma as it has to be printed; every result is computed"""
    arcs = L["arcs"]
    out = [f"{L['n']}. `{L['front']}`, {show_labels(L['labels'])}; {L['split']}; arcs {' · '.join(map(arc_name, arcs))}"]
    for li in L["lines"]:
        D: dict = {}
        for O in L["labels"]:
            for more, new, N, res in outcomes(F, L, li, O):
                need(res, "a swap leads nowhere", F.d["key"], "lemma", L["n"], "line", li, new, N)
                D.setdefault((more, new), {}).setdefault(res, set()).add(N)
                tally["outcomes"] += 1
        tally["fronts"] += len(D)
        parts = []
        for (more, new), g in sorted(D.items(), key=lambda t: (len(t[0][0]), t[0])):
            say = [res + (" for " + ("first label " + ", ".join(sorted(x[-1] for x in Z)) if any("first" in x for x in Z) else show_sets(Z))
                          if len(g) > 1 else "") for res, Z in g.items()]
            parts.append((f"with {', '.join(arc_name(arcs[q]) for q in more)}: " if more else "") + f"`{new}` " + "; ".join(say))
        avoid = ", ".join(arc_name(arcs[y]) if isinstance(y, int) else y for y in li["avoid"])
        out.append("   " + " " * (L["n"] > 9) + " " * (L["n"] > 99) + f"- {' and '.join(arc_name(arcs[q]) for q in li['swap'])}" + (f", not with {avoid}" if avoid else "") + " → " + "; ".join(parts))
    return "\n".join(out)


def allowed_fronts(d: dict) -> list[str]:
    """the fronts of the words that the contraction gives, with a at s and the letters b, c, d in the order of their first use"""
    merge, unequal = blocks_of(d, 0)
    out = set()

    def go(w):
        if len(w) == d["s"]:
            if w[0] != w[-1] and all(len({w[i - 1] for i in b}) == 1 for b in merge) and all(w[x - 1] != w[y - 1] for x, y in unequal):
                z = {w[-1]: "a"}
                for x in w:
                    z.setdefault(x, "bcd"[len(z) - 1] if len(z) < 4 else "")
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
            need(res and "(" not in res, "a front that no lemma settles", F.d["key"], f, O)
            g.setdefault(re.sub(r"^L(\d+)$", r"Lemma \1", res), set()).add(O)
        if len(g) == 1 and next(iter(g)).startswith("E "):
            good.append(f"`{f}` {next(iter(g))}")
        else:
            rest.append(f"- `{f}`: " + "; ".join(f"{t} for {show_sets(Z)}" if len(g) > 1 else f"{t} for every set" for t, Z in g.items()))
    return (f"{len(good)} fronts always extend: " + ", ".join(good) + ".\n\n"
            + ("One front is left; by the set of labels:" if len(rest) == 1 else f"The other {len(rest)} fronts, by the set of labels:")
            + "\n\n" + "\n".join(rest))


def check_without_size(d: dict) -> dict:
    F = Family(d)
    t = dict(lemmas=len(d["lemmas"]), lines=sum(len(L["lines"]) for L in d["lemmas"]), fronts=0, outcomes=0, choices=0)
    need([L["n"] for L in d["lemmas"]] == list(range(1, t["lemmas"] + 1)), "numbers of the lemmas", d["key"])
    shown = []
    for L in d["lemmas"]:
        w = L["front"]
        need(len(w) == d["s"] and w[-1] == "a" != w[0] and all(x != y for x, y in zip(w, w[1:])) and len(L["arcs"]) > 1,
             "front", d["key"], L["n"])
        shown.append(show_lemma(F, L, t))
        B = SPLITS[L["split"]][1]
        for has in {any(x in B for x in O) for O in L["labels"]}:
            for M in {1, 2, 3, len(L["lines"]) + 2} if has else {0}:
                t["choices"] += crosses(L, M)
    compare(d["sec"]["LEMMAS"], "\n".join(shown), d["key"], "LEMMAS")
    compare(d["sec"]["FRONTS"], show_fronts(F), d["key"], "FRONTS")
    t["allowed"] = len(allowed_fronts(d))
    return t


def compare(printed: str, computed: str, *who) -> None:
    for i, (a, b) in enumerate(itertools.zip_longest(printed.splitlines(), computed.splitlines()), 1):
        need(a == b, "printed and computed differ", *who, f"line {i}\n  printed:  {a}\n  computed: {b}")


# --------------------------------------------------------------------------
# Theorem 1 as it is written in the draft, a copy made by hand
# --------------------------------------------------------------------------
@lru_cache(None)
def matchings(n: int):
    if n == 0:
        return ((),)
    return tuple(((0, k),) + tuple((a + 1, b + 1) for a, b in A) + tuple((a + k + 1, b + k + 1) for a, b in B)
                 for k in range(1, n, 2) for A in matchings(k - 1) for B in matchings(n - k - 1))


@lru_cache(None)
def patterns(n: int):
    """for n arcs, arc i between change edge i and change edge i + 1: the block number of every arc, for every pattern"""
    out = []
    for M in matchings(n):
        sig = [tuple(a <= i < b for a, b in M) for i in range(n)]
        out.append(tuple(sig.index(x) for x in sig))
    return out


def word_arcs(w: str, pair: str) -> list[list[int]]:
    r = len(w)
    inside = [x in pair for x in w]
    change = [i for i in range(r) if inside[i] != inside[i - 1]]
    return [[(p % r) + 1 for p in range(a, b if b > a else b + r)] for a, b in zip(change, change[1:] + change[:1])]


def swapped(w: str, arcs, block, pair: str) -> str:
    other = "".join(x for x in "abcd" if x not in pair)
    t = {pair[0]: pair[1], pair[1]: pair[0], other[0]: other[1], other[1]: other[0]}
    places = {p for i in block for p in arcs[i]}
    return "".join(t[x] if i in places else x for i, x in enumerate(w, 1))


PROSE = {1: ("bcbdcdba", "cd", "ad"), 2: ("bcdbadba", "cd", "ab"), 3: ("bcdbcbda", "bcd", "ab"), 4: ("bcdbcdba", "cd", "ac"),
         5: ("bcdacdba", "cd", "ab")}


def check_theorem_1(d: dict, mmax: int) -> tuple[int, int]:
    n, seen = 0, {}
    for m in range(mmax + 1):
        r = 8 + 2 * m
        for k, (front, al, pair) in PROSE.items():
            for t in itertools.product(al, repeat=m):
                w = front + "".join(x + "a" for x in t)
                arcs = word_arcs(w, pair)
                at = {p: i for i, a in enumerate(arcs) for p in a}
                row = range(8, r + 1, 2)
                for P in patterns(len(arcs)):
                    n += 1
                    block = lambda p: [i for i in range(len(arcs)) if P[i] == P[at[p]]]
                    has = lambda p, *ys: any(at[y] in block(p) for y in ys)
                    only = lambda p, *ys: all(i in {at[y] for y in (p, *ys)} or all(x > 8 and x % 2 for x in arcs[i]) for i in block(p))
                    alone = lambda p: len(block(p)) == 1

                    def E(p, **opts):
                        v = swapped(w, arcs, block(p), pair)
                        need(v[:8] in opts, "Theorem 1, Lemma", k, w, P, v)
                        col = dict(zip("xyzwu", opts[v[:8]]), h="a")
                        need(all(v[i - 1] != "a" for i in (1, 2, 3)) and col["u"] != v[0]
                             and all(col[z] != (v[y - 1] if isinstance(y, int) else col[y]) for z, l in d["end"].items() for y in l if y != "f"),
                             "Theorem 1, colours in Lemma", k, v, opts)

                    def to(p, j):
                        v = swapped(w, arcs, block(p), pair)
                        need(j < k and v[:8] == PROSE[j][0] and set(v[8::2]) <= set(PROSE[j][1]) and set(v[9::2]) <= {"a"},
                             "Theorem 1, Lemma", k, w, P, v)

                    if k == 1:
                        if not has(4, 6, *row):
                            case, ok = "4", alone(4)
                            E(4, bcbacdba="dbadc")
                        else:
                            case, ok = "123", not has(1, 5) and only(1, 7)
                            E(1, cbcdcdba="bdacb", cbcdcdca="bcadb")
                    elif k == 2:
                        if not has(2, 6):
                            case, ok = "23", only(2)
                            E(2, bdcbadba="dbcdc")
                        else:
                            case, ok = "45", alone(4)
                            E(4, bcdabdba="cbadc")
                    elif k == 3:
                        if not has(2, 5):
                            case, ok = "23", only(2, 7)
                            E(2, bdcbcbda="dcabd", bdcbcbca="dbadc")
                        else:
                            case, ok = "4", alone(4)
                            E(4, bcdacbda="bdabc")
                    elif k == 4:
                        case, ok = ("34", alone(3)) if has(5, 2) else ("67", only(6)) if has(5, *row) else ("5", alone(5))
                        to(*{"34": (3, 1), "67": (6, 3), "5": (5, 2)}[case])
                    elif not has(2, 5):
                        case, ok = "23", only(2)
                        E(2, bdcacdba="dbadc")
                    else:
                        case, ok = "4", alone(4)
                        to(4, 4)
                    need(ok, "Theorem 1, a claim about blocks in Lemma", k, "case", case, w, P)
                    seen[k, case] = seen.get((k, case), 0) + 1
    need(len(seen) == 11, "Theorem 1: a case never occurs", seen)
    return n, len(seen)


# --------------------------------------------------------------------------
# the figures of Theorem 1
# --------------------------------------------------------------------------
def figure(d: dict, m: int) -> str:
    """HexTail with an even hub: h is joined to every vertex of the first row and to 2; every other edge is drawn"""
    adj, r = build(d, m)
    top = [3, "x", "y", "u"] + [f"f{i}" for i in range(1, 2 * m + 1)] + [1]
    col = {v: 4 + 10 * i for i, v in enumerate(top)}
    low = {4: 9, 5: 14, "z": 19, "w": 29, **{8 + i: 39 + 10 * i for i in range(2 * m + 1)}}
    place_ = {**{v: (8, c) for v, c in col.items()}, **{v: (13, c) for v, c in low.items()}, 6: (18, 14), 7: (18, 24)}
    width = max(col.values()) + 6
    g = [[" "] * width for _ in range(19)]

    def write(y, x, text):
        x -= (len(text) - 1) // 2
        g[y][x:x + len(text)] = list(text)
    drawn = set()

    def line(a, b):
        (y1, x1), (y2, x2) = sorted((place_[a], place_[b]))
        if y1 == y2:
            for x in range(min(x1, x2) + 1, max(x1, x2)):
                g[y1][x] = "-"
        else:
            need(abs(x1 - x2) in (0, y2 - y1), "figure", a, b)
            step = (x2 > x1) - (x2 < x1)
            for i in range(1, y2 - y1):
                g[y1 + i][x1 + step * i] = "|" if not step else "\\" if step > 0 else "/"
        drawn.add(frozenset((a, b)))
    for row in (top, [v for v, _ in sorted(low.items(), key=lambda t: t[1])], [6, 7]):
        for a, b in zip(row, row[1:]):
            line(a, b)
    pairs = {frozenset((v, x)) for v, l in adj.items() if v != "h" for x in l if x != "h"} | {frozenset((i, i % r + 1)) for i in range(1, r + 1)}
    frame = {frozenset((1, 2)), frozenset((2, 3))}
    for p in sorted(pairs - frame - drawn - {frozenset((7, 8))}, key=str):
        line(*p)
    for x in range(25, 39):                           # the ring edge 7 - 8 goes round the corner
        g[18][x] = "-"
    g[18][39] = "'"
    for y in range(14, 18):
        g[y][39] = "|"
    drawn.add(frozenset((7, 8)))
    need(drawn | frame == pairs, "figure", "edges", drawn ^ pairs)
    a, b, mid = col[3], col[1], (col[3] + col[1]) // 2
    for x in range(a, b + 1):
        g[0][x] = "-" if (x - a) % 2 == 0 else " "
    for y in range(1, 8):
        g[y][a] = g[y][b] = "|"
    g[0][a] = g[0][b] = "."
    g[1][mid] = g[2][mid] = "|"
    write(0, mid, " 2 ")
    write(3, mid, "h")
    write(5, mid, "(h is joined to every")
    write(6, mid, "vertex of the next row)")
    for v, (y, x) in place_.items():
        write(y, x, str(v))
    return "\n".join("".join(ln).rstrip() for ln in g)


# --------------------------------------------------------------------------
def marked(text: str, name: str) -> str:
    a, b = f"<!-- BEGIN {name} -->\n", f"\n<!-- END {name} -->"
    need(text.count(a) == 1 and text.count(b) == 1 and text.index(a) < text.index(b), "draft", "marks of", name)
    return text[text.index(a) + len(a):text.index(b)]


def read_tables() -> dict:
    return {k: read_family(k, (TABLES / f[0]).read_text(encoding="utf-8")) for k, f in FAMILIES.items()}


def read_first(fams: dict) -> dict:
    """The first table of Theorem 3.  All but the last two parts has to be the same as in the file that is used."""
    k, file = FIRST
    d = read_family(k, (TABLES / file).read_text(encoding="utf-8"))
    need(all(d["sec"][x] == fams[k]["sec"][x] for x in ALL[:-2]) and d["sec"]["LEMMAS"] != fams[k]["sec"]["LEMMAS"], "first table", file)
    return d


def show_counts(tallies: dict, fams: dict) -> str:
    out = ["| Theorem | Family | s | Lemmas | Lines | New fronts | Fronts that the reducer allows |", "|---|---|---|---|---|---|---|"]
    for k, t in ((k, tallies[k]) for k in fams):
        out.append(f"| {FAMILIES[k][2]} | {FAMILIES[k][1]} | {fams[k]['s']} | {t['lemmas']} | {t['lines']} | {t['fronts']} | {t['allowed']} |")
    return "\n".join(out)


def show_two(fams: dict, first: dict, tallies: dict) -> str:
    """The two tables of Theorem 3 side by side.  "Signs" are the characters of the parts LEMMAS and FRONTS of the two files."""
    k, old, new = FIRST[0], tallies["first"], tallies[FIRST[0]]
    avoid = lambda d: sum(len(li["avoid"]) for L in d["lemmas"] for li in L["lines"])
    size = lambda d, part: len(d["sec"][part].strip())
    return "\n".join(["| Theorem 3 | Lemmas | Lines | New fronts | Arcs after \"not with\" | Signs, lemmas | Signs, table of fronts |", "|---|---|---|---|---|---|---|"] + [
        f"| {name} | {t['lemmas']} | {t['lines']} | {t['fronts']} | {avoid(d)} | {size(d, 'LEMMAS')} | {size(d, 'FRONTS')} |"
        for name, d, t in (("first table", first, old), ("table above", fams[k], new))])


def check_draft(text: str, fams: dict, tallies: dict, found: dict) -> None:
    for k, (_, title, no) in FAMILIES.items():
        for sec in IN_DRAFT[no]:
            compare(marked(text, f"{sec} {k}"), fams[k]["sec"][sec], "draft", sec, k)
    compare(marked(text, "COUNTS"), show_counts(tallies, fams), "draft", "COUNTS")
    compare(marked(text, "TWOTABLES"), show_two(fams, read_first(fams), tallies), "draft", "TWOTABLES")
    d = fams["HexTailEven"]
    for m, no in ((0, 8), (1, 344)):
        need(found["HexTailEven"][6 + 2 * m] == no, "members", no)
        compare(marked(text, f"FIGURE {no}"), "```\n" + figure(d, m) + "\n```", "draft", "FIGURE", no)
    said = {int(r[0]): (r[1], int(r[2])) for r in cells(marked(text, "MEMBERS"))}
    true = {no: (FAMILIES[k][1].split(",")[0], N) for k, x in found.items() for N, no in x.items() if no}
    need(said == true, "draft", "MEMBERS", said, true)
    for name in re.findall(r"`((?:src|results|notes)/[\w/.-]+)`", text):
        need((ROOT / name).exists(), "draft", f"{name} does not exist")


def check(text: str | None, fams: dict, mmax: int, say=print) -> dict:
    tallies = {}
    found = members(fams)
    for k, d in fams.items():
        n = 0
        for m in range(mmax + 1):
            check_configuration(d, m)
            n += check_ring(d, m) + check_blocks(d, m)
            check_contraction(d, m)
        tallies[k] = check_without_size(d)
        t = tallies[k]
        say(f"{FAMILIES[k][1]}: m = 0 to {mmax}: {n} paths; without a size: {t['lemmas']} lemmas, {t['lines']} lines, {t['outcomes']} swaps "
            f"with sets of labels, {t['choices']} choices of chords; hub: number among the 633: {found[k]}")
    t = tallies["first"] = check_without_size(read_first(fams))
    say(f"the first table of {FAMILIES[FIRST[0]][1]}: {t['lemmas']} lemmas, {t['lines']} lines, {t['fronts']} new fronts, {t['outcomes']} swaps with sets of labels, "
        f"{t['choices']} choices of chords")
    n, c = check_theorem_1(fams["HexTailEven"], mmax)
    say(f"the proof of Theorem 1 as written: {n} pairs of a word and a pattern, {c} cases")
    if text is not None:
        check_draft(text, fams, tallies, found)
        say("the draft has the same tables")
    return tallies


def main(args: list[str]) -> int:
    if len(args) > 1 or args and not args[0].isdigit():
        print(__doc__)
        return 2
    t = time.time()
    try:
        check(DRAFT.read_text(encoding="utf-8"), read_tables(), int(args[0]) if args else MMAX)
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
