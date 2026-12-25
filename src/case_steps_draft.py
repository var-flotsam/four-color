"""What the draft L015 prints, computed from the files. For src/check_case_steps.py. Failures raise Rejected."""
from __future__ import annotations

import csv
import re
from itertools import combinations
from pathlib import Path

from . import case_steps_claims as claims
from .added_edges import Disc
from .added_edges_draft import braces, compare, marked, table
from .check_case_steps import FIRST, FOLDER, SECOND, file_name
from .check_added_edges import read_lists
from .merge_walk import need
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
DRAFT = NOTES / "draft-L015-ring-10.md"
LIMIT = 60
ALL = tuple(sorted(FIRST + (36,)))
ADOPTED = (19, 77)                                  # L006
PRINTED = (329, 31, 14)                             # in full
PRINTED_SIDES = 31                                  # from the section "two sides" on
# a mark in this text -> the draft, the mark there, the columns List and Word by word
EARLIER = (("L012", "draft-L012-added-edges.md", "TABLE", 8, 9), ("L013", "draft-L013-fans.md", "LISTS", 8, 9),
           ("L014", "draft-L014-two-fronts-and-tables.md", "COUNTS", 4, 5))


def earlier() -> dict[int, tuple[int, int, str]]:
    """The entry with the smallest List for every configuration in the tables of L012, L013 and L014."""
    out: dict[int, tuple[int, int, str]] = {}
    for name, file, mark, a, b in EARLIER:
        head, _, *rows = marked((NOTES / file).read_text(encoding="utf-8"), mark)
        cells = lambda ln: [x.strip() for x in ln.strip("|").split("|")]
        need(cells(head)[a].startswith("List") and cells(head)[b].startswith("Word by word"), "draft", f"{name}: columns")
        for ln in rows:
            c = cells(ln)
            i, new = int(c[0].split()[0]), (int(c[a]), int(c[b]), name)
            if i in ALL:
                out[i] = min(new, out.get(i, new))
    return out


def listed(some) -> str:
    some = list(map(str, some))
    return some[0] if len(some) == 1 else ", ".join(some[:-1]) + " and " + some[-1]


def reducer(p) -> str:
    return braces(p.merge) + "; " + (", ".join(f"{x}–{y}" for x, y in p.edges) or "none")


def both(n) -> str:
    return f"{n['list']} / {n['word by word']}"


def head(found) -> list[str]:
    one = {i: found[i, False] for i in FIRST}
    short = [i for i in FIRST if one[i]["list"] <= LIMIT]
    word = [i for i in FIRST if one[i]["word by word"] <= LIMIT]
    kind = [i for i in FIRST if one[i]["kinder"] <= LIMIT < one[i]["list"]]
    need(set(word) <= set(short) and all(one[i]["kinder"] <= LIMIT for i in short), "draft", "the counts")
    return table(["Count", "At most 60", "Configurations (List / Word by word)"], [
        ["**List**", f"**{len(short)} of 31**", ", ".join(f"{i} ({both(one[i])})" for i in short)],
        ["**Word by word**", f"**{len(word)} of 31**", ", ".join(map(str, word))],
        ["only by a kinder count of this text", str(len(kind)), ", ".join(f"{i} ({both(one[i])})" for i in kind)]])


def main_table(proofs, found, sizes) -> list[str]:
    before = earlier()
    bold = lambda n: f"**{n}**" if n <= LIMIT else str(n)
    pair = lambda n: f"{bold(n['list'])} / {bold(n['word by word'])}"
    rows = []
    for i in ALL:
        star = " *" * (sizes[i] > 0)
        if i == 36:
            rows.append([f"{i}{star}", "6", "no proof (section 8)", "", "", "", "", "", ""])
            continue
        p, n, s = proofs[i, False], found[i, False], found.get((i, True))
        old = before.get(i)
        rows.append([f"{i}{star}", str(n["size"]), reducer(p), f"{n['words']} / {n['left']}", bold(n["list"]),
                     bold(n["word by word"]), str(n["kinder"]), f"{pair(s)} ({s['kinder']})" if s else "",
                     "L006" if i in ADOPTED else f"{old[2]}: {old[0]} / {old[1]}" if old else ""])
    return table(["Configuration", "Vertices of K", "Merge; added edges", "Words / left over", "List", "Word by word",
                  "Kinder count", "By two sides: List / Word by word (kinder)", "Earlier"], rows)


