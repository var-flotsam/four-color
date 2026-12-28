"""Check the finite steps of the draft L021b (notes/draft-L021b-foundation-for-lists.md): the lists of L012, L015 and L018, the case
tables of L014 and the lists of L023 (ring size 12, results/case_steps_12, and the four of its section 11, results/case_steps_second)
rest on L021 and L021b.

Usage:
  python -m src.check_foundation_lists [part ...]     under a minute; without a name all parts in this order:

  lists      (K1) to (K5) for the 633 free completions, and each is a shape; all 125 files of L012, L014, L015 and L018 with a complete list or
             case table, then the 19 of L023, then the 4 of its section 11: the rows of paths, the conditions of Lemma 7, the smallest sets J of Lemma 8, and every
             line and every allowed word by Lemmas 10 and 11
  real       Lemmas 7, 8 and 9 on 480 random triangulations in which these configurations appear, on 144 for L023 and on 48 for its section 11 (tests, not proofs)
  passages   section 5: every quotation stands in the draft named, and no paragraph that names an old base is missing
  credit     the paragraph "Prior work": members of families of the outside repository, from notes/outside-families.md
  text       the tables of the draft between the marks BEGIN and END, and the numbers in it; in L023 the tables SETS and SETS SECOND and the
             numbers of this program

The three groups are counted apart, so L021b and sections 1 to 10 of L023 keep their numbers. Exit code 0 only if all is right. The tools are in src/foundation_lists.py. Only the generator of triangulations and the reader of the
note are taken from src/foundation.py and src/check_foundation.py. The prose of the draft is read by no program, and Lemmas 7 to 12 are
hand proofs.
"""
from __future__ import annotations

import random
import re
import sys
import time
from collections import Counter
from itertools import combinations

from src import foundation as F
from src import foundation_lists as T
from src.check_foundation import NOTE, marked, read_table
from src.foundation import REPO, Refused, need

RES = REPO / "results"
TEXT = REPO / "notes" / "draft-L021b-foundation-for-lists.md"
LIMIT = 60
# folder of results/, name of its library
FOLDERS = (("added_edges", "added"), ("case_steps", "steps10"), ("case_steps_11", "ring11"), ("case_steps_11/near", "near"),
           ("case_steps_11/steps", "steps11"))
# the files of L023, counted apart; a further folder of lists of ring size 12 belongs here
FOLDERS_12 = (("case_steps_12", "ring12"), ("case_steps_12/near", "near12"))
# the four files of L023, section 11, with rings of size 10, 11 and 12, counted apart again
FOLDERS_SECOND = (("case_steps_second", "second"),)
TEXT_12 = REPO / "notes" / "draft-L023-ring-12.md"
DRAFT = {"added_edges": "L012", "case_steps": "L015", "case_steps_11": "L018", "case_steps_11/near": "L018",
         "case_steps_11/steps": "L018", "case_tables": "L014", "case_steps_12": "L023", "case_steps_12/near": "L023",
         "case_steps_second": "L023"}
DRAFTS = ("L012", "L014", "L015", "L018")
FOUND: dict = {}                    # what the parts compute for the draft; part_text compares


# ------------------------------------------------------------------------------------------------ the files of the lists
def libraries():
    out = {}
    for d, k in FOLDERS + FOLDERS_12 + FOLDERS_SECOND:
        out[k] = T.read_library((RES / d / "parts.txt").read_text(encoding="utf-8"))[0]
    out["L013"] = T.read_library((RES / "added_edges/L013-parts.txt").read_text(encoding="utf-8"), out["added"])[0]
    return out


def files():
    for d, k in FOLDERS:
        for f in sorted((RES / d).glob("*.txt")):
            if "parts" not in f.name and f.name != "catalogue.txt":
                yield d, ("L013" if f.name.startswith("L013") else k), f
    for f in sorted((RES / "case_tables").glob("*.txt")):
        yield "case_tables", None, f


def files_12(folders=FOLDERS_12):
    for d, k in folders:
        for f in sorted((RES / d).glob("configuration-*.txt")):
            yield d, k, f


