"""Check the draft L011: Theorems E, F, G on configurations with a hub (105; 107, 108; 396), and the table of all hubs.

Usage:
  python -m src.check_hubs                  everything (about three minutes)
  python -m src.check_hubs tools            the parity fact and the places of the labels c
  python -m src.check_hubs theorems         Theorems E, F, G, step by step, for all members up to a ring size
  python -m src.check_hubs configurations   the files of 105, 107, 108, 396 in results/merge_walk/
  python -m src.check_hubs table            results/hubs.csv: the 140 configurations with a hub, and what each merge leaves
                                            over; the merges named in section 5 of the draft; other members of the families
  python -m src.check_hubs draft            what the draft prints is what the steps use, what is in the files, or computed
  python -m src.check_hubs print            the two tables, as they stand in the draft

The exit code is 0 only if all is right. Do not run with python -O.

The files results/merge_walk/configuration-105.txt, -107, -108 and -396 have the format of src/check_merge_walk.py, without
a list. results/hubs.csv has one row for each configuration:

    hubs                     for each hub its number, the degrees on its rim in the order of the data file, and the other
                             vertices of K with the places of their neighbours on the rim: "12: 6 6 6 7 5 5, 5 at 4 5"
    merge                    a merge from a search (see the first lines of the file)
    constant, not_extending  the number of constant colourings, and of those that do not extend
    left_over, rounds        what stays if in each round all these go that one Kempe step takes to colourings that extend or
                             went before; the number of rounds
    proof                    where a proof of the configuration stands

What the programs do not check stands in the draft, section 9.
"""
from __future__ import annotations

import csv
import re
import sys
import time
from collections import Counter
from itertools import combinations, product
from pathlib import Path

from .check_merge_walk import (FOLDER, OF_L011, RANKING, Proof, check_merge, check_paths, consistent, member_numbers,
                               read_proof)
from .merge_walk import (Extension, Rejected, change_edges, constant_words, divisions, forced, need, pattern_classes,
                         standard, swapped, third, ways)
from .merge_walk_families import closed_places, label_places
from .merge_walk_hubs import (E, F, G, PARITY, RIM, THEOREMS, equations, good_row, member_e, member_f, member_g, row_name,
                              row_of, rows_of, theorem_e, theorem_f, theorem_g)
from .rsst_format import Config, parse

ROOT = Path(__file__).resolve().parent.parent
HUBS = ROOT / "results" / "hubs.csv"
DRAFTS = (ROOT / "lemmas" / "L011-hubs.md", ROOT / "notes" / "draft-L011-hubs.md")

# as in src/check_merge_walk.py: theorem, units, position of the first ring vertex of the text, names of the text
NAMES_F = "h 18 y1 15 y2 16 y3 20 x 14 17 21 23 22 19"
MEMBERS = {
    105: (theorem_e, row_of("666"), 1, "h 12 k 18 g 17 y 19 z 20 x 13 14 15 16"),
    107: (theorem_f, row_of("66P6"), 1, NAMES_F),
    108: (theorem_f, row_of("P666"), 1, NAMES_F),
    396: (theorem_g, row_of("6666"), 1, "h 14 g 20 w 21 z 22 x 15 16 17 18 19"),
}
OF = {105: "E", 107: "F", 108: "F", 396: "G"}
# The breakdown of the number of separate things to check: the sum printed at each result
THINGS = {105: (10, 1, 6, 3, 1, 1), 107: (21, 2, 4, 1, 2, 1, 2, 5, 8), 108: (21, 2, 4, 1, 2, 1, 2, 5, 8),
          396: (15, 1, 8, 4, 1, 2, 1)}

# The merges named in section 5, with the number of constant colourings that single Kempe steps leave over
CANDIDATES = {
    70: ("{1, 3, 5, 7} {9, 11}", 0), 71: ("{1, 3, 5, 7} {8, 10}", 0), 72: ("{1, 6, 8, 10} {2, 4}", 0),
    202: ("{1, 4, 6, 8, 10}", 0), 390: ("{1, 5, 7, 9, 11} {2, 4}", 0), 236: ("{1, 5, 7, 9, 11}", 0),
    383: ("{1, 11} {2, 4, 6, 8, 10}", 0), 109: ("{1, 9} {2, 4, 6, 8} {10, 12}", 1),
    241: ("{1, 7, 9, 11, 13} {2, 6} {3, 5}", 2),
}
# Configurations for which section 8 says that no merge is usable; those with ring size at most 13 are in the ranking
NO_MERGE = (371, 372, 452, 462, 463, 545, 596, 617)


