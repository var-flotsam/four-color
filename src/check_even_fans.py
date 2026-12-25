"""Check the draft L017: for even k >= 8 no vertex with a path of k fives around it appears in a minimal counterexample.

Usage:
  python -m src.check_even_fans [kmax]       rows for even k from 8 to kmax, default 14 (some seconds; 16 takes about a minute, 18
                                             some minutes)

The exit code is 0 only if all is right. What no program checks stands in the draft, section 9.

Read from the draft are what stands between the marks BEGIN and END (the rules, the table SETS, the cells, the rows), the new fronts
in the examples and some printed numbers; read from results/even_fans/cases.txt is every line. The proofs of the lemmas, the sentences and the colourings in the examples are
not read: a false change there is accepted. Order of the work: the contraction of Lemma 2 on the lists of neighbours; (P4) and the
blocks; Lemmas A, B, R against "extends"; Theorem L; every row for every word and every pattern; cases.txt; last a check that uses no
length k. Nothing is imported from the other programs of the repository. src/test_even_fans.py does the same in a second way.
"""
from __future__ import annotations

import itertools
import re
import sys
import time
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "notes" / "draft-L017-even-fans.md"
CASES = ROOT / "results" / "even_fans" / "cases.txt"
KMAX = 14
COL = "abcd"
FV = ["y2", "y1", "y0", "p", "q", "t", "x0", "x1", "x2"]     # the front, in ring order


class Rejected(Exception):
    pass


def need(ok, reason: str, *what) -> None:
    if not ok:
        raise Rejected(reason + ": " + " ".join(map(str, what)))


# --------------------------------------------------------------------------
# the ring: p q t x0 .. xk are the places 0 .. k+3
# --------------------------------------------------------------------------
def front_places(k):
    return [k + 1, k + 2, k + 3, 0, 1, 2, 3, 4, 5]


def odd_places(k):          # x3, x5, .., x_{k-3}
    return [3 + i for i in range(3, k - 2, 2)]


def label_places(k):        # x4, x6, .., x_{k-4}
    return [3 + i for i in range(4, k - 3, 2)]


def make(k, front, labels):
    w = ["a"] * (k + 4)
    for i, c in zip(front_places(k), front):
        w[i] = c
    for i, c in zip(label_places(k), labels):
        w[i] = c
    return tuple(w)


def is_proper(w):
    return all(w[i] != w[i - 1] for i in range(len(w)))


@lru_cache(None)
def extends(w):
    """is there a proper colouring of the hub and of v1..vk ?  (path recursion)"""
    k = len(w) - 4
    for h in COL:
        if h in w[:3]:
            continue
        cur = {w[2]}                                   # v1 is next to t
        for i in range(1, k + 1):
            cur = {c for c in COL if c != h and c != w[2 + i] and c != w[3 + i] and (cur - {c})}
        if cur - {w[0]}:                               # vk is next to p
            return True
    return False


def extends_graph(w):
    """the same by backtracking in the graph itself"""
    k = len(w) - 4
    adj = {i: set() for i in range(k + 1)}             # 0 = hub, 1..k = fives
    ring = {i: set() for i in range(k + 1)}
    ring[0] = {0, 1, 2}
    for i in range(1, k + 1):
        adj[0].add(i)
        adj[i].add(0)
        ring[i] |= {2 + i, 3 + i}
        if i < k:
            adj[i].add(i + 1)
            adj[i + 1].add(i)
    ring[1].add(2)
    ring[k].add(0)
    col = {}

    def go(v):
        if v > k:
            return True
        for c in COL:
            if all(w[r] != c for r in ring[v]) and all(col.get(u) != c for u in adj[v]):
                col[v] = c
                if go(v + 1):
                    return True
                del col[v]
        return False
    return go(0)


# --------------------------------------------------------------------------
# Lemma 2: the contraction
# --------------------------------------------------------------------------

def check_contraction(k: int) -> None:
    """The sets M and N of Lemma 2 for Fan(k), on the cyclic lists of neighbours: both are connected by the edges that are kept, they have
    no common vertex, every five is in one of them or deleted, no two vertices of one set are adjacent by an edge that is left (this uses
    Lemma 1 of L016 and the argument on p and x_{k-1}), and hp, hq, ht survive as edges between different vertices."""
    v = [2] + list(range(k + 5, 2 * k + 5)) + [0]          # v_0 = t, v_1, ..., v_k, v_{k+1} = p; the hub is k + 4
    h, x = k + 4, lambda i: i + 3
    around = {h: [0, 1, 2] + v[1:-1], **{v[i]: [h, v[i - 1], x(i - 1), x(i), v[i + 1]] for i in range(1, k + 1)}}
    odd = list(range(3, k - 2, 2))
    keep_m = [(h, v[1]), (v[1], x(0))] + [e for i in odd for e in ((h, v[i]), (v[i], x(i)))]
    keep_n = [(v[k], 0), (v[k], x(k - 1))]
    M, N = {z for e in keep_m for z in e}, {z for e in keep_n for z in e}
    need(all(b in around[a] for a, b in keep_m + keep_n), "Lemma 2", "an edge that is kept is no edge")
    for some, edges in ((M, keep_m), (N, keep_n)):
        need(len(edges) == len(some) - 1, "Lemma 2", "no tree")
        reached = {edges[0][0]}
        for _ in edges:
            reached |= {z for e in edges if set(e) & reached for z in e}
        need(reached == some, "Lemma 2", "not connected")
    need(not M & N, "Lemma 2", "M and N meet")
    gone = {v[i] for i in range(2, k - 1, 2)} | {v[k - 1]}
    need(gone | (M | N) - set(range(k + 4)) == set(v[1:-1]) | {h} and not gone & (M | N), "Lemma 2", "the fives")
    ring_m, ring_n = sorted(M & set(range(k + 4))), sorted(N & set(range(k + 4)))
    need(ring_m == [x(0)] + odd_places(k) and ring_n == [0, x(k - 1)], "Lemma 2", "the merge")
    need(all(b - a >= 2 for a, b in zip(ring_m, ring_m[1:])), "Lemma 2", "two neighbours in M")
    row = around[v[k]]                                     # p and x_{k-1} are not consecutive around v_k
    need((row.index(0) - row.index(x(k - 1))) % 5 not in (1, 4), "Lemma 2", "p and x_{k-1}")
    need(not M & {0, 1, 2} and not N & {1, 2}, "Lemma 2", "p, q, t")


