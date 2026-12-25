"""Check the derivations of the draft L023: ring size 12. The files are in results/case_steps_12/, the table of all 175 configurations of
this ring size in results/case_steps_12.csv.

Usage:
  python -m src.check_ring12            everything but "reach" (about two minutes)
  python -m src.check_ring12 files      the files only (a few seconds)
  python -m src.check_ring12 reach      only the 13 configurations of section 7, all merges with all largest sets of added edges for each
                                        (about four minutes); without this word one of them, and for the others only the merge named
  python -m src.check_ring12 print      the tables of the draft, as computed

The exit code is 0 only if all is right. Do not run with python -O. What no program checks stands in the draft, section 8.

  results/case_steps_12/         the derivations with at most 60 by List, configuration-NNN.txt, and their library parts.txt
  results/case_steps_12/near/    the candidates with more, and their own library

Further lists of ring size 12 (with places or Rule R, for example) can go into a further folder; it has to be named in FOLDERS here and in
src/check_foundation_lists.py. The form of the files: src/ring12_lists.py. Used from L012, L015 and L018: src/check_added_edges.py,
src/ring11_sides.py, src/ring11_places.py, src/case_steps_claims.py.
"""
from __future__ import annotations

import re
import sys
import time
from pathlib import Path

from . import case_steps_claims as claims
from . import check_added_edges as A
from . import ring12_draft as draft
from . import ring12_limits as limits
from . import ring12_lists as lists
from .check_ring11 import folder_of, long_lists
from .merge_walk import Rejected, need
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "case_steps_12"
TABLE = ROOT / "results" / "case_steps_12.csv"
FOLDERS = {"": (92, 93, 99, 100, 109, 177, 236, 383, 390, 391, 392, 393), "near/": (69, 98, 176, 375, 376, 491, 508)}
NAMES = tuple(f"{f}configuration-{i:03}.txt" for f, some in FOLDERS.items() for i in some)


def read_texts(folder: Path = FOLDER) -> dict[str, str]:
    names = NAMES + tuple(f + "parts.txt" for f in FOLDERS)
    have = {f.relative_to(folder).as_posix() for f in folder.rglob("*.txt")}
    need(have == set(names), "format", f"the files in the folder: {sorted(have ^ set(names))}")
    return {x: (folder / x).read_text(encoding="utf-8") for x in names}


def check_file(cfgs, name: str, text: str, lemmas) -> dict:
    """One derivation; the folder says whether it is within the limit."""
    need((m := re.match(r"configuration (\d+)\n", text)) and int(m[1]) == int(re.search(r"-(\d{3})", name)[1]), "format",
         f"{name}: file name")
    c = cfgs[int(m[1]) - 1]
    need(c.r == limits.RING, "ring", name)
    n = lists.check_file(c, text, lemmas)
    need((n["total"] <= draft.LIMIT) == (folder_of(name) == ""), "count", f"{name}: the wrong folder")
    return n


def check_files(cfgs, texts) -> tuple[dict, dict, dict]:
    """Returns the libraries, the numbers of every derivation, and the sizes of the libraries."""
    libraries = {f: A.read_parts(texts[f + "parts.txt"]) for f in FOLDERS}
    found = {x: check_file(cfgs, x, texts[x], libraries[folder_of(x)]) for x in NAMES}
    for f, library in libraries.items():
        used = set().union(*(n["used"] for x, n in found.items() if folder_of(x) == f))
        need(used == set(library), "lemmas", f"{f}parts.txt: not used {sorted(set(library) - used)}")
    sizes = {f: (len({x.shape for x in y.values()}), len(y), sum(x.lines for x in y.values())) for f, y in libraries.items()}
    return libraries, found, sizes


def check_largest_sets(libraries, found, sets) -> int:
    """No word settled, no word of a lemma and no allowed word is in the largest consistent set of its ring."""
    n = 0
    for f, library in libraries.items():
        for x in library.values():
            need(x.word not in claims.largest_set(claims.as_config(x.disc)), "largest set", f"{f}parts.txt {x.word}")
            n += 1
    for name, x in found.items():
        both = sets[int(re.search(r"-(\d{3})", name)[1])] & x["settled"]
        need(not both, "largest set", f"{name}: {sorted(both)[:3]}")
        n += len(x["settled"])
    return n


def check_certain(cfgs, rows, sets, only=None) -> int:
    """The configurations with a row "none": the numbers of the csv are the smallest over all merges."""
    n = 0
    for x in draft.of_kind(rows, "none"):
        if only is None or x["index"] == only:
            y = limits.certain(cfgs[x["index"] - 1], sets[x["index"]])
            need(y["fewest"] == x["always"], "limits", f"{x['index']}: {y['fewest']} words of M")
            n += y["sets"]
    return n


def main(args: list[str]) -> int:
    if len(args) > 1 or args and args[0] not in ("files", "reach", "print"):
        print(__doc__)
        return 2
    what, t = args[0] if args else "", time.time()
    try:
        cfgs = parse()
        texts = read_texts()
        libraries, found, sizes = check_files(cfgs, texts)
        for name, n in found.items():
            print(f"{name}: {n['words']} words, {n['left']} left over; List {n['total']}, Word by word {n['by_word']}"
                  + f"; {len(n['steps'])} case steps" * bool(n["steps"]))
        print(f"{len(found)} derivations; {time.time() - t:.0f} s", flush=True)
        if what == "files":
            print("ok")
            return 0
        rows, sets = limits.check_table(cfgs, found, TABLE.read_text(encoding="utf-8"))
        print(f"{len(rows)} rows of the csv; {time.time() - t:.0f} s", flush=True)
        if what == "reach":
            n = check_certain(cfgs, rows, sets)
            print(f"13 configurations out of reach, {n} pairs of a merge and a largest set of added edges\nok, {time.time() - t:.0f} s")
            return 0
        print(f"{check_largest_sets(libraries, found, sets)} words are not in the largest consistent set; {time.time() - t:.0f} s", flush=True)
        few = limits.fewest_words()
        print(f"fewest words: {few}; {time.time() - t:.0f} s", flush=True)
        need(check_certain(cfgs, rows, sets, 137) == few["sets"], "limits", "the number of largest sets")
        print(f"137 is out of reach; {time.time() - t:.0f} s", flush=True)
        state = {"texts": texts, "found": found, "rows": rows, "sizes": sizes, "long": long_lists(), "fewest": few}
        if what == "print":
            for name, lines in draft.everything(state).items():
                print("\n".join([f"--- {name}", *lines]))
            print("\n".join(["--- sentences", *draft.sentences(state)]))
        else:
            draft.check_draft(state)
            print("draft: tables, printed derivations, sentences with numbers and the credit: as in the files or as computed")
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