# --------------------------------------------------------------------------
# tools and theorems
# --------------------------------------------------------------------------

def check_tools(most: int = 9) -> None:
    """The parity fact, and its use: any labels c, d before the last one, Q, may be exchanged, Q is kept."""
    walks = pairs = 0
    for m in range(1, most + 1):
        for labels in map("".join, product("bcd", repeat=m)):
            walk = forced("b", labels)
            if walk is None:
                continue
            walks += 1
            for j in range(m + 1):
                need((walk[j] == "b") == (sum(x != "b" for x in labels[:j]) % 2 == 0), "parity fact", labels)
            Q = max((j for j, x in enumerate(labels, 1) if x != "b"), default=0)
            if not Q or walk[Q] == "b":
                continue
            free = [j for j in range(Q - 1) if labels[j] != "b"]
            for n in range(len(free) + 1):
                for some in combinations(free, n):
                    new = forced("b", "".join(third("b", x) if j in some else x for j, x in enumerate(labels)))
                    if new:
                        need(new[Q] == third("b", labels[Q - 1]) and new[Q:] == walk[Q:], "parity fact", "its use")
                        pairs += 1
    print(f"parity fact: {walks} forced walks from b with up to {most} labels; {pairs} forced again after a swap that "
          "keeps Q, all with the same colours from x_Q on")
    need(closed_places(5) == {(2,), (4,), (2, 3, 4)}, "label words", "places of c in Theorem F")


def rows_up_to(ring: int, least: int, parity: int | None = None) -> list[tuple[int, ...]]:
    """The rows of units with at least `least` rim vertices and ring size 2 * (number of units) + 5 at most `ring`."""
    most = (ring - 5) // 2
    return [u for m in range(least, 2 * most + 1) for u in rows_of(m)
            if len(u) <= most and (parity is None or m % 2 == parity)]


def check_theorems(ring: int = 15, small: int = 11, longest: int = 9) -> None:
    def run(name: str, rows, by=pattern_classes, note: str = "") -> dict:
        t, total, out = time.time(), Counter(), {}
        for u in rows:
            m = THEOREMS[name][0](u, by)
            total.update(m.counts)
            out[u] = m
        done = sum(not m.left for m in out.values())
        print(f"Theorem {name}, {'patterns' if by is pattern_classes else 'divisions'}{note}: {len(out)} rows, nothing left "
              f"over for {done}; " + ", ".join(f"{k} {v}" for k, v in total.items()) + f"; {time.time() - t:.0f} s",
              flush=True)
        return out

    # the members of Theorems E and G; for the other parity the form of what is left over is tested by the theorems
    for name, text in (("E", E), ("G", G)):
        least, right = THEOREMS[name][2], PARITY[text.row]
        for m in run(name, rows_up_to(ring, least, right), note=f", {text.row}, ring size up to {ring}").values():
            need(not m.left, "theorem", name)
        rest = run(name, rows_up_to(13, least, 1 - right), note=", the other parity, ring size up to 13")
        for u, m in rest.items():
            need(bool(m.left) == (name == "G" or 1 in u), "theorem", f"{name}, {row_name(u)}")
        need(name == "G" or [row_name(u) for u, m in rest.items() if not m.left] == ["P", "PP", "PPP", "PPPP"], "theorem")
        some = run(name, rows_up_to(small, least), divisions, f", ring size up to {small}")
        need({u: m.left for u, m in some.items()} == {u: THEOREMS[name][0](u).left for u in some}, "theorem", "divisions")
    need(not run("G", [(1,) * 4], divisions, ", the row of 396")[(1,) * 4].left, "theorem", "396")
    need(not run("G", [(1,) * 6], note=", 666666, ring size 17")[(1,) * 6].left, "theorem", "666666")

    # Theorem F
    rows = [u for u in rows_of(5) if good_row(u)]
    need(sorted(map(row_name, rows)) == sorted(["666P", "66P6", "P666", "6PP", "P6P", "PP6"]), "theorem", "rows of F")
    done = run("F", rows)
    need(all(not m.left for m in done.values()), "theorem", "F")
    cases = Counter()
    for m in done.values():
        cases.update({k: v for k, v in m.counts.items() if k.startswith("sentences")})
    need(set(cases) == {f"sentences: {x}" for x in ("n1 = d", "n1 = b, n2 = c", "n1 = n2 = b")}, "theorem", "cases")
    words = {m.labels(w, 5) for u, m in done.items() for w in second_step(m)}
    need(len(words) == 24, "theorem", f"{len(words)} label words for the second step")
    print(f"the two sentences of Theorem F, case by case, for {len(words)} label words")
    need({u: m.left for u, m in run("F", rows, divisions).items()} == {u: set() for u in rows}, "theorem", "F, divisions")
    # where its cases stop: the two other rows of five, and four vertices
    for u, m in run("F", [(1,) * 5, row_of("6P66")] + rows_of(4), note=", outside the hypothesis").items():
        need(m.left, "theorem", f"F, {row_name(u)}")
        kinds = {x[0] for x in m.failed}
        if sum(u) == 5:
            need(kinds == {"a"}, "theorem", "only a-words are left over for five vertices")
            four = {"bcccb", "bcccd", "bddcb", "bddcd"}
            need({x[2:] for x in m.failed} == (four if 2 in u else four | {
                "bcbdb", "bcbdd", "bcddb", "bcddd", "bdbcb", "bdbcd"}), "theorem", f"F, {row_name(u)}: {m.failed}")
        else:
            need({x for x in m.failed if x[0] == "c"} == {"cdcccc", "cccccc"}, "theorem", f"F, {row_name(u)}: {m.failed}")

    # structure and safety alone, for longer rows
    t, n = time.time(), Counter()
    for name, (_, member, least) in THEOREMS.items():
        for m in range(least, longest + 1):
            for u in rows_of(m):
                member(u)
                n[name] += 1
    print(f"structure, RSST's conditions as named in the draft, and every safety path: all rows with up to {longest} rim "
          f"vertices ({', '.join(f'{k} {v}' for k, v in n.items())}); {time.time() - t:.0f} s")


