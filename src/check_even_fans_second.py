"""Check the draft L020: a second proof that for even k >= 8 no vertex with a path of k fives around it appears in a minimal
counterexample.

Usage:
  python -m src.check_even_fans_second          (some seconds; exit code 0 only if all is right)
  python -m src.check_even_fans_second write    check, then print the tables LEFT and RESULTS and write the list of cases anew

There is no bound on k here. A word is read vertex by vertex: p q t x0 x1 x2, then the tail a l1 a l2 ... a, then y2 y1 y0. What the
outcome depends on is a state from a finite set: the region that the vertex is in, the parity of the number of change edges in every
region, whether T1 and T2 have been passed, the labels seen, the new labels and the shape of the new tail, and the colours that the
last five can have for every colour of the hub. All states that can be reached are listed, and so all lengths of the tail.

Read from the draft is what stands between the marks BEGIN and END, the table of Theorem 1, the two examples of section 7 and the
sentences with numbers that SENTENCES lists; from results/even_fans/second-proof-cases.txt every line is read. The proofs of the lemmas are not read: a false
change there is accepted. Nothing is imported from the other programs of the repository; src/test_even_fans_second.py goes through
explicit words with other code.
"""
from __future__ import annotations

import itertools
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "notes" / "draft-L020-even-fans-second-proof.md"
CASES = ROOT / "results" / "even_fans" / "second-proof-cases.txt"
COL = "abcd"
LABEL_SETS = [frozenset(z) for r in (1, 2, 3) for z in itertools.combinations("bcd", r)]
LEFT_EDGES = ["p|q", "q|t", "t|x0", "x0|x1", "x1|x2", "x2|x3"]
RIGHT_EDGES = ["xe|y2", "y2|y1", "y1|y0", "y0|p"]
TAIL = ["T1", "tail", "T2"]
NAMES = LEFT_EDGES + RIGHT_EDGES + TAIL


class Rejected(Exception):
    pass


def need(ok, reason: str, *what) -> None:
    if not ok:
        raise Rejected(reason + ": " + " ".join(map(str, what)))


# --------------------------------------------------------------------------
# Lemma 2: the contraction, on the lists of neighbours
# --------------------------------------------------------------------------

def contraction(k: int) -> tuple[list, list]:
    """The edges that are contracted, for M and for N."""
    inner = [*range(3, k - 2, 2), k]
    return [e for i in inner for e in (("h", f"v{i}"), (f"v{i}", f"x{i}"))], [("v1", "v2"), ("v2", "x2")]


def check_contraction(k: int) -> None:
    v = ["t"] + [f"v{i}" for i in range(1, k + 1)] + ["p"]
    around = {"h": ["p", "q", "t"] + v[1:-1]}
    for i in range(1, k + 1):
        around[v[i]] = ["h", v[i - 1], f"x{i - 1}", f"x{i}", v[i + 1]]
    ring = ["p", "q", "t"] + [f"x{i}" for i in range(k + 1)]
    edges = {frozenset((a, b)) for a in around for b in around[a]} | {frozenset((a, b)) for a, b in zip(ring, ring[1:] + ring[:1])}
    keep_m, keep_n = contraction(k)
    M, N = ({z for e in some for z in e} for some in (keep_m, keep_n))
    need(not M & N, "Lemma 2", "M and N meet")
    for some, kept in ((M, keep_m), (N, keep_n)):
        need(all(frozenset(e) in edges for e in kept) and len(kept) == len(some) - 1, "Lemma 2", "no tree of edges")
        reached = {kept[0][0]}
        for _ in kept:
            reached |= {z for e in kept if set(e) & reached for z in e}
        need(reached == some, "Lemma 2", "not connected")
    on_ring = sorted(int(z[1:]) for z in M if z[0] == "x")
    need(all(b - a >= 2 for a, b in zip(on_ring, on_ring[1:])) and not M & {"p", "q", "t"}, "Lemma 2", "neighbours in M")
    need(N & set(ring) == {"x2"}, "Lemma 2", "the ring vertices of N")
    # what is left: at the fives of M nothing but the contracted edges, at v1 and v2 all that does not go to a five
    gone = set(v[1:-1]) - M - N
    contracted = {frozenset(e) for e in keep_m + keep_n}
    left = set()
    for e in edges - contracted:
        if e & gone or e & {z for z in M if z[0] == "v"} or e & {"v1", "v2"} and "h" in e:
            continue
        left.add(frozenset("m" if z in M else "n" if z in N else z for z in e))
    need(all(len(e) == 2 for e in left), "Lemma 2", "a loop")
    for e in ("mp", "mq", "mt", "nt"):
        need(frozenset(e) in left, "Lemma 2", "missing edge", e)
    need(frozenset(("n", "x0")) in left and set(on_ring) == {*range(3, k - 2, 2), k}, "Lemma 2", "what the word has")


# --------------------------------------------------------------------------
# colours, end sets, and the reasons why a word is done with
# --------------------------------------------------------------------------

def of_type_a(c, split):
    return c in ("a", split)


