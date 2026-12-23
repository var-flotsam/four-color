"""Stage 3: the `vertex` route of src.stage3_merge_survey over every maximal safe
merge of a configuration, instead of the first merge the survey lists.

Usage:  python -m src.stage3_vertex_merges list RING [configurations ...]
        python -m src.stage3_vertex_merges run RING SECONDS KEEP [configurations ...] [max=N] [milp=always] [only=FILE]
        python -m src.stage3_vertex_merges lattice RING KEEP [configurations ...] [max=N] [only=FILE] [points=N]
        python -m src.stage3_vertex_merges write RING KEEP [KEEP ...]
        python -m src.stage3_vertex_merges check RING

Setting: lemmas/L004-counting-relations.md, Theorem B(c), and the docstrings of
src.stage3_merge_survey (`vertex`) and src.stage3_small_identities. Nothing in
those modules is changed; this module calls `find_certificate`, `measure`,
`safe_partitions`, `check_one` and repeats the model of `fewest_nonzero` so
that the solver's status is kept.

Which merges. For a configuration with an exact set Z stored in
results/exact_z_r{RING}/ (src.stage3_exact_z), a safe merge "has a
certificate" if every non-extending colouring constant on its blocks lies in
Z; it is maximal if no other such merge is coarser. This is the count
`maximal_with_certificate` of results/stage3_exact_z_r{RING}.csv, made the
same way (`merges` below is checked against that column by `list`). Ext is
computed here from the configuration (`check_exact_z.extending`), not read
from a cache.

For each merge, smallest target first over all configurations asked for:

 1. `find_certificate`: a vertex of the linear programme recovered over the
    rationals; an integer certificate that passed `check_certificate`
    (EXACT). Reported: non-zero entries, digits of the largest, witnesses.
 2. the dimension of {y supported on that support : B^T y = 0}, as
    (size of the support) - (rank of those rows of B modulo a prime). The
    rank modulo a prime is at most the rational rank, so this number is an
    upper bound for the dimension, and the dimension is at least 1 because
    the vertex certificate is in the space. Hence "1" is EXACT, and then every
    integer certificate on that support is a positive integer multiple of
    the vertex certificate (which is primitive): none has a smaller largest
    entry, and the vertex certificate is the one with the fewest non-zero
    entries there. No solver is needed in that case (`how` = "exact: the
    vertex certificate is the only one on its support"); `milp=always` runs
    the solver all the same, to compare its verdict with the exact one.
 3. otherwise the mixed-integer programme of `fewest_nonzero`, on the support
    only, entries up to 12, at most SECONDS; and with entries up to 100 only
    if 12 gave no certificate. The solver's verdicts are FLOATING POINT:
    "infeasible" (no certificate on that support with that bound, by the
    solver), "optimal" (the certificate found has the fewest non-zero entries
    on that support with that bound, by the solver), "time limit" (cut off:
    nothing is known). If the solver gives nothing and the vertex certificate
    itself has entries within the bound, that one is taken.
 4. every certificate found is checked on the whole problem with
    `check_certificate` and then from scratch with
    `check_small_identities.check_one` (EXACT; that includes
    `partition_is_safe` for the merge). Only certificates that pass are kept.

"Nothing found" on one support says nothing about other supports of the same
merge, and a time limit is never "does not exist".

run    One process, one merge at a time; every finished merge is kept as a
       json file in the folder KEEP, so a run can be stopped and repeated
       (a merge is kept under configuration, merge and SECONDS). `max=N`
       stops after N merges not yet in KEEP. SECONDS = 0: steps 1 and 2
       only, no solver (`result_*` = "not searched" unless the vertex
       certificate itself is within the bound). `only=FILE` restricts the run
       to the merges listed in FILE, one "configuration merge" per line.
lattice  An EXACT decision of step 3, without the solver, where it is cheap
       enough. The integer vectors y on the support with B^T y = 0 form a
       lattice; `kernel_lattice` computes a basis of all of it (python-flint,
       rational kernel, Hermite forms, then LLL; the result is checked by
       its Smith normal form), and its rank is the exact dimension (column
       `exact_dimension`; `support_dimension` is only the upper bound of step
       2). A certificate with entries up to M is a lattice point with the
       target coordinates in [1, M], the extending ones in [-M, M] and the
       others in [0, M]. `exact_on_support` picks as many coordinates as the
       dimension on which the basis is invertible, bounds the integer
       coefficients of the basis through their intervals (rational
       arithmetic), and tries EVERY coefficient vector in that box (64-bit
       integers, after an exact bound that excludes overflow). Columns
       `exact_12` and `exact_100`: "exact: no certificate on this support",
       "exact: fewest on this support: ..." (the certificate with the fewest
       non-zero entries among all of them and, among those, the smallest
       largest entry; kept like any other after `check_one`), or "not decided: ..." when the box has more than
       `points` (default 20,000,000) vectors. Records go to KEEP as
       *.lattice files; `write` reads them with the others.
write  results/stage3_small_identities_r{RING}_merges.csv (one row per merge
       tried; several runs with different limits, kept in one or several
       folders, are combined: see `combined`; `attempts` lists the limits,
       `seconds` is the time of all attempts, `limit_N` the limit of the
       attempt reported for bound N) and .json (the certificates, in the format of
       results/stage3_small_identities.json: key "N:merge" holds the
       certificate with the fewest non-zero entries of configuration N, and
       its extra field `others` the certificates of the other merges).
check  Re-checks every certificate of that json with `check_one`.
"""
from __future__ import annotations

