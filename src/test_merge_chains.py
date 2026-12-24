"""Tests of the checker for merge-and-chain certificates (src/check_merge_chains.py).

Usage:  python -m src.test_merge_chains        prints "ok" at the end

Needs no cache files. Six parts: small cases whose answer is known; the general facts
about swaps and sufficient families, compared with all matchings; the rule by which a reader sees that a
list of cases in notes/merge-chains-proofs.md is complete; the fact the Kempe
steps rest on, tried on the 4-colourings of a few real graphs; damaged certificates, each
of which must be refused for the right reason; and damaged files, the importer and the table.
"""
from __future__ import annotations

import contextlib
import copy
import csv
import io
import json
import shutil
import tempfile
from itertools import combinations, product
from pathlib import Path

from . import check_merge_chains as checker
from . import import_merge_chains as importer
from .check_merge_chains import (ROOT, SPLITS, Rejected, allowed_by_merge, allows, bracket_words, certificate_of_lines,
                                 certificate_text, change_edges, check, check_step, chords, contracted_colourings, judge, load,
                                 matchings, result, shape, standard, swapped_vertices)
from .rsst_format import parse
from .write_merge_chains import cases_of, complete_as_described


def ring_words(r: int) -> list[str]:
    return sorted({standard(w) for w in product("abcd", repeat=r) if all(w[i] != w[i - 1] for i in range(r))})


def refused(call, reason: str, what: str) -> None:
    try:
        call()
    except Rejected as e:
        assert e.reason == reason, f"{what}: refused as {e.reason} ({e}), expected {reason}"
        return
    raise AssertionError(f"{what}: accepted")


def ends_of(at, r: int) -> tuple[int, ...]:
    """The end edges of the swap at these ring vertices (or at all the others, which gives the same up to renaming)."""
    return tuple(i for i in range(1, r + 1) if (i in at) != (i % r + 1 in at))


def known_cases(cfgs) -> None:
    assert [len(bracket_words(2 * k)) for k in range(8)] == [1, 1, 2, 5, 14, 42, 132, 429]
    assert chords("(())()") == [(1, 2), (0, 3), (4, 5)]
    assert len(ring_words(6)) == 31 and standard("cacb") == "abac"
    # the 41 colourings of L006, counted there by hand; the 5 of the diamond in L004
    assert len(allowed_by_merge(10, [[1, 3, 5, 7, 9]])) == 41
    assert allowed_by_merge(6, [[2, 6], [3, 5]]) == {w for w in ring_words(6) if w[1] == w[5] and w[2] == w[4]}
    assert len(allowed_by_merge(6, [[2, 6], [3, 5]])) == 5
    # a contract: compare with the test used in Stage 1
    from .reducibility import contract_extends
    c = cfgs[3]
    X = [tuple(e) for e in c.contract]
    mine = {w[:c.r] for w in contracted_colourings(c, X)}
    assert mine == {w for w in ring_words(8) if contract_extends(c.n, c.r, c.adj, X, tuple("abcd".index(x) for x in w))}
    # extensions: compare with all colourings of the free completion of configuration 1
    extend = checker.extender(cfgs[0])
    every = {w[:6] for w in map("".join, product("abcd", repeat=10))
             if all(w[u - 1] != w[v - 1] for u in range(1, 11) for v in cfgs[0].adj[u])}
    assert {w for w in ring_words(6) if extend(w) is not None} == {w for w in every if standard(w) == w}
    # swaps: i-j is made at i+1..j, and the other vertices of the ring give the same colouring
    assert swapped_vertices((1, 3, 4, 6)) == [2, 3, 5, 6]
    assert result("ababab", "ac|bd", (1, 2)) == "abacac" and result("ababab", "ac|bd", (2, 3, 5, 6)) == "abcbad"
    # every Kempe step of the written proof L002, read as a step of this checker
    old = json.loads((ROOT / "lemmas" / "certificates" / "L002-config-001.json").read_text(encoding="utf-8"))
    word = lambda k: "".join("abcd"[x] for x in k)
    settled = {word(e["ring"]) for e in old["extendable"]}
    for number, st in enumerate(old["steps"], 1):
        swaps = {ends_of([v + 1 for v in ln["swap"]], 6): word(ln["result"]) for ln in st["lines"]}
        step = (word(st["colouring"]), SPLITS[st["split"]], list(swaps))
        assert check_step(step, 6, settled.__contains__, number)[1] == list(swaps.values())
        settled |= {step[0]} | {word(i["colouring"]) for i in st["images"]}
    assert settled == set(ring_words(6))


