"""Search for short merge-and-chain certificates (rings 6 to 13).

Usage:
  python -m src.merge_chain_search build
  python -m src.merge_chain_search run OUTPUT.jsonl SECONDS RING [index ...]

A tool that need not be trusted. What a certificate is, and why it excludes a configuration,
is explained in src/check_merge_chains.py; that module decides whether a certificate is right,
and shares no code with this one. To use what was found:
  python -m src.import_merge_chains REST OUTPUT.jsonl
which checks every certificate and keeps the better one for each configuration.

`build` compiles src/merge_chain_search.cpp with g++ (C++17; any 64-bit g++ or clang++ named in
the environment variable CXX will do) into the folder named in MERGE_CHAIN_WORK (default:
merge-chain-search in the system's temporary folder). By hand:
    g++ -O2 -march=native -std=c++17 -o merge_chain_search src/merge_chain_search.cpp

`run` hands the program, for each configuration of the ring size, every coarsest safe merge
(Lemma C of L004; a merge that is not coarsest has more colourings to settle), the contract of
the RSST file if there is one, and the contract of the stored certificate. It looks for no
other contract. SECONDS is the time per configuration, after some preparation. The time limits
make a run not exactly repeatable, and "nothing found" does not mean that there is nothing.
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from itertools import combinations
from pathlib import Path

from .check_merge_chains import check_contract, contracted_colourings, justification, load
from .reducibility import contract_problems
from .rsst_format import Config, parse

WORK = Path(os.environ.get("MERGE_CHAIN_WORK", Path(tempfile.gettempdir()) / "merge-chain-search"))
PROGRAM = WORK / ("merge_chain_search.exe" if os.name == "nt" else "merge_chain_search")


def coarsest_merges(c: Config) -> list[list[int]]:
    """Label vectors of the safe merges that are not contained in another safe merge."""
    from .counting import proper_noncrossing
    from .stage3_merge_survey import safe_partitions
    r = c.r
    taus = proper_noncrossing(r)
    labels = []
    for j in safe_partitions(c):
        lab = [0] * r
        for b in taus[j]:
            for v in b:
                lab[v] = min(b)
        labels.append(lab)
    pairs = list(combinations(range(r), 2))
    masks = [sum(1 << q for q, (i, j) in enumerate(pairs) if lab[i] == lab[j]) for lab in labels]
    out: list[int] = []
    for i in sorted(range(len(masks)), key=lambda i: -bin(masks[i]).count("1")):
        if not any(masks[i] & ~masks[j] == 0 for j in out):
            out.append(i)
    return [labels[i] for i in out]


def describe(c: Config) -> str:
    merges = []
    for lab in coarsest_merges(c):
        merged = sum(lab.count(x) > 1 for x in lab)        # number of ring vertices in blocks: each pair has a line
        merges.append(" ".join(map(str, [merged * (merged - 1) // 2] + lab)))
    contracts = {}
    if c.contract and not contract_problems(c.n, c.r, c.adj, c.contract):
        contracts[tuple(sorted(tuple(sorted(e)) for e in c.contract))] = None
    try:
        contracts.update({tuple(tuple(e) for e in load(c.index).get("contract", [])): None})
    except KeyError:
        pass
    lines = []
    for X in filter(None, contracts):
        edges = [list(e) for e in X]
        lines_needed = sum(justification(c, dict(contract=edges), len(contracted_colourings(c, check_contract(c, edges)))))
        lines.append(" ".join(map(str, [lines_needed, len(X)] + [v for e in X for v in e])))
    return "\n".join([f"{c.index} {c.n} {len(merges)} {len(lines)}"]
                     + [" ".join(map(str, [len(c.adj[v])] + c.adj[v])) for v in range(1, c.n + 1)] + merges + lines) + "\n"


def build() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    subprocess.run([os.environ.get("CXX", "g++"), "-O2", "-march=native", "-std=c++17", "-o", str(PROGRAM),
                    str(Path(__file__).with_suffix(".cpp"))], check=True)
    print("built", PROGRAM)


def run(output: str, seconds: float, ring: int, only) -> None:
    chosen = [c for c in parse() if c.r == ring and (not only or c.index in only)]
    problem = WORK / f"input-{ring}-{os.getpid()}.txt"
    problem.write_text(f"{ring}\n" + "".join(describe(c) for c in chosen), newline="\n")
    print(f"{len(chosen)} configurations, input written", flush=True)
    subprocess.run([str(PROGRAM), str(problem), output, str(seconds)], check=True)
    problem.unlink()


if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        build()
    elif sys.argv[1:2] == ["run"] and len(sys.argv) >= 5:
        run(sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), {int(x) for x in sys.argv[5:]})
    else:
        raise SystemExit(__doc__)
