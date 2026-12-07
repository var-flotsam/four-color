"""Check lemma L004 by computer.

Usage:  python -m src.check_lemma_L004 [max_ring]

1. Theorem A on real graphs: for every configuration with ring size at most
   max_ring (default 10), the extension counts of the free completion, and of
   the free completion with its RSST contract collapsed, are B c for an integer
   vector c.
2. Control: a ring with two crossing chords is not disc-planar and its counts are
   not in the column space of B; with non-crossing chords they are.
3. Sizes: |NCP(r)| are the Riordan numbers, and B has full column rank.
"""
from __future__ import annotations

import sys

import numpy as np

from .counting import extension_counts, proper_noncrossing, rank_mod_p, relation_matrix
from .reducibility import canonical_colorings
from .rsst_format import parse

RIORDAN = {3: 1, 4: 3, 5: 6, 6: 15, 7: 36, 8: 91, 9: 232, 10: 603, 11: 1585}


def in_span(B: np.ndarray, n: np.ndarray) -> bool:
    """Is n = B c for an integer vector c? (least squares, then an exact test)"""
    coef, *_ = np.linalg.lstsq(B.astype(float), n.astype(float), rcond=None)
    return bool((B.astype(np.int64) @ np.rint(coef).astype(np.int64) == n).all())


def main(max_ring: int = 10) -> None:
    for r in range(3, max_ring + 1):
        B = relation_matrix(r)
        assert B.shape == (len(canonical_colorings(r)), RIORDAN[r])
        assert len(set(proper_noncrossing(r))) == RIORDAN[r]
        assert rank_mod_p(B) == RIORDAN[r]
    print(f"sizes and ranks correct for ring sizes 3 to {max_ring}")
    for r in range(5, min(max_ring, 9) + 1):
        cols = canonical_colorings(r)
        B = relation_matrix(r)
        count = lambda chords: np.array([int(all(k[a] != k[b] for a, b in chords)) for k in cols])
        assert not in_span(B, count([(0, 2), (1, 3)])) and not in_span(B, count([(1, 3), (2, 4)]))
        assert in_span(B, count([(0, 2), (2, 4)])) and in_span(B, count([(0, 2), (0, 3)]))
    print("control: crossing chords violate the relations, non-crossing chords satisfy them")
    plain = contracted = 0
    for c in parse():
        if c.r > max_ring:
            continue
        B = relation_matrix(c.r)
        assert in_span(B, extension_counts(c)), f"configuration {c.index}"
        plain += 1
        if c.contract:
            m = extension_counts(c, contract=True)
            assert m[0] >= 0 and in_span(B, m), f"configuration {c.index} with contract"
            contracted += 1
    print(f"Theorem A holds for {plain} free completions and {contracted} contracted ones "
          f"(ring size at most {max_ring})")
    print("L004 checks passed")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
