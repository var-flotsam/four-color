"""Second ways and damage tests for src/check_proposed_lemmas.py.

Usage:  python -m src.test_proposed_lemmas        (about a minute; exit code 0 only if all is right)

1. Second ways. (a) The families, splits and results of the text are those of the drafts from which it was made: Lemmas F1 to F14 of
   notes/draft-L016-odd-fans.md, T1 to T5 of results/row_families/hextail-even.txt. (b) Every pattern of every word of a
   family has a swap of blocks of one type that gives a word that extends or is in an earlier family; the patterns are made in the way
   of src/test_odd_fans.py, and the cases of the text are not used. (c) Lemmas 4 and 5 against trying: whenever they say that a word
   extends, it does, for EVERY front and all labels, up to three couples.
2. Damage. False changes of the text in all places that are read, and of the program, must be refused. A change that is accepted
   has to be named in HARMLESS below, with the reason. A program error is no refusal.
"""
from __future__ import annotations

import itertools
import re
import sys
import time
import types
from collections import Counter

from . import check_odd_fans as odd
from . import check_proposed_lemmas as new
from . import check_row_families as rows
from .test_odd_fans import refuted

SHORT = 12                                          # rings up to 11 for fans, 12 for HexTail
REFUSED = (new.Rejected, odd.Rejected, rows.Rejected)
SEEN: Counter = Counter()


# --------------------------------------------------------------------------
# second ways
# --------------------------------------------------------------------------

def against_drafts(lemmas) -> None:
    draft = odd.DRAFT.read_text(encoding="utf-8")
    old = odd.families(draft)
    name = {n: f"F{i}" for i, n in enumerate(old, 1)}
    for n, f in old.items():
        L = lemmas[name[n]]
        new.need((f.front, f.labels, f.must, f.split.replace("|", "∣"), sorted(name[u] for u in f.uses)) ==
                 (L.front, L.labels, L.must, L.split, sorted(L.leads_to)), "draft L016", L.name, "is not", n)
        said = {(front, to) for c in L.cases for front, kind, to in c.results if kind == "E"}
        there = {front: colours for front, colours in odd.claims(draft, f)}
        new.need({f for f, _ in said} == set(there) and all(to in there[front] for front, to in said), "draft L016", L.name, "results")
    text = (rows.TABLES / rows.FAMILIES["HexTailEven"][0]).read_text(encoding="utf-8")
    there = rows.read_family("HexTailEven", text)
    blocks = re.split(r"\n(?=\d)", there["sec"]["LEMMAS"])
    for M, block in zip(there["lemmas"], blocks, strict=True):
        L = lemmas[f"T{M['n']}"]
        new.need((M["front"], M["labels"], M["split"]) == (L.front, [z for z in rows.SETS if L.allows(z)], L.split), "draft L019", L.name)
        said = {(front, to if kind == "E" else to[0]) for c in L.cases for front, kind, to in c.results}
        want = {(a, b.removeprefix("E ").replace("L", "T")) for a, b in re.findall(r"`([abcd]{8})` (E [abcd]{5}|L\d+)", block)}
        new.need(said == want, "draft L019", L.name, "results", said ^ want)


def by_all_swaps(lemmas, d: dict, m: int) -> int:
    x, settled, count = new.Model(d, m), set(), 0
    for L in (L for L in lemmas.values() if L.kind == x.kind):
        mine = L.words(m)
        for w in mine:
            count += 1
            new.need(x.extends(w) or refuted(w, L.split.replace("∣", "|"), lambda u: odd.standard(u) in settled or x.extends(u)), "all swaps", L.name, w)
        settled |= {odd.standard(w) for w in mine}
    return count


def lemmas_4_and_5(fan: dict, tail: dict) -> tuple[int, int]:
    """The conditions are written here once more, and `extends` tries all colours."""
    six = seven = 0
    for d, most in ((fan, 3), (tail, 2)):
        end, s = d["end"], d["s"]
        models = [new.Model(d, m) for m in range(most + 1)]
        for mid in itertools.product("abcd", repeat=s - 2):
            front = "b" + "".join(mid) + "a"
            if any(x == y for x, y in zip(front, front[1:])) or any(front[i - 1] == "a" for i in d["hub_ring"]):
                continue
            last = set()                            # the colours that the last vertex of the end piece can get
            for col in itertools.product("bcd", repeat=len(end)):
                c = dict(zip(end, col), h="a")
                if all(c[v] != (front[y - 1] if isinstance(y, int) else c[y]) for v, near in end.items() for y in near if y != "f"):
                    last.add(c["u"])
            for m, x in enumerate(models):
                for es in itertools.product("bcd", repeat=m):
                    if last - {"b"} or last and "b" in es:
                        six += 1
                        w = front + "".join(e + "a" for e in es)
                        new.need(x.extends(w), "Lemma 4", w)
    for m in range(4):
        x = new.Model(fan, m)
        for p, q, t, x0, x1, e in itertools.product("abcd", repeat=6):
            front = p + q + t + x0 + x1 + "a" + e
            if any(a == b for a, b in zip(front, front[1:])) or "a" in (p, q, t, e) or e == p:
                continue
            for run in range(m + 1):                # so many times a e behind the front, then L and labels
                for es in itertools.product("bcd", repeat=m - run):
                    if es and es[0] == e:
                        continue
                    L = es[0] if es else next(c for c in "bcd" if c not in (e, p))
                    if any(v1 not in ("a", t, x0, x1) and v2 not in ("a", x1, v1, L) for v1 in "bcd" for v2 in "bcd"):
                        seven += 1
                        w = front + ("a" + e) * run + "".join(y + "a" for y in es)
                        new.need(len(w) == x.r and x.extends(w), "Lemma 5", w)
    return six, seven


