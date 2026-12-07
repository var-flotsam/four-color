"""Stage 2: structural features of the 633 configurations.

Usage:  python -m src.stage2_features

Writes results/stage2_features.csv (one row per configuration) and
results/stage2_containment.csv (pairs K, L where K appears in L).

Terms
-----
interior    the vertices of the configuration itself (not the ring)
gamma(v)    the degree v must have in the triangulation = its degree in the
            free completion
shape       the interior plane graph, ignoring the degrees gamma
"""
from __future__ import annotations

import csv
from collections import Counter, deque
from pathlib import Path

from .reducibility import finite_triangles
from .rsst_format import Config, parse

RES = Path(__file__).resolve().parent.parent / "results"


# --------------------------------------------------------------------------
# canonical forms of plane graphs given by rotation systems
# --------------------------------------------------------------------------

def _canonical(rot: dict[int, list], keep) -> tuple:
    """Canonical code of a connected plane graph, up to rotation and reflection.

    rot[v] is the cyclic list of neighbours of v; entries for which keep(x) is
    false are placeholders (they are recorded as -1 but not visited).
    """
    best = None
    verts = list(rot)
    for mirror in (False, True):
        R = {v: (list(reversed(rot[v])) if mirror else rot[v]) for v in verts}
        for v0 in verts:
            for start in range(len(R[v0])):
                if not keep(R[v0][start]):
                    continue
                label = {v0: 0}
                entry = {v0: start}
                order = [v0]
                code = []
                for v in order:                     # grows while we iterate
                    d = len(R[v])
                    row = []
                    for i in range(d):
                        x = R[v][(entry[v] + i) % d]
                        if not keep(x):
                            row.append(-1)
                            continue
                        if x not in label:
                            label[x] = len(label)
                            entry[x] = R[x].index(v)
                            order.append(x)
                        row.append(label[x])
                    code.append(tuple(row))
                code = tuple(code)
                if best is None or code < best:
                    best = code
    return best


def config_code(c: Config) -> tuple:
    """Canonical code of the configuration, including degrees and where the ring sits."""
    rot = {v: c.adj[v] for v in range(c.r + 1, c.n + 1)}
    return _canonical(rot, lambda x: x > c.r)


def shape_code(c: Config) -> tuple:
    """Canonical code of the interior plane graph, ignoring degrees."""
    rot = {v: [x for x in c.adj[v] if x > c.r] for v in range(c.r + 1, c.n + 1)}
    if len(rot) == 1:
        return ((),)
    return _canonical(rot, lambda x: True)


# --------------------------------------------------------------------------
# does K appear in L?
# --------------------------------------------------------------------------

def appears_in(K: Config, L: Config) -> bool:
    """RSST's relation: G(K) is an induced subgraph of G(L), every finite region
    of K is a region of L, and the degrees gamma agree. Reflections allowed.

    Around each vertex v of K the free completion fixes the cyclic pattern of
    K-neighbours and ring neighbours, so K appears in L exactly when there is an
    injective map f into the interior of L that carries the rotation at v onto
    the rotation at f(v), with ring positions landing outside the image of f.
    """
    kv = list(range(K.r + 1, K.n + 1))
    if len(kv) > L.n - L.r:
        return False
    need = Counter(len(K.adj[v]) for v in kv)
    have = Counter(len(L.adj[w]) for w in range(L.r + 1, L.n + 1))
    if any(have[d] < k for d, k in need.items()):
        return False
    v0 = kv[0]
    g0 = len(K.adj[v0])
    for w0 in range(L.r + 1, L.n + 1):
        if len(L.adj[w0]) != g0:
            continue
        for s in (1, -1):
            for o0 in range(g0):
                f = {v0: w0}
                off = {v0: o0}
                used = {w0}
                queue = deque([v0])
                ok = True
                while queue and ok:
                    v = queue.popleft()
                    w, o, g = f[v], off[v], len(K.adj[v])
                    for i, u in enumerate(K.adj[v]):
                        if u <= K.r:
                            continue
                        x = L.adj[w][(o + s * i) % g]
                        if x <= L.r or len(L.adj[x]) != len(K.adj[u]):
                            ok = False
                            break
                        gu = len(K.adj[u])
                        ou = (L.adj[x].index(w) - s * K.adj[u].index(v)) % gu
                        if u in f:
                            if f[u] != x or off[u] != ou:
                                ok = False
                                break
                        else:
                            if x in used:
                                ok = False
                                break
                            f[u], off[u] = x, ou
                            used.add(x)
                            queue.append(u)
                if not ok:
                    continue
                # ring positions of K must not land on images of K-vertices
                clash = False
                for v in kv:
                    w, o, g = f[v], off[v], len(K.adj[v])
                    for i, u in enumerate(K.adj[v]):
                        if u <= K.r and L.adj[w][(o + s * i) % g] in used:
                            clash = True
                            break
                    if clash:
                        break
                if not clash:
                    return True
    return False


