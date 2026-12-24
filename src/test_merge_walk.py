"""Damage tests and second ways of computing, for src/check_merge_walk.py and its helpers. The draft is L010.

Usage:  python -m src.test_merge_walk        (about half a minute; exit code 0 only if all is right)

1. Every file in results/merge_walk/ and the draft are damaged, one place at a time: each damage must be refused, for
   the reason expected. The changes of one letter are made at every line of every list.
2. The steps of Theorems A to D are damaged: a wrong rule, a wrong swap, a wrong walk must be refused.
3. The helpers (patterns, words, swaps, extension, sides of a path, members of the families) are compared with other
   ways of computing the same.
"""

from __future__ import annotations

import random
import re
import sys
from collections import Counter
from itertools import combinations, permutations, product

from . import merge_walk, merge_walk_families, merge_walk_rules
from .check_merge_walk import (MEMBERS, RESULTS, check_draft, check_list, check_merge, check_proof, draft_file,
                               kinds, member_words, read_folder, read_proof, symmetries)
from .merge_walk import (
    Extension,
    Rejected,
    constant_words,
    divisions,
    forced,
    named_completion,
    need,
    pattern_classes,
    sides_of,
    standard,
    swapped,
    walk_to,
    ways,
)
from .merge_walk_families import member_a, theorem_a, theorem_b, theorem_c, theorem_d
from .merge_walk_rules import common_swaps
from .reducibility import canonical_colorings, extendable_ids
from .rsst_format import parse

SEEN: Counter = Counter()


def refused(run, reasons, what: str) -> None:
    """run() must raise Rejected with one of the reasons."""
    reasons = {reasons} if isinstance(reasons, str) else set(reasons)
    try:
        run()
    except Rejected as err:
        need(err.reason in reasons, "test", f"{what}: refused because of {err}, expected {sorted(reasons)}")
        SEEN[err.reason] += 1
        return
    raise Rejected("test", f"{what}: not refused")


# --------------------------------------------------------------------------
# 1. files and draft
# --------------------------------------------------------------------------

def file_text(p, paths=None, text=None, merge=None) -> str:
    """The file of a proof, written again."""
    merge = p.merge if merge is None else merge
    head = [f"configuration {p.index}", "merge " + " ".join("{" + ", ".join(map(str, b)) + "}" for b in merge), "paths"]
    text = p.text if text is None else text
    return "\n".join(head + (p.paths if paths is None else paths) + (["list"] + text if text else [])) + "\n"