def exchange(c, split, typ):
    pair = ["a", split] if typ == "A" else [z for z in "bcd" if z != split]
    return pair[1 - pair.index(c)] if c in pair else c


def step(S, hub, u, v):
    return frozenset(c for c in COL if c not in (hub, u, v) and S - {c})


def end_set(hub, t, xs):
    """The colours of v3 with this hub; xs = x0 x1 x2 x3."""
    S = frozenset(t)
    for u, v in zip(xs, xs[1:]):
        S = step(S, hub, u, v)
    return S


def text(S):
    return "".join(sorted(S)) or "-"


def lemma_a(L, R, o, P):
    """L = p q t x0 x1 x2, R = y2 y1 y0, o the colour of the odd vertices of the tail, P the label set."""
    if o in L[:3]:
        return None
    left, right = end_set(o, L[2], L[3:] + (o,)), end_set(o, L[0], R[::-1] + (o,))
    return f"A[{text(left)}|{text(right)}]" if left and right and (len(left | right) > 1 or left <= P) else None


def lemma_b(L, R, o, P):
    if len(P) != 1 or P <= set(L[:3]):
        return None
    s, = P
    left, right = end_set(s, L[2], L[3:] + (o,)), end_set(s, L[0], R[::-1] + (o,))
    return f"B[{text(left)}|{text(right)}]" if any(u != v for u in left for v in right) else None


def lemma_r(L, R, shape) -> tuple:
    """shape = ("S", o1, o2, l, labels before, labels after): the odd vertices of the tail are o1 .. o1 o2 .. o2, l stands between.
    All ways to apply Lemma R; it may apply from both ends."""
    if shape[0] != "S":
        return ()
    ways = []
    _, o1, o2, l, before, after = shape
    if before <= {o2} and o2 not in L[:3]:
        near, far = end_set(o2, L[2], L[3:] + (o1,)), end_set(o2, L[0], R[::-1] + (o2,))
        if l in near and far - {o1}:
            ways.append(f"R[{text(near)}|{text(far)}] left end, hub = {o2}, beta = {o1}, l = {l}")
    if after <= {o1} and o1 not in L[:3]:
        near, far = end_set(o1, L[0], R[::-1] + (o2,)), end_set(o1, L[2], L[3:] + (o1,))
        if l in near and far - {o2}:
            ways.append(f"R[{text(far)}|{text(near)}] right end, hub = {o1}, beta = {o2}, l = {l}")
    return tuple(ways)


def end_type(t, xs, o):
    name = {o: "a", t: "b"}
    for c in (*xs, *COL):
        if c not in name:
            name[c] = "c" if "c" not in name.values() else "d"
    return "".join(name[c] for c in (t, *xs)), name


CONDITIONS = {
    "s=b or s a label": lambda s, P: s == "b" or s in P,
    "s=c or s a label": lambda s, P: s == "c" or s in P,
    "s a label, s!=b": lambda s, P: s in P and s != "b",
    "s=c": lambda s, P: s == "c",
    "s=d, d a label": lambda s, P: s == "d" and "d" in P}


def holds(condition, s, P):
    need(condition in CONDITIONS, "Theorem 1", "unknown condition", condition)
    return CONDITIONS[condition](s, P)


def theorem1(L, R, o, P, parts):
    if o in L[:3]:
        return None
    for side, t, xs, p, ys in (("left", L[2], L[3:], L[0], R[::-1]), ("right", L[0], R[::-1], L[2], L[3:])):
        typ, name = end_type(t, xs, o)
        for part in parts:
            for s in sorted(end_set(o, p, ys + (o,))):
                if part["type"] == typ and holds(part["condition"], name[s], {name[c] for c in P}):
                    return f"Th1.{part['n']} {side} end, s = {s}"
    return None


def images(L, R, o, P):
    """All names of a family: front, label set, renaming, reflected or not."""
    rest = [c for c in COL if c != o]
    for reflected in (0, 1):
        l, r = (L, R) if not reflected else (L[2::-1] + R[::-1], L[:2:-1])
        for some in itertools.permutations("bcd"):
            d = dict(zip(rest, some))
            d[o] = "a"
            new = "".join(d[c] for c in r + l)
            yield f"{new[:3]} {new[3:6]} {new[6:]}", text(d[c] for c in P), d, reflected


def row_reason(no, L, R, o, P, printed):
    """The shortest description of the way to a printed family of row no."""
    best = None
    for front, Q, d, reflected in images(L, R, o, P):
        if (no, front, Q) in printed:
            way = " ".join(f"{u}>{v}" for u, v in sorted(d.items()) if u != v) or "same colours"
            s = f"#{no} {front} {way}" + (" reflected" if reflected else "")
            if best is None or (reflected, len(s)) < best[0]:
                best = (reflected, len(s)), s
    return best[1]


# --------------------------------------------------------------------------
# reading the draft
# --------------------------------------------------------------------------

