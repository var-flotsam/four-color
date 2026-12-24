"""Bring in merge-and-chain certificates and keep the best one for each configuration.

Usage:  python -m src.import_merge_chains REST SOURCE ...

A SOURCE is a file of search results (.jsonl or .jsonl.gz, one certificate per line, as written
by src/merge_chain_search.cpp), a file ring-NN.txt in the format of src/check_merge_chains.py, or
a folder with such files. The certificates already in results/merge_chains/ and in the folder
REST take part as well, and so do those written out in results/merge_chains_choices.csv, so nothing gets longer. Every certificate is checked by
src/check_merge_chains.py first; one that is rejected is named and left out.

Which certificate is kept. The count that decides is the total WITH justification: extension
lines + swap lines + the lines that justify the reducer (columns `total_with_justification`
and `justification_lines` of results/merge_chains.csv; the rule is written in
src/check_merge_chains.py). If two are equal, the one with the smaller total without
justification is kept, and then the one that was found first.

Written are
  results/merge_chains/ring-NN.txt    all certificates of ring size at most 11, and of higher rings those with
                                      at most 500 lines (extension and swap lines, without justification)
  REST/ring-NN.txt                    all others; REST must not be results/merge_chains/
  results/merge_chains.csv            one row per certificate, wherever it is kept, and the rows of the lemmas
  results/merge_chains_choices.csv    the configurations for which another of the certificates seen has fewer
                                      lines when the justification is left out; that certificate is written out in the
                                      last column (its lines joined by " / "), so that it can be checked again

Fields of a line of search results: `config`; `merge` (blocks) or `contract` (edges); `steps`, each with
`k` (the colouring), `split` and `chords` (lists of end edges followed by the result). The fields
`extensions`, `lines` and so on are not used: the checker finds these things itself, and the
results of the swaps are compared with its own. {"config": .., "none": true} is passed over.
"""
from __future__ import annotations

import csv
import gzip
import json
import sys
import time
from pathlib import Path

from .check_merge_chains import (FOLDER, MAX_LINES, MAX_RING, ROOT, TABLE, Rejected, certificate_of_lines, certificate_text,
                                 check, lemma_rows, need, read, result, row_of, table_text)
from .rsst_format import parse

CHOICES = ROOT / "results" / "merge_chains_choices.csv"
CHOICE_COLUMNS = ["index", "ring", "kept", "kept_total", "kept_total_with_justification",
                  "other", "other_total", "other_total_with_justification", "other_certificate"]
HEADER = """# Merge-and-chain certificates, ring size {ring}. Checked by: python -m src.check_merge_chains
# "configuration 3 merge 1~5 2~4" or "configuration 4 contract 1-9 3-9" (edges), then one line for each step:
# colouring, split (ad = the pairs ad | bc), swaps. Swap i-j: exchange the colours of each pair at the ring vertices
# i+1..j (i and j are change edges; edge i joins ring vertices i, i+1). Swap i-j+k-l: at i+1..j and k+1..l.
# With 2m change edges: Wi = the m swaps between neighbours among the m+1 change edges from i on; Fi = the m swaps
# from i to the 1st, 3rd, 5th, ... change edge after i. Each result extends into the configuration or is the
# colouring of an earlier step.
ring {ring}
"""


def from_search(line: str) -> dict | None:
    q = json.loads(line)
    if q.get("none"):
        return None
    kind = "merge" if "merge" in q else "contract"
    steps = []
    for s in q["steps"]:
        swaps = [tuple(x[:-1]) for x in s["chords"]]
        for swap, x in zip(swaps, s["chords"]):
            need(result(s["k"], s["split"], swap) == x[-1], "wrong-result", f"{s['k']} {s['split']} {x}")
        steps.append((s["k"], s["split"], swaps))
    return {"configuration": q["config"], kind: sorted(sorted(b) for b in q[kind]), "steps": steps}