def families() -> None:
    """Swaps and families against the list of all matchings, for 2 to 14 change edges (ring size 14 has no more)."""
    for n in range(2, 15, 2):
        m = n // 2
        every = [{x: y for a, b in chords(w) for x, y in ((a, b), (b, a))} for w in sorted(bracket_words(n))]
        assert len(every) == len(matchings(n)) == [1, 2, 5, 14, 42, 132, 429][m - 1]
        arcs = lambda d: sum(1 << x for i, j in zip(d[::2], d[1::2]) for x in range(i + 1, j + 1))
        for size in range(2, n, 2):                        # allowed exactly if the ends are matched among themselves
            for d in combinations(range(n), size):
                at = arcs(d)
                for joined, blocks in zip(every, matchings(n)):
                    assert allows(blocks, at) == all(joined[x] in d for x in d)
        if m == 1:
            continue
        neighbours = [tuple(sorted((x, (x + 1) % n))) for x in range(n)]
        for x in range(n):
            window = [neighbours[(x + t) % n] for t in range(m)]
            fan = [tuple(sorted((x, (x + t) % n))) for t in range(1, n, 2)]
            assert shape(n, window) == "window" and shape(n, fan) == ("window" if m == 2 else "fan")
            for family in (window, fan):
                assert judge(n, tuple(map(arcs, family))) == (None, None)
                for k in range(m):                         # and nothing can be left out
                    fewer = family[:k] + family[k + 1:]
                    assert judge(n, tuple(map(arcs, fewer)))[0] is not None and shape(n, fewer) == "list"
        assert judge(n, (arcs((0, 2)),))[1] == 0           # an even distance: never matched


def cases() -> None:
    """The lists of cases in the proof texts: the reader's rule accepts them, and no list with a chord missing or added."""
    count = 0
    for n, family in ((6, ((2, 3), (3, 4), (1, 2, 4, 5))), (8, ((0, 1), (1, 2), (2, 3), (0, 1, 6, 7), (0, 1, 2, 3, 4, 7))),
                      (8, ((0, 1), (1, 2), (2, 3), (0, 1, 6, 7)))):
        every = [{frozenset(p) for p in chords(w)} for w in bracket_words(n)]
        if not all(any(all(any(p <= set(d) and x in p for p in m) for x in d) for d in family) for m in every):
            continue
        paths = [path for path, _ in cases_of(n, family)]
        assert complete_as_described(n, paths)
        for i, path in enumerate(paths):
            rest = paths[:i] + paths[i + 1:]
            assert not complete_as_described(n, rest) and not complete_as_described(n, paths + [path])
            for j, (x, y) in enumerate(path):
                for z in range(n):                         # another partner, possible or not
                    if z != y:
                        assert not complete_as_described(n, rest + [path[:j] + ((x, z),) + path[j + 1:]])
            count += 1
    assert not complete_as_described(4, [((0, 1), (0, 1)), ((0, 3),)])
    assert not complete_as_described(4, [((0, 1), (1, 2)), ((0, 3),)])
    assert not complete_as_described(4, [((0, 1),), ((0, 2),), ((0, 3),)])
    assert complete_as_described(4, [((0, 1), (2, 3)), ((0, 3),)])
    assert count >= 3
    print(f"the rule for lists of cases: accepts the lists made, refuses each of the {count} cases left out, repeated or changed")