def block(draft: str, name: str) -> list[str]:
    m = re.search(rf"<!-- BEGIN {name} -->\n(.*?)\n<!-- END {name} -->", draft, re.S)
    need(m, "draft", "no block", name)
    return [ln for ln in m[1].split("\n") if ln != "```"]


def read_parts(draft: str) -> list[dict]:
    parts = []
    for ln in block(draft, "ONEEND"):
        m = re.fullmatch(r"PART (\d) \| (\w{4}) \| ([^|]+) \| split a(\w) \| ask (\S+) \| (\S+) -> A ; else N(?: \| uses (\d))?", ln)
        need(m, "draft", "Theorem 1", ln)
        parts.append(dict(n=int(m[1]), type=m[2], condition=m[3], split=m[4], ask=m[5], A=m[6], uses=[int(m[7])] if m[7] else []))
    need([p["n"] for p in parts] == [1, 2, 3, 4, 5] and all(u < p["n"] for p in parts for u in p["uses"]), "draft", "order of the parts")
    return parts


def read_rows(draft: str) -> list[dict]:
    rows = []
    for ln in block(draft, "ROWS"):
        if ln.startswith("ROW"):
            head = ln.split(" | ")
            rows.append(dict(n=int(head[0][4:]), pattern=head[1], scope=head[2], split=head[3][1], pieces=[]))
        elif ln.startswith("  FOR "):
            fam, ask = ln[6:].split(" ; ask ")
            fam = [(x.split(":")[0], x.split(":")[1].split(",")) for x in fam.split(" | ")]
            rows[-1]["pieces"].append(dict(fam=fam, ask=ask, lines=[]))
        else:
            left, right = ln.strip().split(" : ", 1)
            if right in ("A", "N"):
                line = left.split(), None, [(None, right, None)]
            else:
                m = re.fullmatch(r"ask (\S+) : (.*)", right)
                need(m, "draft", "line", ln)
                line = left.split(), m[1], [(g.split(" -> ")[0].split(), *g.split(" -> ")[1].split()) for g in m[2].split(" ; ")]
            rows[-1]["pieces"][-1]["lines"].append(line)
    need(len({r["n"] for r in rows}) == len(rows), "draft", "a row twice")
    return rows


def check_heading(row) -> None:
    """The front pattern and the words on the label sets in the first line of a row."""
    kind = {"*": COL, ".": "bcd", " ": " ", **{c: c for c in COL}}
    for piece in row["pieces"]:
        for front, sets in piece["fam"]:
            need(all(c in kind[z] for c, z in zip(front, row["pattern"], strict=True)), "heading", row["n"], front)
            for P in sets:
                has = row["scope"].split()
                ok = has == ["all"] or (has[0] == "no") != any(c in P for c in has[1:] if c != "or")
                need(ok, "heading", row["n"], front, P)


# --------------------------------------------------------------------------
# the finite system of states
# --------------------------------------------------------------------------

def run(L, R, left_names, right_names, P, split, marks, typ, where, hubs):
    """All results of one swap, for tails with any number of labels, the set of labels being P.
    marks: {"e": name, "f": name}, and "e2", "g" for a second question. left_names are the edges after each vertex of L (the last one
    joins x3), right_names those from the tail to R[0], ..., and the last one closes the ring. where: "side0", "side1" or a region;
    p lies on side0.
    Yields new L, new R, the shape of the new tail, the colours of the five before the last vertex per hub, and the last vertex."""
    roles, two = list(marks), "e2" in marks
    for miss in ([(0, 1), (1, 0), (1, 1)] if two else [None]):      # the region that does not exist; p lies in region (0, 0)
        if two:
            a, b = miss
            regions = {"between": (1 - a, 1 - b), "beyond-e2": (1 - a, b)}
            need(where in regions, "row", "unknown region", where)
            chosen = regions[where]
        else:
            chosen = int(where[-1]), 0

        def new_colour(c, region):
            return exchange(c, split, typ) if region == chosen else c

        def cross(state, name, change):
            """All ways to pass an edge with this name; state = (region, parities of the regions, marks passed)."""
            region, parity, done = state
            if not change:
                return [state]
            out = [(region, parity ^ (1 << (2 * region[0] + region[1])), done)]
            for r in roles:
                if r not in done and marks[r] == name:
                    new = (1 - region[0], region[1]) if r in ("e", "f") else (region[0], 1 - region[1])
                    out.append((new, parity, done | {r}))
            return [z for z in out if z[0] != miss]

        # the front as far as x3
        now = {(((0, 0), 0, frozenset()), (new_colour(L[0], (0, 0)),))}
        for i, c in enumerate(L):
            d = L[i + 1] if i + 1 < len(L) else "a"
            change = of_type_a(c, split) != of_type_a(d, split)
            now = {(z, new + (new_colour(d, z[0]),)) for state, new in now for z in cross(state, left_names[i], change)}

        # the tail: phase 0 no change edge yet, 1 one at least, 2 the last one is passed
        def start(new):
            t, xs = (new[2], new[3:]) if len(left_names) == 6 else (new[1], new[2:])
            return tuple(end_set(h, t, xs) if h in hubs(new) else None for h in COL)

        first = {(state, new[:-1], 0, frozenset(), ("N", new[-1], frozenset()), start(new), new[-1]) for state, new in now}
        seen, todo, ends = set(first), list(first), set()

        def move(s, c, d, is_label):
            state, new, phase, labels, shape, reach, last = s
            change = of_type_a(c, split) != of_type_a(d, split)
            options = [(None, phase)] if not change else [("T1", 1)] if phase == 0 else [("tail", 1), ("T2", 2)] if phase == 1 else []
            for name, after in options:
                for z in cross(state, name, change):
                    dn = new_colour(d, z[0])
                    there = tuple(None if S is None else step(S, COL[i], last, dn) for i, S in enumerate(reach))
                    yield z, new, after, labels | {d} if is_label else labels, shape, there, dn

        def longer(shape, label, odd):
            if shape[0] == "N":
                return ("N", odd, shape[2] | {label}) if odd == shape[1] else ("S", shape[1], odd, label, shape[2], frozenset())
            if shape[0] == "S" and odd == shape[2]:
                return shape[:5] + (shape[5] | {label},)
            return ("X",)

        while todo:
            s = todo.pop()
            for label in P:
                for s1 in move(s, "a", label, True):
                    for s2 in move(s1, label, "a", False):
                        s2 = s2[:4] + (longer(s2[4], s1[6], s2[6]),) + s2[5:]
                        if s2 not in seen:
                            seen.add(s2)
                            todo.append(s2)
                            if s2[3] == P and s2[2] != 1:
                                ends.add(s2)
        # the rest of the front, back to the first vertex
        for state, new, _, _, shape, reach, last in ends:
            now, c = {(state, ())}, "a"
            for i, d in enumerate((*R, L[0])):
                change = of_type_a(c, split) != of_type_a(d, split)
                now = {(z, right + ((new_colour(d, z[0]),) if i < len(R) else ()))
                       for old, right in now for z in cross(old, right_names[i], change)}
                c = d
            for (region, parity, done), right in now:
                if region == (0, 0) and parity == 0 and len(done) == len(roles):
                    yield new, right, shape, reach, last


