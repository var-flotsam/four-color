"""Stage 2 follow-up: larger contracts for the lowered configurations left open.

Usage:  python -m src.stage2_degrees_followup

Reads results/stage2_degrees.csv, takes the rows with result "-", and searches
for a contract of up to 3 edges that meets RSST's side conditions. Four-edge
contracts are not searched. Writes results/stage2_degrees_followup.csv.
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from .contract_search import find_contract
from .free_completion import build, interior_rotation
from .reducibility import (canonical_colorings, extendable_ids, kempe_orbits,
                           maximal_consistent)
from .rsst_format import parse

RES = Path(__file__).resolve().parent.parent / "results"


def main() -> None:
    cfgs = parse()
    rows = [r for r in csv.DictReader((RES / "stage2_degrees.csv").open()) if r["result"] == "-"]
    out = []
    for r in rows:
        c = cfgs[int(r["index"]) - 1]
        v = int(r["vertex"])
        rot, inside = interior_rotation(c)
        outside = [i for i, x in enumerate(rot[v]) if x not in inside]
        rot2 = dict(rot)
        rot2[v] = [x for i, x in enumerate(rot[v]) if i != outside[0]]
        low = build(rot2, inside)
        B = maximal_consistent(low.r, extendable_ids(low.n, low.r, low.adj), kempe_orbits(low.r))
        X = find_contract(low, np.flatnonzero(B), canonical_colorings(low.r), max_size=3)
        out.append(dict(index=r["index"], vertex=v, old_degree=r["old_degree"], new_ring=low.r,
                        survivors=int(B.sum()),
                        contract=" ".join(f"{a}-{b}" for a, b in X) if X else "",
                        result=f"C{len(X)}" if X else "open"))
        print(out[-1], flush=True)
    with (RES / "stage2_degrees_followup.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)


if __name__ == "__main__":
    main()