def printed_list_count(d, text):
    """The number that the file prints for the column List (copied, not counted again)."""
    if d == "case_tables":
        return int(re.search(r"^as in L012, list: (\d+)$", text, re.M)[1])
    if d == "case_steps":
        return int(re.search(r"^List: .*: (\d+)$", text, re.M)[1])
    return int(re.search(r"^count\n.*: (\d+)$", text, re.M)[1])


def reducer_of(text):
    sec, now = {"head": []}, "head"
    for line in text.splitlines():
        if line in ("neighbours", "paths", "condition (b)", "words", "colourings", "sides", "two sides", "left over", "steps", "list") \
                or line.startswith("words that extend"):
            now = line
            sec[now] = []
        elif not line.startswith("#"):
            sec[now].append(line)
    number, r, merge, edges = T.header(sec)
    ends = {}
    for line in sec.get("condition (b)", []):
        m = re.fullmatch(r"(\d+)-(\d+) and \{(.*)\}: (\d+)", line)
        need(m, f"format: {line}")
        key = ((int(m[1]), int(m[2])), frozenset(map(int, m[3].split(", "))))
        need(key not in ends, f"twice: {line}")
        ends[key] = int(m[4])
    return number, merge, edges, sec["paths"], ends


def read_file(d, k, text, c, libs):
    return T.check_table(text, c) if d == "case_tables" else T.check_file(text, c, libs[k])


def extra_rows(c, merge, J, rows):
    """Pairs that the second way (Lemma 8) asks for and no printed row has; neighbours on the ring left out."""
    out = []
    for a, b in combinations(J, 2):
        for u in a:
            for w in b:
                p = (min(u, w), max(u, w))
                if w not in c.nb[u] and (p, "different") not in rows:
                    out.append(p)
    return sorted(set(out))


def check_links(c):
    """Two neighbours of a vertex of K are adjacent exactly if they follow each other in its list. So a symmetry in the sense
    of L014 (it keeps adjacency and the ring) carries lists to lists, that is, it is a placing (corollary in section 3)."""
    for x in c.K:
        row = c.rot[x]
        for i, j in combinations(range(len(row)), 2):
            need((row[j] in c.nb[row[i]]) == (j - i in (1, len(row) - 1)), f"{c.number}: {row[i]} and {row[j]} at {x}")


def printed_symmetries(text):
    """What a case table (L014) or a section "symmetry" (L015) lists, and all readings of the case tables."""
    out = [y for x in re.findall(r"^symmetries (.*)$", text, re.M) for y in re.findall(r"\(([\d ]+)\)", x)]
    m = re.search(r"^symmetry\n((?:[\d ]+\n)+)", text, re.M)
    out += m[1].splitlines() if m else []
    out += re.findall(r"^(?:extend|step \d+), read ([\d ]+):", text, re.M)
    return [tuple(map(int, x.split())) for x in out]


def show(b):
    return "{" + ", ".join(map(str, b)) + "}"