def is_change(e, left_names, left, right_names, right, P, split) -> bool:
    """Is the edge with this name a change edge in every word of the family? (Without this test a rule could pass with nothing to run.)"""
    for names, at in ((left_names, left), (right_names, right)):
        if e in names:
            i = names.index(e)
            return of_type_a(at[i], split) != of_type_a(at[i + 1], split)
    return e in ("T1", "T2") and any(not of_type_a(c, split) for c in P)


# --------------------------------------------------------------------------
# Theorem 1, on the short ring h t x0 ... xm s
# --------------------------------------------------------------------------

def check_parts(parts) -> tuple[int, dict]:
    left_names, right_names = ["h|t", *LEFT_EDGES[2:]], ["xm|s", "s|h"]
    ends, partners = 0, defaultdict(set)
    for part in parts:
        for P in LABEL_SETS:
            for s in "bcd":
                if not holds(part["condition"], s, P):
                    continue
                L, what = ("a", *part["type"]), (part["n"], "labels", text(P), "s", s)
                need(is_change(part["ask"], left_names, L + ("a",), right_names, ("a", s, "a"), P, part["split"]), "Theorem 1", *what,
                     "the edge asked about is no change edge")
                for f in left_names + TAIL + right_names:
                    if f == part["ask"]:
                        continue
                    for side in ("side0", "side1"):
                        for new, right, shape, reach, _ in run(L, (s,), left_names, right_names, P, part["split"], {"e": part["ask"], "f": f},
                                                               "A" if f == part["A"] else "N", side, lambda w: w[:1]):
                            ends += 1
                            partners[part["n"]].add("tail" if f in TAIL else f)
                            hub = new[0]
                            if reach[COL.index(hub)] - {right[0]}:
                                continue                                 # the short word extends
                            ok = False
                            if shape[0] == "N" and shape[1] == hub != new[1]:
                                typ, name = end_type(new[1], new[2:], hub)
                                ok = any(q["n"] in part["uses"] and q["type"] == typ
                                         and holds(q["condition"], name[right[0]], {name[c] for c in shape[2]}) for q in parts)
                            need(ok, "Theorem 1", *what, "partner", f, "gives", new, right, shape)
    return ends, partners


def check_table_of_parts(draft: str, parts) -> None:
    """The table PARTS of section 5 says the same as the lines ONEEND."""
    plain = lambda s: s.replace("₀", "0").replace("₁", "1").replace("₂", "2").replace("\\|", "|").strip()
    say = {"s = b, or s is a label": "s=b or s a label", "s = c, or s is a label": "s=c or s a label", "s is a label and s ≠ b": "s a label, s!=b",
           "s = c": "s=c", "s = d and d is a label": "s=d, d a label"}
    rows = [[plain(x) for x in re.split(r"(?<!\\)\|", ln)[1:-1]] for ln in block(draft, "PARTS")[2:]]
    want = [[str(p["n"]), " ".join(p["type"]), p["condition"], "a" + p["split"], p["ask"], f"{p['A']}: A; else N"] for p in parts]
    need([[r[0], r[1], say.get(r[2]), *r[3:]] for r in rows] == want, "draft", "the table of Theorem 1 differs")


