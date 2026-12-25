"""Check the case tables of the draft L014: the files in results/case_tables/.

Usage:
  python -m src.check_case_tables            everything (a few seconds)
  python -m src.check_case_tables tables     the files only
  python -m src.check_case_tables draft      what the draft prints of them is what is in the files or is computed
  python -m src.check_case_tables print      the two tables of the draft, as computed

The exit code is 0 only if all is right. Do not run with python -O. What no program checks stands in the draft, section 7.

A file results/case_tables/configuration-NNN.txt, in the numbering of data/rsst/unavoidable.conf, has these lines:

    configuration 14
    ring 10
    status proof                                    or: status candidate (more than 60 things to check)
    merge {3, 5, 7, 9}
    added edges 1-3                                 or: added edges none
    symmetries (1 10 9 8 7 6 5 4 3 2)               the images of 1, ..., r; or: symmetries none
    neighbours                                      as in results/added_edges/: the cyclic list of each vertex of K
    11: 13 14 15 16 1 12
    paths                                           as in results/added_edges/, and so is the section "condition (b)"
    | 3, 5 merged (C4) | 3, 13, 5 | ring 4; 11 |
    words that extend, 1 = a, 2 = b
    E cdabdb  if 3 = c; 4 ≠ a; 6 ≠ b                colours of the vertices of K; the words that they fit
    steps
     1. abacbdbcac  split ad | bc                   the words of the step, the split
        2 ≁ 10       D(10)          E bcdadc        condition, swap, result; the first line that holds is used
        otherwise    D(3) ∪ D(9)    E dcacab
     4. ababcdcabc  split ab | cd
        always       D(5) ∪ D(9)    E adcbcd or step 1
    by symmetry
    extend, read 1 10 9 8 7 6 5 4 3 2: abcacacbcb   the letters at these positions, in this order, are a word that fits a
    step 6, read 1 10 9 8 7 6 5 4 3 2: abcacdcbcb   line above, or a word of the step; one or more words in a line
    count
    10 pairs, 8 colourings, 1 (no word is missing), 18 cases, 1 symmetry: 38
    word and line: 36
    by the rule of L011: 48
    as in L012, list: 61
    as in L012, word by word: 94

In a condition p ~ q means that the positions p and q are in one block of the pattern, p ≁ q that they are not, p = c or
p ≠ c speaks of the colour in the word; several conditions are joined by "and". D(p) is the block of p.
A result "step 3, 4" means: the new word is in one of these steps, and the reader has to find in which. So it counts as two
cases, as "step 3 or step 4" would. In "as in L012, list" every word that is settled only by a symmetry counts, whether it
extends or is led to a step.
The words of a step need not be in standard form: the names of the colours are chosen so that one line serves for several.
"""
from __future__ import annotations

import re
import sys
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from .added_edges import (Disc, allowed_words, blocks_of, change_edges, is_ring_colouring, pairings, standard, swap)
from .check_added_edges import check_drawable, check_paths, disc_of, read_lists, same_list
from .merge_walk import Rejected, need
from .rsst_format import Config, parse

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "results" / "case_tables"
DRAFT = ROOT / "notes" / "draft-L014-two-fronts-and-tables.md"

# in the order of the draft
RESULTS = (26, 14, 30, 31, 113, 325, 326)
CANDIDATES = (9, 10, 11, 13, 29, 33, 329, 567, 115)
PRINTED = (26, 14, 325)                             # the tables that the draft prints in full
LIMIT = 60                                          # a table with more things to check is a candidate
SECTIONS = ("neighbours", "paths", "condition (b)", "words that extend", "steps", "by symmetry", "count")


# --------------------------------------------------------------------------
# reading the files
# --------------------------------------------------------------------------

@dataclass
class Step:
    words: list[str]
    split: str
    lines: list[tuple[str, tuple[int, ...], list[tuple[str, tuple]]]]   # condition, the p of the D(p), results


@dataclass
class Table:
    index: int
    ring: int
    status: str
    merge: tuple
    edges: tuple
    symmetries: list[tuple[int, ...]]
    names: tuple[int, int]                          # the positions that get the names a and b
    sections: dict[str, list[str]]
    steps: list[Step]


def numbers(text: str) -> tuple[int, ...]:
    return tuple(int(x) for x in re.findall(r"\d+", text))


