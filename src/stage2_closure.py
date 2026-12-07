"""Stage 2: how the Kempe closure unfolds for each configuration.

Usage:  python -m src.stage2_closure

For each configuration, records the size of the surviving set after each round
of the closure (round 0 = all non-extendable colourings), and the size of a
"Kempe certificate": what a person would have to check, line by line, to confirm
the Kempe part of the argument.

Certificate lines.  A colouring kappa leaves the surviving set in some round
because of one split theta: for every one of the Cat(k) non-crossing patterns
on its 2k change edges, the orbit contains a colouring already known to be good
(extendable, or removed in an earlier round). That is Cat(k) lines to check, one
per pattern. We take the cheapest valid split for each colouring and add up.
Writes
results/stage2_closure.csv, and caches the extendable set and C' of every
configuration in .cache/sets_r<ring>.npz for later analysis.
"""
from __future__ import annotations

import csv
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .reducibility import CACHE, canonical_colorings, extendable_ids, kempe_orbits
from .rsst_format import Config, parse

OUT = Path(__file__).resolve().parent.parent / "results" / "stage2_closure.csv"


_CATALAN = [1, 1, 2, 5, 14, 42, 132, 429]
_pattern_cache: dict[int, np.ndarray] = {}


def pattern_counts(r: int) -> np.ndarray:
    """(N, 3) array: number of non-crossing patterns for each colouring and split.

    Split s of a canonical colouring pairs colour 0 with colour s + 1."""
    if r not in _pattern_cache:
        col = np.array(canonical_colorings(r), dtype=np.int64)
        out = np.zeros((col.shape[0], 3), dtype=np.int64)
        for s in range(3):
            side = (col == 0) | (col == s + 1)
            k = (side != np.roll(side, -1, axis=1)).sum(axis=1) // 2
            out[:, s] = np.array(_CATALAN)[k]
        _pattern_cache[r] = out
    return _pattern_cache[r]


def closure_profile(r: int, extendable, orbits):
    """Like reducibility.maximal_consistent, but also returns the size of the
    surviving set after every round and the number of certificate lines."""
    N = len(canonical_colorings(r))
    pats = pattern_counts(r)
    lines = 0
    B = np.ones(N, dtype=bool)
    B[extendable] = False
    sizes = [int(B.sum())]
    live = orbits
    while True:
        B3 = np.repeat(B, 3)
        live = [o[B3[o].all(axis=1)] for o in live]
        mark = np.zeros(3 * N, dtype=bool)
        for o in live:
            mark[o.ravel()] = True
        if r % 2 == 0:
            mark[1] = mark[2] = mark[1] | mark[2]
        newB = B & mark.reshape(N, 3).all(axis=1)
        if np.array_equal(newB, B):
            return B, sizes, lines
        removed = B & ~newB
        cost = np.where(mark.reshape(N, 3), np.iinfo(np.int64).max, pats)   # valid splits only
        lines += int(cost[removed].min(axis=1).sum())
        B = newB
        sizes.append(int(B.sum()))


def _step_a(c: Config):
    return c.index, extendable_ids(c.n, c.r, c.adj)


def main() -> None:
    t0 = time.time()
    cfgs = parse()
    with Pool() as pool:
        ext = dict(pool.imap_unordered(_step_a, cfgs, chunksize=1))
    rows = []
    for r in sorted({c.r for c in cfgs}):
        orbits = kempe_orbits(r)
        N = len(canonical_colorings(r))
        store = {}
        for c in (c for c in cfgs if c.r == r):
            B, sizes, lines = closure_profile(r, ext[c.index], orbits)
            store[f"ext{c.index}"] = np.array(ext[c.index], dtype=np.int32)
            store[f"surv{c.index}"] = np.flatnonzero(B).astype(np.int32)
            rows.append(dict(index=c.index, ring=r, colourings=N, a=len(ext[c.index]),
                             b=sizes[-1], rounds=len(sizes) - 1, kempe_lines=lines,
                             sizes=" ".join(map(str, sizes))))
        np.savez_compressed(CACHE / f"sets_r{r}.npz", **store)
        print(f"ring {r} done ({time.time() - t0:.0f}s)", flush=True)
    rows.sort(key=lambda d: d["index"])
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
