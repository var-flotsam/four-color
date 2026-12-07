"""Stage 1: independently re-check the reducibility of all 633 RSST configurations.

Usage:  python -m src.run_stage1 [max_ring]

Writes results/stage1.csv with one row per configuration and prints a summary.
For each configuration we compute
    a   number of ring colorings (up to renaming colors) that extend into it
    b   size of the maximal consistent set C' (survivors of the Kempe argument)
and, when b > 0, check that no coloring in C' extends once the contract edges
are collapsed, and that the contract meets the side conditions of the paper
(sparse, no ring edge, at most 4 edges, a triad when there are 4). Both a and b
are compared with the values in unavoidable.conf.
"""
from __future__ import annotations

import csv
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .reducibility import (canonical_colorings, contract_extends, contract_problems,
                           extendable_ids, kempe_orbits, maximal_consistent)
from .rsst_format import Config, parse, validate

OUT = Path(__file__).resolve().parent.parent / "results" / "stage1.csv"


def _step_a(c: Config):
    return c.index, extendable_ids(c.n, c.r, c.adj)


def main(max_ring: int = 99) -> int:
    t0 = time.time()
    cfgs = [c for c in parse() if c.r <= max_ring]
    invalid = [c.index for c in cfgs if validate(c)]

    with Pool() as pool:
        ext = dict(pool.imap_unordered(_step_a, cfgs, chunksize=1))
    print(f"extendable colorings computed for {len(cfgs)} configurations ({time.time() - t0:.0f}s)", flush=True)

    rows = []
    for r in sorted({c.r for c in cfgs}):
        t1 = time.time()
        orbits = kempe_orbits(r)
        canon = canonical_colorings(r)
        group = [c for c in cfgs if c.r == r]
        for c in group:
            B = maximal_consistent(r, ext[c.index], orbits)
            a, b = len(ext[c.index]), int(B.sum())
            ring_edges_in_x = sum(1 for x, y in c.contract if x <= r and y <= r)
            loop = False
            survivors_extending = 0
            if b:
                for i in np.flatnonzero(B):
                    res = contract_extends(c.n, c.r, c.adj, c.contract, canon[i])
                    if res is None:
                        loop = True
                        break
                    survivors_extending += bool(res)
            side = contract_problems(c.n, c.r, c.adj, c.contract) if c.contract else []
            if b == 0:
                verdict = "D-reducible" if not c.contract else "NOT VERIFIED"
            elif c.contract and not loop and survivors_extending == 0 and not side:
                verdict = "C-reducible"
            else:
                verdict = "NOT VERIFIED"
            rows.append(dict(index=c.index, name=c.name, n=c.n, ring=r,
                             a=a, a_rsst=c.a, b=b, b_rsst=c.b,
                             contract_size=len(c.contract),
                             contract_ring_edges=ring_edges_in_x,
                             contract_makes_loop=loop,
                             survivors_extending=survivors_extending,
                             contract_side_conditions="ok" if not side else "; ".join(side),
                             valid_matrix=c.index not in invalid,
                             counts_match=(a == c.a and b == c.b),
                             verdict=verdict))
        print(f"ring {r}: {len(group)} configurations ({time.time() - t1:.0f}s)", flush=True)

    rows.sort(key=lambda d: d["index"])
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    n = len(rows)
    d = sum(r["verdict"] == "D-reducible" for r in rows)
    cc = sum(r["verdict"] == "C-reducible" for r in rows)
    bad = [r["index"] for r in rows if r["verdict"] == "NOT VERIFIED"]
    mism = [r["index"] for r in rows if not r["counts_match"]]
    print(f"\n{n} configurations: {d} D-reducible, {cc} C-reducible, {len(bad)} not verified")
    print(f"counts differing from RSST: {len(mism)} {mism[:20]}")
    print(f"invalid matrices: {len(invalid)}; not verified: {bad[:20]}")
    print(f"contract sizes: { {k: sum(r['contract_size'] == k for r in rows) for k in range(5)} }")
    print(f"total time {time.time() - t0:.0f}s; wrote {OUT}")
    return 0 if not bad and not mism and not invalid else 1


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 99))
