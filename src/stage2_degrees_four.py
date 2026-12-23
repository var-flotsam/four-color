"""Stage 2 follow-up: four-edge contracts for the open degree-lowered configurations.

Usage:  python -m src.stage2_degrees_four [max_ring] [state_dir]
        python -m src.stage2_degrees_four verify
        python -m src.stage2_degrees_four check [max_ring] [state_dir]
        python -m src.stage2_degrees_four merge [max_ring]

Reads results/stage2_degrees_followup.csv, takes the rows with result "open"
whose lowered configuration has ring size at most max_ring (default 12; the
ring-13 rows need the ring-13 Kempe table and are left alone), rebuilds each
lowered configuration exactly as src/stage2_degrees_followup.py does, recomputes
the maximal consistent set, and searches every set X of 1 to 4 non-ring edges
that meets RSST's side conditions (reducibility.contract_problems) for one such
that no surviving colouring extends with X collapsed.

Two things are recorded for every candidate set, so the outcome does not rest
on the search loop alone:

* a set that is rejected is rejected by a *witness*: a surviving ring colouring
  together with an explicit 4-colouring of the whole free completion that is
  constant on every edge of X and proper on every other edge. The colouring is
  found by `collapsed_colouring` (written here, independent of
  reducibility.contract_extends) and checked edge by edge by `witness_ok`;
  reducibility.contract_extends must agree that the survivor extends.
* a set that is accepted is re-verified by `verify_contract`: contract_problems
  returns no problem, and for *every* survivor both contract_extends and
  collapsed_colouring say that it does not extend.

What a finished search without a contract shows is only: no contract of at most
4 edges meeting RSST's side conditions, as this repository's checker reads
them. It does not show that the configuration is irreducible.

Progress is written to state_dir (default .cache/stage2_degrees_four) after
every CHUNK candidate sets, so an interrupted run resumes; the witnesses are
kept there too (one line per candidate set). Writes
results/stage2_degrees_four.csv.

Vertex numbers: the column "vertex" (here and in stage2_degrees_followup.csv)
is the number of the lowered vertex in the *parent* (ring 1..r+1, then the
configuration). Contracts are written in the numbering of the *lowered*
configuration as free_completion.build returns it (ring 1..r, then the
configuration); for the two ring-12 rows a configuration vertex u of the
lowered configuration is the parent's vertex u + 1.

`verify` reads results/stage2_degrees_four.csv and re-checks every contract in
it from scratch (verify_contract, every survivor, both routines), without the
search loop. `check` re-reads the stored witnesses of the sets rejected before
the search stopped. `merge`: the test of src.stage3_merge_only (does some safe
merge of ring vertices have all its constant colourings extending?).
"""
from __future__ import annotations

import csv
import json
import sys
import time
from itertools import combinations
from pathlib import Path

import numpy as np

from .free_completion import build, interior_rotation
from .reducibility import (CACHE, canonical_colorings, contract_extends, contract_problems,
                           extendable_ids, kempe_orbits, maximal_consistent)
from .rsst_format import Config, parse

RES = Path(__file__).resolve().parent.parent / "results"
CHUNK = 500          # candidate sets between two checkpoints
FIELDS = ["index", "vertex", "new_ring", "survivors", "candidate_sets", "sets_tested",
          "contract", "result", "seconds", "peak_mb"]


def peak_mb() -> float:
    """Peak resident memory of this process in MiB (0 where it cannot be read)."""
    try:
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    except ImportError:
        return 0.0


def lowered(c: Config, v: int) -> Config:
    """The configuration c with the degree of v lowered by one: the first outside
    neighbour of v is dropped (the same construction as stage2_degrees_followup)."""
    rot, inside = interior_rotation(c)
    outside = [i for i, x in enumerate(rot[v]) if x not in inside]
    rot2 = dict(rot)
    rot2[v] = [x for i, x in enumerate(rot[v]) if i != outside[0]]
    return build(rot2, inside)


