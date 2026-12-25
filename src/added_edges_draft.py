"""What the draft L012 prints outside the arguments in words: its tables, the lists of 3 and 4, the lemmas on parts, the
table on the folding merge, the statement on 4 and the example for condition (b). Used by src/check_added_edges.py."""
from __future__ import annotations

import re

import numpy as np

from .added_edges import allowed_words, walks_around
from .check_merge_walk import safe_merges
from .merge_walk import need
from .reducibility import canonical_colorings, extendable_ids, kempe_orbits
from .rsst_format import Config
from .stage3_small_identities import partition_is_safe

FANS = (2, 24, 324, 567, 622, 633)
PRINTED = (3, 4)                                    # the configurations printed in full

# Copied by hand from the drafts L010 and L011: the things to check there. No program compares them.
EARLIER = {24: "50", 27: "52", 38: "33", 45: "50", 46: "43", 48: "49", 344: "55", 350: "58", 383: "59",
           349: "64 (candidate)", 105: "22 (L011, words)"}


# --------------------------------------------------------------------------
# rounds of Kempe steps
# --------------------------------------------------------------------------

def rounds(c: Config, only=None) -> dict[str, int | None]:
    """For every ring colouring in standard form the round in which it falls: 0 if it extends, n if single Kempe steps
    settle it once all words of the rounds before are settled, None if it never falls. With `only` (a set of words) no
    other word may fall."""
    names = ["".join("abcd"[x] for x in w) for w in canonical_colorings(c.r)]
    free = np.ones(len(names), dtype=bool)          # not settled yet
    free[extendable_ids(c.n, c.r, c.adj)] = False
    may = np.ones(len(names), dtype=bool) if only is None else np.array([w in only for w in names])
    when = np.where(free, -1, 0)
    live, n = kempe_orbits(c.r), 0
    while True:
        n += 1
        three = np.repeat(free, 3)                  # an orbit holds the words that one pattern of one split allows
        live = [o[three[o].all(axis=1)] for o in live]
        mark = np.zeros(3 * len(names), dtype=bool)
        for o in live:
            mark[o.ravel()] = True
        if c.r % 2 == 0:                            # the word abab...: two of its splits are the same
            mark[1] = mark[2] = mark[1] | mark[2]
        falls = free & may & ~mark.reshape(-1, 3).all(axis=1)
        if not falls.any():
            return {w: None if x < 0 else int(x) for w, x in zip(names, when)}
        when[falls] = n
        free = free & ~falls


def table(head: list[str], rows: list[list[str]]) -> list[str]:
    lines = ["| " + " | ".join(x) + " |" for x in (head, *rows)]
    return [lines[0], "|" + "---|" * len(head), *lines[1:]]


def braces(merge) -> str:
    return ", ".join("{" + ", ".join(map(str, b)) + "}" for b in merge)


def folding_merge(r: int) -> list[tuple[int, int]]:
    """{1, 3}, {4, r}, {5, r - 1}, ..."""
    return [(1, 3)] + [(4 + j, r - j) for j in range(r) if r - j - (4 + j) > 1]


def folding_row(c: Config) -> list[str]:
    hub = [v for v in range(c.r + 1, c.n + 1) if {1, 2, 3} <= set(c.adj[v])]
    need(len(hub) == 1 and {y for y in c.adj[hub[0]] if y <= c.r} == {1, 2, 3}
         and all(v in hub or len(c.adj[v]) == 5 and hub[0] in c.adj[v] for v in range(c.r + 1, c.n + 1)),
         "table", f"{c.index} is no vertex with a path of fives around it")
    merge = folding_merge(c.r)
    when = rounds(c)
    left = {w for w in allowed_words(c.r, merge, ()) if when[w] != 0}
    inside = rounds(c, left)
    need(all(when[w] for w in left), "table", f"{c.index}: a word never falls")
    safe = partition_is_safe(c, [[x - 1 for x in b] for b in merge])
    return [str(c.index), str(c.r), braces(merge), "yes" if safe else "not shown", str(len(left)),
            str(sum(inside[w] is not None for w in left)), str(len(left)), str(max(when[w] for w in left))]


