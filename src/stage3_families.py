"""Stage 3: how many ring colourings could one statement settle?

Usage:  python -m src.stage3_families [max_ring]

A certificate so far has one step per ring colouring. Here we ask how many
steps would be left if one step could settle a whole *family* of colourings.
Two kinds of family are measured. Both counts are deliberately optimistic: they
say how many statements would be needed if every family statement had a proof
of its own, and say nothing about how long that proof is.

1. Stretch families. Fix the colours on a stretch of consecutive ring vertices
   (up to renaming colours). The family is every ring colouring that agrees
   with them there. The statement "every member is good" becomes available in
   the round in which its last member is removed, and we let it settle exactly
   those last members (the others had to be known earlier). A stretch family
   containing a colouring that is never removed is no use. Single colourings
   count as families too, so a cover always exists.

2. Swap families. Fix a set E of ring edges. The family is every colouring
   that, for one of its three splits into colour pairs, has its change edges
   exactly at E. Chain swaps never leave such a family, and all members share
   the same arcs and chain patterns. Here we ignore rounds altogether and ask
   only how many swap families are needed to contain every removed colouring.

For each kind we report an upper bound (the size of a cover found greedily) and
a lower bound valid for every cover: the sum over colourings of 1 / (size of
the largest family that could settle it).

Round numbers come from the Stage 2 closure (cached by stage3_grouping).
Writes results/stage3_families.csv.
"""
from __future__ import annotations

import csv
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .reducibility import CACHE, canonical_colorings
from .rsst_format import parse
from .stage3_grouping import rounds_for_ring

OUT = Path(__file__).resolve().parent.parent / "results" / "stage3_families.csv"


def _codes(C: np.ndarray) -> np.ndarray:
    return (C.astype(np.int64) << (2 * np.arange(C.shape[1]))).sum(axis=1)


def _canonicalise(C: np.ndarray) -> np.ndarray:
    """Rename colours in each row in order of first appearance."""
    n, r = C.shape
    rows = np.arange(n)
    mp = np.full((n, 4), -1, dtype=np.int8)
    nxt = np.zeros(n, dtype=np.int8)
    out = np.empty_like(C)
    for j in range(r):
        c = C[:, j]
        new = mp[rows, c] < 0
        mp[rows[new], c[new]] = nxt[new]
        nxt[new] += 1
        out[:, j] = mp[rows, c]
    return out


def tables(r: int):
    """Tables for ring size r (cached on disk).

    perm[a][i]  = class of colouring i rotated by a (new position j shows old j + a)
    pre[L][i]   = number of the colour pattern on positions 0..L-1 of class i
    emask[i, s] = change edges of class i for split s, as a bit mask (bit j = edge
                  between positions j and j + 1)
    """
    f = CACHE / f"families_r{r}.npz"
    if f.exists():
        z = np.load(f)
        return z["perm"], z["pre"], z["emask"]
    C = np.array(canonical_colorings(r), dtype=np.int8)
    codes = _codes(C)
    order = np.argsort(codes)
    perm = np.empty((r, len(C)), dtype=np.int32)
    for a in range(r):
        rc = _codes(_canonicalise(np.roll(C, -a, axis=1)))
        pos = np.searchsorted(codes[order], rc)
        assert (codes[order][pos] == rc).all()
        perm[a] = order[pos]
    pre = np.zeros((r + 1, len(C)), dtype=np.int32)
    for L in range(1, r + 1):
        pre[L] = np.unique(codes & ((1 << (2 * L)) - 1), return_inverse=True)[1]
    emask = np.empty((len(C), 3), dtype=np.int32)
    for s in range(3):
        P = (C == 0) | (C == s + 1)
        ch = P != np.roll(P, -1, axis=1)
        emask[:, s] = (ch.astype(np.int64) << np.arange(r)).sum(axis=1)
    np.savez_compressed(f, perm=perm, pre=pre, emask=emask)
    return perm, pre, emask


def _stretches(r: int):
    """(start, length) of every stretch family worth trying. Lengths 1 and 2 give
    the family of all colourings, so one copy is enough; length r is a single
    colouring and is handled separately."""
    yield 0, 1
    for L in range(3, r):
        for a in range(r):
            yield a, L


def _sweep(rnd, perm, pre, r, weight):
    """For every stretch family: which colourings it could settle (its members of
    the latest round, provided none survives), and how many of them have
    weight. Yields (key base, code, settles, count per code)."""
    for a, L in _stretches(r):
        code = pre[L][perm[a]].astype(np.int64)
        k = int(code.max()) + 1
        bad = np.bincount(code, weights=rnd < 0, minlength=k) > 0
        mx = np.full(k, -1, dtype=np.int16)
        np.maximum.at(mx, code, rnd)
        settles = (rnd == mx[code]) & ~bad[code]
        cnt = np.bincount(code, weights=settles & weight, minlength=k)
        yield (a * (r + 1) + L) << 32, code, settles, cnt