def non_ring_edges(c: Config) -> list[tuple[int, int]]:
    return sorted({(min(i, v), max(i, v)) for i in range(1, c.n + 1) for v in c.adj[i]
                   if not (i <= c.r and v <= c.r)})


def candidate_sets(c: Config, size: int):
    """The sets of `size` non-ring edges that pass contract_problems, in the
    order of itertools.combinations over the sorted edge list."""
    for X in combinations(non_ring_edges(c), size):
        if not contract_problems(c.n, c.r, c.adj, list(X)):
            yield X


def collapsed_colouring(c: Config, X, ring_col) -> list[int] | None:
    """A 4-colouring col[1..n] of the free completion with col[i] = ring_col[i-1]
    on the ring, equal colours at the two ends of every edge of X and different
    colours at the two ends of every other edge; None if there is none.
    Plain backtracking over the vertices; does not use contract_extends."""
    n, r = c.n, c.r
    same = {frozenset(e) for e in X}
    col = [-1] * (n + 1)
    for i in range(1, r + 1):
        col[i] = ring_col[i - 1]
    for i in range(1, r + 1):
        for j in c.adj[i]:
            if j <= r and (col[i] == col[j]) != (frozenset((i, j)) in same):
                return None
    # interior order: most constrained first (static: breadth-first from the ring)
    order, seen = [], set(range(1, r + 1))
    frontier = list(range(1, r + 1))
    while frontier:
        nxt = []
        for u in frontier:
            for w in c.adj[u]:
                if w not in seen:
                    seen.add(w)
                    order.append(w)
                    nxt.append(w)
        frontier = nxt
    assert len(order) == n - r

    def rec(k: int) -> bool:
        if k == len(order):
            return True
        u = order[k]
        forced, forbidden = -1, 0
        for w in c.adj[u]:
            if col[w] < 0:
                continue
            if frozenset((u, w)) in same:
                if forced not in (-1, col[w]):
                    return False
                forced = col[w]
            else:
                forbidden |= 1 << col[w]
        for a in ((forced,) if forced >= 0 else range(4)):
            if not forbidden >> a & 1:
                col[u] = a
                if rec(k + 1):
                    return True
        col[u] = -1
        return False

    return col[1:] if rec(0) else None


def witness_ok(c: Config, X, col, survivor_set) -> bool:
    """Edge-by-edge check of a witness: col (colours of vertices 1..n) is constant
    on the edges of X, proper on all other edges, and its ring part, renamed so
    that colours appear in order of first use, is a surviving colouring."""
    same = {frozenset(e) for e in X}
    if len(col) != c.n or any(a not in (0, 1, 2, 3) for a in col):
        return False
    for i in range(1, c.n + 1):
        for j in c.adj[i]:
            if i not in c.adj[j]:
                return False
            if (col[i - 1] == col[j - 1]) != (frozenset((i, j)) in same):
                return False
    names: dict[int, int] = {}
    ring = tuple(names.setdefault(a, len(names)) for a in col[:c.r])
    return ring in survivor_set


def verify_contract(c: Config, X, surv) -> list[str]:
    """Independent re-check of a contract: empty list if contract_problems finds
    nothing and no colouring in `surv` extends with X collapsed, by both
    contract_extends and collapsed_colouring (every survivor is tried)."""
    bad = list(contract_problems(c.n, c.r, c.adj, list(X)))
    for s in surv:
        a = contract_extends(c.n, c.r, c.adj, list(X), s)
        b = collapsed_colouring(c, X, s)
        if a is not False:
            bad.append(f"contract_extends: survivor {s} gives {a}")
        if b is not None:
            bad.append(f"collapsed_colouring: survivor {s} extends")
    return bad


