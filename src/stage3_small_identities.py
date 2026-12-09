"""Stage 3: the smallest identity certificates we can find.

Usage:  python -m src.stage3_small_identities [max_ring]

Setting: lemmas/L004-counting-relations.md. A certificate is an integer vector
y on ring colourings with B^T y = 0, y >= 0 on colourings that do not extend
into the configuration K, and y >= 1 on a *target* set. The target depends on
the smaller graph ("reducer") that replaces K:

  alone     nothing replaces K; target = every colouring that does not extend.
  contract  an RSST contract X (collapse the edges of X inside K); target =
            the non-extending colourings that extend with X collapsed.
  merge     delete K and merge ring vertices according to a non-crossing
            partition tau; target = the non-extending colourings that are
            constant on the blocks of tau. Only partitions that pass
            `partition_is_safe` are used (L004, Theorem B(c) and Lemma C).

For every reducer that admits a certificate at all, a mixed-integer programme
looks for one with the fewest non-zero entries, with entries bounded by MAX_ENTRY
in absolute value. Results are exact: every certificate passes
counting.check_certificate. "Fewest" is as far as the solver got within the
time limit; the column `optimal` says whether it proved optimality.

Size of a certificate, as a person would check it:
  nonzero    entries of y that are not 0
  witnesses  colourings for which an extension into K has to be exhibited:
             those with y < 0, and those the reducer allows that extend into K
  sums       partitions sigma for which the sum is not trivially empty
  terms      total number of terms in those sums

Writes results/stage3_small_identities.csv (best certificate per configuration
and kind of reducer) and results/stage3_small_identities.json (the vectors).

Second mode:  python -m src.stage3_small_identities deep RING [seconds] [top]
spends longer (default 240 s per reducer, the `top` = 12 most promising reducers
of each kind) on the configurations of one ring size, replaces a stored
certificate when it finds one with fewer non-zero entries, and records the
solver's lower bound for the reducer of the best certificate (`lower_bound`:
no certificate for that reducer with entries up to the bound on entries has
fewer non-zero entries; a floating-point statement by the solver).

Third mode:  python -m src.stage3_small_identities adopt FILE.json
takes certificates from another file of the same format (for instance one kept
from an earlier run: the searches are cut off by time limits, so two runs need
not find the same certificates) and keeps each one that passes the full check
and has fewer non-zero entries than the stored one.

Every stored certificate is re-checked independently by
`python -m src.check_small_identities`.
"""
from __future__ import annotations

import csv
import json
import sys
import time
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .counting import check_certificate, proper_noncrossing, relation_matrix
from .reducibility import CACHE, canonical_colorings, contract_extends, contract_problems
from .rsst_format import Config, parse
from .stage3_grouping import rounds_for_ring

RES = Path(__file__).resolve().parent.parent / "results"
MAX_ENTRY = 12
CONTRACT_SIZE = {6: 4, 7: 4, 8: 3, 9: 2, 10: 1}      # largest contract tried, by ring size
MILP_SECONDS = {6: 60, 7: 60, 8: 60, 9: 120, 10: 120}


# --------------------------------------------------------------------------
# when is it safe to merge ring vertices?   (Lemma C of L004)
# --------------------------------------------------------------------------
#
# T is an internally 6-connected triangulation in which K appears, S the free
# completion, phi the projection of S into T. phi is the identity on K and may
# send two ring vertices to the same vertex of T. Vertices are 1-based: 1..r is
# the ring, r+1..n is K.

def _adj(c: Config):
    return {v: set(c.adj[v]) for v in range(1, c.n + 1)}


def surely_distinct_simple(c: Config, y: int, z: int) -> bool:
    """Ring vertices y != z with phi(y) != phi(z) for the simplest reasons: they
    are neighbours in S (T has no loop) or have a common neighbour in K (the two
    edges at that neighbour go to different edges of T, and T has no parallel edges)."""
    adj = _adj(c)
    return z in adj[y] or any(x > c.r for x in adj[y] & adj[z])


def _sides(c: Config, path):
    """The vertices of S off the path, split by side. The path runs between two
    ring vertices through K. None if some piece touches neither ring arc."""
    adj, r = _adj(c), c.r
    u, w = path[0], path[-1]
    lo, hi = sorted((u, w))
    arc_a = set(range(lo + 1, hi))
    arc_b = set(range(1, r + 1)) - arc_a - {u, w}
    on, seen, a_side, b_side = set(path), set(), set(), set()
    for s in range(1, c.n + 1):
        if s in on or s in seen:
            continue
        comp, stack = {s}, [s]
        while stack:
            x = stack.pop()
            for z in adj[x]:
                if z not in on and z not in comp:
                    comp.add(z)
                    stack.append(z)
        seen |= comp
        in_a, in_b = bool(comp & arc_a), bool(comp & arc_b)
        if in_a == in_b:
            return None
        (a_side if in_a else b_side).update(comp)
    return a_side, b_side


