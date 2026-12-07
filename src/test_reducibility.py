"""Quick checks. Run with:  python -m src.test_reducibility"""
import copy

from .certificate import generate, verify
from .reducibility import (canonical_colorings, contract_problems, extendable_ids,
                           kempe_orbits, maximal_consistent)
from .free_completion import build, interior_rotation, sub_configurations
from .rsst_format import parse, validate
from .stage2_features import appears_in, config_code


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
    # Stage 2 tools: the builder reproduces known free completions, and a
    # configuration with one vertex deleted is found inside its parent
    for c in cfgs[::40]:
        d = build(*interior_rotation(c))
        assert d is not None and (d.n, d.r) == (c.n, c.r) and config_code(d) == config_code(c)
        assert appears_in(c, c)
        subs = list(sub_configurations(c))
        assert subs and all(appears_in(sub, c) and not appears_in(c, sub) for _, sub in subs[:5])
    # Stage 3: certificates. A generated certificate verifies; corrupted ones do not.
    cert = generate(cfgs[0])
    assert verify(cert) == []
    for damage in (lambda t: t["steps"][0]["lines"].pop(),
                   lambda t: t["steps"].pop(0),
                   lambda t: t["steps"][-1]["lines"][0].update(swap=[0]),
                   lambda t: t["steps"][2]["lines"][0].update(result=[0, 1, 0, 1, 0, 1]),
                   lambda t: t["extendable"][0].update(interior={k: 0 for k in t["extendable"][0]["interior"]}),
                   lambda t: t["symmetries"].__setitem__(1, t["symmetries"][1][:2] + t["symmetries"][1][2:][::-1])):
        t = copy.deepcopy(cert)
        damage(t)
        assert verify(t), "a corrupted certificate was accepted"
    assert generate(cfgs[3]) is None            # configuration 4 is not D-reducible
    print("ok")


if __name__ == "__main__":
    main()
