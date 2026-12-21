"""Stage 3: how much shorter do certificates get if patterns are grouped?

Usage:  python -m src.stage3_grouping [max_ring]

Plain certificate (Stage 2): for a colouring kappa and a split with 2k change
edges, one line per non-crossing pattern, Cat(k) lines in all.

Grouped certificate: a line is a set U of ring vertices (a union of arcs) such
that swapping on U gives a good colouring. It settles every pattern for which U
is a union of blocks. A step needs enough lines to settle all Cat(k) patterns.

For each configuration we keep the order of the Stage 2 certificate (a
colouring removed in round t may use anything removed before round t), and for
each removed colouring take the split with the fewest grouped lines. The number
of lines for a split is found greedily, so the figures are upper bounds on the
best possible.

Small cases are computed exactly. When a configuration has more than
EXACT_LIMIT removed colourings, SAMPLE of them are drawn at random (fixed seed)
and the total is estimated as (number removed) x (mean lines in the sample).

Writes results/stage3_grouping.csv.
"""
from __future__ import annotations

import csv
import os
import sys
import time
from functools import lru_cache
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .certificate import _arcs, _blocks, change_edges
from .reducibility import (CACHE, _raw_table, canonical_colorings, kempe_orbits,
                           noncrossing_matchings)
from .rsst_format import parse

OUT = Path(__file__).resolve().parent.parent / "results" / "stage3_grouping.csv"
EXACT_LIMIT = 3000
SAMPLE = 400
_CATALAN = [1, 1, 2, 5, 14, 42, 132, 429]


@lru_cache(maxsize=None)
def cover_table(k: int):
    """For 2k arcs: every set of arcs that is a union of blocks for some pattern.

    Returns (U, M): U is an (nU, 2k) 0/1 matrix of arc sets, none containing arc 0
    (a set and its complement give the same colouring up to renaming); M is an
    (nU, Cat(k)) boolean matrix, M[u, m] = "U[u] is a union of blocks of pattern m".
    """
    k2 = 2 * k
    ms = noncrossing_matchings(k)
    full = (1 << k2) - 1
    where: dict[int, set[int]] = {}
    for mi, m in enumerate(ms):
        blocks = _blocks(k2, m)
        masks = [sum(1 << a for a in b) for b in blocks]
        for size in range(1, len(blocks)):
            for chosen in combinations(masks, size):
                u = sum(chosen)
                if u & 1:
                    u = full ^ u
                where.setdefault(u, set()).add(mi)
    keys = sorted(where)
    U = np.array([[(u >> a) & 1 for a in range(k2)] for u in keys], dtype=np.int64)
    M = np.zeros((len(keys), len(ms)), dtype=bool)
    for i, u in enumerate(keys):
        M[i, list(where[u])] = True
    return U, M