# --------------------------------------------------------------------------
# features
# --------------------------------------------------------------------------

def features(c: Config) -> dict:
    r, n = c.r, c.n
    inter = list(range(r + 1, n + 1))
    gam = {v: len(c.adj[v]) for v in inter}
    iadj = {v: [x for x in c.adj[v] if x > r] for v in inter}
    m = len(inter)
    iedges = sum(len(a) for a in iadj.values()) // 2
    hidden = [v for v in inter if all(x > r for x in c.adj[v])]      # not adjacent to the ring

    def dist_from(s):
        d = {s: 0}
        q = deque([s])
        while q:
            v = q.popleft()
            for x in iadj[v]:
                if x not in d:
                    d[x] = d[v] + 1
                    q.append(x)
        return d
    diam = max(max(dist_from(v).values()) for v in inter)

    def connected_without(v):
        rest = [x for x in inter if x != v]
        if not rest:
            return True
        seen = {rest[0]}
        q = deque([rest[0]])
        while q:
            y = q.popleft()
            for x in iadj[y]:
                if x != v and x not in seen:
                    seen.add(x)
                    q.append(x)
        return len(seen) == len(rest)
    cuts = [v for v in inter if not connected_without(v)]

    # contract description
    kinds = []
    for x, y in c.contract:
        if x > r and y > r:
            kinds.append("II:" + "-".join(map(str, sorted((gam[x], gam[y])))))
        else:
            v = x if x > r else y
            kinds.append(f"RI:{gam[v]}")
    touched = Counter(v for e in c.contract for v in e)
    if not c.contract:
        xshape = ""
    elif len(c.contract) == 1:
        xshape = "edge"
    elif max(touched.values()) == len(c.contract):
        xshape = "star"
    elif max(touched.values()) == 1:
        xshape = "matching"
    else:
        xshape = "other"

    degs = sorted(gam.values(), reverse=True)
    return dict(index=c.index, name=c.name, ring=r, interior=m, interior_edges=iedges,
                degrees=" ".join(map(str, degs)),
                n5=degs.count(5), n6=degs.count(6), n7=degs.count(7),
                n8plus=sum(d >= 8 for d in degs), max_degree=degs[0],
                hidden=len(hidden), hidden_degrees=" ".join(str(gam[v]) for v in hidden),
                diameter=diam, cut_vertices=len(cuts),
                heesch_margin=m - (1.5 * r - 6),      # > 0: "likely reducible" by Heesch's rule of thumb
                kind="D" if not c.contract else "C",
                contract_size=len(c.contract), contract_edges=" ".join(sorted(kinds)),
                contract_shape=xshape)


def main() -> None:
    cfgs = parse()
    rows = [features(c) for c in cfgs]

    ccode = [config_code(c) for c in cfgs]
    scode = [shape_code(c) for c in cfgs]
    shape_ids = {s: i + 1 for i, s in enumerate(dict.fromkeys(scode))}
    first_with = {}
    for row, cc, sc in zip(rows, ccode, scode):
        row["shape_id"] = shape_ids[sc]
        row["duplicate_of"] = first_with.get(cc, "")
        first_with.setdefault(cc, row["index"])

    pairs = []
    for K in cfgs:
        for L in cfgs:
            if K.index != L.index and ccode[K.index - 1] != ccode[L.index - 1] and appears_in(K, L):
                pairs.append((K.index, L.index))
    contains = Counter(L for _, L in pairs)
    for row in rows:
        row["contains_other"] = contains.get(row["index"], 0)

    RES.mkdir(exist_ok=True)
    with (RES / "stage2_features.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with (RES / "stage2_containment.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["smaller", "larger"])
        w.writerows(pairs)

    print(f"{len(rows)} configurations, {len(shape_ids)} shapes, "
          f"{sum(bool(r['duplicate_of']) for r in rows)} duplicates, "
          f"{len(pairs)} containment pairs ({len(contains)} configurations contain another)")


if __name__ == "__main__":
    main()