def read_results(text: str, ln: str) -> list[tuple[str, tuple]]:
    """'E adcbcd or step 1, 2' -> [('E', ('adcbcd',)), ('step', (1, 2))]."""
    out = []
    for x in text.split(" or "):
        need(m := re.fullmatch(r"(E) ([abcd]+)|(step) (\d+(?:, \d+)*)", x), "format", ln)
        out.append(("E", (m[2],)) if m[1] else ("step", numbers(m[4])))
    return out


def read_steps(lines) -> list[Step]:
    steps: list[Step] = []
    for ln in lines:
        if m := re.fullmatch(r" ?(\d+)\. ([abcd]+(?: [abcd]+)*)  split (ab \| cd|ac \| bd|ad \| bc)", ln):
            need(int(m[1]) == len(steps) + 1, "format", f"number of the step: {ln}")
            steps.append(Step(m[2].split(" "), m[3], []))
            continue
        need(steps and (m := re.fullmatch(r"    (\S.*?) {2,}(D\(\d+\)(?: ∪ D\(\d+\))*) {2,}(\S.*)", ln)), "format", ln)
        steps[-1].lines.append((m[1], numbers(m[2]), read_results(m[3], ln)))
    return steps


def read_table(text: str) -> Table:
    lines = [x for x in text.split("\n") if x.strip()]
    need(len(lines) > 6, "format", "too short")
    head = []
    for ln, form in zip(lines, (r"configuration (\d+)", r"ring (\d+)", r"status (proof|candidate)",
                                r"merge (\{\d+(?:, \d+)*\}(?: \{\d+(?:, \d+)*\})*)",
                                r"added edges (none|\d+-\d+(?:, \d+-\d+)*)",
                                r"symmetries (none|\([\d ]+\)(?: \([\d ]+\))*)")):
        need(m := re.fullmatch(form, ln), "format", ln)
        head.append(m[1])
    sections, names, now = {}, None, None
    for ln in lines[6:]:
        if m := re.fullmatch(r"words that extend, (\d+) = a, (\d+) = b", ln):
            names, ln = (int(m[1]), int(m[2])), "words that extend"
        if ln in SECTIONS:
            need(ln not in sections and list(SECTIONS).index(ln) >= len(sections), "format", f"section {ln}")
            now = sections.setdefault(ln, [])
        else:
            need(now is not None, "format", ln)
            now.append(ln)
    need(names and {"neighbours", "paths", "steps", "count"} <= set(sections), "format", "a section is missing")
    return Table(int(head[0]), int(head[1]), head[2],
                 tuple(numbers(x) for x in re.findall(r"\{(.*?)\}", head[3])),
                 tuple(numbers(x) for x in head[4].split(", ")) if head[4] != "none" else (),
                 [numbers(x) for x in re.findall(r"\((.*?)\)", head[5])], names, sections, read_steps(sections["steps"]))


def read_folder(folder: Path = FOLDER) -> dict[int, Table]:
    out = {}
    for path in sorted(folder.glob("*.txt")):
        t = read_table(path.read_text(encoding="utf-8"))
        need(path.name == f"configuration-{t.index:03d}.txt", "format", f"name of {path.name}")
        out[t.index] = t
    need(set(out) == set(RESULTS + CANDIDATES), "format", f"files for {sorted(out)}")
    return out


# --------------------------------------------------------------------------
# symmetries, conditions, patterns
# --------------------------------------------------------------------------

def read_through(word: str, turn) -> str:
    """The letters at the positions turn[0], turn[1], ..., in this order."""
    return "".join(word[i - 1] for i in turn)


def check_symmetries(disc: Disc, t: Table, words: set[str]) -> None:
    """Each is a rotation or reflection of the ring that comes from a symmetry of K, not the identity; it carries blocks
    of the merge to blocks, and every added edge to an edge between the two blocks that some added edge joins. Together
    with the identity they are a group. So constant words go to constant words, and this is looked at too."""
    r, identity = disc.q, tuple(range(1, disc.q + 1))
    block = lambda x: next((b for b in t.merge if x in b), (x,))
    joins = lambda edges: {frozenset((block(x), block(y))) for x, y in edges}
    for s in t.symmetries:
        need(s != identity and s in disc.turns(), "symmetry", f"{t.index}: {s} is none")
        need({frozenset(s[x - 1] for x in b) for b in t.merge} == {frozenset(b) for b in t.merge}, "symmetry", "merge")
        need(joins((s[x - 1], s[y - 1]) for x, y in t.edges) == joins(t.edges), "symmetry", "added edges")
        need({standard(read_through(w, s)) for w in words} == words, "symmetry", "constant words")
        need(all(tuple(s[u[i] - 1] for i in range(r)) in t.symmetries + [identity] for u in t.symmetries), "symmetry",
             "the product of two is missing")
    need(len(set(t.symmetries)) == len(t.symmetries), "symmetry", "twice")


