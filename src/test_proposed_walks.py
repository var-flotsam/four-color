"""Second ways and damage tests for src/check_proposed_walks.py.

Usage:  python -m src.test_proposed_walks        (some minutes; exit code 0 only if all is right)

1. Second ways. The text is read by the functions of the first checker in all of them. What is shared besides is said each time.
   (a) the ten lists by src/check_merge_walk.py, for patterns and also for all divisions of the arcs into classes; the merges and printed
       paths by the test of Lemma C of L004 and by src/merge_walk.py; nothing else is shared; (b) the tables of Theorem 2 are, cell by cell, those of the draft L014,
       with the names of the vertices changed, and src/check_two_fronts.py follows those; the fronts of Theorems 3, 4 and of section 15 are the configurations of
       src/merge_walk_hubs.py and src/merge_walk_families.py (compared by shape_of of src/foundation.py with the members that the first
   checker builds); (c) for every member with at most 11 ring vertices single Kempe steps settle
       every constant word, without the tables, but with `settle` of src/foundation.py and the members and merges of the first checker; (d) rows that the theorems
   leave out are refused by the first checker itself, so the conditions on m are used. (c) and (d) are no independent programs.
2. Damage. In every line between the marks, and in the theorems, each number, colour, name and sign is changed once, and each line is left
   out. The checker has to refuse. A change that is accepted has to be true: it is confirmed by a second way (another colouring that fits,
   another vertex that counts, another set J), or it is named in HARMLESS with the reason. A program error is no refusal.
3. Single conditions. For some conditions of the checker there is a false text that has to be refused by this condition, as the words of
   the refusal show: the number of counted vertices in Lemma 3, "union of blocks" in the tables of cases, and (K4).
"""
from __future__ import annotations

import re
import sys
import time
import traceback
from collections import Counter

from . import check_merge_walk as second
from . import check_proposed_walks as new
from .foundation import Refused, connected, read_data, settle, shape_of, standard
from .merge_walk import Rejected, is_colouring, path_shows
from .merge_walk_families import member_d
from .merge_walk_hubs import member_e, member_g
from .rsst_format import parse
from .stage3_small_identities import partition_is_safe

SMALL = 11                                              # all cases of the tables occur up to this ring size
SEEN: Counter = Counter()
ERRORS: list = []                                       # program errors; none is allowed
CONFIGS = parse(new.REPO / "data" / "rsst" / "unavoidable.conf")

# (block, the line after the change, or a part of it): why it is still true
SAME_ARC, SAME_COUNT = "another name for the same arc", "another vertex that counts"
IMPLIED = "follows from the other conditions, or from A0, which is asked first"
HARMLESS = {
    ("PATHS 2", "| 1, 4 | different | 1, y₁, y₂, 4 | h | y₃ |"): SAME_COUNT,
    ("PATHS 2", "| o, 2 | different | o, y₂, y₁, 2 | h | y₃ |"): SAME_COUNT,
    ("PATHS 4", "| u, o | not adjacent | u, g, f, o | h | y |"): SAME_COUNT,
    ("PATHS 4", "| u, v, for v shared by x_j and x_{j+1}, j ≤ m−2 | not adjacent | u, g, h, x_j, v | x_{j+1}, x_m | f, y |"): SAME_COUNT,
    ("PATHS 350", "| 8, 5 | different | 8, 19, 17, 12, 15, 5 | 13, 14 | 6, 7 |"): "another path",
    ("CASES W", "| 6P6 | ab ∣ cd | {n₁}, {n₂}, {n₄} | rule |"): "a comma for the word or",
    ("CASES W", "| P66 or PP | ad ∣ bc | the arc of 3 | rule |"): SAME_ARC,
    ("CASES W", "| 66P | ad ∣ bc | the arc of 3 | rule |"): SAME_ARC,
    ("CASES A", "| A1 | n₁ = c or n_m = c | ac ∣ bd | 3 ≁ 4 | D(2) | a, c, d, b, c | walk from c, end not c |"): IMPLIED,
    ("CASES A", "| A2 | n₁ = b | ad ∣ bc | 3 ≁ 4 ~ n₁ | {o} | a, c, a, d, b | x₁ = c, walk on, end not b |"): IMPLIED,
    ("CASES A", "| A4 | n₁ = b | ad ∣ bc | 3 ≁ 4, n₁ ≁ 2, n₁ ≁ 4 | D(n₁) | an a-word with n₁ = c | |"): IMPLIED,
    ("CASES B", "| B2 | n₁ ≁ 2, and n_m ~ 4 or n_m ~ n₁ | D(2) | a, c, d, b, c | walk from c, end not c |"): IMPLIED,
}


