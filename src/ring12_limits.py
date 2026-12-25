"""For src/check_ring12.py: the table results/case_steps_12.csv, the smallest number of pairs of a reducer, and what cannot work.
The draft is L023. Failures raise Rejected.

* rows_for: for a merge with added edges, rows of a section "paths" (and "condition (b)") that are enough, as few as possible.
* check_table: every row of the csv.
* certain: words of M that every merge with added edges allows, safe or not.
"""
from __future__ import annotations

import csv
import re
from itertools import combinations

from . import case_steps_claims as claims
from . import check_added_edges as A
from . import ring11_limits as limits11
from . import ring11_sides as sides
from .added_edges import allowed_words
from .merge_walk import common_neighbour, need, path_shows, sides_of
from .rsst_format import Config
from .stage3_small_identities import partition_is_safe

RING, MOST = 12, 22                                 # MOST: the limit of the search on the number of pairs
KINDS = ("fewest", "more pairs", "tried", "none")
COLUMNS = ["configuration", "kind", "merge", "added_edges", "pairs", "words", "not_extending", "list", "word_by_word", "file",
           "search_total", "always_allowed"]


# --------------------------------------------------------------------------
# the smallest number of pairs
# --------------------------------------------------------------------------

def paths(c: Config, u: int, w: int, most: int):
    """All paths through K from u to w with at most `most` edges."""
    def go(p: tuple):
        for y in sorted(c.adj[p[-1]]):
            if y == w and len(p) > 1:
                yield p + (w,)
            elif y > c.r and y not in p and len(p) < most:
                yield from go(p + (y,))
    yield from go((u,))


def row(c: Config, path: tuple, kind: str, different=()) -> str | None:
    """The row for this path, with only what the count needs, or None if the path does not show it."""
    if not path_shows(c, path, kind, None, different):
        return None
    ends = path[0], path[-1]
    differ = lambda y, z: common_neighbour(c, y, z) or kind == "C4" and {y, z} in different
    want = 1 if len(path) - 1 + (kind == "C4") <= 4 else 2
    out = []
    for side in sides_of(c, path):
        inner = sorted(v for v in side if v > c.r)[:want]
        ring = [y for y in sorted(side) if y <= c.r and any(x > c.r and y in c.adj[x] for x in path[1:-1])
                and (any if kind == "C3" else all)(differ(y, z) for z in ends)]
        if len(inner) + min(1, len(ring)) >= want:
            ring = ring[:want - len(inner)]
        else:
            ring = next(p for p in combinations(ring, 2) if common_neighbour(c, *p))
        out.append(", ".join([str(v) for v in inner] + ["ring " + " and ".join(map(str, ring))] * bool(ring)))
    what = "different (C3)" if kind == "C3" else "merged (C4)"
    return f"| {ends[0]}, {ends[1]} {what} | {', '.join(map(str, path))} | {'; '.join(out)} |"


def smallest(sets) -> set:
    return {s for s in sets if not any(o < s for o in sets)}


