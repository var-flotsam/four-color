"""One overview of what the drafts settle: results/overview.csv, a row for each of the 633 configurations, and the page
notes/overview-of-proofs.md.

Usage:
  python -m src.make_overview          write both files
  python -m src.make_overview check    exit code 1 if one of them is not what this program would write now

Every number is read from the tables of the drafts (mostly between marks BEGIN and END), from the csv files in results/ and from
data/rsst/unavoidable.conf. What stands in no such table (members of four theorems, what a draft rests on, who read it) is in
results/overview_by_hand.csv, typed by hand, with the place in the draft. A quotation there has to stand in the draft, in the
section named, and to contain what is said to come from it. The notes in that file are a paraphrase, compared by nobody but a reader.

This program collects. It checks no proof: that is done by the check programs of the drafts. It decides nothing about coverage.
Failures raise Rejected.
"""
from __future__ import annotations

import csv
import io
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
CSV, PAGE, HAND = "results/overview.csv", "notes/overview-of-proofs.md", "results/overview_by_hand.csv"
LIMIT, WIDTH = 60, 138
ADOPTED = ("L002", "L003", "L005", "L006")
BY = (", by L021", ", by L021b")                # end the rows of the drafts whose foundation can be L021, or L021 with its continuation
WORDS, SHORT, CASES = "words", "words and a list", "cases"
L022_HEAD = "| Theorem | End piece and hub N: not in a minimal counterexample | Members among the 633 | Lemmas | Kind of proof |"


class Rejected(Exception):
    pass


def need(ok, *what) -> None:
    if not ok:
        raise Rejected(" ".join(map(str, what)))


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


# --------------------------------------------------------------------------
# reading tables
# --------------------------------------------------------------------------

def draft_of(key: str) -> str:
    """'L021b' and 'L014, Theorem T, by L021' begin with the name of a draft."""
    found = re.match(r"L\d{3}b?(?!\w)", key)
    need(found, "no draft:", key)
    return found[0]


def draft_path(name: str) -> str:
    found = sorted((ROOT / "notes").glob(f"draft-{name}-*.md"))
    need(len(found) == 1, name, "is not one file")
    return "notes/" + found[0].name


def rows_of(lines, *columns) -> list[dict]:
    """A table of the drafts as dictionaries; the columns named have to be there."""
    cells = [[x.strip() for x in re.split(r"(?<!\\)\|", ln.strip()[1:-1])] for ln in lines if ln.startswith("|")]
    need(len(cells) > 2 and set("".join(cells[1])) <= set("-: "), "not a table:", lines[:1])
    need(all(c in cells[0] for c in columns), "columns", columns, "not in", cells[0])
    need(all(len(c) == len(cells[0]) for c in cells), "a row with another number of cells under", cells[0])
    return [dict(zip(cells[0], c)) for c in cells[2:]]


def marked(name: str, mark: str, *columns) -> list[dict]:
    text, begin, end = read(draft_path(name)), f"<!-- BEGIN {mark} -->", f"<!-- END {mark} -->"
    need(text.count(begin) == text.count(end) == 1, name, "marks", mark)
    return rows_of(text.split(begin)[1].split(end)[0].split("\n"), *columns)


def headed(name: str, first: str) -> list[dict]:
    """A table without marks, found by its first line."""
    lines = read(draft_path(name)).split("\n")
    need(lines.count(first) == 1, name, "no table", first)
    i = lines.index(first)
    j = next(k for k in range(i, len(lines) + 1) if k == len(lines) or not lines[k].startswith("|"))
    return rows_of(lines[i:j])


def number(text: str) -> int:
    found = re.fullmatch(r"\**(\d+)\**", text.strip())
    need(found, "not a number:", text)
    return int(found[1])


def index_of(cell: str) -> int:
    """'26 (candidate)', '11 *' and '8' begin with the number of a configuration."""
    found = re.match(r"(\d+)(?= |$)", cell)
    need(found, "no configuration:", cell)
    return int(found[1])


def numbers(text: str) -> list[int]:
    return [int(x) for x in re.findall(r"\d+", text)]


def table(path: str) -> list[dict]:
    return list(csv.DictReader(x for x in read(path).splitlines() if not x.startswith("#")))


# --------------------------------------------------------------------------
# the file made by hand
# --------------------------------------------------------------------------

def flat(text: str) -> str:
    return " ".join(text.split())


def section(text: str, name: str) -> str:
    """The part under a heading, 'head' for what stands before the first '## '."""
    if name == "head":
        return re.split(r"^## ", text, maxsplit=1, flags=re.M)[0]
    lines = text.split("\n")
    need(lines.count(name) == 1, "no heading", name)
    i, depth = lines.index(name), len(name) - len(name.lstrip("#"))
    j = i + 1
    while j < len(lines) and not re.match(r"#{1,%d} " % depth, lines[j]):
        j += 1
    return "\n".join(lines[i:j])


def by_hand() -> dict[str, dict[str, dict]]:
    out: dict[str, dict] = {"members": {}, "rests": {}, "read": {}}
    for row in table(HAND):
        name = draft_of(row["key"])
        there = flat(section(read(draft_path(name)), row["section"]))
        quotes = row["quotes"].split(" || ")
        for q in quotes:
            need(q and q in there, f"{HAND}: {row['kind']} {row['key']}: not in {row['section']!r}:", q)
        said = " ".join(quotes)
        for item in row["value"].split():
            need(re.search(r"(?<!\w)" + re.escape(item) + r"(?!\w)", said), f"{HAND}: {row['key']}: {item} is not in the quotation")
        need(row["kind"] in out and row["key"] not in out[row["kind"]], HAND, "row", row["key"])
        out[row["kind"]][row["key"]] = row
    return out


# --------------------------------------------------------------------------
# the evidence
# --------------------------------------------------------------------------

@dataclass
class Proof:                                    # a proof that is not a list counted by the two columns
    draft: str
    name: str
    form: str                                   # WORDS, SHORT or CASES
    family: bool                                # one proof for infinitely many configurations
    own: int | None = None                      # the count of the draft itself, by its own rule

    def __str__(self) -> str:
        return f"{self.draft} {self.name}".strip() + (f" [{self.own}]" if self.own is not None else "")