def _paths_through_K(c: Config, u: int, w: int, longest: int):
    """Paths u, x1, ..., w in S whose inner vertices are all in K, with at most `longest` edges."""
    adj, r = _adj(c), c.r

    def grow(path):
        for z in adj[path[-1]]:
            if z == w and len(path) >= 2:
                yield path + [w]
            elif z > r and z not in path and len(path) < longest:
                yield from grow(path + [z])

    yield from grow([u])


def separated(c: Config, u: int, w: int, closed: bool) -> bool:
    return separation(c, u, w, closed) is not None


def separation(c: Config, u: int, w: int, closed: bool):
    """The first piece of evidence found by `separations` (shortest path first), or None."""
    return next(separations(c, u, w, closed), None)


def separations(c: Config, u: int, w: int, closed: bool):
    """Is there a path P = u, x1, ..., x_{d-1}, w through K that would give a short
    circuit of T?

    closed=False: the circuit is phi(P) plus an edge of T from phi(u) to phi(w),
                  of length d + 1. True means: phi(u), phi(w) are not distinct
                  and adjacent.
    closed=True:  the circuit is phi(P) with phi(u) = phi(w), of length d.
                  True means: phi(u) != phi(w).

    A circuit of length at most 4 is short if it has a vertex of T strictly on
    each side, one of length 5 if it has two on each side. Counted on a side:
    the vertices of K there, and the ring vertices y there that are neighbours
    of an inner vertex of P and for which phi(y) is surely different from phi(u)
    and phi(w); at most two of these, and two only if they are surely different
    from each other.

    "Surely different" is `surely_distinct_simple` when closed=True and
    `surely_distinct` (which calls this function with closed=True) when
    closed=False, so there is no circular reasoning.

    Yields the evidence for every such path: the path and, for each side, the
    vertices of K there and the ring vertices that were counted."""
    adj, r = _adj(c), c.r
    for path in sorted(_paths_through_K(c, u, w, 5 if closed else 4), key=len):
        length = len(path) - 1 if closed else len(path)
        if length < 3:
            continue
        sd = _sides(c, path)
        if sd is None:
            continue
        need = 1 if length <= 4 else 2
        inner = path[1:-1]
        ok = True
        evidence = []
        for side in sd:
            count = sum(1 for v in side if v > r)
            if closed:      # phi(u) = phi(w), so being different from one of them is enough
                off = [v for v in side if v <= r and any(v in adj[x] for x in inner)
                       and (surely_distinct_simple(c, v, u) or surely_distinct_simple(c, v, w))]
            else:
                off = [v for v in side if v <= r and any(v in adj[x] for x in inner)
                       and surely_distinct(c, v, u) and surely_distinct(c, v, w)]
            pair = next((ab for ab in combinations(off, 2) if surely_distinct_simple(c, *ab)), None)
            if off:
                count += 2 if pair else 1
            ok = ok and count >= need
            evidence.append(dict(K=sorted(v for v in side if v > r), ring=list(pair or off[:1]), count=count,
                                 candidates=sorted(off)))
        if ok:
            yield dict(path=path, length=length, need=need, sides=evidence)


def surely_distinct(c: Config, u: int, w: int) -> bool:
    return surely_distinct_simple(c, u, w) or separated(c, u, w, closed=True)


def merge_is_safe(c: Config, u: int, w: int) -> bool:
    """Ring vertices u, w: phi(u) and phi(w) are not distinct vertices joined by an edge of T."""
    return w not in c.adj[u] and separated(c, u, w, closed=False)


def partition_is_safe(c: Config, tau) -> bool:
    """tau (blocks of 0-based ring positions) is safe in the sense of L004, Theorem B(c):
    merging phi(ring vertices) block by block creates no loop. Sufficient: pairs in one
    block pass merge_is_safe, and pairs in different merged blocks are surely distinct."""
    big = [[v + 1 for v in b] for b in tau if len(b) > 1]
    if not big:
        return False
    for b in big:
        if not all(merge_is_safe(c, u, w) for u, w in combinations(b, 2)):
            return False
    for b1, b2 in combinations(big, 2):
        if not all(surely_distinct(c, u, w) for u in b1 for w in b2):
            return False
    return True