import csv
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

from .check_exact_z import default_files, extending, read_file
from .check_small_identities import check_one
from .counting import check_certificate, find_certificate, proper_noncrossing, rank_mod_p, relation_matrix
from .rsst_format import parse
from .stage3_merge_survey import describe, safe_partitions
from .stage3_small_identities import measure

RES = Path(__file__).resolve().parent.parent / "results"
BOUNDS = (12, 100)
FIELDS = ["index", "ring", "merge", "target", "allowed_extending", "vertex_status", "vertex_nonzero",
          "vertex_digits", "vertex_largest", "vertex_witnesses", "vertex_seconds", "support_dimension",
          "result_12", "how_12", "seconds_12", "limit_12", "result_100", "how_100", "seconds_100", "limit_100",
          "exact_dimension", "exact_12", "exact_100", "exact_seconds",
          "nonzero", "largest", "witnesses", "sums", "terms", "bound", "from", "check_one",
          "attempts", "seconds", "peak_mb"]


def _peak_mb():
    try:
        import resource                 # Unix only
        return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
    except ImportError:
        return ""


def exact_z(ring: int, config: int):
    """The exact Z of results/exact_z_r{RING}/ as a set of positions, or None."""
    files = [p for p in default_files(ring, config) if RES in p.parents]
    if not files:
        return None
    return set(read_file(files[0])["z0"])


def merges(ring: int, config: int):
    """(ext, safe merges with all target colourings in the exact Z, the maximal ones among them),
    merges as indices into NCP(ring); the same rule as check_exact_z.merge_counts."""
    B, taus = relation_matrix(ring), proper_noncrossing(ring)
    ext = np.array(extending(ring, config), dtype=bool)
    z0 = exact_z(ring, config)
    if z0 is None:
        raise SystemExit(f"no exact Z in results/exact_z_r{ring}/ for configuration {config}")
    non = set(np.flatnonzero(~ext).tolist())
    good = []
    for j in safe_partitions(parse()[config - 1]):
        target = set(np.flatnonzero(B[:, j]).tolist()) & non
        if target and target <= z0:
            good.append(j)
    block_of = {j: {v: b for b in taus[j] for v in b} for j in good}

    def coarser(k, j):
        return all(len({block_of[k][v] for v in b}) == 1 for b in taus[j])

    return ext, good, [j for j in good if not any(k != j and coarser(k, j) for k in good)]