def closed_under_chains() -> None:
    """For real graphs H drawn outside a hexagon: take a ring colouring that comes from a 4-colouring of H, a split,
    and ALL swaps whose results do not come from one. They must not be a sufficient family."""
    ring = [(i, i % 6 + 1) for i in range(1, 7)]
    graphs = {
        "chords": (6, [(1, 3), (3, 5), (5, 1)]),
        "wheel": (7, [(7, i) for i in range(1, 7)]),
        "wheel with a chord": (7, [(1, 3)] + [(7, i) for i in (1, 3, 4, 5, 6)]),
        "inner triangle": (9, [(7, 8), (8, 9), (9, 7), (7, 1), (7, 2), (7, 3), (8, 3), (8, 4), (8, 5), (9, 5), (9, 6), (9, 1)]),
    }
    words = ring_words(6)
    tried = 0
    for name, (n, edges) in graphs.items():
        inside = {standard(f[:6]) for f in product("abcd", repeat=n)
                  if all(f[a - 1] != f[b - 1] for a, b in ring + edges)}
        assert inside and len(inside) < len(words)
        outside = set(words) - inside
        for w in inside:
            for split in SPLITS:
                change = change_edges(w, split)
                swaps = [d for size in range(2, len(change), 2) for d in combinations(change, size)
                         if result(w, split, d) in outside and all((change.index(j) - change.index(i)) % 2 for i, j in zip(d, d[1:]))]
                if not change:
                    refused(lambda: check_step((w, split, swaps), 6, outside.__contains__), "bad-split", name)
                    continue
                tried += bool(swaps)
                refused(lambda: check_step((w, split, swaps), 6, outside.__contains__), "insufficient-family",
                        f"{name}: a step would exclude {w}, which comes from a colouring of H")
    assert tried > 50


SMALL = """configuration 1 merge 2~6 3~5
ababab ac 1-2 2-3+5-6 1-6""".split("\n")
# Configuration 1 (the Birkhoff diamond), written out by hand from L002: the merge of the example after Lemma C;
# four of its five colourings extend, and the fifth, ababab, falls to one step. The results are abacac, abcbad and
# abcbcb; the change edges are 1, ..., 6; if 1 is joined to 4, then 2 to 3 and 5 to 6.