def rows_for(c: Config, merge, edges, t=None) -> tuple[list[str], list[str]]:
    """Rows for a safe merge that is drawable with its added edges and has (a) and (b), and the lines for (b); no smaller number
    of rows will do. A pair is counted in one row; ring neighbours need none."""
    t = t or claims.Tests(c)
    pair = lambda x, y: (min(x, y), max(x, y))
    block = lambda x: next((b for b in merge if x in b), (x,))
    must = {pair(x, y) for b, d in combinations(merge, 2) for x in b for y in d}
    must |= {pair(x, y) for e in edges for x in block(e[0]) for y in block(e[1])}
    choices = {frozenset(must - t.near)}
    lone = [(e, b) for e in edges if len(block(e[0])) == len(block(e[1])) == 1 for b in merge]
    for e, b in lone:
        choices = smallest({s | ({pair(z, v) for v in b} - t.near) for s in choices for z in e if all(pair(z, v) in t.apart for v in b)})
    # a merged pair may need that other pairs are shown to be different first
    for u, w in [p for b in merge for p in combinations(b, 2)]:
        far = [p for p in sorted(t.apart - t.near) if {u, w} & set(p) and not common_neighbour(c, *p)]
        options: set = set()
        for path in paths(c, u, w, 4):
            for k in range(5):
                for some in combinations(far, k):
                    if not any(o <= set(some) for o in options) and path_shows(c, path, "C4", None, [set(p) for p in some]):
                        options.add(frozenset(some))
        choices = smallest({s | o for s in choices for o in options})
    need(choices, "pairs", f"{c.index}: no rows for {merge}")
    different = min(choices, key=lambda s: (len(s), sorted(s)))
    rows, by_c3 = [], []
    for u, w in sorted(different):
        if v := next((v for v in range(c.r + 1, c.n + 1) if {u, w} <= set(c.adj[v])), None):
            rows.append(f"| {u}, {w} different (C1) | common neighbour {v} | |")
            continue
        new = next((x for p in paths(c, u, w, 5) if (x := row(c, p, "C3"))), None)
        need(new, "pairs", f"{c.index}: {u}, {w}")
        rows.append(new)
        by_c3.append({u, w})
    for u, w in [p for b in merge for p in combinations(b, 2)]:
        rows.append(next(x for p in paths(c, u, w, 4) if (x := row(c, p, "C4", by_c3))))
    ends = [(e, b, next(z for z in e if all(pair(z, v) in different | t.near for v in b))) for e, b in lone]
    return rows, [f"{x}-{y} and {{{', '.join(map(str, b))}}}: {z}" for (x, y), b, z in ends]


# --------------------------------------------------------------------------
# the csv
# --------------------------------------------------------------------------

def read_reducer(r: dict, what: str) -> tuple[tuple, tuple]:
    merge = tuple(tuple(int(x) for x in b.split()) for b in re.findall(r"\{([\d ]+)\}", r["merge"]))
    edges = tuple(tuple(int(x) for x in e.split("-")) for e in re.findall(r"\d+-\d+", r["added_edges"]))
    need(r["merge"] == " ".join("{" + " ".join(map(str, b)) + "}" for b in merge)
         and r["added_edges"] == (" ".join(f"{x}-{y}" for x, y in edges) or "none"), "csv", what)
    need(all(1 <= x <= RING for b in merge + edges for x in b), "csv", f"{what}: positions")
    A.check_drawable(RING, merge, edges)
    return merge, edges


