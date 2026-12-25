"""What the draft L018 prints, computed from the files of results/case_steps_11/. For src/check_ring11.py. Failures raise
Rejected. In the draft each of these stands between the marks BEGIN and END with its name."""
from __future__ import annotations

import re
from pathlib import Path

from . import case_steps_draft as earlier_draft
from . import ring11_limits as limits
from .added_edges_draft import braces, compare, marked, table
from .merge_walk import need
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
DRAFT = NOTES / "draft-L018-ring-11-and-shorter.md"
FOLDER = ROOT / "results" / "case_steps_11"
LIMIT, NEAR = 60, 100
WIDTH = 128
PRINTED = (("", 134), ("", 21), ("steps/", 326), ("steps/", 26))

# Copied by hand from the drafts named; no program compares them. Two numbers are List / Word by word.
EARLIER = {21: "L010, Theorem A (words)", 70: "L014, Theorem T (words)", 71: "L014, Theorem T (words)",
           72: "L014, Theorem T (words)", 82: "L010, Theorem B (words)", 105: "L012 33 / 133; L011 (words, 22 by its own count)",
           115: "L014 153 / 213 (90 by its own count)", 134: "L012 66 / 150",
           349: "L012 45 / 99; L010 (64 by its own count)", 350: "L012 44 / 99; L010 (58 by its own count)",
           355: "L012 47 / 137", 622: "L016, Theorem O (words, no count); L013 106 / 154"}

listed = earlier_draft.listed
THREE = "Words / not extending / left over"


def both(n) -> str:
    return f"{n['total']} / {n['by_word']}"


def three(n) -> str:
    return f"{n['words']} / {n['stay']} / {n['left']}"


def reducer(n) -> str:
    return braces(n["merge"]) + "; " + (", ".join(f"{x}–{y}" for x, y in n["edges"]) or "none")


def bold(n: int) -> str:
    return f"**{n}**" if n <= LIMIT else str(n)


def wrapped(items, first: str = "", rest: str = "   ", sep: str = "; ") -> list[str]:
    """The items with sep between them, in lines of at most WIDTH characters where possible."""
    out, start = [], True
    for x in items:
        if start:
            out.append(first + x)
        elif len(out[-1]) + len(sep) + len(x) <= WIDTH:
            out[-1] += sep + x
        else:
            out[-1] += sep.rstrip()
            out.append(rest + x)
        start = False
    return out or [first.rstrip()]


# --------------------------------------------------------------------------
# tables of results
# --------------------------------------------------------------------------

def short(found, ring: int | None = None) -> dict:
    """The derivations of the two main folders with at most 60 by List: name of the file -> numbers."""
    return {k: n for k, n in found.items() if n["total"] <= LIMIT and not k.startswith("one-table") and ring in (None, n["ring"])}


def index_of(name: str) -> int:
    return int(re.search(r"-(\d{3})", name)[1])


def head(found) -> list[str]:
    rows = []
    title = {11: "ring size 11", 10: "ring size 10, only the derivations of section 5"}
    for ring in (11, 10):
        some = short(found, ring)
        out = [f"{index_of(k)} ({both(n)})" for k, n in sorted(some.items(), key=lambda x: (index_of(x[0]), "list" in x[0]))]
        need(all(n["by_word"] > LIMIT for n in found.values()), "draft", "Word by word")
        rows.append([title[ring], str(len({index_of(k) for k in some})), "none", ", ".join(out)])
    low = smallest(found)
    some = [[i for i, x in low.items() if x[k] <= LIMIT] for k in (0, 1)]
    rows.append(["ring size 10, with the tables of L012 to L015", *(str(len(x)) for x in some), "; ".join(
        f"by {name}: " + ", ".join(f"{i} ({low[i][k]})" for i in x) for k, (name, x) in enumerate(zip(("List", "Word by word"), some)))])
    return table(["", "At most 60 by List", "At most 60 by Word by word", "Which (List / Word by word)"], rows)


