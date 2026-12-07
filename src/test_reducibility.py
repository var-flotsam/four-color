"""Quick checks. Run with:  python -m src.test_reducibility"""
import copy

from .certificate import generate, verify
from .reducibility import (canonical_colorings, contract_extends, contract_problems, extendable_ids,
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
    # Stage 3: grouped lines. The table "swap set U settles pattern m" agrees with
    # the direct definition: U is a union of blocks of m exactly when U takes the
    # same value on any two arcs that no chord of m separates.
    from .stage3_grouping import cover_table, greedy_cover
    from .reducibility import noncrossing_matchings
    import numpy as np

    def separated(m, a, b):                     # chord (p, q) cuts off arcs p+1..q
        return any((min(p, q) < a <= max(p, q)) != (min(p, q) < b <= max(p, q)) for p, q in m)

    for k in range(1, 5):
        U, M = cover_table(k)
        assert M.shape[1] == len(noncrossing_matchings(k)) and M.any(axis=0).all()
        for mi, m in enumerate(noncrossing_matchings(k)):
            for u in range(2, 1 << (2 * k), 2):
                bits = [(u >> a) & 1 for a in range(2 * k)]
                union = all(bits[a] == bits[b] for a in range(2 * k) for b in range(a)
                            if not separated(m, a, b))
                row = np.flatnonzero((U == bits).all(axis=1))
                assert union == (len(row) == 1 and bool(M[row[0], mi]))
    assert greedy_cover(np.array([[1, 1, 0], [0, 0, 1], [1, 0, 1]], dtype=bool)) == 2
    assert greedy_cover(np.array([[1, 1, 0], [1, 0, 0]], dtype=bool)) is None
    # Stage 3: families. Needs the round tables (python -m src.stage3_grouping 7).
    from itertools import combinations
    from .certificate import _arcs, _blocks, canon, change_edges, swap
    from .reducibility import CACHE, _raw_table
    from .stage3_families import stretch_cover, tables
    from .stage3_grouping import grouped_lines, rounds_for_ring
    from .stage3_shared_steps import steps_for
    for index, r in ((1, 6), (2, 7)):
        rounds_for_ring(r)
        rnd = np.load(CACHE / f"rounds_r{r}.npz")[str(index)]
        cols = canonical_colorings(r)
        idx = {c: i for i, c in enumerate(cols)}
        perm, pre, emask = tables(r)
        for i, c in enumerate(cols):            # rotation table and change-edge masks
            assert all(perm[a][i] == idx[canon(c[a:] + c[:a])] for a in range(r))
            assert all(sorted(change_edges(c, s)) == [j for j in range(r) if emask[i, s] >> j & 1]
                       for s in range(3))
        # a stretch cover is valid: no family holds a survivor, every good colouring
        # is among the latest members of a chosen family
        *_, keys = stretch_cover(rnd, perm, pre, r, want_keys=True)
        covered = np.zeros(len(cols), dtype=bool)
        for key in keys:
            a, L = divmod(key >> 32, r + 1)
            code = key & 0xFFFFFFFF
            if a == r:
                covered[code] = True
                continue
            rep = next(i for i in range(len(cols)) if pre[L][perm[a][i]] == code)
            pat = canon((cols[rep][a:] + cols[rep][:a])[:L])
            members = [i for i, c in enumerate(cols) if canon((c[a:] + c[:a])[:L]) == pat]
            assert rnd[members].min() >= 0
            covered[[i for i in members if rnd[i] == rnd[members].max()]] = True
        assert (covered == (rnd >= 0)).all()
        # a step and its reach, recomputed on tuples from the definitions
        ucodes, ukeys = _raw_table(r)
        rd = lambda col: rnd[idx[canon(col)]]
        for i in np.flatnonzero(rnd > 0):
            x, t = cols[i], rnd[i]
            for s in range(3):
                res = steps_for(x, s, rnd, ucodes, ukeys)
                g = grouped_lines(x, s, (rnd >= 0) & (rnd < t), ucodes, ukeys)
                assert (res is None) == (g is None)
                if res is None:
                    continue
                assert res[0][0] == g
                ch = change_edges(x, s)
                arcs = _arcs(r, ch)
                arcset = lambda u: {a for a in range(1, len(ch)) if u >> (a - 1) & 1}
                verts = lambda u: {v for a in arcset(u) for v in arcs[a]}
                for lines, reach_t, reach_any, picks in res:
                    for m in noncrossing_matchings(len(ch) // 2):
                        blocks = [set(b) for b in _blocks(len(ch), m)]
                        assert any(all(b <= arcset(u) or not (b & arcset(u)) for b in blocks)
                                   for u in picks)
                    fam_t, fam_any = set(), set()
                    for size in range(len(ch)):
                        for A in combinations(range(1, len(ch)), size):
                            y = swap(x, s, {v for a in A for v in arcs[a]})
                            if all(0 <= rd(swap(y, s, verts(u))) < t for u in picks):
                                if rd(y) == t:
                                    fam_t.add(canon(y))
                                if rd(y) >= 1:
                                    fam_any.add(canon(y))
                    assert (len(fam_t), len(fam_any)) == (reach_t, reach_any)
    # L004: counting relations and certificates (full check: python -m src.check_lemma_L004)
    from .check_lemma_L004 import in_span
    from .counting import check_certificate, extension_counts, find_certificate, relation_matrix
    for index in (1, 2, 4):
        c = cfgs[index - 1]
        B = relation_matrix(c.r)
        counts = extension_counts(c)
        rnd = np.load(CACHE / f"rounds_r{c.r}.npz")[str(index)] if c.r <= 7 else None
        assert in_span(B, counts)
        if rnd is not None:
            assert ((counts > 0) == (rnd == 0)).all()
        if c.contract:
            m = extension_counts(c, contract=True)
            assert in_span(B, m)
            assert all((m[i] > 0) == (contract_extends(c.n, c.r, c.adj, c.contract, k) is True)
                       for i, k in enumerate(canonical_colorings(c.r)))
    cols6 = canonical_colorings(6)
    assert not in_span(relation_matrix(6), np.array([int(k[0] != k[2] and k[1] != k[3]) for k in cols6]))
    c8 = cfgs[7]                                 # configuration 8: reducible by one identity
    B = relation_matrix(8)
    ext = extension_counts(c8) > 0
    y, status = find_certificate(B, ext, ~ext)
    assert status == "found" and check_certificate(B, ext, ~ext, y)
    bad = y.copy()
    bad[int(np.flatnonzero(~ext)[0])] += 1       # breaks B^T y = 0
    assert not check_certificate(B, ext, ~ext, bad)
    assert not check_certificate(B, ext, ~ext, np.zeros(len(y), dtype=object))
    ext1 = extension_counts(cfgs[0]) > 0         # the Birkhoff diamond is not
    assert find_certificate(relation_matrix(6), ext1, ~ext1)[1] == "none"

    # smallest certificates, and reducers that merge ring vertices
    from .check_small_identities import allowed_set, check_one
    from .stage3_small_identities import (fewest_nonzero, lp_size, merge_is_safe, partition_is_safe,
                                          separated, surely_distinct, surely_distinct_simple)
    d1 = cfgs[0]
    assert merge_is_safe(d1, 2, 6) and merge_is_safe(d1, 3, 5)
    assert not merge_is_safe(d1, 1, 2)           # neighbours on the ring
    assert merge_is_safe(d1, 1, 4)               # 1-7-9-4 plus an outside edge would be a short circuit
    # configuration 3: ring vertex 1 has three interior neighbours, so 2 and 8 may be adjacent
    # outside (ring vertex 1 would then be a 5-vertex of the triangulation)
    assert sum(1 for v in cfgs[2].adj[1] if v > cfgs[2].r) == 3 and not merge_is_safe(cfgs[2], 2, 8)
    # the worked example of Lemma C: merging 2~6 and 3~5 in the diamond
    assert surely_distinct_simple(d1, 2, 3) and not surely_distinct_simple(d1, 3, 6)
    assert surely_distinct(d1, 3, 6) and surely_distinct(d1, 2, 5)
    assert partition_is_safe(d1, ((0,), (1, 5), (2, 4), (3,)))
    assert not partition_is_safe(d1, tuple((v,) for v in range(6)))         # nothing merged
    assert not partition_is_safe(cfgs[2], ((0,), (1, 7), (2,), (3,), (4,), (5,), (6,)))
    assert not separated(cfgs[2], 2, 8, closed=False)
    B6 = relation_matrix(6)
    allowed = allowed_set(d1, "merge", "2~6 3~5")
    assert int(allowed.sum()) == 5 and int((allowed & ~ext1).sum()) == 1
    assert lp_size(B6, ext1, ~ext1) is None      # agrees with find_certificate
    y, optimal = fewest_nonzero(B6, ext1, allowed & ~ext1, 30)
    assert optimal and sum(1 for v in y if v) == 6 and max(abs(int(v)) for v in y) == 1
    assert check_one(d1, "merge", "2~6 3~5", y)["nonzero"] == 6
    try:                                         # a merge of two ring neighbours must be refused
        allowed_set(d1, "merge", "1~2")
        raise SystemExit("merge of neighbours accepted")
    except AssertionError:
        pass
    # L005: the written certificates verify, and a corrupted one does not
    import json
    from .lemma_identities import cert_path, verify_certificate
    cert = json.loads(cert_path(5).read_text(encoding="utf-8"))
    verify_certificate(cert)
    for damage in ("entry", "extension", "safety"):
        bad = copy.deepcopy(cert)
        if damage == "entry":
            bad["entries"][next(iter(bad["entries"]))] += 1
        elif damage == "extension":
            key = next(iter(bad["extensions"]))
            bad["extensions"][key] = bad["extensions"][key][::-1] + "a"
        else:
            bad["safety"][0]["evidence"]["path"][1] = 11        # 1, 11 is not an edge
        try:
            verify_certificate(bad)
            raise SystemExit(f"corrupted certificate accepted ({damage})")
        except (AssertionError, KeyError, ValueError):
            pass
    print("ok")


if __name__ == "__main__":
    main()
