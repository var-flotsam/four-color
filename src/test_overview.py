"""Second ways and damage tests for src/make_overview.py.

Usage:  python -m src.test_overview        (under a minute; exit code 0 only if all is right)

1. The counts List and Word by word that the overview takes from the tables of the drafts are compared with the last lines of the
   files of the lists themselves. A number that has no file, and a file without a number in the overview, are named and counted.
2. Statements that the drafts make about each other are compared with the overview: the fans of L017, the smallest counts of ring
   size 10 in L018, the long lists in results/case_steps_11.csv, the sections "Covers" of the adopted lemmas.
3. Damage. Every table that is read, the csv files, the file made by hand, the csv and the page are changed at one place at a
   time. Each change has to be refused, or to show in the result, so that the check mode fails. What is not noticed is an error of
   this test. The files on disk are not touched.
"""
from __future__ import annotations

import csv
import io
import re
import sys
from collections import Counter

from . import make_overview as mo
from .make_overview import Rejected, collect, marked, need, numbers, table

FOLDERS = ("added_edges", "case_steps", "case_steps_11", "case_steps_12", "case_steps_second", "case_tables")
DISK = mo.read


# --------------------------------------------------------------------------
# 1 and 2: second ways
# --------------------------------------------------------------------------

def counted_files() -> dict[tuple, str]:
    """(configuration, List, Word by word) of every file of a list, from its last lines."""
    out = {}
    for folder in FOLDERS:
        for path in sorted((mo.ROOT / "results" / folder).rglob("*.txt")):
            text = path.read_text(encoding="utf-8")
            word = re.findall(r"^\s*(?:as in L012, )?word by word:.*?(\d+)\s*$", text, re.M | re.I)
            if not word:
                continue
            before = text[:text.lower().rindex("word by word:")].rstrip().split("\n")
            lines = [x for x in before[-3:] if re.search(r": *\d+$", x)]
            who = re.search(r"\bconfiguration (\d+)\b", text, re.I)
            need(who and lines, path.name, "no counts")
            out.setdefault((int(who[1]), int(re.search(r"(\d+)$", lines[-1])[1]), int(word[-1])), f"{folder}/{path.name}")
    return out


def second_ways(rows) -> None:
    files = counted_files()
    copied = {int(x["configuration"]) for x in table("results/case_steps_11.csv") if x["list"] and not x["file"]}
    ours = {(r.index, a, b): d for r in rows.values() for a, b, d in r.lists}
    with_file = [k for k in ours if k in files]
    without = sorted(k for k in ours if k not in files and not (k[0] in copied and ours[k] == "L018"))
    unused = sorted((files[k], *k) for k in files if k not in ours)
    print(f"lists: {len(ours)} pairs of counts, {len(with_file)} stand at the end of a file, {len(copied)} are copied counts, "
          f"{len(without)} neither: {without}")
    print(f"files whose counts are not in the overview: {len(unused)}: {unused}")
    need(not without, "a pair of counts without a file:", without)

    # L017 says for each fan where its proof is
    fans = 0
    for x in marked("L017", "FANS", "Configurations", "Proof", "List", "Word by word"):
        said = re.match(r"\[(L0\d\d)\]", x["Proof"])
        said = said[1] if said else "L017"
        for i in numbers(x["Configurations"]):
            need(said in rows[i].drafts, "L017 names", said, "for", i, "the overview", rows[i].drafts)
            need(x["List"] == "–" or (*numbers(x["List"] + " " + x["Word by word"]), said) in rows[i].lists, "L017: counts of", i)
            fans += 1
    need(fans == 6, "fans in L017:", fans)

    # L018, third row of its head table: which configurations of ring size 10 are within the limit, and the smallest count (L023 is later)
    row = marked("L018", "HEAD", "Which (List / Word by word)")[2]
    text = " ".join(row.values())
    said = {(int(i), int(n)) for i, n in re.findall(r"(\d+) \((\d+)\)", text)}
    older = {r.index: [y for y in r.lists if y[2] != "L023"] for r in rows.values() if r.ring == 10}
    ten = {(i, n) for i, some in older.items() if some for n in (min(y[0] for y in some), min(y[1] for y in some)) if n <= mo.LIMIT}
    need(said == ten, "L018, ring size 10:", sorted(said ^ ten))

    long = 0
    for x in table("results/case_steps_11.csv"):
        r = rows[int(x["configuration"])]
        need(int(x["long_list"]) == min(y[0] for y in (r.long7, r.long8) if y), "long list of", r.index)
        long += 1

    # the adopted lemmas, from their sections "Covers" and from the names of the stored certificates
    stored = {(p.name[:4], int(p.stem.rsplit("-", 1)[1])) for p in (mo.ROOT / "lemmas/certificates").glob("L*-config-*.json")}
    adopted = {(r.adopted, r.index) for r in rows.values() if r.adopted}
    need(stored == adopted, "certificates of the adopted lemmas", sorted(stored ^ adopted))
    print(f"agree: {fans} fans in L017, {len(said)} counts of ring size 10 in L018, {long} long lists, {len(adopted)} adopted configurations")