def folding_table(cfgs) -> list[str]:
    head = ["Configuration", "Ring", "Folding merge", "Safe by Lemma C", "Words left over", "Settled within the list",
            "Settled with helpers", "Rounds with helpers"]
    rows = [folding_row(cfgs[i - 1]) for i in FANS]
    return table(head, rows)


def check_four(cfgs) -> None:
    """The sentence on 4 in section 1."""
    c = cfgs[3]
    never = {w for w, n in rounds(c).items() if n is None}
    merges = safe_merges(c)
    need(len(never) == 154 and len(merges) == 90, "four", f"{len(never)} words, {len(merges)} merges")
    for pairs in merges:
        need(never & set(allowed_words(c.r, pairs, ())), "four", str(pairs))
    need(not never & set(allowed_words(c.r, ((1, 3), (5, 7)), ((3, 7),))), "four", "the added edge")
    need(never & set(allowed_words(c.r, ((1, 3), (5, 7)), ())), "four", "without the added edge")
    print(f"4: each of the {len(merges)} merges that pass Lemma C allows one of the {len(never)} words that never fall; "
          "with the added edge 3-7 there is none", flush=True)


EXAMPLE = "0: 4 2 8 1 7 6 9 5 3; 1: 7 0 8 3 5 6; 2: 0 4 8; 3: 4 0 5 1 8; 4: 2 0 3 8; 5: 3 0 9 6 1; 6: 0 7 1 5 9; " \
          "7: 0 1 6; 8: 0 2 4 3 1; 9: 5 0 6"


def check_example() -> None:
    """The example for condition (b) in section 1: a triangulation where only (b) fails and a loop arises."""
    lists = {int(x[0]): [int(y) for y in x[1].split()] for x in (e.split(": ") for e in EXAMPLE.split("; "))}
    edges = sum(map(len, lists.values())) // 2
    for x, row in lists.items():                    # all regions are triangles
        for i, y in enumerate(row):
            z = row[(i + 1) % len(row)]
            need(x in lists[y] and lists[y][lists[y].index(x) - 1] == z, "example", f"{x} {y} {z}")
    need(edges == 3 * len(lists) - 6, "example", "edges")
    walks = walks_around(lists, {0, 1})
    ends = [y for y, _ in walks[0]]
    image = [4, 2, 8, 3, 5, 6, 7, 6, 9, 5, 3]
    need(len(walks) == 1 and any(e[i:] + e[:i] == image for e in (ends, ends[::-1]) for i in range(len(ends))),
         "example", f"ring {ends}")
    at = dict(enumerate(image, 1))
    need(at[11] not in lists[at[8]] and at[8] != at[11], "example", "the merge is safe")
    need(at[4] != at[6] and {at[4], at[6]} == {at[8], at[11]}, "example", "(a) holds, the edge becomes a loop")
    print("example for condition (b): as said")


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
        need(a == b, "draft", f"{name}: printed {a!r}, computed {b!r}")
    need(len(got) == len(lines), "draft", f"{name}: {len(got)} lines instead of {len(lines)}")


def results_table(proofs, found, counts) -> list[str]:
    from .check_added_edges import CANDIDATES, LARGER, SMALL
    head = ["Configuration", "Ring", "Merge", "Added edges", "Words", "Not extending", "In words", "In L010 or L011",
            "List", "Word by word"]
    rows = []
    for i in SMALL + LARGER + CANDIDATES:
        p, f = proofs[i], found[i]
        rows.append([f"{i} (candidate)" if i in CANDIDATES else str(i), str(p.ring), braces(p.merge),
                     ", ".join(f"{x}–{y}" for x, y in p.edges) or "none", str(f["words"]), str(f["left"]),
                     str(counts.get(i, "")), EARLIER.get(i, ""), str(f["total"]), str(f["by_word"])])
    return table(head, rows)