def configurations(ring: int) -> list:
    """Configurations of the ring size with a maximal merge with a certificate, by the exact csv."""
    with (RES / f"stage3_exact_z_r{ring}.csv").open(newline="") as f:
        return [int(d["index"]) for d in csv.DictReader(f) if int(d["maximal_with_certificate"] or 0) > 0]


def recorded(ring: int, config: int) -> tuple:
    with (RES / f"stage3_exact_z_r{ring}.csv").open(newline="") as f:
        d = next(d for d in csv.DictReader(f) if d["index"] == str(config))
    return int(d["with_certificate"]), int(d["maximal_with_certificate"])


def on_support(B, ext, target, seconds: float, max_entry: int):
    """The model of stage3_small_identities.fewest_nonzero, with the solver's status.
    Returns (y or None, how): how is "optimal", "time limit", "infeasible" or the solver's message."""
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import csr_matrix, eye, hstack
    N, S = B.shape
    M = max_entry
    Bt = csr_matrix(B.T.astype(float))
    Z = csr_matrix((S, N))
    I = eye(N, format="csr")
    cons = [LinearConstraint(hstack([Bt, Z]), 0, 0),
            LinearConstraint(hstack([I, -M * I]), -np.inf, 0),
            LinearConstraint(hstack([I, M * I]), 0, np.inf)]
    lo = np.where(ext, -M, np.where(target, 1, 0)).astype(float)
    res = milp(np.concatenate([np.zeros(N), np.ones(N)]), constraints=cons, integrality=np.ones(2 * N),
               bounds=Bounds(np.concatenate([lo, target.astype(float)]),
                             np.concatenate([np.full(N, float(M)), np.ones(N)])),
               options={"time_limit": seconds})
    how = {0: "optimal", 1: "time limit", 2: "infeasible"}.get(res.status, f"status {res.status}: {res.message}")
    y = None
    if res.x is not None:
        y = np.array([int(round(v)) for v in res.x[:N]], dtype=object)
        if not check_certificate(B, ext, target, y):
            y, how = None, how + " (the solver's point failed the exact check)"
    return y, how


def one_merge(ring: int, config: int, j: int, ext, seconds: float, always: bool = False) -> dict:
    c = parse()[config - 1]
    B, tau = relation_matrix(ring), proper_noncrossing(ring)[j]
    desc = describe(tau)
    allowed = B[:, j].astype(bool)
    target = allowed & ~ext
    out = dict(index=config, ring=ring, merge=desc, target=int(target.sum()),
               allowed_extending=int((allowed & ext).sum()), limit=seconds, y=None)
    t_all = t0 = time.time()
    v, status = find_certificate(B, ext, target)
    out.update(vertex_status=status, vertex_seconds=round(time.time() - t0, 1))
    if v is not None:
        assert check_certificate(B, ext, target, v)
        m = measure(B, ext, allowed, v)
        sup = np.flatnonzero(np.array([int(t) != 0 for t in v]))
        dim = len(sup) - rank_mod_p(B[sup])
        assert dim >= 1
        big = m["largest"]
        out.update(vertex_nonzero=m["nonzero"], vertex_digits=len(str(big)), vertex_largest=big if big < 10 ** 6 else "",
                   vertex_witnesses=m["witnesses"], support_dimension=dim)
        best, origin = None, ""
        for bound in BOUNDS:
            t0 = time.time()
            y, how = None, ""
            if dim == 1:
                how = "exact: the vertex certificate is the only one on its support"
                if big <= bound:
                    y = v
            if dim > 1 and not seconds:
                how = "no solver run"
                if big <= bound:
                    y, how = v, how + "; the vertex certificate itself is within the bound"
            elif dim > 1 or always:
                ys, solver = on_support(B[sup], ext[sup], target[sup], seconds, bound)
                if dim > 1:
                    how = "solver: " + solver
                    if ys is not None:
                        y = np.zeros(len(ext), dtype=object)
                        y[sup] = ys
                    elif big <= bound:
                        y, how = v, how + "; the vertex certificate itself is within the bound"
                else:
                    how += f" (solver, for comparison: {solver}, {'a certificate' if ys is not None else 'none'})"
            out[f"how_{bound}"], out[f"seconds_{bound}"] = how, round(time.time() - t0, 1)
            if y is None:
                out[f"result_{bound}"] = "not searched" if how == "no solver run" else "none"
                continue
            assert check_certificate(B, ext, target, y)
            my = measure(B, ext, allowed, y)
            out[f"result_{bound}"] = f"{my['nonzero']} non-zero, largest {my['largest']}"
            best, origin = y, ("vertex certificate" if y is v else f"solver on the support, entries up to {bound}")
            out["bound"] = bound
            break
        if best is not None:
            d = check_one(c, "merge", desc, [int(t) for t in best])       # exact, from scratch; raises if wrong
            my = measure(B, ext, allowed, best)
            assert (d["nonzero"], d["largest"], len(d["witnesses"]), d["sums"], d["terms"]) == \
                   (my["nonzero"], my["largest"], my["witnesses"], my["sums"], my["terms"])
            out.update(my, y=[int(t) for t in best], check_one="passed")
            out["from"] = origin
    out.update(seconds=round(time.time() - t_all, 1), peak_mb=_peak_mb())
    return out


