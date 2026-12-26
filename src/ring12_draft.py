"""What the draft L023 prints, computed from results/case_steps_12/ and results/case_steps_12.csv. For src/check_ring12.py. Failures
raise Rejected. In the draft each of these stands between the marks BEGIN and END with its name. The table SETS there is computed
by src/check_foundation_lists.py."""
from __future__ import annotations

import csv
import re
from math import comb
from pathlib import Path

from .added_edges_draft import braces, compare, table
from .merge_walk import need
from .ring11_draft import bold, both, compact, compact_list, reducer, wrapped

ROOT = Path(__file__).resolve().parent.parent
DRAFT = ROOT / "notes" / "draft-L023-ring-12.md"
OUTSIDE = ROOT / "notes" / "outside-families.md"
LIMIT = 60
PRINTED = (99, 236)

# Copied by hand from the drafts named. A program compares only that every draft which results/overview.csv has for the configuration is
# named here (check_credit). Two numbers are List / Word by word.
EARLIER = {
    69: "", 92: "L010 Theorem C, L014 Theorem T, L022 Theorem 3 (words)", 93: "L010 Theorem C, L014 Theorem T, L022 Theorem 2 (words)",
    98: "parts only: L011", 99: "adopted (L006)", 100: "L009 (words)", 109: "parts only: L010, L011",
    236: "L012 64 / 208 (candidate); parts only: L010, L011", 366: "L022 Theorem 14 (cases); later L024 Theorem 14 (cases)",
    383: "L012 38 / 181; L010 Theorem D (words and a list, 59)", 390: "L012 78 / 215 (candidate); parts only: L010, L011",
    409: "L022 Theorem 12 (cases)", 491: "L022 Theorem 20, later replaced by L024 Theorem 17 (cases)", 633: "L017 and L020, Theorem V (cases)", 97: "parts only: L011",
    392: "later L024 Theorem 5 (words)", 94: "later L024 Theorem 10 (cases)", 173: "later L024 Theorem 6 (cases)", 174: "later L024 Theorem 7 (cases)", 367: "later L024 Theorem 15 (cases)",
    482: "later L024 Theorem 19 (cases)", 485: "later L024 Theorem 18 (cases)"}


def earlier(i: int) -> str:
    return EARLIER.get(i, "")


def of_kind(rows, kind: str) -> list[dict]:
    return [x for x in rows if x["kind"] == kind]


def results(rows) -> list[dict]:
    """The rows with a file, those within the limit first."""
    return sorted((x for x in rows if x["total"]), key=lambda x: (x["total"] > LIMIT, x["total"] if x["total"] > LIMIT else 0, x["index"]))


def three(n) -> str:
    return f"{n['words']} / {n['stay']} / {n['left']}"


def results_table(rows, found, long, small: bool) -> list[str]:
    out = []
    for x in results(rows):
        if (x["total"] <= LIMIT) == small:
            n, i = found[x["file"]], x["index"]
            out.append([str(i), str(x["vertices"]), reducer(n), three(n), bold(n["total"]), str(n["by_word"]), str(len(n["steps"]) or ""),
                        "yes" if n.get("cells") else "", str(long[i]), earlier(i)])
    need(all(x["by_word"] > LIMIT for x in results(rows)), "draft", "Word by word")
    return table(["Configuration", "Vertices", "Merge; added edges", "Words / not extending / left over", "List", "Word by word",
                  "Case steps", "Table of sides", "Long list", "Earlier drafts"], out)


def ranking(rows) -> list[str]:
    by: dict[int, list[str]] = {}
    for x in sorted(of_kind(rows, "fewest"), key=lambda x: x["index"]):
        by.setdefault(x["stay"], []).append(f"{x['index']}{'*' * (x['largest'] > 0)}")
    out = wrapped([f"**{n}:** {', '.join(some)}" for n, some in sorted(by.items())], "", "", "; ")
    none = of_kind(rows, "none")
    need(all(x["largest"] for x in none), "draft", "a star")
    stars = sum(x["largest"] > 0 for x in rows if x["kind"] in ("fewest", "none"))
    return [f"{ln}  " for ln in out] + [""] + wrapped(
        [str(x["index"]) for x in none], "**None within the limits:** ", "", ", ") + [f"(all with a star; {stars} stars in all)."]


def more_pairs(rows) -> list[str]:
    few = {x["index"]: x for x in of_kind(rows, "fewest")}
    out = [[str(x["index"]), reducer(x), str(x["pairs"]), str(x["stay"]), str(few[x["index"]]["stay"])]
           for x in sorted(of_kind(rows, "more pairs"), key=lambda x: (x["stay"], x["index"]))]
    return table(["Configuration", "Merge; added edges", "Pairs", "Not extending", "In the ranking"], out)