def damage_list(c, p, rng) -> None:
    commons = (lambda w: {x[0] for x in common_swaps(p.index, w)}) if p.index in (349, 350) else None

    def bad(text, reasons, what):
        refused(lambda: check_list(c, p.merge, read_proof(file_text(p, text=text)).entries, commons), reasons,
                f"{p.index}: {what}")

    def with_line(i, line):
        return p.text[:i] + [line] + p.text[i + 1:]

    need(check_list(c, p.merge, read_proof(file_text(p)).entries, commons), "test", "the undamaged list")
    head = 0
    for i, line in enumerate(p.text):
        if line[4:6] != "  ":
            head = i
            # one letter of the word; the split; k; the kind; the mark of a helper
            m = re.match(r"( ?\d+\. )([abcd]+)(.*)", line)
            j = rng.randrange(c.r)
            x = rng.choice([q for q in "abcd" if q != m[2][j]])
            bad(with_line(i, m[1] + m[2][:j] + x + m[2][j + 1:] + m[3]),
                {"word", "k", "swap", "result", "family", "kind", "helper"}, f"{line}: letter {j + 1} is {x}")
            for split in ("ab | cd", "ac | bd", "ad | bc"):
                if split not in line:
                    bad(with_line(i, re.sub(r"a\w \| \w\w", split, line)), {"k", "swap", "result"}, f"{line}: {split}")
            k = int(re.search(r"k = (\d)", line)[1])
            bad(with_line(i, line.replace(f"k = {k}", f"k = {k + 1}")), "k", f"{line}: k")
            e = p.entries[int(m[1].strip(" .")) - 1]        # for small k a family can have two names
            for kind in {"window", "fan", "tail family", "own family"} - kinds(
                e.word, e.split, [x[0] for x in e.lines]
            ):
                if kind != e.kind:
                    bad(
                        with_line(i, re.sub("window|fan|tail family|own family", kind, line)),
                        "kind",
                        f"{line}: {kind}",
                    )
            other = line[:-9] if line.endswith(" (helper)") else line + " (helper)"
            bad(with_line(i, other), "helper", f"{line}: mark of a helper")
            continue
        m = re.fullmatch(r"( +)([\d ]*\d)( +)([abcd]+)  (.*)", line)
        # one letter of the result
        j = rng.randrange(c.r)
        x = rng.choice([q for q in "abcd" if q != m[4][j]])
        bad(with_line(i, f"{m[1]}{m[2]}{m[3]}{m[4][:j]}{x}{m[4][j + 1:]}  {m[5]}"), "result", f"{line}: letter {j + 1}")
        # one position less or one more
        places = m[2].split()
        if len(places) > 1:
            bad(
                with_line(i, f"{m[1]}{' '.join(places[1:])}{m[3]}{m[4]}  {m[5]}"),
                {"swap", "result"},
                f"{line}: position",
            )
        # the reason
        if m[5].startswith("E "):
            j = rng.randrange(2, len(m[5]))
            y = m[5][j]
            for x in "abcd":
                if x != y:
                    new = m[5][:j] + x + m[5][j + 1:]
                    inside = dict(enumerate(new[2:], c.r + 1))
                    if not merge_walk.is_colouring(c, m[4], inside):    # by chance it can be another right colouring
                        bad(with_line(i, line[:-len(m[5])] + new), "colouring", f"{line}: {new}")
            bad(with_line(i, line[:-len(m[5])] + "common swap"), "common swap", f"{line}: common swap")
            bad(with_line(i, line[:-len(m[5])] + "entry 1"), "earlier", f"{line}: entry 1")
        elif m[5].startswith("entry"):
            n = int(m[5].split()[1])
            bad(with_line(i, line.replace(f"entry {n}", f"entry {n + 1}")), "earlier", f"{line}: entry {n + 1}")
            own = int(p.text[head].split(".")[0])
            bad(with_line(i, line.replace(f"entry {n}", f"entry {own}")), "earlier", f"{line}: the entry itself")
            if "(as" not in line:
                bad(with_line(i, line + f" (as {p.text[head].split()[1]})"), "earlier", f"{line}: as")
        else:
            bad(
                with_line(i, line.replace("common swap", "E " + "a" * (c.n - c.r))),
                "colouring",
                f"{line}: a colouring",
            )
        # the line left out: a pattern allows none of the others, or the family has no name any more
        bad(p.text[:i] + p.text[i + 1:], {"family", "swap"}, f"{line}: left out")
    bad([p.text[1]] + p.text, "format", "a line before the first entry")
    bad(p.text + ["      1  abc"], "format", "a line that is no line")


