"""Stage 3: which configurations are reducible by one counting identity?

Usage:  python -m src.stage3_identities [max_ring]

See src/counting.py for the idea. For each configuration K with ring size at
most max_ring we look for an exact integer certificate y of one of these kinds.

  alone     B^T y = 0 and y >= 1 on every ring colouring that does not extend
            into K. Then K is reducible: no Kempe chains, no contraction.

  contract  Let X be a contract (a set of edges to collapse, meeting RSST's
            side conditions). B^T y = 0, y >= 0 on colourings that do not
            extend into K, and y >= 1 on those of them that extend into K with
            X collapsed. Then K is reducible: the smaller graph gives a
            colouring of the outside that would need y . n > 0.
            First the contract RSST list for K (if any) is tried, then every
            admissible edge set of up to SEARCH[ring size] edges (the search
            gets slow, so it is cut down as rings grow).

Only certificates that pass the exact integer check are counted.
Writes results/stage3_identities.csv.
"""
from __future__ import annotations

import csv
import sys
import time
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .counting import find_certificate, relation_matrix
from .reducibility import CACHE, canonical_colorings, contract_extends, contract_problems
from .rsst_format import Config, parse
from .stage3_grouping import rounds_for_ring

OUT = Path(__file__).resolve().parent.parent / "results" / "stage3_identities.csv"
SEARCH = {6: 4, 7: 3, 8: 2, 9: 2, 10: 1}          # contract sizes searched; 0 for larger rings


def _summary(y, free):
    nz = [abs(int(v)) for v in y if v != 0]
    return len(nz), len(str(max(nz))), sum(1 for v, f in zip(y, free) if v != 0 and f)


def with_contract(c: Config, X, B, ext):
    """Certificate for K with the edges X collapsed (see counting.find_certificate)."""
    X = list(X)
    cols = canonical_colorings(c.r)
    target = np.array([not e and contract_extends(c.n, c.r, c.adj, X, k) is True
                       for k, e in zip(cols, ext)])
    if not target.any():
        return None, "none"
    return find_certificate(B, ext, target)


def _one(args):
    index, max_search = args
    c = parse()[index - 1]
    B = relation_matrix(c.r)
    rnd = np.load(CACHE / f"rounds_r{c.r}.npz")[str(index)]
    ext = rnd == 0
    row = dict(index=index, ring=c.r, kind="D" if (rnd >= 0).all() else "C",
               colourings=len(rnd), non_extending=int((~ext).sum()),
               alone=False, rsst_contract=str(c.contract) if c.contract else "", rsst_contract_works="",
               found_contract="", how="", nonzero="", largest_digits="", nonzero_on_extending="",
               alone_status="", unsettled=0)
    y, st = find_certificate(B, ext, ~ext)
    row["unsettled"] += st in ("inexact", "undecided")
    row["alone_status"] = st
    if y is not None:
        row.update(alone=True, how="alone")
    if y is None and c.contract:
        y, st = with_contract(c, c.contract, B, ext)
        row["unsettled"] += st in ("inexact", "undecided")
        row["rsst_contract_works"] = y is not None
        if y is not None:
            row["how"] = "RSST contract"
    if y is None and max_search:
        edges = sorted({(min(i, v), max(i, v)) for i in range(1, c.n + 1) for v in c.adj[i]
                        if not (i <= c.r and v <= c.r)})
        for size in range(1, max_search + 1):
            for X in combinations(edges, size):
                if contract_problems(c.n, c.r, c.adj, list(X)):
                    continue
                y, st = with_contract(c, X, B, ext)
                row["unsettled"] += st in ("inexact", "undecided")
                if y is not None:
                    row.update(found_contract=str(list(X)), how=f"found contract ({size})")
                    break
            if y is not None:
                break
    if y is not None:
        row["nonzero"], row["largest_digits"], row["nonzero_on_extending"] = _summary(y, ext)
    return row


def main(max_ring: int = 11) -> None:
    t0 = time.time()
    cfgs = [c for c in parse() if c.r <= max_ring]
    for r in sorted({c.r for c in cfgs}):
        rounds_for_ring(r)
    with Pool() as pool:
        rows = pool.map(_one, sorted(((c.index, SEARCH.get(c.r, 0)) for c in cfgs), key=lambda x: -x[0]), chunksize=1)
    rows.sort(key=lambda d: d["index"])
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{'ring':>4} {'kind':>4} {'configs':>7} {'alone':>6} {'RSST contract':>14} {'found contract':>15} {'none':>5} {'of which unsettled':>19}")
    for r in sorted({d["ring"] for d in rows}):
        for kind in "DC":
            g = [d for d in rows if d["ring"] == r and d["kind"] == kind]
            if g:
                cnt = lambda p: sum(1 for d in g if d["how"].startswith(p))
                print(f"{r:>4} {kind:>4} {len(g):>7} {cnt('alone'):>6} {cnt('RSST'):>14} {cnt('found'):>15} "
                      f"{sum(1 for d in g if not d['how']):>5} {sum(1 for d in g if not d['how'] and d['unsettled']):>19}")
    print(f"total time {time.time() - t0:.0f}s; wrote {OUT}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
