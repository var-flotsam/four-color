"""Tests of the checker for L009 (src/check_wheels.py).

Usage:  python -m src.test_wheels        prints "ok" at the end

Four parts: the proof written for a member is accepted, and each kind of damage to it is refused for the right reason;
rims that are not made of units are refused, and the rule in words for which rims are is compared with all cuttings; the
routines for lists, patterns and sides are compared with simple other ways of computing the same; and Fact 4 of the
lemma (the Kempe step on the outside) is tried on random graphs drawn around a hole, with repeated ring vertices.
"""

from __future__ import annotations

import copy
import random
import sys
from itertools import combinations, product

from . import check_wheels as checker
from .check_wheels import (Rejected, blocks, check_first_case, check_proof, completion, cuttings, evidence, every_proof,
                           extend_with_a, extends_at_all, members_inside, patterns, two_lists, write_proof)
from .rsst_format import parse
from .stage3_small_identities import _sides


def refused(call, reason: str, what: str) -> None:
    try:
        call()
    except Rejected as e:
        assert e.reason == reason, f"{what}: refused as {e.reason} ({e}), expected {reason}"
        refused.count += 1
        return
    raise AssertionError(f"{what}: accepted")


refused.count = 0


def wheel(rim: str):
    c = completion([int(x) for x in rim])
    return c, write_proof(c)


def damaged(c, p, reason: str, what: str, change) -> None:
    q = copy.deepcopy(p)
    change(q)
    assert q != p, what
    refused(lambda: check_proof(c, q), reason, what)


def damage(cfgs) -> None:
    for c in [
        cfgs[7],
        cfgs[18],
        cfgs[99],
        completion([5, 5, 5, 5, 6]),
        completion([5, 5, 6, 5, 5, 6, 6]),
        completion([5] * 8),
    ]:
        for p in every_proof(c):
            check_proof(c, p)
            B, N, rim = p["B"], p["N"], p["rim"]

            # wrong merge
            damaged(c, p, "merge", "a vertex of B left out", lambda q: q["B"].pop())
            damaged(c, p, "merge", "a vertex of N merged too", lambda q: q["B"].append(q["N"].pop()))
            damaged(c, p, "merge", "N merged instead of B", lambda q: q.update(B=N, N=B))

            # wrong units
            damaged(c, p, "units", "a unit left out", lambda q: q["units"].pop())
            damaged(c, p, "units", "two units joined", lambda q: q["units"].append(q["units"].pop() + q["units"].pop()))
            pair = next(u for u in p["units"] if len(u) == 2)
            damaged(
                c,
                p,
                "units",
                "a pair split",
                lambda q: (q["units"].remove(pair), q["units"].extend([(v,) for v in pair])),
            )

            # wrong reason for the safety of the merge
            pairs = list(p["paths"])
            damaged(c, p, "safety", "a pair without a path", lambda q: q["paths"].pop(pairs[0]))
            damaged(
                c,
                p,
                "safety",
                "the path of another pair",
                lambda q: q["paths"].update({pairs[0]: p["paths"][pairs[1]]}),
            )
            damaged(
                c,
                p,
                "safety",
                "a path that jumps",
                lambda q: q["paths"].update({pairs[0]: (pairs[0][0], p["hub"], pairs[0][1])}),
            )
            # the way over the hub for two vertices of B with one rim vertex on a side
            sh = [
                next(x for x in range(1, c.r + 1) if x in c.adj[rim[j - 1]] and x in c.adj[rim[j]])
                for j in range(len(rim))
            ]
            for j in range(len(rim)):                          # sh[j] lies between rim[j-1] and rim[j]
                j1, j2 = (j + 1) % len(rim), (j + 2) % len(rim)
                refused(
                    lambda: evidence(c, (sh[j], rim[j], p["hub"], rim[j1], sh[j2])), "safety", "too few on one side"
                )
            word = {x: "a" if x in B else "b" for x in range(1, c.r + 1)}
            refused(lambda: extend_with_a(c, dict(p, N=B), word), "extension", "the list of a rim vertex taken from B")
            refused(
                lambda: evidence(c, (1, *[v for v in c.adj[1] if v > c.r][:1], 2)),
                "safety",
                "two ring neighbours merged",
            )

            if p["kempe"] is None:
                continue
            k = p["kempe"]
            # wrong place and wrong block
            damaged(c, p, "chains", "no Kempe step", lambda q: q.update(kempe=None))
            damaged(c, p, "swap", "a vertex of N as the single one", lambda q: q["kempe"].update(star=N[0]))
            others = [x for x in B if {len(c.adj[v]) for v in rim if x in c.adj[v]} != {5, 6}]
            for x in others:
                damaged(c, p, "swap", "a vertex of B not between a five and a six", lambda q: q["kempe"].update(star=x))
            damaged(c, p, "swap", "five and six exchanged", lambda q: q["kempe"].update(six=k["five"], five=k["six"]))
            damaged(
                c, p, "swap", "another colour after the swap", lambda q: q["kempe"]["word"].update({k["star"]: "d"})
            )
            refused(lambda: check_first_case(c, p, set(N)), "swap", "all of N exchanged")
            refused(lambda: check_first_case(c, p, set()), "swap", "nothing exchanged")
            refused(lambda: check_first_case(c, p, {N[0], B[0]}), "swap", "a block with vertices of both kinds")
            # wrong lists and colours
            damaged(c, p, "lists", "the hub keeps the colour a", lambda q: q["kempe"].update(hub="a"))
            for v in rim:
                damaged(c, p, "lists", "a list too long", lambda q: q["kempe"]["lists"].update({v: "acd"}))
                damaged(c, p, "lists", "a list too short", lambda q: q["kempe"]["lists"].update({v: "c"}))
                for x in "abcd":
                    if x != k["colours"][v]:
                        damaged(
                            c, p, "lists", "another colour on the rim", lambda q: q["kempe"]["colours"].update({v: x})
                        )