# --------------------------------------------------------------------------
# 3: damage
# --------------------------------------------------------------------------

SEEN: Counter = Counter()
MISSED: list[str] = []


def noticed(path: str, text: str, what: str, truth, right=False) -> None:
    """With `text` in place of the file, the program must refuse or write something else than it writes now. `right`: the changed
    table is right as well, and says less or the same."""
    need(text != DISK(path), "test", what, "changes nothing")
    mo.read = lambda p: text if p == path else DISK(p)
    try:
        now = mo.make()
        if now == truth and right:
            SEEN["harmless: the csv of L018 has these counts for this configuration too"] += 1
        elif now == truth:
            MISSED.append(what)
        else:
            SEEN["shows in the result"] += 1
    except Rejected:
        SEEN["refused"] += 1
    finally:
        mo.read = DISK


def bump(line: str, at: re.Match) -> str:
    return line[:at.start()] + str(int(at[0]) + 1) + line[at.end():]


def damage_tables(truth) -> None:
    """Every number in the columns that are read, one higher."""
    reads = (("L010", "TABLE", ("Configuration", "Ring")), ("L011", "TABLE", ("Configuration", "Theorem", "Ring", "Separate things to check")),
             ("L012", "TABLE", ("Configuration", "Ring", "In words", "List", "Word by word")),
             ("L013", "LISTS", ("Configuration", "List", "Word by word")), ("L014", "MEMBERS", ("Configuration", "By the rule of L011")),
             ("L014", "COUNTS", ("Configuration", "Things to check", "List (L012)", "Word by word (L012)")),
             ("L015", "TABLE", ("Configuration", "List", "Word by word", "By two sides: List / Word by word (kinder)")),
             ("L018", "SHORTER", ("Configuration", "Ring", "List", "Word by word")),
             ("L018", "ONE", ("Configuration", "Ring", "List", "Word by word")), ("L019", "MEMBERS", ("Configuration", "Here")),
             ("L022", "COUNTS WORDS", ("Theorem", "Members among the 633", "Lemmas")),
             ("L022", "COUNTS LONG", ("Theorem", "Members among the 633", "Lemmas")),
             ("L024", "COUNTS WORDS", ("Theorem", "Members among the 633", "Lemmas")),
             ("L024", "COUNTS LONG", ("Theorem", "Members among the 633", "Lemmas")),
             ("L023", "HEAD", ("Configuration", "List", "Word by word")), ("L023", "NEAR", ("Configuration", "List", "Word by word")),
             ("L023", "SECOND", ("Configuration", "Ring", "List", "Word by word", "Before")))
    for name, mark, columns in reads:
        path = mo.draft_path(name)
        text = DISK(path)
        start = text.index(f"<!-- BEGIN {mark} -->")
        head, part, tail = text[:start], text[start:text.index(f"<!-- END {mark} -->")], text[text.index(f"<!-- END {mark} -->"):]
        lines = part.split("\n")
        rows = [i for i, ln in enumerate(lines) if ln.startswith("|")]
        titles = [x.strip() for x in lines[rows[0]].strip("|").split("|")]
        copies = [x for x in rows if (name, mark) == ("L018", "ONE") and csv_has(lines[x])]
        for i in rows[2:]:
            cells = lines[i].split("|")
            for c in columns:
                j = titles.index(c) + 1
                for at in list(re.finditer(r"\d+", cells[j]))[:2]:
                    new = "|".join(cells[:j] + [bump(cells[j], at)] + cells[j + 1:])
                    noticed(path, head + "\n".join(lines[:i] + [new] + lines[i + 1:]) + tail, f"{name} {mark}: {lines[i]} -> {new}", truth, i in copies and csv_has(new))
            noticed(path, head + "\n".join(lines[:i] + lines[i + 1:]) + tail, f"{name} {mark} without {lines[i]}", truth, i in copies)
        noticed(path, text.replace(f"<!-- END {mark} -->", ""), f"{name} without the mark END {mark}", truth)