def good_sets(col, s: int, good_before, ucodes, ukeys):
    """For colouring `col` and split s: the rows of the cover table whose swap gives
    a colouring that is already good. Returns a boolean matrix (good swap sets x
    patterns), or None if the split has no change edges. good_before[id] says
    whether a colouring class is already good."""
    r = len(col)
    ch = change_edges(col, s)
    k = len(ch) // 2
    if k == 0:
        return None
    # rename so that the split is {0,1} | {2,3}; then swapping is "flip the low bit"
    others = [c for c in (1, 2, 3) if c != s + 1]
    ren = {0: 0, s + 1: 1, others[0]: 2, others[1]: 3}
    raw = [ren[c] for c in col]
    base = sum(c << (2 * v) for v, c in enumerate(raw))
    arcs = _arcs(r, ch)
    arc_mask = np.array([sum(1 << (2 * v) for v in a) for a in arcs], dtype=np.int64)
    U, M = cover_table(k)
    codes = base ^ (U @ arc_mask)
    idx = np.searchsorted(ucodes, codes)
    good = good_before[ukeys[idx] // 3]
    return M[good]


def greedy_cover(Mg) -> int | None:
    """Greedy number of rows of Mg needed to cover every column, or None if some
    column is not covered at all (the split does not work)."""
    if not Mg.any(axis=0).all():
        return None
    remaining = np.ones(Mg.shape[1], dtype=bool)
    lines = 0
    while remaining.any():
        gain = (Mg & remaining).sum(axis=1)
        best = int(gain.argmax())
        remaining &= ~Mg[best]
        lines += 1
    return lines


def grouped_lines(col, s: int, good_before, ucodes, ukeys) -> int | None:
    """Greedy number of grouped lines for colouring `col` and split s, or None if
    the split does not work."""
    Mg = good_sets(col, s, good_before, ucodes, ukeys)
    return None if Mg is None else greedy_cover(Mg)


def rounds_for_ring(r: int, sets=None) -> None:
    """Compute, for every configuration of ring size r, the round in which each
    colouring class is removed (0 = extendable, -1 = survives). Cached on disk.

    `sets`: the extending colourings, as a mapping "ext{index}" -> positions.
    Without it they are read from .cache/sets_r{r}.npz (written by
    stage2_closure). The file is written under another name and moved into
    place, so a run that is stopped leaves no piece of it."""
    f = CACHE / f"rounds_r{r}.npz"
    if f.exists():
        return
    if sets is None:
        sets = np.load(CACHE / f"sets_r{r}.npz")
    orbits = kempe_orbits(r)
    N = len(canonical_colorings(r))
    store = {}
    for key in (sets.files if hasattr(sets, "files") else sets):
        if not key.startswith("ext"):
            continue
        rnd = np.full(N, -1, dtype=np.int16)
        B = np.ones(N, dtype=bool)
        B[sets[key]] = False
        rnd[sets[key]] = 0
        live = orbits
        t = 0
        while True:
            t += 1
            B3 = np.repeat(B, 3)
            live = [o[B3[o].all(axis=1)] for o in live]
            mark = np.zeros(3 * N, dtype=bool)
            for o in live:
                mark[o.ravel()] = True
            if r % 2 == 0:
                mark[1] = mark[2] = mark[1] | mark[2]
            newB = B & mark.reshape(N, 3).all(axis=1)
            if np.array_equal(newB, B):
                break
            rnd[B & ~newB] = t
            B = newB
        store[key[3:]] = rnd
    tmp = f.with_name(f"{f.name}.{os.getpid()}.tmp")
    with tmp.open("wb") as out:
        np.savez_compressed(out, **store)
    os.replace(tmp, f)


def _one(args):
    index, r = args
    rnd = np.load(CACHE / f"rounds_r{r}.npz")[str(index)]
    canon = canonical_colorings(r)
    ucodes, ukeys = _raw_table(r)
    removed = np.flatnonzero(rnd > 0)
    exact = len(removed) <= EXACT_LIMIT
    if exact:
        sample = removed
    else:
        sample = np.random.default_rng(index).choice(removed, size=SAMPLE, replace=False)
    grouped, plain, ks = [], [], []
    for i in sample:
        col = canon[i]
        good_before = (rnd >= 0) & (rnd < rnd[i])
        best = None
        best_plain = None
        for s in range(3):
            g = grouped_lines(col, s, good_before, ucodes, ukeys)
            if g is None:
                continue
            k = len(change_edges(col, s)) // 2
            if best is None or g < best[0]:
                best = (g, k)
            if best_plain is None or _CATALAN[k] < best_plain:
                best_plain = _CATALAN[k]
        assert best is not None, f"configuration {index}: no split works for a removed colouring"
        grouped.append(best[0])
        plain.append(best_plain)
        ks.append(best[1])
    grouped = np.array(grouped, dtype=float)
    plain = np.array(plain, dtype=float)
    n = len(removed)
    se = 0.0 if exact else n * grouped.std(ddof=1) / np.sqrt(len(grouped))
    return dict(index=index, ring=r, removed=n, sampled=len(sample), exact=exact,
                plain_lines=round(n * plain.mean()), grouped_lines=round(n * grouped.mean()),
                grouped_std_error=round(se), mean_grouped=round(grouped.mean(), 3),
                mean_plain=round(plain.mean(), 3), max_grouped=int(grouped.max()),
                mean_k=round(float(np.mean(ks)), 2))


def main(max_ring: int = 14) -> None:
    t0 = time.time()
    cfgs = [c for c in parse() if c.r <= max_ring]
    for r in sorted({c.r for c in cfgs}):
        rounds_for_ring(r)
    print(f"rounds ready ({time.time() - t0:.0f}s)", flush=True)
    with Pool() as pool:
        rows = pool.map(_one, [(c.index, c.r) for c in cfgs], chunksize=1)
    rows.sort(key=lambda d: d["index"])
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{'ring':>4} {'configs':>7} {'plain':>15} {'grouped':>14} {'ratio':>6} {'lines/colouring':>16}")
    for r in sorted({d["ring"] for d in rows}):
        g = [d for d in rows if d["ring"] == r]
        p, q = sum(d["plain_lines"] for d in g), sum(d["grouped_lines"] for d in g)
        nrem = sum(d["removed"] for d in g)
        print(f"{r:>4} {len(g):>7} {p:>15,} {q:>14,} {p / q:>6.1f} {q / nrem:>16.2f}")
    p, q = sum(d["plain_lines"] for d in rows), sum(d["grouped_lines"] for d in rows)
    se = sum(d["grouped_std_error"] ** 2 for d in rows) ** 0.5
    print(f" all {len(rows):>7} {p:>15,} {q:>14,} {p / q:>6.1f}   (std. error of grouped total: {se:,.0f})")
    print(f"total time {time.time() - t0:.0f}s; wrote {OUT}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 14)