@dataclass
class Row:
    index: int
    ring: int
    adopted: str = ""
    proofs: list = field(default_factory=list)
    lists: list = field(default_factory=list)   # (List, Word by word, draft)
    copied: bool = False                        # the only list has copied counts and no file here
    other: list = field(default_factory=list)   # lists that have only a count of their own
    long7: tuple | None = None                  # lines, stored here
    long8: tuple | None = None

    def forms(self, *forms) -> list[Proof]:
        return [p for p in self.proofs if p.form in forms]

    @property
    def best(self) -> tuple | None:
        return min(self.lists, default=None)

    @property
    def best_word(self) -> tuple | None:
        return min(self.lists, key=lambda x: (x[1], x[0], x[2]), default=None)

    @property
    def short(self) -> bool:
        return bool(self.lists) and self.best[0] <= LIMIT

    @property
    def words_or_family(self) -> bool:
        return any(p.form == WORDS or p.family for p in self.proofs)

    @property
    def only_candidate(self) -> bool:
        return bool(self.lists) and not (self.adopted or self.proofs or self.short)

    @property
    def only_long(self) -> bool:
        return not (self.adopted or self.proofs or self.lists)

    @property
    def drafts(self) -> list[str]:
        return sorted({p.draft for p in self.proofs} | {x[2] for x in self.lists} | {x.split()[0] for x in self.other})