@lru_cache(maxsize=None)
def patterns(word: str, split: str) -> tuple:
    """For every pattern: position -> its block."""
    out = []
    for p in pairings(len(change_edges(word, split))):
        out.append({x: b for b in blocks_of(word, split, p) for x in b})
    return tuple(out)


def holds(condition: str, word: str, block: dict) -> bool:
    """`block` gives for each position its block in the pattern."""
    if condition in ("always", "otherwise"):
        return True
    for x in condition.split(" and "):
        m = re.fullmatch(r"(\d+) (?:([~≁]) (\d+)|([=≠]) ([abcd]))", x)
        need(m and 1 <= int(m[1]) <= len(word) and (m[4] or 1 <= int(m[3]) <= len(word) and m[1] != m[3]), "format",
             f"condition {condition!r}")
        p = int(m[1])
        if ((block[p] == block[int(m[3])]) == (m[2] == "~")) if m[2] else ((word[p - 1] == m[5]) == (m[4] == "=")):
            continue
        return False
    return True


# --------------------------------------------------------------------------
# one file
# --------------------------------------------------------------------------

def named_words(t: Table, words) -> dict[str, list[str]]:
    """Each constant word with the names a and b at the two positions of the heading, c and d in both ways."""
    p, q = t.names
    out = {}
    for w in words:
        need(w[p - 1] != w[q - 1], "names", f"{p} and {q} can have one colour")
        rest = [x for x in "abcd" if x not in (w[p - 1], w[q - 1])]
        out[w] = ["".join({w[p - 1]: "a", w[q - 1]: "b", x: "c", y: "d"}[z] for z in w) for x, y in (rest, rest[::-1])]
    return out


def check_extending(disc: Disc, t: Table, words: set[str]) -> tuple[set[str], set[str], int]:
    """Every line fits exactly the words that its condition describes. Returns the words that fit a line, those that
    are images of these, and the number of lines."""
    named = named_words(t, words)
    direct: set[str] = set()
    whole: set[str] = set()
    for ln in t.sections.get("words that extend", []):
        need((m := re.fullmatch(r"E ([abcd]+)  if (\d+ [=≠] [abcd].*)", ln)) and len(m[1]) == len(disc.vertices), "format", ln)
        inside, conditions = dict(zip(disc.vertices, m[1])), []
        for x in m[2].split("; "):
            need(y := re.fullmatch(r"(\d+) (?:(=) ([abcd])|(≠) ([abcd](?:, [abcd])*))", x), "format", ln)
            need(1 <= int(y[1]) <= disc.q, "format", ln)
            conditions.append((int(y[1]), (y[3] or y[5]).split(", "), bool(y[2])))
        fitting = set()
        for w, forms in named.items():
            for v in forms:
                right = all((v[p - 1] in xs) == equal for p, xs, equal in conditions)
                need(right == disc.fits(v, inside), "colouring", f"{t.index}: {ln}: {v}")
                if right:
                    fitting.add(w)
        images = {standard(read_through(w, s)) for w in fitting for s in t.symmetries}
        need((fitting | images) - whole, "not needed", f"{t.index}: {ln}")
        direct |= fitting
        whole |= fitting | images
    need(whole == {w for w in words if disc.extends(w)}, "words", f"{t.index}: the words that extend")
    return direct, whole - direct, len(t.sections.get("words that extend", []))