def safe_merges(c: Config):
    """The partitions in NCP(r) that pass partition_is_safe."""
    for j, tau in enumerate(proper_noncrossing(c.r)):
        if partition_is_safe(c, tau):
            yield j, tau


# --------------------------------------------------------------------------
# optimisation
# --------------------------------------------------------------------------

def lp_size(B, ext, target):
    """Smallest sum of |y| over real certificates, or None if there is none."""
    from scipy.optimize import linprog
    nonfree = np.flatnonzero(~ext)
    fr = np.flatnonzero(ext)
    A = np.hstack([B[nonfree].T, B[fr].T, -B[fr].T]).astype(float)
    lb = np.concatenate([target[nonfree].astype(float), np.zeros(2 * len(fr))])
    res = linprog(np.ones(A.shape[1]), A_eq=A, b_eq=np.zeros(B.shape[1]),
                  bounds=[(v, None) for v in lb], method="highs")
    return res.fun if res.status == 0 else None


def fewest_nonzero(B, ext, target, seconds: float, max_entry: int = MAX_ENTRY, with_bound: bool = False):
    """Integer certificate with few non-zero entries, entries within max_entry.
    Returns (y, proved optimal) or (None, False); with_bound adds the solver's
    lower bound on the number of non-zero entries."""
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import csr_matrix, eye, hstack, vstack
    N, S = B.shape
    M = max_entry
    Bt = csr_matrix(B.T.astype(float))
    Z = csr_matrix((S, N))
    I = eye(N, format="csr")
    cons = [LinearConstraint(hstack([Bt, Z]), 0, 0),
            LinearConstraint(hstack([I, -M * I]), -np.inf, 0),      # y <= M z
            LinearConstraint(hstack([I, M * I]), 0, np.inf)]        # y >= -M z
    lo = np.where(ext, -M, np.where(target, 1, 0)).astype(float)
    res = milp(np.concatenate([np.zeros(N), np.ones(N)]), constraints=cons,
               integrality=np.ones(2 * N),
               bounds=Bounds(np.concatenate([lo, target.astype(float)]),
                             np.concatenate([np.full(N, float(M)), np.ones(N)])),
               options={"time_limit": seconds})
    bound = getattr(res, "mip_dual_bound", None)
    bound = int(np.ceil(bound - 1e-6)) if bound is not None and np.isfinite(bound) else None
    y, opt = None, False
    if res.x is not None:
        y = np.array([int(round(v)) for v in res.x[:N]], dtype=object)
        opt = res.status == 0
        if not check_certificate(B, ext, target, y):
            y, opt = None, False
    return (y, opt, bound) if with_bound else (y, opt)


def measure(B, ext, allowed, y):
    nz = np.array([int(v) != 0 for v in y])
    neg = np.array([int(v) < 0 for v in y])
    used = B[nz].sum(axis=0) > 0
    return dict(nonzero=int(nz.sum()), largest=max(abs(int(v)) for v in y),
                witnesses=int((neg | (allowed & ext)).sum()),
                sums=int(used.sum()), terms=int(B[nz].sum()))


def reducers(c: Config, ext):
    """(kind, description, allowed colourings) for every reducer tried.
    `allowed` = ring colourings the reducer permits; target = allowed and not ext."""
    r = c.r
    cols = canonical_colorings(r)
    B = relation_matrix(r)
    yield "alone", "", np.ones(len(cols), dtype=bool)
    for j, tau in safe_merges(c):
        yield "merge", " ".join("~".join(str(v + 1) for v in b) for b in tau if len(b) > 1), B[:, j].astype(bool)
    edges = sorted({(min(i, v), max(i, v)) for i in range(1, c.n + 1) for v in c.adj[i]
                    if not (i <= r and v <= r)})
    for size in range(1, CONTRACT_SIZE.get(r, 0) + 1):
        for X in combinations(edges, size):
            if contract_problems(c.n, r, c.adj, list(X)):
                continue
            allowed = np.array([contract_extends(c.n, r, c.adj, list(X), k) is True for k in cols])
            yield "contract", str(list(X)), allowed


