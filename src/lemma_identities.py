"""Write and check lemma L005: reducibility of single configurations by one
counting identity and a merge of ring vertices (L004, Theorem B(c)).

Usage:  python -m src.lemma_identities build     (writes the lemma and its certificates)
        python -m src.lemma_identities check     (re-verifies everything written)

`build` takes the certificates for the configurations in COVERED from
results/stage3_small_identities.json, re-checks them with
check_small_identities.check_one, and writes

  lemmas/certificates/L005-config-NNN.json   the complete certificate
  lemmas/L005-ring-8-by-identity.md          the proof text, generated from it

`check` reads only the JSON certificates (and the configurations in
data/rsst/unavoidable.conf) and verifies, without using the search code except
for `_sides`, which splits the free completion along a path: the identity (every sum, straight from the definition), every extension
written in the certificate, that every colouring allowed by the reducer either
has a written extension or a positive entry, and every piece of evidence that
the merge is safe (each path is a path through K, each vertex counted on a
side is on that side, each reason for two ring vertices being different
holds). It then regenerates the text and compares it with the file on disk.
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

from .check_small_identities import check_one, extension
from .counting import proper_noncrossing
from .reducibility import canonical_colorings
from .rsst_format import Config, parse
from .stage3_small_identities import _sides, separations

ROOT = Path(__file__).resolve().parent.parent
COVERED = [5, 8]
LEMMA = ROOT / "lemmas" / "L005-ring-8-by-identity.md"
L = "abcd"


def word(k) -> str:
    return "".join(L[v] for v in k)


def cert_path(index: int) -> Path:
    return ROOT / "lemmas" / "certificates" / f"L005-config-{index:03d}.json"


# --------------------------------------------------------------------------
# evidence that a merge is safe (Lemma C of L004), chosen to be easy to read
# --------------------------------------------------------------------------

def common_K(c: Config, y: int, z: int):
    both = [x for x in c.adj[y] if x > c.r and x in c.adj[z]]
    return min(both) if both else None


def ring_reason(c: Config, y: int, z: int, allow_c3: bool):
    """Why phi(y) != phi(z): C1 (a common neighbour in K) or, if allowed, C3."""
    x = common_K(c, y, z)
    if x is not None:
        return dict(rule="C1", via=x), 1
    if not allow_c3:
        return None, 0
    best = best_evidence(c, y, z, closed=True)
    return (dict(rule="C3", evidence=best[0]), 3 + best[1]) if best else (None, 0)


def dress(c: Config, ev, u: int, w: int, closed: bool):
    """Turn raw evidence from `separations` into a record with reasons, and a cost."""
    inner = ev["path"][1:-1]
    need, cost, sides = ev["need"], 0, []
    for side in ev["sides"]:
        K = side["K"][:need]
        rec = dict(K=K, ring=[])
        if len(K) < need:
            def counted(y):
                x = next(x for x in inner if y in c.adj[x])
                item, extra_cost = dict(vertex=y, joined_to=x, differs=[]), 0
                for z in (u, w):
                    reason, extra = ring_reason(c, y, z, allow_c3=not closed)
                    if reason:
                        item["differs"].append(dict(from_=z, **reason))
                        extra_cost += extra
                        if closed:
                            break
                return item, extra_cost

            chosen = side["ring"][:need - len(K)]
            if len(chosen) == 1:          # one ring vertex is needed: take the one with the simplest reasons
                chosen = [min(side.get("candidates", chosen), key=lambda y: (counted(y)[1], y))]
            for y in chosen:
                item, extra = counted(y)
                cost += extra
                rec["ring"].append(item)
            if len(rec["ring"]) == 2:
                a, b = (i["vertex"] for i in rec["ring"])
                rec["pair_via"] = common_K(c, a, b)
                cost += 1
        sides.append(rec)
    return dict(path=ev["path"], closed=closed, need=need, sides=sides), cost + len(ev["path"])


def best_evidence(c: Config, u: int, w: int, closed: bool):
    options = [dress(c, ev, u, w, closed) for ev in separations(c, u, w, closed)]
    return min(options, key=lambda t: t[1]) if options else None


def safety(c: Config, blocks):
    out = []
    for b in blocks:
        for u, w in combinations(b, 2):
            out.append(dict(pair=[u, w], kind="same block", rule="C4",
                            evidence=best_evidence(c, u, w, closed=False)[0]))
    for b1, b2 in combinations(blocks, 2):
        for u in b1:
            for w in b2:
                reason, _ = ring_reason(c, u, w, allow_c3=True)
                out.append(dict(pair=[u, w], kind="different blocks", **reason))
    return out


# --------------------------------------------------------------------------
# independent verification of the evidence
# --------------------------------------------------------------------------

def verify_evidence(c: Config, u: int, w: int, ev, closed: bool) -> None:
    r, adj = c.r, {v: set(c.adj[v]) for v in range(1, c.n + 1)}
    path = ev["path"]
    assert ev["closed"] == closed and path[0] == u and path[-1] == w and len(set(path)) == len(path)
    assert all(b in adj[a] for a, b in zip(path, path[1:])) and all(x > r for x in path[1:-1])
    d = len(path) - 1
    length = d if closed else d + 1
    assert (3 <= d <= 5) if closed else (2 <= d <= 4)
    need = 1 if length <= 4 else 2
    assert ev["need"] == need
    side_sets = _sides(c, path)
    assert side_sets is not None and len(ev["sides"]) == 2
    for rec, side in zip(ev["sides"], side_sets):
        assert all(x > r and x in side for x in rec["K"]) and len(set(rec["K"])) == len(rec["K"])
        count = len(rec["K"])
        for item in rec["ring"]:
            y = item["vertex"]
            assert y <= r and y in side and item["joined_to"] in path[1:-1] and y in adj[item["joined_to"]]
            covered = set()
            for reason in item["differs"]:
                z = reason["from_"]
                assert z in (u, w)
                if reason["rule"] == "C1":
                    assert reason["via"] > r and {y, z} <= adj[reason["via"]]
                else:
                    assert reason["rule"] == "C3" and not closed
                    verify_evidence(c, y, z, reason["evidence"], closed=True)
                covered.add(z)
            assert covered and (closed or covered == {u, w})
            count += 1
        if len(rec["ring"]) == 2:
            a, b = (i["vertex"] for i in rec["ring"])
            assert a != b and rec["pair_via"] > r and {a, b} <= adj[rec["pair_via"]]
        assert len(rec["ring"]) <= 2 and count >= need


def verify_safety(c: Config, blocks, items) -> None:
    want = {(u, w): "same block" for b in blocks for u, w in combinations(b, 2)}
    want.update({(u, w): "different blocks" for b1, b2 in combinations(blocks, 2) for u in b1 for w in b2})
    assert {tuple(i["pair"]): i["kind"] for i in items} == want
    for item in items:
        u, w = item["pair"]
        if item["kind"] == "same block":
            assert item["rule"] == "C4" and w not in c.adj[u]
            verify_evidence(c, u, w, item["evidence"], closed=False)
        elif item["rule"] == "C1":
            assert item["via"] > c.r and u in c.adj[item["via"]] and w in c.adj[item["via"]]
        else:
            assert item["rule"] == "C3"
            verify_evidence(c, u, w, item["evidence"], closed=True)


def verify_certificate(cert) -> dict:
    c = parse()[cert["configuration"] - 1]
    r = c.r
    cols = canonical_colorings(r)
    names = {word(k): k for k in cols}
    blocks = [list(b) for b in cert["merge"]]
    y = {names[wd]: int(v) for wd, v in cert["entries"].items()}
    assert all(v != 0 for v in y.values())
    # the partition merged is proper and non-crossing
    tau = tuple(sorted([tuple(v - 1 for v in b) for b in blocks]
                       + [(v,) for v in range(r) if all(v + 1 not in b for b in blocks)]))
    ncp = proper_noncrossing(r)
    assert tau in {tuple(sorted(p)) for p in ncp}
    # the identity: one sum per partition
    for sigma in ncp:
        assert sum(v for k, v in y.items() if all(len({k[p] for p in b}) == 1 for b in sigma)) == 0
    # written extensions are proper colourings of the free completion
    ext = {}
    for wd, inner in cert["extensions"].items():
        k = names[wd]
        col = {v + 1: k[v] for v in range(r)} | {r + 1 + i: L.index(ch) for i, ch in enumerate(inner)}
        assert len(col) == c.n and all(col[v] != col[z] for v in col for z in c.adj[v])
        ext[k] = inner
    # negative entries extend; every colouring the reducer allows extends or has a positive entry
    assert all(k in ext for k, v in y.items() if v < 0)
    allowed = [k for k in cols if all(len({k[v - 1] for v in b}) == 1 for b in blocks)]
    assert [word(k) for k in allowed] == cert["allowed"]
    assert all(k in ext or y.get(k, 0) >= 1 for k in allowed)
    assert any(k not in ext for k in allowed)
    verify_safety(c, blocks, cert["safety"])
    return dict(c=c, cols=cols, y=y, ext=ext, allowed=allowed, blocks=blocks)


# --------------------------------------------------------------------------
# text
# --------------------------------------------------------------------------

def side_text(rec) -> str:
    parts = []
    if rec["K"]:
        parts.append(("vertex " if len(rec["K"]) == 1 else "vertices ") + " and ".join(map(str, rec["K"])) + " of K")
    for item in rec["ring"]:
        why = []
        for reason in item["differs"]:
            if reason["rule"] == "C1":
                why.append(f"different from {reason['from_']} by C1 through {reason['via']}")
            else:
                why.append(f"different from {reason['from_']} by C3: [{evidence_text(reason['evidence'])}]")
        parts.append(f"ring vertex {item['vertex']} (joined to {item['joined_to']}; " + "; ".join(why) + ")")
    text = ", and ".join(parts)
    if len(rec["ring"]) == 2:
        text += f"; the two ring vertices are different by C1 through {rec['pair_via']}"
    return text


def evidence_text(ev) -> str:
    path = ", ".join(map(str, ev["path"]))
    d = len(ev["path"]) - 1
    return (f"path {path} ({d} edges, so a circuit of length {d if ev['closed'] else d + 1}, "
            f"{ev['need']} needed on each side); one side contains {side_text(ev['sides'][0])}; "
            f"the other contains {side_text(ev['sides'][1])}")


def entry(k, v) -> str:
    return word(k) if abs(v) == 1 else f"{abs(v)}·{word(k)}"


def config_section(cert, data) -> list[str]:
    c, cols, y, ext, allowed, blocks = (data[k] for k in ("c", "cols", "y", "ext", "allowed", "blocks"))
    r, n, idx = c.r, c.n, c.index
    merge = ", ".join("{" + ", ".join(map(str, b)) + "}" for b in blocks)
    pos = sorted(k for k, v in y.items() if v > 0)
    neg = sorted(k for k, v in y.items() if v < 0)
    out = [f"## Configuration {idx}", "",
           f"Ring vertices 1, …, {r} in order around the ring; K = {{{r + 1}, …, {n}}}. Numbering as in",
           "`data/rsst/unavoidable.conf`.", "",
           "| Vertex of K | Degree | Neighbours, in order around it |", "|---|---|---|"]
    out += [f"| {x} | {len(c.adj[x])} | {', '.join(map(str, c.adj[x]))} |" for x in range(r + 1, n + 1)]
    out += ["", f"**The merge.** τ merges the ring vertices {merge}.", "",
            "*τ is safe* (Lemma C of L004). For two ring vertices in one block, C4 is applied; for two in",
            "different blocks, C1 or C3.", ""]
    for item in cert["safety"]:
        u, w = item["pair"]
        if item["kind"] == "same block":
            out.append(f"- {u} and {w} (same block), C4: {evidence_text(item['evidence'])}.")
        elif item["rule"] == "C1":
            out.append(f"- {u} and {w} (different blocks): C1 through {item['via']}.")
        else:
            out.append(f"- {u} and {w} (different blocks), C3: {evidence_text(item['evidence'])}.")
    out += ["", f"**The identity.** For every disc-planar (H, ℓ) with r = {r}, the sum of n over the "
            f"{len(pos)} colourings", "", "    " + ", ".join(entry(k, y[k]) for k in pos), "",
            f"equals the sum of n over the {len(neg)} colourings", "",
            "    " + ", ".join(entry(k, y[k]) for k in neg), ""]
    if any(abs(v) != 1 for v in y.values()):
        out += ["(a number in front of a colouring means it is counted that many times).", ""]
    ncp = proper_noncrossing(r)
    rows, empty = [], 0
    for sigma in ncp:
        members = [k for k in sorted(y) if all(len({k[p] for p in b}) == 1 for b in sigma)]
        if not members:
            empty += 1
            continue
        name = " ".join("{" + ",".join(str(p + 1) for p in b) + "}" for b in sigma if len(b) > 1) or "nothing merged"
        left = [entry(k, y[k]) for k in members if y[k] > 0]
        right = [entry(k, y[k]) for k in members if y[k] < 0]
        assert sum(y[k] for k in members) == 0
        rows.append(f"| {name} | {', '.join(left)} | {', '.join(right)} |")
    out += [f"*Check* (Theorem A of L004): for each of the {len(ncp)} partitions σ in NCP({r}), the colourings",
            "of the identity that are constant on σ must weigh the same on both sides. The table lists the",
            f"{len(rows)} partitions for which there are any; for the other {empty} none of the "
            f"{len(y)} colourings is", "constant on σ.", "",
            "| Blocks of σ | Left side | Right side |", "|---|---|---|", *rows, ""]
    out += [f"**The right side vanishes.** Each colouring on the right extends into the configuration "
            f"(colours of {r + 1}, …, {n}):", "",
            "    " + "; ".join(f"{word(k)} by {ext[k]}" for k in neg), "",
            "So in a minimal counterexample the right side is 0, and hence n = 0 for every colouring on the",
            "left.", "",
            f"**The reducer.** The ring colourings constant on τ are the {len(allowed)} colourings", "",
            "    " + ", ".join(word(k) for k in allowed), ""]
    with_ext = [k for k in allowed if k in ext]
    rest = [k for k in allowed if k not in ext]
    out += [f"Of these, {len(with_ext)} extend into the configuration:", "",
            "    " + "; ".join(f"{word(k)} by {ext[k]}" for k in with_ext), "",
            f"and the other {len(rest)} ({', '.join(word(k) for k in rest)}) "
            f"{'is' if len(rest) == 1 else 'are'} on the left side of the identity. So n = 0 for all "
            f"{len(allowed)},", "which contradicts Theorem B(c): the graph with the configuration deleted and τ "
            "merged has a", f"4-colouring, and that gives one of them n ≥ 1. Configuration {idx} is reducible. ∎", "",
            f"Size of this proof: {len(set(neg) | set(with_ext))} extensions to check, "
            f"{len(rows)} lines of the table, {len(cert['safety'])} pairs for the safety of τ.", ""]
    return out


def lemma_text(certs) -> str:
    out = ["# L005 — Two ring-8 configurations are reducible by one counting identity each", "",
           "**Status:** checked (complete written certificates, verified by computer; not formalized)", "",
           "**What this is.** Reducibility proofs for RSST configurations "
           + " and ".join(map(str, COVERED)) + " that use no Kempe",
           "chains. Each is one linear identity between numbers of colourings, a handful of colourings",
           "to extend, and a smaller graph obtained by merging ring vertices. The method is the one",
           "that proves the Birkhoff diamond reducible in L004; these are its first uses beyond the",
           "diamond in this project. I have not searched the literature for these two cases.", "",
           "**What it rests on.** L004: Theorem A (the counting relations), Theorem B(c) (merging ring",
           "vertices) and Lemma C (when a merge is safe), and through them RSST's (2.1), (3.3) and (3.4).",
           "The last is used in Theorem B(c), twice: to apply Theorem A, and to draw the merged graph in",
           "the plane. Both need that the ring vertices lie, in their order, on the boundary of one region",
           "of the graph outside the configuration. L004, \"What is relied on\", shows how this follows from",
           "(3.4) and (2.1). The paper omits the proofs of (3.3) and (3.4), and for (2.1) it refers to the",
           "literature and to its own (6.5).",
           "This file was generated by `python -m src.lemma_identities build` from certificates",
           "found by `src/stage3_small_identities.py`; nothing in it depends on how they were found.", "",
           "## Statement", "",
           "**L005.** RSST configurations " + " and ".join(map(str, COVERED))
           + " do not appear in a minimal counterexample.", "",
           "## How to read the proofs", "",
           "- A ring colouring is written as a word of 8 letters from a, b, c, d: the colours of ring",
           "  vertices 1, …, 8. Colourings that differ by renaming colours count as one, and the word",
           "  shown is the one that uses a, b, c, d in order of first appearance.",
           "- n(κ) is the number of 4-colourings of the graph H outside the configuration that show κ",
           "  on the ring (L004, Setting). In a minimal counterexample n(κ) = 0 whenever κ extends",
           "  into the configuration, and n(κ) ≥ 0 always.",
           "- A partition σ of the ring positions is named by its blocks with more than one position;",
           "  a colouring is *constant on* σ if it has one colour on each block. NCP(8) has 91",
           "  partitions.",
           "- Each proof has four parts: the merge τ and why it is safe; the identity and its check;",
           "  the extensions that make one side vanish; and the contradiction with Theorem B(c).", ""]
    for cert in certs:
        out += config_section(cert, verify_certificate(cert))
    out += ["## Check", "",
            "`python -m src.lemma_identities check` re-verifies, from the JSON certificates in",
            "`lemmas/certificates/` and the configurations in `data/rsst/unavoidable.conf`: every sum of each identity; every extension written above;",
            "that each colouring constant on τ either has a written extension or is on the left side;",
            "every path, side and reason in the safety evidence; and that this file is exactly the",
            "text generated from the certificates. `python -m src.check_small_identities` re-checks",
            "the same certificates by a different route (it recounts all extensions), and",
            "`python -m src.check_lemma_C` tests Lemma C on real triangulations.", "",
            "Not checked by computer: the proofs of Theorem A, Theorem B(c) and Lemma C themselves,",
            "and RSST's (2.1), (3.3) and (3.4).", ""]
    return "\n".join(out)


def build() -> None:
    vectors = json.loads((ROOT / "results" / "stage3_small_identities.json").read_text())
    cfgs = parse()
    certs = []
    for index in COVERED:
        c = cfgs[index - 1]
        item = vectors[f"{index}:merge"]
        d = check_one(c, "merge", item["reducer"], item["y"])          # full independent re-check
        cols, y = d["cols"], d["y"]
        blocks = [[int(v) for v in b.split("~")] for b in item["reducer"].split()]
        allowed = [i for i in range(len(cols)) if d["allowed"][i]]
        need_ext = sorted(set(d["witnesses"]) | {i for i in allowed if d["ext"][i]})
        cert = dict(configuration=index, ring=c.r, merge=blocks,
                    entries={word(cols[i]): y[i] for i in range(len(cols)) if y[i]},
                    allowed=[word(cols[i]) for i in allowed],
                    extensions={word(cols[i]): word(extension(c, cols[i])) for i in need_ext},
                    safety=safety(c, blocks))
        verify_certificate(cert)
        cert_path(index).write_text(json.dumps(cert, indent=1), encoding="utf-8")
        certs.append(cert)
    LEMMA.write_text(lemma_text(certs), encoding="utf-8")
    print(f"wrote {LEMMA.name} and {len(certs)} certificates")


def check() -> None:
    certs = [json.loads(cert_path(i).read_text(encoding="utf-8")) for i in COVERED]
    assert [cert["configuration"] for cert in certs] == COVERED
    for cert in certs:
        d = verify_certificate(cert)
        print(f"configuration {cert['configuration']}: identity with {len(d['y'])} entries, "
              f"{len(d['ext'])} extensions, {len(cert['safety'])} safety items: ok")
    assert LEMMA.read_text(encoding="utf-8") == lemma_text(certs), "lemma text differs from the certificates"
    print("L005: text matches the certificates; all checks passed")


if __name__ == "__main__":
    {"build": build, "check": check}[sys.argv[1]]()