def check_steps(disc: Disc, t: Table, extending: set[str]) -> tuple[dict[str, int], dict[str, int]]:
    """Every step for every word and pattern. Returns the step of each settled word (images included) and numbers."""
    settled: dict[str, int] = {}
    n = dict(cases=0, once=0, lines=0, colourings=0, patterns=0, word_line=0, swaps=0)
    for number, step in enumerate(t.steps, 1):
        what = f"{t.index}, step {number}"
        conditions = [x[0] for x in step.lines]
        need(conditions and conditions[-1] == ("otherwise" if len(conditions) > 1 else "always")
             and not {"always", "otherwise"} & set(conditions[:-1]), "format", f"{what}: the conditions")
        need(len({standard(w) for w in step.words}) == len(step.words), "words", f"{what}: twice")
        used = [set() for _ in step.lines]
        for w in step.words:
            need(is_ring_colouring(w, disc.q), "word", f"{what}: {w}")
            need(standard(w) not in settled and standard(w) not in extending and not disc.extends(w), "word",
                 f"{what}: {w} is settled before")
            lines_used, new_words = set(), set()
            for block in patterns(w, step.split):
                n["patterns"] += 1
                i, (_, places, results) = next((i, x) for i, x in enumerate(step.lines) if holds(x[0], w, block))
                need(all(1 <= p <= disc.q for p in places) and len(set(places)) == len(places), "format", f"{what}: D")
                v = swap(w, step.split, frozenset().union(*(block[p] for p in places)))
                lines_used.add(i)
                new_words.add(standard(v))
                good = False
                for kind, names in results:
                    if kind == "E":
                        need(len(names[0]) == len(disc.vertices), "format", f"{what}: {names[0]}")
                        if disc.fits(v, dict(zip(disc.vertices, names[0]))):
                            used[i].add(names[0])
                            good = True
                    else:
                        need(all(0 < x < number for x in names), "earlier", f"{what}: step {names}")
                        if settled.get(standard(v)) in names:
                            used[i].add(settled[standard(v)])
                            good = True
                need(good, "result", f"{what}, line {i + 1}: {w} becomes {v}")
            n["word_line"] += len(lines_used)
            n["swaps"] += len(new_words)
        for (condition, _, results), u in zip(step.lines, used):
            need(u == {x for _, names in results for x in names}, "not needed", f"{what}, {condition}: used is only {u}")
            n["lines"] += 1
            n["cases"] += sum(len(names) for _, names in results)      # each step that is named is a case
            n["once"] += len(results)
            n["colourings"] += sum(kind == "E" for kind, _ in results)
        for w in step.words:
            for s in [tuple(range(1, disc.q + 1))] + t.symmetries:
                settled.setdefault(standard(read_through(w, s)), number)
    return settled, n


def check_by_symmetry(t: Table, through: set[str], direct: set[str], settled, printed: set[str], words) -> int:
    """The section "by symmetry": exactly the words that need one. Returns the number of those that do not extend."""
    need(("by symmetry" in t.sections) <= bool(t.symmetries), "by symmetry", "no symmetry")
    need_one = {w for w in words if w in settled and w not in printed}
    seen, inverse = set(), lambda s: tuple(s.index(i) + 1 for i in range(1, t.ring + 1))
    for ln in t.sections.get("by symmetry", []):
        need(m := re.fullmatch(r"(?:(extend)|step (\d+)), read (\d+(?: \d+)*): ([abcd]+(?: [abcd]+)*)", ln), "format", ln)
        turn = numbers(m[3])
        need(turn in t.symmetries and inverse(turn) in t.symmetries, "by symmetry", ln)
        need(m[1] or 1 <= int(m[2]) <= len(t.steps), "by symmetry", ln)
        aim = direct if m[1] else {standard(w) for w in t.steps[int(m[2]) - 1].words}
        for w in m[4].split(" "):
            need(w in (through if m[1] else need_one) and w not in seen, "by symmetry", f"{w} in {ln}")
            need(standard(read_through(w, turn)) in aim, "by symmetry", f"{w} in {ln}")
            seen.add(w)
    need(seen == through | need_one, "by symmetry", f"{t.index}: {sorted(seen ^ (through | need_one))[:3]}")
    return len(need_one)


