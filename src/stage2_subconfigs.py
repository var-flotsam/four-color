"""Stage 2: are the 633 configurations minimal? Test their sub-configurations.

Usage:  python -m src.stage2_subconfigs [max_ring]      (default 12)

A sub-configuration of K is a proper subset of K's vertices, with the same
degrees, that is itself a configuration. It appears wherever K appears. So if a
sub-configuration is reducible, it could replace K in the unavoidable set.

For every distinct sub-configuration with ring size <= max_ring we test
  D   D-reducible
  C1  not D-reducible, but C-reducible with a contract of one edge
  -   neither
Contracts of 2 to 4 edges are not searched, so "-" does not mean irreducible.
Writes results/stage2_subconfigs.csv.
"""
from __future__ import annotations

import csv
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .free_completion import sub_configurations
from .reducibility import (canonical_colorings, contract_extends, extendable_ids,
                           kempe_orbits, maximal_consistent)
from .rsst_format import Config, parse
from .stage2_features import config_code

OUT = Path(__file__).resolve().parent.parent / "results" / "stage2_subconfigs.csv"


def _step_a(item):
    key, c = item
    return key, extendable_ids(c.n, c.r, c.adj)


def single_edge_contract(c: Config, survivors, canon):
    """First non-ring edge e such that no surviving colouring extends with e collapsed."""
    edges = sorted({(min(i, v), max(i, v)) for i in range(1, c.n + 1) for v in c.adj[i]
                    if not (i <= c.r and v <= c.r)})
    for e in edges:
        if all(contract_extends(c.n, c.r, c.adj, [e], canon[i]) is False for i in survivors):
            return e
    return None


def main(max_ring: int = 12) -> None:
    t0 = time.time()
    cfgs = parse()
    subs: dict[tuple, Config] = {}
    parents: dict[tuple, list[int]] = {}
    skipped = 0
    for c in cfgs:
        for _, sub in sub_configurations(c):
            if sub.r > max_ring:
                skipped += 1
                continue
            code = config_code(sub)
            subs.setdefault(code, sub)
            ps = parents.setdefault(code, [])
            if c.index not in ps:
                ps.append(c.index)
    print(f"{len(subs)} distinct sub-configurations with ring <= {max_ring} "
          f"({skipped} occurrences with larger rings skipped)", flush=True)

    keys = list(subs)
    with Pool() as pool:
        ext = dict(pool.imap_unordered(_step_a, [(k, subs[k]) for k in keys], chunksize=4))
    rows = []
    for r in sorted({s.r for s in subs.values()}):
        if r < 6:
            orbits = None
        else:
            orbits = kempe_orbits(r)
        canon = canonical_colorings(r)
        for k in keys:
            s = subs[k]
            if s.r != r:
                continue
            m = s.n - s.r
            degs = sorted((len(s.adj[v]) for v in range(s.r + 1, s.n + 1)), reverse=True)
            B = maximal_consistent(r, ext[k], kempe_orbits(r) if orbits is None else orbits)
            b = int(B.sum())
            verdict, contract = "D", ""
            if b:
                e = single_edge_contract(s, np.flatnonzero(B), canon)
                verdict = "C1" if e else "-"
                contract = f"{e[0]}-{e[1]}" if e else ""
            rows.append(dict(ring=r, interior=m, degrees=" ".join(map(str, degs)),
                             a=len(ext[k]), b=b, verdict=verdict, contract=contract,
                             parents=" ".join(map(str, parents[k])),
                             min_parent_ring=min(cfgs[p - 1].r for p in parents[k]),
                             adjacency=";".join(" ".join(map(str, row)) for row in s.adj[1:])))
        print(f"ring {r} done ({time.time() - t0:.0f}s)", flush=True)
    rows.sort(key=lambda d: (d["ring"], d["interior"], d["degrees"]))
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    red = [r for r in rows if r["verdict"] != "-"]
    print(f"{len(rows)} tested: {sum(r['verdict'] == 'D' for r in rows)} D-reducible, "
          f"{sum(r['verdict'] == 'C1' for r in rows)} C-reducible by one edge")
    covered = {int(p) for r in red for p in r["parents"].split()}
    print(f"configurations among the 633 with a reducible proper sub-configuration: {len(covered)}")
    print("wrote", OUT)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 12)