def together(lemmas, some) -> tuple[int, int, int]:
    """Sums of the three counts, with each lemma counted once."""
    used = set().union(*(n["lemmas"] for n in some))
    results, lines = (sum(getattr(lemmas[x], a) for x in used) for a in ("results", "lines"))
    return (sum(n["list"] - n["lemma results"] for n in some) + results,
            sum(n["word by word"] - n["lemma results"] for n in some) + results,
            sum(n["kinder"] - n["lemma lines"] for n in some) + lines)


def numbers(lemmas, proofs, found) -> list[str]:
    one = {i: found[i, False] for i in FIRST}
    two = {i: found[i, True] for i in SECOND}
    before = earlier()
    short = [i for i in FIRST if one[i]["list"] <= LIMIT]
    kind = [i for i in FIRST if one[i]["kinder"] <= LIMIT]
    first = [i for i in short if i not in ADOPTED and before.get(i, (99,))[0] > LIMIT]
    known = [i for i in short if i not in ADOPTED and i not in first]
    compared = [i for i in FIRST if i in before]
    more = lambda i: (one[i]["list"] > before[i][0], one[i]["word by word"] > before[i][1])
    longer, mixed = [i for i in compared if all(more(i))], [i for i in compared if len(set(more(i))) == 2]
    need(set(longer) <= {45, 46, 567} and mixed == [326], "draft", f"longer here: {longer}, {mixed}")
    against = lambda i: f"{i} ({both(one[i])} against {before[i][0]} / {before[i][1]})"
    a, b = together(lemmas, [one[i] for i in short]), together(lemmas, [one[i] for i in kind])
    fits = [i for i in SECOND if two[i]["list"] <= LIMIT]
    need(not any(n["word by word"] <= LIMIT for n in two.values()), "draft", "two sides, word by word")
    other = [i for i in SECOND if (proofs[i, True].merge, proofs[i, True].edges) != (proofs[i, False].merge, proofs[i, False].edges)]
    need(other == [325], "draft", f"second proofs with another reducer: {other}")
    need(not proofs[325, True].edges, "draft", "325: added edges")
    left = [two[i]["left"] for i in SECOND]
    support = [f"{i}{' (two sides)' * second} the pair{'s' * (len(n['extra']) > 1)} {listed(n['extra'])}"
               for (i, second), n in sorted(found.items()) if n["extra"]]
    lines, results = (sum(getattr(x, y) for x in lemmas.values()) for y in ("lines", "results"))
    return [
        f"- **By two sides** {listed(fits)} have at most 60 by List ({listed(two[i]['list'] for i in fits)}). Word by word none has:",
        f"  {listed(SECOND)} have {listed(two[i]['word by word'] for i in SECOND)}.",
        f"  They use the reducer in the table, only 325 has another one, {braces(proofs[325, True].merge)} without added edges. For {listed(SECOND)}",
        f"  the two tables leave {listed(left)} words over.",
        f"- **New by List:** {listed(first)} have here their first proof with at most 60 in L012 to L015. {listed(known)} had one",
        f"  before, and {listed(ADOPTED)} are adopted.",
        f"- **Longer here** than before, by both columns: {', '.join(against(i) for i in longer)}.",
        f"  By List shorter and Word by word longer: {against(326)}.",
        f"- **All together:** the {len(short)} derivations with at most 60 by List have {a[0]} things to check, Word by word {a[1]}, if each lemma",
        f"  counts once. The {len(kind)} with at most 60 by the kinder count have {b[0]} and {b[1]} ({b[2]} by the kinder count).",
        f"- **The library** for everything has {max(x.shape for x in lemmas.values())} shapes and {len(lemmas)} lemmas with {lines} lines and {results} results.",
        f"- **Pairs that serve only the count of another path:** in {'; in '.join(support)}.",
    ]


def library(lemmas, text: str) -> list[str]:
    out, shapes = [], [ln for ln in text.split("\n") if ln.startswith("shape ")]
    for n, ln in enumerate(shapes, 1):
        out.append(ln)
        own = [x for x in lemmas.values() if x.shape == n]
        direct = {x.name: sorted({y for y in x.uses if y != x.name and not any(
            y in lemmas[z].uses for z in x.uses - {x.name, y})}, key=lambda y: int(y[1:])) for x in own}
        words = [f"{x.name} {ring_word(text, x.name)} ({x.lines}, {x.results}{', ' * bool(direct[x.name])}{' '.join(direct[x.name])})"
                 for x in own]
        for k in range(0, len(words), 4):
            out.append("   " + "; ".join(words[k:k + 4]))
    return out


def ring_word(text: str, name: str) -> str:
    return re.search(rf"^{name}\. ([abcd]+)", text, re.M)[1]


WIDTH = 118


