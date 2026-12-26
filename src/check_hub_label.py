"""Check the draft L024: a row of fives, when the hub takes the colour that all labels have (case R_L), and lines for blocks of both types.

Usage:
  python -m src.check_hub_label [k]        the steps that need a size are carried out for rows of 2m fives, m from m0 to m0 + k; default 3
  python -m src.check_hub_label show 482   print the file of a member in full, with every front and every result (or `show all`)

The exit code is 0 only if all is right.  What no program checks stands in the draft, section 7.

The draft continues L022, and so does this program: reading, configurations, reducers, the Row Lemma, lines and the crossing test are those of
src/check_more_rows.py, which knows case R_L and lines for both types if a file belongs to L024.  New here are
  short files          Only the lines are stored, without fronts and results ([SHORT] in place of [FRONTS] and [LEMMAS]).  The results are
                       computed when the file is read; each has to extend by the Row Lemma or to lie in an earlier lemma.  A file in the
                       full form is read as well, and its results are compared.
  the draft            everything between the marks BEGIN and END: proofs in words, figures, counts, the table of all 28 statements (the rows
                       with a file; of the others what the draft says in section 7), and the rows of L022 that name a table here.
src/test_hub_label.py does the same on the configurations themselves, in another way.
"""
from __future__ import annotations

import csv
import re
import sys
import textwrap
import time

from src import check_more_rows as C
from src.check_more_rows import ROOT, SETS, SPLITS, Rejected, cells, compare, marked, need

DRAFT = ROOT / "notes" / "draft-L024-hub-takes-the-label.md"
# key: (file, number of the theorem in the draft, members among the 633 by m)
WORDS = {
    "8": ("wheel-666.txt", 1, {1: 8}), "45": ("rim-676.txt", 2, {1: 45}), "349": ("rim-686.txt", 3, {1: 349}),
    "350": ("rim-866-350.txt", 4, {1: 350}), "392": ("rim-866-392.txt", 5, {1: 392})}
LONG = {
    "173": ("long-173.txt", 6, {1: 173}), "174": ("long-174.txt", 7, {1: 174}), "363": ("long-363.txt", 8, {1: 363}),
    "572": ("long-572.txt", 9, {1: 572}), "94": ("long-94.txt", 10, {1: 94}), "220": ("long-220.txt", 11, {1: 220}),
    "130": ("long-130.txt", 12, {1: 130}), "492": ("long-492.txt", 13, {1: 492}), "366": ("long-366.txt", 14, {1: 366}),
    "367": ("long-367.txt", 15, {1: 367}), "78": ("long-78.txt", 16, {0: 78}), "491": ("long-491.txt", 17, {1: 491}),
    "485": ("long-485.txt", 18, {1: 485}), "482": ("long-482.txt", 19, {1: 482})}
FILES = {**WORDS, **LONG}
MANY = 6
SPECIAL = {"any label": "any", "L₁": "L1", "last label": "LM"}


# --------------------------------------------------------------------------
# the short files
# --------------------------------------------------------------------------
def shorten(lemmas: list[dict]) -> str:
    """One row for each lemma: `3. bacdcadada [b d bd] ad|bc: 3 not 5; 4 not r 6` is the front, the sets of labels, the split and the lines.
    An arc is named by its first position, that of r by r; - is the empty set of labels; L1, LM: the first and the last label of the other type"""
    out = []
    for L in lemmas:
        arc = lambda q: SPECIAL[q] if isinstance(q, str) else str(L["arcs"][q][0])
        lines = [" ".join(map(arc, li["swap"])) + (" not " + " ".join(map(arc, li["avoid"])) if li["avoid"] else "") for li in L["lines"]]
        out.append(f"{L['n']}. {L['front']} [{' '.join(O or '-' for O in L['labels'])}] {L['split'].replace(' ∣ ', '|')}: {'; '.join(lines)}")
    return "\n".join(out)


