"""Re-check every certificate in results/stage3_small_identities.json from scratch,
and write them out in readable form.

Usage:  python -m src.check_small_identities

For each stored certificate (configuration, kind of reducer, reducer, vector y)
this recomputes, without using anything the search stored except y and the
reducer's description:

  Ext      by counting extensions of each ring colouring into the free completion
           (not from the cached reducibility rounds);
  allowed  the ring colourings the reducer permits (all of them / those that
           extend with the contract collapsed / those constant on the merge);
  and checks, in exact integer arithmetic,
           B^T y = 0,  y >= 0 off Ext,  y >= 1 on allowed minus Ext.

It also re-checks that a contract passes RSST's conditions (`contract_problems`)
and that a merge passes `partition_is_safe`.

Writes results/stage3_small_identities.md: each certificate as a list of
entries, plus the list of colourings for which an extension must be shown.
For certificates with at most FULL_DETAIL non-zero entries it also writes an
explicit extension for each of those colourings and every non-empty sum, so
that the text is a complete proof given L004.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path

import numpy as np

from .counting import extension_counts, proper_noncrossing, relation_matrix
from .reducibility import canonical_colorings, contract_extends, contract_problems
from .rsst_format import parse
from .stage3_small_identities import partition_is_safe

RES = Path(__file__).resolve().parent.parent / "results"
FULL_DETAIL = 50


def extension(c, k):
    """Colours of the vertices r+1..n extending ring colouring k, or None."""
    col = {v + 1: k[v] for v in range(c.r)}
    inner = list(range(c.r + 1, c.n + 1))

    def go(i):
        if i == len(inner):
            return True
        v = inner[i]
        for colour in range(4):
            if all(col.get(z) != colour for z in c.adj[v]):
                col[v] = colour
                if go(i + 1):
                    return True
                del col[v]
        return False

    if not go(0):
        return None
    assert all(col[v] != col[z] for v in col for z in c.adj[v])
    return tuple(col[v] for v in inner)


def allowed_set(c, kind: str, reducer: str) -> np.ndarray:
    cols = canonical_colorings(c.r)
    if kind == "alone":
        return np.ones(len(cols), dtype=bool)
    if kind == "merge":
        blocks = [tuple(int(v) for v in b.split("~")) for b in reducer.split()]
        used = [v for b in blocks for v in b]
        assert len(set(used)) == len(used) and all(1 <= v <= c.r for v in used)
        tau = tuple(sorted([tuple(v - 1 for v in b) for b in blocks]
                           + [(v,) for v in range(c.r) if v + 1 not in used]))
        assert tau in set(tuple(sorted(p)) for p in proper_noncrossing(c.r)), "not proper non-crossing"
        assert partition_is_safe(c, tau), (c.index, reducer)
        return np.array([all(len({k[v - 1] for v in b}) == 1 for b in blocks) for k in cols])
    if kind == "contract":
        X = [tuple(e) for e in ast.literal_eval(reducer)]
        assert contract_problems(c.n, c.r, c.adj, X) == [], (c.index, X)
        return np.array([contract_extends(c.n, c.r, c.adj, X, k) is True for k in cols])
    raise ValueError(kind)


def check_one(c, kind: str, reducer: str, y) -> dict:
    r = c.r
    cols = canonical_colorings(r)
    y = [int(v) for v in y]
    assert len(y) == len(cols)
    ext = extension_counts(c) > 0
    allowed = allowed_set(c, kind, reducer)
    # the three conditions, straight from the definitions
    for sigma in proper_noncrossing(r):
        total = sum(y[i] for i, k in enumerate(cols) if all(len({k[p] for p in b}) == 1 for b in sigma))
        assert total == 0, (c.index, kind, sigma)
    assert all(y[i] >= 0 for i in range(len(cols)) if not ext[i])
    assert all(y[i] >= 1 for i in range(len(cols)) if allowed[i] and not ext[i])
    assert any(allowed[i] and not ext[i] for i in range(len(cols)))
    B = relation_matrix(r)
    nz = np.array([v != 0 for v in y])
    witnesses = [i for i in range(len(cols)) if y[i] < 0 or (allowed[i] and ext[i])]
    return dict(cols=cols, y=y, ext=ext, allowed=allowed, witnesses=witnesses,
                nonzero=int(nz.sum()), largest=max(abs(v) for v in y),
                sums=int((B[nz].sum(axis=0) > 0).sum()), terms=int(B[nz].sum()))


def show(k) -> str:
    return "".join("abcd"[v] for v in k)


def main() -> None:
    vectors = json.loads((RES / "stage3_small_identities.json").read_text())
    cfgs = parse()
    out = ["# Smallest identity certificates found", "",
           "Written by `python -m src.check_small_identities`; every certificate below passed its",
           "exact check. Ring colourings are written as words in a, b, c, d, one letter per ring",
           "vertex 1, 2, …, r, up to renaming the colours. See `lemmas/L004-counting-relations.md`.", ""]
    n = 0
    for key in sorted(vectors, key=lambda s: (int(s.split(":")[0]), s)):
        index, kind = key.split(":")
        c = cfgs[int(index) - 1]
        reducer = vectors[key]["reducer"]
        d = check_one(c, kind, reducer, vectors[key]["y"])
        n += 1
        cols, y = d["cols"], d["y"]
        title = {"alone": "no reducer", "merge": f"merge ring vertices {reducer}",
                 "contract": f"contract {reducer}"}[kind]
        out += [f"## Configuration {index} (ring size {c.r}): {title}", "",
                f"{d['nonzero']} non-zero entries, largest {d['largest']}; "
                f"{len(d['witnesses'])} extension witnesses; {d['sums']} non-empty sums with {d['terms']} terms.", "",
                "Positive entries: " + ", ".join(f"{y[i]}·{show(cols[i])}" if y[i] != 1 else show(cols[i])
                                                 for i in range(len(y)) if y[i] > 0), "",
                "Negative entries (each must extend into the configuration): "
                + ", ".join(f"{-y[i]}·{show(cols[i])}" if y[i] != -1 else show(cols[i])
                            for i in range(len(y)) if y[i] < 0), ""]
        if d["nonzero"] <= FULL_DETAIL:
            out += [f"Extensions (colours of vertices {c.r + 1} to {c.n}): "
                    + "; ".join(f"{show(cols[i])} by {show(extension(c, cols[i]))}" for i in d["witnesses"]) + ".", "",
                    "Sums (blocks of the partition: colourings with their entries; partitions not listed have none):", ""]
            for sigma in proper_noncrossing(c.r):
                members = [i for i in range(len(y)) if y[i]
                           and all(len({cols[i][q] for q in b}) == 1 for b in sigma)]
                if members:
                    assert sum(y[i] for i in members) == 0
                    name = " ".join("{" + ",".join(str(q + 1) for q in b) + "}" for b in sigma if len(b) > 1)
                    out.append(f"- {name or 'nothing merged'}: "
                               + " ".join(f"{y[i]:+d}·{show(cols[i])}" for i in members))
            out.append("")
        if kind != "alone":
            al = [i for i in range(len(y)) if d["allowed"][i]]
            out += [f"The reducer allows {len(al)} ring colourings. "
                    f"Of these, {sum(1 for i in al if d['ext'][i])} extend into the configuration: "
                    + ", ".join(show(cols[i]) for i in al if d["ext"][i]) + ". "
                    f"The other {sum(1 for i in al if not d['ext'][i])} all have a positive entry: "
                    + ", ".join(show(cols[i]) for i in al if not d["ext"][i]) + ".", ""]
        print(f"configuration {index:>3} {kind:>8}: ok  ({d['nonzero']} non-zero, largest {d['largest']}, "
              f"{len(d['witnesses'])} witnesses, {d['sums']} sums, {d['terms']} terms)")
    (RES / "stage3_small_identities.md").write_text("\n".join(out), encoding="utf-8")
    print(f"{n} certificates re-checked from scratch")


if __name__ == "__main__":
    main()
