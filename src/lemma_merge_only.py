"""Write and check lemma L006: configurations that are reducible by a merge of
ring vertices alone (L004, Theorem B(c) with y = 0).

Usage:  python -m src.lemma_merge_only build     (writes the lemma and its certificates)
        python -m src.lemma_merge_only check     (re-verifies everything written)

`build` takes, for each configuration in COVERED, the merge recorded in
results/stage3_merge_only.csv and writes

  lemmas/certificates/L006-config-NNN.json   merge, evidence that it is safe, and one
                                             extension for every colouring constant on it
  lemmas/L006-merge-alone.md                 the proof text, generated from the certificates

`check` reads only the JSON certificates (and the configurations in
data/rsst/unavoidable.conf) and verifies, without the search code except for
`_sides`, which splits the free completion along a path:
the merge is a proper non-crossing partition; the listed colourings are exactly
the ring colourings (up to renaming) constant on it; every written extension is
a proper 4-colouring of the free completion; and every piece of evidence that
the merge is safe (same verifier as L005). It then regenerates the text and
compares it with the file on disk.
"""
from __future__ import annotations

import csv
import json
import sys
from itertools import product
from pathlib import Path

from .check_small_identities import extension
from .counting import proper_noncrossing
from .lemma_identities import evidence_text, safety, verify_safety, word
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
COVERED = [19, 77, 99]
LEMMA = ROOT / "lemmas" / "L006-merge-alone.md"
L = "abcd"


def cert_path(index: int) -> Path:
    return ROOT / "lemmas" / "certificates" / f"L006-config-{index:03d}.json"


def constant_colourings(r: int, blocks):
    """Ring colourings constant on the blocks, one for each class under renaming colours
    (the one using a, b, c, d in order of first appearance), straight from the definition."""
    out = []
    for k in product(range(4), repeat=r):
        if any(k[i] == k[(i + 1) % r] for i in range(r)):
            continue
        first = []
        for v in k:
            if v not in first:
                first.append(v)
        if first != list(range(len(first))):
            continue
        if all(len({k[v - 1] for v in b}) == 1 for b in blocks):
            out.append(k)
    return out


def verify_certificate(cert) -> dict:
    c = parse()[cert["configuration"] - 1]
    r = c.r
    assert cert["ring"] == r
    blocks = [list(b) for b in cert["merge"]]
    assert all(len(b) > 1 for b in blocks)
    tau = tuple(sorted([tuple(v - 1 for v in b) for b in blocks]
                       + [(v,) for v in range(r) if all(v + 1 not in b for b in blocks)]))
    assert tau in {tuple(sorted(p)) for p in proper_noncrossing(r)}
    allowed = constant_colourings(r, blocks)
    assert [word(k) for k in allowed] == list(cert["extensions"])
    for k in allowed:
        inner = cert["extensions"][word(k)]
        col = {v + 1: k[v] for v in range(r)} | {r + 1 + i: L.index(ch) for i, ch in enumerate(inner)}
        assert len(col) == c.n and all(col[v] != col[z] for v in col for z in c.adj[v])
    verify_safety(c, blocks, cert["safety"])
    return dict(c=c, allowed=allowed, blocks=blocks)


def verify_remark_19() -> None:
    """The facts about configuration 19 used in the table-free proof in the text."""
    c = parse()[18]
    assert c.index == 19 and c.r == 10 and c.n == 17
    adj = {v: set(c.adj[v]) for v in range(1, c.n + 1)}
    cycle = [12, 13, 14, 15, 16, 17]
    assert adj[11] == set(cycle)                                   # the hub sees only the six
    for i, x in enumerate(cycle):                                  # the six form a circuit without chords
        assert {z for z in adj[x] if z > c.r} == {11, cycle[i - 1], cycle[(i + 1) % 6]}
        ring = [z for z in adj[x] if z <= c.r]
        assert any(z % 2 == 1 for z in ring)                       # sees a merged (odd) ring vertex
        assert sum(1 for z in ring if z % 2 == 0) == 1             # and exactly one other ring vertex