def second_step(m) -> list[str]:
    """The a-words whose labels c stand at the places of a forced walk from c to c."""
    out = []
    for w in constant_words(m.r, [[1] + list(range(6, m.r, 2)), [2, 4]]):
        if w[2] == "a":
            to = {"a": "a", w[1]: "b", w[4]: "c"}
            w = "".join(to.get(x, "d") for x in w)
            if label_places(m.labels(w, m.last), "c") in closed_places(m.last):
                out.append(w)
    return out


# --------------------------------------------------------------------------
# what single Kempe steps leave over
# --------------------------------------------------------------------------

def left_after_steps(c: Config, merge) -> tuple[int, int, int, int]:
    """The number of constant colourings, of those that do not extend, of those that stay if in each round all go that one
    Kempe step takes to colourings that extend or went before, and the number of rounds."""
    extends = Extension(c)
    words = constant_words(c.r, merge)
    stuck = {w for w in words if not extends(w)}
    # for each word and split, the patterns that need another word: the words that would do
    needs: dict[str, list[list[set[str]]]] = {}
    for w in stuck:
        needs[w] = []
        for split in ("ab|cd", "ac|bd", "ad|bc"):
            if not change_edges(w, split):
                continue
            known: dict[frozenset, str | None] = {}
            waiting: list[set[str]] = []
            for blocks in ways(w, split):
                rest, found = blocks[1:], set()         # swapping U or everything else is the same up to renaming
                for t in range(1, 1 << len(rest)):
                    U = frozenset().union(*(b for i, b in enumerate(rest) if t >> i & 1))
                    if U not in known:
                        v = standard(swapped(w, split, U))
                        known[U] = "" if extends(v) else v if v in stuck and v != w else None
                    if known[U] == "":
                        break
                    if known[U]:
                        found.add(known[U])
                else:
                    waiting.append(found)
                    if not found:
                        break
            if all(waiting):
                needs[w].append(waiting)
    left, rounds = set(stuck), 0
    while True:
        now = {w for w in left if any(all(some - left for some in waiting) for waiting in needs[w])}
        if not now:
            return len(words), len(stuck), len(left), rounds
        left -= now
        rounds += 1


def merge_of(text: str) -> tuple[tuple[int, ...], ...]:
    need(re.fullmatch(r"\{\d+(, \d+)*\}( \{\d+(, \d+)*\})*", text), "format", f"merge {text!r}")
    return tuple(tuple(int(x) for x in s.split(",")) for s in re.findall(r"\{(.*?)\}", text))


def merge_text(merge) -> str:
    return " ".join("{" + ", ".join(map(str, b)) + "}" for b in merge)