# --------------------------------------------------------------------------
# patterns
# --------------------------------------------------------------------------
@lru_cache(None)
def pairings(n):
    """all non-crossing pairings of the change edges 0..n-1; change edge i lies before arc i"""
    if n == 0:
        return ((),)
    out = []
    for j in range(1, n, 2):
        for A in pairings(j - 1):
            for B in pairings(n - j - 1):
                out.append(((0, j),) + tuple((a + 1, b + 1) for a, b in A) + tuple((a + j + 1, b + j + 1) for a, b in B))
    return tuple(out)


@lru_cache(None)
def pattern_blocks(n):
    """for every pairing: (partner list, list of blocks as frozensets of arcs)"""
    out = []
    for M in pairings(n):
        partner = [0] * n
        for a, b in M:
            partner[a], partner[b] = b, a
        key = {}
        for arc in range(n):
            key.setdefault((arc % 2, tuple(a <= arc < b for a, b in M)), []).append(arc)
        out.append((tuple(partner), tuple(frozenset(v) for v in key.values())))
    return tuple(out)


def separated(M, a, b):
    """exactly one edge of some pair lies between arc a and arc b"""
    a, b = min(a, b), max(a, b)
    return any((a < e <= b) != (a < f <= b) for e, f in M)


def check_block_facts(nmax):
    cnt = 0
    for n in range(2, nmax + 1, 2):
        for M, (partner, blocks) in zip(pairings(n), pattern_blocks(n)):
            cnt += 1
            blk = {a: B for B in blocks for a in B}
            for a in range(n):
                for b in range(a + 2, n, 2):
                    need((blk[a] == blk[b]) == (not separated(M, a, b)), "blocks", M)
                left, right = (a - 1) % n, (a + 1) % n
                if n > 2:
                    need((blk[left] == blk[right]) == (len(blk[a]) == 1), "(P1)", M)
                for b in blk[a]:
                    if b > a:
                        for B in blocks:
                            if B is not blk[a] and min(B) % 2 != a % 2:
                                need(len({a < z < b for z in B}) == 1, "(P2)", M)
            for e in range(n):                          # (P4)
                f = partner[e]
                st = []
                i = e
                while i != f:
                    st.append(i)
                    i = (i + 1) % n
                for B in blocks:
                    need(len({z in st for z in B}) == 1, "(P4)", "stretch", M)
                need(blk[e] == blk[(f - 1) % n], "(P4)", "same block", M)
                if e == (f - 1) % n:
                    need(len(blk[e]) == 1, "(P4)", "single arc", M)
    return cnt


def arcs_of(w, pair):
    r = len(w)
    first = [i for i in range(r) if (w[i] in pair) != (w[i - 1] in pair)]
    out = []
    for j, s in enumerate(first):
        e = first[(j + 1) % len(first)]
        L = []
        i = s
        while True:
            L.append(i)
            i = (i + 1) % r
            if i == e:
                break
        out.append(L)
    return out


def exchange(w, places, pair):
    o = [c for c in COL if c not in pair]
    m = {pair[0]: pair[1], pair[1]: pair[0], o[0]: o[1], o[1]: o[0]}
    w = list(w)
    for i in places:
        w[i] = m[w[i]]
    return tuple(w)


# --------------------------------------------------------------------------
# the lemmas A, B, R
# --------------------------------------------------------------------------
def end_set(s, first, three, third_odd):
    """colours of v3 (or v_{k-2}): first = t or p, three = x0 x1 x2 or y0 y1 y2, third_odd = x3 or x_{k-3}"""
    out = set()
    for a in COL:
        if a in (s, first, three[0], three[1]):
            continue
        for b in COL:
            if b in (s, three[1], three[2], a):
                continue
            out |= {c for c in COL if c not in (s, three[2], third_odd, b)}
    return out


def sets(w, s):
    k = len(w) - 4
    left = end_set(s, w[2], w[3:6], w[6])
    right = end_set(s, w[0], (w[3 + k], w[2 + k], w[1 + k]), w[k])
    return right, left


def lemma_A(w):
    k = len(w) - 4
    a = w[6]
    if len({w[i] for i in odd_places(k)}) > 1 or a in w[:3]:
        return False
    r, l = sets(w, a)
    if not r or not l:
        return False
    return len(r | l) >= 2 or (r == l and next(iter(r)) in {w[i] for i in label_places(k)})


def lemma_B(w):
    k = len(w) - 4
    lab = {w[i] for i in label_places(k)}
    if len({w[i] for i in odd_places(k)}) > 1 or len(lab) > 1:
        return False
    s = next(iter(lab))
    if s in w[:3]:
        return False
    r, l = sets(w, s)
    return any(x != y for x in r for y in l)