def kernel_lattice(A) -> list:
    """A basis (rows, Python integers, LLL-reduced) of the lattice {y integer : y A = 0}; EXACT.
    A rational basis W of the kernel is brought to G = (pivot block)^-1 * (Hermite form of W),
    which is the identity on the pivot coordinates; then y = a G with a = y on the pivots, and
    y is integer exactly when a pairs to an integer with every column of G, that is, a lies in
    the dual of the lattice spanned by those columns. Checked at the end without that
    argument: the basis is annihilated by A, has the rank of the kernel, and its Smith normal
    form is (1, ..., 1), so it spans all integer points of its span and not a sublattice."""
    from math import lcm
    from flint import fmpq_mat, fmpz_mat
    n, S = A.shape
    Am = fmpz_mat(n, S, [int(x) for x in A.ravel()])
    X, d = Am.transpose().nullspace()
    assert d == n - Am.rank()
    if d == 0:
        return []
    H = fmpz_mat(d, n, [X[r, k] for k in range(d) for r in range(n)]).hnf()
    piv = [next(k for k in range(n) if H[r, k] != 0) for r in range(d)]
    G = fmpq_mat(fmpz_mat(d, d, [H[r, k] for r in range(d) for k in piv])).inv() * fmpq_mat(H)
    den = lcm(*(int(G[r, k].q) for r in range(d) for k in range(n)))
    L = fmpz_mat(n, d, [int(G[r, k] * den) for k in range(n) for r in range(d)]).hnf()      # den * (columns of G)
    L = fmpz_mat(d, d, [L[r, k] for r in range(d) for k in range(d)])
    assert L.det() != 0
    K = fmpq_mat(L).inv().transpose() * den * G
    assert all(int(K[r, k].q) == 1 for r in range(d) for k in range(n))
    K = fmpz_mat(d, n, [int(K[r, k].p) for r in range(d) for k in range(n)]).lll()
    assert (K * Am).rank() == 0 and K.rank() == d
    snf = K.snf()
    assert all(snf[r, r] == 1 for r in range(d))
    return [[int(K[r, k]) for k in range(n)] for r in range(d)]