def damage_proof(cfgs, p, check_proof=check_proof) -> None:
    c = cfgs[p.index - 1]
    check = lambda **new: check_proof(c, read_proof(file_text(p, **new)))
    # an entry that nothing refers to is deleted: the list alone is still right, but a word is left over
    starts = [i for i, x in enumerate(p.text) if x[4:6] != "  "] + [len(p.text)]
    if p.entries:
        for n in range(len(p.entries), 0, -1):
            if p.entries[n - 1].helper:
                continue
            if any(x[2].split()[:2] == ["entry", str(n)] for e in p.entries for x in e.lines):
                continue
            text = p.text[:starts[n - 1]]
            for x in p.text[starts[n]:]:
                x = re.sub(r"^ ?(\d+)\.", lambda m: f"{int(m[1]) - 1:>2}.", x)
                text.append(re.sub(r"entry (\d+)", lambda m: f"entry {int(m[1]) - (int(m[1]) > n)}", x))
            refused(lambda: check(text=text), {"left over", "own family", "format"}, f"{p.index}: entry {n} deleted")
    # the paths
    rows = p.paths
    for i, row in enumerate(rows):
        reasons = {"count", "path", "pairs"} if row.startswith("| first") else {"pairs"}
        refused(lambda: check(paths=rows[:i] + rows[i + 1:]), reasons, f"{p.index}: {row} left out")
        if not row.startswith("| first"):
            refused(lambda: check(paths=rows + [row]), "pairs", f"{p.index}: {row} twice")
        cells = [x.strip() for x in row.strip("|").split("|")]
        put = lambda *new: rows[:i] + ["| " + " | ".join(new) + " |"] + rows[i + 1:]
        if "(C1)" in row:
            wrong = next(x for x in range(c.r + 1, c.n + 1) if str(x) != cells[1].split()[-1]
                         and not set(map(int, re.findall(r"\d+", cells[0])[:2])) <= set(c.adj[x]))
            refused(lambda: check(paths=put(cells[0], f"common neighbour {wrong}", "")), "path", f"{p.index}: {row}")
            continue
        path = [int(x) for x in cells[1].split(", ")]
        need(len(path) > 2, "test", row)
        for x in range(c.r + 1, c.n + 1):               # another first inner vertex
            if x not in path and not (path[0] in c.adj[x] and path[2] in c.adj[x]):
                new = ", ".join(map(str, [path[0], x] + path[2:]))
                refused(lambda: check(paths=put(cells[0], new, cells[2])), "path", f"{p.index}: {row}: {new}")
        one, two = cells[2].split("; ")
        refused(
            lambda: check(paths=put(cells[0], cells[1], f"{one}; {one}")), {"path", "count"}, f"{row}: one side twice"
        )
        refused(lambda: check(paths=put(cells[0], cells[1], one)), "format", f"{row}: one side")
        inner = path[1]
        refused(
            lambda: check(paths=put(cells[0], cells[1], f"{inner}; {two}")), {"path", "count"}, f"{row}: on the path"
        )
        if "," in one and "ring" not in one:
            few = one.split(", ")[0]
            refused(lambda: check(paths=put(cells[0], cells[1], f"{few}; {two}")), "count", f"{row}: too few")
    # the merge
    b = p.merge[0]
    refused(lambda: check(merge=(b[1:],) + p.merge[1:] if len(b) > 2 else ((b[0],),) + p.merge[1:]),
            {"pairs", "merge"}, f"{p.index}: a smaller merge")
    refused(lambda: check_merge(c, [(1, 2)]), "merge", "neighbours")
    refused(lambda: check_merge(c, [(1, 4), (3, 6)]), "merge", "crossing")
    refused(lambda: check_merge(c, [(1, 4), (4, 6)]), "merge", "not disjoint")


def damage_draft(proofs, found) -> None:
    text = draft_file().read_text(encoding="utf-8")
    check = lambda new: check_draft(new, proofs, found)
    check(text)

    def bad(old: str, new: str, what: str, start: int = 0) -> None:
        i = text.index(old, start)
        refused(lambda: check(text[:i] + new + text[i + len(old):]), "draft", what)

    for i in RESULTS:
        if not proofs[i].entries:
            continue
        at = text.index(f"<!-- BEGIN LIST {i} -->")
        row = next(x for x in proofs[i].text if " E " in x)
        bad(row, row[:-1] + ("a" if row[-1] != "a" else "b"), f"a letter in the list of {i}", at)
        bad(row + "\n", "", f"a line of the list of {i} deleted", at)
    for i in (24, 27, 48, 350):
        at = text.index(f"<!-- BEGIN PATHS {i} -->")
        bad(proofs[i].paths[0] + "\n", "", f"a row of the paths of {i} deleted", at)
    bad("| 81 | 12 | 12 | 12 | 32 | 17 |", "| 81 | 12 | 12 | 12 | 33 | 17 |", "a number in the table of results")
    flat = re.search(r"for\s+1,\s+8\s+the\s+path\s+1,\s+12,\s+16,\s+8\s+\(counted:\s+13;\s+17\)", text)
    need(flat, "test", "the changed rows of 349")
    old_row = "for 1, 8 the path 1, 18, 20, 8 (counted: 12; ring 10)"
    refused(lambda: check(text[:flat.start()] + old_row + text[flat.end():]), "path", "the old path for 349")


# --------------------------------------------------------------------------
# 2. the steps of the theorems
# --------------------------------------------------------------------------