# --------------------------------------------------------------------------
# damage
# --------------------------------------------------------------------------

# changes that leave a true statement: (lemma, the changed piece)
HARMLESS = {
    *((f"T{i}", "labels b, c, d") for i in (1, 2)),  # these two lemmas hold for the label b too
    ("F4", "case 2: swap x₂ for x₀"),               # x₂ is in the block of x₀ there
    *(("BLOCKS", f"2 -> 3 in '1, 2' of | 4 | {x} | 1, 2 |") for x in ("8 | x, h, u | w, y", "8 + 2j | x, h, f₂ⱼ | u, y")),  # 3 is there too
    ("K8", "a -> d in 'abcadb' of | bcbdcdba | ad ∣ bc | {123, 7} {4, 6} {5} {8} | T1 (2) | {123, 7} | cbcdcdca | abcadb |"),  # d fits for h too
    *((name, f"{change} of | {row} |") for name, change, row in (  # another name for the same arc
        ("K3", "q -> t in 'x₂ with q'", "dcbadca | ad ∣ bc | x₂ with q | x₀, x₁ | dcbdaca | acdb"),
        ("K3", "p -> q in 'x₁ with p'", "dcbadba | ab ∣ cd | x₁ with p | x₂, x₃ | dcbadab | acbc"),
        ("K3", "₀ -> ₁ in 'x₀ alone'", "dcdacda | ac ∣ bd | x₀ alone | x₀, x₁ | dcdcada | abcb"),
        ("K3", "₀ -> ₁ in 'x₀ with q'", "dcdacda | ac ∣ bd | x₀ with q | t | dcbacda | adbc"),
        ("K3", "₁ -> ₂ in 'x₁ with q'", "dcbacba | ad ∣ bc | x₁ with q | x₀ | dcbdcba | below"),
        ("K3", "q -> t in 'x₁ with q'", "dcbacba | ad ∣ bc | x₁ with q | x₀ | dcbdcba | below")))}


def refused(run, what: str) -> bool:
    try:
        run()
    except Exception as err:
        if type(err).__name__ != "Rejected":
            raise
        SEEN[str(err).split(":")[0]] += 1
        return True
    return False


def quick(text: str) -> None:
    new.check(text, SHORT, say=lambda s: None, configurations=False, general=False)


def turned(letter: str, among: str = "abcd") -> str:
    return among[among.index(letter) - 1]


