"""Check the proofs of the draft L018: ring size 11, and shorter derivations for ring sizes 9 and 10. The files are in
results/case_steps_11/, the table of all 81 configurations of ring size 11 in results/case_steps_11.csv.

Usage:
  python -m src.check_ring11            everything but "parts" (about a minute)
  python -m src.check_ring11 files      the files and the csv only (a few seconds)
  python -m src.check_ring11 parts      only the statement on 116 with all proper parts of K (about two minutes); without
                                        this word the parts have a ring of at most 9 positions
  python -m src.check_ring11 print      the tables of the draft, as computed

The exit code is 0 only if all is right. Do not run with python -O. What no program checks stands in the draft, section 9.

Three folders, each with its own library parts.txt; a name P1, P2, ... means the lemma of the same folder:

  results/case_steps_11/         lists as in results/added_edges/ (section "list"), or tables of sides (src/ring11_sides.py)
                                 one-table-NNN.txt: seven configurations with the side V4 or V5 of catalogue.txt
  results/case_steps_11/near/    the same, for the near misses of ring size 11
  results/case_steps_11/steps/   case steps, places and Rule R (src/ring11_places.py), ring sizes 9 and 10

configuration-NNN.txt is the main derivation, configuration-NNN-list.txt a second one.
Used from L012 and L015: src/check_added_edges.py (paths, conditions (a) and (b), words, lists, lemmas, both counts),
src/check_case_steps.py (patterns), src/case_steps_claims.py (largest consistent set, all safe merges).
"""
from __future__ import annotations

import csv
import re
import sys
import time
from pathlib import Path

from . import case_steps_claims as claims
from . import check_added_edges as A
from . import ring11_draft as draft
from . import ring11_limits as limits
from . import ring11_places as places
from . import ring11_sides as sides
from .added_edges import Disc, allowed_words
from .merge_walk import Rejected, need
from .rsst_format import parse
from .stage3_small_identities import partition_is_safe

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "case_steps_11"
TABLE = ROOT / "results" / "case_steps_11.csv"
MAIN = tuple(f"configuration-{i:03}.txt" for i in (14, 21, 31, 70, 71, 72, 82, 105, 134, 202, 329, 349, 350, 355, 368, 583)) \
    + ("configuration-072-list.txt",) + tuple(f"one-table-{i:03}.txt" for i in (45, 46, 70, 71, 72, 349, 350))
NEAR = tuple(f"near/configuration-{i:03}.txt" for i in (78, 115, 130, 242, 333, 363, 569, 572, 622))
STEPS = tuple(f"steps/configuration-{i:03}.txt" for i in (11, 13, 26, 28, 29, 33, 117, 325, 326, 567)) \
    + ("steps/configuration-325-list.txt",)
LIBRARIES = tuple(f + "parts.txt" for f in ("", "near/", "steps/"))
COLUMNS = ["configuration", "vertices", "merge", "added_edges", "words", "not_extending", "left_over", "list", "word_by_word",
           "long_list", "largest_set", "file"]
NOTHING = (116, 334)                                # no derivation at all
LONG = (("merge_chains.csv", "total_with_justification"), ("part_lemmas.csv", "lines_with_justification"),
        ("part_lemmas_shorter.csv", "lines_with_justification"))


def read_texts(folder: Path = FOLDER) -> dict[str, str]:
    names = MAIN + NEAR + STEPS + LIBRARIES + ("catalogue.txt",)
    have = {f.relative_to(folder).as_posix() for f in folder.rglob("*.txt")}
    need(have == set(names), "format", f"the files in the folder: {sorted(have ^ set(names))}")
    return {x: (folder / x).read_text(encoding="utf-8") for x in names}


def not_extending(c, words) -> int:
    disc = Disc(c.r, {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)})
    return sum(not disc.extends(w) for w in words)


def check_file(cfgs, name: str, text: str, lemmas) -> dict:
    """One derivation, and how many of the allowed words do not extend. With cells fewer words can be left over."""
    n = check_steps(cfgs, name, text, lemmas)
    n["stay"] = not_extending(cfgs[draft.index_of(name) - 1], allowed_words(n["ring"], n["merge"], n["edges"]))
    need(n["left"] <= n["stay"] and (n.get("cells") or n["left"] == n["stay"]), "words", f"{name}: left over")
    return n