def survey(C, libs, some):
    """All files of one group: every row of paths, the conditions of Lemma 7, the sets J of Lemma 8, every line, every allowed word."""
    table, total, parts, twice, used = [], Counter(), set(), set(), Counter()
    have, none, other, turns = {}, [], [], set()
    for d, k, f in some:
        text = f.read_text(encoding="utf-8")
        number, merge, edges, paths, ends = reducer_of(text)
        c, name = C[number], f"{d}/{f.name}"
        try:
            rows = T.read_rows(c, paths)
            tests = T.check_reducer(c, merge, edges, rows, ends)
            book, words = read_file(d, k, text, c, libs)
        except Refused as e:
            raise Refused(f"{name}: {e}") from e
        for t in printed_symmetries(text):
            need(t in T.completion(c).symmetries(), f"{name}: {t} is no placing")
            turns.add((name, t))
        n = printed_list_count(d, text)
        J = T.find_sets(c, merge, edges)
        if J:
            T.check_sets(c, merge, edges, J)
        else:
            none.append((number, name, n))
        more = extra_rows(c, merge, J, rows) if J else []
        total.update({"files": 1, "rows": len(rows), "case steps": book.cases, "sets J": bool(J), "asks for more": bool(more)})
        if n > LIMIT or d == "case_tables":
            continue
        if f.name.startswith("L013"):
            other.append((f.name, n, len(rows), words, {show(b): x for b, x in (J or {}).items()}, more))
            continue
        need(not more, f"{name}: Lemma 8 asks for pairs without a row: {more}")
        total.update({"short": 1, "short rows": len(rows), "tests": tests, "words": words, "short case steps": book.cases})
        used.update(book.used)
        for p in book.parts:
            parts.add((number, *p))
            if len(set(p[1])) < len(p[1]):
                twice.add((number, *p))
        have.setdefault(number, []).append((n, DRAFT[d]))
        key = (number, merge, tuple(sorted(tuple(sorted(e)) for e in edges)))
        same = [x for x in table if x[0] == key]
        if same:
            same[0][2].append(f"{DRAFT[d]} {n}")
        else:
            table.append((key, J, [f"{DRAFT[d]} {n}"]))
    own = {(number, frozenset(p)) for number, p, _ in parts}
    print("uses of the rules in the lists within the limit:", dict(used))
    print(f"Rule P in them: {len(own)} different parts (configuration and set of vertices), {len(parts)} if a part counts again for each order in "
          f"which its ring is read; a ring that names a vertex twice: {len(twice)}")
    print("no sets J for Lemma 8:", none)
    return {"table": sorted(table, key=lambda x: x[0]), "total": total, "parts": parts, "own": own, "have": have, "none": none, "other": other,
            "turns": turns}


def sets_table(table):
    lines = ["| Configuration | Merge; added edges | Lists (draft, List) | Sets J of Lemma 8 |", "|---|---|---|---|"]
    for (number, merge, edges), J, where in table:
        red = ", ".join(map(show, merge)) + "; " + (", ".join(f"{x}–{y}" for x, y in edges) or "none")
        sets = "**none exist**" if J is None else "; ".join(
            (show(b) if len(b) > 1 else str(b[0])) + ": " + ", ".join(map(str, x)) for b, x in J.items())
        lines.append(f"| {number} | {red} | {', '.join(where)} | {sets} |")
    return "\n".join(lines)