def damaged(cfgs) -> None:
    good = certificate_of_lines(SMALL)
    assert certificate_text(good) == "\n".join(SMALL) + "\n"
    res = check(good, cfgs)
    assert (res["extension_lines"], res["steps"], res["swap_lines"], res["shapes"]["list"]) == (6, 1, 3, 1)
    assert set(res["extensions"]) == {"abacab", "abcacb", "abcbcb", "abcdcb", "abacac", "abcbad"}
    count = 0

    def bad(reason, what, change, base=good):
        nonlocal count
        cert = copy.deepcopy(base)
        change(cert)
        refused(lambda: check(cert, cfgs), reason, what)
        count += 1

    def step(number=0, word=None, split=None, swaps=None):
        def change(c):
            w, s, x = c["steps"][number]
            c["steps"][number] = (word or w, split or s, x if swaps is None else swaps)
        return change

    a, b, d = good["steps"][0][2]
    bad("insufficient-family", "a swap left out", step(swaps=[a, b]))
    bad("insufficient-family", "another swap left out", step(swaps=[a, d]))
    bad("insufficient-family", "no swap", step(swaps=[]))
    bad("insufficient-family", "three neighbouring pairs, two of them opposite, instead of a window", step(swaps=[(1, 2), (4, 5), (3, 4)]))
    bad("repeated-swap", "a swap listed twice", step(swaps=[a, b, d, a]))
    bad("bad-swap", "an end edge that is not there", step(swaps=[a, b, (1, 7)]))
    bad("bad-swap", "ends in the wrong order", step(swaps=[a, b, (6, 1)]))
    bad("bad-swap", "one end twice", step(swaps=[a, b, (1, 1)]))
    bad("bad-swap", "three ends", step(swaps=[a, b, (1, 2, 3)]))
    bad("idle-swap", "ends that no matching joins", step(swaps=[a, b, d, (1, 2, 3, 5)]))
    bad("renaming", "a swap at every second vertex", step(swaps=[a, b, d, (1, 2, 3, 4, 5, 6)]))
    bad("bad-split", "a split that is none", step(split="ab|bd"))
    bad("bad-split", "a split without change edges", step(split="ab|cd"))
    bad("bad-colouring", "ring neighbours of one colour", step(word="aababa"))
    bad("bad-colouring", "not in standard form", step(word="bababa"))
    bad("bad-colouring", "a letter too few", step(word="ababa"))
    bad("missing-target", "the only step left out", lambda c: c["steps"].clear())
    bad("repeated-step", "a step listed twice", lambda c: c["steps"].append(c["steps"][0]))
    bad("needless-step", "a step for a colouring that extends", lambda c: c["steps"].append(("abcbcb", "ac|bd", [(1, 2), (1, 6)])))

    def merge(*blocks):
        def change(c):
            c.pop("contract", None)
            c["merge"] = [list(x) for x in blocks]
        return change
    three = load(3)
    bad("unsafe-merge", "neighbours merged", merge((1, 2)))
    bad("unsafe-merge", "a pair of one block that fails C4", merge((3, 7)), three)
    bad("unsafe-merge", "a pair of two blocks not known to be distinct (3 and 7)", merge((1, 3), (5, 7)), three)
    bad("crossing-merge", "blocks that cross", merge((1, 3), (2, 4)))
    bad("bad-merge", "a vertex in two blocks", merge((1, 3), (3, 5)))
    bad("bad-merge", "a block of one", merge((1,)))
    bad("bad-merge", "no block", merge())
    bad("bad-merge", "a vertex of K", merge((2, 7)))
    bad("bad-format", "a block not in order", merge((6, 2), (3, 5)))
    bad("missing-target", "a finer merge, which allows more", merge((2, 6)))
    bad("bad-configuration", "a number that is too large", lambda c: c.update(configuration=634))
    bad("bad-colouring", "the certificate of another configuration", lambda c: c.update(configuration=2, merge=[[1, 3], [4, 7]]))

    # the order of the steps, and steps that use each other: a stored certificate with several steps
    place = {s[0]: i for i, s in enumerate(three["steps"])}
    late, early, back = next((i, place[result(*s[:2], x)], x) for i, s in enumerate(three["steps"]) for x in s[2]
                             if result(*s[:2], x) in place)

    def exchange(c):
        c["steps"][late], c["steps"][early] = c["steps"][early], c["steps"][late]
    bad("not-settled-earlier", "a step before one it uses", exchange, three)

    def circle(c):                                          # the early step gets the swap that leads back to the late one
        w, target = c["steps"][early][0], c["steps"][late][0]
        split = next(s for s in SPLITS if set(back) <= set(change_edges(w, s)) and result(w, s, back) == target)
        c["steps"][early] = (w, split, [back])
    bad("not-settled-earlier", "two steps that use each other", circle, three)

    def itself(c):                                          # abababac: the swap at 8 only renames d and c
        c["steps"].insert(0, ("abababac", "ab|cd", [(7, 8)]))
    bad("renaming", "a step that uses itself", itself, load(4))

    # contracts
    four = load(4)
    assert "contract" in four
    check(four, cfgs)

    def contract(*edges):
        def change(c):
            c.pop("merge", None)
            c["contract"] = sorted(sorted(x) for x in edges)
        return change
    edges = [tuple(e) for e in four["contract"]]
    c4 = cfgs[3]
    x = c4.r + 1
    bad("bad-contract", "a ring edge", contract((1, 2)), four)
    bad("bad-contract", "not an edge", contract((1, 5)), four)
    bad("bad-contract", "not a vertex", contract((1, 99)), four)
    bad("bad-contract", "two edges of one triangle", contract((x, c4.adj[x][0]), (x, c4.adj[x][1])), four)
    bad("bad-contract", "five edges", contract(*edges, (2, 10)), four)
    bad("bad-contract", "no edge", contract(), four)
    bad("bad-contract", "an edge twice", contract(*edges[:3], edges[0]), four)
    bad("missing-target", "fewer edges, which allow more", contract(*edges[:3]), four)
    bad("bad-format", "edges not in order", lambda c: c.update(contract=[e[::-1] for e in c["contract"]]), four)

    # every single swap and step of some stored certificates is needed
    for base in (load(2), three, four):
        for i, (word, split, swaps) in enumerate(base["steps"]):
            for k in range(len(swaps)):
                bad("insufficient-family", f"swap {i}.{k}", step(i, swaps=swaps[:k] + swaps[k + 1:]), base)
            cert = dict(base, steps=base["steps"][:i] + base["steps"][i + 1:])
            used = any(result(*s[:2], x) == word for s in base["steps"] for x in s[2])
            star = word in check(base, cfgs)["allowed"]
            refused(lambda: check(cert, cfgs), "missing-target" if star else "not-settled-earlier", f"step {i} left out")
            assert used or star
            count += 1
    print(f"{count} damaged certificates refused, each for the expected reason")


