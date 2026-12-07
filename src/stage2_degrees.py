"""Stage 2: what happens when one degree of a configuration is lowered by 1?

Usage:  python -m src.stage2_degrees

For each of the 633 configurations and each vertex v that has at least two ring
neighbours and gamma(v) >= 6, form the configuration with gamma(v) lowered by 1
(same interior graph, one ring neighbour of v removed). Classify it:
  member     it is one of the 633
  contains   one of the 633 appears in it
  D          neither, but it is D-reducible
  C1         neither, not D-reducible, but C-reducible with a one-edge contract
  -          none of the above (contracts of 2 to 4 edges are not searched)
Writes results/stage2_degrees.csv.
"""
from __future__ import annotations

import csv
import time
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .free_completion import build, interior_rotation
from .reducibility import (canonical_colorings, extendable_ids, kempe_orbits,
                           maximal_consistent)
from .rsst_format import parse
from .stage2_features import appears_in, config_code
from .stage2_subconfigs import single_edge_contract

OUT = Path(__file__).resolve().parent.parent / "results" / "stage2_degrees.csv"


def _step_a(item):
    key, c = item
    return key, extendable_ids(c.n, c.r, c.adj)


def main() -> None:
    t0 = time.time()
    cfgs = parse()
    codes = {config_code(c): c.index for c in cfgs}
    rows, todo = [], {}
    for c in cfgs:
        rot, inside = interior_rotation(c)
        for v in sorted(inside):
            outside = [i for i, x in enumerate(rot[v]) if x not in inside]
            if len(rot[v]) < 6 or len(outside) < 2:
                continue
            # the ring neighbours of v must form one run, or lowering is not allowed
            d = len(rot[v])
            runs = sum(1 for i in outside if (i - 1) % d not in outside)
            if runs != 1:
                continue
            rot2 = dict(rot)
            rot2[v] = [x for i, x in enumerate(rot[v]) if i != outside[0]]
            low = build(rot2, inside)
            if low is None:
                continue
            code = config_code(low)
            row = dict(index=c.index, ring=c.r, vertex=v, old_degree=d, new_ring=low.r)
            if code in codes:
                row["result"], row["witness"] = "member", codes[code]
            else:
                w = next((k.index for k in cfgs if k.n - k.r <= low.n - low.r and appears_in(k, low)), None)
                if w is not None:
                    row["result"], row["witness"] = "contains", w
                else:
                    row["result"], row["witness"] = "?", ""
                    todo[code] = low
                    row["_code"] = code
            rows.append(row)
    print(f"{len(rows)} lowered configurations; {len(todo)} distinct ones need a reducibility test "
          f"({time.time() - t0:.0f}s)", flush=True)

    with Pool() as pool:
        ext = dict(pool.imap_unordered(_step_a, list(todo.items()), chunksize=2))
    verdict = {}
    for r in sorted({c.r for c in todo.values()}):
        orbits = kempe_orbits(r)
        canon = canonical_colorings(r)
        for code, c in todo.items():
            if c.r != r:
                continue
            B = maximal_consistent(r, ext[code], orbits)
            if not B.any():
                verdict[code] = "D"
            else:
                verdict[code] = "C1" if single_edge_contract(c, np.flatnonzero(B), canon) else "-"
        print(f"ring {r} done ({time.time() - t0:.0f}s)", flush=True)
    for row in rows:
        code = row.pop("_code", None)
        if code is not None:
            row["result"] = verdict[code]
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["index", "ring", "vertex", "old_degree", "new_ring", "result", "witness"])
        w.writeheader()
        w.writerows(rows)
    print(Counter(r["result"] for r in rows))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