def test_set(c: Config, X, surv, survivor_set, hits: dict[int, int]):
    """None if no survivor extends with X collapsed (checked for every survivor,
    with both routines); otherwise (survivor position, colouring) of a checked witness.
    Survivors that were witnesses before are tried first."""
    first = sorted(hits, key=lambda j: -hits[j])[:50]
    tried = set(first)
    for j in first + [j for j in range(len(surv)) if j not in tried]:
        col = collapsed_colouring(c, X, surv[j])
        if col is None:
            continue
        assert witness_ok(c, X, col, survivor_set), (X, surv[j])
        assert contract_extends(c.n, c.r, c.adj, list(X), surv[j]) is True, (X, surv[j])
        hits[j] = hits.get(j, 0) + 1
        return j, col
    assert not verify_contract(c, X, surv), X
    return None


def setup(index: int, vertex: int):
    c = lowered(parse()[index - 1], vertex)
    B = maximal_consistent(c.r, extendable_ids(c.n, c.r, c.adj), kempe_orbits(c.r))
    canon = canonical_colorings(c.r)
    surv = [canon[i] for i in np.flatnonzero(B)]
    return c, surv


def search(index: int, vertex: int, state_dir: Path, expected_survivors: int | None = None,
           max_size: int = 4, log=print) -> dict:
    """Search one lowered configuration; resumes from state_dir if a run was cut off."""
    t0 = time.time()
    c, surv = setup(index, vertex)
    if expected_survivors is not None:
        assert len(surv) == expected_survivors, (len(surv), expected_survivors)
    survivor_set = set(surv)
    cands = [X for s in range(1, max_size + 1) for X in candidate_sets(c, s)]
    per_size = {s: sum(1 for X in cands if len(X) == s) for s in range(1, max_size + 1)}
    log(f"{index} at {vertex}: ring {c.r}, {c.n - c.r} vertices, {len(surv)} survivors, "
        f"{len(non_ring_edges(c))} non-ring edges, candidate sets by size {per_size}, "
        f"peak {peak_mb():.0f} MB")

    state_dir.mkdir(parents=True, exist_ok=True)
    sf = state_dir / f"state_{index}_{vertex}.json"
    wf = state_dir / f"witnesses_{index}_{vertex}.jsonl"
    state = dict(tested=0, seconds=0.0, contract=None, hits={})
    if sf.exists():
        state = json.loads(sf.read_text())
        assert state["candidates"] == len(cands) and state["survivors"] == len(surv)
        log(f"  resuming after {state['tested']} sets")
    # keep only the witness lines the checkpoint vouches for
    lines = wf.read_text().splitlines()[:state["tested"]] if wf.exists() else []
    assert len(lines) == state["tested"] - (1 if state["contract"] else 0), "witness file is short"
    wf.write_text("".join(x + "\n" for x in lines))
    hits = {int(k): v for k, v in state["hits"].items()}
    t1 = time.time()

    def save():
        state.update(candidates=len(cands), survivors=len(surv), hits=hits,
                     seconds=state["seconds"] + time.time() - save.t)
        save.t = time.time()
        tmp = sf.with_suffix(".tmp")
        tmp.write_text(json.dumps(state))
        tmp.replace(sf)
    save.t = t1

    with wf.open("a") as out:
        while state["contract"] is None and state["tested"] < len(cands):
            X = cands[state["tested"]]
            w = test_set(c, X, surv, survivor_set, hits)
            if w is None:
                state["contract"] = [list(e) for e in X]
            else:
                out.write(json.dumps(dict(X=X, survivor=surv[w[0]], colouring=w[1])) + "\n")
            state["tested"] += 1
            if state["tested"] % CHUNK == 0 or state["contract"] or state["tested"] == len(cands):
                out.flush()
                save()
                log(f"  {state['tested']} of {len(cands)} sets, {state['seconds']:.0f} s")
    X = state["contract"]
    if X:
        X = [tuple(e) for e in X]
        bad = verify_contract(c, X, surv)
        assert not bad, bad
        result = f"C{len(X)}"
    else:
        result = f"no contract of at most {max_size} edges"
    return dict(index=index, vertex=vertex, new_ring=c.r, survivors=len(surv),
                candidate_sets=len(cands), sets_tested=state["tested"],
                contract=" ".join(f"{a}-{b}" for a, b in X) if X else "", result=result,
                seconds=round(state["seconds"] + (t1 - t0)), peak_mb=round(peak_mb()))


