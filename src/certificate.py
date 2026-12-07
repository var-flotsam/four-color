"""Explicit Kempe certificates for D-reducible configurations.

A certificate is a finite list of small facts that together show C'(K) is empty,
in the vertex-colouring language of lemma L001:

  E-lines   a ring colouring together with a colouring of the configuration that
            extends it (so the ring colouring is "good");
  K-steps   a ring colouring kappa, a split of the four colours into two pairs,
            and for EVERY non-crossing perfect matching m of the change edges of
            kappa one line: a set U of ring vertices that is a union of blocks
            of m, such that swapping the pair-colours on U gives a colouring that
            is already good. Then kappa is good.
  symmetry  if kappa is good and pi is a symmetry of the free completion, then
            the colouring pi(kappa) is good.

If every ring colouring ends up good, no nonempty consistent set avoids the
extendable colourings, i.e. the configuration is D-reducible.

generate() builds a certificate; verify() checks one from scratch and shares
no code with generate() beyond colouring normalisation; render() prints one
for people.
"""
from __future__ import annotations

from itertools import combinations

from .reducibility import canonical_colorings, noncrossing_matchings
from .rsst_format import Config

_CATALAN = [1, 1, 2, 5, 14, 42, 132, 429]


def canon(col) -> tuple[int, ...]:
    """Rename colours in order of first appearance: 0, 1, 2, 3."""
    m: dict[int, int] = {}
    return tuple(m.setdefault(c, len(m)) for c in col)


def split_pairs(col, s: int):
    """Split number s of a colouring: the pair containing colour 0 is {0, s + 1}."""
    p = {0, s + 1}
    return p, {0, 1, 2, 3} - p


def partner(colour: int, s: int) -> int:
    p, q = split_pairs(None, s)
    (other,) = (p if colour in p else q) - {colour}
    return other


def change_edges(col, s: int) -> list[int]:
    """Edges e_i = v_i v_{i+1} (indices mod r, 0-based) whose ends lie in different pairs."""
    p, _ = split_pairs(col, s)
    r = len(col)
    return [i for i in range(r) if (col[i] in p) != (col[(i + 1) % r] in p)]


def swap(col, s: int, U) -> tuple[int, ...]:
    return tuple(partner(c, s) if i in U else c for i, c in enumerate(col))


# --------------------------------------------------------------------------
# symmetries of the free completion
# --------------------------------------------------------------------------

def symmetries(c: Config) -> list[list[int]]:
    """Automorphisms of the free completion that map the ring to itself, as
    1-based vertex maps (entry 0 unused). Includes the identity."""
    n, r = c.n, c.r
    nb = [set(a) for a in c.adj]
    out = []
    for flip in (1, -1):
        for t in range(r):
            f = [0] * (n + 1)
            for i in range(r):
                f[i + 1] = (flip * i + t) % r + 1
            used = set()
            interior = list(range(r + 1, n + 1))

            def rec(k: int) -> bool:
                if k == len(interior):
                    return True
                v = interior[k]
                for w in interior:
                    if w in used or len(c.adj[w]) != len(c.adj[v]):
                        continue
                    if all((f[u] in nb[w]) == (u in nb[v])
                           for u in list(range(1, r + 1)) + interior[:k]):
                        f[v] = w
                        used.add(w)
                        if rec(k + 1):
                            return True
                        used.discard(w)
                f[v] = 0
                return False

            if rec(0):
                out.append(f[:])
    return out


def act(f: list[int], col) -> tuple[int, ...]:
    """Move a ring colouring by a symmetry: the colour at v goes to f(v)."""
    r = len(col)
    new = [0] * r
    for i in range(r):
        new[f[i + 1] - 1] = col[i]
    return canon(new)


# --------------------------------------------------------------------------
# blocks of a matching (used by generate)
# --------------------------------------------------------------------------

