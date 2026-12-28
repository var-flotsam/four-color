"""Check the four shorter derivations of a second search: draft L023, section 11, files in results/case_steps_second/.

Usage:
  python -m src.check_second_search            everything (some seconds)
  python -m src.check_second_search print      the tables of the section, as computed

236 (ring size 12), 326 and 567 (10) and 368 (11), each with at most 60 things to check by List, and their library parts.txt. Checked are
every line, both counts, that no row of paths, lemma, helper, place or line on a place is without use, that no part settles only words that
parts before it settle, that no word settled lies in the largest consistent set M, and in the draft the table SECOND, what was known before
in the two tables of what is not in the repository (of the 17 candidates also the ring size, and that the reducer stands in a table of L015
or L018), the sentences on what was not tried and on the gains, and the names of files. The new counts in those two tables are only copied,
and so is the second reducer of 242. The table SETS SECOND is checked by src/check_foundation_lists.py. The exit code is 0 only if all is right. Do not run with python -O.
The reader of the files is src/second_lists.py; the second way is src/test_second_search.py.
"""
from __future__ import annotations

import csv
import re
import sys
import time
from pathlib import Path

from . import case_steps_claims as claims
from . import check_added_edges as A
from . import second_lists as lists
from .added_edges_draft import compare, table
from .merge_walk import Rejected, need
from .ring11_draft import bold, reducer
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "case_steps_second"
DRAFT = ROOT / "notes" / "draft-L023-ring-12.md"
POINTER = ROOT / "notes" / "draft-L018-ring-11-and-shorter.md"
SECTION = "## 11. A second search: four shorter derivations"
LIMIT = 60
WHO = (236, 326, 368, 567)
# typed by hand from the drafts: the reducer and the first counts are the same as in these files
BEFORE = {236: "case_steps_12/configuration-236.txt", 326: "case_steps_11/steps/configuration-326.txt",
          368: "case_steps_11/configuration-368.txt", 567: "case_steps_11/steps/configuration-567.txt"}


def name_of(i: int) -> str:
    return f"configuration-{i:03}.txt"


def read_texts(folder: Path = FOLDER) -> dict[str, str]:
    names = {name_of(i) for i in WHO} | {"parts.txt"}
    have = {f.relative_to(folder).as_posix() for f in folder.rglob("*") if f.is_file()}
    need(have == names, "format", f"the files in the folder: {sorted(have ^ names)}")
    return {x: (folder / x).read_text(encoding="utf-8") for x in sorted(names)}


def check_file(cfgs, name: str, text: str, lemmas) -> dict:
    need((m := re.match(r"configuration (\d+)\n", text)) and name == name_of(int(m[1])), "format", f"{name}: file name")
    n = lists.check_file(cfgs[int(m[1]) - 1], text, lemmas)
    need(n["total"] <= LIMIT, "count", f"{name}: more than {LIMIT}")
    return n


def check_files(cfgs, texts) -> tuple[dict, dict]:
    library = A.read_parts(texts["parts.txt"])
    found = {i: check_file(cfgs, name_of(i), texts[name_of(i)], library) for i in WHO}
    unused = set(library) - set().union(*(n["used"] for n in found.values()))
    need(not unused, "lemmas", f"not used {sorted(unused)}")
    return library, found


def check_largest_sets(cfgs, library, found) -> int:
    """No word settled or allowed, and no word of a lemma, is in the largest consistent set M of its ring."""
    for x in library.values():
        need(x.word not in claims.largest_set(claims.as_config(x.disc)), "largest set", x.word)
    for i, n in found.items():
        both = claims.largest_set(cfgs[i - 1]) & n["settled"]
        need(not both, "largest set", f"{i}: {sorted(both)[:3]}")
    return len(library) + sum(len(n["settled"]) for n in found.values())


# --------------------------------------------------------------------------
# the section of the draft
# --------------------------------------------------------------------------

def counts_of(path: str) -> tuple[int, int, str]:
    """List, Word by word and the lines "merge" and "added edges" of a file of the first search (its own checker recounts it)."""
    text = (ROOT / "results" / path).read_text(encoding="utf-8")
    m = re.search(r"^count\n.*: (\d+)\nword by word: (\d+)$", text, re.M)
    need(m, "draft", path)
    return int(m[1]), int(m[2]), re.search(r"^merge .*\nadded edges .*$", text, re.M)[0]