REMARK_19 = [
    "**The same thing without the table.** For configuration 19 the table can be replaced by a short",
    "argument. Let κ be a ring colouring constant on τ, say with colour a on the ring vertices 1, 3,",
    "5, 7, 9; the ring vertices 2, 4, 6, 8, 10 then have colours among b, c, d. Give vertex 11 the",
    "colour a: its neighbours are exactly 12, …, 17, none of them on the ring. Each of 12, …, 17 has",
    "a neighbour among 1, 3, 5, 7, 9, so it cannot have colour a, and it has exactly one neighbour",
    "among 2, 4, 6, 8, 10, so exactly two of the colours b, c, d are still allowed for it. Apart",
    "from 11 and the ring, the vertices 12, …, 17 are joined only along the circuit 12, 13, 14, 15,",
    "16, 17, 12. So what remains is to colour a circuit of even length when every vertex has two",
    "allowed colours, and that is always possible:", "",
    "- if all six have the same two allowed colours, use them alternately;",
    "- otherwise two neighbours x, y on the circuit have different pairs. Give x a colour that is",
    "  not allowed for y, then colour the other vertices one after another around the circuit,",
    "  starting with the neighbour of x other than y and ending at y. Each vertex before y has one coloured neighbour",
    "  when its turn comes, so one of its two colours is free. When y's turn comes, both its",
    "  neighbours are coloured, but the colour of x is not one of y's two, so one of them is free.", "",
    "(`check` verifies the facts about the configuration used here: the neighbours of 11, that 12, …,",
    "17 form a circuit without chords, and the ring neighbours of each.)", ""]


def config_section(cert, data) -> list[str]:
    c, allowed, blocks = data["c"], data["allowed"], data["blocks"]
    r, n, idx = c.r, c.n, c.index
    merge = ", ".join("{" + ", ".join(map(str, b)) + "}" for b in blocks)
    out = [f"## Configuration {idx}", "",
           f"Ring size {r}: ring vertices 1, …, {r} in order around the ring; K = {{{r + 1}, …, {n}}}. "
           "Numbering as in", "`data/rsst/unavoidable.conf`.", "",
           "| Vertex of K | Degree | Neighbours, in order around it |", "|---|---|---|"]
    out += [f"| {x} | {len(c.adj[x])} | {', '.join(map(str, c.adj[x]))} |" for x in range(r + 1, n + 1)]
    out += ["", f"**The merge.** τ merges the ring vertices {merge}.", "",
            "*τ is safe* (Lemma C of L004): C4 for each pair of merged ring vertices"
            + ("." if len(blocks) == 1 else ", and C1 or C3 for two in different blocks."),
            "Where a ring vertex is counted on a side of a circuit, the reason why it is different from",
            "the ends of the path (C1, or C3 in square brackets) is given.", ""]
    for item in cert["safety"]:
        u, w = item["pair"]
        if item["kind"] == "same block":
            out.append(f"- {u} and {w} (same block), C4: {evidence_text(item['evidence'])}.")
        elif item["rule"] == "C1":
            out.append(f"- {u} and {w} (different blocks): C1 through {item['via']}.")
        else:
            out.append(f"- {u} and {w} (different blocks), C3: {evidence_text(item['evidence'])}.")
    count = []
    if blocks == [list(range(1, r, 2))] and r % 2 == 0:
        m = r // 2
        assert len(allowed) == (3 ** m + 3) // 6
        count = [f"(Why {len(allowed)}: call the colour of the merged vertices a. Each of the other {m} ring vertices lies",
                 f"between two merged ones, so it may have any of b, c, d: 3^{m} = {3 ** m} colourings. Renaming b, c, d",
                 "puts them in groups of 6, except the 3 that use one colour only, which form one group.",
                 f"That makes ({3 ** m} − 3)/6 + 1 = {len(allowed)}.)", ""]
    out += ["", f"**Every colouring constant on τ extends.** There are {len(allowed)} ring colourings constant on τ, "
            "up to renaming", f"colours. Each is listed with colours for the vertices {r + 1}, …, {n} of K, in that order:", "",
            "| Ring colouring | Colours of K | Ring colouring | Colours of K | Ring colouring | Colours of K |",
            "|---|---|---|---|---|---|"]
    out[-2:-2] = count
    cells = [f"{word(k)} | {cert['extensions'][word(k)]}" for k in allowed]
    cells += [" | "] * (-len(cells) % 3)
    out += ["| " + " | ".join(cells[i:i + 3]) + " |" for i in range(0, len(cells), 3)]
    out += ["", "To check a line: no two neighbouring ring vertices have the same letter (including the last and",
            "the first); and each vertex of K differs from every neighbour in the table above. By the",
            f"Corollary, configuration {idx} is reducible. ∎", "",
            f"Size of this proof: {len(allowed)} extensions to check, {len(cert['safety'])} pairs for the safety of τ.", ""]
    if idx == 19:
        verify_remark_19()
        out += REMARK_19
    return out


