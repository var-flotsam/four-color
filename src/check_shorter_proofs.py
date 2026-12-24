"""Check the shorter proofs in results/part_lemmas_shorter/ and count them again.

Usage:  python -m src.check_shorter_proofs

These proofs have the format of results/part_lemmas/ and are read by the same checker, src/check_part_lemmas.py. They come from a
longer search for the 143 configurations whose best proof known before had at most 400 lines, the lines that justify the merge or
contract included. They stand apart because the table results/part_lemmas.csv compares libraries under equal conditions.

library-20 has the 20 lemmas of results/part_lemmas/, library-40 has 40 lemmas and only the proofs that are shorter with one of the
other 20. Every proof is checked. Then its reducer, its lines and its comparisons are counted and compared with
results/part_lemmas_shorter.csv. The columns "..._before" are what the search started from; they are not checked here.
"""
from __future__ import annotations

import csv
import time
from pathlib import Path

from . import check_part_lemmas as checker
from .rsst_format import parse

FOLDER = checker.FOLDER.parent / "part_lemmas_shorter"
TABLE = checker.FOLDER.parent / "part_lemmas_shorter.csv"
COLUMNS = ("index", "ring", "reducer", "lines_with_justification", "justification_lines", "comparisons")
LIMITS = (100, 128, 200, 300, 400)


def compare(found: dict[str, dict], table: list[dict]) -> list[str]:
    """The configurations whose row is wrong, missing, without a proof or there twice."""
    said = {q["index"]: q for q in table}
    twice = [i for i in said if sum(q["index"] == i for q in table) > 1]
    differ = [i for i in said.keys() | found.keys()
              if i not in said or i not in found or any(said[i][k] != found[i][k] for k in (*COLUMNS, "library"))]
    return sorted({*twice, *differ}, key=int)


def main() -> int:
    if not __debug__:
        raise SystemExit("some evidence is tested by assert statements: run without python -O")
    t0, configs = time.time(), parse()
    found: dict[str, dict] = {}
    rejected = twice = 0
    for size in ("20", "40"):
        library, proofs, bad = checker.check_folder(FOLDER / f"library-{size}", configs)
        rejected += bad
        assert library is not None and len(library.lemmas) == int(size), size
        if size == "20":
            same = [checker.read_lines(Path(d) / "library.txt") for d in (checker.FOLDER, FOLDER / "library-20")]
            assert same[0] == same[1], "library-20 is not the library of results/part_lemmas"
        for p in proofs:
            row = checker.row_of(p)
            twice += str(row["index"]) in found
            found[str(row["index"])] = {k: str(row[k]) for k in COLUMNS} | {"library": size}
    table = list(csv.DictReader(TABLE.read_text(encoding="utf-8").splitlines()))
    wrong = compare(found, table)
    for name in ("lines_before", "lines_with_justification"):
        print(f"{name}: " + ", ".join(f"{sum(int(q[name]) <= x for q in table)} at most {x}" for x in LIMITS)
              + f"; total {sum(int(q[name]) for q in table)}")
    print(f"{len(found)} proofs accepted, {rejected} rejected, {twice} twice; {len(table)} rows, WRONG {wrong}; {time.time() - t0:.0f} s")
    return 0 if found and not (rejected or twice or wrong) else 1


if __name__ == "__main__":
    raise SystemExit(main())
