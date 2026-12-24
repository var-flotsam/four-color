"""Random test, in exact integers, of the transfer lemma (notes/draft-transfer-lemma.md).

Usage:  python -m src.test_transfer_lemma [CASES] [SEED]
        (default: 3000 cases, seed 1; about half a minute)

The lemma: a relation vector y for a piece L of a configuration K is carried
over to a relation vector y_K for K by

    y_K([kappa]) = |[kappa]| * sum of Y(g o lambda) over the colourings g of
                   A = S - L that agree with kappa on the ring of K,
    Y(pi) = 24 * y([pi]) / |[pi]|,

where |[pi]| is the number of renamings of pi and lambda(j) is the vertex of A
on which the j-th ring vertex of L sits.

Each case is a random simple graph S on the sphere: a ring 1..r (r = 5 to 8),
all other faces triangles, 3 to 8 inner vertices. Chords of the ring and low
degrees are allowed. L is a random connected set of inner vertices with one
hole and ring size q = 4 to 8. Tested in every case:

  relation  y is a random integer vector with B_q^T y = 0; then B_r^T y_K = 0.
  colours   if kappa does not extend into K, no pattern g o lambda extends
            into L (step (5) of the proof).
  sign      w is a random vector, >= 1 at the classes that do not extend into
            L and negative at the others (not a relation vector: the sign rule
            does not need that). Then w_K >= 0 at every kappa that does not
            extend into K, and w_K >= 12 where such a kappa has some g.

Controls that must FAIL, also in every case where they can be made:

  entry     1 is added to one entry of y_K;
  input     1 is added to one entry of y that some g uses, and y_K is formed
            again from the damaged y;
  sign      an entry of w used by a non-extending kappa is made so negative
            that w_K must be negative there.

The relation test says nothing when y_K = 0. At ring size 3 the only relation
vector is 0, on either side, so q = 3 and r = 3 are left out, and y is never
0. y_K can still be 0, for example when a triangle of S separates L from the
ring, and more often for small q; so q is drawn first, with more weight on 6
to 8, and S and L are drawn until L has that ring size. The number of cases
with y_K not 0 is printed; fewer than three in four counts as a failure of
the test. Two hand-made cases with L = K, without and
with a chord of the ring, are checked first.

What this does not test: planarity as such, large rings, and a y that is a
relation vector and has the right signs at the same time (a real certificate).
All arithmetic is on Python integers; only the standard library is used.
Prints the counts and "ok"; exit status 1 if anything went wrong.
"""
from __future__ import annotations

import random
import sys
import time
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import lcm

RINGS = (5, 6, 7, 8)                      # ring sizes of K, drawn evenly
PIECE_RINGS = (4, 5, 6, 6, 7, 7, 8, 8)    # ring sizes of L: small ones often give y_K = 0


# --------------------------------------------------------------------------
# ring colourings, partitions, relation vectors
# --------------------------------------------------------------------------

def rename(colours) -> tuple[int, ...]:
    """The same colouring with the colours numbered in order of appearance."""
    new: dict[int, int] = {}
    return tuple(new.setdefault(c, len(new)) for c in colours)


@lru_cache(None)
def classes(r: int) -> tuple[tuple[int, ...], ...]:
    """The ring colourings of size r up to renaming, one of each class."""
    out = [(0,)]
    for _ in range(r - 1):
        out = [a + (c,) for a in out for c in range(min(max(a) + 2, 4)) if c != a[-1]]
    return tuple(a for a in out if a[-1] != a[0])


def renamings(pi) -> int:
    """|[pi]|: 12 for two colours, 24 for three or four."""
    return 12 if len(set(pi)) == 2 else 24


@lru_cache(None)
def partitions(r: int) -> tuple[tuple[int, ...], ...]:
    """NCP(r); a partition is given by the block number of each position."""
    found = [(0,)]
    for _ in range(r - 1):
        found = [a + (b,) for a in found for b in range(max(a) + 2) if b != a[-1]]
    return tuple(p for p in found if p[-1] != p[0] and not any(
        p[a] == p[c] != p[b] == p[d] for a, b, c, d in combinations(range(r), 4)))


@lru_cache(None)
def members(r: int) -> tuple[tuple[int, ...], ...]:
    """For each partition the numbers of the classes constant on its blocks."""
    out = []
    for p in partitions(r):
        first = [p.index(b) for b in p]
        out.append(tuple(i for i, k in enumerate(classes(r))
                         if all(k[j] == k[first[j]] for j in range(r))))
    return tuple(out)