def exact_on_support(K, lo, bound: int, first, most: int = 20_000_000):
    """Every integer combination y of the rows of K with lo <= y <= bound, by trying all
    coefficient vectors in a box that contains them; EXACT. `first`: coordinates preferred
    for the box (the target, whose interval [1, bound] is the shortest).
    Returns (number of such y or None if not decided, one with the fewest non-zero entries (among
    those, the smallest largest entry) or None, text)."""
    from fractions import Fraction
    from math import ceil, floor
    from flint import fmpq_mat, fmpz_mat
    d, n = len(K), len(K[0])
    chosen = []
    for k in list(first) + [k for k in range(n) if k not in set(first)]:
        trial = chosen + [k]
        if fmpz_mat(d, len(trial), [K[r][c] for r in range(d) for c in trial]).rank() == len(trial):
            chosen = trial
        if len(chosen) == d:
            break
    assert len(chosen) == d
    # y[chosen] = c R, so c = y[chosen] R^-1 and every c_k lies in an interval
    inv = fmpq_mat(fmpz_mat(d, d, [K[r][c] for r in range(d) for c in chosen])).inv().tolist()
    box = []
    for k in range(d):
        col = [Fraction(int(inv[i][k].p), int(inv[i][k].q)) for i in range(d)]
        box.append((ceil(sum(min(int(lo[c]) * x, bound * x) for c, x in zip(chosen, col))),
                    floor(sum(max(int(lo[c]) * x, bound * x) for c, x in zip(chosen, col)))))
    sizes = [max(0, b - a + 1) for a, b in box]
    points = 1
    for z in sizes:
        points *= z
    if points > most:
        return None, None, f"not decided: {points} coefficient vectors to try, more than {most}"
    if points == 0:
        return 0, None, "0 coefficient vectors to try"
    largest = max(abs(x) for row in K for x in row) * max(max(abs(a), abs(b)) for a, b in box) * d
    if largest >= 2 ** 62:
        return None, None, "not decided: numbers too large for 64-bit integers"
    Kn, low = np.array(K, dtype=np.int64), np.array([int(x) for x in lo], dtype=np.int64)
    part = list(first)
    count, best, fewest = 0, None, None
    for start in range(0, points, 4000):
        idx = np.arange(start, min(points, start + 4000), dtype=np.int64)
        C = np.empty((len(idx), d), dtype=np.int64)
        for k in range(d):
            C[:, k] = box[k][0] + idx % sizes[k]
            idx = idx // sizes[k]
        if part:                                             # the target coordinates first: few columns
            Y = C @ Kn[:, part]
            C = C[np.all((Y >= low[part]) & (Y <= bound), axis=1)]
        Y = C @ Kn
        Y = Y[np.all((Y >= low) & (Y <= bound), axis=1)]
        count += len(Y)
        for y in Y:
            size = (int(np.count_nonzero(y)), int(np.abs(y).max()))       # fewest non-zero, then smallest largest entry
            if fewest is None or size < fewest:
                fewest, best = size, [int(t) for t in y]
    return count, best, f"{points} coefficient vectors tried"