# --------------------------------------------------------------------------
# the four configurations
# --------------------------------------------------------------------------

def read_files(folder: Path = FOLDER) -> dict[int, Proof]:
    out = {}
    for name in OF_L011:
        need((folder / name).exists(), "format", f"no file {name}")
        p = read_proof((folder / name).read_text(encoding="utf-8"))
        need(name == f"configuration-{p.index}.txt" and not p.entries, "format", name)
        out[p.index] = p
    need(sorted(out) == sorted(MEMBERS), "format", "files")
    return out


def rows_of_paths(m, to: dict[int, int], merge) -> list[str]:
    """The table of paths of a configuration, from the paths of the text."""
    out = {}
    block = {x: i for i, b in enumerate(merge) for x in b}
    for kind, line, sides in m.paths:
        line = [to[x] for x in line]
        if line[0] > line[-1]:
            line.reverse()
        u, w = line[0], line[-1]
        need((block[u] == block[w]) == (kind == "C4"), "pairs", (u, w))
        head = f"{u}, {w} " + ("merged (C4)" if kind == "C4" else f"in different blocks ({kind})")
        if kind == "C1":
            cells = [f"common neighbour {line[1]}", ""]
        else:
            both = []
            for side in sides:
                side = sorted(to[x] for x in side)
                ring = [f"ring {x}" for x in side if x <= m.r]
                both.append(", ".join([str(x) for x in side if x > m.r] + ring))
            cells = [", ".join(map(str, line)), "; ".join(both)]
        out[block[u], block[w], u, w] = f"| {head} | {cells[0]} | {cells[1]} |".replace("  |", " |")
    return [out[k] for k in sorted(out, key=lambda k: (k[0] != k[1], k))]


def check_proof(c: Config, p: Proof) -> dict:
    """One file: merge and paths; the configuration is the member with the names of the text; the paths are those of the
    text; and, without the arguments in words, what single Kempe steps do, and the largest consistent set."""
    i = p.index
    check_merge(c, p.merge)
    check_paths(c, p.merge, p.paths)
    need(not p.entries, "format", "a list")
    m = MEMBERS[i][0](MEMBERS[i][1])
    need(not m.left, "theorem", i)
    to = member_numbers(c, i, m, MEMBERS)
    places = {x for b in p.merge for x in b}
    said = {frozenset((to[line[0]], to[line[-1]])) for _, line, _ in m.paths}
    need(said == {frozenset(q) for q in combinations(places, 2)}, "merge", "not the merge of the text")
    need(sorted(p.paths) == sorted(rows_of_paths(m, to, p.merge)), "path", f"{i}: not the paths of the text")
    constant, stuck, left, rounds = left_after_steps(c, p.merge)
    need(left == 0 and m.counts["constant"] == constant, "rounds", i)
    need(not consistent(c) & set(constant_words(c.r, p.merge)), "consistent set", f"{i}: a constant colouring is in it")
    return dict(ring=c.r, pairs=p.pairs, constant=constant, stuck=stuck, rounds=rounds, cases=m.counts["patterns"])


def check_configurations(files=None) -> dict[int, dict]:
    files, cfgs, out = files or read_files(), parse(), {}
    for i in MEMBERS:
        f = out[i] = check_proof(cfgs[i - 1], files[i])
        need(THINGS[i][0] == f["pairs"], "things", f"{i}: pairs")
        print(f"configuration {i}: Theorem {OF[i]}; " + ", ".join(f"{k} {v}" for k, v in f.items()), flush=True)
    return out


# --------------------------------------------------------------------------
# the table of hubs
# --------------------------------------------------------------------------

def hubs_of(c: Config) -> list[int]:
    return [h for h in range(c.r + 1, c.n + 1) if all(x > c.r for x in c.adj[h])]


def describe(c: Config, h: int) -> str:
    rim = c.adj[h]
    out = f"{h}: " + " ".join(str(len(c.adj[x])) for x in rim)
    for v in range(c.r + 1, c.n + 1):
        if v != h and v not in rim:
            at = [str(i) for i, x in enumerate(rim, 1) if x in c.adj[v]]
            out += f", {len(c.adj[v])} at {' '.join(at) or '-'}"
    return out


def read_hubs(path: Path = HUBS) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    need(lines[0].startswith("# "), "hubs", "no line saying how it was computed")
    return list(csv.DictReader(x for x in lines if not x.startswith("#")))