def is_relation(r: int, y) -> bool:
    """B_r^T y = 0?"""
    return all(sum(y[i] for i in col) == 0 for col in members(r))


@lru_cache(None)
def kernel(q: int) -> tuple[tuple[int, ...], ...]:
    """An integer basis of the vectors y with B_q^T y = 0 (elimination over the rationals)."""
    n = len(classes(q))
    rows, pivots = [], []
    for col in members(q):
        inside = set(col)
        v = [Fraction(i in inside) for i in range(n)]
        for row, p in zip(rows, pivots):
            if v[p]:
                f = v[p]
                v = [a - f * b for a, b in zip(v, row)]
        p = next((i for i, a in enumerate(v) if a), None)
        if p is None:
            continue
        v = [a / v[p] for a in v]
        for k, row in enumerate(rows):
            if row[p]:
                f = row[p]
                rows[k] = [a - f * b for a, b in zip(row, v)]
        rows.append(v)
        pivots.append(p)
    basis = []
    for free in sorted(set(range(n)) - set(pivots)):
        x = [Fraction(0)] * n
        x[free] = Fraction(1)
        for row, p in zip(rows, pivots):
            x[p] = -row[free]
        m = lcm(*(a.denominator for a in x))
        basis.append(tuple(int(a * m) for a in x))
    assert all(is_relation(q, x) for x in basis)
    return tuple(basis)


def random_relation(q: int, rng: random.Random) -> list[int]:
    """A random non-zero integer combination of basis vectors."""
    y = [0] * len(classes(q))
    for x in kernel(q):
        c = rng.randint(-5, 5)
        y = [a + c * b for a, b in zip(y, x)]
    return y if any(y) else list(rng.choice(kernel(q)))


# --------------------------------------------------------------------------
# the graphs
# --------------------------------------------------------------------------

def rotations(r: int, n: int, faces) -> tuple[dict, dict]:
    """(neighbours of every vertex, cyclic order of the neighbours of the inner ones)."""
    after: dict = {}
    nb: dict = {v: set() for v in range(1, n + 1)}
    for a, b, c in faces:
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            after.setdefault(x, {})[y] = z
            nb[x] |= {y, z}
            nb[y].add(x)
            nb[z].add(x)
    rot = {}
    for x in range(r + 1, n + 1):
        row = [next(iter(after[x]))]
        while after[x][row[-1]] != row[0]:
            row.append(after[x][row[-1]])
        assert len(row) == len(nb[x])
        rot[x] = row
    return nb, rot


def random_host(rng: random.Random, r: int, inner: int, flips: int) -> tuple[dict, dict]:
    """A random simple graph with ring 1..r whose other faces are triangles."""
    faces, stack = [], [list(range(1, r + 1))]
    while stack:                                 # cut the ring into triangles
        P = stack.pop()
        if len(P) == 3:
            faces.append(tuple(P))
            continue
        i = rng.randrange(len(P))
        i, j = sorted((i, (i + rng.randrange(2, len(P) - 1)) % len(P)))
        stack += [P[i:j + 1], P[j:] + P[:i + 1]]
    for v in range(r + 1, r + inner + 1):        # put new vertices into triangles
        a, b, c = faces.pop(rng.randrange(len(faces)))
        faces += [(a, b, v), (b, c, v), (c, a, v)]
    for _ in range(flips):                       # exchange diagonals
        side = {(f[k], f[(k + 1) % 3]): f for f in faces for k in range(3)}
        u, v = rng.choice(list(side))
        if (v, u) not in side:                   # an edge of the ring
            continue
        f, g = side[u, v], side[v, u]
        w = next(x for x in f if x not in (u, v))
        z = next(x for x in g if x not in (u, v))
        if w == z or (w, z) in side or (z, w) in side:
            continue
        faces.remove(f)
        faces.remove(g)
        faces += [(w, u, z), (z, v, w)]
    return rotations(r, r + inner, faces)


def ring_of_piece(rot: dict, U: set):
    """Step 1 of the proof: (lambda, for each position the vertices of L joined to it).

    None if the outgoing edges are not one cyclic list (L has a second hole).
    """
    outgoing = [(x, a) for x in U for a in rot[x] if a not in U]
    walk, new_run = [outgoing[0]], []
    while True:
        x, a = walk[-1]
        w = rot[x][(rot[x].index(a) + 1) % len(rot[x])]
        step = (w, a) if w in U else (x, w)      # second kind, first kind
        new_run.append(w not in U)
        if step == walk[0]:
            break
        walk.append(step)
    if len(walk) != len(outgoing):
        return None
    if not any(new_run):
        return [], []
    s = new_run.index(True) + 1
    lam, joined = [], []
    fresh = True
    for (x, a), last in zip(walk[s:] + walk[:s], new_run[s:] + new_run[:s]):
        if fresh:
            lam.append(a)
            joined.append([])
        assert lam[-1] == a
        joined[-1].append(x)
        fresh = last
    return lam, joined