def smallest(found) -> dict[int, tuple[int, int]]:
    """Ring size 10: the smallest List and the smallest Word by word, here and in the tables of L012 to L015. The two numbers
    can belong to different derivations."""
    ten = {i for i, c in enumerate(parse(), 1) if c.r == 10}
    all_of = {i: [x[:2] for x in some] for i, some in before().items() if i in ten}
    for k, n in found.items():
        if n["ring"] == 10:
            all_of.setdefault(index_of(k), []).append((n["total"], n["by_word"]))
    return {i: (min(a for a, _ in some), min(b for _, b in some)) for i, some in sorted(all_of.items())}


def sides_in(sides) -> dict[int, str]:
    out: dict[int, list] = {}
    for s in sides:
        for i, *_ in s["places"]:
            if s["name"] not in out.setdefault(i, []):
                out[i].append(s["name"])
    return {i: " ".join(x) for i, x in out.items()}


def main_table(rows, sides) -> list[str]:
    where = sides_in(sides)
    out = []
    for r in rows:
        i = r["index"]
        star, last = " *" * (r["largest"] > 0), [str(r["long"]), EARLIER.get(i, ""), where.get(i, "")]
        if r["merge"] is None:
            out.append([f"{i}{star}", str(r["vertices"]), "none found", "", "", "", *last])
        else:
            out.append([f"{i}{star}", str(r["vertices"]), reducer(r), three(r), bold(r["total"]),
                        bold(r["by_word"]), *last])
    return table(["Configuration", "Vertices", "Merge; added edges", THREE, "List", "Word by word", "Long list",
                  "Earlier drafts", "Sides"], out)


def before() -> dict[int, list[tuple[int, int, str]]]:
    """All pairs (List, Word by word) in the tables of L012 to L015."""
    out: dict[int, list] = {}
    cells = lambda ln: [x.strip().replace("*", "") for x in ln.strip("|").split("|")]
    for name, file, mark, a, b in earlier_draft.EARLIER:
        for ln in marked((NOTES / file).read_text(encoding="utf-8"), mark)[2:]:
            c = cells(ln)
            out.setdefault(int(c[0].split()[0]), []).append((int(c[a]), int(c[b]), name))
    for ln in marked((NOTES / "draft-L015-ring-10.md").read_text(encoding="utf-8"), "TABLE")[2:]:
        c = cells(ln)
        for x, y in [(c[4], c[5])] + [tuple(p) for p in re.findall(r"(\d+) / (\d+)", c[7])]:
            if x:
                out.setdefault(int(c[0].split()[0]), []).append((int(x), int(y), "L015"))
    return out


def shorter_table(found) -> list[str]:
    old, rows = before(), []
    some = {k: n for k, n in found.items() if n["ring"] < 11 and not k.startswith("one-table")}
    for k, n in sorted(some.items(), key=lambda x: (x[1]["ring"], index_of(x[0]), "list" in x[0])):
        i = index_of(k)
        a, b = min(old[i]), min(old[i], key=lambda x: (x[1], x[0]))
        need(n["total"] < a[0], "draft", f"{k}: not shorter by List than {a}")
        rows.append([str(i), str(n["ring"]), reducer(n), f"{n['words']} / {n['left']}", bold(n["total"]), bold(n["by_word"]),
                     "; ".join(f"{x[2]} {x[0]} / {x[1]}" for x in ([a] if a[1] == b[1] else [a, b])),
                     f"{n['places']} / {n['above']}" if "places" in n else "", f"`{k}`"])
    return table(["Configuration", "Ring", "Merge; added edges", "Words / left over", "List", "Word by word",
                  "Shortest in L012 to L015", "Places / uses of Rule R", "File"], rows)


def longer_word_by_word(found) -> list[str]:
    old = before()
    some = {k: n for k, n in found.items() if n["ring"] < 11 and not k.startswith("one-table")}
    worse = [f"{index_of(k)} ({both(n)} against {min(y for _, y, _ in old[index_of(k)])})" for k, n in some.items()
             if n["by_word"] >= min(y for _, y, _ in old[index_of(k)])]
    return [f"All {len(some)} are shorter by List than the shortest in L012 to L015. Word by word this is false for {listed(worse)} only."]