def check_hub_rows(rows, cfgs) -> None:
    """Everything in the table that needs no Kempe steps."""
    have = {c.index: c for c in cfgs if hubs_of(c)}
    order = sorted(have, key=lambda i: (have[i].r, i))
    need([int(x["configuration"]) for x in rows] == order, "hubs", "not the configurations with a hub")
    for x in rows:
        c = have[int(x["configuration"])]
        need((int(x["ring"]), int(x["interior_vertices"])) == (c.r, c.n - c.r), "hubs", f"{c.index}: ring size")
        need(x["hubs"] == "; ".join(describe(c, h) for h in hubs_of(c)), "hubs", f"{c.index}: hubs")
        numbers = [x[k] for k in ("constant", "not_extending", "left_over", "rounds")]
        if x["merge"]:
            check_merge(c, merge_of(x["merge"]))
            need(all(n.isdigit() for n in numbers), "hubs", f"{c.index}: numbers")
        else:
            need(not any(numbers), "hubs", f"{c.index}: numbers without a merge")
        name = f"L011, Theorem {OF[c.index]}" if c.index in OF else x["proof"]
        need(x["proof"] == name and (c.index in OF) == ("L011" in x["proof"]), "hubs", f"{c.index}: proof")


def check_hub_numbers(rows, cfgs) -> None:
    for x in rows:
        if x["merge"]:
            got = left_after_steps(cfgs[int(x["configuration"]) - 1], merge_of(x["merge"]))
            said = tuple(int(x[k]) for k in ("constant", "not_extending", "left_over", "rounds"))
            need(got == said, "hubs", f"{x['configuration']} {x['merge']}: {got}, the table says {said}")


def summary(rows) -> dict[str, list[int]]:
    out = {"closed": [], "near": [], "open": [], "no merge": []}
    for x in rows:
        n = x["left_over"]
        out["no merge" if not n else "closed" if n == "0" else "near" if int(n) <= 5 else "open"].append(
            int(x["configuration"]))
    return out


def check_table() -> None:
    cfgs, rows, t = parse(), read_hubs(), time.time()
    check_hub_rows(rows, cfgs)
    ring = Counter(int(x["ring"]) for x in rows)
    two = [int(x["configuration"]) for x in rows if ";" in x["hubs"]]
    alone = [int(x["configuration"]) for x in rows if any(" at " not in h for h in x["hubs"].split("; "))]
    print(f"{len(rows)} configurations with a hub; by ring size {dict(sorted(ring.items()))}; {len(two)} with two hubs; "
          f"nothing outside the rim: {alone}")
    check_hub_numbers(rows, cfgs)
    print("each merge is safe and leaves over what the table says: "
          + ", ".join(f"{k} {len(v)}" for k, v in summary(rows).items()) + f"; {time.time() - t:.0f} s", flush=True)
    for i, (text, n) in CANDIDATES.items():
        check_merge(cfgs[i - 1], merge_of(text))
        need(left_after_steps(cfgs[i - 1], merge_of(text))[2] == n, "hubs", f"candidate {i}")
    print(f"the merges of the candidates {', '.join(map(str, CANDIDATES))} leave over what section 5 says")
    # the other members of the families: the merge does not fail where the cases of the text stop
    for name, member, parity in (("E", member_e, 0), ("G", member_g, 1), ("F", member_f, None)):
        found = {}
        for u in rows_up_to(13, THEOREMS[name][2], parity):
            case = member(u)
            merge = [case.B] + ([[2, 4]] if name == "F" else [])
            found[row_name(u)] = left_after_steps(case.m.c, merge)[2:]
        over = {u: n for u, (n, _) in found.items() if n}
        need(over == ({"6666": 5} if name == "F" else {}), "hubs", f"family of Theorem {name}: {over}")
        print(f"family of Theorem {name}, ring size up to 13, {'other parity' if name != 'F' else 'all rows'}: {len(found)} "
              f"rows, left over by single Kempe steps: {over or 'nothing'}, at most {max(n for _, n in found.values())} "
              "rounds", flush=True)
    lines = [x for x in RANKING.read_text(encoding="utf-8").splitlines() if not x.startswith("#")]
    said = {int(x["configuration"]): x["safe_merges_without_constant_colouring_in_Cprime"] for x in csv.DictReader(lines)}
    need(all(said[i] == "0" for i in NO_MERGE), "hubs", "a usable merge after all")
    # which members of the families are among the 633
    codes = {}
    for c in cfgs:
        codes.setdefault(shape(c), []).append(c.index)
    found = {name: {row_name(u): codes[s] for u in rows_up_to(15, THEOREMS[name][2])
                    if (s := shape(member(u).m.c)) in codes}
             for name, member in (("E", member_e), ("F", member_f), ("G", member_g))}
    need(found == {"E": {"666": [105]}, "F": {"66P": [70], "6P6": [72], "P66": [71], "66P6": [107], "P666": [108]},
                   "G": {"6666": [396]}}, "hubs", f"members among the 633: {found}")
    print(f"members of the families among the 633 (ring size at most 14): {found}")