def changes_of_lemmas(text: str):
    """(what, new text) for the 19 lemmas."""
    for m in re.finditer(r"^\*\*Lemma ([FT]\d+)\.\*\*.*?∎", text, re.S | re.M):
        name, body, a = m[1], m[0], m.start()
        put = lambda i, j, by: text[:a + i] + by + text[a + j:]
        for r in re.finditer(r"`([abcd]+)`(?:\s+→\s+[ER]\s+([abcd]+))?", body):         # every letter of fronts and colours
            for g in (1, 2):
                for i in range(r.start(g), r.end(g)) if r[g] else ():
                    yield name, f"letter {i - r.start(g) + 1} of {r[g]}", put(i, i + 1, turned(body[i]))
        for r in re.finditer(r"(?<=[eg] = )[bcd]", body):                         # the colours e and g after R
            yield name, f"{body[r.start() - 4]} = {turned(r[0])}", put(r.start(), r.end(), turned(r[0]))
        head = body.split("\n")[0]
        for r in re.finditer(r"(?<=labels )[bcd](?:, [bcd])*", head):
            for less in ("b, c", "c, d", "b, c, d", "b"):
                if less != r[0]:
                    yield name, f"labels {less}", put(r.start(), r.end(), less)
        if ", at least one d" in head:
            i = head.index(", at least one d")
            yield name, "at least one d left out", put(i, i + len(", at least one d"), "")
        for split in {"ab ∣ cd", "ac ∣ bd", "ad ∣ bc"}:
            i = head.index("∣") - 3
            if split != head[i:i + 7]:
                yield name, f"split {split}", put(i, i + 7, split)
        arcs = head.split("arcs ")[1].split(" · ")
        i = head.index(" · ")
        yield name, "two arcs joined", put(i, i + 3, "")
        cases = list(re.finditer(r"^- \((\d+)\) \*\*(.+?)\*\*.*?(?=^- \(|\Z)", body, re.S | re.M))
        for n, c in enumerate(cases):
            left = body[:c.start()] + body[c.end():]
            count = itertools.count(1)
            left = re.sub(r"^- \(\d+\)", lambda _: f"- ({next(count)})", left, flags=re.M)
            if n < len(cases) - 1:
                yield name, f"case {n + 1} left out", text[:a] + left + ("" if left.endswith("∎") else " ∎") + text[m.end():]
            i, j, said = c.start(2), c.end(2), c[2]
            if " with " in said:
                other = said.replace(" not with ", " with ") if " not with " in said else said.replace(" with ", " not with ").replace(" only", "")
                yield name, f"case {n + 1}: {other}", put(i, j, other)
            for old, by in ((" alone", " with p"), (" only", "")):
                if old in said and name[0] == "F":
                    yield name, f"case {n + 1}: {said.replace(old, by)}", put(i, j, said.replace(old, by))
        for n, r in enumerate(re.finditer(r"(?<=Swap )([^:]+)(?=:)", body), 1):
            for by in ("x₀", "x₁", "x₂", "q", "t") if name[0] == "F" else "1246":
                arc = next((x for x in arcs if by in x), "")          # another name for the same arc says the same
                if r[0] not in arc:
                    yield name, f"case {n}: swap {by} for {r[0]}", put(r.start(), r.end(), by)
        for r in re.finditer(r"→\s+([FT])(\d+)", body):
            for by in (int(r[2]) + 1, int(r[2]) - 1):
                yield name, f"leads to {r[1]}{by}", put(r.start(2), r.end(2), str(by))


def changes_of_tables(text: str):
    """Every row left out, and every cell of a row changed at one place."""
    for name in re.findall(r"<!-- BEGIN (\S.*?) -->", text):
        if name in ("BOX", "ADOPTION", "FIGURE 344"):
            continue
        part = new.marked(text, name)
        at = text.index(part, text.index(f"<!-- BEGIN {name} -->"))
        for r in list(re.finditer(r"^\|.*\|$", part, re.M))[2:]:
            a, b = at + r.start(), at + r.end()
            yield name, f"left out: {r[0]}", text[:a] + text[b + 1:]
            for c in re.finditer(r"(?<=\| )[^|]+(?= \|)", r[0]):
                cell = c[0]
                spots = [m for m in re.finditer(r"[a-d](?![₀-₉])|[ptq](?![a-z])|\d|[₀-₉]|always|below|with|∅|–(?!\d|[a-zf])", cell)]
                if name == "K3-WORDS" and cell == "–" or name in ("REDUCER-A", "REDUCER-B", "FAMILIES") and not spots:
                    spots = []
                for m in spots:
                    x = m[0]
                    by = turned(x) if x in "abcd" else {"p": "q", "q": "t", "t": "p", "always": "never", "below": "acdb", "with": "not with",
                                                       "∅": "{b}", "–": "= "}.get(x) or (str((int(x) + 1) % 10) if x in "0123456789" else new.SUB[(new.SUB.index(x) + 1) % 10])
                    i = a + c.start() + m.start()
                    yield name, f"{x} -> {by} in {cell!r} of {r[0]}", text[:i] + by + text[i + len(x):]