def check_draft(text: str, cfgs, proofs, found, counts) -> None:
    from .check_added_edges import CANDIDATES, FOLDER, LIMIT, SMALL, read_parts
    compare(text, "TABLE", results_table(proofs, found, counts))
    parts = [x for x in (FOLDER / "parts.txt").read_text(encoding="utf-8").split("\n") if x and x[0] != "#"]
    compare(text, "PARTS", parts)
    for i in PRINTED:
        s = proofs[i].sections
        compare(text, f"NEIGHBOURS {i}", s["neighbours"])
        compare(text, f"PATHS {i}", ["| Pair | Path | Counted on the two sides |", "|---|---|---|"] + s["paths"])
        compare(text, f"WORDS {i}", s["words"] + ["left over"] + s["left over"])
        compare(text, f"LIST {i}", s["list"] + ["by symmetry"] + s["by symmetry"] + ["count"] + s["count"])
    # numbers said in the text
    flat = " ".join(text.split())
    small = [c.index for c in cfgs if c.r <= 9]
    need(small == [1, 2, 3, 4, 5, 6, 7, 8, 12, 24, 25, 26, 27, 38, 324] and all(cfgs[i - 1].r == 10 for i in (9, 10, 11)),
         "draft", f"ring size at most 9: {small}")
    need(set(small) - {1, 2, 5, 8, 12, 26} == set(SMALL), "draft", "the nine of small ring size")
    results = [i for i in found if i not in CANDIDATES]
    below = [i for i in sorted(results) if found[i]["by_word"] <= LIMIT]
    above = {i: found[i]["by_word"] for i in small if i in results and found[i]["by_word"] > LIMIT}
    kinds = [k for f in found.values() for k in f["kinds"]]
    lemmas = read_parts((FOLDER / "parts.txt").read_text(encoding="utf-8"))
    listed = lambda numbers: ", ".join(map(str, numbers[:-1])) + f" and {numbers[-1]}"
    need(found[236]["left"] == found[390]["left"], "draft", "236 and 390")
    say = [
        f"proofs of {len(results)} configurations",
        f"RSST's list has {len(small)} configurations of ring size at most 9: 1 to 8, 12, 24 to 27, 38 and 324.",
        f"and nine more are here: {listed(sorted(SMALL))}.",
        f"with the added edge 2–4 leaves {found[236]['left']}.",
        *(f"*Merge* {braces(proofs[i].merge).replace('}, {', '} and {')}; *added edge{'s' * (len(proofs[i].edges) > 1)}* "
          + " and ".join(f"{x}–{y}" for x, y in proofs[i].edges) + "." for i in PRINTED),
        f"only those of {', '.join(map(str, below[:-1]))} and {below[-1]} have at most {LIMIT}",
        "Counted word by word, " + ", ".join(map(str, list(above)[:-1])) + f" and {list(above)[-1]} are above {LIMIT} as "
        f"well ({', '.join(map(str, list(above.values())[:-1]))} and {list(above.values())[-1]})",
        f"{len(lemmas)} lemmas for {len({x.shape for x in lemmas.values()})} shapes, "
        f"{sum(x.lines for x in lemmas.values())} lines",
        f"{sum(f['tests_b'] for f in found.values())} tests for (b)",
        f"{len(kinds)} families in the lists of the configurations: {kinds.count('window')} windows, "
        f"{kinds.count('fan')} fans and {kinds.count('tail family')} tail families",
        EXAMPLE,
    ]
    for x in say:
        need(x in flat, "draft", f"the draft does not say: {x}")
    for i in CANDIDATES:
        need(f"**{i}** ({found[i]['total']}, word by word {found[i]['by_word']})" in flat, "draft",
             f"section 6 on {i}")
    for name in re.findall(r"`(src/\w+\.py|results/[\w/.-]+)`", text):
        need("NNN" in name or (FOLDER.parent.parent / name).exists(), "draft", f"{name} does not exist")
    print("draft: tables, lemmas on parts, the lists of 3 and 4 and the numbers named: as in the files or as computed")