def joined(lines) -> list[str]:
    """To save lines the draft has some lines of a file as one: the neighbours with "; " between them, and a case with its
    results with " -> " between them. The line breaks are the only difference."""
    out: list[str] = []
    here = ""
    for ln in lines:
        if not ln.startswith(" ") and not re.match(r"\d+: ", ln):
            here = ln
        if out and re.match(r"\d+: ", ln) and here == "neighbours" and out[-1] != here and len(out[-1]) + len(ln) + 2 <= WIDTH:
            out[-1] += "; " + ln
        elif ln.startswith("        ") and len(out[-1]) + len(ln.strip()) + 4 <= WIDTH:
            out[-1] += " -> " + ln.strip()
        else:
            out.append(ln)
    return out


def lemma_proofs(lemmas, found, text: str) -> list[str]:
    """The proofs of the lemmas that the printed derivations use."""
    used = set().union(*(found[i, False]["lemmas"] for i in PRINTED), found[PRINTED_SIDES, True]["lemmas"])
    out, on = [], False
    for ln in text.split("\n"):
        if m := re.match(r"(Q\d+)\.", ln):
            on = m[1] in used
        if on and ln and not ln.startswith("shape"):
            out.append(ln)
    return joined(out)


def printed(index: int, second: bool = False) -> list[str]:
    text = (FOLDER / file_name(index, second)).read_text(encoding="utf-8")
    if second:
        text = text[text.index("two sides\n"):]
    return joined([x for x in text.split("\n") if x.strip()])


def candidates(found) -> list[str]:
    more = [i for i in FIRST if found[i, False]["list"] > LIMIT]
    kind = {i: found[i, False]["kinder"] for i in more}
    low, near = [i for i in more if kind[i] <= LIMIT], [i for i in more if LIMIT < kind[i] < 65]
    rest = min(n for i, n in kind.items() if i not in low + near)
    return [f"{len(more)} configurations have a derivation with more than 60 things to check by List, given as List / Word by word:",
            ", ".join(f"{i} ({both(found[i, False])})" for i in more) + ".",
            f"By the kinder count, which decides nothing, {listed(low)} of them have at most 60, and {listed(near)}",
            f"have {listed(kind[i] for i in near)}; all others have {rest} or more."]


def in_l012() -> dict[str, tuple]:
    """The lemmas on parts printed in L012: name -> shape, word."""
    out, disc = {}, None
    for ln in marked((NOTES / "draft-L012-added-edges.md").read_text(encoding="utf-8"), "PARTS"):
        if m := re.fullmatch(r"shape S\d+, ring (\d+), (.*)", ln):
            disc = Disc(int(m[1]), read_lists(m[2].split("; ")))
        elif m := re.match(r"(P\d+)\. ([abcd]+)", ln):
            out[m[1]] = disc, m[2]
    need(len(out) == 35, "draft", f"L012 has {len(out)} lemmas")
    return out


def same_text(lemmas) -> list[str]:
    pairs = claims.same_lemmas(lemmas, in_l012())
    need(len(set(map(min, pairs))) == len({b for _, b in pairs}) == len(pairs), "draft", "the same lemma twice")
    return [f"{len(pairs)} of the {len(lemmas)} say the same as a lemma of L012, for the same shape and the same word:",
            ", ".join(f"{a} = {b}" for a, b in pairs) + "."]


def readings_text(proofs) -> list[str]:
    n = {key: claims.readings_used(p) for key, p in sorted(proofs.items())}
    name = lambda key: f"{'the second proof of ' * key[1]}{key[0]}"
    total = [sum(x[j] for x in n.values()) for j in range(4)]
    need(total[2] == total[3], "draft", "a line by symmetry that respects the reducer")
    return [f"Inside the steps {total[0]} references to a part or a step are read by a symmetry of K. For {total[1]} of them it does not respect",
            f"the reducer: {', '.join(f'{x[1]} in {name(key)}' for key, x in n.items() if x[1])}.",
            f"There are {total[2]} lines \"by symmetry\", one each in {listed(name(key) for key, x in n.items() if x[2])}, and none respects it."]


def triangle_text(cfgs, found) -> list[str]:
    n = {key: claims.triangle_words(cfgs[key[0] - 1], x["allowed"]) for key, x in found.items() if key[0] in claims.TRIANGLES}
    always = [i for i in claims.TRIANGLES if n[i, False][1:] == (0, 0)]
    need(all(n.get((i, True), n[i, False]) == n[i, False] for i in claims.TRIANGLES), "draft", "triangle: the second proofs")
    need(always == [29, 30, 31, 45, 326] and n[46, False][2] == 0 and n[11, False][:2] == (0, 0), "draft", f"triangle: {n}")
    return [f"In {listed(always)} every word that the reducer allows is of this form. In 46 it is not: p₁ and p₅ are merged, but",
            f"p₃ has colour a as well in {n[46, False][1]} of the {sum(n[46, False])} words. In 11 none is: p₁ and p₅ have different colours in all {n[11, False][2]} words."]