def check_witnesses(index: int, vertex: int, state_dir: Path) -> tuple[int, int]:
    """Re-read the stored witnesses (one per candidate set rejected before the
    search stopped, in search order) and check each with witness_ok.
    Returns (witness lines, witnesses that pass)."""
    c, surv = setup(index, vertex)
    survivor_set = set(surv)
    cands = [X for s in range(1, 5) for X in candidate_sets(c, s)]
    lines = (state_dir / f"witnesses_{index}_{vertex}.jsonl").read_text().splitlines()
    good = 0
    for X, line in zip(cands, lines):
        w = json.loads(line)
        if tuple(tuple(e) for e in w["X"]) == X and tuple(w["survivor"]) in survivor_set \
                and tuple(w["colouring"][:c.r]) == tuple(w["survivor"]) \
                and witness_ok(c, X, w["colouring"], survivor_set):
            good += 1
    return len(lines), good


def verify_rows() -> int:
    """Re-check every contract in results/stage2_degrees_four.csv; 0 if all hold."""
    worst = 0
    for r in csv.DictReader((RES / "stage2_degrees_four.csv").open()):
        if not r["contract"]:
            print(f"{r['index']} at {r['vertex']}: no contract stored, nothing to verify")
            continue
        c, surv = setup(int(r["index"]), int(r["vertex"]))
        X = [tuple(int(x) for x in e.split("-")) for e in r["contract"].split()]
        bad = verify_contract(c, X, surv)
        if len(surv) != int(r["survivors"]) or c.r != int(r["new_ring"]):
            bad.append("survivor count or ring size differs from the stored row")
        print(f"{r['index']} at {r['vertex']}: contract {r['contract']}: "
              + ("side conditions hold and none of the "
                 f"{len(surv)} surviving colourings extends" if not bad else f"FAILS: {bad[:3]}"),
              flush=True)
        worst |= bool(bad)
    return worst


def merge_alone(index: int, vertex: int) -> dict:
    """The test of src.stage3_merge_only on the lowered configuration."""
    from .stage3_merge_only import merges_alone
    c = lowered(parse()[index - 1], vertex)
    ext = np.zeros(len(canonical_colorings(c.r)), dtype=bool)
    ext[extendable_ids(c.n, c.r, c.adj)] = True
    n_safe, found = merges_alone(c, ext)
    return dict(index=index, vertex=vertex, safe_merges=n_safe, merges_that_work_alone=len(found),
                best=found[0] if found else None)


def open_rows(max_ring: int) -> list[dict]:
    rows = csv.DictReader((RES / "stage2_degrees_followup.csv").open())
    return [r for r in rows if r["result"] == "open" and int(r["new_ring"]) <= max_ring]


def main(argv: list[str]) -> int:
    mode = argv[0] if argv and argv[0] in ("verify", "merge", "check") else "search"
    rest = argv[1:] if mode != "search" else argv
    max_ring = int(rest[0]) if rest else 12
    state_dir = Path(rest[1]) if len(rest) > 1 else CACHE / "stage2_degrees_four"
    rows = open_rows(max_ring)
    if mode == "verify":
        return verify_rows()
    if mode == "merge":
        for r in rows:
            print(merge_alone(int(r["index"]), int(r["vertex"])), flush=True)
        return 0
    if mode == "check":
        for r in rows:
            n, good = check_witnesses(int(r["index"]), int(r["vertex"]), state_dir)
            print(f"{r['index']} at {r['vertex']}: {good} of {n} rejected sets have a witness that passes",
                  flush=True)
        return 0
    out = []
    for r in rows:
        out.append(search(int(r["index"]), int(r["vertex"]), state_dir, int(r["survivors"]),
                          log=lambda s: print(s, flush=True)))
        print(out[-1], flush=True)
    with (RES / "stage2_degrees_four.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")     # as the other files in results/
        w.writeheader()
        w.writerows(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