def one_lattice(ring: int, config: int, j: int, ext, most: int) -> dict:
    """The exact decision for one merge, both bounds; see `lattice` in the module docstring."""
    c = parse()[config - 1]
    B, tau = relation_matrix(ring), proper_noncrossing(ring)[j]
    desc = describe(tau)
    allowed = B[:, j].astype(bool)
    target = allowed & ~ext
    out = dict(index=config, ring=ring, merge=desc, target=int(target.sum()), points=most, y=None)
    t0 = time.time()
    v, status = find_certificate(B, ext, target)
    assert status == "found" and check_certificate(B, ext, target, v)
    m = measure(B, ext, allowed, v)
    sup = np.flatnonzero(np.array([int(t) != 0 for t in v]))
    K = kernel_lattice(B[sup])
    out.update(vertex_nonzero=m["nonzero"], vertex_digits=len(str(m["largest"])),
               support_dimension=len(sup) - rank_mod_p(B[sup]), exact_dimension=len(K))
    for bound in BOUNDS:
        lo = np.where(ext[sup], -bound, np.where(target[sup], 1, 0))
        count, ys, text = exact_on_support(K, lo, bound, np.flatnonzero(target[sup]).tolist(), most)
        if count is None:
            out[f"exact_{bound}"] = text
            continue
        if count == 0:
            out[f"exact_{bound}"] = f"exact: no certificate on this support ({text})"
            continue
        y = np.zeros(len(ext), dtype=object)
        y[sup] = ys
        assert check_certificate(B, ext, target, y)
        my = measure(B, ext, allowed, y)
        out[f"exact_{bound}"] = (f"exact: fewest on this support: {my['nonzero']} non-zero, largest {my['largest']} "
                                 f"({count} certificates among {text})")
        if out["y"] is None:
            d = check_one(c, "merge", desc, [int(t) for t in y])          # exact, from scratch; raises if wrong
            assert (d["nonzero"], d["largest"], len(d["witnesses"]), d["sums"], d["terms"]) == \
                   (my["nonzero"], my["largest"], my["witnesses"], my["sums"], my["terms"])
            out.update(my, y=[int(t) for t in y], check_one="passed", bound=bound)
            out["from"] = f"all lattice points on the support, entries up to {bound}"
    out.update(exact_seconds=round(time.time() - t0, 1), peak_mb=_peak_mb())
    return out


def lattice(ring: int, keep: Path, only=(), most=None, listed=None, points: int = 20_000_000) -> None:
    keep.mkdir(parents=True, exist_ok=True)
    taus = proper_noncrossing(ring)
    jobs = plan(ring, only)
    if listed is not None:
        jobs = [t for t in jobs if (t[1], describe(taus[t[2]])) in listed]
    print(f"ring {ring}: {len(jobs)} maximal merges", flush=True)
    done = 0
    for n, (size, i, j, ext) in enumerate(jobs, 1):
        path = keep / f"{i}_{describe(taus[j]).replace(' ', '_')}.lattice"
        if path.exists():
            continue
        if most is not None and done >= most:
            break
        x = one_lattice(ring, i, j, ext, points)
        tmp = path.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps(x))
        os.replace(tmp, path)
        done += 1
        print(f"{n}/{len(jobs)} configuration {i} with {x['merge']}: target {size}; exact dimension {x['exact_dimension']}; "
              + "; ".join(f"up to {b}: {x[f'exact_{b}']}" for b in BOUNDS)
              + f"; {x['exact_seconds']}s, peak {x['peak_mb']} MB", flush=True)
    print(f"finished: {done} merges in this run", flush=True)


def _keep_path(keep: Path, config: int, desc: str, seconds) -> Path:
    return keep / f"{config}_{desc.replace(' ', '_')}_{seconds}s.json"


def plan(ring: int, only=()) -> list:
    """(target size, configuration, merge index, ext) for every maximal merge, smallest target first."""
    B = relation_matrix(ring)
    jobs = []
    for i in (only or configurations(ring)):
        ext, good, maximal = merges(ring, i)
        if (len(good), len(maximal)) != recorded(ring, i):
            raise SystemExit(f"configuration {i}: {len(good)} merges, {len(maximal)} maximal; "
                             f"results/stage3_exact_z_r{ring}.csv says {recorded(ring, i)}")
        for j in maximal:
            jobs.append((int((B[:, j].astype(bool) & ~ext).sum()), i, j, ext))
    jobs.sort(key=lambda t: t[:3])
    return jobs