def _one(index: int):
    c = parse()[index - 1]
    r = c.r
    B = relation_matrix(r)
    rnd = np.load(CACHE / f"rounds_r{r}.npz")[str(index)]
    ext = rnd == 0
    t0 = time.time()
    feasible: dict[str, list] = {}
    tried = {"alone": 0, "merge": 0, "contract": 0}
    outright = []
    for kind, desc, allowed in reducers(c, ext):
        tried[kind] += 1
        target = allowed & ~ext
        if not target.any():
            outright.append((kind, desc))
            continue
        size = lp_size(B, ext, target)
        if size is not None:
            feasible.setdefault(kind, []).append((size, desc, allowed))
    rows = []
    for kind, desc in outright:
        rows.append(dict(index=index, ring=r, kind=kind, reducer=desc, reducers_tried=tried[kind],
                         with_certificate="", nonzero=0, largest=0, witnesses="", sums=0, terms=0,
                         optimal=True, y=None, note="every colouring the reducer allows extends into K"))
    for kind, lst in feasible.items():
        lst.sort(key=lambda z: z[0])
        best = None
        budget = MILP_SECONDS.get(r, 60)
        # the reducers with the smallest real certificates are the most promising
        for size, desc, allowed in lst[:6]:
            y, opt = fewest_nonzero(B, ext, allowed & ~ext, budget)
            if y is None:
                continue
            m = measure(B, ext, allowed, y)
            if best is None or (m["nonzero"], m["terms"]) < (best["nonzero"], best["terms"]):
                best = dict(index=index, ring=r, kind=kind, reducer=desc, reducers_tried=tried[kind],
                            with_certificate=len(lst), **m, optimal=opt,
                            y=[int(v) for v in y], note="")
        if best is None:
            best = dict(index=index, ring=r, kind=kind, reducer=lst[0][1], reducers_tried=tried[kind],
                        with_certificate=len(lst), nonzero="", largest="", witnesses="", sums="", terms="",
                        optimal=False, y=None,
                        note=f"a real certificate exists but none with entries up to {MAX_ENTRY} was found")
        rows.append(best)
    if not rows:
        rows.append(dict(index=index, ring=r, kind="none", reducer="", reducers_tried=sum(tried.values()),
                         with_certificate=0, nonzero="", largest="", witnesses="", sums="", terms="",
                         optimal="", y=None, note="no reducer tried admits a certificate"))
    for row in rows:
        row["seconds"] = round(time.time() - t0)
    return rows


def _feasible(index: int):
    """The reducers of each kind that admit a real certificate, most promising first."""
    c = parse()[index - 1]
    B = relation_matrix(c.r)
    ext = np.load(CACHE / f"rounds_r{c.r}.npz")[str(index)] == 0
    out: dict[str, list] = {}
    for kind, desc, allowed in reducers(c, ext):
        target = allowed & ~ext
        if target.any():
            size = lp_size(B, ext, target)
            if size is not None:
                out.setdefault(kind, []).append((size, desc))
    return index, {k: [d for _, d in sorted(v)] for k, v in out.items()}


def _deep_job(job):
    from .check_small_identities import allowed_set
    index, kind, desc, seconds, max_entry = job
    c = parse()[index - 1]
    B = relation_matrix(c.r)
    ext = np.load(CACHE / f"rounds_r{c.r}.npz")[str(index)] == 0
    allowed = allowed_set(c, kind, desc)
    y, opt, bound = fewest_nonzero(B, ext, allowed & ~ext, seconds, max_entry, with_bound=True)
    if y is None:
        return dict(index=index, kind=kind, reducer=desc, y=None, optimal=False, lower_bound=bound)
    return dict(index=index, kind=kind, reducer=desc, y=[int(v) for v in y], optimal=opt,
                lower_bound=bound, **measure(B, ext, allowed, y))