def _arcs(r: int, ch: list[int]) -> list[list[int]]:
    """Arc j (j >= 1) is the run of vertices after change edge j-1 up to change
    edge j; arc 0 runs from after the last change edge around to the first."""
    k2 = len(ch)
    arcs = []
    for j in range(k2):
        start = ch[j - 1] + 1
        end = ch[j]
        arc = []
        v = start % r
        while True:
            arc.append(v)
            if v == end:
                break
            v = (v + 1) % r
        arcs.append(arc)
    return arcs


def _blocks(k2: int, matching) -> list[list[int]]:
    parent = list(range(k2))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i, j in matching:
        for x, y in ((i + 1, j), (i, (j + 1) % k2)):
            parent[find(x)] = find(y)
    groups: dict[int, list[int]] = {}
    for a in range(k2):
        groups.setdefault(find(a), []).append(a)
    return list(groups.values())


# --------------------------------------------------------------------------
# generate
# --------------------------------------------------------------------------

def _extension(c: Config, ring_col) -> dict[int, int] | None:
    """A proper colouring of the configuration compatible with ring_col, or None."""
    n, r = c.n, c.r
    col = {i + 1: ring_col[i] for i in range(r)}
    order = list(range(r + 1, n + 1))

    def rec(k):
        if k == len(order):
            return True
        v = order[k]
        for x in range(4):
            if all(col.get(u) != x for u in c.adj[v]):
                col[v] = x
                if rec(k + 1):
                    return True
                del col[v]
        return False

    return {v: col[v] for v in order} if rec(0) else None