def stretch_cover(rnd, perm, pre, r, want_keys: bool = False):
    """Greedy cover of all good colourings (rnd >= 0) by stretch families.

    Returns (chosen for round 0, chosen for later rounds, lower bound round 0,
    lower bound later, largest family used[, list of chosen keys])."""
    N = len(rnd)
    good = rnd >= 0
    uncovered = good.copy()
    single = ((r * (r + 1) + r) << 32) + np.arange(N, dtype=np.int64)
    chosen_e = chosen_k = 0
    lower = None
    largest = 0
    keys_out = []
    while uncovered.any():
        best = np.ones(N)
        key = single.copy()
        for base, code, settles, cnt in _sweep(rnd, perm, pre, r, uncovered):
            mine = cnt[code]
            upd = settles & uncovered & (mine > best)
            best[upd] = mine[upd]
            key[upd] = base + code[upd]
        if lower is None:                       # first pass: nothing covered yet
            lower = (float((1 / best[good & (rnd == 0)]).sum()),
                     float((1 / best[good & (rnd > 0)]).sum()))
            largest = int(best[good].max())
        m = best[uncovered].max()
        sel = uncovered & (best >= m / 2)
        ke = np.unique(key[sel & (rnd == 0)])
        kk = np.unique(key[sel & (rnd > 0)])
        chosen_e += len(ke)
        chosen_k += len(kk)
        picked = np.concatenate([ke, kk])
        if want_keys:
            keys_out.extend(picked.tolist())
        for base, code, settles, _ in _sweep(rnd, perm, pre, r, uncovered):
            mine = picked[(picked >> 32) == (base >> 32)] & 0xFFFFFFFF
            if len(mine):
                uncovered &= ~(settles & np.isin(code, mine))
        uncovered &= ~np.isin(single, picked)
    res = (chosen_e, chosen_k, lower[0], lower[1], largest)
    return res + (keys_out,) if want_keys else res


def swap_family_cover(rnd, emask):
    """Swap families needed to contain every removed colouring: (greedy cover size,
    lower bound, largest number of removed colourings in one family)."""
    removed = np.flatnonzero(rnd > 0)
    if len(removed) == 0:
        return 0, 0.0, 0
    em = emask[removed]
    uncovered = np.ones(len(removed), dtype=bool)
    chosen = 0
    lower = None
    largest = 0
    nfam = int(emask.max()) + 1
    while uncovered.any():
        # a family counts each colouring once, even if two of its splits land in it
        cnt = np.zeros(nfam)
        for s in range(3):
            dup = np.zeros(len(removed), dtype=bool)
            for t in range(s):
                dup |= em[:, t] == em[:, s]
            cnt += np.bincount(em[:, s], weights=uncovered & ~dup, minlength=nfam)
        per = cnt[em]
        best = per.max(axis=1)
        if lower is None:
            lower = float((1 / best).sum())
            largest = int(best.max())
        m = best[uncovered].max()
        sel = uncovered & (best >= m / 2)
        pick = np.unique(em[sel, per[sel].argmax(axis=1)])
        chosen += len(pick)
        uncovered &= ~np.isin(em, pick).any(axis=1)
    return chosen, lower, largest


def _one(args):
    index, r = args
    rnd = np.load(CACHE / f"rounds_r{r}.npz")[str(index)]
    perm, pre, emask = tables(r)
    ce, ck, le, lk, largest = stretch_cover(rnd, perm, pre, r)
    sc, sl, slarge = swap_family_cover(rnd, emask)
    return dict(index=index, ring=r, extendable=int((rnd == 0).sum()), removed=int((rnd > 0).sum()),
                stretch_ext_upper=ce, stretch_ext_lower=round(le, 1),
                stretch_kempe_upper=ck, stretch_kempe_lower=round(lk, 1),
                largest_stretch_family=largest,
                swap_upper=sc, swap_lower=round(sl, 1), largest_swap_family=slarge)


def main(max_ring: int = 14) -> None:
    t0 = time.time()
    cfgs = [c for c in parse() if c.r <= max_ring]
    for r in sorted({c.r for c in cfgs}):
        rounds_for_ring(r)
        tables(r)
    print(f"tables ready ({time.time() - t0:.0f}s)", flush=True)
    jobs = sorted(((c.index, c.r) for c in cfgs), key=lambda x: -x[1])
    with Pool() as pool:
        rows = pool.map(_one, jobs, chunksize=1)
    rows.sort(key=lambda d: d["index"])
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    hdr = ("ring", "configs", "removed", "stretch K (lower-upper)", "gain", "swap fam. (lower-upper)",
           "gain", "extendable", "stretch E (lower-upper)", "gain")
    print("{:>4} {:>7} {:>11} {:>24} {:>5} {:>24} {:>5} {:>11} {:>24} {:>5}".format(*hdr))
    def line(name, g):
        tot = lambda k: sum(d[k] for d in g)
        rem, ext = tot("removed"), tot("extendable")
        print("{:>4} {:>7} {:>11,} {:>24} {:>5.1f} {:>24} {:>5.1f} {:>11,} {:>24} {:>5.1f}".format(
            name, len(g), rem,
            f'{tot("stretch_kempe_lower"):,.0f} - {tot("stretch_kempe_upper"):,}', rem / tot("stretch_kempe_upper"),
            f'{tot("swap_lower"):,.0f} - {tot("swap_upper"):,}', rem / tot("swap_upper"),
            ext, f'{tot("stretch_ext_lower"):,.0f} - {tot("stretch_ext_upper"):,}', ext / tot("stretch_ext_upper")))
    for r in sorted({d["ring"] for d in rows}):
        line(r, [d for d in rows if d["ring"] == r])
    line("all", rows)
    print(f"total time {time.time() - t0:.0f}s; wrote {OUT}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 14)