def candidates(path: Path):
    if path == CHOICES:
        with path.open(encoding="utf-8", newline="") as f:
            for q in csv.DictReader(f):
                yield f"configuration {q['index']}", lambda: certificate_of_lines(q["other_certificate"].split(" / "))
    elif path.name.endswith((".jsonl", ".jsonl.gz")):
        with (gzip.open if path.suffix == ".gz" else open)(path, "rt", encoding="utf-8") as f:
            for number, line in enumerate(f, 1):
                yield f"line {number}", lambda: from_search(line)
    else:
        for lines in read(path)[1]:
            yield lines[0][:60], lambda: certificate_of_lines(lines)


def files_of(source: Path) -> list[Path]:
    if not source.is_dir():
        return [source]
    return sorted(p for pattern in ("ring-*.txt", "*.jsonl", "*.jsonl.gz") for p in source.glob(pattern))


def main(args) -> int:
    if len(args) < 1:
        raise SystemExit(__doc__)
    t0 = time.time()
    rest = Path(args[0])
    assert rest.resolve() != FOLDER.resolve(), "REST must be another folder"
    rest.mkdir(parents=True, exist_ok=True)
    FOLDER.mkdir(parents=True, exist_ok=True)
    configs = parse()
    best: dict[int, tuple] = {}                            # index -> (key, row, text)
    short: dict[int, tuple] = {}                           # index -> (total, total with justification, reducer, text)
    seen: set[tuple[int, str]] = set()
    bad = number = 0
    for path in [p for source in [FOLDER, rest, *[CHOICES] * CHOICES.exists(), *map(Path, args[1:])]
                 for p in files_of(source)]:
        for where, get in candidates(path):
            try:
                cert = get()
                if cert is None:
                    continue
                text = certificate_text(cert)
                index = cert["configuration"]
                if (index, text) in seen:
                    continue
                seen.add((index, text))
                number += 1
                found = check(certificate_of_lines(text.split("\n")[:-1]), configs)
            except (Rejected, KeyError, ValueError, TypeError) as e:
                bad += 1
                print(f"{path}, {where}: REJECTED, {type(e).__name__}: {e}", flush=True)
                continue
            row = row_of(configs[index - 1], cert, found, "")
            key = (row["total_with_justification"], row["total"])
            if index not in best or key < best[index][0]:
                best[index] = (key, row, text)
            if index not in short or key[::-1] < short[index][:2]:
                short[index] = key[::-1] + (row["reducer"], text)
        print(f"{path.name}: read, {time.time() - t0:.0f} s", flush=True)

    written: dict[Path, list] = {}
    for index in sorted(best):
        _, row, text = best[index]
        keep = row["ring"] <= MAX_RING or row["total"] <= MAX_LINES
        row["stored"] = "repository" if keep else "separate file"
        written.setdefault((FOLDER if keep else rest) / f"ring-{row['ring']:02d}.txt", []).append(text)
    for folder in (FOLDER, rest):
        for old in folder.glob("ring-*.txt"):
            if old not in written:
                old.unlink()
    for path, texts in written.items():
        ring = int(path.stem[5:])
        path.write_text(HEADER.format(ring=ring) + "\n" + "\n".join(texts), encoding="ascii", newline="\n")
    rows = sorted((row for _, row, _ in best.values()), key=lambda q: (q["ring"], q["index"]))
    TABLE.write_text(table_text(rows + lemma_rows(configs)), encoding="utf-8", newline="\n")
    other = 0
    with CHOICES.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(CHOICE_COLUMNS)
        for row in rows:
            total, with_justification, reducer, text = short[row["index"]]
            if total < row["total"]:
                other += 1
                w.writerow([row["index"], row["ring"], row["reducer"], row["total"], row["total_with_justification"],
                            reducer, total, with_justification, " / ".join(text.split("\n")[:-1])])
    print(f"{number} different certificates checked, {bad} rejected; {len(best)} configurations, "
          f"{sum(q['stored'] == 'repository' for q in rows)} of them stored in the repository; for {other} the choice "
          f"without justification would differ; {time.time() - t0:.0f} s")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