def lemma_text(certs) -> str:
    names = " and ".join(map(str, COVERED)) if len(COVERED) <= 2 else \
        ", ".join(map(str, COVERED[:-1])) + " and " + str(COVERED[-1])
    out = [f"# L006 — Configurations that are reducible by a merge of ring vertices alone", "",
           "**Status:** checked (complete written certificates, verified by computer; not formalized)", "",
           f"**What this is.** Reducibility proofs for RSST configurations {names} that contain no Kempe-chain",
           "argument and no counting identity. Delete the configuration, merge some ring vertices whose",
           "images in the triangulation are known not to be two different adjacent vertices, colour the",
           "smaller graph, and observe that whatever colouring appears on the ring extends back into the",
           "configuration. Each proof is the evidence that the merge is safe plus a list of ring",
           "colourings, each with an extension. (The proofs rest on L004 and, through it, on RSST's (2.1),",
           "(3.3) and (3.4). The paper omits the proofs of (3.3) and (3.4), and for (2.1) it refers to the",
           "literature and to its own (6.5).)", "",
           "**Relation to the literature.** A reducibility proof in which every colouring of the smaller",
           "graph extends directly is, as far as I remember, what Heesch called *A-reducibility*. I",
           "could not confirm the definition in a source on 2026-12-09, so take the name as unverified.",
           "RSST prove these configurations reducible by Kempe chains (all of them are D-reducible, see",
           "`results/stage1.csv`); I have not searched for an earlier proof of this kind for them.", "",
           "**What it rests on.** L004: Theorem B(c) (merging ring vertices) and Lemma C (when a merge is",
           "safe), and through them RSST's (2.1), (3.3) and (3.4). The last is used in Theorem B(c): the",
           "merged graph is planar because the ring vertices lie, in their order, on the boundary of one",
           "region of the graph outside the configuration. L004, \"What is relied on\", shows how this",
           "follows from (3.4) and (2.1). Theorem A of L004 is not used. This file was",
           "generated by `python -m src.lemma_merge_only build`; the merges were found by",
           "`src/stage3_merge_only.py`, and nothing here depends on how they were found.", "",
           "## Statement", "",
           "**Corollary of Theorem B(c).** Let K be a configuration with ring size r and let τ ∈ NCP(r) be",
           "safe for K, with at least one block of more than one position. If every ring colouring that",
           "is constant on τ extends to a 4-colouring of the free completion of K, then K does not",
           "appear in a minimal counterexample.", "",
           f"**L006.** RSST configurations {names} do not appear in a minimal counterexample.", "",
           "## Proof of the Corollary", "",
           "This is Theorem B(c) of L004 with y = 0: the conditions Bᵀy = 0 and y ≥ 0 hold trivially, and",
           "the condition y(κ) ≥ 1 for κ in Con but not in Ext asks nothing, because Con (the colourings",
           "constant on τ) is contained in Ext (those that extend into K). For the reader's convenience,",
           "here is the argument in this case, where it is short.", "",
           "Let T be a minimal counterexample in which K appears, H = T minus the vertices of K, and ℓ(i)",
           "the vertex of T to which the i-th ring vertex is sent (L004, Setting). Let H′ be H with ℓ(i) and ℓ(j)",
           "made into one vertex whenever i and j are in one block of τ. The proof of Theorem B(c) shows",
           "that, because τ is safe and non-crossing, H′ is a planar graph without loops, with fewer",
           "vertices than T and no more edges. So H′ has a 4-colouring. Read on H, it is a 4-colouring f",
           "of H in which ℓ(i) and ℓ(j) have the same colour whenever i, j are in one block of τ. Put",
           "κ(i) = f(ℓ(i)). Ring neighbours i, i+1 are sent to the two ends of an edge of H, so κ is a",
           "ring colouring, and it is constant on τ. By hypothesis κ extends to a colouring g of the",
           "free completion of K. Every edge of T at a vertex x of K is the image of an edge of the free",
           "completion at x (L004, proof of Lemma C: the projection sends the edges at x one-to-one onto",
           "the edges of T at x). So a neighbour of x in T is a vertex of K, where g is a proper",
           "colouring, or ℓ(i) for a ring vertex i joined to x, and f(ℓ(i)) = κ(i) = g(i) ≠ g(x). Hence f",
           "on H together with g on K is a 4-colouring of T. Contradiction. ∎", "",
           "## How to read the proofs", "",
           "- A ring colouring is written as a word in a, b, c, d: the colours of ring vertices 1, 2, …",
           "  in order. Colourings that differ by renaming colours count as one, and the word shown uses",
           "  a, b, c, d in order of first appearance.",
           "- Each proof has two parts: the merge τ and why it is safe; and the table of all ring",
           "  colourings constant on τ, each with colours for the vertices of K.", ""]
    for cert in certs:
        out += config_section(cert, verify_certificate(cert))
    out += ["## Covers", "",
            f"RSST configurations {names}.", "",
            "## Check", "",
            "`python -m src.lemma_merge_only check` re-verifies, from the JSON certificates in",
            "`lemmas/certificates/` and the configurations in `data/rsst/unavoidable.conf`: that the colourings listed are exactly the ring colourings",
            "constant on τ (enumerated from the definition); that each written extension is a proper",
            "colouring of the free completion; every path, side and reason in the safety evidence; and",
            "that this file is exactly the text generated from the certificates.",
            "`python -m src.stage3_merge_only` is the search: for every one of the 633 configurations it",
            "tests every merge that passes the test of Lemma C. Configurations 19, 77 and 99 are the only",
            "ones it finds (run 2026-12-09).", "",
            "An independent review on 2026-12-09 (a second AI session asked to find errors) re-derived the",
            "safety evidence from the text of Lemma C with its own code, confirmed with its own",
            "colouring code that all 41, 41 and 122 colourings extend, and found no error in this lemma.",
            "It found that the checker accepted safety evidence in which one ring vertex was listed",
            "twice on a side; that is fixed, and no certificate here or in L005 relied on it.", "",
            "Not checked by computer: the proof of the Corollary, the proofs of Theorem B(c) and Lemma C,",
            "and RSST's (2.1), (3.3) and (3.4).", ""]
    return "\n".join(out)


def build() -> None:
    cfgs = parse()
    with (ROOT / "results" / "stage3_merge_only.csv").open(newline="") as f:
        found = {int(d["index"]): d["best_merge"] for d in csv.DictReader(f)}
    certs = []
    for index in COVERED:
        c = cfgs[index - 1]
        blocks = [[int(v) for v in b.split("~")] for b in found[index].split()]
        allowed = constant_colourings(c.r, blocks)
        cert = dict(configuration=index, ring=c.r, merge=blocks,
                    extensions={word(k): word(extension(c, k)) for k in allowed},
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
        print(f"configuration {cert['configuration']}: merge "
              + " ".join("{" + ",".join(map(str, b)) + "}" for b in d["blocks"])
              + f", {len(d['allowed'])} extensions, {len(cert['safety'])} safety items: ok")
    assert LEMMA.read_text(encoding="utf-8") == lemma_text(certs), "lemma text differs from the certificates"
    print("L006: text matches the certificates; all checks passed")


if __name__ == "__main__":
    {"build": build, "check": check}[sys.argv[1]]()