def part_lists(C):
    for c in C.values():
        T.check_completion(c)
        T.completion(c).check()
        check_links(c)
    libs = libraries()
    print("free completions: (K1) to (K5), and each is a shape:", len(C))
    print("in all of them two neighbours of a vertex of K are adjacent only if they follow each other in its list")
    print("lemmas on parts, all lines:", {k: len(v) for k, v in libs.items()})
    # column D of the overview
    over = (REPO / "notes" / "overview-of-proofs.md").read_text(encoding="utf-8")
    listed = {int(m[1]): (int(m[2]), m[3]) for m in
              re.finditer(r"^\| (\d+) \| \d+ \| [A-E] \|[^|]*\|[^|]*\| \*\*(\d+)\*\* \((L\d+)\) \|", over, re.M)}
    x = survey(C, libs, files())
    total, have, other, turns, table = (x[k] for k in ("total", "have", "other", "turns", "table"))
    print(f"files with a complete list, every line and every allowed word: {total['files']} with {total['rows']} rows of paths")
    print(f"of these with at most {LIMIT} by List in L012, L015, L018: {total['short']} files, {len(have)} configurations, "
          f"{total['short rows']} rows, {total['tests']} tests for two unmerged ends, {total['words']} allowed words")
    print(f"a list of L013 with at most {LIMIT}, not counted above (file, List, rows, allowed words, sets J, pairs to add):", other)
    need([y[:2] for y in other] == [("L013-567.txt", 60)] and other[0][4] and not other[0][5], "lists of L013 within the limit")
    print(f"printed symmetries of the case tables and of the sections 'symmetry', all placings: {len(turns)} in {len({a for a, _ in turns})} files")
    FOUND["SETS"] = sets_table(table)
    FOUND["configurations"] = sorted(have)
    FOUND["numbers"] = [f"all {total['files']} files", f"All {total['rows']} rows", f"are {total['short']} files for the {len(have)} configurations",
                        f"{total['short rows']} rows", f"{total['tests']} tests for two unmerged ends", f"{total['words']} allowed words",
                        f"{len(x['own'])} different parts", f"({len(x['parts'])} if a part counts again", f"The {len(turns)} printed symmetries",
                        f"({len({a for a, _ in turns})} files)",
                        "The unmerged carriers are " + ", ".join(f"{b[0]} in {k[0]}" for k, J, _ in table for b in J or () if len(b) == 1) + ".",
                        *(f"For {i} the other list ({where[0].split()[1]} by List) has sets J" for i in {y[0] for y in x["none"] if y[2] <= LIMIT}
                          for k, J, where in table if k[0] == i and J)]
    print("-- the files of L023")
    y = survey(C, libs, files_12())
    total, new = y["total"], y["have"]
    need(total["sets J"] == total["files"] and not total["asks for more"] and not y["turns"] and not y["other"], "L023: the sets J")
    print(f"files, every line and every allowed word: {total['files']} with {total['rows']} rows of paths and {total['case steps']} case steps in a list; "
          f"with at most {LIMIT} by List: {total['short']} files, {len(new)} configurations, {total['short rows']} rows, {total['tests']} tests for two "
          f"unmerged ends, {total['words']} allowed words, {total['short case steps']} case steps")
    FOUND["SETS 12"] = sets_table(y["table"])
    FOUND["numbers 12"] = [f"all {total['files']} files", f"{total['rows']} rows of paths", f"{total['short']} files with at most {LIMIT} by List",
                           f"{total['short rows']} rows", f"{total['tests']} tests for two unmerged ends", f"{total['words']} allowed words",
                           f"{len(y['own'])} different parts", f"{total['short case steps']} case steps"]
    print("-- the files of L023, section 11")
    z = survey(C, libs, files_12(FOLDERS_SECOND))
    total, second = z["total"], z["have"]
    need(total["sets J"] == total["files"] == total["short"] and not total["asks for more"] and not z["turns"] and not z["other"],
         "L023, section 11: the sets J")
    print(f"files, every line and every allowed word: {total['files']}, all with at most {LIMIT} by List, {total['rows']} rows, {total['tests']} tests for "
          f"two unmerged ends, {total['words']} allowed words, {total['case steps']} case steps in a list")
    FOUND["table SECOND"] = sets_table(z["table"])
    FOUND["numbers SECOND"] = [f"the {total['files']} files of this section", f"{total['rows']} rows", f"{total['tests']} tests for two unmerged ends",
                               f"{total['words']} allowed words", f"{len(z['own'])} different parts"]
    # the groups against the overview
    both = {i: have.get(i, []) + new.get(i, []) + second.get(i, []) for i in {*have, *new, *second}}
    need(set(both) == set(listed), f"the configurations of column D of the overview and of the files: {sorted(set(both) ^ set(listed))}")
    for number, z in listed.items():
        need(min(both[number])[0] == z[0] and z in both[number], f"the overview and the files differ for {number}")
    print(f"column D of the overview: the same {len(listed)} configurations with the same numbers")


# ------------------------------------------------------------------------------------------------ real: tests on triangulations
N: Counter = Counter()


def turned(a, b):
    """b is a, read from some place, in the same direction."""
    return len(a) == len(b) and any(a[i:] + a[:i] == b for i in range(len(a)))