def lemma_R(w, a="a"):
    k = len(w) - 4
    be = w[6]
    if be == a or a in w[:3]:
        return False
    j = 2
    while 2 * j + 1 <= k - 3 and w[3 + 2 * j + 1] == be:
        j += 1                                         # the run is x3 .. x_{2j-1}
    if 2 * j > k - 4:
        return False
    if any(w[3 + i] != a for i in range(4, 2 * j - 1, 2)):
        return False
    if any(w[3 + i] != a for i in range(2 * j + 1, k - 2, 2)) or any(w[3 + i] == a for i in range(2 * j, k - 3, 2)):
        return False
    ell = w[3 + 2 * j]
    if ell in (a, be):
        return False
    r, l = sets(w, a)
    return ell in l and bool(r - {be})


def mirror(w):
    return (w[2], w[1], w[0]) + tuple(w[3:][::-1])


def check_lemmas():
    out = []
    for k in (8, 10, 12):
        n = ext = 0
        for f in itertools.product(COL, repeat=9):
            if f[0] == "a" or f[8] == "a" or any(f[i] == f[i + 1] for i in range(8)):
                continue
            # up to renaming b, c, d
            seen = [c for c in dict.fromkeys(f) if c != "a"]
            if seen != sorted(seen) or seen != list("bcd")[:len(seen)]:
                continue
            for lab in itertools.product("bcd", repeat=k // 2 - 3):
                w = make(k, f, lab)
                A, B, e = lemma_A(w), lemma_B(w), extends(w)
                need((A or B) == e, "Lemma A or B", k, "".join(w))
                n += 1
                ext += e
        out.append("Lemmas A and B, k = %d: %d normal words, %d extend" % (k, n, ext))
        extends.cache_clear()
    nr = 0
    for k in (8, 10):
        m = k // 2 - 3                                   # number of labels
        for j in range(2, m + 2):
            for be in "bcd":
                for f in itertools.product(COL, repeat=9):
                    if f[0] == "a" or f[8] == be or any(f[i] == f[i + 1] for i in range(8)):
                        continue
                    for lab in itertools.product("bcd", repeat=m - (j - 2)):
                        if lab[0] == be:
                            continue
                        w = list(make(k, f, ("a",) * (j - 2) + lab))
                        for i in range(3, 2 * j, 2):
                            w[3 + i] = be
                        w = tuple(w)
                        need(is_proper(w), "words", "two neighbours have one colour", "".join(w))
                        if lemma_R(w):
                            nr += 1
                            need(extends(w), "Lemma R", "".join(w))
        extends.cache_clear()
    out.append("Lemma R: %d words with its conditions (k = 8, 10), all extend" % nr)
    return out


# --------------------------------------------------------------------------
# reading proofs.md
# --------------------------------------------------------------------------
def between(text, name):
    m = re.search(r"<!-- BEGIN %s -->\n(.*?)<!-- END %s -->" % (name, name), text, re.S)
    need(m, "marks", name)
    return m.group(1)


EDGE = {"y2|a": 0, "y2|y1": 1, "y1|y0": 2, "y0|p": 3, "p|q": 4, "q|t": 5, "t|x0": 6, "x0|x1": 7, "x1|x2": 8, "x2|a": 9, "T|": "T|"}


def parse_rule(s):
    """edge ~ e, e -> answer ; ... ; else -> answer"""
    s = s.strip()
    head, rest = s.split("~", 1)
    e = head.strip()
    need(e in EDGE, "edge", e)
    parts, depth, cur = [], 0, ""
    for ch in rest:
        if ch == "(":
            depth += 1
        if ch == ")":
            depth -= 1
        if ch == ";" and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    ex, default = {}, None
    for p in parts:
        lhs, rhs = p.split("->", 1)
        rhs = rhs.strip()
        ans = parse_rule(rhs[1:-1]) if rhs.startswith("(") else rhs
        if isinstance(ans, str):
            need(ans in FV or ans == "L", "answer", ans)
        if lhs.strip() == "else":
            need(default is None, "rule", "two else")
            default = ans
        else:
            for g in lhs.split(","):
                g = g.strip()
                need(g in EDGE and g not in ex, "rule", "partner", g)
                ex[g] = ans
    need(default is not None, "no else")
    return (e, ex, default)


def read(text):
    rules = {}
    for l in between(text, "RULES").splitlines():
        m = re.match(r"R(\d+): (.*)$", l)
        if m:
            need(int(m[1]) == len(rules) + 1, "rule", "number")
            rules[int(m[1])] = parse_rule(m[2])
    rows = []
    for l in between(text, "ROWS").splitlines():
        c = [x.strip() for x in l.strip().strip("|").replace("\\|", "/").split("|")]
        if not c[0].isdigit():
            continue
        need(len(c) == 6 and int(c[0]) == len(rows) + 1, "row", l)
        front = c[1].strip("`").replace(" ", "")
        need(len(front) == 9 and front[0] != "a" and front[8] != "a" and all(front[i] != front[i + 1] for i in range(8)), "front", l)
        labs = {}
        for x in c[2].split():
            P, lev = x.split(":")
            need(P and P == "".join(sorted(set(P))) and set(P) <= set("bcd") and P not in labs, "labels", l)
            labs[P] = int(lev)
        pair, oth = c[3].split(" / ")
        need(sorted(pair + oth) == list(COL) and pair[0] == "a", "split", l)
        res = {}
        for x in c[5].split(";"):
            a, r = x.split(":")
            res[a.strip()] = {z.strip() for z in r.split(",")}
        rows.append(dict(front=front, labels=labs, pair=pair, rule=int(c[4]), result=res))
    return rules, rows


@lru_cache(None)
def family(front, P):
    """a name for the family that does not change under renaming b, c, d and reflection"""
    best = None
    for pm in itertools.permutations("bcd"):
        m = dict(zip(COL, "a" + "".join(pm)))
        for g in (front, front[::-1]):
            z = ("".join(m[c] for c in g), "".join(sorted(m[c] for c in P)))
            if best is None or z < best:
                best = z
    return best


@lru_cache(None)
def family_of_word(w):
    k = len(w) - 4
    if len({w[i] for i in odd_places(k)}) > 1:
        return None
    a = w[6]
    m = {a: "a", **dict(zip([c for c in COL if c != a], "bcd"))}
    return family("".join(m[w[i]] for i in front_places(k)), "".join(sorted({m[w[i]] for i in label_places(k)})))


# --------------------------------------------------------------------------
# the reducer
# --------------------------------------------------------------------------
CELL_R = [("b", "a"), ("c", "a"), ("b", "b"), ("c", "b"), ("b", "c"), ("c", "c")]          # y2, y0
ALLP = ["b", "c", "d", "bc", "bd", "cd", "bcd"]


def check_reducer(text, where):
    cells = {}
    for l in between(text, "CELLS").splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if c[0].startswith("t x1"):
            need(c[1:] == ["y2 y0 = %s %s" % x for x in CELL_R], "cells", "head")
        m = re.match(r"([bd]) ([bcd]) ([bcd])$", c[0])
        if m:
            need(len(c) == 7, "cells", l)
            for r, x in zip(CELL_R, c[1:]):
                cells[m[1], m[2], m[3], r] = x
    need(len(cells) == 72, "cells", "number", len(cells))
    used = set()
    # cells: exact statement for every label set, k = 12 (all label sets occur) and k = 8, 10
    for (t, x1, x2, (y2, y0)), x in cells.items():
        f = y2 + "d" + y0 + "dc" + t + "a" + x1 + x2
        Es = set()
        rowsin = set()
        for P in ALLP:
            es = set()
            for k in (8, 10, 12):
                for lab in itertools.product(P, repeat=k // 2 - 3):
                    if set(lab) == set(P):
                        w = make(k, f, lab)
                        es.add(lemma_A(w) or lemma_B(w))
                        need(es <= {extends(w)}, "cells", f, P)
            need(len(es) == 1, "cells", "not uniform", f, P)
            if es == {True}:
                Es.add(P)
            else:
                need(family(f, P) in where, "cells", "no row", f, P)
                rowsin.add(where[family(f, P)][0])
        m = re.match(r"^(E|[\d, ]+)(?: \((.*)\))?$", x)
        need(m, "cells", "text", x)
        if m[1] == "E":
            need(len(Es) == 7 and not m[2], "cells", "E", f, x)
        else:
            need({int(z) for z in m[1].split(",")} == rowsin, "cells", "rows", f, x, rowsin)
            if m[2] is None:
                said = set()
            elif m[2] == "E if d is a label":
                said = {P for P in ALLP if "d" in P}
            else:
                need(m[2].startswith("E for "), "cells", "text", x)
                said = set(m[2][6:].split(", "))
            need(said == Es, "cells", "E for", f, x, Es)
        used |= rowsin
    # the small table of sets
    said = {}
    for l in between(text, "SETS").splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if c[0].startswith("---") or c[0].startswith("t x"):
            continue
        need(len(c) == 9, "sets", l)
        for i in (0, 2, 4):
            for z in filter(None, c[i].split(", ")):
                need(("L", z) not in said, "sets", "twice", z)
                said["L", z] = c[i + 1]
        if c[7]:
            for z in c[7].split(", "):
                said["R", z] = c[8]
    sh = lambda s: "{%s}" % ", ".join(sorted(s)) if s else "∅"
    for t in "bd":
        for x1, x2 in itertools.permutations("bcd", 2):
            need(said.pop(("L", t + " " + x1 + x2), None) == sh(end_set("a", t, "a" + x1 + x2, "a")), "sets", "left", t, x1, x2)
    for y2, y0 in CELL_R:
        need(said.pop(("R", y2 + y0), None) == sh(end_set("a", "d", (y0, "d", y2), "a")), "sets", "right", y2, y0)
    need(not said, "sets", "extra", said)
    # brute force: every word that the merge and the edges allow
    cnt = []
    for k in (8, 10, 12):
        n = left = 0
        blk = [3] + odd_places(k)
        free = [i for i in range(k + 4) if i not in blk and i not in (0, k + 2)]
        for v in itertools.product(COL, repeat=len(free) + 1):
            if v[0] != "b":                              # x0 = a and p = b up to renaming
                continue
            w = [None] * (k + 4)
            for i in blk:
                w[i] = "a"
            w[0] = w[k + 2] = v[0]
            for i, c in zip(free, v[1:]):
                w[i] = c
            if w[1] == "a" or not is_proper(w):
                continue
            w = tuple(w)
            n += 1
            if not extends(w):
                left += 1
                need(family_of_word(w) in where, "Theorem L", "a word that is left has no row", "".join(w))
        cnt.append((k, n, left))
        extends.cache_clear()
        family_of_word.cache_clear()
    return len(used), cnt


# --------------------------------------------------------------------------
# the rows
# --------------------------------------------------------------------------
def locate(w, pair, k):
    """arcs, start -> arc, names of change edges, arc of every named vertex"""
    A = arcs_of(w, pair)
    n = len(A)
    own = {i: j for j, L in enumerate(A) for i in L}
    fp = front_places(k)
    seq = [k] + fp + [6]                                  # x_{k-3}, front, x3
    edge = {}
    for name, j in EDGE.items():
        if name != "T|" and own[seq[j]] != own[seq[j + 1]]:
            edge[name] = own[seq[j + 1]]                  # change edge i lies before arc i
    tl = own[6]
    T = None
    if any(w[i] not in pair for i in label_places(k)):
        T = (tl + 1) % n
        edge["T|"] = T
    arc = {v: own[i] for v, i in zip(FV, fp)}
    if T is not None:
        need(len(A[T]) == 1 and A[T][0] in label_places(k), "rows", "L is not one label")
        arc["L"] = T
    return A, n, edge, arc


def mentions_T(rule):
    e, ex, default = rule
    return e == "T|" or "T|" in ex or any(mentions_T(a) for a in list(ex.values()) + [default] if not isinstance(a, str))


def partner_name(f, edge, T_named):
    """the name of a change edge in cases.txt: a front edge by its name, T| if the rule speaks of it, else tail"""
    for g, z in edge.items():
        if z == f and g != "T|":
            return g
    return "T|" if T_named and edge.get("T|") == f else "tail"


def follow(rule, partner, edge, arc, path=None):
    """the arc the rule names; the partners met on the way are added to path"""
    while True:
        e, ex, default = rule
        need(e in edge, "rows", "a question about an edge that is no change edge", e)
        f = partner[edge[e]]
        if path is not None:
            path.append(f)
        ans = default
        for g, a in ex.items():
            if g in edge and edge[g] == f:
                ans = a
        if isinstance(ans, str):
            need(ans in arc, "rows", "arc", ans)
            return ans
        rule = ans


def names_in_rules(rules, rows):
    """What section 6 of the draft says about the edges a rule names. Returns the rows in which a named partner is no change edge, with
    these partners, and the rows in which a partner named under the first question is a change edge but cut off by parity."""
    no_change, parity = {}, {}

    def crossing(front, pair, e):
        """(type of the arc before e, type of the arc after e); T| goes from T, which has the type with a, to L"""
        if e == "T|":
            return True, False
        ring = "a" + front + "a"
        return ring[EDGE[e]] in pair, ring[EDGE[e] + 1] in pair

    def go(no, r, rule, reached, first):
        e, ex, default = rule
        ce = crossing(r["front"], r["pair"], e)
        need(not reached or ce[0] != ce[1], "rule", "asks about an edge that is no change edge", no, e)
        for g, ans in ex.items():
            cg = crossing(r["front"], r["pair"], g)
            if reached and cg[0] == cg[1]:
                no_change.setdefault(no, set()).add(g)
            elif reached and cg == ce:                  # an odd number of change edges between e and g
                need(first, "rule", "a second question names a partner cut off by parity", no, g)
                parity.setdefault(no, set()).add(g)
            if not isinstance(ans, str):
                go(no, r, ans, reached and cg[0] != cg[1] and cg != ce, False)
        need(isinstance(default, str), "rule", "a question after else")

    for no, r in enumerate(rows, 1):
        go(no, r, rules[r["rule"]], True, True)
    return no_change, parity


def check_rows(rules, rows, where, k, collect=None):
    pairs_done = 0
    for no, r in enumerate(rows, 1):
        rule = rules[r["rule"]]
        pair = r["pair"]
        T_named = mentions_T(rule)
        for P, lev in r["labels"].items():
            for lab in itertools.product(P, repeat=k // 2 - 3):
                if set(lab) != set(P):
                    continue
                w = make(k, r["front"], lab)
                need(is_proper(w), "words", "two neighbours have one colour", "".join(w))
                A, n, edge, arc = locate(w, pair, k)
                memo = {}
                names = {}
                for partner, blocks in pattern_blocks(n):
                    pairs_done += 1
                    path = [] if collect is not None else None
                    a = follow(rule, partner, edge, arc, path)
                    if path:
                        path = tuple(path)
                        if path not in names:
                            names[path] = "+".join(partner_name(f, edge, T_named) for f in path)
                        path = names[path]
                    B = next(B for B in blocks if arc[a] in B)
                    key = (a, B)
                    if key in memo:
                        if collect is not None:
                            collect[memo[key][0]].add(memo[key][1] + (path,))
                        continue
                    need(2 * len(B) < n, "rows", no, "the block is everything of its type", "".join(w))
                    places = [i for b in B for i in A[b]]
                    z = exchange(w, places, pair)
                    out = "A" if lemma_A(z) else "B" if lemma_B(z) else "R" if lemma_R(z) else None
                    if out is None:
                        g = family_of_word(z)
                        need(g is not None and g in where, "rows", no, "labels", P, "".join(w), "->", "".join(z), "open")
                        need(where[g][1] < lev, "rows", no, "labels", P, "level", lev, "leads to level", where[g][1], "row", where[g][0])
                        out = where[g][0]
                    if isinstance(out, str):
                        need(extends(z), "rows", no, "claimed to extend", "".join(z))
                    memo[key] = None
                    if collect is not None:
                        fv = tuple(v for v, i in zip(FV, front_places(k)) if i in places)
                        labs = any(i in places for i in label_places(k))
                        odd = [i for i in odd_places(k) if i in places]
                        kind = "" if not odd else "all the tail" if len(odd) == len(odd_places(k)) else "T" if 6 in odd else "?"
                        need(kind != "?", "rows", no, "tail")
                        nf = "".join(z[i] for i in front_places(k))
                        if isinstance(out, str):
                            out = reason(z)
                        newP = "" if str(out)[0] == "R" else "".join(sorted({z[i] for i in label_places(k)}))
                        ck, item = (no, a, fv, kind, nf), (labs and not kind, out, newP)
                        collect.setdefault(ck, set()).add(item + (path,))
                        memo[key] = (ck, item)
    return pairs_done


def check_results(rows, where, C, cases):
    # last column
    got = {}
    for (no, a, fv, kind, nf), S in C.items():
        for _, o, _, _ in S:
            got.setdefault(no, {}).setdefault(a, set()).add("E" if isinstance(o, str) else str(o))
    for no, r in enumerate(rows, 1):
        need(got[no] == r["result"], "last column", "row", no, r["result"], got[no])
    # cases.txt
    seen, cells, cur = {}, [], None
    for l in cases.splitlines():
        if not l or l.startswith("# "):
            continue
        if l.startswith("#cells"):
            cur = "cells"
            continue
        if l.startswith("#"):
            m = re.match(r"#(\d+)  (\S+ \S+ \S+)  labels (.*?)  split (\w\w)\|(\w\w)  rule (\d+)$", l)
            need(m and cur != "cells" and int(m[1]) == (cur or 0) + 1 <= len(rows), "cases.txt", "row", l)
            cur = int(m[1])
            r = rows[cur - 1]
            need(m[2].replace(" ", "") == r["front"] and m[4] == r["pair"] and int(m[6]) == r["rule"], "cases.txt", "head", l)
            need(sorted(m[4] + m[5]) == list(COL), "cases.txt", "split", l)
            need({x.split(":")[0]: int(x.split(":")[1]) for x in m[3].split()} == r["labels"], "cases.txt", "labels", l)
            continue
        if cur == "cells":
            m = re.match(r"\s+(\S+ \S+ \S+) : (.*)$", l)
            need(m, "cases.txt", "cells", l)
            cells.append((m[1].replace(" ", ""), results_of(m[2], l)))
            continue
        m = re.match(r"\s+(\w+)\s*: (\S[^:]*) : block ?(?:\{(.*?)\})?(.*?) -> (\S+ \S+ \S+) : (.*)$", l)
        need(m and cur, "cases.txt", l)
        fv = tuple(m[3].split()) if m[3] else ()
        kinds = {"": ("", {False}), "+ labels": ("", {True}), "labels only": ("", {True}), "(+ labels)": ("", {False, True}),
                 "+ T": ("T", {False}), "+ all the tail": ("all the tail", {False})}
        need(m[4].strip() in kinds, "cases.txt", "block", l)
        kind, lb = kinds[m[4].strip()]
        key = (cur, m[1], fv, kind, m[5].replace(" ", ""))
        need(key not in seen, "cases.txt", "twice", l)
        prt = m[2].split(", ")
        need(len(set(prt)) == len(prt), "cases.txt", "partners", l)
        seen[key] = (lb, results_of(m[6], l), set(prt))
    need(set(seen) == set(C), "cases.txt", "other swaps", sorted(set(seen) ^ set(C), key=str)[:3])
    for key, (lb, res, prt) in seen.items():
        need({x[0] for x in C[key]} == lb, "cases.txt", "labels in the block", key)
        got = {}
        for _, o, newP, _ in C[key]:
            got.setdefault(o if isinstance(o, str) else "#%d" % o, set()).add(newP)
        compare_results(rows, key[4], res, got, key)
        need({x[3] for x in C[key]} == prt, "cases.txt", "partners", key, {x[3] for x in C[key]}, prt)
    # the cells of Theorem L, with one word for each label set
    need([f for f, _ in cells] == [y2 + "d" + y0 + "dc" + t + "a" + x1 + x2 for t in "bd" for x1, x2 in itertools.permutations("bcd", 2)
                                   for y2, y0 in CELL_R], "cases.txt", "cells", "the fronts")
    for f, res in cells:
        got = {}
        for P in ALLP:
            w = make(12, f, (P * 3)[:3])
            got.setdefault(reason(w) or "#%d" % where[family(f, P)][0], set()).add(P)
        compare_results(rows, f, res, got, "cells " + f)
    return len(seen)


def reason(z) -> str:
    """Why a word extends: A, B or R with [right set|left set]; empty if none of the three lemmas applies."""
    for name, lemma, hub in (("A", lemma_A, z[6]), ("B", lemma_B, z[7]), ("R", lemma_R, "a")):
        if lemma(z):
            rr, ll = sets(z, hub)
            need(name == "B" or hub == "a", "rows", "the hub of Lemma A is not a")
            return "%s[%s|%s]" % (name, "".join(sorted(rr)), "".join(sorted(ll)))
    return ""


def results_of(txt: str, l: str) -> dict:
    """'A[d|b] for d; #5 [mirror, b<->d] for c' -> {result: (renaming, label sets or None)}"""
    res = {}
    for x in txt.split("; "):
        m = re.fullmatch(r"(?:([ABR]\[\w+\|\w+\])|(#\d+) \[([^\]]+)\])(?: for ([bcd, ]+))?", x)
        need(m, "cases.txt", "result", l)
        name = m[1] or m[2]
        need(name not in res, "cases.txt", "a result twice", l)
        res[name] = (m[3], set(m[4].split(", ")) if m[4] else None)
    need(len(res) == 1 or all(P is not None for _, P in res.values()), "cases.txt", "result", l)
    return res


def renaming(txt: str):
    """'mirror, b->d->c->b' -> (True, the map of the colours)"""
    parts = [x for x in txt.split(", ")]
    if parts == ["as is"]:
        parts = []
    turned = parts[:1] == ["mirror"]
    m = {c: c for c in COL}
    for x in parts[turned:]:
        c = x.split("<->")
        c = c + c[:1] if len(c) == 2 else x.split("->")
        need(len(c) > 2 and c[0] == c[-1] and len(set(c)) == len(c) - 1 and set(c) <= set("bcd"), "cases.txt", "renaming", txt)
        for u, v in zip(c, c[1:]):
            need(m[u] == u, "cases.txt", "renaming", txt)
            m[u] = v
    return turned, m


def compare_results(rows, front: str, res: dict, got: dict, what) -> None:
    need(set(got) == set(res), "cases.txt", "result", what, got, res)
    for name, (txt, P) in res.items():
        need(P is None or P == got[name], "cases.txt", "new label sets", what, got, res)
        if txt is None:
            continue
        turned, m = renaming(txt)
        r = rows[int(name[1:]) - 1]
        f = "".join(m[c] for c in front)
        need((f[::-1] if turned else f) == r["front"], "cases.txt", "renaming", what, name, txt)
        need(all("".join(sorted(m[c] for c in Q)) in r["labels"] for Q in got[name]), "cases.txt", "renaming of the labels", what, name, txt)


def check_examples(text: str, rows, C) -> int:
    """Each example names in its text the new fronts of all swaps of its row and no other word."""
    n = 0
    for part in re.split(r"\n(?=\*\*Row \d+\*\*)", "\n" + between(text, "EXAMPLES"))[1:]:
        no = int(re.match(r"\*\*Row (\d+)", part)[1])
        said = [re.sub(r"\s", "", x) for x in re.findall(r"`(\w{3}\s+\w{3}\s+\w{3})`", part)]
        need(said and part.startswith("**Row %d**, `%s %s %s`" % (no, said[0][:3], said[0][3:6], said[0][6:])), "examples", "row", no)
        need(said[0] == rows[no - 1]["front"], "examples", "row", no, "the front")
        need(set(said[1:]) == {key[4] for key in C if key[0] == no}, "examples", "row", no, sorted(set(said[1:]) ^ {key[4] for key in C if key[0] == no}))
        n += 1
    return n


# --------------------------------------------------------------------------
# the check without k
# --------------------------------------------------------------------------
def regions(n, pairs):
    """arcs -> which side of each of the known pairs"""
    return [tuple(a <= x < b for a, b in pairs) for x in range(n)]


def block_choices(n, pairs, x):
    """all arc sets that can be the block of arc x when only these pairs are known"""
    reg = regions(n, pairs)
    par = list(range(n))

    def find(z):
        while par[z] != z:
            z = par[z]
        return z
    for a, b in pairs:
        par[find(a)] = find((b - 1) % n)
        par[find((a - 1) % n)] = find(b % n)
    mates = [z for z in range(n) if z % 2 == x % 2 and reg[z] == reg[x]]
    groups = {}
    for z in mates:
        groups.setdefault(find(z), []).append(z)
    base = groups.pop(find(x))
    rest = list(groups.values())
    for S in itertools.product((0, 1), repeat=len(rest)):
        yield frozenset(base + [z for s, g in zip(S, rest) if s for z in g])


def shapes(rule, front, pair, m):
    """(answer, front vertices, labels in the block?, T / all the tail / none) for a tail with m labels of the type without a"""
    k = 2 * (max(m, 1) + 3)
    other = [c for c in "bcd" if c not in pair][0]
    w = make(k, front, (other,) * m if m else (pair[1],))
    A, n, edge, arc = locate(w, pair, k)
    out = set()

    def go(rule, pairs):
        e, ex, default = rule
        need(e in edge, "without k", "edge", e)
        ie = edge[e]
        need(all(ie not in p for p in pairs), "without k", "an edge asked twice")
        for f in range(n):
            if (f - ie) % 2 == 0 or any(f in p for p in pairs):
                continue
            a, b = min(ie, f), max(ie, f)
            if any((a < p < b) != (a < q < b) for p, q in pairs):
                continue
            ans = default
            for g, z in ex.items():
                if g in edge and edge[g] == f:
                    ans = z
            pp = pairs + ((a, b),)
            if not isinstance(ans, str):
                go(ans, pp)
                continue
            for B in block_choices(n, pp, arc[ans]):
                need(2 * len(B) < n, "without k", "the whole type")
                pl = {i for z in B for i in A[z]}
                fv = tuple(v for v, i in zip(FV, front_places(k)) if i in pl)
                odd = [i for i in odd_places(k) if i in pl]
                lab = any(i in pl for i in label_places(k))
                if m == 0:
                    kind = "all" if odd else ""
                elif odd:
                    need(odd == [6], "without k", "a tail arc other than T is swapped")
                    kind = "T"
                else:
                    kind = ""
                out.add((ans, fv, lab and not odd, kind))
    go(rule, ())
    return frozenset(out)


def check_without_k(rules, rows, where):
    tests = 0
    for no, r in enumerate(rows, 1):
        pair = r["pair"]
        be = pair[1]
        oth = [c for c in "bcd" if c != be]
        rule = rules[r["rule"]]
        have0 = any(set(P) <= {be} for P in r["labels"])
        have1 = any(set(P) & set(oth) for P in r["labels"])
        sh = {}
        if have0:
            sh[0] = shapes(rule, r["front"], pair, 0)
        if have1:
            s = {m: shapes(rule, r["front"], pair, m) for m in range(1, 7)}
            need(s[3] == s[4] == s[5] == s[6], "without k", "the blocks change with the length", no)
            sh[1] = frozenset().union(*s.values())
        ex = {be: "a", "a": be, oth[0]: oth[1], oth[1]: oth[0]}
        for P, lev in r["labels"].items():
            for ans, fv, lab, kind in sh[1 if set(P) & set(oth) else 0]:
                f = tuple(ex[c] if v in fv else c for v, c in zip(FV, r["front"]))
                # every conceivable new label set
                if kind == "all":
                    newP = [frozenset("a")]
                    a = be
                else:
                    a = "a"
                    if not lab:
                        newP = [frozenset(P)]
                    else:
                        opt = [[{c}] if c == be else [{c}, {ex[c]}, {c, ex[c]}] for c in P]
                        newP = {frozenset().union(*z) for z in itertools.product(*opt)}
                        # at least one label is exchanged
                        only = frozenset(P)
                        if len(set(P) & set(oth)) == 1:
                            newP.discard(only)
                        newP = list(newP)
                y2, y1, y0, p, q, t, x0, x1, x2 = f
                if kind == "T":
                    need("a" not in (p, q, t), "without k", "Lemma R: hub", no)
                    left = end_set("a", t, (x0, x1, x2), be)
                    right = end_set("a", p, (y0, y1, y2), "a")
                    need(set(P) & set(oth) <= left and right - {be}, "without k", "Lemma R", no, P, fv)
                    tests += 1
                    continue
                left = end_set(a, t, (x0, x1, x2), a) if a not in (p, q, t) else set()
                right = end_set(a, p, (y0, y1, y2), a) if a not in (p, q, t) else set()
                for Q in newP:
                    tests += 1
                    if left and right and (len(left | right) >= 2 or (left == right and left <= Q)):
                        continue
                    if len(Q) == 1:
                        s = next(iter(Q))
                        if s not in (p, q, t):
                            L, R = end_set(s, t, (x0, x1, x2), a), end_set(s, p, (y0, y1, y2), a)
                            if any(u != v for u in L for v in R):
                                continue
                    m = {a: "a", **dict(zip([c for c in COL if c != a], "bcd"))}
                    g = family("".join(m[c] for c in f), "".join(sorted(m[c] for c in Q)))
                    need(g in where and where[g][1] < lev, "without k", "row", no, P, "->", "".join(f), "".join(sorted(Q)))
    return tests


# --------------------------------------------------------------------------

def check(text: str, cases: str, kmax: int = KMAX) -> None:
    t0 = time.time()
    say = lambda x: print(f"{x}; {time.time() - t0:.0f} s", flush=True)
    rules, rows, where = table(text)
    for k in range(8, 31, 2):
        check_contraction(k)
    say("Lemma 2: the contraction for k = 8, 10, ..., 30")
    facts = check_block_facts(14)
    n = 0
    for w in itertools.product(COL, repeat=12):
        if w[0] == "a" and w[1] == "b" and is_proper(w):
            n += 1
            need(extends(w) == extends_graph(w), "extends", "".join(w))
    extends.cache_clear()
    say(f"(P1), (P2), (P4) for {facts} patterns; extends, k = 8: along the path and on the graph the same for {n} words")
    for x in check_lemmas():
        say(x)
    used, cnt = check_reducer(text, where)
    for k, allowed, left in cnt:
        say(f"Theorem L, k = {k}: {allowed} words allowed (names of two colours fixed), {left} do not extend, all of them in rows")
    say(f"the 72 cells name {used} rows")
    no_change, parity = names_in_rules(rules, rows)
    need({no: s for no, s in no_change.items() if s != {"y1|y0"}} == {92: {"y0|p"}, 112: {"y1|y0", "t|x0"}}, "rule", "no change edges", no_change)
    fronts = {r["front"] for r in rows}
    classes = {family(f, "")[0] for f in fronts}
    say(f"named partners that are no change edge in {len(no_change)} rows, cut off by parity in {len(parity)} rows; "
        f"{len(fronts)} fronts, {len(classes)} up to renaming and reflection")
    tests = check_without_k(rules, rows, where)
    say(f"without k: {tests} tests")
    total, C12, swaps = 0, None, 0
    for k in range(8, kmax + 1, 2):
        C = {} if k in (12, 14) else None
        pairs = check_rows(rules, rows, where, k, C)
        total += pairs
        say(f"rows, k = {k}: {pairs} pairs of a word and a pattern")
        if k == 14:
            need(C == C12, "rows", "k = 14 has other swaps, partners or label sets than k = 12")
        if k == 12:
            C12 = C
            swaps = check_results(rows, where, C, cases)
            say(f"last column and cases.txt: {swaps} swaps; {check_examples(text, rows, C)} examples")
        extends.cache_clear()
        family_of_word.cache_clear()
    if kmax == KMAX:
        flat = " ".join(text.split())
        for x in (f"{len(rows)} rows", f"{len(rules)} rules", f"{len(where)} families", f"{swaps} swaps", f"{facts} patterns", f"{tests} tests",
                  f"{total} pairs of a word and a pattern", f"{sum(r['result'] == {a: {'E'} for a in r['result']} for r in rows)} of the rows lead only to E",
                  f"level is {max(lev for _, lev in where.values())}", f"happens in {len(no_change)} rows",
                  f"happens in {len(parity)} rows: {', '.join(map(str, sorted(parity)))}.",
                  f"{len(fronts)} different fronts, which are {len(classes)} up to renaming and reflection"):
            need(x in flat, "draft", "the draft does not say:", x)
    for name in re.findall(r"`((?:src|results|notes)/[\w/.-]+)`", text):
        need((ROOT / name).exists(), "draft", f"{name} does not exist")
    say(f"{total} pairs of a word and a pattern in all")


def table(text: str):
    """The rules, the rows, and for each family its row and level."""
    rules, rows = read(text)
    where = {}
    for no, r in enumerate(rows, 1):
        need(r["rule"] in rules, "table", "the rule of row", no)
        for P, lev in r["labels"].items():
            g = family(r["front"], P)
            need(g not in where, "table", "a family twice:", no, P, where.get(g))
            where[g] = (no, lev)
    return rules, rows, where


def main(args: list[str]) -> int:
    if len(args) > 1 or args and not (args[0].isdigit() and int(args[0]) >= 12):
        print(__doc__)
        return 2
    t = time.time()
    try:
        check(DRAFT.read_text(encoding="utf-8"), CASES.read_text(encoding="utf-8"), int(args[0]) if args else KMAX)
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