def damaged_drawings(cfgs) -> None:
    """The right words about the wrong graph."""
    c = cfgs[99]
    p = write_proof(c)
    for v in range(c.r + 1, c.n + 1):
        d = copy.deepcopy(c)
        d.adj[v] = d.adj[v][:-1]
        refused(lambda: check_proof(d, p), "wheel", "an edge removed at one end")
    refused(lambda: check_proof(cfgs[18], p), "wheel", "the proof of another configuration")
    for other in (0, 1, 2, 4, 76, 98):
        refused(lambda: write_proof(cfgs[other]), "wheel", f"configuration {other + 1}")


def rims_that_are_not_made_of_units() -> None:
    def in_words(w: str) -> bool:
        """The rule of the lemma: every longest run of fives is even; if all are fives, d is even."""
        if "6" not in w:
            return len(w) % 2 == 0
        k = w.index("6")
        return all(len(run) % 2 == 0 for run in (w[k:] + w[:k]).split("6"))

    made = 0
    for d in range(5, 13):
        for w in map("".join, product("56", repeat=d)):
            ways = cuttings([int(x) for x in w])
            assert bool(ways) == in_words(w), w
            assert len(ways) == (0 if not in_words(w) else 1 if "6" in w else 2), w
            assert all(sorted(i for u in cut for i in u) == list(range(d)) for cut in ways)
            made += bool(ways)
    print(
        f"rims with 5 to 12 vertices: the rule in words agrees with all cuttings "
        f"({made} of the {sum(2 ** d for d in range(5, 13))} words are made of units)"
    )
    for rim in ("56666", "55566", "55555", "565656", "5555555", "555666", "5666666", "566566"):
        c = completion([int(x) for x in rim])
        refused(lambda: write_proof(c), "units", rim)
    for rim in ("66666", "6666666"):
        c = completion([int(x) for x in rim])
        refused(lambda: write_proof(c), "units", rim)
        # and the other steps of the proof do not hide the missing pair
        p = dict(write_proof_without_kempe(c), kempe=None)
        refused(lambda: check_proof(c, p), "units", rim)
    c = completion([6, 6, 6, 6, 6, 6])
    p = write_proof(c)
    for v in p["rim"]:
        q = copy.deepcopy(p)
        q["units"] = [(v,)] * 6
        refused(lambda: check_proof(c, q), "units", "one unit six times")
    # a rim with a vertex of degree 7: the lemma does not apply
    refused(lambda: write_proof(completion([7, 5, 5, 6, 6])), "units", "a rim vertex of degree 7")


def write_proof_without_kempe(c) -> dict:
    hub = checker.find_hub(c)
    rim = list(c.adj[hub])
    N = [x for x in range(1, c.r + 1) if sum(1 for v in rim if x in c.adj[v]) == 1]
    B = [x for x in range(1, c.r + 1) if x not in N]
    return dict(hub=hub, rim=rim, units=[(v,) for v in rim], B=B, N=N, paths={})