def damage_heads(truth) -> None:
    """The tables without marks: every number in the columns that are read, one higher, every row left out, and the words that
    say what kind of proof it is. The head of L018 as well."""
    own = "| Section | Configurations | Form of the proof | Separate things to check |"
    for path, first, columns, words in (
            (mo.draft_path("L010"), own, ("Configurations", "Separate things to check"), ("free parameter",)),
            (mo.draft_path("L011"), own, (), ("free parameter",)),
            (mo.draft_path("L018"), "|  | At most 60 by List | At most 60 by Word by word | Which (List / Word by word) |",
             ("Which (List / Word by word)",), ()),
            (mo.draft_path("L019"), "| Theorem | Family, hub N: not in a minimal counterexample | Members among the 633 | Lemmas | Kind of proof |",
             ("Theorem", "Members among the 633"), ("in words", "table")),
            (mo.draft_path("L022"), mo.L022_HEAD, ("Theorem", "Members among the 633", "Lemmas"), ("in words", "table")),
            (mo.draft_path("L024"), mo.L022_HEAD, ("Theorem", "Members among the 633", "Lemmas"), ("in words", "table")),
            ("lemmas/README.md", "| Lemma | Status | Covers |", ("Covers",), ("checked", "formalized"))):
        lines = DISK(path).split("\n")
        need(first in lines, "test", path, "has no table", first)
        i, titles = lines.index(first) + 2, [x.strip() for x in first.strip("|").split("|")]
        third = 0
        while lines[i].startswith("|"):
            third += 1
            ln, cells = lines[i], lines[i].split("|")
            put = lambda new: "\n".join(lines[:i] + new + lines[i + 1:])
            covers = path != "lemmas/README.md" or cells[-2].startswith(" configuration")
            if covers and not (titles[0] == "" and third > 2):     # of the head of L018 two rows are read
                for c in columns:
                    j = titles.index(c) + 1
                    for at in re.finditer(r"\d+", cells[j] if titles[0] != "Lemma" else cells[j].split("(")[0]):
                        new = "|".join(cells[:j] + [bump(cells[j], at)] + cells[j + 1:])
                        noticed(path, put([new]), f"{path}: {ln} -> {new}", truth)
                for w in words:
                    if w in ln:
                        noticed(path, put([ln.replace(w, "other", 1)]), f"{path}: {ln} without {w}", truth)
                if titles[0] != "":
                    noticed(path, put([]), f"{path} without {ln}", truth)
            i += 1


def csv_has(line: str) -> bool:
    """A row of the table ONE of L018 whose configuration has the same two counts in results/case_steps_11.csv."""
    cells = [x.strip(" *") for x in line.strip("|").split("|")]
    return any((x["configuration"], x["list"], x["word_by_word"]) == (cells[0], *cells[-2:]) for x in table("results/case_steps_11.csv"))


def damage_csv(truth) -> None:
    """Of the csv files in results/: a row left out and a number changed, for every 25th row (every row at ring size 11)."""
    for file, column, step in (("merge_chains", "total_with_justification", 25), ("part_lemmas", "lines_with_justification", 25),
                               ("part_lemmas_shorter", "lines_with_justification", 25), ("case_steps_11", "list", 1)):
        path = f"results/{file}.csv"
        lines = DISK(path).split("\n")
        first = next(i for i, x in enumerate(lines) if not x.startswith("#"))
        at = next(csv.reader([lines[first]])).index(column)
        for i in range(first + 1, len(lines) - 1, step):
            cells = next(csv.reader([lines[i]]))
            if not cells[at]:
                continue
            cells[at] = str(int(cells[at]) - 1)
            out = io.StringIO()
            csv.writer(out, lineterminator="").writerow(cells)
            new = "\n".join(lines[:i] + [out.getvalue()] + lines[i + 1:])
            if file.startswith("part_lemmas") and not better(file, cells):
                SEEN["harmless: the other table has a shorter list"] += 1
                continue
            noticed(path, new, f"{file}: {lines[i]}", truth)
            if file in ("merge_chains", "case_steps_11"):
                noticed(path, "\n".join(lines[:i] + lines[i + 1:]), f"{file} without {lines[i]}", truth)