# --------------------------------------------------------------------------
# the rows
# --------------------------------------------------------------------------

def extends(new, right, reach, last) -> bool:
    for i, hub in enumerate(COL):
        S = reach[i]
        if S is not None:
            z = (last, *right)
            for u, v in zip(z, z[1:]):
                S = step(S, hub, u, v)
            if S - {new[0]}:
                return True
    return False


def split_front(front: str) -> tuple[tuple, tuple]:
    return tuple(front[4:7] + front[8:]), tuple(front[:3])


def free_hubs(new):
    return [h for h in COL if h not in new[:3]]


def swaps_of(piece, front, Ps, split, count):
    """Yields (line, part of the line, partner, second partner, label set, [(what is swapped, results), ...]) for one front of a piece. For
    a rule with one question there are two entries at the end, one for each side of the chord."""
    L, R = split_front(front)
    ask = piece["ask"]
    named = {}
    for no, (names, _, _) in enumerate(piece["lines"]):
        for f in names:
            need(f in NAMES and f not in named, "row", "partner named twice, or unknown", f)
            named[f] = no
    for P in Ps:
        P = frozenset(P)
        what = front, text(P)
        need(is_change(ask, LEFT_EDGES, L + ("a",), RIGHT_EDGES, ("a", *R, L[0]), P, split), "row", *what, ask, "is no change edge")
        possible = lambda marks, where: any(True for _ in run(L, R, LEFT_EDGES, RIGHT_EDGES, P, split, marks, "A", where, free_hubs))
        for f in NAMES:
            marks = {"e": ask, "f": f}
            if f == ask:
                continue
            if f not in named:
                need(not possible(marks, "side0"), "row", *what, "partner", f, "is not named")
                continue
            _, e2, answers = piece["lines"][named[f]]
            todo = [(0, None, answers[0][1], None)]
            if e2 is not None:
                if possible(marks, "side0"):
                    need(e2 != f and e2 not in TAIL and is_change(e2, LEFT_EDGES, L + ("a",), RIGHT_EDGES, ("a", *R, L[0]), P, split),
                         "row", *what, "second edge", e2, "is no other change edge")
                todo = []
                for g in NAMES:
                    hit = [i for i, z in enumerate(answers) if g in z[0]]
                    need(len(hit) < 2, "row", *what, "second partner twice", g)
                    if hit:
                        todo.append((hit[0], g, answers[hit[0]][1], answers[hit[0]][2]))
                    else:
                        need(not possible(marks | {"e2": e2, "g": g}, "between"), "row", *what, "second partner", g, "is not named")
            for i, g, typ, region in todo:
                both = marks | {"e2": e2, "g": g} if g else marks
                results = [(f"{typ} {how}", set(run(L, R, LEFT_EDGES, RIGHT_EDGES, P, split, both, typ, side, free_hubs)))
                           for side, how in ([(region, region)] if g else [("side0", "with p"), ("side1", "without p")])]
                count["ends"] += sum(len(z) for _, z in results)
                yield named[f], i, f, g, P, results


def new_labels(why, Q):
    """The label set Q after the renaming that the reason names."""
    return {dict(z.split(">") for z in re.findall(r"\w>\w", why)).get(c, c) for c in Q}