def shape(c: Config) -> tuple:
    """The same for two free completions exactly if one is the other, turned round or reflected, with other numbers: the
    smallest of all ways to number the vertices by going round them, starting from an edge of the ring."""
    best = None
    for turn in (1, -1):
        for start in range(1, c.r + 1):
            follow = (start - 1 + turn) % c.r + 1
            number, order, out, back = {start: 0}, [start], [], {start: follow}
            for v in order:
                row = c.adj[v]
                i = row.index(back[v])
                step = turn if v == start else step_of[v]
                line = []
                for t in range(len(row)):
                    x = row[(i + step * t) % len(row)]
                    if x not in number:
                        number[x] = len(order)
                        order.append(x)
                        back[x] = v
                    line.append(number[x])
                    if v == start:
                        step_of = dict.fromkeys(range(1, c.n + 1), turn)
                out.append(tuple(line))
            key = (c.n, c.r, tuple(out))
            best = key if best is None or key < best else best
    return best


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------

def results_table(found: dict[int, dict]) -> list[str]:
    out = ["| Configuration | Theorem | Ring | Pairs for safety | Constant colourings | Not extending | Separate things to "
           "check |", "|---|---|---|---|---|---|---|"]
    for i, f in found.items():
        out.append(f"| {i} | {OF[i]} | {f['ring']} | {f['pairs']} | {f['constant']} | {f['stuck']} | {sum(THINGS[i])} |")
    return out


def hub_table(rows) -> list[str]:
    out = ["| Configuration | Ring | Hub: degrees on the rim, other vertices | Merge | Left over | Proof |",
           "|---|---|---|---|---|---|"]
    for x in rows:
        out.append(f"| {x['configuration']} | {x['ring']} | {x['hubs']} | {x['merge'] or 'none scanned'} | "
                   f"{x['left_over'] or '-'} | {x['proof'] or '-'} |")
    return out


def flat(text: str) -> str:
    """One line, the signs of quotation taken out, x₁ written x1."""
    text = re.sub(r"\n(> )?", " ", text).translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789"))
    return re.sub(r" +", " ", text)


def between(text: str, start: str, *stops: str) -> str:
    need(text.count(start) == 1, "draft", f"{start!r} stands there {text.count(start)} times")
    i = text.index(start) + len(start)
    ends = [text.find(x, i) for x in stops]
    return text[i:min([e for e in ends if e >= 0], default=len(text))]


def says(part: str, words: str, what: str = "") -> None:
    need(words in part, "draft", f"{what}: {words!r} is missing")


def item(part: str, head: str) -> str:
    """The item of a list that begins with *head.*"""
    return between(part, f"- *{head}.*", " - *", "**", " So no c-word", " So an a-word", " So a colouring of")


def draft_paths(part: str, text, what: str) -> None:
    """Each path of the steps stands in the paragraph on safety with its two sides, and no other path stands there."""
    safety = between(part, "**Safety.**", "*Constant colourings.*")
    paths = list(text.paths.values()) + (list(RIM.values()) if text is E else [])
    for path, sides in paths:
        says(safety, f"{path} ({sides})", f"{what}, safety")
    known = {p for p, _ in paths} | {p for p, _ in RIM.values()}
    for found in re.findall(r"((?:[\w{}+−′]+, ){2,}[\w{}+−′]+) \(", safety):
        need(any(found == p or found.endswith(" " + p) for p in known), "draft", f"{what}: the path {found} is not used")


def draft_colours(part: str, colours: str, what: str) -> None:
    hits = re.findall(r"[Cc]olour (h = [^.;(]*)", re.sub(r" \([^()]*\)", "", part))
    need(len(hits) == 1, "draft", f"{what}: {len(hits)} colourings")
    said = re.match(r"(?:\w+ = )+[a-d](?:, (?:\w+ = )+[a-d])*", hits[0])
    need(said and equations(said[0]) == equations(colours), "draft", f"{what}: {hits[0]}, not {colours}")