def better(file: str, cells) -> bool:
    """Is the changed row of one of the two tables of L008 now at least as short as what the other rows give?"""
    names = next(csv.reader(x for x in DISK(f"results/{file}.csv").split("\n") if not x.startswith("#")))
    row = dict(zip(names, cells))
    old = min(int(x["lines_with_justification"]) for f in ("part_lemmas", "part_lemmas_shorter") for x in table(f"results/{f}.csv")
              if x["index"] == row["index"])
    return int(row["lines_with_justification"]) < old


def damage_hand(truth) -> None:
    """The file made by hand: every item changed or added, every quotation changed; and the quoted passages in the drafts."""
    rows = list(csv.reader(io.StringIO(DISK(mo.HAND))))

    def put(i, j, new, what) -> None:
        out = io.StringIO()
        csv.writer(out, lineterminator="\n").writerows([[*r[:j], new, *r[j + 1:]] if k == i else r for k, r in enumerate(rows)])
        noticed(mo.HAND, out.getvalue(), what, truth)

    for i, row in enumerate(rows[1:], 1):
        kind, key, value, _, section, quotes = row
        items = value.split()
        for k in range(len(items)):
            wrong = {"members": "9", "rests": "L013", "read": "seven"}[kind]
            put(i, 2, " ".join(items[:k] + [wrong] + items[k + 1:]), f"{kind} {key}: {items[k]} -> {wrong}")
        put(i, 4, "## Nothing", f"{kind} {key}: another section")
        for q in quotes.split(" || "):
            put(i, 5, quotes.replace(q, q[:-1] + "#"), f"{kind} {key}: {q}")
            path = mo.draft_path(mo.draft_of(key))
            text = DISK(path)
            there = re.search(r"\s+".join(map(re.escape, q.split())), text)
            need(there, "test", "quotation not found", q)
            count = len(re.findall(r"\s+".join(map(re.escape, q.split())), mo.section(text, section)))
            if count == 1:
                part = mo.section(text, section)
                at = text.index(part) + re.search(r"\s+".join(map(re.escape, q.split())), part).start()
                noticed(path, text[:at] + "#" + text[at + 1:], f"{key}: the passage {q}", truth)
        noticed(mo.HAND, "\n".join(x for x in without(rows, i)), f"{kind} {key}: left out", truth)


def without(rows, i) -> list[str]:
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(r for k, r in enumerate(rows) if k != i)
    return out.getvalue().split("\n")


def damage_results(truth) -> None:
    """The check mode has to refuse the page and results/overview.csv after any change of a line."""
    real, mo.make = mo.make, lambda: truth
    try:
        mo.check()
        for path, text in truth.items():
            lines = text.split("\n")
            for i in range(len(lines)):
                for new in (lines[:i] + [lines[i] + " "] + lines[i + 1:], lines[:i] + lines[i + 1:]):
                    if new == lines:
                        continue
                    mo.read = lambda p, new=new: "\n".join(new) if p == path else DISK(p)
                    try:
                        mo.check()
                    except Rejected:
                        SEEN["result file: refused"] += 1
                    else:
                        need(False, "test", path, "line", i + 1, "is not noticed")
    finally:
        mo.make, mo.read = real, DISK


def main() -> int:
    try:
        mo.check()
        rows = collect(mo.by_hand())
        second_ways(rows)
        truth = mo.make()
        for damage in (damage_tables, damage_heads, damage_csv, damage_hand, damage_results):
            before = Counter(SEEN)
            damage(truth)
            print(f"{damage.__name__}: " + ", ".join(f"{k}: {n}" for k, n in sorted((SEEN - before).items())))
        need(not MISSED, len(MISSED), "changes are not noticed:\n" + "\n".join(MISSED))
    except Rejected as e:
        print("FAILED:", e)
        return 1
    print("test_overview: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