def quiet(call):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        value = call()
    return value, out.getvalue()


def files(cfgs) -> None:
    """The file format, the importer, and what the checker says when something is missing."""
    text = "\n".join(SMALL)
    lines = [
        ("ababab ac 1-2 2-3+5-6 1-6 ", "a space at the end"), ("ababab ac 1-2  2-3+5-6 1-6", "two spaces"),
        ("ababab ac 01-2 1-6", "a number that starts with 0"), ("ababab ac 1-2 2-3+5 1-6", "half a swap"),
        ("ababab bd 1-2 1-6", "a split written otherwise"), ("ababab ac", "no swap"), ("ababab", "only a colouring"),
        ("ababab ac 1-2 1-6 # remark", "a remark in the line"), ("ababab ac W", "a window that begins nowhere")]
    for line, what in lines:
        refused(lambda: certificate_of_lines([SMALL[0], line]), "bad-format", what)
    # windows and fans: written out, and written short again
    for short, long in (("W5", [(5, 6), (1, 6), (1, 2)]), ("F3", [(3, 4), (3, 6), (2, 3)])):
        cert = certificate_of_lines([SMALL[0], "ababab ac " + short])
        assert cert["steps"] == [("ababab", "ac|bd", long)]
        assert certificate_text(dict(cert, steps=[("ababab", "ac|bd", long[::-1])])).endswith(f"\nababab ac {short}\n")
    assert certificate_of_lines([SMALL[0], "ababcb ac W2"])["steps"][0][2] == [(2, 3), (3, 4), (4, 5)]
    refused(lambda: certificate_of_lines([SMALL[0], "abcbad ab W1"]), "bad-swap", "no change edge")
    for line in ("configuration 1", "configuration 1 merge", "configuration 1 merge 2", "configuration 1 merge 2-6",
                 "configuration 1 contract 2~6", "configuration 1 merge 2~6 contract 1-7", "configuration one merge 2~6"):
        refused(lambda: certificate_of_lines([line]), "bad-format", line)
    with tempfile.TemporaryDirectory() as name:
        folder = Path(name)
        path = folder / "ring-06.txt"

        def verdict(content: str):
            path.write_text(content, encoding="utf-8")
            (rows, bad), said = quiet(lambda: checker.check_files([path], cfgs))
            return len(rows), bad, said
        assert verdict("# remark\nring 6\n\n" + text + "\n")[:2] == (1, 0)
        for content, reason in ((text, "bad-format"), ("ring 6\nababab\n" + text, "bad-format"), ("", "bad-format"),
                                ("ring 7\n" + text, "bad-configuration"), ("ring 6\n" + text.replace("1-6", "1-4"), "insufficient")):
            path.write_bytes(content.encode())
            (rows, bad), said = quiet(lambda: checker.check_files([path], cfgs))
            assert (len(rows), bad) == (0, 1) and reason in said, (content, said)
        path.write_bytes(("ring 6\n" + text).replace("\n", "\r\n").encode())     # line ends of a Windows checkout do no harm
        assert quiet(lambda: checker.check_files([path], cfgs))[0][1] == 0
        rows, bad, said = verdict("ring 6\n" + text + "\n" + text)
        assert (rows, bad) == (1, 1) and "repeated-configuration" in said

        # the importer: search results in, better certificate kept, wrong ones named and left out
        kept = {k: getattr(checker, k) for k in ("FOLDER", "TABLE")}
        there = {k: getattr(importer, k) for k in ("FOLDER", "TABLE", "CHOICES")}
        try:
            store = folder / "store"
            checker.FOLDER = importer.FOLDER = store
            checker.TABLE = importer.TABLE = folder / "table.csv"
            importer.CHOICES = folder / "choices.csv"
            record = dict(config=1, merge=[[3, 5], [2, 6]], steps=[dict(
                k="ababab", split="ac|bd", chords=[[1, 2, "abacac"], [2, 3, 5, 6, "abcbad"], [1, 6, "abcbcb"]])])
            wrong = copy.deepcopy(record)
            wrong["steps"][0]["chords"][0][2] = "abacab"
            longer = copy.deepcopy(record)
            longer["steps"][0]["chords"].append([4, 5, "ababcb"])
            source = folder / "found.jsonl"

            def bring(*records):
                source.write_text("".join(json.dumps(q) + "\n" for q in records), encoding="utf-8")
                return quiet(lambda: importer.main([str(folder / "rest"), str(source)]))
            code, said = bring(longer, dict(config=2, none=True))
            assert code == 0 and "1 different certificates checked" in said
            code, said = bring(record, wrong)
            assert code == 1 and "wrong-result" in said and "1 rejected" in said
            assert certificate_text(load(1, store)) == text + "\n"
            code, said = quiet(lambda: checker.main([]))
            wanted = [c.index for c in cfgs if 6 < c.r <= checker.MAX_RING]
            assert code == 1 and f"MISSING {wanted}" in said and "1 of 1 rows agree" in said
            table = checker.TABLE.read_text(encoding="utf-8")
            checker.TABLE.write_text(table.replace("1,6,merge-chains,merge 2~6 3~5,5,6,1,3", "1,6,merge-chains,merge 2~6 3~5,5,6,1,2"),
                                     encoding="utf-8")
            code, said = quiet(lambda: checker.main([]))
            assert code == 1 and "WRONG [1]" in said and "all agree" in said
            for old, new in ((",L002,none,,16,", ",L002,none,,17,"), ("\n1,6,L002", "\n2,6,L002")):   # a wrong row of a lemma
                assert table.count(old) == 1
                checker.TABLE.write_text(table.replace(old, new), encoding="utf-8")
                code, said = quiet(lambda: checker.main([]))
                assert code == 1 and "1 of 1 rows agree" in said and "WRONG ['L002 " in said

            # the shorter certificates without justification are kept in the file of choices and survive a second run
            with there["CHOICES"].open(encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            for q in rows:
                cert = load(int(q["index"]), kept["FOLDER"])
                (folder / "kept.txt").write_text(f"ring {q['ring']}\n{certificate_text(cert)}", encoding="utf-8")
                shutil.copy(there["CHOICES"], importer.CHOICES)
                for _ in range(2):
                    code, said = quiet(lambda: importer.main([str(folder / "rest"), str(folder / "kept.txt")]))
                    with importer.CHOICES.open(encoding="utf-8", newline="") as f:
                        assert code == 0 and q in list(csv.DictReader(f)), said
                assert certificate_text(load(int(q["index"]), store)) == certificate_text(cert)
        finally:
            for k, v in kept.items():
                setattr(checker, k, v)
            for k, v in there.items():
                setattr(importer, k, v)
    print("files, importer and table: as expected")


def main() -> None:
    cfgs = parse()
    known_cases(cfgs)
    families()
    cases()
    closed_under_chains()
    damaged(cfgs)
    files(cfgs)
    print("ok")


if __name__ == "__main__":
    main()
