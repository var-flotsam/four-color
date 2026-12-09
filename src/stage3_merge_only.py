"""Stage 3: configurations that are reducible by a merge of ring vertices alone.

Usage:  python -m src.stage3_merge_only [max_ring]

L004, Theorem B(c) with y = 0: if tau is a safe merge for K (Lemma C) and
*every* ring colouring that is constant on the blocks of tau extends into K,
then K does not appear in a minimal counterexample. No identity and no Kempe
chain is needed; the proof is the list of those colourings, each with an
extension. (Working name: K is *reducible by the merge tau alone*.)

If tau' refines tau, the colourings constant on tau are among those constant
on tau'. So the coarser the merge, the fewer colourings have to extend, and a
configuration has such a merge exactly if one of its coarsest safe merges
works. This programme tests every safe merge of every configuration and
records the one with the fewest colourings to extend.

Writes results/stage3_merge_only.csv.
"""
from __future__ import annotations

import csv
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .counting import proper_noncrossing
from .reducibility import CACHE, canonical_colorings
from .rsst_format import parse
from .stage3_merge_survey import describe, safe_partitions
from .stage3_small_identities import partition_is_safe

OUT = Path(__file__).resolve().parent.parent / "results" / "stage3_merge_only.csv"


def merges_alone(c, ext):
    """(number of safe merges, [(colourings to extend, description)] for the merges that
    work alone, fewest colourings first). `ext`: boolean vector over canonical colourings."""
    r = c.r
    cols = np.array(canonical_colorings(r), dtype=np.int8)
    bad = cols[~ext]                                   # colourings that do not extend into K
    eq = {(i, j): bad[:, i] == bad[:, j] for i in range(r) for j in range(i + 2, r)}
    taus = proper_noncrossing(r)
    safe = safe_partitions(c)
    good = []
    for j in safe:
        hit = np.ones(len(bad), dtype=bool)            # bad colourings constant on tau
        for b in taus[j]:
            for p, q in zip(b, b[1:]):
                hit &= eq[(p, q)]
        if not hit.any():
            good.append(j)
    out = []
    for j in good:
        assert partition_is_safe(c, taus[j])           # the reference rule, for every merge reported
        const = np.ones(len(cols), dtype=bool)
        for b in taus[j]:
            for p, q in zip(b, b[1:]):
                const &= cols[:, p] == cols[:, q]
        assert const.any() and ext[const].all()
        out.append((int(const.sum()), describe(taus[j])))
    return len(safe), sorted(out)


def _one(index: int):
    t0 = time.time()
    c = parse()[index - 1]
    ext = np.load(CACHE / f"rounds_r{c.r}.npz")[str(index)] == 0
    n_safe, found = merges_alone(c, ext)
    return dict(index=index, ring=c.r, vertices_of_K=c.n - c.r, safe_merges=n_safe,
                merges_that_work_alone=len(found),
                fewest_colourings=found[0][0] if found else "",
                best_merge=found[0][1] if found else "",
                seconds=round(time.time() - t0))


def main(max_ring: int = 14) -> None:
    t0 = time.time()
    indices = [c.index for c in sorted(parse(), key=lambda c: -c.r) if c.r <= max_ring]
    rows = []
    with Pool() as pool:
        for row in pool.imap_unordered(_one, indices, chunksize=1):
            rows.append(row)
            if row["merges_that_work_alone"]:
                print(f"configuration {row['index']:>3} (ring {row['ring']}): merge {row['best_merge']}, "
                      f"{row['fewest_colourings']} colourings to extend", flush=True)
    rows.sort(key=lambda d: d["index"])
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in sorted({d["ring"] for d in rows}):
        mine = [d for d in rows if d["ring"] == r]
        yes = [d for d in mine if d["merges_that_work_alone"]]
        print(f"ring size {r}: {len(yes)} of {len(mine)} configurations"
              + (f"; colourings to extend from {min(d['fewest_colourings'] for d in yes)} "
                 f"to {max(d['fewest_colourings'] for d in yes)}" if yes else ""))
    print(f"total: {sum(1 for d in rows if d['merges_that_work_alone'])} of {len(rows)}; time {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 14)