def check_steps(cfgs, name: str, text: str, lemmas) -> dict:
    """The lines of one derivation. lemmas: the library of its folder."""
    need((m := re.match(r"configuration (\d+)\n", text)) and int(m[1]) == int(re.search(r"-(\d{3})", name)[1]), "format",
         f"{name}: file name")
    c = cfgs[int(m[1]) - 1]
    if name.startswith("steps/"):
        return places.check_file(c, text, lemmas)
    if "\nsides\n" in text:
        n = sides.check_sides(c, text, lemmas)
        need(not n["unused"], "superfluous", f"{name}: a cell")
        return n
    p = A.read_proof(text)
    need(z := re.search(r": (\d+)$", p.sections["count"][0]), "format", f"{name}: count")
    n = A.check_proof(c, p, lemmas, int(z[1]) > A.LIMIT, sides.check_paths)
    words = set(allowed_words(c.r, p.merge, p.edges))
    return {**n, "merge": p.merge, "edges": p.edges, "settled": n["settled"] | words}


def folder_of(name: str) -> str:
    return name.rpartition("/")[0] + "/" * ("/" in name)


def check_files(cfgs, texts) -> tuple[dict, dict, list, dict]:
    """All files. Returns the libraries, the numbers of every derivation, the sides, and the sizes of the libraries."""
    libraries = {"": A.read_parts(texts["parts.txt"]), "near/": A.read_parts(texts["near/parts.txt"]),
                 "steps/": places.read_library(texts["steps/parts.txt"])}
    found = {x: check_file(cfgs, x, texts[x], libraries[folder_of(x)]) for x in MAIN + NEAR + STEPS}
    some = [sides.check_catalogue(t.strip("\n"), cfgs, libraries[""]) for t in texts["catalogue.txt"].split("\n\n")]
    need([s["name"] for s in some] == ["V1", "V2", "V3", "V4", "V5"], "format", "the sides of the catalogue")
    for f, library in libraries.items():
        used = set().union(*(n["used"] for x, n in found.items() if folder_of(x) == f), *(s["used"] for s in some if not f))
        need(used == set(library), "lemmas", f"{f}parts.txt: not used {sorted(set(library) - used)}")
    get = lambda x, key: x[key] if isinstance(x, dict) else getattr(x, key)
    sizes = {f: (len({get(x, "shape") for x in y.values()}), len(y), sum(get(x, "lines") for x in y.values()))
             for f, y in libraries.items()}
    return libraries, found, some, sizes


def check_one_table(found, some) -> None:
    """In the files one-table-NNN.txt the cut is the vertex h of V4 or V5 at its place, and one of the sides is that side."""
    where = {(i, h, tuple(sorted(x))) for s in some if s["name"] in ("V4", "V5") for i, h, x, _ in s["places"]}
    for name, n in found.items():
        if name.startswith("one-table"):
            i = int(name[-7:-4])
            need(any((i, n["cut"][0], tuple(x)) in where for x, _ in n["arcs"]) and len(n["cut"]) == 1, "sides", name)