def one_table(found) -> list[str]:
    rows = []
    for k, n in sorted(found.items()):
        if k.startswith("one-table"):
            rows.append([str(index_of(k)), str(n["ring"]), reducer(n), three(n), str(n["pairs"]),
                         str(n["cells"]), str(n["total"]), str(n["by_word"])])
    return table(["Configuration", "Ring", "Merge; added edges", THREE, "Pairs", "Cells", "List", "Word by word"], rows)


def near_text(rows, found) -> list[str]:
    middle = [r for r in rows if r["total"] and LIMIT < r["total"] <= NEAR]
    long = [r["total"] for r in rows if r["total"] and r["total"] > NEAR]
    of = [f"{r['index']} ({r['total']} / {r['by_word']})" for r in sorted(middle, key=lambda r: r["total"])]
    small = [n for k, n in found.items() if n["ring"] < 11 and n["total"] > LIMIT]
    need(len(small) == 7, "draft", "candidates of ring size 9 and 10")
    return wrapped(of, f"Ring size 11, {len(middle)} near misses with 61 to {NEAR} by List: ", "", ", ") + [
        f"The other {len(long)} candidates of ring size 11 have {min(long)} to {max(long)} by List, "
        f"{sum(x > 150 for x in long)} of them more than 150."]


# --------------------------------------------------------------------------
# the catalogue
# --------------------------------------------------------------------------

def sides_table(sides) -> list[str]:
    rows = []
    for s in sides:
        n = len(s["rows"])
        places = [str(i) for i, *_ in s["places"]]
        rows.append([s["name"], str(n), str(s["with"]), str(s["by"]), str(s["no"]), str(s["idle"]), ", ".join(places)])
    return table(["Side", "Rows", "Colours", "By a part", "No colouring", "Never used", "Configurations (twice: two places)"], rows)


def shape_text(sides) -> list[str]:
    out = []
    for s in sides:
        i, h, some, arc = s["places"][0]
        name = dict(zip(some, "ABCDE"))
        parts = []
        for v, d, at, row in zip(some, s["degrees"], s["sees"], s["lists"]):
            near = [name[y] for y in row if y in name]
            parts.append(f"{name[v]} of degree {d}: " + (f"places {' '.join(map(str, sorted(at)))}; " if at else "no place; ")
                         + ("h; " if h in row else "") + " ".join(sorted(near)))
        out += wrapped([f"({p})" for p in parts], f"{s['name']}: ", "    ", " ")
    return out


def row_cells(s, w: str) -> list[str]:
    out = []
    cells = s["rows"][w]
    for q in "abcd":
        x = cells.get(q)
        if q in (w[0], w[-1]):
            out.append("·")
        elif x is None:                             # a colour that is not in the row stands for the next ones too
            out.append("=")
        else:
            out.append("–" if x == "no" else x)
    return out