def draft_theorem(part: str, text, name: str) -> None:
    """The hypothesis, the degree of the hub, the paths, the rule, the names of the colours, the splits, the questions, the
    colours of the front in each case, and for Theorems E and G the place where the parity is used."""
    if name == "F":
        says(part, f"**Theorem F.** Let {text.row}", "F")
    else:
        says(part, f"**Theorem {name}.** If {text.row}, K does not appear in a minimal counterexample.", name)
        says(part, f"(**here {text.row.replace(' is ', ' ')} is used**)", name)
    says(part, f"a hub h of degree {text.degree} (so m ≥ {THEOREMS[name][2]})", name)
    draft_paths(part, text, name)
    rule = between(part, "**Rule.**", "We name", "*c-words")
    if name == "F":
        says(rule, f"Colour {text.rule}", "rule of F")
        says(rule, text.condition, "rule of F")
        says(rule, "y1 and y2 with c and d, y2 different from 5", "rule of F")
        says(rule, "An a-word never extends", "rule of F")
        first, second = part.split("*a-words.*")
        for key, where, head in (("d", first, "**5 = d.**"), ("c", first, "**5 = c.**"), ("a1", second, None),
                                 ("a2", second, "For these")):
            piece = between(where, head, "**5 = c.**", "So no c-word") if head else where.split("For these")[0]
            says(piece, f"ake {text.splits[key]}", f"F, {key}")
            says(piece, f"- *{text.cases[key]}.*", f"F, {key}")
            says(piece, f"- *{text.cases[key].replace('~', '≁')}.*", f"F, {key}")
            for k, colours in text.colours.items():
                if k.split()[0] == key:
                    head = text.cases[key].replace("~", "≁") if "apart" in k else text.cases[key]
                    draft_colours(item(piece, head), colours, f"F, {head}")
        return
    says(rule, "Then " if name == "E" else "Then z", "rule")
    said = dict(re.findall(r"(\w) = ([eqs])\b", rule))
    need(said == equations(text.rule), "draft", f"{name}: the rule says {said}")
    says(rule, f"**{text.condition}**", "rule")
    for state, names in text.names.items():
        piece = between(part, f"**State p = {state}.**", "**State", "**Configuration", "Reader")
        says(piece, names, f"{name}, p = {state}")
        for key in (state, "s2") if name == "G" and state == "s" else (state,):
            says(piece, f"ake {text.splits[key]}", f"{name}, {key}")
            for sign in "~≁":
                says(piece, f"- *{text.cases[key].replace('~', sign)}.*", f"{name}, {key}")
            step = item(piece, text.cases[key])
            draft_colours(step, text.colours[key], f"{name}, {key}, {text.cases[key]}")
            if key in text.triples:
                says(step, f"(z, k, f) = {text.triples[key]}", f"{name}, {key}")


