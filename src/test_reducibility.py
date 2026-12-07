"""Quick checks. Run with:  python -m src.test_reducibility"""
from .reducibility import (canonical_colorings, contract_problems, extendable_ids,
                           kempe_orbits, maximal_consistent)
from .rsst_format import parse, validate


def main() -> None:
    cfgs = parse()
    assert len(cfgs) == 633
    assert not any(validate(c) for c in cfgs)
    # number of proper 4-colorings of the r-cycle up to renaming colors
    assert [len(canonical_colorings(r)) for r in (6, 7, 8)] == [31, 91, 274]
    # the Birkhoff diamond: 16 of 31 ring colorings extend; Kempe swaps kill the rest
    for c in cfgs[:8]:
        ext = extendable_ids(c.n, c.r, c.adj)
        b = int(maximal_consistent(c.r, ext, kempe_orbits(c.r)).sum())
        assert (len(ext), b) == (c.a, c.b), c.index
    # contract side conditions: the real contracts pass, broken ones are caught
    c = next(c for c in cfgs if len(c.contract) == 4)
    assert contract_problems(c.n, c.r, c.adj, c.contract) == []
    x, y = c.contract[0]
    z = next(w for w in c.adj[x] if w in c.adj[y])          # x, y, z is a triangle
    assert any("sparse" in p for p in contract_problems(c.n, c.r, c.adj, [(x, y), (y, z)]))
    assert any("ring edge" in p for p in contract_problems(c.n, c.r, c.adj, [(1, 2)]))
    # four sparse non-ring edges of configuration 15 with no triad (found by random search)
    c = cfgs[14]
    assert contract_problems(c.n, c.r, c.adj, [(2, 13), (8, 15), (12, 13), (12, 15)]) == ["|X| = 4 but no triad"]
    print("ok")


if __name__ == "__main__":
    main()