def refused(run) -> bool:
    try:
        run()
    except Refused as err:
        SEEN[re.split(r"[:,\d]", str(err))[0].strip()] += 1
        return True
    except (LookupError, ValueError, TypeError, StopIteration, AttributeError) as err:
        ERRORS.append((repr(err), traceback.extract_tb(err.__traceback__)[-1].lineno, traceback.extract_tb(err.__traceback__)[-1].name))
        return True
    return False


# --------------------------------------------------------------------------
# second ways
# --------------------------------------------------------------------------
def with_standard_names(entries):
    """The entries in the form of src/check_merge_walk.py: words in standard form."""
    out = []
    for w, split, kind, helper, swaps in entries:
        names = {}
        for x in w + "abcd":
            names.setdefault(x, "abcd"[len(names)] if len(names) < 4 else None)
        put = lambda s: "".join(names[x] for x in s)
        pairs = sorted("".join(sorted(put(p))) for p in split.split("|"))
        lines = []
        for u, v, why in swaps:
            v = put(v)
            if why[0] == "E":
                why = "E " + put(why[2:])
            elif standard(v) != v:
                why += f" (as {standard(v)})"
            lines.append((u, v, why))
        out.append(second.Entry(put(w), "|".join(pairs), len(second.change_edges(put(w), "|".join(pairs))) // 2, kind, helper, lines))
    return out


def second_ways(text) -> None:
    lines = rows = 0
    for i in new.LISTS:
        c = CONFIGS[i - 1]
        merge, _ = new.read_merge(text, f"MERGE {i}")
        entries = with_standard_names(new.read_list(text, i))
        second.check_list(c, merge, entries)
        lines += sum(len(e.lines) for e in entries)
        new.need(partition_is_safe(c, [[x - 1 for x in b] for b in merge]), f"second way: the merge of {i}")
        before = []
        for u, w, kind, path, named in new.printed_paths(text, f"PATHS {i}") if f"BEGIN PATHS {i} " in text else []:
            rows += 1
            if isinstance(path, list):
                new.need(path_shows(c, path, "C4" if kind == "not adjacent" else "C3", [list(x) for x in named], before), f"second way: path {path}")
                before.append({u, w}) if kind == "different" else None
    print(f"second way: {lines} lines of the lists, for patterns and for divisions; {rows} rows of paths")


def old_table(draft, name):
    part = draft.split(f"<!-- BEGIN {name} -->\n")[1].split(f"\n<!-- END {name} -->")[0].strip().replace("\\|", "∣")
    return [[x.strip() for x in line[1:-1].split("|")] for line in part.split("\n")]


def against_drafts(text) -> None:
    draft = (new.REPO / "notes" / "draft-L014-two-fronts-and-tables.md").read_text(encoding="utf-8")
    n = 0

    def renamed(x):                                     # L014 has z for o, s for f, and K1 to K4 for C1 to C4
        x = re.sub(r"\bK(?=[1-4]\b)", "C", x.replace("(∗)", "(1)"))
        return re.sub(r"(?<![\w'])[zs](?!\w)", lambda m: {"z": "o", "s": "f"}[m[0]], x)
    for name, old in [("CASES C", "CASES K")] + [(f"CASES {x}",) * 2 for x in "WAB"] + [("MEMBERS 2", "MEMBERS")]:
        mine = [[x.strip() for x in line[1:-1].split("|")] for line in new.marked(text, name).split("\n")]
        theirs = [[renamed(x) for x in r[:len(mine[0])]] for r in old_table(draft, old)]
        new.need(mine == theirs, f"second way: {name} is not the table of L014")
        n += len(mine) - 2
    made = 0
    for sec, build in ((3, lambda u: member_e(u).m), (4, lambda u: member_g(u).m), (5, member_d)):
        least = {3: 3, 4: 4, 5: 2}[sec]
        for m in range(least, 8):
            for row in new.rows_of_units(m):
                if len(row) > 4 or sec < 5 and not new.ALLOWED[sec](m, "P" in row):
                    continue
                other = build(tuple(2 if x == "P" else 1 for x in row)).c
                mine = new.Member(text, sec, "", row).c
                theirs = new.Conf(other.r, {v: other.adj[v] for v in range(1, other.n + 1)})
                new.need(shape_of(mine) == shape_of(theirs), f"second way: section {sec}, {row}")
                made += 1
    print(f"second way: {n} rows of tables are those of L014; {made} members built in another way")


def without_tables(text) -> None:
    n = words = 0
    for sec in (2, 3, 4):
        for M in new.every_member(text, sec, SMALL):
            merge, _ = M.merge(text)
            const, _, stays, _ = settle(M.c, merge)
            new.need(not stays, f"second way: section {sec}, {M.units}: {stays}")
            n, words = n + 1, words + const
    print(f"second way: {words} constant words of {n} members with at most {SMALL} ring vertices, settled by single Kempe steps without the tables")


def other_sizes(text) -> None:
    """With the conditions on m left out, the tables fail."""
    keep, bad = dict(new.ALLOWED), []
    for sec, wrong in ((2, lambda m, pair: m == 4), (2, lambda m, pair: m == 6), (3, lambda m, pair: m == 4), (4, lambda m, pair: m == 3 or m == 5)):
        new.ALLOWED[sec] = wrong
        try:
            if not refused(lambda: new.follow(text, sec, 13, set())):
                bad.append(sec)
        finally:
            new.ALLOWED.update(keep)
    new.need(not bad, f"other sizes: sections {bad} are accepted")
    print("other sizes: the row 6666 and m = 6 in Theorem 2, m even in Theorem 3, m odd in Theorem 4 are refused by the tables")


# --------------------------------------------------------------------------
# damage
# --------------------------------------------------------------------------
SWITCH = {"~": "≁", "≁": "~", "=": "≠", "≠": "=", "window": "fan", "fan": "tail family", "tail family": "window", "own family": "window",
          " (helper)": "", "different": "not adjacent", "not adjacent": "different", "first": "second", "second": "first",
          "list": "done", "done": "list", "always": "1 = a", "otherwise": "1 = d", "rule": "h = c, s = b, y as in the rule; x = d, a, b, d",
          "any": "from b, forced to c", "all of K": "h", "n_m": "n₁", " or ": ", ", " and ": " or ", " ∪ ": ", ", "forced to": "not forced to",
          "I": "II", "II": "III", "III": "I", "IV": "I", "x_m": "x₁", "α": "β", "β": "c", "P": "6", "6P": "P", "D": "I", "∣": "|",
          "as before": "walk from b, end not c"}
TOKEN = re.compile(r"(?P<sub>[₁₂₃₄])|(?P<num>\d+)|(?P<word>(?<![\w₀-₉])[abcd]+(?![\w₀-₉]))|(?P<name>(?<![\w₀-₉])[hswfgkyzuptqv](?![\w₀-₉]))|"
                   r"(?P<sign>~|≁|=|≠|window|fan|tail family|own family| \(helper\)|not adjacent|different|\bfirst\b|\bsecond\b|\blist\b|\bdone\b|"
                   r"\balways\b|\botherwise\b|\brule\b|\bany\b|all of K|n_m| or | and | ∪ |forced to|\bI{1,3}\b|\bIV\b|x_m)")
NAMES = "hswfgkyzuptqv"


def changes(line):
    """All single changes of a line."""
    for m in TOKEN.finditer(line):
        x = m[0]
        if m["sub"]:
            new_ = ["₁₂₃₄"["₁₂₃₄".index(x) - 1]]
        elif m["num"]:
            new_ = [str(int(x) + 1)]
        elif m["word"]:
            new_ = [x[:k] + "abcd"["abcd".index(x[k]) - 1] + x[k + 1:] for k in range(len(x))]
        elif m["name"]:
            new_ = [NAMES[NAMES.index(x) - 1]]
        else:
            new_ = [SWITCH[x]]
        for y in new_:
            yield line[:m.start()] + y + line[m.end():]


def tester(name, text0, D, base):
    """The part of the checker that reads this block."""
    kind, _, i = name.partition(" ")
    run = lambda text: None
    if kind == "FIGURE" and i != "21" or name in ("LISTS 45", "LISTS 105", "LISTS 396"):
        def run(text):
            new.check_pictures(text, D)
    elif i.isdigit() and int(i) in new.LISTS and int(i) > 5:
        n = int(i)

        def run(text):
            got = new.check_list_configuration(text, n, D)
            if n in (383, 344):
                new.check_15(text, base["members"][3], {**base["lists"], n: got}, set())
            if n == 21:
                new.check_21(text, got[0], got[2])
    elif i == "5":
        def run(text):
            used = set()
            m = new.check_members(text, D)
            new.check_15(text, m[3], base["lists"], used)
            new.need(len(used) == 7, "section 15: a case without use")
            new.check_used(text, base["used"])
    elif kind in ("COVERS", "TALLY", "PARTS", "THEOREMS"):
        def run(text):
            new.check_numbers(text, base["members"], base["lists"])
    elif kind == "MEMBERS":
        def run(text):
            m = new.check_members(text, D)
            new.check_numbers(text, m, base["lists"])
    elif kind == "UNREAD":
        return None
    else:
        sec = 2 if i in "CAWB" else int(i)

        def run(text):
            used = set(x for x in base["used"] if x[0] != sec)
            new.follow(text, sec, SMALL, used)
            new.check_used(text, used)
            if kind in ("FRONT", "SETS"):
                new.check_members(text, D)
    return run


def true_after_all(name, old, line, text, base) -> str | None:
    """A second look at a change that was accepted."""
    kind, _, i = name.partition(" ")
    if (name, line) in HARMLESS:
        return HARMLESS[name, line]
    if i.isdigit() and int(i) in new.LISTS:
        n = int(i)
        c = CONFIGS[n - 1]
        if kind == "LIST" and " E " in line and " E " in old and old.split(" E ")[0] == line.split(" E ")[0]:
            word, colours = re.search(r"([abcd]+)  E ([abcd]+)", line).groups()
            if re.sub(r"E [abcd]+", "", old) != re.sub(r"E [abcd]+", "", line):
                return None
            if is_colouring(c, word, dict(enumerate(colours, c.r + 1))):
                return "another colouring that fits"
        if kind == "PATHS" and old.split("|")[:4] == line.split("|")[:4]:
            cells = [x.strip() for x in line.strip("|").split("|")]
            before = [{x for x in p} for p in base["different"].get(n, [])]
            try:
                if path_shows(c, new.numbers(cells[2]), "C4" if cells[1] == "not adjacent" else "C3", [new.numbers(x) for x in cells[3:5]], before):
                    return "another vertex that counts"
            except Rejected:
                return None
        if kind == "MERGE" and old.split("|")[1] == line.split("|")[1]:
            block, J = [new.numbers(x.strip()) for x in line.strip("|").split("|")]
            rest = [set(b) for a, b in zip(*new.read_merge(text, name)) if a != block]
            nb = {v: set(c.adj[v]) for v in range(1, c.n + 1)}
            if connected(J, nb) and all(nb[v] & set(J) for v in block) and not any(b & set(J) for b in rest):
                return "another set J"
    return None


def damage(text, D) -> None:
    base = {"lists": {i: new.check_list_configuration(text, i, D) for i in new.LISTS}, "members": new.check_members(text, D)}
    base["different"] = {i: [(r[0], r[1]) for r in new.printed_paths(text, f"PATHS {i}") if r[2] == "different"]
                         for i in new.LISTS if f"BEGIN PATHS {i} " in text}
    base["used"] = used = set()
    for sec in (2, 3, 4):
        new.follow(text, sec, SMALL, used)
    new.check_used(text, used)
    blocks = [x for x in re.findall(r"<!-- BEGIN (.*?) -->", text) if x not in ("BOX", "ADOPTION", "UNREAD")]
    tried, fine, bad = Counter(), Counter(), []
    for name in blocks:
        run, body = tester(name, text, D, base), new.marked(text, name)
        run(text)
        at = text.index(f"<!-- BEGIN {name} -->\n") + len(f"<!-- BEGIN {name} -->\n")
        group = name.split()[0]
        for line in body.split("\n"):
            end = at + len(line)
            if not line or line.startswith("|---") or line == "```":
                at = end + 1
                continue
            options = [(line2, text[:at] + line2 + text[end:]) for line2 in changes(line)] if not name.startswith("FIGURE") else [
                (line[:k] + "#" + line[k + 1:], text[:at] + line[:k] + "#" + line[k + 1:] + text[end:]) for k in range(0, len(line), 3)]
            options.append(("", text[:at] + text[end + 1:]))
            for line2, text2 in options:
                tried[group] += 1
                if not refused(lambda: run(text2)):
                    why = true_after_all(name, line, line2, text2, base) if line2 else HARMLESS.get((name, "without " + line))
                    if why:
                        fine[why] += 1
                    else:
                        bad.append((name, line, line2))
            at = end + 1
    run = tester("THEOREMS", text, D, base)
    for key, words in new.WORDS.items():                # the theorems, word by word
        m = re.search(r"\s+".join(map(re.escape, words.split())), text)
        for x in re.finditer(r"\d+|\bodd\b|\beven\b|\bnot\b|\bor\b|≥", m[0]):
            y = {"odd": "even", "even": "odd", "not": "", "or": "and", "≥": ">"}.get(x[0]) if not x[0].isdigit() else str(int(x[0]) + 1)
            tried["Theorems"] += 1
            if not refused(lambda: run(text[:m.start() + x.start()] + y + text[m.start() + x.end():])):
                bad.append(("Theorem", str(key), x[0]))
    for name, line, line2 in bad:
        print("ACCEPTED", name, "\n   ", line, "\n   ", line2 or "(left out)")
    print("damage of the text:", dict(tried), "in all", sum(tried.values()), "; accepted and true:", dict(fine), sum(fine.values()))
    for e, n in Counter(ERRORS).most_common():
        print("PROGRAM ERROR", n, *e)
    n, true = sum(tried.values()), sum(fine.values())
    new.need(f"Of {n} changes" in " ".join(text.split()) and f" {n - true} are refused; the other {true} leave" in " ".join(text.split()),
             f"damage: the text does not say {n}, {n - true}, {true}")
    new.need(not ERRORS, f"damage: {len(ERRORS)} program errors")
    new.need(not bad, f"damage: {len(bad)} false changes accepted")


def damage_of_program(text, D) -> None:
    """Parts of the program are made wrong; the text, or a text with one false line, then has to be judged otherwise."""
    count = 0

    def swapped_out(where, name, wrong, run):
        nonlocal count
        keep = getattr(where, name)
        setattr(where, name, wrong)
        try:
            new.need(refused(run), f"program: {name} made wrong is not noticed")
            count += 1
        finally:
            setattr(where, name, keep)
    lists = lambda: [new.check_list_configuration(text, i, D) for i in new.LISTS]
    cases = lambda: [new.follow(text, s, SMALL, set()) for s in (2, 3, 4)]
    keep = new.swap
    swapped_out(new, "swap", lambda w, s, u: keep(w, s, sorted(u)[1:]), lists)
    swapped_out(new, "swap", lambda w, s, u: keep(w, s, sorted(u)[1:]), cases)
    swapped_out(new, "all_blocks", lambda k: [(frozenset(range(0, 2 * k, 2)), frozenset(range(1, 2 * k, 2)))], lists)
    swapped_out(new, "fits", lambda *a, **k: False, lists)
    swapped_out(new, "fits", lambda *a, **k: False, cases)
    swapped_out(new, "rim_pairs", lambda c: {}, lists)
    swapped_out(new, "rim_pairs", lambda c: {}, cases)
    keep_walks = new.walks
    swapped_out(new, "walks", lambda s, n, o="bcd": keep_walks(s, n, o)[:0], lists)
    swapped_out(new, "forced", lambda s, n: None, cases)
    swapped_out(new, "is_family", lambda *a: False, lists)
    swapped_out(new, "is_family", lambda *a: True, lists)
    swapped_out(new, "same_lists", lambda c, d: False, lists)
    print(f"damage of the program: {count} false changes noticed")


def single_conditions(text) -> None:
    """False texts, each of which has to be refused by the condition that is meant. The words are those of the refusal."""
    def exchanged(old, false):
        new.need(text.count(old) == 1, f"single conditions: {old!r}")
        return text.replace(old, false)
    third, fourth = "| II | ac ∣ bd | p ~ q | {u} | a, a, b, c, d, d or", "| II | ac ∣ bd | p ≁ q | D(p) | state I | |\n| E5"
    crossed = exchanged(third, third.replace("~", "≁")).replace(fourth, fourth.replace("≁", "~"))
    new.need(crossed.count("p ≁ q") == text.count("p ≁ q"), "single conditions: E3 and E4")
    front = new.marked(text, "FRONT 2")
    longer = front.replace("| f | h, x₁, o, y₂,", "| f | h, x₁, o, 5, y₂,").replace("| f, o, 5, 4, y₃, y₁ |", "| f, 5, 4, y₃, y₁ |")
    tests = [
        ("5 edges, one vertex on a side", "too few", lambda: new.follow(
            exchanged("x_j, v | y₂, y₃ | x_{j+1}, 1 |", "x_j, v | y₂ | x_{j+1}, 1 |"), 2, SMALL, set())),
        ("4 edges, one vertex on a side", "too few", lambda: new.check_list_configuration(
            exchanged("| 2, 12, 11, 15, 8 | 13, 14 | 16, 17 |", "| 2, 12, 11, 15, 8 | 13 | 16, 17 |"), 48, read_data())),
        ("a swap that is no union of blocks", "is no union of blocks", lambda: new.follow(crossed, 3, SMALL, set())),
        ("two runs, one with two members", "K4: corners at the cut vertex", lambda: new.Member(text.replace(front, longer), 2, "second", "6P6")),
    ]
    for name, words, run in tests:
        why = ""
        try:
            run()
        except Refused as err:
            why = str(err)
        new.need(words in why, f"single conditions: {name}: {why or 'accepted'}")
    print(f"single conditions: {len(tests)} false texts are refused for the right reason")


def main() -> int:
    t = time.time()
    text, D = new.text_path().read_text(encoding="utf-8"), read_data()
    try:
        second_ways(text)
        against_drafts(text)
        without_tables(text)
        other_sizes(text)
        single_conditions(text)
        damage_of_program(text, D)
        damage(text, D)
    except (Refused, second.Rejected) as err:
        print("FAILED", err)
        return 1
    print("reasons of refusal:", ", ".join(f"{k} {n}" for k, n in SEEN.most_common(25)))
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
