"""Bring in lemmas about parts and the proofs that use them, from the results of the search.

Usage:  python -m src.import_part_lemmas REST OLDER FILE_0 FILE_10 FILE_20 FILE_40

FILE_0 is a json file with proofs that use no lemma, FILE_10, FILE_20 and FILE_40 have proofs that use libraries of 10, 20 and
40 lemmas (entries "library" and "configurations", as the search wrote them). OLDER is a text file with one line
"certificates groups" for each pair of files of older proofs: merge-and-chain certificates, and for each the
colourings of K into which its extensions are grouped (both .jsonl). A line with one path names a file in the form of results/merge_chains/.

Everything is written in the format of src/check_part_lemmas.py into REST/0, REST/10, REST/20 and REST/40 and accepted there
before anything else happens. Then the files in results/part_lemmas/ (the library of 20 lemmas and the proofs with
at most 300 lines that use it) and results/part_lemmas.csv (one row for each configuration) are written.

The older proofs are checked with src/check_merge_chains.py, and here it is checked that every extension belongs to a
colouring of K that is listed. They are counted by the same rules as the new ones: one line for each colouring of K, each
allowed colouring and each swap. The colourings of K are those listed or, if these are fewer or none are listed, those that a greedy choice finds (`fewer_colourings`);
that there is no smaller choice is not claimed. Of several older proofs of one configuration the shortest is taken.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from . import check_part_lemmas as checker
from .check_merge_chains import certificate_of_lines, check, justification, read, reducer_text
from .check_part_lemmas import FOLDER, MAX_LINES, SPLITS, TABLE, change_edges, standard, written_out
from .rsst_format import parse

LIBRARY_HEADER = """# Lemmas about parts of a configuration. Checked by: python -m src.check_part_lemmas
# A shape: the neighbours of its vertices A, B, ... in cyclic order, all in one direction; 1, 2, ... are the positions of its ring.
# "E ab": a class, the colours of A, B, ... "step abacdb ad W2": the first step after "shape S3" is lemma S3.1, which says that the
# colouring abacdb of the ring is impossible. The format is described in src/check_part_lemmas.py.
"""
HEADER = """# Proofs that use lemmas about parts, ring size {ring}. Checked by: python -m src.check_part_lemmas
# "E abcd...": colours of the vertices r+1, ..., n of K. "X a..b S3.1 2,1,10,13,4,3 abacdb": colours outside a part (dots), the
# lemma, the ring of the part in the order of the lemma, its colours. "step": colouring, split, swaps, as in results/merge_chains/.
ring {ring}
"""


def lists_of(key: str) -> list[list[int | str]]:
    """'...B./A..../' (a dot for each edge that leaves) as lists of ring positions and letters. Position 1 is that of the
    first entry of A."""
    rows = [list(row) for row in key.split("/")[:-1]]
    assert rows[0][0] == "."
    walk, changes, x, i = [], 0, 0, 0                       # (vertex, place in its list, changes before)
    while not walk or (x, i) != (0, 0):
        walk.append((x, i, changes))
        i = (i + 1) % len(rows[x])
        if rows[x][i] == ".":
            changes += 1
        else:                                               # go on at the next vertex, after the edge back
            y = ord(rows[x][i]) - 65
            x, i = y, (rows[y].index(chr(65 + x)) + 1) % len(rows[y])
    for x, i, before in walk:
        rows[x][i] = before % changes + 1
    return rows


def step_line(q: dict) -> str:
    word, split = q["k"], q["split"].split("|")[0]
    assert "|".join(SPLITS[split]) == q["split"] and standard(word) == word
    swaps = [tuple(line["D"]) for line in q["lines"]]
    text = " ".join("+".join(f"{a}-{b}" for a, b in zip(s[::2], s[1::2])) for s in swaps)
    edges = change_edges(word, split)
    for short in (f"{kind}{e}" for kind in "WF" for e in edges):
        if set(written_out(short, edges, word)) == set(swaps):
            text = short
            break
    return f"step {word} {split} {text}"


def class_line(k: dict, vertices, number_of, names, library) -> str:
    """`names`: key of a shape -> (name, {word in standard form: number of the lemma}). An entry that does not belong into a class E is
    kept visible, so that the checker refuses it."""
    colours = "".join(k["g"].get(str(v), ".") for v in vertices)
    if k["kind"] == "E":
        return f"E {colours}"
    name, words = names[k["shape"]]
    ring, word = [number_of(y) for y in k["ring"]], k["word"]
    for s in library.shapes[name].piece.symmetries:         # read the ring so that the word is the one printed in the lemma
        read = "".join(word[i - 1] for i in s)
        if standard(read) in words:
            return f"X {colours} {name}.{words[standard(read)]} {','.join(str(ring[i - 1]) for i in s)} {read}"
    raise ValueError(f"{word} is not a lemma about {k['shape']}")


def library_of(entries) -> tuple[list[str], dict]:
    lines, names = [], {}
    # few vertices first, so that lemmas about parts of a shape come before it
    for number, o in enumerate(sorted(entries, key=lambda o: (o["key"].count("/"), o["key"])), 1):
        rows = lists_of(o["key"])
        r = max(y for row in rows for y in row if isinstance(y, int))
        assert r == o["ring"]
        lines.append(f"shape S{number}")
        lines += [f"{chr(65 + x)} " + " ".join(map(str, row)) for x, row in enumerate(rows)]
        earlier = checker.Library(lines[:lines.index(f"shape S{number}")]) if number > 1 else None
        for k in o["classes"]:                              # in the search the vertices of a shape are 0, 1, ...
            lines.append(class_line(k, range(len(rows)), lambda y: y if isinstance(y, int) else r + 1 + int(y), names, earlier))
        lines += [step_line(q) for q in o["steps"]]
        names[o["key"]] = f"S{number}", {q["k"]: i for i, q in enumerate(o["steps"], 1)}
    return lines, names


def proof_lines(o: dict, c, names, library) -> list[str]:
    reducer = {kind: sorted(sorted(b) for b in o[kind]) for kind in ("merge", "contract") if kind in o}
    lines = [f"configuration {c.index} {reducer_text(reducer)}"]
    lines += [class_line(k, range(c.r + 1, c.n + 1), int, names, library) for k in o["classes"]]
    return lines + [step_line(q) for q in o["steps"]]


def write_folder(folder: Path, library_lines, proofs: dict[int, list[list[str]]]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("ring-*.txt"):
        old.unlink()
    (folder / "library.txt").write_text(LIBRARY_HEADER + "\n".join(library_lines) + "\n", encoding="utf-8", newline="\n")
    for ring, blocks in proofs.items():
        (folder / f"ring-{ring:02d}.txt").write_text(HEADER.format(ring=ring) + "\n".join(x for b in blocks for x in b) + "\n",
                                                     encoding="utf-8", newline="\n")


def bring_in(source: Path, folder: Path, configs) -> list[checker.Proof]:
    data = json.loads(source.read_text(encoding="utf-8"))
    library_lines, names = library_of(data["library"])
    library = checker.Library(library_lines)
    proofs: dict[int, list[list[str]]] = {}
    for o in sorted(data["configurations"], key=lambda o: o["config"]):
        c = configs[o["config"] - 1]
        proofs.setdefault(c.r, []).append(proof_lines(o, c, names, library))
    write_folder(folder, library_lines, proofs)
    _, found, bad = checker.check_folder(folder, configs, quiet=True)
    if bad or len(found) != len(data["configurations"]):
        raise SystemExit(f"{source}: {bad} rejected, nothing more is written")
    print(f"{source.name}: {len(found)} proofs accepted", flush=True)
    return found


def fewer_colourings(piece: checker.Piece, words) -> list[str]:
    """Colourings of the piece, in standard form, such that each of these ring colourings extends to one of them: always the one that
    serves most of the words still open, in the end without those that turn out not to be needed."""
    serves: dict[str, set[str]] = {}

    def go(word: str, colour: dict, left: list[int]) -> None:
        if not left:
            serves.setdefault(standard(colour[v] for v in piece.vertices), set()).add(word)
            return
        for x in checker.COLOURS:
            if all(colour.get(y) != x for y in piece.near[left[0]]):
                go(word, colour | {left[0]: x}, left[1:])

    for word in words:
        go(word, dict(enumerate(word, 1)), piece.vertices)
    chosen, left = [], set(words)
    while left:
        best = min(serves, key=lambda g: (-len(serves[g] & left), g))
        chosen.append(best)
        left -= serves[best]
    for g in list(chosen):
        if set(words) <= set().union(*(serves[o] for o in chosen if o != g)):
            chosen.remove(g)
    return chosen


def certificate_of_json(q: dict) -> dict:
    kind = "merge" if "merge" in q else "contract"
    return {"configuration": q["config"], "steps": [(s["k"], s["split"], [tuple(x[:-1]) for x in s["chords"]]) for s in q["steps"]],
            kind: sorted(sorted(b) for b in q[kind])}


def older_rows(path: Path, configs) -> dict[int, tuple[int, int, int]]:
    """configuration -> (lines, comparisons, lines of the justification) of its shortest older proof."""
    best: dict[int, tuple[int, int, int]] = {}
    for line in path.read_text(encoding="utf-8").split("\n"):
        if not line.strip():
            continue
        source, *groups = (Path(x) for x in line.split())
        colourings: dict[int, list] = {}
        if groups:
            colourings = {q["config"]: [g["K"] for g in q["groups"]] for q in map(json.loads, groups[0].read_text().splitlines())}
            certificates = [certificate_of_json(q) for q in map(json.loads, source.read_text().splitlines()) if not q.get("none")]
        else:
            certificates = [certificate_of_lines(lines) for lines in read(source)[1]]
        shorter = 0
        for cert in certificates:
            c = configs[cert["configuration"] - 1]
            found = check(cert, configs)
            piece, sets = checker.piece_of(c), []
            listed = colourings.get(c.index)
            greedy = fewer_colourings(piece, found["extensions"])
            if listed is None or len(greedy) < len(listed):
                shorter += listed is not None
                listed = greedy
            for g in listed:
                sets.append(checker.check_class(piece, dict(kind="E", colours=dict(zip(piece.vertices, g, strict=True))), {}))
            for w in found["extensions"]:
                assert any(all(names[x] in z for x, z in zip(w, s)) for s in sets for names in checker.RENAMINGS), (c.index, w)
            inner = len({frozenset((x, y)) for x in piece.near for y in piece.near[x]})
            lines = len(sets) + len(found["allowed"]) + found["swap_lines"]
            row = (lines, len(sets) * inner + c.r * (len(found["allowed"]) + found["swap_lines"] + found["steps"]),
                   sum(justification(c, cert, found["contracted_colourings"])))
            best[c.index] = min(best.get(c.index, row), row)
        print(f"{source.parent.name}/{source.name}: {len(certificates)} older proofs accepted"
              + (f"; in {shorter} a greedy choice needs fewer colourings of K than listed" if groups else ""), flush=True)
    return best


def main(args) -> None:
    if len(args) != 6:
        raise SystemExit(__doc__)
    rest, configs = Path(args[0]), parse()
    older = older_rows(Path(args[1]), configs)
    found = {name: bring_in(Path(source), rest / name, configs) for name, source in zip(("0", "10", "20", "40"), args[2:])}
    rows = {p.config.index: checker.row_of(p) for p in found["20"]}
    for name in ("0", "10", "40"):
        for p in found[name]:
            q = checker.row_of(p)
            kinds = ["lines", "comparisons"] + (["own_lines", "own_comparisons"] if name != "0" else [])
            rows[p.config.index] |= {f"{kind}_{name}": q[kind] for kind in kinds}
    for i, row in rows.items():
        row |= dict(zip(("older_lines", "older_comparisons", "older_justification_lines"), older[i]))
    kept: dict[int, list[list[str]]] = {}
    for p in sorted(found["20"], key=lambda p: p.config.index):
        if rows[p.config.index]["lines"] <= MAX_LINES:
            kept.setdefault(p.config.r, []).append(p.lines)
    text = [line for line in checker.read_lines(rest / "20" / "library.txt")]
    write_folder(FOLDER, text, kept)
    TABLE.write_text(checker.table_text(sorted(rows.values(), key=lambda q: (q["ring"], q["index"]))), encoding="utf-8", newline="\n")
    print(f"written: {sum(map(len, kept.values()))} proofs, {len(rows)} rows")


if __name__ == "__main__":
    main(sys.argv[1:])