def collect(hand) -> dict[int, Row]:
    rows = {i: Row(i, c.r) for i, c in enumerate(parse(), 1)}
    need(len(rows) == 633, "633 configurations")

    def proof(i, *what, ring=None) -> None:
        need(ring is None or rows[i].ring == int(ring), i, "ring size")
        rows[i].proofs.append(Proof(*what))

    def listed(i, a, b, draft) -> None:
        need(a <= b, i, draft, "List above Word by word")
        if (a, b, draft) not in rows[i].lists:
            rows[i].lists.append((a, b, draft))

    # adopted lemmas, from the index of lemmas/; and long lists (L007, L008)
    for x in headed_index():
        for i in x[1]:
            need(not rows[i].adopted, i, "adopted twice")
            rows[i].adopted = x[0]
    for x in table("results/merge_chains.csv"):
        r = rows[int(x["index"])]
        need(int(x["ring"]) == r.ring, r.index, "ring size")
        if x["proof"] == "merge-chains":
            need(r.long7 is None and x["checker"] == "accepted" and x["stored"] in ("repository", "separate file"), r.index, "long list")
            r.long7 = int(x["total_with_justification"]), x["stored"] == "repository"
        else:
            need(x["proof"] == r.adopted, r.index, "adopted lemma")
    need(all(r.long7 for r in rows.values()), "a configuration without a long list")
    some: dict[int, list] = {}
    for file, stored in (("part_lemmas", None), ("part_lemmas_shorter", True)):
        for x in table(f"results/{file}.csv"):
            some.setdefault(int(x["index"]), []).append(
                (int(x["lines_with_justification"]), x["stored"] == "repository" if stored is None else stored))
    for i, x in some.items():
        rows[i].long8 = min(x, key=lambda y: (y[0], not y[1]))

    # L009, L016, L017 and L020: members typed by hand
    for name, title, form in (("L009", "", WORDS), ("L016", "Theorem O", WORDS), ("L017", "Theorem V", CASES),
                              ("L020", "Theorem V", CASES)):
        for i in numbers(hand["members"][name]["value"]):
            proof(i, name, title, form, True)

    # L010: the table at the head has the theorems and the counts, the table between the marks says whether there is a list
    lines = {}
    for x in marked("L010", "TABLE", "Configuration", "Ring", "Lines"):
        i, rest = index_of(x["Configuration"]), x["Configuration"].partition(" ")[2]
        need(int(x["Ring"]) == rows[i].ring, i, "ring size")
        if rest:
            need(rest in ("(candidate)", "(earlier list)"), "L010:", rest)
            rows[i].other.append(f"L010 {rest}")
        else:
            lines[i] = number(x["Lines"])
    for x in headed("L010", "| Section | Configurations | Form of the proof | Separate things to check |"):
        who, own = numbers(x["Configurations"]), numbers(x["Separate things to check"])
        need(len(who) == len(own), "L010: counts in", x["Section"])
        title = re.search(r"Theorem \w", x["Section"])
        for i, n in zip(who, own):
            need(i in lines, "L010:", i, "is not in the table between the marks")
            has_list = lines.pop(i) > 0
            # Theorems A and B have a free parameter, the hub degree d, but only for even d. 12 and 38 have d = 5: they are no members, their
            # proof is the argument of the theorem and a list for what it leaves over. So they are not named as if the theorem had them.
            free = "free parameter" in x["Section"]
            name = "section " + x["Section"] if not title else "section " + x["Section"].split(",")[0] if free and has_list else title[0]
            proof(i, "L010", name, SHORT if has_list else WORDS, free and not has_list, n)
    need(not lines, "L010: not in the table at the head:", lines)

    # L011
    free = {re.search(r"Theorem (\w)", x["Section"])[1]: "free parameter" in x["Section"]
            for x in headed("L011", "| Section | Configurations | Form of the proof | Separate things to check |")}
    for x in marked("L011", "TABLE", "Configuration", "Theorem", "Ring", "Separate things to check"):
        proof(index_of(x["Configuration"]), "L011", "Theorem " + x["Theorem"], WORDS, free[x["Theorem"]],
              number(x["Separate things to check"]), ring=x["Ring"])

    # L012 and L013
    for x in marked("L012", "TABLE", "Configuration", "Ring", "In words", "List", "Word by word"):
        i = index_of(x["Configuration"])
        need(int(x["Ring"]) == rows[i].ring, i, "ring size")
        listed(i, number(x["List"]), number(x["Word by word"]), "L012")
        need(("(candidate)" in x["Configuration"]) == (number(x["List"]) > LIMIT), "L012: candidate", i)
        if x["In words"]:
            proof(i, "L012", "section 4", WORDS, False, number(x["In words"]))
    for x in marked("L013", "LISTS", "Configuration", "List", "Word by word"):
        listed(index_of(x["Configuration"]), number(x["List"]), number(x["Word by word"]), "L013")

    # L014: Theorem T and the case tables
    # (of its two counts the one that it says is to be compared with L010 and L011)
    for x in marked("L014", "MEMBERS", "Configuration", "By the rule of L011"):
        proof(index_of(x["Configuration"]), "L014", "Theorem T", WORDS, True, number(x["By the rule of L011"]))
    for x in marked("L014", "COUNTS", "Configuration", "Things to check", "List (L012)", "Word by word (L012)"):
        i = index_of(x["Configuration"])
        listed(i, number(x["List (L012)"]), number(x["Word by word (L012)"]), "L014")
        rows[i].other.append(f"L014 table [{number(x['Things to check'])}]")

    # L015, with the second proofs by two sides
    part = marked("L015", "TABLE", "Configuration", "List", "Word by word", "By two sides: List / Word by word (kinder)")
    need(sorted(index_of(x["Configuration"]) for x in part) == [i for i in rows if rows[i].ring == 10], "L015: not all of ring size 10")
    for x in part:
        i = index_of(x["Configuration"])
        need(rows[i].ring == 10, i, "ring size")
        if x["List"]:
            listed(i, number(x["List"]), number(x["Word by word"]), "L015")
        else:
            need(x["Merge; added edges"].startswith("no proof"), "L015: no list for", i)
        two = re.fullmatch(r"\**(\d+)\** / \**(\d+)\** \(\d+\)", x["By two sides: List / Word by word (kinder)"])
        need(two or not x["By two sides: List / Word by word (kinder)"], "L015: two sides of", i)
        if two:
            listed(i, int(two[1]), int(two[2]), "L015")

    # L018: ring size 11 from the csv, the rest from the draft; "Which" has a second derivation for 72
    part = table("results/case_steps_11.csv")
    need(sorted(int(x["configuration"]) for x in part) == [i for i in rows if rows[i].ring == 11], "L018: not all of ring size 11")
    for x in part:
        i = int(x["configuration"])
        need(rows[i].ring == 11, i, "ring size")
        if x["list"]:
            listed(i, int(x["list"]), int(x["word_by_word"]), "L018")
            rows[i].copied = not x["file"] and len(rows[i].lists) == 1
        else:
            need(not x["merge"] and not x["word_by_word"], "L018:", i)
    for x in marked("L018", "SHORTER", "Configuration", "Ring", "List", "Word by word") + \
            marked("L018", "ONE", "Configuration", "Ring", "List", "Word by word"):
        need(int(x["Ring"]) == rows[index_of(x["Configuration"])].ring, x["Configuration"], "ring size")
        listed(index_of(x["Configuration"]), number(x["List"]), number(x["Word by word"]), "L018")
    second = []
    for x in marked("L018", "HEAD", "Which (List / Word by word)")[:2]:
        found = re.findall(r"(\d+) \((\d+) / (\d+)\)", x["Which (List / Word by word)"])
        need(len(set(found)) == len(found), "L018: the same twice at its head")
        for i, a, b in found:
            known = (int(a), int(b), "L018") in rows[int(i)].lists
            need(known or any(x[2] == "L018" for x in rows[int(i)].lists), "L018: at its head, but in no table:", i)
            if not known:
                second.append(int(i))
                listed(int(i), int(a), int(b), "L018")
    need(second == [72], "L018: at its head, but in no table:", second)

    # L023: ring size 12; the table at its head and that of its candidates
    ring12 = marked("L023", "HEAD", "Configuration", "List", "Word by word"), marked("L023", "NEAR", "Configuration", "List", "Word by word")
    for part, few in zip(ring12, (True, False)):
        for x in part:
            i = index_of(x["Configuration"])
            need(rows[i].ring == 12 and not any(y[2] == "L023" for y in rows[i].lists), "L023:", i)
            need((number(x["List"]) <= LIMIT) == few, "L023: in the wrong table:", i)
            listed(i, number(x["List"]), number(x["Word by word"]), "L023")
    # and its section 11: shorter lists of a second search, for three ring sizes
    for x in marked("L023", "SECOND", "Configuration", "Ring", "List", "Word by word", "Before"):
        i, before = index_of(x["Configuration"]), tuple(int(y) for y in x["Before"].split(" / "))
        need(int(x["Ring"]) == rows[i].ring and any(y[:2] == before for y in rows[i].lists), "L023, section 11: ring size or counts before of", i)
        need(number(x["List"]) < min(y[0] for y in rows[i].lists), "L023, section 11: not shorter:", i)
        listed(i, number(x["List"]), number(x["Word by word"]), "L023")

    # L019
    where = {}
    for x in marked("L019", "MEMBERS", "Configuration", "Here"):
        where.setdefault(x["Here"], []).append(index_of(x["Configuration"]))
    for x in headed("L019", "| Theorem | Family, hub N: not in a minimal counterexample | Members among the 633 | Lemmas | Kind of proof |"):
        title, who, kind = "Theorem " + x["Theorem"].strip("*"), numbers(x["Members among the 633"]), x["Kind of proof"].strip("*")
        need(sorted(where.pop(title, [])) == sorted(who), "L019: members of", title)
        need(kind.startswith(("in words", "table")), "L019: kind of proof of", title)
        for i in who:
            proof(i, "L019", title, WORDS if kind.startswith("in words") else CASES, True)
    need(not where, "L019: members without a theorem", where)

    # L024 and L022: the members at the head against those that the checkers write into the two tables between marks. Of L022 six tables have been
    # replaced by shorter ones of L024; the rows at its head say by which, and a smaller size that is missing there has the proof they name
    there24: dict = {}
    for name in ("L024", "L022"):
        where, numbered = {}, []
        for mark in ("COUNTS WORDS", "COUNTS LONG"):
            lines, seen, total = marked(name, mark, "Theorem", "s", "Members among the 633", "Lemmas", "Lines"), set(), Counter()
            for x in lines[:-1] if mark == "COUNTS LONG" else lines:
                said = re.fullmatch(r"(\d+)(?: \([a-d]\))?", x["Theorem"])
                need(said, name, "a row with Theorem", x["Theorem"])
                who = [(int(i), int(m)) for i, m in re.findall(r"(\d+) \(m = (\d+)\)", x["Members among the 633"])]
                for i, m in who:
                    need(rows[i].ring == int(x["s"]) + 2 * m, name, "ring size of", i, "in Theorem", x["Theorem"])
                where.setdefault(said[1], []).append((mark, [i for i, _ in who], int(x["Lemmas"])))
                seen |= {i for i, _ in who}
                total.update({c: int(x[c]) for c in ("Lemmas", "Lines")})
        x = lines[-1]
        need((x["Members among the 633"], int(x["Lemmas"]), int(x["Lines"])) == (f"{len(seen)} configurations", total["Lemmas"], total["Lines"]), name, "the sums")
        for x in headed(name, L022_HEAD):
            n, kind = x["Theorem"].strip("*"), x["Kind of proof"].strip("*")
            there, who = where.pop(n, []), numbers(x["Members among the 633"])
            numbered.append(int(n))
            if name == "L022" and kind.startswith("replaced"):
                said = re.match(r"replaced\*\* by Theorem (\d+) of \[L024\]\(\S+\), (\d+) lemmas(?:, for m ≥ 1; m = 0 is configuration (\d+), Theorem \d+)?", kind)
                need(said and not there and x["Lemmas"] == "–" and said[1] in there24, "L022: Theorem", n)
                need((sorted([*there24[said[1]][0], *([int(said[3])] if said[3] else [])]), int(said[2])) == (who, there24[said[1]][1]), "L022: Theorem", n)
                continue
            need(sorted({i for _, y, _ in there for i in y}) == who and kind.startswith(("in words", "table")), name, "members of Theorem", n)
            need(sorted(numbers(x["Lemmas"])) == sorted(y for *_, y in there), name, "lemmas of Theorem", n)
            need({y for y, *_ in there} == {"COUNTS WORDS" if kind.startswith("in words") else "COUNTS LONG"}, name, "kind of proof of Theorem", n)
            if name == "L024":
                there24[n] = who, int(x["Lemmas"])
            for i in who:
                proof(i, name, "Theorem " + n, WORDS if kind.startswith("in words") else CASES, True)
        need(not where, name, "not at its head:", where)
        need(numbered == list(range(1, {"L022": 20, "L024": 19}[name] + 1)), name, "the numbers of the theorems at its head")
    for r in rows.values():
        r.proofs.sort(key=lambda p: p.draft == "L024")
    return rows