def catalogue(s) -> list[str]:
    """Two rows of the table in one line, if there are many."""
    rows = [[f"`{w}`", *row_cells(s, w)] for w in s["rows"]]
    width = 1 if len(rows) < 10 else 3
    size = -(-len(rows) // width)
    blank = [""] * 5
    lines = [sum((rows[i + k * size] if i + k * size < len(rows) else blank for k in range(width)), []) for i in range(size)]
    return table(["Arc", "a", "b", "c", "d"] * width, lines)


# --------------------------------------------------------------------------
# derivations in full
# --------------------------------------------------------------------------

def sections(text: str) -> tuple[list[str], dict[str, list[str]]]:
    names = {"neighbours", "paths", "condition (b)", "words", "left over", "list", "steps", "by symmetry", "count"}
    top, out = [], {}
    for ln in text.rstrip("\n").split("\n"):
        if ln in names:
            out[ln] = now = []
        elif out:
            now.append(ln)
        else:
            top.append(ln)
    return top, out


def compact(text: str) -> list[str]:
    """The whole file; several lines of it stand in one line."""
    top, s = sections(text)
    out = ["; ".join(top)]
    out += wrapped(s["neighbours"], "neighbours ")
    rows = [" | ".join(x for x in (c.strip() for c in ln.strip("|").split("|")) if x) for ln in s["paths"]]
    out += wrapped([f"[{x}]" for x in rows], "paths ", "   ", " ")
    if "condition (b)" in s:
        out += wrapped(s["condition (b)"], "condition (b) ")
    now: list = []
    for ln in s["words"]:
        if ln.startswith(" "):
            now[-1][1].extend(ln.split())
        else:
            now.append((ln, []))
    for ln, words in now:
        out += wrapped(words, f"{ln}: ", "   ", " ")
    out += wrapped([w for ln in s["left over"] for w in ln.split()], "left over ", "   ", " ")
    out += compact_list(s["list"]) if "list" in s else compact_steps(s["steps"])
    if "by symmetry" in s:
        out += wrapped(s["by symmetry"], "by symmetry ")
    return out + ["count " + "; ".join(s["count"])]


def compact_list(lines) -> list[str]:
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        j = i + 1
        if ln.startswith("part "):
            while j < len(lines) and re.match(r" ?\d+\. [abcd]+(  as [abcd]+)?( \(helper\))?$", lines[j]):
                j += 1
            out += [ln] + wrapped([re.sub(" +", " ", x.strip()) for x in lines[i + 1:j]], "   ")
        else:
            while j < len(lines) and lines[j].startswith("     "):
                j += 1
            if re.search(r", cases( \(helper\))?$", ln):       # a case step in a list, only in L023
                out += compact_steps([re.sub("  +", " ", ln.strip()), *lines[i + 1:j]])
            else:
                out += wrapped([re.sub("  +", " -> ", x.strip()) for x in lines[i + 1:j]], re.sub("  +", " ", ln.strip()) + ": ", "      ")
        i = j
    return out


def compact_steps(lines) -> list[str]:
    out: list[str] = []
    k = 0
    while k < len(lines):
        ln = lines[k]
        j = k + 1
        while j < len(lines) and lines[j].startswith("     "):
            j += 1
        body = lines[k + 1:j]
        if ln.startswith("part "):
            out += [ln] + wrapped([x for y in body for x in y.strip().split(", ")], "   ", "   ", ", ")
        elif not body:
            out.append(ln)
        else:
            cases: list[str] = []
            for x in body:
                if x.startswith("        "):
                    cases[-1] += (" -> " if cases[-1][-1] == ")" and "->" not in cases[-1] else " / ") + x.strip()
                else:
                    cases.append(x.strip())
            out += wrapped(cases, f"{ln}: ", "      ")
        k = j
    return out


def lemmas_printed(texts, names) -> list[str]:
    """The proofs of the lemmas that the printed derivations use, of both libraries, with their shapes."""
    out = []
    for folder, title in (("", "Library of 134 and 21 (`parts.txt`)"), ("steps/", "Library of 326 and 26 (`steps/parts.txt`)")):
        out.append(f"{title}:")
        shape, on, shown = "", False, ""
        block: list[str] = []

        def flush() -> None:
            nonlocal block
            if block:
                out.extend(compact_steps(block) if folder else compact_list(block))
            block = []

        for ln in texts[f"{folder}parts.txt"].rstrip("\n").split("\n"):
            if ln.startswith("shape"):
                flush()
                shape, on = ln, False
                continue
            if m := re.match(r"(P\d+)\.", ln):
                flush()
                on = m[1] in names[folder]
                if on and shape != shown:
                    out.append(shape)
                    shown = shape
            if on:
                block.append(ln)
        flush()
    return out


# --------------------------------------------------------------------------
# limits
# --------------------------------------------------------------------------

def reach_text(x: dict) -> list[str]:
    a, b = x[334], x[116]
    edges = lambda e: ", ".join(f"{p}–{q}" for p, q in e)
    need((a["merges"], a["sets"]) == (b["merges"], b["sets"]), "draft", "334 and 116: the merges")
    return [f"- All {a['merges']} proper non-crossing merges are safe for 334 and for 116; with them go {a['sets']} largest sets of added edges.",
            f"- 334: M has {a['words']} words, and at least {a['fewest']} of them are always allowed (exactly {a['fewest']} for "
            f"{braces(a['merge'])} with {edges(a['edges'])}).",
            f"- 116: M has {x['M 116']} words; {b['words']} words have no derivation, and at least {b['fewest']} of these are always allowed."]


def fewest_text(low: dict, without) -> list[str]:
    n, sets, some = low[11]
    need(min(some) == 81 and sorted(some)[1] == 108 and without.count(334) == 1, "draft", "fewest words")
    return [f"- Ring size 11: {n} proper non-crossing merges, {sets} largest sets of added edges; the fewest words are 81, the next number is 108.",
            f"- Ring sizes 5, 7 and 9: {listed(min(low[r][2]) for r in (5, 7, 9))} words.",
            f"- Every safe merge with 81 words allows a word of M for {listed(without)}, and for no other configuration of ring size 11."]


def library_text(names) -> list[str]:
    kinds = {"": "results and one table", "near/": "near misses", "steps/": "case steps"}
    return ["Libraries: " + "; ".join(f"`{f}parts.txt` ({kinds[f]}) {a} shapes, {b} lemmas, {c} lines" for f, (a, b, c) in names.items()) + "."]


def everything(state: dict) -> dict[str, list[str]]:
    found, sides, rows, texts = state["found"], state["sides"], state["rows"], state["texts"]
    used = {"": set(), "steps/": set()}
    out = {"HEAD": head(found), "TABLE": main_table(rows, sides), "SHORTER": shorter_table(found),
           "COMPARED": longer_word_by_word(found), "SIDES": sides_table(sides), "SHAPES": shape_text(sides),
           "ONE": one_table(found), "NEAR": near_text(rows, found), "LIBRARIES": library_text(state["libraries"])}
    for s in sides:
        out[s["name"]] = catalogue(s)
    for folder, i in PRINTED:
        name = f"{folder}configuration-{i:03}.txt"
        out[f"FILE {i}"] = compact(texts[name])
        used[folder] |= found[name]["used"]
    out["LEMMAS"] = lemmas_printed(texts, used)
    if "reach" in state:
        out["REACH"] = reach_text(state["reach"])
        need(state["reach"][334]["merges"] == state["low"][11][0], "draft", "a merge that is not safe")
        out["FEWEST"] = fewest_text(state["low"], state["without"])
    return out


def check_draft(state: dict, text: str | None = None) -> None:
    text = DRAFT.read_text(encoding="utf-8") if text is None else text
    for name, lines in everything(state).items():
        compare(text, name, lines)
    check_said(state["found"], text)
    names = re.findall(r"`((?:src|results|lemmas|notes)/[\w/.-]*)`", text) + [f"notes/{x}" for x in re.findall(r"\]\(([\w.-]+)\)", text)]
    for name in names:
        need((ROOT / name).exists(), "draft", f"{name} does not exist")


def check_said(found, text: str) -> None:
    """The sentences that src/ring11_limits.py tests, and the headings of section 8, stand in the text."""
    flat = " ".join(text.split())
    for name, said in limits.SAID.items():
        need(flat.count(said) == 1, "draft", f"the sentence on {name} is not {said!r}")
    heads = [ln for ln in text.split("\n") if ln.startswith("### Configuration ")]
    need(len(heads) == len(PRINTED), "draft", "headings of section 8")
    for (folder, i), ln in zip(PRINTED, heads):
        n = found[f"{folder}configuration-{i:03}.txt"]
        need(ln == f"### Configuration {i} (ring size {n['ring']}), {both(n)}" + ": a candidate" * (n["total"] > LIMIT), "draft", ln)