def damage_theorems() -> None:
    runs = [(theorem_a, (1, 1, 1, 1, 1)), (theorem_a, (1, 2, 1, 1)), (theorem_b, (1, 1, 1)), (theorem_b, (1, 2)),
            (theorem_c, (1, 2, 1, 1)), (theorem_d, (1, 1, 1))]
    module = merge_walk_families

    def with_change(name, new, reasons) -> None:
        old = getattr(module, name)
        for theorem, units in runs:
            theorem(units)
            setattr(module, name, new(old))
            try:
                refused(lambda: theorem(units), reasons, f"{theorem.__name__} {units} with a wrong {name}")
            finally:
                setattr(module, name, old)

    everything = {"colouring", "claim", "block", "swap", "rule", "times", "sets", "arcs", "walk", "theorem", "stretch",
                  "member", "safety", "path", "remark"}
    # a walk that may end in the forbidden colour; labels ignored; the swap not made; the swap with other pairs
    with_change("walk_to", lambda f: lambda start, labels, avoid: f(start, labels, None), everything)
    with_change(
        "walk_to",
        lambda f: lambda start, labels, avoid: f(start, "a" * len(labels), avoid),
        {"colouring"} | everything,
    )
    with_change("swapped", lambda f: lambda word, split, places: word, everything)
    with_change(
        "swapped",
        lambda f: lambda word, split, places: f(word, "ab|cd" if split != "ab|cd" else "ac|bd", places),
        everything,
    )
    with_change("path_shows", lambda f: lambda c, path, kind: f(c, path, kind) and len(path) != 4, "safety")
    with_change("constant_words", lambda f: lambda r, merge: f(r, merge[1:]), everything | {"names"})
    with_change("partition_is_safe", lambda f: lambda c, merge: False, "safety")

    # the letters of the ring in another order, a ring vertex forgotten, a wrong row
    m = member_a((1, 1, 1, 1))
    names = {v: k for k, v in m.at.items()}
    rows = {names[v]: [names[y] for y in m.c.adj[v]] for v in range(m.r + 1, m.c.n + 1)}
    ring = [names[i] for i in range(1, m.r + 1)]
    named_completion(rows, ring)
    refused(lambda: named_completion(rows, ring[1:3] + ring[:1] + ring[3:]), "member", "another order of the ring")
    refused(lambda: named_completion(rows, ring[1:]), "member", "a ring vertex forgotten")
    for v in rows:
        if v != "h":
            row = rows[v]
            i = next(i for i, x in enumerate(row) if x in ring and row[i - 1] in ring)
            wrong = row[:i - 1] + [row[i], row[i - 1]] + row[i + 1:] if i else [row[-1], *row[1:-1], row[0]]
            refused(lambda: named_completion(dict(rows, **{v: wrong}), ring), "member", f"row of {v}")

    # a configuration is not the member with other units, and not with other names
    cfgs = parse()
    for i, (theorem, units, start, text) in list(MEMBERS.items()):
        member_words(cfgs[i - 1], i)
        parts = text.split()
        x = parts.index("x")
        wrong = " ".join(parts[:x + 1] + [parts[x + 2], parts[x + 1]] + parts[x + 3:])
        for new in ((theorem, units, start, wrong), (theorem, units, start + 1, text)):
            MEMBERS[i] = new
            try:
                refused(lambda: member_words(cfgs[i - 1], i), "member", f"{i} {new[1:]}")
            finally:
                MEMBERS[i] = (theorem, units, start, text)

    # the words of 344's own families: another word makes the case distinction fail
    old = merge_walk_rules.FAMILY_1
    merge_walk_rules.FAMILY_1 = ("ababababab", "ab|cd", old[2])
    try:
        refused(merge_walk_rules.own_families, "own family", "another split")
    finally:
        merge_walk_rules.FAMILY_1 = old


# --------------------------------------------------------------------------
# 3. other ways of computing the same
# --------------------------------------------------------------------------