def run(ring: int, seconds: float, keep: Path, only=(), most=None, always: bool = False, listed=None) -> None:
    keep.mkdir(parents=True, exist_ok=True)
    taus = proper_noncrossing(ring)
    jobs = plan(ring, only)
    if listed is not None:
        jobs = [t for t in jobs if (t[1], describe(taus[t[2]])) in listed]
    print(f"ring {ring}: {len(jobs)} maximal merges with a certificate in "
          f"{len({t[1] for t in jobs})} configurations", flush=True)
    done = 0
    for n, (size, i, j, ext) in enumerate(jobs, 1):
        path = _keep_path(keep, i, describe(taus[j]), seconds)
        if path.exists():
            continue
        if most is not None and done >= most:
            break
        x = one_merge(ring, i, j, ext, seconds, always)
        tmp = path.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps(x))
        os.replace(tmp, path)
        done += 1
        print(f"{n}/{len(jobs)} configuration {i} with {x['merge']}: target {size}; vertex {x['vertex_status']}"
              + (f", {x['vertex_nonzero']} non-zero, {x['vertex_digits']} digits, dimension {x['support_dimension']}; "
                 + "; ".join(f"up to {b}: {x[f'result_{b}']} [{x[f'how_{b}']}, {x[f'seconds_{b}']}s]"
                             for b in BOUNDS if f"result_{b}" in x) if x["vertex_status"] == "found" else "")
              + f"; {x['seconds']}s, peak {x['peak_mb']} MB", flush=True)
    print(f"finished: {done} merges in this run", flush=True)


def _rank(x: dict, bound: int) -> tuple:
    """Which of several attempts at one merge and bound is reported: a certificate, then a
    verdict the solver gave by itself or an exact one, then the longest limit."""
    how = x.get(f"how_{bound}", "")
    return (x.get("bound") == bound and bool(x["y"]), how.startswith("exact") or "infeasible" in how,
            how != "" and how != "no solver run", x["limit"])


def combined(ring: int, keeps) -> list:
    """One record per merge from every attempt kept in the folders: the vertex certificate's
    numbers, per bound the attempt chosen by `_rank` (its limit in `limit_N`), the exact
    decisions of `lattice` (*.lattice files) where there are any, and the certificate with
    the fewest non-zero entries over all of it."""
    every = [json.loads(p.read_text()) for keep in keeps for p in sorted(Path(keep).glob("*.json"))]
    exact = {}
    for keep in keeps:
        for p in sorted(Path(keep).glob("*.lattice")):
            x = json.loads(p.read_text())
            if x["ring"] == ring:
                exact[x["index"], x["merge"]] = x
    groups = {}
    for x in every:
        if x["ring"] == ring:
            groups.setdefault((x["index"], x["merge"]), []).append(x)
    out = []
    for key in sorted(groups, key=lambda k: (k[0], groups[k][0]["target"], k[1])):
        mine = groups[key]
        row = dict(max(mine, key=lambda x: x["limit"]))
        vertex = {(x.get("vertex_nonzero"), x.get("vertex_digits"), x.get("support_dimension")) for x in mine}
        assert len(vertex) == 1, (key, vertex)               # the same vertex certificate in every attempt
        for name in ("y", "nonzero", "largest", "witnesses", "sums", "terms", "bound", "from", "check_one"):
            row[name] = None if name == "y" else ""
        for bound in BOUNDS:
            tried = [x for x in mine if f"how_{bound}" in x]
            for name in ("result", "how", "seconds", "limit"):
                row[f"{name}_{bound}"] = ""
            if tried:
                x = max(tried, key=lambda x: _rank(x, bound))
                row.update({f"{name}_{bound}": x[f"{name}_{bound}"] for name in ("result", "how", "seconds")})
                row[f"limit_{bound}"] = x["limit"]
        e = exact.get(key)
        if e:                                                # the same vertex certificate there too
            assert {(e["vertex_nonzero"], e["vertex_digits"], e["support_dimension"])} == vertex, (key, vertex)
            assert e["exact_dimension"] <= e["support_dimension"]
            row.update({name: e[name] for name in ("exact_dimension", "exact_12", "exact_100", "exact_seconds")})
        certs = sorted((x for x in mine + [e] * bool(e) if x["y"]),
                       key=lambda x: (x["nonzero"], x["terms"], x.get("limit", 0)))
        if certs:
            row.update({name: certs[0][name] for name in ("y", "nonzero", "largest", "witnesses", "sums", "terms",
                                                          "bound", "from", "check_one")})
        row["attempts"] = " ".join(f"{x['limit']}s" for x in sorted(mine, key=lambda x: x["limit"]))
        row["seconds"] = round(sum(x["seconds"] for x in mine), 1)
        row["peak_mb"] = max(x["peak_mb"] or 0 for x in mine + [e] * bool(e))
        out.append(row)
    assert set(exact) <= set(groups), sorted(set(exact) - set(groups))[:3]
    return out