def long_lists() -> dict[int, int]:
    """The smallest number of lines, with the justification, among the long lists of L007 and L008."""
    out: dict[int, int] = {}
    for name, column in LONG:
        with open(ROOT / "results" / name, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                if row[column].isdigit():
                    i = int(row["index"])
                    out[i] = min(int(row[column]), out.get(i, 10 ** 9))
    return out


def check_row(cfgs, found, row: dict, long: dict, m: set | None = None) -> tuple[dict, set]:
    """One row of the csv. Returns what it says and the largest consistent set M (m, if it is known already)."""
    need(None not in row and None not in row.values() and row["configuration"].isdigit(), "csv", f"{row}")
    i = int(row["configuration"])
    c, what = cfgs[i - 1], f"csv, {i}"
    need(c.r == 11, "csv", what)
    m = claims.largest_set(c) if m is None else m
    need(row["vertices"] == str(c.n - c.r) and row["largest_set"] == str(len(m)) and row["long_list"] == str(long[i]),
         "csv", f"{what}: vertices, long list or largest set")
    out = {"index": i, "vertices": c.n - c.r, "long": long[i], "largest": len(m), "file": row["file"], "merge": None, "total": None}
    if i in NOTHING:
        need(not any(row[k] for k in COLUMNS[2:9] + ["file"]), "csv", what)
        return out, m
    merge = tuple(tuple(int(x) for x in b.split()) for b in re.findall(r"\{([\d ]+)\}", row["merge"]))
    edges = tuple(tuple(int(x) for x in e.split("-")) for e in re.findall(r"\d+-\d+", row["added_edges"]))
    need(row["merge"] == " ".join("{" + " ".join(map(str, b)) + "}" for b in merge)
         and row["added_edges"] == (" ".join(f"{x}-{y}" for x, y in edges) or "none"), "csv", what)
    need(all(1 <= x <= 11 for b in merge + edges for x in b), "csv", f"{what}: positions")
    A.check_drawable(11, merge, edges)
    need(partition_is_safe(c, [[x - 1 for x in b] for b in merge]) and set(edges) <= set(claims.edges_allowed(claims.Tests(c), merge)),
         "csv", f"{what}: the reducer")
    words = allowed_words(11, merge, edges)
    total, left, by_word = (int(row[k]) for k in ("list", "left_over", "word_by_word"))
    need(row["words"] == str(len(words)) and not m & set(words), "csv", f"{what}: words")
    stay = not_extending(c, words)
    need(row["not_extending"] == str(stay), "csv", f"{what}: words that do not extend")
    need(left <= stay <= len(words) < by_word and total < by_word, "csv", f"{what}: counts")
    need(bool(row["file"]) == (total <= draft.NEAR), "csv", f"{what}: file")
    if row["file"]:
        need(row["file"] in found and int(re.search(r"-(\d{3})", row["file"])[1]) == i, "csv", f"{what}: file")
        n = found[row["file"]]
        need((merge, edges, left, total, by_word) == (n["merge"], n["edges"], n["left"], n["total"], n["by_word"]),
             "csv", f"{what}: not as in the file")
    return {**out, "merge": merge, "edges": edges, "words": len(words), "stay": stay, "left": left, "total": total, "by_word": by_word}, m


def check_table(cfgs, found, text: str) -> tuple[list[dict], dict]:
    """The csv: all configurations of ring size 11 once; the reducer is drawable, safe and has (a) and (b); the number of
    allowed words, and of those that do not extend; no allowed word in the largest consistent set. "left_over", "list" and
    "word_by_word" are compared with the file; if there is none, they are only copied from a derivation that is not in the
    repository, and any numbers in the right order are accepted. Returns rows and sets M."""
    lines = text.rstrip("\n").split("\n")
    need(lines[0] == ",".join(COLUMNS), "csv", "columns")
    some, long = list(csv.DictReader(lines)), long_lists()
    need([x["configuration"] for x in some] == [str(i) for i, c in enumerate(cfgs, 1) if c.r == 11], "csv", "the rows")
    both = [check_row(cfgs, found, row, long) for row in some]
    return [x for x, _ in both], {x["index"]: m for x, m in both}


def check_largest_sets(cfgs, libraries, found) -> int:
    """No word settled, no word of a lemma and no word that a reducer allows is in the largest consistent set of its ring.
    This does not use the steps at all."""
    n = 0
    for f, library in libraries.items():
        for x in library.values():
            disc, word = (x["disc"], x["word"]) if isinstance(x, dict) else (x.disc, x.word)
            need(word not in claims.largest_set(claims.as_config(disc)), "largest set", f"{f}parts.txt {word}")
            n += 1
    for name, x in found.items():
        both = claims.largest_set(cfgs[int(re.search(r"-(\d{3})", name)[1]) - 1]) & x["settled"]
        need(not both, "largest set", f"{name}: {sorted(both)[:3]}")
        n += len(x["settled"])
    return n


def left_over(text: str) -> tuple[list[str], list[str]]:
    """The words left over and the words allowed, for the rules in words."""
    s = text.split("\n")
    merge = tuple(tuple(int(x) for x in b.split(", ")) for b in re.findall(r"\{(.*?)\}", s[2]))
    edges = tuple(tuple(int(x) for x in e.split("-")) for e in re.findall(r"\d+-\d+", s[3]))
    out = text.split("\nleft over\n")[1]
    out = re.split(r"\n(?:list|steps)\n", out)[0]
    return out.split(), allowed_words(int(s[1].split()[1]), merge, edges)


def check_words(cfgs, some, texts) -> str:
    """The sentences on the sides and the rules for the words left over."""
    limits.check_places(cfgs, some)
    n = limits.check_sentences(cfgs, some)
    pairs = {21: "", 134: "", 26: "steps/"}
    both = {i: left_over(texts[f"{f}configuration-{i:03}.txt"]) for i, f in pairs.items()}
    k = limits.check_rules({i: x[0] for i, x in both.items()}, {i: x[1] for i, x in both.items()})
    return f"places of V1 to V5; the sentences on V4 and V5 for {n} words with a colour of h; words left over by rule: {k}"


def check_116(cfgs, longest_ring: int) -> tuple[dict, str]:
    c = cfgs[115]
    words, parts, out = limits.underivable(c, longest_ring)
    m = claims.largest_set(c)
    need(m <= words, "largest set", "116: a word of M has a derivation")
    x = claims.reach(c, words)
    need(x["fewest"] > 0, "limits", "116: a reducer allows only words with a derivation")
    return x, (f"116: {len(words)} words without a derivation ({parts} parts, {out} left out, ring at most {longest_ring}); at least "
               f"{x['fewest']} are always allowed")


def main(args: list[str]) -> int:
    if len(args) > 1 or args and args[0] not in ("files", "parts", "print"):
        print(__doc__)
        return 2
    what, t = args[0] if args else "", time.time()
    try:
        cfgs = parse()
        if what == "parts":
            x, said = check_116(cfgs, 12)
            need(f"{x['words']} words have no derivation" in draft.DRAFT.read_text(encoding="utf-8"), "draft", "116")
            print(f"{said}\nok, {time.time() - t:.0f} s")
            return 0
        texts = read_texts()
        libraries, found, some, sizes = check_files(cfgs, texts)
        check_one_table(found, some)
        for name, n in found.items():
            print(f"{name}: {n['words']} words, {n['left']} left over; List {n['total']}, Word by word {n['by_word']}")
        rows, sets = check_table(cfgs, found, TABLE.read_text(encoding="utf-8"))
        state = {"texts": texts, "found": found, "sides": some, "rows": rows, "libraries": sizes}
        print(f"{len(found)} derivations, {len(some)} sides, {len(rows)} rows of the csv; {time.time() - t:.0f} s", flush=True)
        if what == "files":
            print("ok")
            return 0
        print(f"{check_largest_sets(cfgs, libraries, found)} words are not in the largest consistent set; {time.time() - t:.0f} s")
        print(f"{check_words(cfgs, some, texts)}; {time.time() - t:.0f} s", flush=True)
        of_334 = claims.reach(cfgs[333], sets[334])
        need(of_334["fewest"] > 0, "limits", "334: a reducer allows no word of M")
        of_116, said = check_116(cfgs, 9)
        print(f"334: at least {of_334['fewest']} words of M are always allowed; {said}; {time.time() - t:.0f} s", flush=True)
        state["reach"] = {334: of_334, 116: of_116, "M 116": len(sets[116])}
        state["low"] = {r: limits.fewest_words(r) for r in (5, 7, 9, 11)}
        need(all(min(low) == 3 ** ((r - 3) // 2) for r, (_, _, low) in state["low"].items()), "limits", "fewest words")
        state["without"] = limits.no_81(cfgs, sorted(sets), sets)
        print(f"fewest words {({r: min(x[2]) for r, x in state['low'].items()})}; {time.time() - t:.0f} s", flush=True)
        if what == "print":
            for name, lines in draft.everything(state).items():
                print("\n".join([f"--- {name}", *lines]))
        else:
            draft.check_draft(state)
            print("draft: tables, printed proofs and the lines with numbers: as in the files or as computed")
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