def read_short(text: str) -> list[dict]:
    lemmas, back = [], {v: k for k, v in SPECIAL.items()}
    for ln in text.splitlines():
        m = re.fullmatch(r"(\d+)\. ([abcd]+) \[([bcd -]+)\] (a[bcd])\|([bcd]{2}): (.+)", ln)
        need(m and f"{m[4]} ∣ {m[5]}" in SPLITS, "lemma", ln)
        arcs, labels = C.arcs_with_r(m[2], m[4]), ["" if O == "-" else O for O in m[3].split(" ")]
        at = {str(a[0]): i for i, a in enumerate(arcs)}
        need(labels == C.in_order(set(labels)) and set(labels) <= set(SETS), "sets of labels", ln)
        L = dict(n=int(m[1]), front=m[2], labels=labels, split=f"{m[4]} ∣ {m[5]}", arcs=arcs, lines=[])
        for li in m[6].split("; "):
            swap, _, avoid = li.partition(" not ")
            swap, avoid = swap.split(" "), avoid.split(" ") if avoid else []
            need(all(x in at for x in swap) and all(x in at or x in back for x in avoid), "arc", ln)
            L["lines"].append(dict(swap=[at[x] for x in swap], avoid=[at.get(x, back.get(x)) for x in avoid]))
        lemmas.append(L)
    need(shorten(lemmas) == text, "the short form of the lemmas")
    return lemmas


def in_full(key: str, text: str) -> str:
    """a short file with fronts and results, in the form of the other files"""
    if "\n[SHORT]\n" not in text:
        return text
    head, short = text.split("\n[SHORT]\n")
    lemmas = read_short(short.rstrip("\n"))
    F = C.Family(dict(C.read_file(key, head + "\n[FRONTS]\n\n[LEMMAS]\n", FILES, "L024"), lemmas=lemmas))
    shown = "\n".join(C.show_lemma(F, L, dict(outcomes=0, fronts=0)) for L in lemmas)
    return f"{head}\n[FRONTS]\n{C.show_fronts(F)}\n\n[LEMMAS]\n{shown}\n"


def read_file(key: str, text: str) -> dict:
    return C.read_file(key, in_full(key, text), FILES, "L024")


def stored(key: str) -> str:
    return (C.TABLES / FILES[key][0]).read_text(encoding="utf-8")


def read_tables() -> dict:
    return {k: read_file(k, stored(k)) for k in FILES}


# --------------------------------------------------------------------------
# counts
# --------------------------------------------------------------------------
def new_things(d: dict) -> tuple[int, int]:
    """the lemmas in which case R_L or R_L′ is used, and the lines that swap blocks of both types"""
    used = sum("R_L" in part for part in re.split(r"^\d+\. ", d["sec"]["LEMMAS"], flags=re.M))
    return used, sum(len({q % 2 for q in li["swap"]}) == 2 for L in d["lemmas"] for li in L["lines"])