def second_ways(rng) -> None:
    cfgs = parse()
    n = 0
    for c in cfgs[:60:4]:
        if c.r > 10:
            continue
        # extension, by the depth-first search of src/reducibility.py
        names = ["".join("abcd"[x] for x in w) for w in canonical_colorings(c.r)]
        yes = {names[i] for i in extendable_ids(c.n, c.r, c.adj)}
        e = Extension(c)
        for w in rng.sample(names, min(len(names), 150)):
            need(e(w) == (w in yes), "test", f"extension of {w} to {c.index}")
            n += 1
        # constant words
        for merge in ([(1, 3)], [(1, 4), (5, 7)] if c.r > 7 else [(2, 4)]):
            some = {w for w in names if all(len({w[x - 1] for x in b}) == 1 for b in merge)}
            words = constant_words(c.r, merge)
            need(set(words) == some and len(words) == len(some), "test", "constant words")
        # sides of a path over one vertex: the regions of the disc without the path, by joining edges until nothing
        # changes
        for v in range(c.r + 1, c.n + 1):
            for u, w in combinations(sorted(y for y in c.adj[v] if y <= c.r), 2):
                left = set(range(1, c.n + 1)) - {u, v, w}
                of = {x: x for x in left}
                change = True
                while change:
                    change = False
                    for x in left:
                        for y in c.adj[x]:
                            if y in left and of[x] < of[y]:
                                of[y] = of[x]
                                change = True
                between = {i for i in range(1, c.r + 1) if u < i < w}
                first = {x for x in left if of[x] in {of[i] for i in between}}
                need([first, left - first] == sides_of(c, (u, v, w)), "test", f"sides of {u}, {v}, {w} in {c.index}")
    print(f"extension: {n} words compared with src/reducibility.py; constant words; sides of paths")

    # divisions: by looking at all ways to number the arcs
    for k in range(1, 5):
        some = set()
        for code in product(range(2 * k), repeat=2 * k):
            if any(code[i] > max(code[:i], default=-1) + 1 for i in range(2 * k)):
                continue
            classes = {}
            for a, x in enumerate(code):
                classes.setdefault(x, []).append(a)
            if all(len({a % 2 for a in cl}) == 1 for cl in classes.values()) and not any(
                    code[a] == code[x] != code[b] == code[y] for a, b, x, y in combinations(range(2 * k), 4)):
                some.add(tuple(sorted(map(tuple, classes.values()))))
        need(some == set(divisions(k)) and len(some) == (0, 1, 3, 12, 55)[k], "test", f"divisions for k = {k}")
    # walks: by looking at all sequences
    for m in range(1, 6):
        for labels in map("".join, product("bcd", repeat=m)):
            for s in "bcd":
                some = {s + "".join(t) for t in product("bcd", repeat=m)
                        if all(x != y for x, y in zip(labels, t)) and all(x != y for x, y in zip(s + "".join(t), t))}
                f = forced(s, labels)
                need((f is not None) == (len(some) == 1) and (f is None or f in some), "test", "forced walk")
                for z in "bcd":
                    w = walk_to(s, labels, z)
                    need(
                        w in some and w[-1] != z if w else all(x[-1] == z for x in some),
                        "test",
                        "walk with another end",
                    )
    # swaps of unions of blocks give colourings; a swap and the swap at the other blocks are the same up to renaming
    for _ in range(300):
        r = rng.randrange(6, 13)
        w = "a"
        while len(w) < r or w[-1] == w[0]:
            w = w[:-1] if len(w) >= r else w
            w += rng.choice([x for x in "abcd" if x != w[-1]])
        split = rng.choice(("ab|cd", "ac|bd", "ad|bc"))
        for by in (pattern_classes, divisions):
            blocks = rng.choice(ways(w, split, by))
            U = frozenset().union(*(b for b in blocks if rng.random() < 0.5))
            v, z = swapped(w, split, U), swapped(w, split, frozenset(range(1, r + 1)) - U)
            need(all(v[i] != v[i - 1] for i in range(r)) and standard(v) == standard(z), "test", "swap")
    # symmetries of the ring, by trying all rotations and reflections on the adjacencies with a search over K
    for i in (1, 2, 5, 8, 19, 24):
        c = cfgs[i - 1]
        K = range(c.r + 1, c.n + 1)
        some = set()
        for turn in (1, -1):
            for s in range(c.r):
                f = {x: (turn * x + s) % c.r + 1 for x in range(1, c.r + 1)}
                for p in permutations(K) if len(K) < 8 else ():
                    g = f | dict(zip(K, p))
                    if all({g[y] for y in c.adj[x]} == set(c.adj[g[x]]) for x in K):
                        some.add(tuple(f[x] for x in range(1, c.r + 1)))
                        break
        need(len(K) >= 8 or some == set(symmetries(c)), "test", f"symmetries of {i}")
    print("divisions into classes, walks, swaps, symmetries: as computed another way")


def main() -> int:
    rng = random.Random(10)
    try:
        cfgs, proofs = parse(), read_folder()
        found = {i: check_proof(cfgs[i - 1], p) for i, p in proofs.items()}
        for p in proofs.values():
            if p.entries:
                damage_list(cfgs[p.index - 1], p, rng)
            damage_proof(cfgs, p)
        print(f"files: {sum(SEEN.values())} damages, all refused", flush=True)
        before = sum(SEEN.values())
        damage_draft(proofs, found)
        print(f"draft: {sum(SEEN.values()) - before} damages, all refused")
        before = sum(SEEN.values())
        damage_theorems()
        print(f"theorems and members: {sum(SEEN.values()) - before} damages, all refused")
        second_ways(rng)
    except Rejected as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print("ok")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