def adopt(other: str) -> None:
    from .check_small_identities import check_one
    path_csv, path_json = RES / "stage3_small_identities.csv", RES / "stage3_small_identities.json"
    with path_csv.open(newline="") as f:
        rows = list(csv.DictReader(f))
    vectors = json.loads(path_json.read_text())
    cfgs = parse()
    for key, item in json.loads(Path(other).read_text()).items():
        index, kind = key.split(":")
        d = check_one(cfgs[int(index) - 1], kind, item["reducer"], item["y"])      # raises if not valid
        row = next(rw for rw in rows if rw["index"] == index and rw["kind"] == kind)
        if row["nonzero"] and int(row["nonzero"]) <= d["nonzero"]:
            continue
        print(f"configuration {index} {kind}: {row['nonzero'] or None} -> {d['nonzero']} non-zero with {item['reducer']}")
        vectors[key] = dict(reducer=item["reducer"], y=[int(v) for v in item["y"]])
        row.update(reducer=item["reducer"], nonzero=d["nonzero"], largest=d["largest"],
                   witnesses=len(d["witnesses"]), sums=d["sums"], terms=d["terms"], optimal=False,
                   lower_bound="", note="")
    path_json.write_text(json.dumps(vectors))
    with path_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def deep(ring: int, seconds: float = 240, top: int = 12, kinds: str = "alone,merge,contract") -> None:
    t0 = time.time()
    path_csv, path_json = RES / "stage3_small_identities.csv", RES / "stage3_small_identities.json"
    with path_csv.open(newline="") as f:
        rows = list(csv.DictReader(f))
    vectors = json.loads(path_json.read_text())
    indices = [c.index for c in parse() if c.r == ring]
    with Pool() as pool:
        feas = dict(pool.map(_feasible, indices, chunksize=1))
        jobs = [(i, kind, desc, seconds, MAX_ENTRY if len(lst) > 1 else 4 * MAX_ENTRY)
                for i in indices for kind, lst in feas[i].items() if kind in kinds.split(",")
                for desc in lst[:top]]
        print(f"{len(jobs)} searches of up to {seconds:.0f}s", flush=True)
        results = pool.map(_deep_job, jobs, chunksize=1)
    for row in rows:
        row.setdefault("lower_bound", "")
    for i in indices:
        for kind in feas[i]:
            if kind not in kinds.split(","):
                continue
            found = [d for d in results if d["index"] == i and d["kind"] == kind and d["y"]]
            if not found:
                continue
            best = min(found, key=lambda d: (d["nonzero"], d["terms"]))
            row = next(rw for rw in rows if int(rw["index"]) == i and rw["kind"] == kind)
            old = int(row["nonzero"]) if row["nonzero"] else None
            if old is not None and old <= best["nonzero"]:
                # the stored certificate stays; keep what was learned about its own reducer
                mine = [d for d in found if d["reducer"] == row["reducer"]]
                if mine and mine[0]["nonzero"] == old:
                    row.update(optimal=mine[0]["optimal"], lower_bound=mine[0]["lower_bound"])
                print(f"configuration {i} {kind}: stays at {old} non-zero (this run: {best['nonzero']})")
                continue
            vectors[f"{i}:{kind}"] = dict(reducer=best["reducer"], y=best["y"])
            row.update({k: best[k] for k in ("reducer", "nonzero", "largest", "witnesses", "sums", "terms",
                                             "optimal", "lower_bound")}, note="")
            print(f"configuration {i} {kind}: {old} -> {best['nonzero']} non-zero "
                  f"(lower bound {best['lower_bound']}, optimal {best['optimal']}) with {best['reducer']}")
    path_json.write_text(json.dumps(vectors))
    with path_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"total time {time.time() - t0:.0f}s")


def main(max_ring: int = 8) -> None:
    t0 = time.time()
    cfgs = [c for c in parse() if c.r <= max_ring]
    for r in sorted({c.r for c in cfgs}):
        rounds_for_ring(r)
    with Pool() as pool:
        out = pool.map(_one, sorted((c.index for c in cfgs), reverse=True), chunksize=1)
    rows = sorted((row for rows in out for row in rows), key=lambda d: (d["index"], d["kind"]))
    vectors = {f'{d["index"]}:{d["kind"]}': dict(reducer=d["reducer"], y=d["y"]) for d in rows if d["y"]}
    (RES / "stage3_small_identities.json").write_text(json.dumps(vectors))
    fields = [k for k in rows[0] if k != "y"]
    with (RES / "stage3_small_identities.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows({k: d[k] for k in fields} for d in rows)
    print(f"{'config':>6} {'ring':>4} {'kind':>9} {'tried':>6} {'work':>5} {'nonzero':>8} {'largest':>8} "
          f"{'witnesses':>10} {'sums':>5} {'terms':>6} {'optimal':>8}  reducer / note")
    for d in rows:
        print(f"{d['index']:>6} {d['ring']:>4} {d['kind']:>9} {d['reducers_tried']:>6} {str(d['with_certificate']):>5} "
              f"{str(d['nonzero']):>8} {str(d['largest']):>8} {str(d['witnesses']):>10} {str(d['sums']):>5} "
              f"{str(d['terms']):>6} {str(d['optimal']):>8}  {d['reducer']} {d['note']}")
    print(f"total time {time.time() - t0:.0f}s")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "deep":
        deep(int(sys.argv[2]), *(int(v) for v in sys.argv[3:5]), *sys.argv[5:6])
    elif len(sys.argv) > 1 and sys.argv[1] == "adopt":
        adopt(sys.argv[2])
    else:
        main(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