def damage_text(text: str) -> list[str]:
    """Returns what the section "Check" of the text has to say about the numbers."""
    count, accepted = Counter(), []
    for kind, changes in (("lemmas", changes_of_lemmas(text)), ("tables", changes_of_tables(text))):
        for where, what, changed in changes:
            new.need(changed != text, "test", "nothing changed", where, what)
            if refused(lambda: quick(changed), what):
                count[kind] += 1
            else:
                accepted.append((where, what))
    for x in accepted:
        print("  accepted:", *x)
    new.need(set(accepted) == HARMLESS, "test", "accepted and not named as harmless, or the other way round:", set(accepted) ^ HARMLESS)
    print(f"damage: {count['lemmas']} false changes of the lemmas and {count['tables']} of the tables refused, {len(accepted)} harmless ones accepted", flush=True)
    n = 0
    for old, by in (("2, 324, 622 (Theorem A", "2, 324, 633 (Theorem A"), ("2, 324, 622 (Theorem A", "2, 324, 567 (Theorem A"), ("324, 622 (Theorem A, k = 3, 5, 7", "622, 324 (Theorem A, k = 3, 5, 7"),
                    ("8, 344 (Theorem B", "8, 38 (Theorem B"), ("8, 344 (Theorem B", "5, 344 (Theorem B"), ("8, 344 (Theorem B", "8, 329 (Theorem B"),
                    ("k = 3, 5, 7)", "k = 3, 5, 9)"), ("Let k ≥ 3 be odd", "Let k ≥ 3"), ("Let N ≥ 6 be even", "Let N ≥ 6"),
                    ("**Theorem A.** *Let", "**Theorem A.** *It is false that: Let"), ("lists of neighbours.*", "lists of neighbours, but for N = 8.*")):
        new.need(text.count(old) == 1, "test", old, "is not there once")
        new.need(refused(lambda: new.check(text.replace(old, by), SHORT, say=lambda s: None, general=False), by), "test", "accepted:", by)
        n += 1
    figure = new.marked(text, "FIGURE 344")
    for i in [i for i, c in enumerate(figure) if c in "xyzwuhf/\\"]:
        n += 1
        at = text.index(figure) + i
        new.need(refused(lambda: quick(text[:at] + "?" + text[at + 1:]), "figure"), "test", "accepted: figure, place", i)
    print(f"damage: {n} false changes of the statements, the numbers of configurations and the picture of 344 refused", flush=True)
    return [f"{count['lemmas']} false changes of the lemmas", f"{count['tables']} of the tables", f"{n} of the statements", f"{len(accepted)} changes that leave"]


# (old, new) in src/check_proposed_lemmas.py; each makes the program false
PROGRAM = [
    ("return len(self.block(m[1])) == 1", "return len(self.block(m[1])) >= 1"),
    ("return (other in self.block(m[1])) != bool(m[2])", "return (other in self.block(m[1])) == bool(m[2])"),
    ("return self.block(m[1]) == {self.at[self.place(m[1])], other}", "return other in self.block(m[1])"),
    ("(colours[-1] != p or p in tail[::2])", "colours[-1] != p"),
    ("for i, y in enumerate(P.blocks) if y == b]) for b", "for i, y in enumerate(P.blocks) if y <= b]) for b"),
    ("need(case == f\"{L.name} ({n + 1})\"", "need(case == f\"{L.name} ({n})\""),
    ('hub=[1, 2, 3, "v1", "v2", "u"], hub_ring=[1, 2, 3]', 'hub=[1, 2, "v1", "v2", "u"], hub_ring=[1, 2]'),
    ('"v2": ["h", "v1", 5, 6, "u"]', '"v2": ["h", "v1", 5, 7, "u"]'),
    ("ring == {4, *range(x.d[\"s\"], x.r + 1, 2)}", "ring == {4, *range(x.d[\"s\"] + 2, x.r + 1, 2)}"),
    ("(L.number >= 6 or", "(L.number >= 7 or"),
    ("if any(li[\"swap\"] == list(X)", "if t or any(li[\"swap\"] == list(X)"),
    ("colours[1] != L and self.colour(u", "colours[1] == L and self.colour(u"),
]


def damage_program(text: str) -> None:
    source = open(new.__file__, encoding="utf-8").read()
    for old, by in PROGRAM:
        new.need(source.count(old) == 1, "test", "not once in the program:", old)
        copy = types.ModuleType("src.changed")
        copy.__file__, copy.__package__ = new.__file__, "src"
        exec(compile(source.replace(old, by), "changed", "exec"), copy.__dict__)
        new.need(refused(lambda: copy.check(text, SHORT, say=lambda s: None, configurations=False, general=False), by), "test", "accepted:", old, "->", by)
    print(f"damage: {len(PROGRAM)} false changes of the program refused", flush=True)


def main() -> int:
    t = time.time()
    try:
        text = new.text_path().read_text(encoding="utf-8")
        quick(text)
        lemmas = new.read_lemmas(text)
        against_drafts(lemmas)
        print("the families, splits and results are those of the drafts L016 and L019", flush=True)
        fan, tail = new.fan_family(), new.hextail_family(text)
        for d, most in ((fan, 4), (tail, 3)):
            print(f"{d['key']}: {[by_all_swaps(lemmas, d, m) for m in range(most + 1)]} words for m = 0 to {most} refuted by trying all swaps; {time.time() - t:.0f} s", flush=True)
        print("Lemmas 4 and 5: %d and %d words tried; %.0f s" % (*lemmas_4_and_5(fan, tail), time.time() - t), flush=True)
        damage_program(text)
        said = damage_text(text)
        flat = " ".join(text.split())
        for s in said:
            new.need(s in flat, "test", "the text does not say:", s)
    except REFUSED as err:
        print("FAILED", err)
        return 1
    print("reasons:", ", ".join(f"{k} {v}" for k, v in sorted(SEEN.items())))
    print(f"ok, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main())