def test_place(S, s, ell, part, rng):
    """Lemma 9 for the part of K in this triangulation (positions may share an image)."""
    try:
        ring = [y for y, _ in T.walk_around(S, part)]
    except Refused:                                     # two walks around it: no shape
        return
    if len(ring) < 3:
        return
    shape, mu = T.own_shape(S, part, ring)
    lam = {x: (int(v) if type(v) is str else ell[v]) for x, v in mu.items()}
    ways = [(turned([lam[y] for y in shape.rows[x]], s.around(lam[x])),
             turned([lam[y] for y in shape.rows[x]][::-1], s.around(lam[x]))) for x in shape.L]
    need(all(w[0] for w in ways) or all(w[1] for w in ways), "a placing: lists")
    inside = {lam[x] for x in shape.L}
    H = {v: s.nb[v] - inside for v in s.nb if v not in inside}
    q = shape.q
    im = [lam[i] for i in range(1, q + 1)]
    need(all(im[i] in H and im[i - 1] in H[im[i]] for i in range(q)), "neighbours on the ring")
    N["parts placed"] += 1
    N["parts with a shared image"] += len(set(im)) < q
    f = F.random_colouring(H, H, rng)
    if not f:
        return
    w = "".join(f[x] for x in im)
    N["colourings"] += 1
    for first in ("ab", "ac", "ad"):
        # classes
        chain = {}
        for v in H:
            if v not in chain:
                todo = [v]
                while todo:
                    x = todo.pop()
                    if x not in chain:
                        chain[x] = v
                        todo += [y for y in H[x] if (f[y] in first) == (f[x] in first)]
        cl = [chain[x] for x in im]
        for i, j, k, l in combinations(range(q), 4):
            need(not (cl[i] == cl[k] and cl[j] == cl[l] and cl[i] != cl[j]), "two classes cross")
        # some pattern has blocks that are unions of classes; the swap of a union of them is shown by a colouring
        fine = [b for b in T.blocks(w, first) if all(not (x & {i + 1 for i in range(q) if cl[i] == z}) or
                                                     {i + 1 for i in range(q) if cl[i] == z} <= x for x in b for z in set(cl))]
        need(fine, "no pattern")
        b = rng.choice(fine)
        U = frozenset().union(*(x for x in b if rng.random() < .5))
        o = dict(zip("abcd", T.swap("abcd", first, frozenset((1, 2, 3, 4)))))
        g = {v: o[x] if any(chain[v] == cl[i - 1] for i in U) else x for v, x in f.items()}
        need(all(g[v] != g[y] for v in H for y in H[v]), "the swap is no colouring")
        need("".join(g[x] for x in im) == T.swap(w, first, U), "the swap shows another word")
        N["swaps"] += 1


def shrink(s, c):
    """K shrunk to one vertex h, as in the proof of Lemma 7: the other ends around h."""
    d = F.Drawing(s)
    inside, tree = set(c.K), set()
    seen, todo = {c.K[0]}, [c.K[0]]
    while todo:
        x = todo.pop()
        for y in c.rot[x]:
            if y > c.r and y not in seen:
                seen.add(y)
                todo.append(y)
                tree.add(frozenset((x, y)))
    for e in [e for e in d.end if e % 2 == 0]:
        ends = {d.end[e], d.end[e ^ 1]}
        if ends <= inside and frozenset(ends) not in tree:
            d.delete_edge(e)
    for e in [e for e in d.end if e % 2 == 0]:
        if e in d.end and {d.end[e], d.end[e ^ 1]} <= inside:
            d.contract(e)
    h = [v for v in d.rot if v in inside]
    need(len(h) == 1 and d.euler() == 0, "K shrunk")
    return d, h[0]


def loops_after(edges):
    """Contract, one after the other, all edges at the vertices w that are no loop at that moment; count the loops left."""
    at = {v: v for e in edges for v in e}
    left = list(edges)
    for e in edges:
        if str(e[0]).startswith("w") and at[e[0]] != at[e[1]]:
            left.remove(e)
            a, b = at[e[0]], at[e[1]]
            at = {v: b if x == a else x for v, x in at.items()}
    return sum(at[u] == at[v] for u, v in left)


def im_name(H, star):
    return [next((f"b{i}" for i, x in enumerate(star) if v in x), v) for v in H]