def check_table(c: Config, t: Table) -> dict:
    """Everything in a file. Returns the numbers for the draft."""
    r, s = c.r, t.sections
    need(t.index == c.index, "ring", f"{t.index} is not {c.index}")
    need(t.ring == r >= 6, "ring", str(t.index))
    lists = read_lists(s["neighbours"])
    need(list(lists) == list(range(r + 1, c.n + 1)) and all(same_list(lists[v], list(c.adj[v])) for v in lists),
         "neighbours", f"{t.index}: not the lists of the data file")
    need(all({y for y in c.adj[x] if y <= r} == {x % r + 1, (x - 2) % r + 1} for x in range(1, r + 1)), "ring")
    disc = disc_of(c)
    disc.check()
    hub = [v for v in disc.vertices if not any(y <= r for y in c.adj[v])]
    need(not hub, "hub", f"{t.index} has the hub {hub}")
    check_drawable(r, t.merge, t.edges)
    tests_b = check_paths(c, t.merge, t.edges, s["paths"], s.get("condition (b)", []))
    need(("condition (b)" in s) == (tests_b > 0), "condition (b)", "the section")
    words = set(allowed_words(r, t.merge, t.edges))
    check_symmetries(disc, t, words)
    direct, through, colourings = check_extending(disc, t, words)
    extending = direct | through
    settled, n = check_steps(disc, t, extending)
    need(words <= extending | set(settled), "words", f"{t.index}: forgotten {sorted(words - extending - set(settled))[:3]}")
    in_steps = {standard(w) for x in t.steps for w in x.words}
    by_symmetry = check_by_symmetry(t, through, direct, settled, in_steps, words)

    pairs, turns = len(s["paths"]), len(t.symmetries)
    base = pairs + colourings + 1
    out = {"ring": r, "words": len(words), "left": len(words) - len(extending), "steps": len(t.steps), "pairs": pairs,
           "patterns": n["patterns"], "turns": turns, "helpers": len(in_steps - words), "through": len(through),
           "by_symmetry": by_symmetry, "extending": len(extending),
           "things": base + n["cases"] + turns,
           "once": base + n["once"] + turns,
           "word_line": base + n["word_line"] + turns,
           "L011": base + n["lines"] + n["colourings"] + turns,
           "list": base + n["swaps"] + by_symmetry + len(through),
           "by_word": pairs + len(extending) + 1 + n["swaps"] + by_symmetry}
    plural = lambda k, one, more: f"{k} {one if k == 1 else more}"
    said = [f"{pairs} pairs, {plural(colourings, 'colouring', 'colourings')}, 1 (no word is missing), {n['cases']} cases"
            + (f", {plural(turns, 'symmetry', 'symmetries')}" if turns else "") + f": {out['things']}",
            f"word and line: {out['word_line']}", f"by the rule of L011: {out['L011']}",
            f"as in L012, list: {out['list']}", f"as in L012, word by word: {out['by_word']}"]
    need(s["count"] == said, "count", f"{t.index}: computed {said}")
    need((t.status == "candidate") == (out["things"] > LIMIT) == (t.index in CANDIDATES), "status", str(t.index))
    return out


def second_test(c: Config, t: Table) -> int:
    """Without the steps: no constant word is in the largest set of words that has the property (S3) and in which no word
    extends. Returns the size of this set."""
    from .check_merge_walk import consistent
    rest = consistent(c)
    need(not rest & set(allowed_words(c.r, t.merge, t.edges)), "largest set", f"{t.index}: a constant word is in it")
    return len(rest)


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------

def marked(text: str, name: str) -> list[str]:
    """The lines between the marks BEGIN name and END name."""
    begin, end = f"<!-- BEGIN {name} -->", f"<!-- END {name} -->"
    need(text.count(begin) == text.count(end) == 1, "draft", f"marks {name}")
    lines = text.split(begin)[1].split(end)[0].strip("\n").split("\n")
    return [x for x in lines if x != "```" and x.strip()]


def compare(text: str, name: str, lines: list[str]) -> None:
    got = marked(text, name)
    for a, b in zip(got, lines):
        need(a == b, "draft", f"{name}: printed {a!r}, right is {b!r}")
    need(len(got) == len(lines), "draft", f"{name}: {len(got)} lines instead of {len(lines)}")


def markdown(head: list[str], rows: list[list]) -> list[str]:
    return ["| " + " | ".join(map(str, x)) + " |" for x in [head, *rows]][:1] + ["|" + "---|" * len(head)] + [
        "| " + " | ".join(map(str, x)) + " |" for x in rows]


def name_of(i: int) -> str:
    return f"{i} (candidate)" if i in CANDIDATES else str(i)


def results_table(tables, found) -> list[str]:
    rows = []
    for i in RESULTS + CANDIDATES:
        t, f = tables[i], found[i]
        rows.append([name_of(i), f["ring"], ", ".join("{" + ", ".join(map(str, b)) + "}" for b in t.merge),
                     ", ".join(f"{x}–{y}" for x, y in t.edges) or "none", f["words"], f["left"], f["steps"], f["patterns"],
                     f["things"]])
    return markdown(["Configuration", "Ring", "Merge", "Added edges", "Words", "Not extending", "Steps",
                     "Words with patterns", "Things to check"], rows)


def counts_table(found) -> list[str]:
    return markdown(["Configuration", "Things to check", "Word and line", "By the rule of L011", "List (L012)",
                     "Word by word (L012)"],
                    [[name_of(i)] + [found[i][x] for x in ("things", "word_line", "L011", "list", "by_word")]
                     for i in RESULTS + CANDIDATES])


def listed(xs) -> str:
    xs = list(map(str, xs))
    return ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else "".join(xs) or "none"