def second_table(texts, found) -> list[str]:
    out = []
    for i, n in found.items():
        a, b, head = counts_of(BEFORE[i])
        need(head in texts[name_of(i)], "draft", f"{i}: another reducer than in {BEFORE[i]}")
        need(n["total"] < a and n["by_word"] <= b, "draft", f"{i}: not shorter than {a} / {b}")
        forms = n["forms"]
        of = lambda x: str(forms.count(x) or "")
        out.append([str(i), str(n["ring"]), reducer(n), bold(n["total"]), str(n["by_word"]), f"{a} / {b}", f"{n['places']} ({n['lines on places']})",
                    of("Rule R"), of("Rule R into a place"), of("cases"), of("cases on a place")])
    return table(["Configuration", "Ring", "Merge; added edges", "List", "Word by word", "Before", "Places (lines on them)", "Rule R", "Rule R into a larger place",
                  "Case steps in the list", "Case steps on a place"], out)


def rows_between(text: str, mark: str) -> list[list[str]]:
    a, b = f"<!-- BEGIN {mark} -->", f"<!-- END {mark} -->"
    need(text.count(a) == text.count(b) == 1, "draft", f"marks {mark}")
    lines = [x for x in text.split(a)[1].split(b)[0].split("\n") if x.startswith("|")]
    return [[y.strip() for y in x.strip("|").split("|")] for x in lines[2:]]


def known_counts() -> dict[int, tuple[int, int]]:
    with open(ROOT / "results" / "overview.csv", encoding="utf-8", newline="") as f:
        return {int(x["configuration"]): (int(x["smallest_list"]), int(x["smallest_word_by_word"])) for x in csv.DictReader(f)
                if x["smallest_list"]}


def rows_of_drafts() -> str:
    """The lines of L015 and L018, where the known reducers of the 17 candidates stand in tables."""
    return "\n".join((ROOT / "notes" / x).read_text(encoding="utf-8") for x in ("draft-L015-ring-10.md", "draft-L018-ring-11-and-shorter.md"))


def check_outside(text: str, before: str) -> tuple[int, int]:
    """The two tables of what is not in the repository. Compared are the counts known before; the new ones are copied by hand, and here only
    their form is read: the new List is below the known one and above the limit. before: the sections before this one, with those not tried."""
    known, seen, rings, drafts = known_counts(), [], {c.index: c.r for c in parse()}, rows_of_drafts()
    for i, ring, red, old, new in ((int(x[0]), *x[1:]) for x in rows_between(text, "ONLY COPIED")):
        need(ring == str(rings.get(i)), "draft", f"{i}: ring size {rings.get(i)}, not {ring}")
        first = red.split(" (second: ")[0]           # only 242 has a second one, which stands in no draft
        need((first == red) == (i != 242) and re.search(rf"^\| {i}(?: \*)? \|.*\| {re.escape(first)} \|", drafts, re.M), "draft",
             f"{i}: the reducer {red} is in no table of L015 or L018")
        need(i in known and old == "{} / {}".format(*known[i]), "draft", f"{i}: known are {known.get(i)}, not {old}")
        need((m := re.fullmatch(r"(\d+) / (\d+)(?:; (\d+) / (\d+))?", new)) and LIMIT < int(m[1]) < known[i][0], "draft", f"{i}: {new}")
        seen.append(i)
    need(len(set(seen)) == len(seen) == 17 and not set(seen) & set(WHO), "draft", f"17 candidates, not {len(set(seen))}")
    with open(ROOT / "results" / "case_steps_12.csv", encoding="utf-8", newline="") as f:
        first = {int(x["configuration"]): x for x in csv.DictReader(f) if x["kind"] == "tried"}
    tried = rows_between(text, "NOT IMPROVED")
    never = {int(x) for x in re.findall(r"\d+", before.split("<!-- BEGIN NOT TRIED -->")[1].split("<!-- END NOT TRIED -->")[0].split(":")[1])}
    for i, search, file, new in ((int(x[0]), *x[1:]) for x in tried):
        need(i in first or i in never, "draft", f"{i}: neither tried nor not tried")
        old = first.get(i, {"search_total": "not tried", "list": ""})
        need(search == old["search_total"] and file == (f"{old['list']} / {old['word_by_word']}" if old["list"] else ""), "draft", f"{i}: {search}, {file}")
        need(re.fullmatch(r"\d+", new), "draft", f"{i}: {new}")
    need(len({x[0] for x in tried}) == len(tried), "draft", "a configuration twice")
    return len(seen), len(tried)