def headed_index() -> list[tuple[str, list[int]]]:
    """The index of lemmas/README.md: lemma, configurations covered."""
    lines = read("lemmas/README.md").split("\n")
    out = []
    for x in rows_of(lines[lines.index("| Lemma | Status | Covers |"):]):
        found = re.match(r"\[(L\d{3})\]", x["Lemma"])
        need(found, "lemmas/README.md:", x["Lemma"])
        said = re.match(r"configurations? ([\d, and]+)", x["Covers"])
        need(bool(said) == (found[1] in ADOPTED) and (said or x["Covers"].startswith("none")), "lemmas/README.md:", x["Covers"])
        if said:
            need(x["Status"] in ("checked", "formalized"), found[1], "is not adopted")
            out.append((found[1], numbers(said[1])))
    return out


# --------------------------------------------------------------------------
# results/overview.csv
# --------------------------------------------------------------------------

COLUMNS = ("configuration", "ring", "adopted_lemma", "drafts", "proofs_in_words", "proofs_in_words_and_a_list", "proofs_by_cases_or_tables",
           "family_theorem", "lists", "smallest_list", "smallest_list_source", "smallest_word_by_word", "smallest_word_by_word_source",
           "list_in_repository", "lists_with_other_counts", "words_or_family", "only_candidate", "only_program_certificate", "long_list_L007",
           "long_list_L007_stored", "long_list_L008", "long_list_L008_stored")


def yes(x) -> str:
    return "yes" if x else "no"


def csv_text(rows) -> str:
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(COLUMNS)
    join = lambda xs: "; ".join(map(str, xs))
    for r in rows.values():
        a, b = r.best, r.best_word
        w.writerow([r.index, r.ring, r.adopted, " ".join(r.drafts), join(r.forms(WORDS)), join(r.forms(SHORT)), join(r.forms(CASES)),
                    yes(any(p.family for p in r.proofs)), join(f"{x[2]} {x[0]} / {x[1]}" for x in sorted(r.lists)),
                    a[0] if a else "", a[2] if a else "", b[1] if b else "", b[2] if b else "",
                    ("no, counts copied" if r.copied else "yes") if a else "", join(r.other), yes(r.words_or_family), yes(r.only_candidate),
                    yes(r.only_long), r.long7[0], yes(r.long7[1]), r.long8[0] if r.long8 else "", yes(r.long8[1]) if r.long8 else ""])
    return out.getvalue()


# --------------------------------------------------------------------------
# what rests on what, and the length of a text
# --------------------------------------------------------------------------

def rests_on(hand) -> dict[str, dict]:
    """For every row 'rests': what it names, all drafts behind it, and the statements of RSST behind it. A row "..., by L021" or "..., by
    L021b" takes the drafts that it names by their own rows of this kind, if there is one."""
    direct = {k: x["value"].split() for k, x in hand["rests"].items()}
    out = {}
    for k in direct:
        behind, todo, outside = set(), [k], set()
        while todo:                                              # a draft without a row of its own name stands for all its rows
            for x in direct[todo.pop()]:
                own = next((x + by for by in BY if k.endswith(BY) and x + by in direct), x)
                if x.startswith("("):
                    outside.add(x)
                elif x not in behind:
                    behind.add(x)
                    todo += [own] if x in direct else [y for y in direct if draft_of(y) == x]
        need(draft_of(k) not in behind, k, "rests on itself")
        named = {draft_of(y) for y in direct}
        need(all(x in named or x == "L004" for x in behind), k, "rests on something without a row")
        out[k] = dict(adopted=[x for x in direct[k] if x == "L004"], drafts=[x for x in direct[k] if x in named],
                      behind=sorted(x for x in behind if x in named), outside=sorted(outside), note=hand["rests"][k]["note"])
    return out


def length(name: str, *parts) -> int:
    """Thousands of characters from one heading up to another, for each pair of headings."""
    text = "\n" + read(draft_path(name))
    total = 0
    for a, b in parts:
        i = text.find("\n" + a)
        j = text.find("\n" + b, i + 1)
        need(0 <= i < j, name, "no headings", a, b)
        total += len(text[i:j])
    return round(total / 1000)


# --------------------------------------------------------------------------
# the page
# --------------------------------------------------------------------------

KINDS = {"A": lambda r: bool(r.adopted), "B": lambda r: bool(r.forms(WORDS)), "C": lambda r: bool(r.forms(SHORT)),
         "D": lambda r: r.short, "E": lambda r: bool(r.forms(CASES)), "F": lambda r: r.only_candidate, "G": lambda r: r.only_long}


def wrap(text: str, first: str = "", rest: str = "") -> list[str]:
    out, line = [], first
    for word in text.split():
        if len(line) + len(word) + 1 > WIDTH and line.strip():
            out.append(line.rstrip())
            line = rest
        line += ("" if line in (first, rest) else " ") + word
    return out + [line.rstrip()]


def item(text: str) -> list[str]:
    return wrap(text, "- ", "  ")


def markdown(head, rows) -> list[str]:
    need(all(len(r) == len(head) for r in rows), "a row of the page with another number of cells")
    line = lambda xs: "| " + " | ".join(map(str, xs)) + " |"
    return [line(head), "|" + "---|" * len(head), *map(line, rows)]