def sentences(found) -> list[str]:
    """What the prose says of the numbers."""
    within = lambda key: sorted(i for i in RESULTS if found[i][key] <= LIMIT)
    smaller = sorted(i for i in found if found[i]["word_line"] < found[i]["things"])
    turned = [i for i in sorted(found) if found[i]["through"]]
    kind = [i for i in sorted(found) if found[i]["once"] <= LIMIT < found[i]["things"]]
    f, g = found[26], found[567]
    need(not any(all(x[k] <= LIMIT for x in map(found.get, RESULTS)) for k in ("word_line", "L011", "list", "by_word")),
         "draft", "another count keeps all results within the limit")
    return [
        f"By word and line {listed(within('word_line'))} have at most {LIMIT}",
        f"by the rule of L011 {listed(within('L011'))}",
        f"by the column \"List\" of L012 {listed(within('list'))}",
        f"by its column \"Word by word\" {listed(within('by_word'))}",
        f"It is smaller than the main count for {listed(smaller)}",
        f"If a list of steps counted once, {listed(kind)} would have {listed(found[i]['once'] for i in kind)}",
        f"the tables here have {f['list']} and {g['list']}, {f['by_word']} and {g['by_word']}",
        f"29 and 567 have {listed(sorted({found[29]['things'], g['things']}))}",
        f"26 has {f['things']} things to check by the main count, but {f['list']} (list) and {f['by_word']} (word by word)",
        f"In 14, {found[14]['through']} of the {found[14]['extending']} words that extend fit no line",
        f"the same happens in {listed(i for i in turned if i != 14)}",
    ]


# Rules of reading and counting that the program follows: they must stand in the draft word for word.
RULES = (
    "if the merge is proper, non-crossing and safe, if it is drawable together with the added edges, and if the conditions "
    "(a) and (b) stated there hold for the images of the ends,",
    "All seven stay within about 60 only by the main count.",
    "one for each line of a step, and one more for each further result that is named in the line; \"step 3, 4\" names two",
    "one is added for each word that is settled only by a symmetry, whether it extends or is led to a step;",
    "**the first line whose condition holds is used**, so \"otherwise\" means that no condition above it holds.",
    "\"Step i, j, …\" means that it is in one of these steps.",
    "one of them holds for each word and pattern, and the reader has to find which.",
    "no image ρ(w) of w under a symmetry ρ lies in any of the sets S_σ.",
)


def check_draft(text: str, tables, found, folder: Path = FOLDER) -> None:
    compare(text, "TABLES", results_table(tables, found))
    compare(text, "COUNTS", counts_table(found))
    for i in PRINTED:
        file = (folder / f"configuration-{i:03d}.txt").read_text(encoding="utf-8")
        compare(text, f"FILE {i}", [x for x in file.split("\n") if x.strip()])
    flat = " ".join(text.split())
    for x in [*sentences(found), *RULES]:
        need(x in flat, "draft", f"the draft does not say: {x}")
    for name in re.findall(r"`(src/\w+\.py|results/[\w/.-]+)`", text):
        need("NNN" in name or (ROOT / name).exists(), "draft", f"{name} does not exist")


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main(args: list[str]) -> int:
    if len(args) > 1 or args and args[0] not in ("tables", "draft", "print"):
        print(__doc__)
        return 2
    part = args[0] if args else ""
    start = time.time()
    try:
        cfgs, tables = parse(), read_folder()
        found = {i: check_table(cfgs[i - 1], tables[i]) for i in RESULTS + CANDIDATES}
        for i, f in found.items():
            print(f"{name_of(i)}: ring {f['ring']}, {f['words']} words, {f['left']} do not extend, {f['steps']} steps, "
                  f"{f['patterns']} words with patterns; things to check {f['things']}; word and line {f['word_line']}, "
                  f"L011 {f['L011']}, L012 {f['list']} and {f['by_word']}")
        print(f"{len(found)} files, {time.time() - start:.1f} s", flush=True)
        if part in ("", "tables"):
            for i, t in tables.items():
                print(f"{i}: largest set with (S3) has {second_test(cfgs[i - 1], t)} words, none of them constant", flush=True)
        if part in ("", "draft"):
            check_draft(DRAFT.read_text(encoding="utf-8"), tables, found)
            print("draft: the tables, the files printed and the sentences with numbers agree")
        if part == "print":
            print("\n".join(results_table(tables, found) + [""] + counts_table(found) + [""] + sentences(found)))
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - start:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