def show_counts(fams: dict, tallies: dict, found: dict, keys) -> str:
    out = ["| Theorem | File | s | Hub N | Members among the 633 | Lemmas | Lines | with R_L | both types | New fronts | Fronts allowed |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k in keys:
        d, t = fams[k], tallies[k]
        first = d["N0"] + 2 * d["m0"]
        out.append(f"| {FILES[k][1]} | `{FILES[k][0]}` | {d['s']} | {first}, {first + 2}, … | {', '.join(f'{no} (m = {m})' for m, no in found[k].items())} | "
                   f"{t['lemmas']} | {t['lines']} | {t['R_L']} | {t['both']} | {t['fronts']} | {t['allowed']} |")
    if keys is LONG:
        n = [sum(tallies[k][x] for k in keys) for x in ("lemmas", "lines", "R_L", "both", "fronts")]
        out.append(f"| 6 to 19 | {len(keys)} files | | | {len({no for k in keys for no in found[k].values()})} configurations | "
                   + " | ".join(map(str, n)) + " | |")
    return "\n".join(out)


# --------------------------------------------------------------------------
# the draft
# --------------------------------------------------------------------------
LAYOUT = {                                                       # as in src/check_more_rows.py
    "8": {"f₂ₘ": (0, 0), "v": (0, 8), "x": (0, 16), "u": (0, 24), "f₁": (0, 32),
          "r": (4, 4), 1: (4, 8), 2: (4, 12), 3: (4, 16), 4: (4, 20), 5: (4, 24), 6: (4, 28)},
    "45": {"f₂ₘ": (0, 0), "v": (0, 8), "x": (0, 16, 24), "u": (0, 32), "f₁": (0, 40),
           "r": (4, 4), 1: (4, 8), 2: (4, 12), "y": (4, 16), "z": (4, 24), 6: (4, 28), 7: (4, 32), 8: (4, 36),
           3: (8, 12), "w": (8, 20), 5: (8, 28), 4: (12, 16, 24)},
    "349": {"f₂ₘ": (0, 0), "v": (0, 8), "x": (0, 16, 32), "u": (0, 40), "f₁": (0, 48),
            "r": (4, 4), 1: (4, 8), 2: (4, 12), "y": (4, 16), "z": (4, 24), "w": (4, 32), 7: (4, 36), 8: (4, 40), 9: (4, 44),
            3: (8, 16), 4: (8, 20), 5: (8, 28), 6: (8, 32)},
    "350": {"f₂ₘ": (0, 0), "v": (0, 8, 24), "x": (0, 32), "u": (0, 40), "f₁": (0, 48),
            "r": (4, 4), "y": (4, 8), "z": (4, 16), "w": (4, 24), 5: (4, 28), 6: (4, 32), 7: (4, 36), 8: (4, 40), 9: (4, 44),
            1: (8, 8), 2: (8, 12), 3: (8, 20), 4: (8, 24)},
    "392": {"f₂ₘ": (0, 0), "v": (0, 8, 24), "x": (0, 32), "u": (0, 40), "f₁": (0, 48),
            "r": (4, 4), "y": (4, 8), "z": (4, 16), "w": (4, 24), 6: (4, 28), 7: (4, 32), 8: (4, 36), 9: (4, 40), 10: (4, 44),
            1: (8, 4), 2: (8, 8), "t": (8, 12), "q": (8, 20), 4: (8, 24), 5: (8, 28), 3: (12, 12, 20)},
}


def pieces(fams: dict, tallies: dict, found: dict) -> dict:
    """everything that stands between marks in the draft and is computed"""
    out = {"COUNTS WORDS": show_counts(fams, tallies, found, WORDS), "COUNTS LONG": show_counts(fams, tallies, found, LONG)}
    for k in WORDS:
        sec = fams[k]["sec"]
        out[f"FIGURE {k}"] = "```\n" + C.figure(fams[k], LAYOUT) + "\n```"
        for p in ("END", "REDUCER", "PATHS"):
            out[f"{p} {k}"] = sec[p]
        out[f"FRONTS {k}"] = "\n\n".join(x if x.startswith("- ") else textwrap.fill(x.replace("` E ", "`~E~"), 118, break_on_hyphens=False).replace("~", " ")
                                         for x in sec["FRONTS"].split("\n\n"))
        out[f"LEMMAS {k}"] = C.in_words(fams[k])
    return out


def check_draft(text: str, fams: dict, tallies: dict, found: dict) -> None:
    want = pieces(fams, tallies, found)
    have = set(re.findall(r"<!-- BEGIN (.+?) -->", text))
    need(have == set(want) | {"STATEMENTS", "THEOREMS"}, "draft", "marks", have ^ (set(want) | {"STATEMENTS", "THEOREMS"}))
    for k, x in want.items():
        compare(marked(text, k), x, "draft", k)
    C.check_theorems(marked(text, "THEOREMS"), fams, tallies, found, FILES, LONG)
    check_statements(marked(text, "STATEMENTS"), fams, tallies, found)
    need(f"these are all: {tallies['never']}." in " ".join(text.split()), "draft", "results that cannot occur")
    C.check_links(text)


def never(fams: dict) -> str:
    """The results printed in Theorems 1 to 5 that occur in no pattern in which the lines before have failed, for up to MANY labels of the other
    type (a set of further arcs for each)."""
    out = []
    for k in WORDS:
        for L in fams[k]["lemmas"]:
            arcs, other = L["arcs"], [set(O) & set(SPLITS[L["split"]][1]) for O in L["labels"]]
            all_, real = [set() for _ in L["lines"]], [set() for _ in L["lines"]]
            for M in range(0 if not all(other) else 1, MANY + 1 if any(other) else 1):
                for p in C.patterns(len(arcs), M):
                    first = True
                    for i, li in enumerate(L["lines"]):
                        if any(C.stopped(L, li, M, p)):
                            continue
                        swapped = {p[0][q] for q in li["swap"]}
                        more = tuple(q for q in range(len(arcs)) if p[0][q] in swapped and q not in li["swap"])
                        all_[i].add(more)
                        if first:
                            real[i].add(more)
                        first = False
            lost = [x for a, b in zip(all_, real) for x in sorted(a - b, key=lambda x: (len(x), x))]
            if lost:
                out.append(f"Theorem {FILES[k][1]}, Lemma {L['n']}: {' and '.join('with ' + ', '.join(C.name(arcs[q]) for q in x) if x else 'no other arc' for x in lost)}")
    return "; ".join(out)


def check_statements(part: str, fams: dict, tallies: dict, found: dict) -> None:
    """The table of all 28 statements.  Rows with a file: everything but the column "Before".  All rows: numbers, order, the column on the outside
    repository, and in "Before" the counts, which have to stand in results/overview.csv or in the table of statements of L022."""
    rows = cells(part)
    need([int(r[0]) for r in rows] == list(range(1, 29)) and all(len(r) == 11 for r in rows), "draft", "STATEMENTS", "numbers")
    sizes = [int(r[4]) for r in rows]
    need(sizes == sorted(sizes), "draft", "STATEMENTS", "order")
    here = {r[8].split("`")[1]: r for r in rows if r[8] != "–"}
    need(set(here) == {f[0] for f in FILES.values()}, "draft", "STATEMENTS", "files", set(here) ^ {f[0] for f in FILES.values()})
    for k, (file, no, _) in FILES.items():
        r, t, d = here[file], tallies[k], fams[k]
        need(r[1:9] == [d["title"].removeprefix("End piece "), f"{d['N0']} + 2m, m ≥ {d['m0']}", ", ".join(map(str, found[k].values())),
                        *(str(t[x]) for x in ("lemmas", "lines", "R_L", "both")), f"Theorem {no}, `{file}`"], "draft", "STATEMENTS", file, r)
    families = C.read_table(C.NOTE.read_text(encoding="utf-8"))
    with open(ROOT / "results" / "overview.csv", encoding="utf-8", newline="") as f:
        known = {x["configuration"]: x for x in csv.DictReader(f)}
    old = {(x[1], x[4]) for x in cells(marked(C.DRAFT.read_text(encoding="utf-8"), "STATEMENTS"))}
    for r in rows:
        C.check_outside([*r[:8], r[10]], families)
        for who in r[3].split(", "):
            for a, b, draft in re.findall(r"(\d+) / (\d+) \((L0\d\d)\)", r[9]):
                need(f"{draft} {a} / {b}" in known[who]["lists"].split("; "), "draft", "STATEMENTS", "counts of a list", r)
            for draft in ", ".join(re.findall(r"words \(([^)]*)\)", r[9])).split(", "):
                need(not draft or re.search(rf"\b{draft}\b", known[who]["proofs_in_words"]), "draft", "STATEMENTS", "a proof in words", draft, r)
            have, named = set(re.findall(r"L0\d\d", known[who]["proofs_in_words"])) - {"L024"}, " ".join(re.findall(r"words \(([^)]*)\)", r[9]))
            need(have <= set(re.findall(r"L0\d\d", named)), "draft", "STATEMENTS", "a draft with a proof in words is missing", who, have)
            need("adopted" not in r[9] or f"adopted ({known[who]['adopted_lemma']})" in r[9], "draft", "STATEMENTS", "adopted", r)
            for a, b in re.findall(r"long lists only, (\d+) and (\d+|none)", r[9]):
                need((known[who]["long_list_L007"], known[who]["long_list_L008"] or "none") == (a, b), "draft", "STATEMENTS", "long lists", r)
        for a in re.findall(r"L022, (\d+) lemmas", r[9]):
            need((r[1], a) in old, "draft", "STATEMENTS", "the table of L022", r)


def check_l022(fams: dict, text=None) -> None:
    """What L022 says of the tables that stand here now: end piece, hub, members, theorem and lemmas here, and the case m = 0."""
    text, n = text or C.DRAFT.read_text(encoding="utf-8"), 0
    here = {r[1]: r for r in cells(marked(text, "STATEMENTS")) if r[6].startswith("L024")}
    for r in here.values():
        k = next(k for k, f in FILES.items() if r[6] == f"L024, Theorem {f[1]}")
        need(r[1] == fams[k]["title"].removeprefix("End piece ") and int(r[4]) > len(fams[k]["lemmas"]), "L022", "STATEMENTS", r)
    for r in cells(marked(text, "THEOREMS")):
        if m := re.match(r"\*\*replaced\*\* by Theorem (\d+) of \[L024\]\(draft-L024-hub-takes-the-label\.md\), (\d+) lemmas(.*)", r[4]):
            k = next((k for k, f in FILES.items() if f[1] == int(m[1])), None)
            need(k, "L022", "THEOREMS", r)
            d, piece = fams[k], fams[k]["title"].removeprefix("End piece ")
            old = here.get(piece)
            need(old and r[1] in (f"{piece}, N = {d['N0']} + 2m", f"{piece}, N = {d['N0']} + 2m, m ≥ 1") and r[2] == old[3], "L022", "THEOREMS", r)
            both = len(old[3].split(", ")) == 2
            need(int(m[2]) == len(d["lemmas"]) and str(max(FILES[k][2].values())) == old[3].split(", ")[-1] and r[3] == "–", "L022", "THEOREMS", r)
            need(m[3].startswith(f", for m ≥ 1; m = 0 is configuration {old[3].split(', ')[0]}, Theorem ") if both else m[3] == "", "L022", "THEOREMS", r)
            n += 1
    need(n == len(here) == 6, "L022", "rows that name L024", n, len(here))
    need(C.join([str(f[1]) for k, f in FILES.items() if fams[k]["new"]], "and") == "6, 7 and 10" and
         "three in L024 do, its Theorems 6, 7 and 10." in " ".join(text.split()), "L022", "the theorems with a new vertex")


def check(text, fams: dict, more: int, say=print) -> dict:
    tallies, found = {}, C.members(fams, more)
    for k, d in fams.items():
        need(found[k] == FILES[k][2], "members", k, found[k])
        for m in range(d["m0"], d["m0"] + more + 1):
            C.check_configuration(d, m)
            n = C.check_reducer(d, m)
        t = tallies[k] = C.check_without_size(d)
        t["R_L"], t["both"] = new_things(d)
        say(f"{FILES[k][0]}: m = {d['m0']} to {d['m0'] + more}: reducer right, {n} paths for the last; without a size: {t['lemmas']} lemmas, {t['lines']} lines, "
            f"{t['outcomes']} swaps with sets of labels, {t['choices']} choices of chords; members {found[k]}")
    tallies["never"] = never(fams)
    if text is not None:
        check_draft(text, fams, tallies, found)
        check_l022(fams)
        say("the draft has the same tables, figures and proofs")
    return tallies


def main(args: list[str]) -> int:
    show = len(args) == 2 and args[0] == "show" and args[1] in (*FILES, "all")
    if not show and (len(args) > 1 or args and not args[0].isdigit()):
        print(__doc__)
        return 2
    t = time.time()
    try:
        if show:
            print("\n".join(in_full(k, stored(k)) for k in FILES if args[1] in (k, "all")))
            return 0
        check(DRAFT.read_text(encoding="utf-8"), read_tables(), max(1, int(args[0])) if args else C.MORE)
    except Rejected as err:
        print("REJECTED", err)
        return 1
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