def names(xs) -> str:
    return ", ".join(map(str, xs)) or "none"


def bold(n: int) -> str:
    return f"**{n}**" if n <= LIMIT else str(n)


def candidates(rows) -> str:
    return ", ".join(f"{r.index} ({r.best[0]} / {r.best_word[1]})" for r in rows)


def steps(rows, rest) -> list[list[str]]:
    """The proposal of an order. What is new in a step, and which drafts it needs that no step before has, is computed."""
    of = lambda draft, *forms: lambda r: any(p.draft == draft and p.form in forms for p in r.proofs)
    title = lambda draft, *ts: lambda r: any(p.draft == draft and p.name in ts for p in r.proofs)
    word = lambda r: bool(r.lists) and r.best_word[1] <= LIMIT
    chars = lambda n: f"{n} thousand characters"
    lemmas = len(marked("L016", "FAMILIES", "Family", "Lemma"))
    counts = {x["Theorem"]: x for x in marked("L019", "COUNTS", "Theorem", "Lemmas", "Lines")}
    tables = lambda *ts: f"{sum(int(counts[t]['Lemmas']) for t in ts)} lemmas with {sum(int(counts[t]['Lines']) for t in ts)} lines"

    sums = [marked(name, "COUNTS LONG", "Theorem", "Lemmas", "Lines")[-1] for name in ("L022", "L024")]
    need([x["Theorem"] for x in sums] == ["12 to 19", "6 to 19"], "L022, L024: no row with the sums")
    cases = len(re.findall(r"^ROW \d+ ", read(draft_path("L020")), re.M)), read("results/even_fans/second-proof-cases.txt").count(" -> ")

    def own(draft, form, rule="its own count") -> str:
        found = [p.own for r in rows.values() for p in r.proofs if (p.draft, p.form) == (draft, form)]
        return f"{min(found)} to {max(found)} things to check, by {rule}"

    # Theorem T against the proofs of the same configurations in L010 and L011
    count = lambda i, *drafts: next((p.own for p in rows[i].proofs if p.draft in drafts), None)
    nine = {i: (count(i, "L014"), count(i, "L010", "L011")) for i, r in rows.items() if count(i, "L014")}
    fewer, more = ([i for i, (a, b) in nine.items() if b and (a < b) == x] for x in (True, False))
    need((fewer, more, len(nine)) == ([45, 46], [92, 93, 107, 108], 9), "the sentence on Theorem T is out of date", nine)

    plan = [
        ("**L016, Theorem O**: all odd fans", ["L016"], of("L016", WORDS),
         f"{lemmas} lemmas; {chars(length('L016', ('## 1.', '## 7.')))}",
         "rests on least: one statement of RSST and no other text; two readers for its source, a third for all"),
        ("**L009**: wheels of sixes and pairs of fives", ["L009"], of("L009", WORDS),
         f"one Kempe step; {chars(length('L009', ('## Statement', '## What is used, exactly')))}",
         "no draft behind it, and a short text; one reader"),
        ("**L019, Theorem 1**: HexTail, even hub", ["L019"], title("L019", "Theorem 1"),
         f"{tables('1')}; {chars(length('L019', ('## 1.', '## 7.')))}",
         f"{length('L019', ('## 6.', '## 7.'))} of these thousand are the theorem itself, the rest are general sections that step 10 needs too; the second "
         "reader of L019 did all of it by hand"),
        ("**L010 in words**: Theorems A, B, C without lists", ["L010, by L021"], of("L010", WORDS),
         f"{own('L010', WORDS)}; L021: 6 lemmas, {chars(length('L021', ('## 1.', '## 5.')))}",
         "with L021 in place of L004, L007 and (3.3). **L021 is the foundation of steps 4 to 9,** so it has to be read first; two readers, the second for the present wording"),
        ("**L010 with short lists**", ["L010, by L021"], of("L010", SHORT), own("L010", SHORT),
         "the same foundation; the lists are tables"),
        ("**L014, Theorem T**: a seven with a triangle behind it", ["L014, Theorem T, by L021"], of("L014", WORDS), own("L014", WORDS, "the rule of L011"),
         f"one argument for {len(nine)} configurations. By this count it is shorter than L010 for {names(fewer)}, and *not* shorter than L010 and L011 for {names(more)}"),
        ("**L011, Theorems E, F, G**", ["L011, by L021"], of("L011", WORDS), own("L011", WORDS), "F is needed only if Theorem T is not taken"),
        ("**L012**: section 4 in words, and lists within 60 word by word", ["L012, by L021b"],
         lambda r: of("L012", WORDS)(r) or word(r), f"{own('L012', WORDS)}; L021b: 6 lemmas, {chars(length('L021b', ('## 1.', '## 5.')))}",
         "the first step with added edges and parts. L021b, the continuation of L021, stands in place of L004, L007, L008 and (3.3); two readers. Neither proved the arguments in words of L012 again"),
        ("**Lists within 60 by List only**: L012, L015, L018, L023", ["L012, by L021b", "L015, by L021b", "L018, by L021b", "L023, by L021b"], lambda r: r.short,
         "up to 60 by List, more word by word",
         f"the same foundation; whether List is enough has to be decided first. {names(i for i, r in rows.items() if r.short and r.best[2] == 'L023' and not r.adopted and all(p.draft == 'L024' for p in r.proofs))} "
         "come from L023 (368 and 567 from its section 11, which also has shorter lists for 236 and 326); of the lists of L023 readers followed 109, 567 and the older one of 236 by pencil, and 368 but for 12 of its 14 paths and the 97 words that extend, nobody the others; they can stand apart"),
        ("**L020**, and **L019, Theorems 2 to 5**", ["L020", "L019"],
         lambda r: of("L020", CASES)(r) or title("L019", *(f"Theorem {n}" for n in range(2, 6)))(r),
         f"L020: {cases[0]} rows, {cases[1]} lines; L019: {tables('2', '3', '4', '5')}",
         "they rest on little (L016, L004), but no person has gone through all the cases; L020 rather than L017, because it has fewer cases (476 lines there)"),
        ("**L019, Theorem 6**", ["L019"], title("L019", "Theorem 6"), tables("6"), "very long for one configuration"),
        ("**L022, Theorems 12 to 19**, and **L024, Theorems 6 to 19**", ["L022, Theorems 2, 3 and 12 to 19", "L024"], lambda r: of("L022", CASES)(r) or of("L024", CASES)(r),
         "; ".join(f"{name}: {x['Lemmas']} lemmas with {x['Lines']} lines" for name, x in zip(("L022", "L024"), sums)),
         "the only tables for these; nobody has followed one, not even the writer. They can be left aside until somebody finds shorter ones"),
    ]
    need(not any(word(r) for r in rows.values() if r.short and not (r.adopted or r.proofs or r.best_word[2] == "L012")), "steps 8 and 9")
    done, settled, out = set(), {i for i, r in rows.items() if r.adopted}, []
    for n, (what, units, chosen, size, why) in enumerate(plan, 1):
        needs = sorted({x for u in units for x in rest[u]["behind"]} - done - {draft_of(u) for u in units})
        new = [i for i, r in rows.items() if chosen(r) and i not in settled]
        need(new, "step", n, "brings nothing")
        need(n not in range(4, 10) or needs == {4: ["L021"], 8: ["L021b"]}.get(n, []) and all(rest[u]["outside"] == ["(2.1)"] for u in units),
             "the sentences on L021 and L021b", n, needs)
        need(("(3.3)" in {x for u in units for x in rest[u]["outside"]}) == (n in (2, 3, 10, 11)), "the sentence on (3.3)", n)
        settled |= set(new)
        done |= {draft_of(u) for u in units} | set(needs)
        out.append([n, what, names(new), names(needs), size, why])
    need(not {"L007", "L008"} & done, "the sentence that no step needs L007 or L008", done)
    return out