def routines(cfgs) -> None:
    # lists of two colours on a circuit: compare with trying everything
    two = ["ab", "ac", "ad", "bc", "bd", "cd"]
    count = 0
    for d in range(3, 7):
        for choice in product(two, repeat=d):
            allowed = dict(enumerate(choice))
            col = two_lists(list(range(d)), allowed)
            possible = any(all(x[i] != x[i - 1] for i in range(d)) for x in product(*choice))
            assert (col is not None) == possible == (d % 2 == 0 or len(set(choice)) > 1)
            assert col is None or all(col[i] in choice[i] and col[i] != col[(i - 1) % d] for i in range(d))
            count += 1
    print(f"lists of two colours on circuits of 3 to 6 vertices: {count} choices agree with trying everything")
    # patterns and blocks
    assert [sum(1 for _ in patterns(tuple(range(2 * k)))) for k in range(8)] == [1, 1, 2, 5, 14, 42, 132, 429]
    from .check_merge_chains import matchings
    for r in (6, 8, 10):
        mine = {frozenset(frozenset(b) for b in blocks(r, m)) for m in patterns(tuple(range(1, r + 1)))}
        assert mine == {frozenset(frozenset(x + 1 for x in range(r) if b >> x & 1) for b in m) for m in matchings(r)}
    # the sides of a path: compare with the routine of the repository
    tried = 0
    for i in (8, 19, 100):
        c = cfgs[i - 1]
        for path in write_proof(c)["paths"].values():
            mine = checker.sides(c, path)
            theirs = _sides(c, list(path))
            assert {frozenset(y for y in s if y > c.r) for s in mine} == {
                frozenset(y for y in s if y > c.r) for s in theirs
            }
            for s in mine:
                assert any(s <= set(t) for t in theirs)
            tried += 1
    print(f"sides of paths: {tried} compared with src/stage3_small_identities.py")
    # places where members can lie: a configuration of which a member is a proper part would be found
    assert [x[0] for x in members_inside(cfgs)] == [8, 19, 100]
    c = completion([5, 5, 6, 6, 6, 6, 6])
    from .free_completion import build
    rot = {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)}
    x = next(iter(write_proof(c)["N"]))                        # take one ring vertex into the configuration
    fresh = iter(range(100, 200))
    rot[x] = [y if y > c.r or y == x else next(fresh) for y in c.adj[x]]
    while len(rot[x]) < 6:
        rot[x].append(next(fresh))
    bigger = build(rot, set(range(c.r + 1, c.n + 1)) | {x})
    assert bigger is not None and [w[2].count("5") for w in members_inside([bigger])] == [2]


# --------------------------------------------------------------------------
# Fact 4 on random graphs
# --------------------------------------------------------------------------

def random_outside(rng, r: int):
    """A random graph drawn in a disc with the ring positions 0..r-1 on its boundary; some ring vertices may be the
    same. (Turn the disc inside out: a graph drawn around a hole.) Returns (edges, map from positions to vertices)."""
    triangles, todo = [], [list(range(r))]
    while todo:                                                # a random division of the polygon into triangles
        poly = todo.pop()
        if len(poly) == 3:
            triangles.append(tuple(poly))
            continue
        i = rng.randrange(len(poly))
        poly = poly[i:] + poly[:i]
        k = rng.randrange(2, len(poly))
        triangles.append((poly[0], poly[1], poly[k]))
        if k > 2:
            todo.append(poly[1:k + 1])
        if k < len(poly) - 1:
            todo.append([poly[0]] + poly[k:])
    n = r
    for _ in range(rng.randrange(0, 8)):                       # new vertices inside triangles
        a, b, c = triangles.pop(rng.randrange(len(triangles)))
        triangles += [(a, b, n), (b, c, n), (c, a, n)]
        n += 1
    edges = {frozenset(e) for t in triangles for e in combinations(t, 2)}
    ring = {frozenset((i, (i + 1) % r)) for i in range(r)}
    edges = {e for e in edges if e in ring or rng.random() < 0.6}
    to = list(range(n))
    for _ in range(rng.randrange(0, 5)):                       # contract some edges that are not on the ring
        e = rng.choice(sorted(map(sorted, edges)))
        x, y = to[e[0]], to[e[1]]
        new = [x if t == y else t for t in to]
        if all(new[i] != new[(i + 1) % r] for i in range(r)):
            to = new
            edges -= {frozenset(e)}
    out = {frozenset((to[a], to[b])) for a, b in map(sorted, edges)}
    return out, [to[i] for i in range(r)], sorted(set(to))