def check_row(row, parts, settled, printed, out=None, table=None, count=None, uses=None) -> None:
    """One row, given the families settled by the rows before it. With out and table also what has to be printed; uses gets the pairs of
    a family of this row and a family of an earlier one to which it leads."""
    count = Counter() if count is None else count
    for piece in row["pieces"]:
        used = [[set() for _ in ln[2]] for ln in piece["lines"]]
        for front, sets in piece["fam"]:
            L, R = split_front(front)
            need(all(a != b for a, b in zip((*R, *L, "a"), (*R[1:], *L, "a", R[0]))) and "a" not in L[:3], "row", front, "is no front")
            for P in map(frozenset, sets):
                need(not theorem1(L, R, "a", P, parts) and not lemma_a(L, R, "a", P) and not lemma_b(L, R, "a", P), "row", row["n"], front,
                     text(P), "needs no row")
            entries = {}
            for line, i, f, g, P, results in swaps_of(piece, front, sets, row["split"], count):
                sides = []
                for how, some in results:
                    got = set()
                    for new, right, shape, reach, last in some:
                        o, Q = shape[1] if shape[0] != "X" else "*", shape[2] if shape[0] == "N" else None
                        why = lemma_r(new, right, shape) or None if Q is None else lemma_a(new, right, o, Q) or lemma_b(new, right, o, Q)
                        what = row["n"], front, text(P), "partners", f, g, "new front", "".join(right + new)
                        need(extends(new, right, reach, last) == (why is not None), "row", *what, "extends, or not, against", why)
                        if why is None and Q is not None and o not in new[:3]:
                            why = theorem1(new, right, o, Q, parts)
                            if why is None:
                                no = next((settled[x, y] for x, y, _, _ in images(new, right, o, Q) if (x, y) in settled), None)
                                why = no and row_reason(no, new, right, o, Q, printed)
                                if uses is not None and why:
                                    m = re.match(r"#\d+ (\w+ \w+ \w+) ", why)
                                    uses.add((one_name(front, P), m[1], text(new_labels(why, Q))))
                        need(why, "row", *what, shape, "has no reason")
                        used[line][i].add("R" if Q is None else "Th1" if why[0] == "T" else why.split()[0] if why[0] == "#" else why[0])
                        w = "".join(right + new)
                        got.add((f"{w[:3]} {w[3:6]} {w[6:]}", o if Q is not None else "*", "" if Q is None else text(Q), why))
                    if got:
                        sides.append((how, got))
                if sides and out is not None:
                    old = front.replace(" ", "")

                    def cost(some):                                   # the side of the chord where the new front is simplest
                        return (sum(z[1] != "a" for z in some), sum(sum(u != v for u, v in zip(z[0].replace(" ", ""), old)) for z in some),
                                len(some), sorted(str(z if z[2] else (*z[:2], None, z[3])) for z in some))
                    how, best = min(sides, key=lambda z: cost(z[1]))
                    for new, o, Q, why in best:
                        partners, reasons = entries.setdefault((how, new, o), (set(), {}))
                        partners.add(f + ("+" + g if g else ""))
                        reasons.setdefault(why, set()).add(Q)
            if out is not None:
                order = LEFT_EDGES + TAIL + RIGHT_EDGES
                rank = lambda z: [order.index(u) for u in z.split("+")]
                out.append(f"ROW {row['n']} | {front} : {','.join(sets)} | a{row['split']} | ask {piece['ask']}")
                for (how, new, o), (partners, reasons) in sorted(entries.items(), key=lambda z: min(map(rank, z[1][0]))):
                    if o == "*":                                      # one reason that is true for every tail on this line
                        common = set.intersection(*map(set, reasons))
                        need(common, "row", row["n"], front, new, "no reason of Lemma R serves for all tails")
                        reasons = {min(common, key=lambda z: ("right end" in z, z)): {""}}
                    sets = sorted(set().union(*reasons.values()), key=lambda u: (len(u), u))
                    say = [why + (" for " + ",".join(sorted(Q, key=lambda u: (len(u), u))) if len(reasons) > 1 and "" not in Q else "")
                           for why, Q in sorted(reasons.items())]
                    out.append(f"  {' '.join(sorted(partners, key=rank))}, {how} -> {new}{'' if o == 'a' else ' tail ' + o}"
                               f"{'' if o == '*' else ', labels ' + ','.join(sets)} : {' ; '.join(say)}")
        for (names, _, answers), results in zip(piece["lines"], used):
            for (second, *_), some in zip(answers, results):
                count["lines"] += 1
                need(some, "row", row["n"], "a line is never used", names, second)
                if table is not None:
                    order = lambda u: ("AB".find(u) if u in "AB" else 2 if u == "R" else 3 if u == "Th1" else 4, int(u[1:]) if u[0] == "#" else 0)
                    left = (" ".join(names) + (" / " + " ".join(second) if second else "")).replace("|", "\\|")
                    table.append(f"| {row['n']} | {left} | {', '.join(sorted(some, key=order))} |")


def one_name(front, P) -> tuple:
    """The same for all names of a family."""
    return min(z[:2] for z in images(*split_front(front), "a", frozenset(P)))


def settle(row, settled, printed) -> None:
    for piece in row["pieces"]:
        for front, sets in piece["fam"]:
            for P in sets:
                need((front, text(P)) not in settled, "rows", "a family twice:", row["n"], front, P)
                printed.add((row["n"], front, P))
                for new, Q, _, _ in images(*split_front(front), "a", frozenset(P)):
                    settled.setdefault((new, Q), row["n"])


def check_rows(rows, parts, only=None, out=None, table=None, count=None, uses=None) -> tuple[dict, set]:
    """All rows in their order, or only the row with the number given (the others then count as settled in their order)."""
    settled, printed = {}, set()
    for row in rows:
        if only in (None, row["n"]):
            check_row(row, parts, settled, printed, out, table, count, uses)
        settle(row, settled, printed)
    return settled, printed


# --------------------------------------------------------------------------
# Lemma L: what the reducer leaves
# --------------------------------------------------------------------------

ENDS = {("a", "b"): "b", ("a", "d"): "d", ("d", "a"): "bd", ("d", "b"): "b"}      # x0 x1 -> the left set, for t = b, x2 = c