def check_row(cfgs, found: dict, r: dict, m: set | None = None) -> tuple[dict, set]:
    """One row. Returns what it says and the largest consistent set M (m, if it is known already). "search_total" is only read:
    it is a number of a search program."""
    need(None not in r and None not in r.values() and r["configuration"].isdigit() and r["kind"] in KINDS, "csv", f"{r}")
    i, kind = int(r["configuration"]), r["kind"]
    c, what = cfgs[i - 1], f"csv, {i}, {kind}"
    need(c.r == RING, "csv", what)
    m = claims.largest_set(c) if m is None else m
    out = {"index": i, "kind": kind, "largest": len(m), "vertices": c.n - c.r, "merge": None, "total": None, "search": None}
    need(bool(r["pairs"]) == (kind in KINDS[:2]) and bool(r["always_allowed"]) == (kind == "none"), "csv", what)
    if kind == "tried" and not r["merge"]:
        need(not any(r[k] for k in COLUMNS[2:]), "csv", what)
        return out, m
    merge, edges = read_reducer(r, what)
    words = set(allowed_words(RING, merge, edges))
    disc = A.disc_of(c)
    stay = sum(not disc.extends(w) for w in words)
    need((r["words"], r["not_extending"]) == (str(len(words)), str(stay)), "csv", f"{what}: words {len(words)}, {stay}")
    out |= {"merge": merge, "edges": edges, "words": len(words), "stay": stay}
    if kind == "none":
        need(int(r["always_allowed"]) == len(m & words) > 0, "csv", f"{what}: words of M")
        need(not (r["list"] or r["word_by_word"] or r["file"] or r["search_total"]), "csv", what)
        return {**out, "always": len(m & words)}, m
    t = claims.Tests(c)
    need(partition_is_safe(c, [[x - 1 for x in b] for b in merge]) and set(edges) <= set(claims.edges_allowed(t, merge)),
         "csv", f"{what}: the reducer")
    need(not m & words, "csv", f"{what}: a word of M")
    if r["pairs"]:
        rows, ends = rows_for(c, merge, edges, t)
        sides.check_paths(c, merge, edges, rows, ends)
        need(int(r["pairs"]) == len(rows) and (len(rows) <= MOST) == (kind == "fewest"), "csv", f"{what}: {len(rows)} pairs")
        need(not (r["list"] or r["word_by_word"] or r["file"] or r["search_total"]), "csv", what)
        return {**out, "pairs": len(rows)}, m
    need(r["search_total"].isdigit(), "csv", what)
    out["search"] = int(r["search_total"])
    need(bool(r["list"]) == bool(r["word_by_word"]) == bool(r["file"]), "csv", what)
    if r["file"]:
        need(r["file"] in found and r["file"].endswith(f"configuration-{i:03}.txt"), "csv", f"{what}: file")
        n = found[r["file"]]
        need((merge, edges, r["list"], r["word_by_word"]) == (n["merge"], n["edges"], str(n["total"]), str(n["by_word"])),
             "csv", f"{what}: not as in the file")
        out |= {"total": n["total"], "by_word": n["by_word"], "file": r["file"]}
    return out, m


def check_table(cfgs, found: dict, text: str) -> tuple[list[dict], dict]:
    """The whole csv. Returns the rows and the sets M."""
    lines = text.rstrip("\n").split("\n")
    need(lines[0] == ",".join(COLUMNS), "csv", "columns")
    some = list(csv.DictReader(lines))
    keys = [(int(x["configuration"]), KINDS.index(x["kind"])) for x in some if x["configuration"].isdigit() and x["kind"] in KINDS]
    need(len(keys) == len(some) and keys == sorted(set(keys)), "csv", "the order of the rows")
    rows, sets = [], {}
    for x in some:
        new, m = check_row(cfgs, found, x, sets.get(int(x["configuration"])))
        rows.append(new)
        sets[new["index"]] = m
    check_kinds(cfgs, found, rows)
    return rows, sets


def check_kinds(cfgs, found: dict, rows: list[dict]) -> None:
    of = lambda kind: {x["index"]: x for x in rows if x["kind"] == kind}
    fewest, more, tried, none = map(of, KINDS)
    need(sorted([*fewest, *none]) == [i for i, c in enumerate(cfgs, 1) if c.r == RING], "csv", "the configurations")
    need(all(more[i]["stay"] < fewest[i]["stay"] for i in more), "csv", "fewer words with more pairs")
    need(set(tried) <= set(fewest) and {x["file"] for x in tried.values() if x.get("file")} == set(found), "csv", "the files")


# --------------------------------------------------------------------------
# what cannot work
# --------------------------------------------------------------------------

def certain(c: Config, m: set) -> dict:
    """Over all proper non-crossing merges and all largest sets of added edges, without asking whether they are safe."""
    x = claims.reach(c, m, limits11.NoTests(RING))
    need(x["fewest"] > 0, "limits", f"{c.index}: a merge allows no word of M")
    return x


def fewest_words() -> dict:
    merges, sets, low = limits11.fewest_words(RING)
    need(sorted(low)[0] == 122, "limits", "fewest words")
    return {"merges": merges, "sets": sets, "low": sorted(low)[:2]}