def colourings(edges, vertices, fixed):
    nb = {v: [] for v in vertices}
    for e in edges:
        a, b = sorted(e)
        nb[a].append(b)
        nb[b].append(a)
    if any(fixed[a] == fixed[b] for a in fixed for b in nb[a] if b in fixed):
        return nb, []
    out, col, rest = [], dict(fixed), [v for v in vertices if v not in fixed]

    def go(i):
        if i == len(rest):
            out.append(dict(col))
            return
        for x in "abcd":
            if all(col.get(y) != x for y in nb[rest[i]]):
                col[rest[i]] = x
                go(i + 1)
                del col[rest[i]]

    go(0)
    return nb, out


def chain(nb, col, start) -> set:
    pair = "ac" if col[start] in "ac" else "bd"
    seen, todo = {start}, [start]
    while todo:
        for y in nb[todo.pop()]:
            if col[y] in pair and y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def fact_four_holds(nb, col, at) -> str:
    """at: positions -> vertices; the colouring shows abab... on the ring. The case that occurs, or 'neither'."""
    r = len(at)
    N, B = range(1, r, 2), range(0, r, 2)
    first = chain(nb, col, at[1])
    if any(at[i] not in first for i in N):
        other = {"b": "d", "d": "b"}
        new = {v: other[x] if v in first else x for v, x in col.items()}
        assert all(new[v] != new[w] for v in nb for w in nb[v])
        U = [i for i in range(r) if new[at[i]] != col[at[i]]]
        assert U and set(U) < set(N)
        return "first"
    for b in B:                                                # every vertex of B can be changed alone
        W = chain(nb, col, at[b])
        if [i for i in range(r) if at[i] in W] != [b]:
            return "neither"
    return "second"


def kempe_on_graphs() -> None:
    rng = random.Random(9)
    seen = {"first": 0, "second": 0}
    repeated = 0
    for _ in range(20000):
        r = rng.choice((6, 8, 10))
        edges, at, vertices = random_outside(rng, r)
        if any(len(e) == 1 for e in edges):
            continue
        fixed = {}
        if any(fixed.setdefault(at[i], "ab"[i % 2]) != "ab"[i % 2] for i in range(r)):
            continue
        nb, cols = colourings(edges, vertices, fixed)
        for col in rng.sample(cols, min(20, len(cols))):
            case = fact_four_holds(nb, col, at)
            assert case in seen, (edges, at, col)
            seen[case] += 1
            repeated += len(set(at)) < r
    assert min(seen.values()) > 100 and repeated > 100, (seen, repeated)
    print(
        f"Fact 4 on random graphs: {sum(seen.values())} colourings with abab... on the ring, "
        f"first case {seen['first']}, "
        f"second case {seen['second']}, {repeated} of them with repeated ring vertices"
    )
    # control: planarity matters. In this graph, which is not planar, 6 joins all of N and 7 joins two vertices of B.
    edges = {frozenset((i, (i + 1) % 6)) for i in range(6)} | {
        frozenset(e) for e in ((1, 6), (3, 6), (5, 6), (0, 7), (2, 7))
    }
    nb, cols = colourings(edges, range(8), {i: "ab"[i % 2] for i in range(6)})
    assert any(fact_four_holds(nb, col, list(range(6))) == "neither" for col in cols)


def main() -> None:
    cfgs = parse()
    damage(cfgs)
    damaged_drawings(cfgs)
    rims_that_are_not_made_of_units()
    print(f"damaged proofs, drawings and rims: {refused.count}, each refused for the right reason")
    routines(cfgs)
    kempe_on_graphs()
    # the alternating colouring of an odd member does not extend, of an even one it does
    for rim in ("55666", "5566666", "5555556", "66666"):
        c = completion([int(x) for x in rim])
        N = write_proof_without_kempe(c)["N"] if "5" not in rim else write_proof(c)["N"]
        assert not extends_at_all(c, {x: "b" if x in N else "a" for x in range(1, c.r + 1)})
    # only sixes, d odd: changing one vertex of B from a to c does not help either (a remark in the lemma)
    for rim in ("66666", "6666666"):
        c = completion([int(x) for x in rim])
        p = write_proof_without_kempe(c)
        for star in p["B"]:
            assert not extends_at_all(
                c, {x: "c" if x == star else "b" if x in p["N"] else "a" for x in range(1, c.r + 1)}
            )
    print("ok")


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    main()