def not_tried(part: str) -> str:
    """The sentence on the configurations of ring sizes 9 to 11 that the second search left out. Those tried are read from the section, the
    lists from results/overview.csv."""
    flat = " ".join(part.split())
    a = re.search(r"best totals without gain were: ([\d, ]+);", flat)
    b = re.search(r"For (\d+) \(\d+, known \d+\), (\d+) \(\d+\) and (\d+) \(\d+\) the totals are smaller", flat)
    need(a and b, "draft", "the totals without gain at ring sizes 9 to 11")
    known, rings = known_counts(), {c.index: c.r for c in parse() if 9 <= c.r <= 11}
    some = [int(x.split()[0]) for x in a[1].split(", ")] + [int(x) for x in b.groups()]
    some += [int(x[0]) for x in rows_between(part, "ONLY COPIED")] + [i for i in WHO if i in rings]
    need(len(some) == len(set(some)) and set(some) <= set(rings), "draft", f"tried at ring sizes 9 to 11: {sorted(some)}")
    above = [i for i in rings if i in known and known[i][0] > LIMIT]
    out, short = [i for i in above if i not in some], [i for i in rings if i in known and known[i][0] <= LIMIT and i not in some]
    need({rings[i] for i in out} == {11}, "draft", "ring sizes of those left out")
    near = ", ".join(f"{i} ({known[i][0]})" for i in sorted(short, key=lambda i: (-known[i][0], i)) if known[i][0] >= 50)
    none = sorted(i for i in rings if i not in known)
    return (f"At ring sizes 9 to 11 it tried {len(some)} configurations. **It did not try {len(out)} of the {len(above)} there whose shortest list is above "
            f"{LIMIT};** these {len(out)} have ring size 11 and at least {min(known[i][0] for i in out)} by List. Nor did it try {len(short)} whose list is within "
            f"{LIMIT}, among them some near the limit: {near}; nor {', '.join(map(str, none[:-1]))} and {none[-1]}, which have no list of this form.")


def sentences(library, found) -> list[str]:
    lemmas, shapes = len(library), len({x.shape for x in library.values()})
    return [f"`results/case_steps_second/parts.txt` has {shapes} shapes with {lemmas} lemmas and {sum(x.lines for x in library.values())} lines",
            *(f"**{i}** went from {counts_of(BEFORE[i])[0]} to {n['total']}" for i, n in found.items()),
            "Only for {} is the gain more than two.".format(", ".join(str(i) for i, n in found.items() if counts_of(BEFORE[i])[0] - n["total"] > 2)),
            "By Word by word {} stays the same.".format(", ".join(str(i) for i, n in found.items() if counts_of(BEFORE[i])[1] == n["by_word"]))]


def check_draft(texts, library, found, text: str | None = None, pointer: str | None = None) -> tuple[int, int]:
    text = DRAFT.read_text(encoding="utf-8") if text is None else text
    pointer = POINTER.read_text(encoding="utf-8") if pointer is None else pointer
    need(text.count("\n" + SECTION + "\n") == 1, "draft", "the section")
    before, part = text.split("\n" + SECTION + "\n")
    compare(part, "SECOND", second_table(texts, found))
    flat = " ".join(part.split())
    for said in [*sentences(library, found), not_tried(part)]:
        need(said in flat, "draft", f"it does not say: {said}")
    for name in re.findall(r"`((?:src|results|notes)/[\w/.-]*)`", part):
        need((ROOT / name).exists(), "draft", f"{name} does not exist")
    said = ", ".join(f"{i} ({n['total']} / {n['by_word']})" for i, n in found.items() if n["ring"] < 12)
    need(said in " ".join(pointer.split()), "draft", f"the pointer in L018 does not say: {said}")
    return check_outside(part, before)


def main(args: list[str]) -> int:
    if args not in ([], ["print"]):
        print(__doc__)
        return 2
    t = time.time()
    try:
        cfgs, texts = parse(), read_texts()
        library, found = check_files(cfgs, texts)
        for i, n in found.items():
            print(f"{i}: {n['words']} words, {n['left']} left over; List {n['total']}, Word by word {n['by_word']}; {', '.join(n['forms'])}")
        if args:
            part = DRAFT.read_text(encoding="utf-8").split("\n" + SECTION + "\n")[1]
            print("\n".join([*second_table(texts, found), *sentences(library, found), not_tried(part)]))
            return 0
        print(f"{check_largest_sets(cfgs, library, found)} words are not in the largest consistent set; {time.time() - t:.0f} s", flush=True)
        a, b = check_draft(texts, library, found)
        print(f"draft: the table SECOND as computed; the counts known before of {a} candidates and of {b} configurations of ring size 12 as in the "
              "csv files, and ring size and reducer of the first. The new counts of these are only copied")
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
