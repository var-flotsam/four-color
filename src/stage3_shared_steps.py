"""Stage 3: how many colourings does one Kempe step settle, if steps are shared?

Usage:  python -m src.stage3_shared_steps [max_ring]

A grouped Kempe step for a colouring x consists of a split, and a list of swap
sets U1..Uj (unions of arcs) such that every chain pattern has one of them as a
union of blocks, and every x + Ui is already good.

The same split and the same swap sets make sense for every colouring y that has
its change edges in the same places as x (the *swap family* of x): y has the
same arcs and the same patterns. So the step settles y as well, provided every
y + Ui is already good. The set of such y is the reach of the step.

For each sampled removed colouring x (round t) we build two steps:

  short   the greedy step with the fewest lines (as in stage3_grouping);
  shared  a step chosen line by line to keep the reach as large as possible.

and count the reach: the colourings y of round t in the swap family for which
all y + Ui were removed before round t. (Members of earlier rounds that the
step would also settle are counted separately as "any round".)

Estimates per configuration, by scaling up the sample:
  steps  = removed x mean(1 / reach)         one step shared by its whole reach
  lines  = removed x mean(lines / reach)
These are estimates, not bounds: reaches of different colourings overlap in
ways the sample does not see. They also count lines only. Reading a shared step
still means looking up, for every member, that its swapped colourings are good.

Writes results/stage3_shared_steps.csv.
"""
from __future__ import annotations

import csv
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .certificate import _arcs, change_edges
from .reducibility import CACHE, _raw_table, canonical_colorings
from .rsst_format import parse
from .stage3_grouping import EXACT_LIMIT, SAMPLE, cover_table, rounds_for_ring

OUT = Path(__file__).resolve().parent.parent / "results" / "stage3_shared_steps.csv"


def family_view(col, s: int, rnd, ucodes, ukeys):
    """The swap family of colouring `col` for split s, seen from col.

    Returns (R, cls, u, M) or None if the split has no change edges.
    Members are indexed by V, a set of arcs not containing arc 0 (bit a-1 of V =
    arc a): member V is col with the arcs in V swapped; V = 0 is col itself.
    R[V] = round of member V, cls[V] = its colouring class, u[i] = swap set i of
    the cover table as such a bit mask, M = cover table (swap sets x patterns).
    """
    r = len(col)
    ch = change_edges(col, s)
    k = len(ch) // 2
    if k == 0:
        return None
    others = [c for c in (1, 2, 3) if c != s + 1]
    ren = {0: 0, s + 1: 1, others[0]: 2, others[1]: 3}
    base = sum(ren[c] << (2 * v) for v, c in enumerate(col))
    arcs = _arcs(r, ch)
    arc_mask = [sum(1 << (2 * v) for v in a) for a in arcs]
    codes = np.array([base], dtype=np.int64)
    for a in range(1, 2 * k):
        codes = np.concatenate([codes, codes ^ arc_mask[a]])
    cls = ukeys[np.searchsorted(ucodes, codes)] // 3
    U, M = cover_table(k)
    assert not U[:, 0].any()
    u = (U[:, 1:] << np.arange(2 * k - 1)).sum(axis=1)
    return rnd[cls], cls, u, M


def _reach(S, R, cls, t):
    """(members of round t, members of any round >= 1), counted as classes."""
    return (len(np.unique(cls[S & (R == t)])), len(np.unique(cls[S & (R >= 1)])))