def colourings(nb: dict, fixed: dict):
    """All proper 4-colourings of the graph nb that agree with `fixed`."""
    if any(fixed[v] == fixed.get(w) for v in fixed for w in nb[v]):
        return
    order, seen = [], set(fixed)
    while len(seen) < len(nb):
        v = max((v for v in nb if v not in seen), key=lambda v: len(nb[v] & seen))
        order.append(v)
        seen.add(v)
    col = dict(fixed)

    def go(i: int):
        if i == len(order):
            yield col
            return
        v = order[i]
        used = {col[w] for w in nb[v] if w in col}
        for c in range(4):
            if c not in used:
                col[v] = c
                yield from go(i + 1)
        col.pop(v, None)

    yield from go(0)


def extends(nb: dict, fixed: dict) -> bool:
    return next(colourings(nb, fixed), None) is not None


def completion_of_piece(rot: dict, U: set, joined) -> dict:
    """The free completion S_L; its ring vertices are ("c", j)."""
    q = len(joined)
    nb: dict = {x: {w for w in rot[x] if w in U} for x in U}
    for j in range(q):
        nb["c", j] = {("c", (j - 1) % q), ("c", (j + 1) % q)} | set(joined[j])
        for x in joined[j]:
            nb[x].add(("c", j))
    return nb


# --------------------------------------------------------------------------
# one case
# --------------------------------------------------------------------------

