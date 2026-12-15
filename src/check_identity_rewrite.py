"""Independent re-check of the rewritings of certificates as combinations of chord lifts.

Usage:  python -m src.check_identity_rewrite

Reads results/stage3_identity_rewrite.json and results/stage3_identity_rewrite_r10.json
(written by cloud sessions, see notes/cloud-rewrite-158.md and notes/cloud-rewrite-77.md)
and uses nothing from the modules that produced them. For every stored combination it

  1. rebuilds each term from its written description alone (the four words of the
     four-term identity, the ring vertices S, the chords D, the sign), by the
     definition of a chord lift in the docstring of stage3_identity_generators;
  2. checks that each term is an identity (B^T g = 0, integers);
  3. checks that  sum of coefficient * term  equals the stored certificate y of
     results/stage3_small_identities.json, in exact fractions, on every colouring.

Light: a few seconds, one process.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from .stage3_identity_generators import FACT, canon, colourings, relations

RES = Path(__file__).resolve().parent.parent / "results"


def word(s: str):
    return tuple("abcd".index(c) for c in s)


def term_vector(r: int, cols, term) -> list[int]:
    m = term["m"]
    z = {word(s): int(v) for s, v in term["identity"].items()}
    assert all(len(k) == m and canon(k) == k for k in z)
    S = [v - 1 for v in term["S"]] if term["S"] is not None else list(range(r))
    assert len(S) == m and S == sorted(set(S)) and (term["S"] is not None or m == r)
    D = [(u - 1, v - 1) for u, v in term["D"]]
    out = []
    for k in cols:
        sub = tuple(k[v] for v in S)
        if any(sub[j] == sub[j - 1] for j in range(m)) or any(k[u] == k[v] for u, v in D):
            out.append(0)
            continue
        zi = z.get(canon(sub), 0)
        out.append(int(term["sign"]) * zi * FACT[4 - len(set(sub))] // FACT[4 - len(set(k))])
    return out


def chords_ok(r: int, S, D) -> bool:
    """every chord joins two non-adjacent ring vertices, lies inside one cap between consecutive
    vertices of S, and no two chords cross"""
    for u, v in D:
        if (u - v) % r in (0, 1, r - 1):
            return False
        inside = False
        for t in range(len(S)):
            a, b = S[t], S[(t + 1) % len(S)]
            gap = (b - a) % r
            if (u - a) % r <= gap and (v - a) % r <= gap and not {u, v} == {a, b}:
                inside = True
        if not inside:
            return False
    for (a, b) in D:
        for (c, d) in D:
            a_, b_ = sorted((a, b))
            if a_ < c < b_ < d or a_ < d < b_ < c:
                return False
    return True


def main() -> None:
    cert = json.loads((RES / "stage3_small_identities.json").read_text())
    cache: dict[int, tuple] = {}
    n = 0
    for name in ("stage3_identity_rewrite.json", "stage3_identity_rewrite_r10.json"):
        path = RES / name
        if not path.exists():
            continue
        store = json.loads(path.read_text())
        for key, d in store.items():
            combos = []
            for field in ("best", "best_integer"):
                if d.get(field):
                    combos.append((field, d[field]["terms"]))
            for i, c in enumerate(d.get("combinations", [])):
                combos.append((f"combination {i + 1} ({c.get('kind', '')})", c["terms"]))
            r = d["ring"]
            if r not in cache:
                cols = colourings(r)
                cache[r] = (cols, relations(r, cols))
            cols, B = cache[r]
            y = cert[key]["y"]
            assert len(y) == len(cols)
            for label, terms in combos:
                total = [Fraction(0)] * len(cols)
                for t in terms:
                    g = term_vector(r, cols, t)
                    assert any(g), (key, label, "a term is zero")
                    assert not (np.array(g, dtype=np.int64) @ B).any(), (key, label, "a term is not an identity")
                    if t["S"] is not None:
                        assert chords_ok(r, [v - 1 for v in t["S"]], [(u - 1, v - 1) for u, v in t["D"]]), (key, label, t)
                    c = Fraction(t["coefficient"])
                    assert c != 0
                    total = [a + c * b for a, b in zip(total, g)]
                assert all(a == b for a, b in zip(total, y)), (key, label, "the combination is not the certificate")
                dens = sorted({Fraction(t["coefficient"]).denominator for t in terms})
                print(f"{name}  {key:9s} ring {r:2d}  {label}: {len(terms)} terms, denominators {dens}: ok")
                n += 1
    print(f"{n} combinations re-checked from their written terms")


if __name__ == "__main__":
    main()