def steps_for(col, s: int, rnd, ucodes, ukeys):
    """The short and the shared step for `col` with split s, or None if the split
    does not work. Each is (lines, reach in round t, reach in any round, the
    swap sets chosen, as bit masks over arcs 1, 2, ...)."""
    view = family_view(col, s, rnd, ucodes, ukeys)
    if view is None:
        return None
    R, cls, u, M = view
    t = R[0]
    G = (R >= 0) & (R < t)                       # members already good before round t
    usable = np.flatnonzero(G[u])                # swap sets that send col to a good member
    Mg = M[usable]
    if not Mg.any(axis=0).all():
        return None
    idx = np.arange(len(R))
    T = G[idx[None, :] ^ u[usable][:, None]]     # T[i, V] = member V + swap set i is good
    out = []
    for shared in (False, True):
        remaining = np.ones(M.shape[1], dtype=bool)
        S = np.ones(len(R), dtype=bool)
        lines = 0
        picks = []
        while remaining.any():
            gain = (Mg & remaining).sum(axis=1)
            if shared:
                keep = (T & (S & (R == t))).sum(axis=1)
                score = np.where(gain > 0, keep * 1000 + gain, -1)
            else:
                score = gain
            best = int(score.argmax())
            remaining &= ~Mg[best]
            S &= T[best]
            lines += 1
            picks.append(int(u[usable[best]]))
        assert S[0] and (R[S] >= 0).all() and (R[S] <= t).all()
        out.append((lines,) + _reach(S, R, cls, t) + (picks,))
    return out


def _one(args):
    index, r = args
    rnd = np.load(CACHE / f"rounds_r{r}.npz")[str(index)]
    canon = canonical_colorings(r)
    ucodes, ukeys = _raw_table(r)
    removed = np.flatnonzero(rnd > 0)
    exact = len(removed) <= EXACT_LIMIT
    sample = removed if exact else np.random.default_rng(index).choice(removed, size=SAMPLE, replace=False)
    rows = {"short": [], "shared": []}
    for i in sample:
        cands = [x for x in (steps_for(canon[i], s, rnd, ucodes, ukeys) for s in range(3)) if x]
        assert cands, f"configuration {index}: no split works for a removed colouring"
        rows["short"].append(min((c[0] for c in cands), key=lambda z: (z[0], -z[1]))[:3])
        rows["shared"].append(min((c[1] for c in cands), key=lambda z: (z[0] / z[1], z[0]))[:3])
    n = len(removed)
    d = dict(index=index, ring=r, removed=n, sampled=len(sample), exact=exact)
    for name, v in rows.items():
        v = np.array(v, dtype=float)
        d[f"{name}_mean_lines"] = round(v[:, 0].mean(), 3)
        d[f"{name}_mean_reach"] = round(v[:, 1].mean(), 2)
        d[f"{name}_median_reach"] = float(np.median(v[:, 1]))
        d[f"{name}_alone"] = round(float((v[:, 1] == 1).mean()), 3)
        d[f"{name}_mean_reach_any_round"] = round(v[:, 2].mean(), 2)
        d[f"{name}_steps"] = round(n * (1 / v[:, 1]).mean())
        d[f"{name}_lines"] = round(n * (v[:, 0] / v[:, 1]).mean())
    return d


def main(max_ring: int = 14) -> None:
    t0 = time.time()
    cfgs = [c for c in parse() if c.r <= max_ring]
    for r in sorted({c.r for c in cfgs}):
        rounds_for_ring(r)
    with Pool() as pool:
        rows = pool.map(_one, sorted(((c.index, c.r) for c in cfgs), key=lambda x: -x[1]), chunksize=1)
    rows.sort(key=lambda d: d["index"])
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{'ring':>4} {'configs':>7} {'removed':>11} | {'short: steps':>13} {'lines':>12} {'alone':>6} | "
          f"{'shared: steps':>13} {'lines':>12} {'alone':>6} {'colourings/step':>15}")
    def line(name, g):
        tot = lambda k: sum(d[k] for d in g)
        w = lambda k: sum(d[k] * d["removed"] for d in g) / tot("removed")
        print(f"{name:>4} {len(g):>7} {tot('removed'):>11,} | {tot('short_steps'):>13,} {tot('short_lines'):>12,} "
              f"{w('short_alone'):>6.0%} | {tot('shared_steps'):>13,} {tot('shared_lines'):>12,} "
              f"{w('shared_alone'):>6.0%} {tot('removed') / tot('shared_steps'):>15.1f}")
    for r in sorted({d["ring"] for d in rows}):
        line(r, [d for d in rows if d["ring"] == r])
    line("all", rows)
    print(f"total time {time.time() - t0:.0f}s; wrote {OUT}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 14)