def check_draft(text: str, found: dict[int, dict], rows, cfgs) -> None:
    from .check_merge_walk import marked
    need(marked(text, "TABLE") == results_table(found), "draft", "the table of results")
    need(marked(text, "HUBS") == hub_table(rows), "draft", "the table of hubs")
    line = flat(text)
    parts = {name: between(line, f"## {i}. Theorem {name}", "## ") for i, name in ((2, "E"), (3, "F"), (4, "G"))}
    for name, t in (("E", E), ("F", F), ("G", G)):
        draft_theorem(parts[name], t, name)
    rows_f = [row_name(u) for u in rows_of(5) if good_row(u)]
    says(parts["F"], f"(so the row is {', '.join(rows_f[:-1])} or {rows_f[-1]})", "F")
    says(parts["F"], "on the 24 label words that occur", "F")
    # the four configurations: numbers, merge, labels, row; and the sums
    for i, (theorem, units, _, names) in MEMBERS.items():
        name, c = OF[i], cfgs[i - 1]
        m = {"E": member_e, "F": member_f, "G": member_g}[name](units).m
        words = names.split()
        k = words.index("x")
        numbers = dict(zip(words[:k:2], words[1:k:2])) | {{"F": "s"}.get(name, "f"): words[k + 1]}
        part = parts[name][parts[name].index("**Configuration"):]
        for x, v in numbers.items():
            need(re.search(rf"\b{x} = {v}\b", part), "draft", f"{i}: {x} = {v}")
        xs, labels = ", ".join(words[k + 2:]), ", ".join(str(m.n(j)) for j in range(1, m.last + 1))
        if name == "F":
            says(part, f"In {i} the row is {xs} = {row_name(units)} (labels at {labels})", i)
        else:
            says(part, f"x1, …, x_{m.last} = {xs} (sixes)", i)
            says(part, f"labels at {labels}", i)
            for x in "otpuqs":
                need(re.search(rf"\b{x} = {m.at[x]}\b", part), "draft", f"{i}: {x} = {m.at[x]}")
        says(part, f"(ring {c.r})", i)
        says(part, "merged " + merge_text(read_files()[i].merge).replace("} {", "}, {"), i)
        sums = re.search(r"Reader[^:]*: (.*?) = \*\*(\d+)\*\*", part)
        need(sums, "draft", f"{i}: no sum")
        terms = [int(x.split()[0]) for x in re.sub(r"\([^()]*\)", "", sums[1]).split(" + ")]
        need(tuple(terms) == THINGS[i] and sum(terms) == int(sums[2]), "draft", f"{i}: the sum {sums[0]}")
    # the numbers about the table of hubs
    part = between(line, "## 6. The configurations with a hub", "## ")
    ring = Counter(int(x["ring"]) for x in rows)
    says(part, f"{len(rows)} of the 633 configurations have a hub: "
               + ", ".join(f"{n} of ring size {r}" for r, n in sorted(ring.items())), "hubs")
    two = [x["configuration"] for x in rows if ";" in x["hubs"]]
    says(part, f"{len(two)} have two hubs: " + ", ".join(sorted(two, key=int)), "hubs")
    alone = [x["configuration"] for x in rows if any(" at " not in h for h in x["hubs"].split("; "))]
    says(part, "Nothing lies outside the rim for " + ", ".join(sorted(alone, key=int)), "hubs")
    s = summary(rows)
    says(part, f"{len(s['closed'])} have a merge that leaves nothing over, {len(s['near'])} one that leaves 1 to 5, "
               f"{len(s['open'])} one that leaves more, {len(s['no merge'])} none", "hubs")
    says(part, "with ring size 13 these are " + ", ".join(
        x["configuration"] for x in rows if x["ring"] == "13" and x["left_over"] == "0"), "hubs")
    need(not any(x["ring"] == "14" and x["left_over"] == "0" for x in rows), "draft", "ring size 14")
    # the merges of the candidates
    part = between(line, "## 5. Candidates", "## ")
    for i, (merge, n) in CANDIDATES.items():
        hits = [x for x in part.split(" - **")[1:] if str(i) in x.split("**")[0].split(", ")]
        need(len(hits) == 1, "draft", f"candidate {i}")
        merge = merge.replace("} {", "}, {")
        forms = (f"merge {merge}",) if "," not in hits[0].split("**")[0] else (
            f"({i}, merge {merge})", f"{merge} ({i})")
        need(any(x in hits[0] for x in forms), "draft", f"candidate {i}: {merge}")
        says(hits[0], f"leave {n} constant" if n else "leave nothing over", f"candidate {i}")
    # the first table
    for i in MEMBERS:
        row = re.search(rf"\| \d, Theorem {OF[i]}\b[^|]*\| ([^|]*) \| words, no list \| (\d+)[^|]*\|", line)
        need(row and str(i) in row[1].split(", ") and int(row[2]) == sum(THINGS[i]), "draft", f"{i}: the first table")


def draft_file() -> Path:
    return next(f for f in DRAFTS if f.exists())


def main(args: list[str]) -> int:
    parts = ("tools", "theorems", "configurations", "table", "draft", "print")
    if len(args) > 1 or args and args[0] not in parts:
        print(__doc__)
        return 2
    try:
        if not args or args[0] == "tools":
            check_tools()
        if not args or args[0] == "theorems":
            check_theorems()
        if not args or args[0] == "table":
            check_table()
        if not args or args[0] in ("configurations", "draft", "print"):
            found = check_configurations()
            if args and args[0] == "print":
                print("\n".join(results_table(found) + [""] + hub_table(read_hubs())))
            if not args or args[0] == "draft":
                f, cfgs, rows = draft_file(), parse(), read_hubs()
                check_hub_rows(rows, cfgs)
                check_draft(f.read_text(encoding="utf-8"), found, rows, cfgs)
                print(f"{f.name}: the tables, and the formulas, paths, numbers and sums named in its section 9, as in the "
                      "programs and files")
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