def old_text() -> list[str]:
    """The numbers of lines of the lists of L007, with those that justify the reducer."""
    with open(ROOT / "results" / "merge_chains.csv", encoding="utf-8", newline="") as f:
        n = {int(x["index"]): int(x["total_with_justification"]) for x in csv.DictReader(f)
             if x["proof"] == "merge-chains" and int(x["index"]) in ALL}
    need(set(n) == set(ALL), "draft", "merge_chains.csv")
    short = [i for i in ALL if n[i] <= LIMIT]
    middle = [i for i in ALL if LIMIT < n[i] <= 100]
    rest = [n[i] for i in ALL if n[i] > 100]
    return [f"By L007's own count of lines, with those that justify the reducer, {listed(short)} have {listed(n[i] for i in short)} and so at",
            f"most 60, {listed(middle)} have {listed(n[i] for i in middle)}, and the other {len(rest)} configurations have {min(rest)} to {max(rest)}."]


def reach_text(x: dict) -> list[str]:
    edges = ", ".join(f"{a}–{b}" for a, b in x["edges"])
    return [f"M has {x['words']} words. There are {x['merges']} non-crossing merges, the empty one included, that are safe by the tests C1, C3 and",
            f"C4 of L004. For each of them all largest sets of added edges were formed that are drawable with it, do not cross and have (a) and (b)",
            f"by the same tests, {x['sets']} sets in all. **None excludes all words of M. At least {x['fewest']} words of M are always allowed**, and",
            f"exactly {x['fewest']} for {braces(x['merge'])} with {edges}. Fewer edges allow more words."]


def sizes_text(sizes) -> list[str]:
    some = [f"{n} for {i}" for i, n in sorted(sizes.items()) if n]
    return [f"*Sizes of M:* {listed(some)}. For the other {sum(not n for n in sizes.values())} it is empty."]


def check_rules(proofs, found) -> None:
    """Section 5: which words extend, for all words that the reducer allows."""
    for i in (329, 31):
        left = {w for ln in proofs[i, False].sections["left over"] for w in ln.split()}
        for w in found[i, False]["allowed"]:
            l = dict(enumerate(w, 1))
            a, good = l[1], False
            for h in set("abcd") - {a}:
                pair = set("abcd") - {a, h}
                if i == 329:
                    good |= h in {l[4], l[5]} - {l[2], l[8]} and {l[6], l[10]} != pair
                else:
                    good |= h != l[4] and {l[2], l[6]} != pair and (l[8] != l[10] or l[8] == h)
            need(good == (w not in left), "rule", f"{i}: {w}")
            need(i != 31 or l[8] == l[10] or good, "rule", f"{i}: {w}")


def everything(lemmas, proofs, found, sizes, of_36) -> dict[str, list[str]]:
    """Mark -> the lines that stand there."""
    text = (FOLDER / "parts.txt").read_text(encoding="utf-8")
    out = {"HEAD": head(found), "TABLE": main_table(proofs, found, sizes), "NUMBERS": numbers(lemmas, proofs, found),
           "LIBRARY": library(lemmas, text), "LEMMAS": lemma_proofs(lemmas, found, text),
           **{f"FILE {i}": printed(i) for i in PRINTED}, f"SIDES {PRINTED_SIDES}": printed(PRINTED_SIDES, True),
           "CANDIDATES": candidates(found), "SIZES": sizes_text(sizes), "SAME": same_text(lemmas), "OLD": old_text(),
           "READINGS": readings_text(proofs), "TRIANGLE": triangle_text(parse(), found)}
    if of_36:
        out["REACH"] = reach_text(of_36)
    return out


def check_draft(lemmas, proofs, found, sizes, of_36, text: str | None = None) -> None:
    text = DRAFT.read_text(encoding="utf-8") if text is None else text
    check_rules(proofs, found)
    for name, lines in everything(lemmas, proofs, found, sizes, of_36).items():
        compare(text, name, lines)
    for name in re.findall(r"`((?:src|results|lemmas|notes)/[\w/.-]*)`", text) + [f"notes/{x}" for x in re.findall(r"\]\(([\w.-]+)\)", text)]:
        need((ROOT / name).exists(), "draft", f"{name} does not exist")