def page_text(rows, hand) -> str:
    rest = rests_on(hand)
    every = list(rows.values())
    rings = sorted({r.ring for r in every})
    has = {k: [r for r in every if f(r)] for k, f in KINDS.items()}
    adopted = [r.index for r in has["A"]]
    none_small = [r for r in has["G"] if r.ring <= 11]
    outside = [r for r in has["G"] if not (r.long7[1] or r.long8 and r.long8[1])]
    copied = [r for r in every if r.copied]
    lines = min(x[0] for r in has["G"] for x in (r.long7, r.long8) if x)
    listed = [number(x["Lines"]) for x in marked("L010", "TABLE", "Lines") if "(" not in x["Configuration"] and x["Lines"] != "0"]
    both = [r for r in every if r.lists and r.best_word[1] <= LIMIT]
    small = [r for r in every if r.ring <= 9]
    kinder = [r.index for r in has["F"] if any(int(n) <= LIMIT for x in r.other for n in re.findall(r"\[(\d+)\]", x))]
    only_b = [r.index for r in has["B"] if not (r.adopted or r.short or r.forms(SHORT))]
    only_e = [r.index for r in has["E"] if not (r.adopted or r.short or r.forms(WORDS, SHORT))]
    tables14 = [r.index for r in every if any(x.startswith("L014 table") and int(re.search(r"\[(\d+)\]", x)[1]) <= LIMIT for x in r.other)]
    by_list = [x[0] for i in tables14 for x in rows[i].lists if x[2] == "L014"]
    stage1 = table("results/stage1.csv")
    need(len(stage1) == len(rows) and all(x["verdict"] in ("C-reducible", "D-reducible") for x in stage1), "results/stage1.csv")
    need([r.index for r in small if r.only_candidate or r.only_long] == [26] and kinder == [26], "the sentences on 26 are out of date")
    need(tables14 == [14, 26, 30, 31, 113, 325, 326] and [i for i in tables14 if not rows[i].short] == [26], "the sentences on the tables of L014 are out of date")
    need([r.index for r in none_small] == [36, 116, 334], "the sentences on 36, 116 and 334 are out of date")

    out = ["# Overview: what the drafts settle, and what could be adopted", ""]
    out += wrap(f"""**Status:** a collection, not a proof. It is made by `python -m src.make_overview` from the tables of the drafts L007 to L024 with L021b,
        and nothing here has been proved or checked again. **Nothing here is counted as coverage.** Coverage is decided in `lemmas/` and is now
        {len(adopted)} of {len(rows)}: configurations {names(adopted)}. **Whether anything is adopted, and in which order, is the
        collaborator's decision.** Section 6 is a proposal and nothing more.""")
    out += ["", *wrap("""A row for each of the 633, with every draft, count and source, is in `results/overview.csv`. Section 7 says how the page is made."""), ""]
    out += wrap("""**Credit.** That all 633 are reducible is known (Robertson, Sanders, Seymour and Thomas, RSST, 1997). Fan families were reported
        earlier, for every size and as checked by the Lean kernel, by the public repository `github.com/jepatti/four-color` (commit c7883e4 of
        2026-12-24, MIT licence); its page names Jeff Patti, with an AI assistant, as authors. The statements of L016, L017, L019 and L020 are there,
        and the reducers of L016 and L017 and of Theorems 0 to 3 of L019 as well; of L022 those on 12 and 363 (Theorem 7) and 326 and 409 (Theorem 12), of L024 those on 363 and 572 (Theorems 8 and 9), and it names the other members that are there. **The same repository has the wheels of sixes and fives for every size:** the statements of
        L009, of Theorem A of L010 and of Theorems 1 and 6 of L022 and of Theorem 1 of L024 are contained in its theorems `Wheels.reducible_pair`, `reducible_one` and `reducible_six`, which it credits to Franklin (1922), Winn (1938) and Birkhoff (1913), but for
        odd hubs, where it knows of no earlier proof of the general statement; the idea of the proofs of L009 and of Theorem 1 of L022 is there too. For fans of single sizes the repository names earlier
        hand proofs by Franklin, Winn and Chojnacki, and for Fan2 with an even hub, which is not a theorem of L019, one by Franklin (see L016 and L019; the papers were not opened). Its proofs were not built or judged here.

        The note `notes/outside-families.md` has 17 families there, each reported from a stated size on, with 49 members among the 633; these are treated here in other drafts too (L010 nine, L011 one). Its section 5 has the wheels.""")

    out += ["", "## 1. The kinds of evidence", ""]
    for x in (
            "**A, adopted.** A lemma in `lemmas/`. Only this is coverage.",
            """**B, a proof in words** in a draft: an argument that a person can follow without a long list (some use a few lines of lemmas on
            parts, or one window of swaps). Often it is one theorem for a whole family of any size.""",
            f"**C, words and a short list** (L010): a rule in words settles most colourings, a list of {min(listed)} to {max(listed)} lines the rest. "
            "Theorems A and B of L010 are families, but only for a hub of even degree. 12 and 38 have a hub of degree 5: they are no members and need their lists.",
            f"""**D, a short list:** at most {LIMIT} things to check by the column "List" of L012. The stricter column "Word by word" counts every ring
            colouring that a line settles. Two numbers a / b are always List / Word by word, the smallest known of each; they can
            belong to different lists.""",
            """**E, a family by cases:** one theorem for every size, whose cases or tables were found by a program and are checked by programs
            (L017, L020, L019 but for Theorem 1, L022 but for Theorems 1 to 6, L024 but for Theorems 1 to 5; Theorem 0 of L019 is a small exercise). Apart from Theorem 0, no person has followed all of one.""",
            f"""**F, only a candidate:** a complete list in the form of L012, but more than {LIMIT} by List, and nothing of the kinds A to E.""",
            """**G, only a certificate for a program:** nothing but the long list of Kempe steps of L007 (`results/merge_chains.csv`, all 633) or
            L008 (`results/part_lemmas.csv`, `results/part_lemmas_shorter.csv`). Its lines are counted by other rules."""):
        out += item(x)
    out += ["", *wrap(f"""*In none of these kinds* are the case tables of L014 for {names(tables14)}. They are tables without an argument in words. L014 has them within {LIMIT} by its own, kinder
        count; by List they have {min(by_list)} to {max(by_list)}. All but 26 have a list within {LIMIT} by List elsewhere, so no count here changes. (In `results/overview.csv` they are in
        the column of lists with other counts.)""")]
    out += ["", *wrap("""A family proof has no list, so it has no value in either column. A number in [ ] is a draft's own count of things to check, by its
        own rule; these must not be compared with List or Word by word. Those of L010, L011 and Theorem T of L014 can be compared with each other: L014 has two counts for Theorem T, and
        shown is the one "By the rule of L011", which it names for this purpose; its main count is lower. **The kinds overlap and are of different
        worth. They must not be added up, and no sum of them is coverage.**""")]

    out += ["", "## 2. Counts by ring size", "", *wrap("""Each column is counted for itself: a configuration with a proof in words and a short list is in B and in D. F and G are
        what is left. "D, word by word" is the part of D that is within the limit by the stricter column too."""), ""]
    count = lambda some, q: str(sum(q in (None, r.ring) for r in some) or "–")
    head = ["Ring size", "Configurations", "A adopted", "B words", "C words, short list", "D List", "D, word by word", "E family by cases",
            "F only a candidate", "G only for a program"]
    cols = [every, has["A"], has["B"], has["C"], has["D"], both, has["E"], has["F"], has["G"]]
    out += markdown(head, [[q or "all", *(count(x, q) for x in cols)] for q in (*rings, None)])

    out += ["", "## 3. Every configuration with more than a candidate", "", *wrap("""All up to ring size 11 (the others are in section 4), and the few above. "Best" is the
        first of the letters A to E that applies. That is the order of this page, from words to tables, and no verdict. Bold: at most 60."""), ""]
    body = []
    for r in sorted(every, key=lambda r: (r.ring, r.index)):
        if r.only_candidate or r.only_long:
            continue
        a, b = r.best, r.best_word
        body.append([r.index, r.ring, next(k for k in "ABCDE" if r in has[k]), "; ".join([r.adopted] * bool(r.adopted) + [str(p) for p in r.forms(WORDS)]),
                     "; ".join(map(str, r.forms(SHORT, CASES))), f"{bold(a[0])} ({a[2]})" if a else "", f"{bold(b[1])} ({b[2]})" if b else ""])
    out += markdown(["Configuration", "Ring", "Best", "Adopted, or in words", "Words and a list; by cases", "List", "Word by word"], body)

    out += ["", "## 4. What is missing", ""]
    low = rows[26]
    out += item(f"""**Ring size at most 9:** all {len(small)} but 26 have something of the kinds A to E. For 26 there is a candidate with {low.best[0]} /
        {low.best_word[1]}. (L014 has a table for it with {numbers(low.other[0])[1]} by its own, kinder count, but {next(x[0] for x in low.lists if x[2] == "L014")} by List.)""")
    out += item(f"""**No list in the form of L012 at all, up to ring size 11:** {names(r.index for r in none_small)}. L015 (section 8, for 36) and L018 (section 7,
        for 116 and 334) say what their means cannot do there. That does not say that no readable proof exists.""")
    for q in rings:
        some = [r for r in has["F"] if r.ring == q]
        if some and q > 9:
            src = names(sorted({x for r in some for x in (r.best[2], r.best_word[2])}))
            here, gone = [r for r in some if not r.copied], [r for r in some if r.copied]
            out += item(f"**Only a candidate, ring size {q}** ({src}): " + candidates(here) + "." +
                        (" *Counts copied:* " + candidates(gone) + "." if gone else ""))
    out += item(f"""*Counts copied* means: the list is not in the repository, only its two counts are, so it cannot be read or checked from here (one reader of L018 had it). That is so
        for {len(copied)} configurations of ring size 11, the ones above and {names(r.index for r in copied if not r.only_candidate)}, for which section 3 gives the copied counts.""")
    out += item(f"""**Ring sizes 12 to 14:** {sum(r.ring > 11 for r in has["G"])} of {sum(r.ring > 11 for r in every)} configurations have only a long list, of at least {lines}
        lines, and at ring size 14 all have. At ring size 12 L023 has {sum(r.ring == 12 and r.short for r in every)} lists within {LIMIT} by List; its section 7 says for 13 configurations what its
        means cannot do. A second search (section 11) found none new within the limit. For {len(outside)} of the {len(has["G"])} in column G the list itself is not in the repository, only its row in
        the table. (That each is reducible is confirmed apart from this by our own checker, `results/stage1.csv`.)""")
    out += item(f"""**Resting on one kind only:** {names(only_b)} have a proof in words but neither a short list nor an adopted lemma; {names(only_e)} have
        only a family by cases (and for some a candidate).""")

    out += ["", "## 5. What rests on what, and who has read what", "", *wrap("""L004 is the only adopted lemma that the drafts use as a foundation. "All behind" is
        computed from the drafts named. (2.1): a minimal counterexample is an internally 6-connected triangulation; (3.3): a configuration that appears has
        a projection. Both are statements of RSST, as L004 quotes them. **No draft opened the paper**, so one comparison of these statements and of
        the definitions with it serves all. Readers are counted besides the writer; the column is shortened by hand from the paragraphs "Reading"."""), ""]
    body = []
    for k, x in rest.items():
        first = not any(draft_of(b[0]) == draft_of(k) for b in body)
        body.append([k, names(x["adopted"] + x["drafts"]), names(x["behind"]), " ".join(x["outside"]), x["note"],
                     hand["read"][draft_of(k)]["note"] + "." if first else "see above"])
    out += markdown(["Draft", "Names", "All drafts behind", "RSST", "Remark", "Readers, and what is unread"], body)

    out += ["", "## 6. A proposal for the order of adoption", "", *wrap("""**The decision is the collaborator's.** The rule of the proposal: first what is
        in words, short, and rests on least; tables that no person has gone through last. "New" are the configurations that neither an adopted lemma nor a step before
        has. "Needs" are the drafts that no step before has, which would have to be read and adopted first."""), ""]
    plan = steps(rows, rest)
    out += markdown(["Step", "What", "New", "Needs", "Length", "Why here"], plan)
    out += ["", *wrap("""**Are L016 and Theorem 1 of L019 the strongest?** L016: yes, by what it rests on (neither L004 nor (3.3); so do L017 and L020 through it, and steps 4 to 9 with L021 and L021b) and by
        its readers. Theorem 1 of L019: only after L016. Its Lemma K is Lemma 3 of L016, and
        it brings only 344. **L009 is as strong as Theorem 1:** it needs no draft and is shorter than both, but it has had one reader, gives
        definitions of RSST from memory, and brings only 100; it can stand anywhere among the three.
        **For steps 1 and 3 there is one text in the form of a lemma,** `notes/proposed-lemma-odd-fans.md`, on one foundation (a proposal, not adopted; two readers of its first form, a third of the mended one).
        **For what steps 4 to 7 bring there is another,** `notes/proposed-lemma-short-walks.md` (a proposal, not adopted; two readers of its first form, a third of sections 1 to 8 and 15 of the mended one, a fourth of sections 9 to 14, with the lists partly by program only; the last corrections are unread): the 20 configurations of these steps, and 344 of step 3, in three parts, the first of which stands alone.""")]
    out += [""]
    for x in (
            """*Before any step:* compare (2.1), (3.3) and the definitions with the paper of RSST, once for all. And let someone read the passages that are
            unread since the last corrections (section 5).""",
            """*What L021 and L021b change.* Steps 4 to 9 rest on (2.1), L021 and, for 8 and 9, L021b, besides the drafts named there; so does step 12. **So no step needs L007 or L008,** and (3.3) is
            needed only at 2, 3, 10 and 11, through L004. L013, which is in no step, still names L007 and L008. Without the two texts the ways of section 5 remain: section 9 of L010 for
            steps 4 and 5, L007 for 6 and 7, L007 and L008 for 8 and 9. The steps, their order and what they bring are as before. Section 5 of L021 and of L021b names the passages that would change.""",
            """*A choice at step 9.* By the strict column all the new lists here are above 60. If only that column counts, step 9 brings nothing.""",
            """*L022, Theorems 1 to 6* are in no step, since after step 5 they bring nothing new. They are families in words, with at most 6 lemmas each. Theorems 5 and 6 need only L021 and could
            take the place of the lists for 38 and 12 at step 5; Theorems 2 and 3 are other proofs for 93 and 92. A second reader has gone through them by hand. Theorems 1 and 6 are wheels that were reported outside before.
            *L024, Theorems 1 to 5*, families in words with 1 to 17 lemmas, on L021, L021b and L022, bring nothing new either. For 392 Theorem 5 is the only proof in words, and could take the place of the list at step 9.""",
            """*L013, L017 and the case tables of L014* are in no step: L013's best list for 567 is longer than that of L018, L017 proves the theorem of L020 with more cases
            (both have had two readers), and the tables of L014 are longer by List than the lists of steps 8 and 9 or, for 26, than the candidate in L018."""):
        out += item(x)

    out += ["", "## 7. How this page is made", ""]
    out += wrap(f"""`src/make_overview.py` reads the tables of the drafts, the csv files in `results/` and the index in `lemmas/README.md`; `python -m
        src.make_overview check` fails if this page or `results/overview.csv` is out of date, and `python -m src.test_overview` damages tables and compares the
        counts with the files of the lists. Typed by hand, in `{HAND}`: the members of L009, L016, L017 and L020, and the table of section 5 but for what is computed in it. Each has a quotation that has to stand in the section of the draft that is named, and what it names has to occur in the quotation;
        that the remarks say the same is seen by reading only. The prose of this page stands in the program: its numbers are mostly computed, its judgements are not. The
        proofs of the drafts are checked by their own programs, not by this one.""")
    out += ["", *wrap("""*Corrected after one reading of the first version* (which confirmed its counts, dependencies and readers). (1) For Theorem T of L014 it had the lower of two counts, so that this looked shorter
        for 107 and 108. (2) It did not say that no program checks section 9 of L010. (3) It passed over the case tables of L014. (4) It called L009 "the shortest text", which it is not, and Theorem 1 of L019 "very short"
        at 28 thousand characters. (5) It left out earlier hand proofs for fans, and that some colour sets of L017 were left to a program. *Not taken over:* that 12 is a member of Theorem A of L010; that asks for an even
        degree of the hub, and 12 has degree 5. *Later:* L023 is in, at step 9; Franklin is credited for Fan2 with an even hub, no theorem of L019; steps 4 to 7 rest on L021, and 8 and 9 on L021b too; the credit covers all drafts; L022 is in, with step 12, and L024 in the same step; the wheels of the outside repository are credited.""")]
    text = "\n".join(out) + "\n"
    need(text.count("\n") <= 290, "the page has", text.count("\n"), "lines")
    return text


def make() -> dict[str, str]:
    try:
        hand = by_hand()
        rows = collect(hand)
        return {CSV: csv_text(rows), PAGE: page_text(rows, hand)}
    except (LookupError, ValueError, TypeError) as e:
        raise Rejected("a table cannot be read:", repr(e)) from e


def check() -> None:
    for path, text in make().items():
        need((ROOT / path).exists(), path, "is missing")
        for n, (a, b) in enumerate(zip(read(path).split("\n") + [None], text.split("\n") + [None]), 1):
            need(a == b, f"{path}, line {n}: stands there {a!r}, should be {b!r}")


def main(args: list[str]) -> int:
    if args not in ([], ["check"]):
        print(__doc__)
        return 2
    try:
        if args:
            check()
            print(f"{CSV} and {PAGE} are up to date")
        else:
            for path, text in make().items():
                (ROOT / path).write_text(text, encoding="utf-8", newline="\n")
                print("written:", path)
    except Rejected as e:
        print("REJECTED:", e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