def carry(r: int, q: int, patterns, y) -> list[int]:
    """y_K from y; patterns[k] counts the classes [g o lambda] over the g that extend kappa_k."""
    Y = [24 // renamings(pi) * v for pi, v in zip(classes(q), y)]
    return [renamings(k) * sum(m * Y[p] for p, m in c.items())
            for k, c in zip(classes(r), patterns)]


def case(r: int, nb: dict, rot: dict, U: set, lam, joined, rng, count: Counter) -> list[str]:
    """Run all tests and controls on one pair (K, L); returns what went wrong."""
    q, wrong = len(lam), []
    number = {pi: i for i, pi in enumerate(classes(q))}
    A = {v: nb[v] - U for v in nb if v not in U}
    if any(a not in A or lam[(j + 1) % q] not in A[a] for j, a in enumerate(lam)):
        return ["the ring of L is not a closed walk in A"]
    ring = [{i + 1: c for i, c in enumerate(k)} for k in classes(r)]
    patterns = [Counter(number[rename(g[a] for a in lam)] for g in colourings(A, f)) for f in ring]
    in_K = [extends(nb, f) for f in ring]
    SL = completion_of_piece(rot, U, joined)
    in_L = [extends(SL, {("c", j): c for j, c in enumerate(pi)}) for pi in classes(q)]

    # colours
    if any(in_L[p] for k, c in enumerate(patterns) if not in_K[k] for p in c):
        wrong.append("colours: a non-extending colouring meets a pattern in Ext(L)")

    # relation, with its two controls
    if q > 3:
        y = random_relation(q, rng)
        yK = carry(r, q, patterns, y)
        count["y_K not zero"] += any(yK)
        if not is_relation(r, yK):
            wrong.append("relation: B^T y_K is not 0")
        bad = list(yK)
        bad[rng.randrange(len(bad))] += 1
        count["control: entry"] += 1
        if is_relation(r, bad):
            wrong.append("control: a damaged entry of y_K was not noticed")
        used = sorted(set().union(*patterns))
        if used:
            bad = list(y)
            bad[rng.choice(used)] += 1
            count["control: input"] += 1
            if is_relation(r, carry(r, q, patterns, bad)):
                wrong.append("control: a damaged y was not noticed")

    # sign, with its control
    def sign_holds(v) -> bool:
        vK = carry(r, q, patterns, v)
        return all(vK[k] >= (12 if patterns[k] else 0) for k in range(len(vK)) if not in_K[k])

    w = [-rng.randint(1, 1000) if e else rng.randint(1, 9) for e in in_L]
    if not sign_holds(w):
        wrong.append("sign: w_K is too small at a non-extending colouring")
    live = [k for k in range(len(ring)) if not in_K[k] and patterns[k]]
    count["with a non-extending kappa that has a g"] += bool(live)
    if live:
        k = rng.choice(live)
        bad = list(w)
        bad[rng.choice(sorted(patterns[k]))] = -1000 * sum(patterns[k].values())
        count["control: sign"] += 1
        if sign_holds(bad):
            wrong.append("control: a wrong sign was not noticed")

    # what the case covers
    chords = [(a, b) for a in range(1, r + 1) for b in nb[a]
              if a < b <= r and b - a not in (1, r - 1)]
    count["K with a chord of its ring"] += bool(chords)
    count["lambda not one-to-one"] += len(set(lam)) < q
    count["an edge of A used for two positions"] += len(
        {frozenset((lam[j], lam[(j + 1) % q])) for j in range(q)}) < q
    count["lambda meets the ring of K"] += min(lam) <= r
    count["L = K"] += len(U) == len(rot)
    count["L = K, ring with a chord"] += len(U) == len(rot) and bool(chords)
    return wrong


def hand_made(rng) -> list[str]:
    """L = K = one vertex: with the ring 1234 around it, and with the chord 13 beside it."""
    wrong = []
    for name, faces, expected in (
            ("no chord", [(1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 1, 5)], {1, 2, 3, 4}),
            ("chord 13", [(1, 2, 3), (1, 3, 5), (3, 4, 5), (4, 1, 5)], {1, 3, 4})):
        nb, rot = rotations(4, 5, faces)
        lam, joined = ring_of_piece(rot, {5})
        if set(lam) != expected or len(lam) != len(expected):
            wrong.append(f"hand-made, {name}: lambda = {lam}")
        wrong += [f"hand-made, {name}: {t}"
                  for t in case(4, nb, rot, {5}, lam, joined, rng, Counter())]
    return wrong


def main(argv: list[str]) -> int:
    cases = int(argv[0]) if argv else 3000
    seed = int(argv[1]) if len(argv) > 1 else 1
    if cases < 1:
        raise SystemExit("CASES must be at least 1")
    rng, start = random.Random(seed), time.time()
    wrong = hand_made(rng)
    count: Counter = Counter()
    sizes_r, sizes_q, left_out = Counter(), Counter(), Counter()
    done = 0
    target = rng.choice(PIECE_RINGS)
    while done < cases:
        r, inner = rng.choice(RINGS), rng.randint(3, 8)
        nb, rot = random_host(rng, r, inner, rng.randrange(20, 160))
        U = {rng.randint(r + 1, r + inner)}
        for _ in range(rng.randrange(inner)):
            more = sorted({w for u in U for w in rot[u] if w > r} - U)
            if more:
                U.add(rng.choice(more))
        found = ring_of_piece(rot, U)
        if found is None:
            left_out["L has a second hole"] += 1
            continue
        lam, joined = found
        if len(lam) != target:
            left_out["L has another ring size than the one drawn"] += 1
            continue
        target = rng.choice(PIECE_RINGS)
        done += 1
        sizes_r[r] += 1
        sizes_q[len(lam)] += 1
        wrong += [f"case {done} (r = {r}, q = {len(lam)}): {t}"
                  for t in case(r, nb, rot, U, lam, joined, rng, count)]
    print(f"{cases} cases, seed {seed}; two hand-made cases before them")
    print("  ring size of K:", ", ".join(f"{r}: {n}" for r, n in sorted(sizes_r.items())))
    print("  ring size of L:", ", ".join(f"{q}: {n}" for q, n in sorted(sizes_q.items())))
    print("  drawn and left out:", ", ".join(f"{t}: {n}" for t, n in sorted(left_out.items())))
    for text in ("y_K not zero", "with a non-extending kappa that has a g",
                 "K with a chord of its ring", "lambda meets the ring of K", "lambda not one-to-one",
                 "an edge of A used for two positions", "L = K", "L = K, ring with a chord"):
        print(f"  {text}: {count[text]}")
    print("  controls made (each must fail): " + ", ".join(
        f"{t} {count['control: ' + t]}" for t in ("entry", "input", "sign")))
    if 4 * count["y_K not zero"] < 3 * cases:
        wrong.append("too few cases with y_K not zero: the relation test is too weak")
    for t in ("entry", "input", "sign"):
        if not count["control: " + t]:
            wrong.append(f"the control '{t}' was never made")
    for t in wrong[:20]:
        print("WRONG", t)
    print(f"{time.time() - start:.0f} s")
    print("ok" if not wrong else f"{len(wrong)} went wrong")
    return 1 if wrong else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