def tried(rows, long) -> list[str]:
    key = lambda x: (x["search"] is None, x["search"], x["index"])
    out = []
    for x in sorted(of_kind(rows, "tried"), key=key):
        i = x["index"]
        out.append([str(i), str(x["vertices"]), reducer(x) if x["merge"] else "", str(x["search"] or "nothing found"),
                    both(x) if x["total"] else "", str(long[i]), "" if x["total"] else earlier(i)])
    return table(["Configuration", "Vertices", "Best merge; added edges", "Smallest total of a search (unchecked)",
                  "File: List / Word by word", "Long list", "Earlier drafts, if there is no file"], out)


def not_tried(rows) -> list[str]:
    have = {x["index"] for x in of_kind(rows, "tried")}
    some = [str(x["index"]) for x in sorted(of_kind(rows, "fewest"), key=lambda x: x["index"]) if x["index"] not in have]
    return wrapped(some, f"**Not tried** ({len(some)}): ", "", ", ")


def certain_text(rows) -> list[str]:
    out = []
    for x in of_kind(rows, "none"):
        edges = ", ".join(f"{a}–{b}" for a, b in x["edges"])
        out.append(f"- {x['index']}: M has {x['largest']} words, and at least {x['always']} of them are always allowed ({x['always']} for "
                   f"{braces(x['merge'])} with {edges}).")
    return out


def libraries_text(sizes: dict) -> list[str]:
    return ["Libraries: " + "; ".join(f"`results/case_steps_12/{f}parts.txt` {a} shapes, {b} lemmas, {c} lines"
                                      for f, (a, b, c) in sizes.items()) + "."]


def lemmas_printed(text: str, names) -> list[str]:
    """The lemmas of the library with these names, with their shapes."""
    out, block, shape = [], [], ""
    on = False
    for ln in text.rstrip("\n").split("\n") + ["shape"]:
        if ln.startswith("shape") or re.match(r"P\d+\.", ln):
            if block:
                out += compact_list(block)
            block, on = [], False
        if ln.startswith("shape"):
            shape = ln
        elif m := re.match(r"(P\d+)\.", ln):
            on = m[1] in names
            if on and shape:
                out += wrapped(shape.split("; "))
                shape = ""
        if on:
            block.append(ln)
    return out


def everything(state: dict) -> dict[str, list[str]]:
    rows, found, long = state["rows"], state["found"], state["long"]
    out = {"HEAD": results_table(rows, found, long, True), "NEAR": results_table(rows, found, long, False), "RANKING": ranking(rows),
           "MORE PAIRS": more_pairs(rows), "TRIED": tried(rows, long), "NOT TRIED": not_tried(rows), "CERTAIN": certain_text(rows),
           "LIBRARIES": libraries_text(state["sizes"])}
    used: set = set()
    for i in PRINTED:
        name = f"configuration-{i:03}.txt"
        out[f"FILE {i}"] = compact(state["texts"][name])
        used |= found[name]["used"]
    out["LEMMAS"] = lemmas_printed(state["texts"]["parts.txt"], used)
    return out


# --------------------------------------------------------------------------
# sentences with numbers, names, credit
# --------------------------------------------------------------------------

def overview() -> dict[int, dict]:
    with open(ROOT / "results" / "overview.csv", encoding="utf-8", newline="") as f:
        return {int(x["configuration"]): x for x in csv.DictReader(f)}


def first_within(short: list[dict]) -> list[int]:
    """Those of the configurations for which the drafts before L023 have nothing adopted, no proof in words, with or without a list, and
    no list within the limit."""
    over, later = overview(), ("L023", "L024")
    before = lambda text: [x for x in text.split("; ") if x and not x.startswith(later)]
    return sorted(x["index"] for x in short if not (o := over[x["index"]])["adopted_lemma"] and not before(o["proofs_in_words"])
                  and not before(o["proofs_in_words_and_a_list"]) and all(int(y.split()[1]) > LIMIT for y in before(o["lists"])))


def joined(some) -> str:
    *most, last = map(str, some)
    return f"{', '.join(most)} and {last}"