def left_over(parts, settled, printed) -> tuple[int, list[str]]:
    """The table LEFT, by the two cases of the proof of Lemma L, compared with Theorem 1 and Lemma A for all fronts and label sets."""
    pairs, lines = 0, []
    for (x0, x1), want in ENDS.items():
        need(text(end_set("a", "b", (x0, x1, "c", "a"))) == want, "Lemma L", "left set", x0, x1)
        for p, q, y1, y2 in itertools.product("bcd", repeat=4):
            if q in (p, "b") or y1 == y2:
                continue
            L, R = (p, q, "b", x0, x1, "c"), (y2, y1, "a")
            right = "" if y2 == p else p if y1 == p else y1
            need(text(end_set("a", p, (*R[::-1], "a"))) == (right or "-"), "Lemma L", "right set", p, y1, y2)
            some = {}
            for P in LABEL_SETS:
                pairs += 1
                done = (len(set(want + right)) > 1 or set(right) <= P) if right else any(s == p or s in P for s in want)
                need(done == bool(lemma_a(L, R, "a", P) if right else theorem1(L, R, "a", P, parts[:1])), "Lemma L", L, R, text(P))
                if done:
                    continue
                need(not theorem1(L, R, "a", P, parts), "Lemma L", "Theorem 1 applies", L, R, text(P))
                w = "".join(R + L)
                no = settled.get((f"{w[:3]} {w[3:6]} {w[6:]}", text(P)))
                why = lemma_b(L, R, "a", P) or no and row_reason(no, L, R, "a", P, printed)
                need(why, "Lemma L", w, text(P), "is left without a reason")
                some.setdefault(why, []).append(text(P))
            if some:
                w = "".join(R + L)
                every = sorted((P for z in some.values() for P in z), key=lambda u: (len(u), u))
                say = " ; ".join(why + (" for " + ",".join(z) if len(some) > 1 else "") for why, z in sorted(some.items(), key=lambda z: z[1][0]))
                lines.append(f"{w[:3]} {w[3:6]} {w[6:]} : {','.join(every)} | {say}")
    return pairs, lines


# --------------------------------------------------------------------------
# the numbers in the text
# --------------------------------------------------------------------------

# Each has to stand in the draft exactly once, with the numbers computed here (line breaks do not count).
SENTENCES = (
    "by cases: {rows} rows, written out in {lines} lines, the same for every k.",
    "| Lemma L | what is left of the words of Lemma 2: {leftfronts} fronts |",
    "| Theorem T | no word of the {rows} rows is in S |",
    "because it leaves only {leftfronts} fronts and the rows",
    "| what the reducer leaves | table with 72 cells | table with {leftfronts} lines | {f_left} |",
    "| fronts with cases of their own, in each row anew | 113 | {fronts}, and the 5 parts of Theorem 1 | {f_fronts} |",
    "| lines, each with a swap and its result | 476 | {lines}, and 10 in Theorem 1 | {f_lines} |",
    "| the same, a new front that comes twice from one front of a row counted once | 476 | {once}, and 10 | {f_once} |",
    "| partners, or pairs of partners, that these lines name | 578 | {partners}, and {partners1} in Theorem 1 | {f_partners} |",
    "| file with the cases | 668 lines, 46.9 kB, with the 72 cells | {file} lines, {kb} kB, without the {leftfronts} lines | {f_file}; {f_kb} |",
    "**shorter by a factor of about {f_partners} to {f_fronts}, depending on what is counted, and not by 3 or 4**",
    "Written out, {leftfronts} fronts are left:",
    "These are {left} families; {by_b} of them extend by Lemma B, and {by_row} have a row.",
    "of the {pairs} pairs of a front and a label set that Lemma 2 allows with t = b and x₂ = c just these {left} families are not settled",
    "The rows have {families} families and {questions} first questions.",
    "There are {fronts} pairs of a row and a front in it, with {different} different fronts, because",
    "writes out every swap, in {pieces} pieces, one for each front of a `FOR` line.",
    "Then each of the {lines} lines has",
    "with any number of labels: {ends1} end states for Theorem 1 and {ends} end states for the rows.",
    "- *It is shorter,* by a factor of about {f_partners} to {f_fronts} in what a reader has to look at (see the head).",
    "Lemma L leaves {leftfronts} fronts by a short proof.",
    "and for all {pairs} pairs of a front and a label set that the two cases")


def sentences(value: dict) -> list[str]:
    v = dict(value)
    for name, there, here in (("left", 72, v["leftfronts"]), ("fronts", 113, v["fronts"] + 5), ("lines", 476, v["lines"] + 10),
                              ("once", 476, v["once"] + 10), ("partners", 578, v["partners"] + v["partners1"]), ("file", 668, v["file"]),
                              ("kb", 46.9, float(v["kb"]))):
        v["f_" + name] = f"{there / here:.1f}"
    return [x.format(**v) for x in SENTENCES]


def check_sentences(draft: str, value: dict) -> None:
    flat = " ".join(draft.split())
    for x in sentences(value):
        need(flat.count(x) == 1, "draft", "does not say, or not once:", x)


# --------------------------------------------------------------------------