def write(ring: int, keeps) -> None:
    found = combined(ring, keeps)
    with (RES / f"stage3_small_identities_r{ring}_merges.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(found)
    vectors = {}
    for i in sorted({x["index"] for x in found}):
        mine = sorted((x for x in found if x["index"] == i and x["y"]),
                      key=lambda x: (x["nonzero"], x["terms"], x["merge"]))
        if mine:
            vectors[f"{i}:merge"] = dict(reducer=mine[0]["merge"], y=mine[0]["y"],
                                         others=[dict(reducer=x["merge"], y=x["y"]) for x in mine[1:]])
    (RES / f"stage3_small_identities_r{ring}_merges.json").write_text(json.dumps(vectors))
    print(f"ring {ring}: {len(found)} merges tried, {sum(1 for x in found if x['y'])} with a certificate "
          f"in {len(vectors)} configurations")


def check(ring: int) -> None:
    vectors = json.loads((RES / f"stage3_small_identities_r{ring}_merges.json").read_text())
    n = 0
    for key in sorted(vectors, key=lambda s: int(s.split(":")[0])):
        index, kind = key.split(":")
        c = parse()[int(index) - 1]
        assert c.r == ring
        for one in [vectors[key]] + vectors[key].get("others", []):
            d = check_one(c, kind, one["reducer"], one["y"])
            n += 1
            print(f"configuration {index:>3} {one['reducer']:>24}: ok  ({d['nonzero']} non-zero, largest {d['largest']}, "
                  f"{len(d['witnesses'])} witnesses, {d['sums']} sums, {d['terms']} terms)", flush=True)
    print(f"{n} certificates re-checked from scratch")


def main(argv) -> int:
    if len(argv) < 2 or argv[0] not in ("list", "run", "lattice", "write", "check"):
        raise SystemExit(__doc__)
    mode, ring = argv[0], int(argv[1])
    named = [v for v in argv if "=" in v]
    plain = [v for v in argv[2:] if "=" not in v]
    if mode == "list":
        jobs = plan(ring, [int(v) for v in plain])
        for i in sorted({t[1] for t in jobs}):
            sizes = [t[0] for t in jobs if t[1] == i]
            print(f"configuration {i}: {len(sizes)} maximal merges with a certificate "
                  f"(as recorded), targets {min(sizes)} to {max(sizes)}")
        print(f"ring {ring}: {len(jobs)} maximal merges in {len({t[1] for t in jobs})} configurations")
    elif mode in ("run", "lattice"):
        most = [int(v[4:]) for v in named if v.startswith("max=")]
        points = [int(v[7:]) for v in named if v.startswith("points=")]
        listed = None
        for v in named:
            if v.startswith("only="):
                listed = {(int(line.split(" ", 1)[0]), line.split(" ", 1)[1].strip())
                          for line in Path(v[5:]).read_text().splitlines() if line.strip()}
        if mode == "run":
            run(ring, int(plain[0]), Path(plain[1]), [int(v) for v in plain[2:]],
                most[0] if most else None, "milp=always" in named, listed)
        else:
            lattice(ring, Path(plain[0]), [int(v) for v in plain[1:]], most[0] if most else None, listed,
                    points[0] if points else 20_000_000)
    elif mode == "write":
        write(ring, plain)
    else:
        check(ring)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