def sentences(state: dict) -> list[str]:
    """Numbers in the prose that are computed; each of these has to stand in the text once or more."""
    rows, few = state["rows"], state["fewest"]
    of = {k: of_kind(rows, k) for k in ("fewest", "more pairs", "tried", "none")}
    short = [x for x in results(rows) if x["total"] <= LIMIT]
    near = [x for x in results(rows) if x["total"] > LIMIT]
    star = [x for x in of["fewest"] if x["largest"]]
    lowest = min(x["pairs"] for x in of["more pairs"])
    alone = comb(20, 10) // 11                                   # the largest sets with no block: triangulations of a polygon with 12 corners
    return [f"RSST's list has {len(of['fewest']) + len(of['none'])} configurations of ring size 12.",
            f"**{len(short)} of them** have a derivation here with at most 60 by List",
            f"{len(near)} more have complete derivations that are too long",
            f"{len(of['tried'])} of the {len(of['fewest'])} configurations with a reducer",
            f"For {len(of['more pairs'])} there are reducers with fewer words, and all of these need at least {lowest} pairs",
            f"all {few['merges']} proper non-crossing merges", f"{few['sets']:,} pairs of a merge and such a set",
            f"One of the {few['merges']} has no block at all; the other {few['merges'] - 1} have {few['sets'] - alone:,} of these pairs.",
            f"For **{joined(first_within(short))}** this is, as far as",
            f"**{joined(sorted(x['index'] for x in short if x['total'] == LIMIT))} are exactly at {LIMIT}**",
            f"For {len(of['none'])} configurations no merge with added edges, safe or not,",
            f"the fewest words are {few['low'][0]}", f"the next number is {few['low'][1]}",
            f"For the other {len(star)} configurations with a star",
            "For " + ", ".join(str(x["index"]) for x in of["none"]) + " a program"]


def flat(text: str) -> str:
    return " ".join(text.split())


def check_sentences(state: dict, text: str) -> None:
    there = flat(text)
    for said in sentences(state):
        need(said in there, "draft", f"it does not say: {said}")


def families() -> dict[str, list[int]]:
    """The 17 families of the outside repository and their members, from the note."""
    part = OUTSIDE.read_text(encoding="utf-8").split("\n## 1. ")[1].split("\n## 2. ")[0]
    out = {}
    for names, members in re.findall(r"^\| ([FH][^|]*)\|[^|]*\|([^|]*)\|$", part, re.M):
        some = re.findall(r"Fan2|Fan3|Heptagon|HexTail|HexFan|F\d+", names)
        for name, x in zip(some, re.sub(r"\([^)]*\)", "", members).split("/")):
            out[name] = [int(i) for i in re.findall(r"\d+", x)]
    need(len(out) == 17 and len({i for x in out.values() for i in x}) == 49, "credit", "the families of the note")
    return out


def wheels() -> list[int]:
    """The wheels with sixes and fives only among the 633, from the note."""
    said = re.search(r"are wheels with sixes and fives only \([^)]*\): ([\d, and]+) without an odd run, ([\d and]+) with one",
                     flat(OUTSIDE.read_text(encoding="utf-8")))
    need(said, "credit", "the wheels of the note")
    return sorted(int(i) for i in re.findall(r"\d+", said[1] + " " + said[2]))


def check_credit(state: dict, text: str, over: dict[int, dict] | None = None) -> int:
    """Every draft that the overview has for a configuration with a row "tried" is in EARLIER; every member of an outside family among
    the configurations of ring size 12 is named with its family in the paragraph "Credit", and so is every wheel."""
    over = overview() if over is None else over
    for x in of_kind(state["rows"], "tried"):
        o = over[x["index"]]
        for d in {*o["drafts"].split(), *o["adopted_lemma"].split()} - {"L023"}:
            need(d in earlier(x["index"]), "credit", f"{d} is not named for {x['index']}")
    need(text.count("**Credit.**") == 1, "credit", "the paragraph")
    part = flat(text.split("**Credit.**")[1].split("\n\n")[0])
    ring = {x["index"] for x in state["rows"]}
    mine = [(i, name) for name, some in families().items() for i in some if i in ring]
    for i, name in mine:
        need(re.search(rf"\b{i} \({name}\)", part), "credit", f"{i} ({name}) is not named")
    for i in ring & set(wheels()):
        need(f"**{i}** is a wheel" in part, "credit", f"{i} is not named as a wheel")
    need("github.com/jepatti/four-color" in part and "c7883e4" in part and "`Wheels.reducible_pair`" in part, "credit", "the source")
    return len(mine)


def check_draft(state: dict, text: str | None = None) -> None:
    text = DRAFT.read_text(encoding="utf-8") if text is None else text
    for name, lines in everything(state).items():
        compare(text, name, [x for x in lines if x.strip()])
    check_sentences(state, text)
    check_credit(state, text)
    for name in re.findall(r"`((?:src|results|lemmas|notes)/[\w/.-]*)`", text) + \
            [f"notes/{x}" for x in re.findall(r"\]\(([\w.-]+)\)", text)]:
        need((ROOT / name).exists(), "draft", f"{name} does not exist")