def check(draft: str, cases: str, write: bool = False) -> str:
    t0 = time.time()
    say = lambda x: print(f"{x}; {time.time() - t0:.0f} s", flush=True)
    for k in range(8, 41, 2):
        check_contraction(k)
    say("Lemma 2: the contraction for k = 8, 10, ..., 40")
    parts, rows = read_parts(draft), read_rows(draft)
    check_table_of_parts(draft, parts)
    ends, partners = check_parts(parts)
    say(f"Theorem 1, any number of labels: {len(parts)} parts, {ends} end states; partners: "
        + "; ".join(f"part {n}: {' '.join(sorted(z))}" for n, z in sorted(partners.items())))
    out, table, count = [], [], Counter()
    for row in rows:
        check_heading(row)
    uses = set()
    settled, printed = check_rows(rows, parts, None, out, table, count, uses)
    swaps = [ln for ln in out if ln.startswith("  ")]
    head, different = "", set()
    for ln in out:
        if ln.startswith("ROW"):
            head = ln.split(" : ")[0]
        else:
            different.add((head, re.split(", labels| : ", ln.split(" -> ")[1])[0]))
    pieces = sum(len(r["pieces"]) for r in rows)
    fronts = {(r["n"], front) for r in rows for piece in r["pieces"] for front, _ in piece["fam"]}
    say(f"rows, any number of labels: {len(rows)} rows, {pieces} first questions, {len(fronts)} fronts, {len(printed)} families, "
        f"{count['lines']} lines, {count['ends']} end states")
    kinds = [sum(any(z.startswith(x) for z in ln.split(" : ")[1].split(" ; ")) for ln in swaps) for x in ("A[", "B[", "R[", "Th1", "#")]
    named = sum(len(ln.split(", ")[0].split()) for ln in swaps)
    say(f"written out: {len(out) - len(swaps)} pieces, {len(swaps)} lines, {len(different)} different in a row, {named} partners named; "
        f"with an entry A, B, R, Theorem 1, row: {', '.join(map(str, kinds))}")
    pairs, left = left_over(parts, settled, printed)
    families = sum(len(ln.split(" | ")[0].split(" : ")[1].split(",")) for ln in left)
    by_b = sum(len(x.split(" for ")[1].split(",")) if " for " in x else len(ln.split(" | ")[0].split(" : ")[1].split(","))
               for ln in left for x in ln.split(" | ")[1].split(" ; ") if x.startswith("B["))
    say(f"Lemma L: {pairs} pairs of a front and a label set, {families} families with {len(left)} fronts are left, {by_b} of them extend by Lemma B")
    todo = []
    for ln in left:
        front, sets = ln.split(" | ")[0].split(" : ")
        todo += [one_name(front, P) for P in sets.split(",") if (front, P) in settled]
    reached, leads = set(todo), defaultdict(set)
    for old, front, Q in uses:
        leads[old].add(one_name(front, Q))
    while todo:
        new = leads[todo.pop()] - reached
        reached |= new
        todo += new
    idle = [z for z in sorted(printed) if one_name(*z[1:]) not in reached]
    need(not idle and len(reached) == len(printed), "rows", "families that nothing leads to", idle)
    say(f"no family stands in two rows, and all {len(printed)} are reached from Lemma L")
    if write:
        return "\n".join([*out, "", "LEFT", *left, "", "RESULTS", *table]) + "\n"
    need(cases == "\n".join(out) + "\n", "cases", "the list of cases differs from what the rows give")
    need(block(draft, "RESULTS")[2:] == table, "draft", "the table RESULTS differs")
    need(block(draft, "LEFT") == left, "draft", "the table LEFT differs")
    check_sentences(draft, dict(
        rows=len(rows), questions=pieces, fronts=len(fronts), different=len({front for _, front in fronts}), families=len(printed),
        pieces=len(out) - len(swaps), lines=len(swaps), once=len(different), partners=named, partners1=sum(map(len, partners.values())),
        pairs=pairs, left=families, leftfronts=len(left), by_b=by_b, by_row=families - by_b, ends1=ends, ends=count["ends"], file=len(out),
        kb=f"{len(cases.encode()) / 1000:.1f}"))
    listed = set(cases.splitlines())
    examples = [ln for ln in draft.splitlines() if re.match(r"    \S.* -> .* : [ABRT#]", ln)]
    need(len(examples) == 2 and all(ln[2:] in listed for ln in examples), "draft", "an example is not in the list of cases")
    for name in re.findall(r"`((?:src|results|notes)/[\w/.-]+)`", draft):
        need((ROOT / name).exists(), "draft", f"{name} does not exist")
    say("the list of cases, the tables RESULTS and LEFT and the numbers of the draft are what was computed")
    return ""


def main(args: list[str]) -> int:
    if args not in ([], ["write"]):
        print(__doc__)
        return 2
    t = time.time()
    try:
        made = check(DRAFT.read_text(encoding="utf-8"), "" if args else CASES.read_text(encoding="utf-8"), bool(args))
        if args:
            cases, rest = made.split("\n\n", 1)
            CASES.write_text(cases + "\n", encoding="utf-8", newline="\n")
            print(rest)
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