def test_hole(c, s, ell, merge, edges):
    """Lemma 7: the order at h; then the new drawing, contracted. The conditions are those on the images themselves."""
    d, h = shrink(s, c)
    around = [d.end[e ^ 1] for e in d.rot[h]]
    want = [ell[i] for i in range(1, c.r + 1) for _ in range(sum(y > c.r for y in c.rot[i]))]
    need(turned(want, around) or turned(want[::-1], around), "the order of the edges at h")
    N["orders at h"] += 1
    im = [{ell[i] for i in b} for b in merge]
    H = {v: s.nb[v] - set(c.K) for v in s.nb if v not in c.K}
    ok = all(w not in H[u] for x in im for u in x for w in x) and all(not x & y for x, y in combinations(im, 2))
    ok = ok and all(ell[x] != ell[y] and not any({ell[x], ell[y]} <= z for z in im) for x, y in edges)
    if not ok:
        return None
    # step 3 as it is written: at w several edges may go to one vertex; keep one, then contract the star
    star = [[ell[i] for i in b] for b in merge]
    N["blocks with a shared image"] += sum(len(set(x)) < len(x) for x in star)
    N["merges with such a block"] += any(len(set(x)) < len(x) for x in star)
    old = [(u, v) for u in H for v in H[u] if str(u) < str(v)] + [(ell[x], ell[y]) for x, y in edges]
    every = old + [(f"w{i}", v) for i, x in enumerate(star) for v in x]
    kept = old + [(f"w{i}", v) for i, x in enumerate(star) for v in sorted(set(x))]
    need(loops_after(every) == sum(len(x) - len(set(x)) for x in star), "loops if no edge at w is deleted")
    need(loops_after(kept) == 0, "a loop although one edge is kept")
    need(len(old) <= sum(len(s.nb[v]) for v in s.nb) // 2 and len(set(im_name(H, star))) < len(s.nb), "vertices and edges")
    name = {v: next((f"b{i}" for i, x in enumerate(im) if v in x), v) for v in H}
    new = {frozenset((name[u], name[v])) for u in H for v in H[u]} | {frozenset((name[ell[x]], name[ell[y]])) for x, y in edges}
    need(all(len(e) == 2 for e in new), "a loop")
    m = len(set(name.values()))
    need(m < 3 or len(new) <= 3 * m - 6, "too many edges for a planar graph")
    N["merges in the hole"] += 1
    return name


def test_sets(c, s, ell, merge, edges, J):
    """Lemma 8: the contraction, followed on the drawing."""
    M = {b: set(x) | {ell[i] for i in b} for b, x in J.items()}
    if any(M[a] & M[b] for a, b in combinations(M, 2)):
        return
    if any(w in s.nb[u] for b in merge for u, w in combinations({ell[i] for i in b}, 2)):
        return
    d = F.Drawing(s)
    for v in c.K:
        if not any(v in x for x in J.values()):
            d.delete_vertex(v)
    at = {}
    for b, m in M.items():
        first = min(J[b])
        seen, todo, tree = {first}, [first], set()
        while todo:
            x = todo.pop(0)
            for y in sorted(s.nb[x], key=str):
                if y in m and y not in seen and (x in J[b] or y in J[b]):
                    seen.add(y)
                    todo.append(y)
                    tree.add(frozenset((x, y)))
        need(seen == m, "the tree does not reach all")
        darts = [e for e in d.end if e % 2 == 0 and {d.end[e], d.end[e ^ 1]} <= m]
        for e in darts:
            if frozenset((d.end[e], d.end[e ^ 1])) not in tree:
                need({d.end[e], d.end[e ^ 1]} & set(J[b]), "an edge of H inside a block")
                d.delete_edge(e)
        for e in darts:
            if e in d.end:
                last = d.contract(e)
        for v in m:
            at[v] = last
    need(d.euler() == 0 and not d.loops(), "contraction: a loop, or no plane drawing")
    pairs = {frozenset((d.end[e], d.end[e ^ 1])) for e in d.end}
    for x, y in edges:
        u, w = at.get(ell[x], ell[x]), at.get(ell[y], ell[y])
        if any(ell[i] == ell[j] for i in T.block_of(merge, x) for j in T.block_of(merge, y)):
            continue
        need(frozenset((u, w)) in pairs, f"added edge {x}-{y} is not there")
    N["contractions with sets J"] += 1


def tests_on_triangulations(C, some):
    D, rng, seen = F.read_data(), random.Random(3), set()
    N.clear()
    for d, _, f in some:
        text = f.read_text(encoding="utf-8")
        number, merge, edges, _, _ = reducer_of(text)
        if (number, merge, edges) in seen or printed_list_count(d, text) > LIMIT:
            continue
        seen.add((number, merge, edges))
        c, S = C[number], T.completion(C[number])
        names = {str(x): [str(y) for y in c.nb[x] if y > c.r] for x in c.K}
        J = T.find_sets(c, merge, edges)
        for t in range(12):
            block = F.random_identification(D[number], rng) if t % 3 else {i: i for i in range(1, c.r + 1)}
            s, ell = F.close_up(D[number], block, rng)
            N["triangulations"] += 1
            N["with a shared image"] += len(set(ell.values())) < c.r
            test_hole(c, s, ell, merge, edges)
            if J:
                test_sets(c, s, ell, merge, edges, J)
            for _ in range(6):
                part = [rng.choice(S.L)]
                for _ in range(rng.randrange(len(S.L) - 1)):
                    part.append(rng.choice(sorted({y for x in part for y in names[x]} - set(part)) or [part[0]]))
                test_place(S, s, ell, sorted(set(part), key=int), rng)
            test_place(S, s, ell, list(S.L), rng)
    print(", ".join(f"{k}: {v}" for k, v in N.items()))
    need(all(N[k] for k in ("orders at h", "blocks with a shared image", "merges in the hole", "contractions with sets J",
                          "parts with a shared image")), "a kind of test did not occur")


def part_real(C):
    tests_on_triangulations(C, files_12())
    FOUND["real 12"] = [f"on {N['triangulations']} random triangulations", f"{N['with a shared image']} of them with ring vertices that share an image"]
    tests_on_triangulations(C, files_12(FOLDERS_SECOND))
    FOUND["real SECOND"] = [f"on {N['triangulations']} random triangulations", f"{N['with a shared image']} of them with ring vertices that share an image"]
    tests_on_triangulations(C, files())
    FOUND["real"] = [f"on {N['triangulations']} random triangulations", f"{N['with a shared image']} of them with ring vertices that share an image",
                     f"for {N['parts placed']} placed parts, {N['parts with a shared image']} of them with a shared image",
                     f"in the {N['merges in the hole']} cases in which the images satisfy the conditions",
                     f"In {N['merges with such a block']} of them two ring vertices of a block share an image"]


# ------------------------------------------------------------------------------------------------ passages: section 5 of the draft
NAMES = r"L004|L007|L008|\(3\.3\)|Lemma 1 of (?:the \*\*draft\*\* \[)?L012|L012\S* its Lemma 1|L012\S* Lemma 1"


def names_of(d):
    """In L012 (∗) is the statement on planar graphs; in L014 the same sign is a condition on walks."""
    return NAMES + (r"|\(∗\)" if d == "L012" else "")


def flat(t):
    return re.sub(r"\s+", " ", t)


def paragraphs(draft):
    """Paragraphs and items of the draft before its record; a line of a table is one paragraph."""
    found = list((REPO / "notes").glob(f"draft-{draft}-*.md"))
    need(len(found) == 1, f"{draft}: the file")
    t = re.split(r"^## (?:10\. )?Record$", found[0].read_text(encoding="utf-8"), flags=re.M)
    need(len(t) == 2, f"{draft}: the record")
    out = []
    for x in re.split(r"\n\s*\n|\n(?=- )|\n(?=\|)|\n(?=<!--)", t[0]):
        x = flat(re.sub(r"^> ?", "", x, flags=re.M)).strip()
        if x:
            out.append(x)
    return out


def quotations(text):
    """draft -> kind -> quotations in the second column of the tables CHANGE and STAY"""
    out = {d: {"change": [], "stay": []} for d in DRAFTS}
    for kind in ("change", "stay"):
        rows = marked(text, kind.upper()).splitlines()
        need(len(rows) > 2 and all(re.match(r"\| L\d", x) for x in rows[2:]), f"section 5: rows of {kind}")
        for row in rows[2:]:
            d, passage = [x.strip() for x in row.strip("|").split("|")][:2]
            q = re.findall(r'"([^"]+)"', passage)
            need(d in out and q, f"section 5: no quotation: {row}")
            out[d][kind] += q
    return out


def compare_passages(Q, P):
    """Q: quotations; P: draft -> paragraphs.  Every quotation stands in the draft, every paragraph that names an old base is quoted."""
    n = Counter()
    for d in DRAFTS:
        for kind, qs in Q[d].items():
            for q in qs:
                need(any(q in p for p in P[d]), f"{d} does not say: {q}")
                n[kind] += 1
        for p in P[d]:
            if re.search(names_of(d), p):
                n["paragraphs"] += 1
                need(any(q in p for qs in Q[d].values() for q in qs), f"{d}: a paragraph is not named: {p[:300]}")
    return n


def part_passages(_):
    n = compare_passages(quotations(TEXT.read_text(encoding="utf-8")), {d: paragraphs(d) for d in DRAFTS})
    print(f"section 5: {n['change']} quotations of passages that change, {n['stay']} of passages that stay; {n['paragraphs']} paragraphs name one of "
          "the old bases, all are in the tables")


# ------------------------------------------------------------------------------------------------ credit, and the text
def part_credit(_):
    """The members of the families as the note gives them; check_foundation tests that each row there is one family."""
    if "configurations" not in FOUND:
        part_lists(T.configurations())
    table, who = read_table(NOTE.read_text(encoding="utf-8")), FOUND["configurations"]
    need(len(table) == 17, f"credit: {len(table)} families")
    hit = {i: [name for name, (_, row) in table.items() if i in row] for i in who}
    lines = ["| Configuration | Family there |", "|---|---|"] + [f"| {i} | {', '.join(x)} |" for i, x in hit.items() if x]
    lines.append(f"| {', '.join(str(i) for i in who if not hit[i])} | in none of the 17 families of the note |")
    FOUND["CREDIT"] = "\n".join(lines)
    n = sum(map(bool, hit.values()))
    FOUND["credit"] = [f"**{n} of the {len(who)} configurations"]
    print(f"credit: {n} of the {len(who)} configurations are members of families of the note")


def compare_text(text, found):
    for name in ("SETS", "CREDIT", "SETS SECOND"):
        if name in found:
            need(marked(text, name) == found[name], f"text: the table {name}")
    t = flat(text)
    for kind in ("numbers", "real", "credit"):
        for want in found.get(kind, ()):
            need(want in t, f"text: the draft does not say: {want}")
    for x in re.findall(r"\]\(([^)#]+)\)", text):
        need((TEXT.parent / x).exists(), f"text: {x} does not exist")
    for x in re.findall(r"`((?:src|results|notes)/[\w./-]+)`", text):
        need((REPO / x).exists(), f"text: {x} does not exist")


def found_12():
    return {k.removesuffix(" 12"): v for k, v in FOUND.items() if k.endswith(" 12")}


def found_second():
    """The table stands between the marks SETS SECOND, since L023 has a table SETS already."""
    return {"SETS SECOND" if k == "table SECOND" else k.removesuffix(" SECOND"): v for k, v in FOUND.items() if k.endswith(" SECOND")}


def section_second(text):
    """Section 11 of L023: its numbers are looked for there only."""
    parts = re.split(r"^## 11\. .*$", text, flags=re.M)
    need(len(parts) == 2, "text: section 11 of L023")
    return re.split(r"^## ", parts[1], flags=re.M)[0]


def part_text(C):
    for need_of, part in (("SETS", part_lists), ("real", part_real), ("CREDIT", part_credit)):
        if need_of not in FOUND:
            part(C)
    compare_text(TEXT.read_text(encoding="utf-8"), FOUND)
    compare_text(TEXT_12.read_text(encoding="utf-8"), found_12())
    compare_text(section_second(TEXT_12.read_text(encoding="utf-8")), found_second())
    print("text: the tables SETS and CREDIT, the numbers and the names of files agree; in L023 the tables SETS and SETS SECOND and the numbers")


PARTS = {"lists": part_lists, "real": part_real, "passages": part_passages, "credit": part_credit, "text": part_text}


def main(names):
    if any(x not in PARTS for x in names):
        print(__doc__)
        return 2
    start = time.time()
    try:
        C = T.configurations()
        need(len(C) == 633, "data")
        for name in names or PARTS:
            t = time.time()
            print(f"== {name}", flush=True)
            PARTS[name](C)
            print(f"   {time.time() - t:.0f} s", flush=True)
    except Refused as e:
        print("REFUSED:", e)
        return 1
    print(f"all right, {time.time() - start:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