def generate(c: Config, use_symmetry: bool = True) -> dict | None:
    """Build a certificate, or return None if the configuration is not D-reducible."""
    r = c.r
    syms = symmetries(c) if use_symmetry else [list(range(c.n + 1))]
    allcols = canonical_colorings(r)
    good: dict[tuple, str] = {}
    cert = dict(index=c.index, name=c.name, ring=r, n=c.n,
                adj=[list(a) for a in c.adj], symmetries=syms, extendable=[], steps=[])
    for col in allcols:
        ext = _extension(c, col)
        if ext is not None:
            good[col] = f"E{len(cert['extendable']) + 1}"
            cert["extendable"].append(dict(ring=list(col), interior={str(v): x for v, x in ext.items()}))

    def witnesses(col, s):
        """For each matching: the smallest union of blocks whose swap is good. None if some matching has none."""
        ch = change_edges(col, s)
        k2 = len(ch)
        if k2 == 0:
            return None
        arcs = _arcs(r, ch)
        lines = []
        for m in noncrossing_matchings(k2 // 2):
            blocks = _blocks(k2, m)
            best = None
            for size in range(1, len(blocks)):
                for chosen in combinations(range(len(blocks)), size):
                    U = sorted(v for b in chosen for a in blocks[b] for v in arcs[a])
                    res = canon(swap(col, s, set(U)))
                    if res in good and (best is None or len(U) < len(best[0])):
                        best = (U, res)
                if best:
                    break
            if best is None:
                return None
            lines.append(dict(matching=[[ch[i], ch[j]] for i, j in m], swap=best[0], result=list(best[1])))
        return lines

    while len(good) < len(allcols):
        choice = None
        for col in allcols:
            if col in good:
                continue
            for s in range(3):
                k = len(change_edges(col, s)) // 2
                cost = _CATALAN[k]
                if choice is not None and cost >= choice[0]:
                    continue
                w = witnesses(col, s)
                if w is not None:
                    choice = (cost, col, s, w)
        if choice is None:
            return None
        _, col, s, w = choice
        label = f"K{len(cert['steps']) + 1}"
        images = []
        good[col] = label
        for si, f in enumerate(syms):
            img = act(f, col)
            if img not in good:
                good[img] = f"{label}~"
                images.append(dict(colouring=list(img), symmetry=si))
        cert["steps"].append(dict(colouring=list(col), split=s, lines=w, images=images))
    return cert


# --------------------------------------------------------------------------
# verify: an independent check of a certificate
# --------------------------------------------------------------------------

def _all_noncrossing(points: list[int]):
    """All non-crossing perfect matchings of the given points (in cyclic order),
    by brute force over all perfect matchings."""
    def matchings(pts):
        if not pts:
            yield []
            return
        a = pts[0]
        for i in range(1, len(pts)):
            for rest in matchings(pts[1:i] + pts[i + 1:]):
                yield [(a, pts[i])] + rest

    pos = {p: i for i, p in enumerate(points)}

    def crossing(x, y):
        a, b = sorted((pos[x[0]], pos[x[1]]))
        c, d = sorted((pos[y[0]], pos[y[1]]))
        return (a < c < b < d) or (c < a < d < b)

    for m in matchings(points):
        if not any(crossing(x, y) for x, y in combinations(m, 2)):
            yield frozenset(frozenset(p) for p in m)


def verify(cert: dict) -> list[str]:
    """Check a certificate from scratch. Returns a list of problems (empty = valid).

    Blocks are recomputed here straight from the definition: two arcs are in the
    same block exactly when no chord of the matching separates them."""
    bad: list[str] = []
    r, n, adj = cert["ring"], cert["n"], cert["adj"]
    nb = [set(a) for a in adj]
    edges = {(u, v) for u in range(1, n + 1) for v in adj[u]}

    # symmetries really are automorphisms mapping the ring to itself
    for si, f in enumerate(cert["symmetries"]):
        if sorted(f[1:]) != list(range(1, n + 1)) or any(f[i] > r for i in range(1, r + 1)):
            bad.append(f"symmetry {si} is not a permutation fixing the ring")
        elif any((f[u], f[v]) not in edges for u, v in edges):
            bad.append(f"symmetry {si} does not preserve adjacency")
    if bad:
        return bad          # nothing after this point can be trusted

    def proper_ring(col):
        return len(col) == r and all(col[i] != col[(i + 1) % r] for i in range(r)) and set(col) <= {0, 1, 2, 3}

    good: set[tuple] = set()
    for k, e in enumerate(cert["extendable"], start=1):
        col = {i + 1: e["ring"][i] for i in range(r)}
        col.update({int(v): x for v, x in e["interior"].items()})
        if len(col) != n or any(col[u] == col[v] for u, v in edges) or not proper_ring(e["ring"]):
            bad.append(f"E{k}: not a proper colouring of the free completion")
        good.add(canon(e["ring"]))

    for k, st in enumerate(cert["steps"], start=1):
        col, s = tuple(st["colouring"]), st["split"]
        if not proper_ring(col) or canon(col) != col:
            bad.append(f"K{k}: colouring is not a canonical proper ring colouring")
            continue
        P = {0, s + 1}
        side = [c in P for c in col]
        ch = [i for i in range(r) if side[i] != side[(i + 1) % r]]
        if not ch:
            bad.append(f"K{k}: split has no change edges")
            continue
        expected = set(_all_noncrossing(ch))
        listed = [frozenset(frozenset(p) for p in ln["matching"]) for ln in st["lines"]]
        if set(listed) != expected or len(listed) != len(expected):
            bad.append(f"K{k}: the lines do not list every non-crossing matching exactly once")
        chset = set(ch)
        # arcs: v and v+1 are in the same arc unless the edge between them is a change edge
        arc_of = {}
        a_id, v = 0, (ch[0] + 1) % r
        for _ in range(r):
            arc_of[v] = a_id
            if v in chset:
                a_id += 1
            v = (v + 1) % r
        for ln in st["lines"]:
            U = set(ln["swap"])
            if not U or len(U) == r:
                bad.append(f"K{k}: swap set is empty or everything")
                continue
            if any(arc_of[x] == arc_of[y] for x in U for y in range(r) if y not in U):
                bad.append(f"K{k}: swap set {sorted(U)} cuts an arc")
                continue
            # A chord with ends e < f has the vertices e+1..f on one side and the
            # rest on the other. Two vertices are in the same block exactly when
            # no chord separates them. So U is a union of blocks exactly when
            # every vertex in U is separated from every vertex outside U.
            sides = []
            for pq in ln["matching"]:
                e, f = sorted(pq)
                sides.append(set(range(e + 1, f + 1)))
            if any(not any((x in sd) != (y in sd) for sd in sides)
                   for x in U for y in range(r) if y not in U):
                bad.append(f"K{k}: swap set {sorted(U)} is not a union of blocks")
            other = {0: s + 1, s + 1: 0}
            q = sorted({0, 1, 2, 3} - P)
            other.update({q[0]: q[1], q[1]: q[0]})
            res = canon(tuple(other[c] if i in U else c for i, c in enumerate(col)))
            if list(res) != list(ln["result"]):
                bad.append(f"K{k}: stated result is wrong")
            if res not in good:
                bad.append(f"K{k}: result {res} is not yet known to be good")
        good.add(col)
        for im in st["images"]:
            f = cert["symmetries"][im["symmetry"]]
            new = [0] * r
            for i in range(r):
                new[f[i + 1] - 1] = col[i]
            if canon(new) != tuple(im["colouring"]):
                bad.append(f"K{k}: symmetric image is wrong")
            good.add(tuple(im["colouring"]))

    missing = [c for c in canonical_colorings(r) if c not in good]
    if missing:
        bad.append(f"{len(missing)} ring colourings are never shown good, e.g. {missing[0]}")
    return bad


# --------------------------------------------------------------------------
# render for people
# --------------------------------------------------------------------------

def word(col) -> str:
    return "".join(str(c + 1) for c in col)


def render(cert: dict) -> str:
    r = cert["ring"]
    label: dict[tuple, str] = {}
    out = []
    out.append("| Label | Ring v1…v%d | Configuration |" % r)
    out.append("|---|---|---|")
    for k, e in enumerate(cert["extendable"], start=1):
        label[tuple(e["ring"])] = f"E{k}"
        inner = ", ".join(f"u{int(v) - r}={x + 1}" for v, x in sorted(e["interior"].items(), key=lambda t: int(t[0])))
        out.append(f"| E{k} | {word(e['ring'])} | {inner} |")
    ext_table = "\n".join(out)

    out = []
    for k, st in enumerate(cert["steps"], start=1):
        col, s = tuple(st["colouring"]), st["split"]
        label[col] = f"K{k}"
        P = sorted({0, s + 1})
        Q = sorted({0, 1, 2, 3} - set(P))
        out.append(f"**K{k}. {word(col)}**, split {{{P[0] + 1},{P[1] + 1}}} | {{{Q[0] + 1},{Q[1] + 1}}}.")
        out.append("")
        out.append("| Pattern (pairs of change edges) | Swap at | Result | Known from |")
        out.append("|---|---|---|---|")
        for ln in st["lines"]:
            pat = ", ".join(f"e{a + 1}–e{b + 1}" for a, b in sorted(map(sorted, ln["matching"])))
            sw = ", ".join(f"v{v + 1}" for v in ln["swap"])
            res = tuple(ln["result"])
            out.append(f"| {pat} | {sw} | {word(res)} | {label[res]} |")
        out.append("")
        for im in st["images"]:
            img = tuple(im["colouring"])
            label[img] = f"K{k}·σ{im['symmetry']}"
            out.append(f"By symmetry σ{im['symmetry']}: **{word(img)}** is good.")
        if st["images"]:
            out.append("")
    return ext_table, "\n".join(out)


def n_lines(cert: dict) -> int:
    return sum(len(st["lines"]) for st in cert["steps"])


def render_symmetries(cert: dict) -> str:
    """One line per non-identity symmetry: where each vertex goes."""
    r, n = cert["ring"], cert["n"]

    def name(x):
        return f"v{x}" if x <= r else f"u{x - r}"
    rows = []
    for si, f in enumerate(cert["symmetries"]):
        if si == 0:
            continue
        moved = ", ".join(f"{name(x)}→{name(f[x])}" for x in range(1, n + 1) if f[x] != x)
        rows.append(f"- σ{si}: {moved}")
    return "\n".join(rows) if rows else "- (none besides the identity)"
