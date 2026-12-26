"""Check notes/proposed-lemma-odd-fans.md: Theorem A (a hub with an odd number k of fives) and Theorem B (HexTail, even hub).

Usage:
  python -m src.check_proposed_lemmas [rmax]        lemmas followed for rings with at most rmax vertices, default 17 (some seconds)

The exit code is 0 only if all is right. The text is looked for in notes/, and after it has been moved as lemmas/L*-odd-fans.md.

READ FROM THE TEXT: everything between marks BEGIN and END but the box at the head and the last section; of every lemma F1 to F14 and
T1 to T5 the front, the labels, the split, the arcs, the condition of every case, the swap and every result "`front` -> ..."; the
paragraphs of Theorems A and B, word by word; the numbers under "Covers"; with rmax = 17 the number of pairs under "Check". NOT READ, so
that a false change is accepted: all other prose, that is, the definitions, the reasons in the cases, Lemmas 1 to 7 with their proofs,
the wording of (K) and (S1) to (S2′), and the pictures but that of configuration 344. What the program knows of these is written once
more below, by hand.

What is done:
  1 configurations  For each number under "Covers" the configuration of data/rsst/unavoidable.conf is found to be Fan(k) or HexTail.
                    The rest runs on the matrix of the RSST file: the merge of (S2), (S2′) is safe by Lemma C of L004; every word that
                    these allow extends or belongs to a family; every word of every family, for every pattern, is led by the cases of the
                    text to a word that extends on this matrix (all colours tried) or to a family with a smaller number. Apart from
                    this the checker of Stage 1 (src/reducibility.py) is run: it has to find the configuration D-reducible.
  2 sizes           The same lemmas for every size up to rmax, with the claims E and R tested as the text defines them; the
                    circuits, paths, trees and tables of sections 3, 4, 11 and 12; (P1) to (P3) and the pattern of Lemma 3 up to 14 arcs.
  3 without a size  Second proofs of Lemmas F1 to F14 and T1 to T5 for ALL sizes at once: the program collects swaps that are right for
                    every set of labels, and makes the crossing test of notes/draft-L019-rows-of-fives.md, section 5. Its swaps are not
                    always those of the text. That this test is enough is a hand proof there.
Code of src/check_odd_fans.py and src/check_row_families.py is used. src/test_proposed_lemmas.py has second ways and damage.
"""
from __future__ import annotations

import itertools
import re
import sys
import time
from pathlib import Path

from . import check_odd_fans as odd
from . import check_row_families as rows
from .reducibility import extendable_ids, kempe_orbits, maximal_consistent
from .rsst_format import parse
from .stage3_small_identities import partition_is_safe

ROOT = Path(__file__).resolve().parent.parent
RMAX = 17
SUB = "₀₁₂₃₄₅₆₇₈₉"
FAN_NAMES = ["p", "q", "t", "x₀", "x₁", "x₂", "x₃"]
LEMMAS = [f"F{i}" for i in range(1, 15)] + [f"T{i}" for i in range(1, 6)]


class Rejected(Exception):
    pass


def need(ok, reason: str, *what) -> None:
    if not ok:
        raise Rejected(reason + ": " + " ".join(map(str, what)))


def text_path() -> Path:
    here = ROOT / "notes" / "proposed-lemma-odd-fans.md"
    found = [here] if here.exists() else sorted((ROOT / "lemmas").glob("L*-odd-fans.md"))
    need(len(found) == 1, "text", "not one file:", found)
    return found[0]


# --------------------------------------------------------------------------
# reading
# --------------------------------------------------------------------------

def marked(text: str, name: str) -> str:
    a, b = f"<!-- BEGIN {name} -->\n", f"\n<!-- END {name} -->"
    need(text.count(a) == text.count(b) == 1 and text.index(a) < text.index(b), "marks", name)
    return text[text.index(a) + len(a):text.index(b)]


def table(text: str, name: str, head: str) -> list[list[str]]:
    lines = marked(text, name).split("\n")
    need(lines[0] == head and set(lines[1]) <= set("|-"), "table", name, "head")
    out = [[x.strip() for x in ln.strip()[1:-1].split("|")] for ln in lines[2:]]
    need(all(ln.startswith("|") and ln.endswith("|") for ln in lines) and {len(r) for r in out} == {head.count("|") - 1}, "table", name, "cells")
    return out


def fan_family() -> dict:
    """Fan(k), k = 3 + 2m, in the form of src/check_row_families.py: ring p q t x0 .. xk = 1 .. k + 4, front of 7; v1, v2, v3 is the end
    piece, with v3 called u; v4, v5, ... are the row f1, f2, ..."""
    return dict(key="Fan", s=7, N0=6, end={"v1": ["h", 3, 4, 5, "v2"], "v2": ["h", "v1", 5, 6, "u"], "u": ["h", "v2", 6, 7, "f"]},
                hub=[1, 2, 3, "v1", "v2", "u"], hub_ring=[1, 2, 3], lemmas=[])


def hextail_family(text: str) -> dict:
    """HexTail with N = 6 + 2m; the lists of neighbours are those of the text."""
    end = {a: rows.names(b.replace("f₁", "f")) for a, b in table(text, "END", "| vertex | neighbours in cyclic order |")}
    need(list(end) == ["x", "y", "z", "w", "u", "h"], "table", "END")
    hub = end.pop("h")
    need(hub[-3:] == ["f", "…", "f₂ₘ"], "table", "END: h")
    sec = {}
    for name, head in (("RING", "| one of | one of | path between them | on one side | on the other side |"),
                       ("ARMS", "| one of | and | path between them | on one side | on the other side |"),
                       ("BLOCKS", "| pair | and | path between them | on one side | on the other side |")):
        inside = {*end, "h", "fᵢ", "f₂ⱼ"}
        for one, two, *others in table(text, name, head):
            need(all(re.fullmatch("[1-8]", v) for v in one.split(", ")) and (two in ("8 + i", "8 + 2j") or all(re.fullmatch("[1-8]", v) for v in two.split(", ")))
                 and all(v in inside or re.fullmatch("[1-8]", v) for x in others for v in x.split(", ")), "table", name, "names", one, two, others)
        sec[name] = marked(text, name).replace("8 + 2j", "s + 2j")
    arms = table(text, "ARMS", "| one of | and | path between them | on one side | on the other side |")
    need(all(r[1] == "8 + i" and r[2].endswith(", h, fᵢ") and r[4] == "1, 2" for r in arms), "table", "ARMS")
    sec["ARMS"] = "\n".join(["|||", "|||"] + [f"| {r[0]} | {r[2].removesuffix(', fᵢ')} | {r[3]} |" for r in arms])
    return dict(key="HexTailEven", s=8, N0=6, end=end, hub=hub[:-3], hub_ring=[x for x in hub if isinstance(x, int)], lemmas=[], sec=sec,
                gives=["gives", "{4, 8, 10, …, r}", "2 ≠ 4, 4 ≠ 6"])


class Case:
    def __init__(self, condition: str, swap: list[str], results: list[tuple]):
        self.condition, self.swap, self.results = condition, swap, results


class Lemma:
    def __init__(self, name, front, labels, must, split, arcs, cases):
        self.name, self.front, self.labels, self.must, self.split, self.arcs, self.cases = name, front, labels, must, split, arcs, cases
        self.kind, self.number = name[0], int(name[1:])

    def allows(self, labels) -> bool:
        return set(labels) <= set(self.labels) and (not self.must or self.must in labels)

    def words(self, m: int) -> list[str]:
        return [self.front + "".join(e + "a" for e in es) for es in itertools.product(self.labels, repeat=m) if self.allows(es)]

    @property
    def leads_to(self) -> list[str]:
        return sorted({t for c in self.cases for _, kind, to in c.results if kind == "to" for t in to}, key=lambda n: int(n[1:]))


SPLIT = r"a[bcd] ∣ [bcd]{2}"
LABELS = r"labels ([bcd](?:, [bcd])*)(?:, at least one ([bcd]))?"
RESULT = re.compile(r"`([abcd]+)` → (?:([ER]) ([abcd]+)|([FT]\d+(?: or [FT]\d+)*))(?![\w`])")


def read_lemmas(text: str) -> dict[str, Lemma]:
    flat = " ".join(text.split())
    out = {}
    starts = [m.start() for m in re.finditer(r"\*\*Lemma [FT]\d+\.\*\*", flat)]
    need(len(starts) == len(LEMMAS), "lemma", "their number is", len(starts))
    for a in starts:
        body = flat[a:flat.index("∎", a)]
        need(body.count("**Lemma") == 1, "lemma", "without an end", body[:60])
        m = re.match(rf"\*\*Lemma ([FT]\d+)\.\*\* `([abcd]+)`, {LABELS}; ({SPLIT}); arcs ([^-]+?) - \(1\) ", body)
        need(m, "lemma", "head not readable", body[:140])
        parts = re.split(r" - \((\d+)\) ", body)
        need([int(x) for x in parts[1::2]] == list(range(1, len(parts) // 2 + 1)), "lemma", m[1], "numbers of the cases")
        cases = []
        for part in parts[2::2]:
            c = re.match(r"\*\*([^*]+?)\.?\*\* ", part)
            need(c, "lemma", m[1], "no condition", part)
            s = re.findall(r"Swap ([^:.]+):", part)
            found = [(r[1], r[2] or "to", r[3] or tuple(r[4].split(" or "))) for r in RESULT.finditer(part)]
            for r in RESULT.finditer(part):
                if r[2] == "R":                     # the colours e and g of Lemma 5; g is the only letter of a label that is not e
                    c5 = re.match(r" \(e = ([bcd]), g = ([bcd])\)", part[r.end():])
                    need(c5 and c5[1] == r[1][-1] and set(m[3].split(", ")) == {*c5.groups()} and r[1][0] not in c5.groups(), "lemma", m[1], "e and g", part)
            need(len(s) == 1 and found and len(found) == part.count("→"), "lemma", m[1], "swap or result not readable", part)
            cases.append(Case(c[1], s[0].split(" and "), found))
        need(cases[-1].condition == "Otherwise" and all(c.condition != "Otherwise" for c in cases[:-1]), "lemma", m[1], "the last case")
        need(m[1] not in out, "lemma", m[1], "twice")
        out[m[1]] = Lemma(m[1], m[2], m[3].split(", "), m[4], m[5], m[6], cases)
    need(list(out) == LEMMAS, "lemma", "names", list(out))
    for L in out.values():
        need(len(L.front) == (7 if L.kind == "F" else 8) and L.front[-1] == "a" and L.front[0] != "a"
             and all(x != y for x, y in zip(L.front, L.front[1:])), "lemma", L.name, "front")
        need(all(t[0] == L.kind and t in out and int(t[1:]) < L.number for t in L.leads_to), "circle", L.name, "leads to", L.leads_to)
        names = FAN_NAMES if L.kind == "F" else list("12345678")
        arcs = rows.arcs_of(L.front, L.split[:2])
        want = " · ".join("".join(names[i - 1] for i in a) for a in arcs) + "…"
        need(L.arcs == want, "arcs", L.name, "are", want)
    return out


# --------------------------------------------------------------------------
# a configuration of any size, and what the results claim
# --------------------------------------------------------------------------

class Model:
    """K with its ring for one m. `adj` has the lists of the vertices of K; the colours are tried in the order of `order`."""

    def __init__(self, d: dict, m: int, adj: dict | None = None):
        self.d, self.m, self.kind = d, m, "F" if d["key"] == "Fan" else "T"
        built, self.r = rows.build(d, m)
        self.adj = adj or built
        self.order = ["h", *d["end"], *(f"f{i}" for i in range(1, 2 * m + 1))]
        need(set(self.order) == set(self.adj), "model", "vertices")
        self.known: dict[str, bool] = {}

    def colour(self, w: str, fixed: str = "", some: str = "") -> dict | None:
        """Colours of K that fit the word w; the first are `fixed`."""
        col = {}

        def go(i):
            if i == len(self.order):
                return True
            v = self.order[i]
            bad = {w[x - 1] if isinstance(x, int) else col.get(x) for x in self.adj[v]}
            for c in fixed[i] if i < len(fixed) else "abcd":
                if c not in bad:
                    col[v] = c
                    if go(i + 1):
                        return True
                    del col[v]
            return False
        return dict(col) if go(0) else None

    def extends(self, w: str) -> bool:
        w = odd.standard(w)
        if w not in self.known:
            self.known[w] = self.colour(w) is not None
        return self.known[w]

    def claim(self, u: str, kind: str, colours: str) -> bool:
        """Whether E or R holds for the word u as sections 7 and 8 define them, and u then extends with these colours."""
        front, p = u[:self.d["s"]], u[0]
        if kind == "E":
            col = dict(zip(self.d["end"], colours), h="a")
            if len(colours) != len(self.d["end"]) or any(front[i - 1] == "a" for i in self.d["hub_ring"]):
                return False
            for v, near in self.d["end"].items():
                if any(col[v] == (front[y - 1] if isinstance(y, int) else col[y]) for y in near if y != "f"):
                    return False
            tail = u[self.d["s"]:]
            ok = set(tail[1::2]) <= {"a"} and front[-1] == "a" and (colours[-1] != p or p in tail[::2])
            return ok and self.colour(u, "a" + colours) is not None
        if self.kind != "F" or len(colours) != 2:
            return False
        e = u[6]                                    # R: Lemma 5
        at = next((i for i in range(7, len(u)) if u[i] not in ("a", e)), None)
        end = len(u) if at is None else at
        if e in ("a", p) or any(u[i] != ("a" if i % 2 else e) for i in range(5, end)) or at is not None and (at % 2 == 0 or set(u[at + 1::2]) != {"a"}):
            return False
        L = u[at] if at is not None else next(c for c in "bcd" if c not in (e, p))
        rest = next(c for c in "bcd" if c not in (e, L))
        run = "".join(L if i % 2 == 0 else rest for i in range(end - 6))
        return colours[1] != L and self.colour(u, "a" + colours + run + (rest + e if at is not None else "")) is not None


# --------------------------------------------------------------------------
# conditions and swaps
# --------------------------------------------------------------------------

class Pattern:
    """A word, a split and a pattern. `blocks` is the block number of every arc."""

    def __init__(self, w: str, split: str, arcs, blocks, kind: str):
        self.w, self.split, self.arcs, self.blocks, self.kind = w, split, arcs, blocks, kind
        self.at = {y: i for i, a in enumerate(arcs) for y in a}

    def place(self, name: str) -> int:
        if name == "L":
            found = next((i for i in range(7, len(self.w), 2) if self.w[i] not in self.split[:2]), None)
            need(self.kind == "F" and found is not None, "case", self.w, "there is no label L")
            return found + 1
        if self.kind == "T":
            need(re.fullmatch("[1-8]", name), "case", "no vertex", name)
            return int(name)
        if name in FAN_NAMES:
            return FAN_NAMES.index(name) + 1
        m = re.fullmatch(f"x([{SUB}]+)", name)
        need(m and int(m[1].translate(str.maketrans(SUB, "0123456789"))) + 4 <= len(self.w), "case", "no vertex", name)
        return int(m[1].translate(str.maketrans(SUB, "0123456789"))) + 4

    def block(self, name: str) -> frozenset:
        """The numbers of the arcs in the block of this vertex."""
        b = self.blocks[self.at[self.place(name)]]
        return frozenset(i for i, x in enumerate(self.blocks) if x == b)

    def holds(self, condition: str) -> bool:
        if " and " in condition:
            return all(self.holds(c) for c in condition.split(" and "))
        if condition.lower() == "otherwise":
            return True
        if m := re.fullmatch(r"(\S+) alone", condition):
            return len(self.block(m[1])) == 1
        m = re.fullmatch(r"(\S+) (not )?with (\S+?)( only)?", condition)
        need(m and not (m[2] and m[4]), "case", "condition not readable:", condition)
        other = self.at[self.place(m[3])]
        if m[4]:
            return self.block(m[1]) == {self.at[self.place(m[1])], other}
        return (other in self.block(m[1])) != bool(m[2])

    def swap(self, names) -> tuple[str, frozenset]:
        arcs = frozenset().union(*(self.block(n) for n in names))
        need(len({i % 2 for i in arcs}) < 2, "swap", self.w, "blocks of two types", names)
        return rows.swapped(self.w, self.arcs, arcs, self.split[:2]), frozenset(y for i in arcs for y in self.arcs[i])


def every_pattern(w: str, split: str, kind: str):
    arcs = rows.word_arcs(w, split[:2])
    need(arcs, "split", w, split, "only one pair occurs")
    for blocks in rows.patterns(len(arcs)):
        yield Pattern(w, split, arcs, blocks, kind)


def follow(model: Model, lemmas: dict[str, Lemma], used: dict, claims: bool = True) -> tuple[int, int]:
    """Every word of every family, every pattern: the first case that applies, its swap, and one of its results. With `claims` the
    results E, R are tested as the text defines them; else it is only tried whether the new word extends."""
    words = pairs = 0
    for L in lemmas.values():
        if L.kind != model.kind:
            continue
        for w in L.words(model.m):
            words += 1
            seen = {}
            for P in every_pattern(w, L.split, L.kind):
                pairs += 1
                n = next(i for i, c in enumerate(L.cases) if P.holds(c.condition))
                case = L.cases[n]
                u, _ = P.swap(case.swap)
                if (n, u) not in seen:
                    seen[n, u] = result(model, lemmas, case, u, claims)
                need(seen[n, u] is not None, "result", L.name, f"case {n + 1}", w, "->", u, "is not as the text says")
                used.setdefault((L.name, n), set()).add(seen[n, u])
    return words, pairs


def result(model: Model, lemmas, case: Case, u: str, claims: bool) -> int | tuple | None:
    """Which of the results of the case holds for the new word u."""
    s = model.d["s"]
    for i, (front, kind, to) in enumerate(case.results):
        if u[:s] != front:
            continue
        if kind == "to":
            for t in to:
                if lemmas[t].front == front and set(u[s + 1::2]) <= {"a"} and lemmas[t].allows(u[s::2]):
                    return i, t
        elif model.claim(u, kind, to) if claims else model.extends(u):
            return i, kind
    return None


# --------------------------------------------------------------------------
# the special forms (S2) and (S2′)
# --------------------------------------------------------------------------

def check_reducers(text: str, models: list[Model]) -> None:
    """The sets M and the trees of sections 4 and 12."""
    said = {x: table(text, f"REDUCER-{x}", "| M | Tree | |") for x in "AB"}
    need(all(len(rows_) == 1 for rows_ in said.values()), "tree", "table")
    said = {x: rows_[0] for x, rows_ in said.items()}
    need(said["A"][2] == "i = 3, 5, …, k" and said["B"][2] == "j = 1, 2, …, m", "tree", "table")
    for x in models:
        fan = x.kind == "F"
        run = range(3, 2 * x.m + 4, 2) if fan else range(1, x.m + 1)

        def vertices(token: str) -> list:
            """the vertices of T that a name of the table stands for, one for every i or j"""
            if not re.search("[ᵢⱼ]|2j", token):
                run_ = [None]
            else:
                run_ = run
            out = []
            for i in run_:
                if fan:
                    n = {"v₁": 1, "vᵢ": i}.get(token)
                    y = {"h": "h", "x₀": 4, "xᵢ": i and i + 4}.get(token) if n is None else ("v1", "v2", "u")[n - 1] if n < 4 else f"f{n - 3}"
                else:
                    y = {"f₂ⱼ": i and f"f{2 * i}", "8 + 2j": i and 8 + 2 * i, "4": 4, "8": 8}.get(token, token if token in x.adj else None)
                need(y is not None, "tree", "unknown vertex", token)
                out.append(y)
            return out

        M, tree = said["A" if fan else "B"][0].split(", "), said["A" if fan else "B"][1].split(", ")
        V = {y for t in M for y in vertices(t)}
        edges = set()
        for e in tree:
            a, b = map(vertices, e.split("–"))
            n = max(len(a), len(b))
            if re.search("[ᵢⱼ]|2j", e):
                edges |= {frozenset(p) for p in zip(a * (n if len(a) == 1 else 1), b * (n if len(b) == 1 else 1))} if a and b else set()
            else:
                edges.add(frozenset((a[0], b[0])))
        inside = {frozenset((v, y)) for v in V if v in x.adj for y in x.adj[v] if y in V}
        need(edges == inside and len(edges) == len(V) - 1, "tree", x.d["key"], x.m, "edges within M", edges ^ inside)
        part = {"h"}
        for _ in edges:
            part |= {y for e in edges if e & part for y in e}
        need(part == V, "tree", x.d["key"], x.m, "is not connected")
        ring = {y for y in V if isinstance(y, int)}
        need(ring == {4, *range(x.d["s"], x.r + 1, 2)}, "tree", x.d["key"], x.m, "ring vertices of M", ring)
        near_ = {y for v in V if v in x.adj for y in x.adj[v] if isinstance(y, int)} - ring
        need(near_ >= ({1, 2, 3} if fan else {1, 2, 3, 5, 6, 7}), "tree", x.d["key"], x.m, "(S2), (S2′): neighbours of M", near_)


def allowed(x: Model) -> list[str]:
    """The words that (S2), (S2′) allow, with p = d, q = c for Theorem A and b, c at 1, 2 for Theorem B."""
    s, out = x.d["s"], []
    first = "dc" if x.kind == "F" else "bc"
    for mid in itertools.product("bcd", repeat=s - 4 + x.m):
        front = first + mid[0] + "a" + "".join(mid[1:s - 4]) + "a"
        if all(a != b for a, b in zip(front, front[1:])):
            out.append(front + "".join(c + "a" for c in mid[s - 4:]))
    return out


def check_fronts(text: str, fan: Model, tail: Model, lemmas) -> None:
    """The tables FRONTS and FRONTS-B, for the front alone (m = 0)."""
    F = rows.Family(fan.d)
    said = {r[0]: r[1:] for r in table(text, "FRONTS", "| Front | Σ | v₁ v₂ v₃ | Extends | Left over |")}
    need(sorted(said) == allowed(fan) == list(said), "fronts", "Theorem A: the fronts")
    left = []
    for f, (sigma, colours, when, names) in said.items():
        U = F.U(f, "a")
        need(sigma == ("{" + ", ".join(sorted(U)) + "}" if U else "∅"), "fronts", f, "Σ is", sorted(U))
        want = "always" if set(U) - {"d"} else "if a label is d" if U else "–"
        need(when == want, "fronts", f, "extends", want)
        need(fan.claim(f, "E", colours) if want == "always" else tail_claim(fan.d, f, colours) if U else colours == "–", "fronts", f, "colours", colours)
        names = [n for n in names.split(", ") if n]
        need(all(n in lemmas and lemmas[n].front == f for n in names) and bool(names) == (want != "always"), "fronts", f, names)
        left += names
    need(sorted(left, key=lambda n: int(n[1:])) == [f"F{i}" for i in range(6, 15)], "fronts", "left over", left)
    pairs = [(r[i], r[i + 1]) for r in table(text, "FRONTS-B", "| Front | x y z w u | Front | x y z w u | Front | x y z w u | Front | x y z w u |")
             for i in range(0, 8, 2) if r[i]]
    want = [f for f in allowed(tail) if f != "bcdacdba"]
    need([f for f, _ in pairs] == want and len(want) == 23, "fronts", "Theorem B: the fronts")
    need(all(c[-1] != "b" and tail.claim(f, "E", c) for f, c in pairs), "fronts", "Theorem B: colours")
    flat = " ".join(text.split())
    m = re.search(r"The front that is left is `([abcd]{8})` → E ([abcd]{5})\.", flat)
    need(m and m[1] == "bcdacdba" and tail_claim(tail.d, m[1], m[2]), "fronts", "Theorem B: the front that is left")


def tail_claim(d: dict, front: str, colours: str) -> bool:
    """E for the front with one label p."""
    return Model(d, 1).claim(front + front[0] + "a", "E", colours)


def check_special_form(x: Model, lemmas) -> tuple[int, int]:
    """Every word that (S2), (S2′) allow extends or belongs to F6 .. F14, or to T5."""
    words = allowed(x)
    s, starts = x.d["s"], [L for L in lemmas.values() if L.kind == x.kind and (L.number >= 6 or L.name == "T5")]
    left = [w for w in words if not x.extends(w)]
    for w in left:
        need(any(L.front == w[:s] and L.allows(w[s::2]) for L in starts), "special form", x.d["key"], x.m, w, "is in no family")
    return len(words), len(left)


# --------------------------------------------------------------------------
# the tables of the examples
# --------------------------------------------------------------------------

def check_examples(text: str, fans: dict[int, Model], lemmas) -> int:
    by = {f: c for r in table(text, "K3-WORDS", "| Word | h v₁ v₂ v₃ | Word | h v₁ v₂ v₃ |") for f, c in (r[:2], r[2:])}
    need(sorted(by) == allowed(fans[0]), "example", "k = 3: the words")
    for w, c in by.items():
        need(not fans[0].extends(w) if c == "–" else fans[0].colour(w, c) and len(c) == 4, "example", "k = 3:", w, c)
    left = {w for w, c in by.items() if c == "–"}
    count = 0
    head = "| Word | Split | When | Swap | New word | Then |"
    for name, x, start in (("K3", fans[0], left),):
        cases: dict[str, list] = {}
        for r in table(text, name, head):
            need(not cases or r[0] == list(cases)[-1] or r[0] not in cases, "example", name, "rows of one word stand together")
            cases.setdefault(r[0], []).append(r)
        order = list(cases)
        need(start is None or start <= set(order), "example", name, "words left out", start)
        for w, lines in cases.items():
            need(len({r[1] for r in lines}) == 1 and re.fullmatch(SPLIT, lines[0][1]) and lines[-1][2] == "otherwise", "example", name, w)
            hit = set()
            for P in every_pattern(w, lines[0][1], "F"):
                count += 1
                n = next(i for i, r in enumerate(lines) if P.holds(r[2]))
                hit.add(n)
                _, _, _, swap, new, then = lines[n]
                u, places = P.swap(swap.split(", "))
                need(places == {P.place(y) for y in swap.split(", ")}, "example", name, w, "the block is not", swap)
                need(u == new, "example", name, w, "the new word is", u)
                need(new in order[order.index(w) + 1:] if then == "below" else len(then) == len(x.order) and x.colour(u, then), "example", name, w, new, then)
            need(len(hit) == len(lines), "example", name, w, "a row that is never used")
    return count


def check_all_patterns(text: str, name: str, x: Model, lemmas, start: str) -> int:
    """A table with one row for every pattern of its words, K7 or K8: the blocks, the case of the lemma, the swap, the new word."""
    by: dict[str, list] = {}
    for w, *r in table(text, name, "| Word | Split | Blocks | Case | Swap | New word | Then |"):
        need(not by or w == list(by)[-1] or w not in by, "example", name, "rows of one word stand together")
        by.setdefault(w, []).append(r)
    order = list(by)
    need(order[0] == start, "example", name, "the first word")
    reached = {start}
    for w, lines in by.items():
        L = next((L for L in lemmas.values() if L.kind == x.kind and L.front == w[:x.d["s"]] and L.allows(w[x.d["s"]::2])), None)
        need(L and w in reached and len(w) == x.r and all(r[0] == L.split for r in lines), "example", name, w, "word or split")
        names = FAN_NAMES + [f"x{SUB[i]}" for i in range(4, 10)] if x.kind == "F" else "12345678"
        said = {frozenset(frozenset(b.split(", ")) for b in re.findall(r"{([^{}]*)}", r[1])): r for r in lines}
        need(all(r[1] == " ".join(re.findall(r"{[^{}]*}", r[1])) for r in lines), "example", name, w, "blocks not readable")
        patterns_ = list(every_pattern(w, L.split, L.kind))
        need(len(said) == len(lines) == len(patterns_), "example", name, w, "has", len(patterns_), "patterns")
        for P in patterns_:
            write = lambda b: frozenset("".join(names[y - 1] for y in P.arcs[i]) for i in b)
            blocks = frozenset(write([i for i, y in enumerate(P.blocks) if y == b]) for b in set(P.blocks))
            need(blocks in said, "example", name, w, "a pattern is left out:", *map(sorted, blocks))
            _, _, case, swap, new, then = said[blocks]
            n = next(i for i, c in enumerate(L.cases) if P.holds(c.condition))
            need(case == f"{L.name} ({n + 1})", "example", name, w, "the case is", L.name, n + 1)
            u, places = P.swap(L.cases[n].swap)
            want = {write(P.block(y)) for y in L.cases[n].swap}
            need(re.fullmatch(r"{[^{}]*}( and {[^{}]*})?", swap) and {frozenset(b.split(", ")) for b in re.findall(r"{([^{}]*)}", swap)} == want,
                 "example", name, w, "the swap is", *map(sorted, want))
            need(u == new, "example", name, w, "the new word is", u)
            if then == "below":
                need(new in order[order.index(w) + 1:], "example", name, w, new, "is not below")
                reached.add(new)
            else:
                need(len(then) == len(x.order) and x.colour(u, then), "example", name, w, new, then)
    return sum(map(len, by.values()))


# --------------------------------------------------------------------------
# without a size
# --------------------------------------------------------------------------

def check_without_size(d: dict, lemmas) -> tuple[int, int]:
    """A second proof of every lemma for all sizes at once. For each front and set of labels: the lines "swap the block of X (or of X and
    Y) if it meets none of these arcs nor the row" that always give a word that extends by the Row Lemma or is in an earlier family;
    then the crossing test: whichever forbidden arcs are taken, two chords of different type cross."""
    d, lines, choices = dict(d, lemmas=[]), 0, 0
    F = rows.Family(d)
    kind = "F" if d["key"] == "Fan" else "T"
    for L in (L for L in lemmas.values() if L.kind == kind):
        mine = [z for z in rows.SETS if L.allows(z)]
        A, B = rows.SPLITS[L.split]
        arcs = rows.arcs_of(L.front, A)
        last = len(arcs) - 1
        todo = [z for z in mine if not F.row(L.front, z)]
        for has in (False, True):                   # words without and with a label of the type without a
            sets = [z for z in todo if any(x in B for x in z) == has]
            if not sets:
                continue
            M = dict(n=10 ** 6, front=L.front, labels=sets, split=L.split, arcs=arcs, lines=[])
            for t in (0, 1):
                kindred = [q for q in range(last + 1) if (q - last) % 2 == t]
                for X in [c for n in (1, 2) for c in itertools.combinations(kindred, n)]:
                    if t == 0 and L.front[0] in A and 0 in X:
                        continue                    # the arc of the first vertex is part of the row
                    others = [q for q in kindred if q not in X] + ["L₁", "any label"] * t
                    for avoid in [c for n in range(len(others) + 1) for c in itertools.combinations(others, n)]:
                        if any(li["swap"] == list(X) and set(li["avoid"]) <= set(avoid) for li in M["lines"]):
                            continue
                        li = dict(swap=list(X), avoid=list(avoid))
                        if all(res for z in sets for *_, res in rows.outcomes(F, M, li, z)):
                            M["lines"].append(li)
            lines += len(M["lines"])
            for n in {1, 2, 3, len(M["lines"]) + 2} if has else {0}:
                try:
                    choices += rows.crosses(M, n)
                except rows.Rejected as err:
                    raise Rejected(f"without a size: {L.name}, sets of labels {sets}: {err}") from err
        d["lemmas"].append(dict(n=L.number, front=L.front, labels=mine))
    for f in allowed(Model(d, 0)):
        for z in rows.SETS:
            need(F.settle(f, z, 10 ** 9), "without a size", d["key"], "front", f, "labels", z)
    return lines, choices


# --------------------------------------------------------------------------
# the configurations of the RSST file
# --------------------------------------------------------------------------

def same_plane_graph(ours: dict, theirs: dict) -> dict | None:
    """A map of the vertices of K, and of the ring vertices at them, that carries the lists of `ours` (names) to `theirs` (numbers), all
    in the same order or all reversed."""
    start = "h"
    for v0, row0 in theirs.items():
        for turn in range(len(row0)):
            for step in (1, -1):
                to, todo, ok = {start: v0, ours[start][0]: row0[turn]}, [(start, ours[start][0])], True
                done = {start}
                while todo and ok:
                    v, x = todo.pop()
                    a, b = ours[v], theirs[to[v]]
                    if len(a) != len(b) or to[x] not in b:
                        ok = False
                        break
                    i, j = a.index(x), b.index(to[x])
                    for n in range(len(a)):
                        y, z = a[(i + n) % len(a)], b[(j + step * n) % len(b)]
                        if to.setdefault(y, z) != z or (y in ours) != (z in theirs):
                            ok = False
                            break
                        if y in ours and y not in done:
                            done.add(y)
                            todo.append((y, v))
                if ok and len(set(to.values())) == len(to) and done == set(ours) and len(theirs) == len(ours):
                    return to
    return None


def check_configuration(number: int, x: Model, lemmas) -> str:
    """The claim for one configuration, on the matrix of the RSST file."""
    c = parse()[number - 1]
    need(c.index == number and c.r == x.r, "configuration", number, "ring size")
    to = same_plane_graph(x.adj, {v: c.adj[v] for v in range(c.r + 1, c.n + 1)})
    need(to and set(to.values()) == set(range(1, c.n + 1)), "configuration", number, "is not", x.d["key"], "with m =", x.m)
    need(all(to[i % x.r + 1] in c.adj[to[i]] for i in range(1, x.r + 1)), "configuration", number, "the ring")
    back = {b: a for a, b in to.items()}
    theirs = Model(x.d, x.m, {back[v]: [back[y] for y in c.adj[v]] for v in range(c.r + 1, c.n + 1)})
    merged = {to[4] - 1, *(to[i] - 1 for i in range(x.d["s"], x.r + 1, 2))}
    need(partition_is_safe(c, [sorted(merged)]), "configuration", number, "the merge is not safe by Lemma C of L004")
    n, left = check_special_form(theirs, lemmas)
    words, pairs = follow(theirs, lemmas, {}, claims=False)
    alive = maximal_consistent(c.r, extendable_ids(c.n, c.r, c.adj), kempe_orbits(c.r))
    need(not alive.any(), "configuration", number, "is not D-reducible by the checker of Stage 1")
    name = f"Fan({3 + 2 * x.m})" if x.kind == "F" else f"HexTail with hub {6 + 2 * x.m}"
    return (f"configuration {number} is {name}, ring {c.r}: the merge is safe; {n} words allowed, {left} do not extend; {words} words of the families, "
            f"{pairs} pairs of a word and a pattern; the checker of Stage 1 finds it D-reducible")


def covers(text: str) -> dict[int, tuple[str, int]]:
    """configuration -> (F or T, m)"""
    flat = " ".join(text.split())
    m = re.search(r"## Covers RSST configuration numbers: ([\d, ]+) \(Theorem A, k = ([\d, ]+)\) and ([\d, ]+) \(Theorem B, N = ([\d, ]+)\)\.", flat)
    need(m, "covers", "not readable")
    ask = lambda x: [int(y) for y in x.split(", ")]
    need(len(ask(m[1])) == len(ask(m[2])) and len(ask(m[3])) == len(ask(m[4])), "covers", "numbers")
    need(all(k % 2 and k >= 3 for k in ask(m[2])) and all(n % 2 == 0 and n >= 6 for n in ask(m[4])), "covers", "sizes")
    return {**{i: ("F", (k - 3) // 2) for i, k in zip(ask(m[1]), ask(m[2]))}, **{i: ("T", (n - 6) // 2) for i, n in zip(ask(m[3]), ask(m[4]))}}


# --------------------------------------------------------------------------

def check(text: str, rmax: int = RMAX, say=print, configurations: bool = True, general: bool = True) -> None:
    lemmas = read_lemmas(text)
    heads = table(text, "FAMILIES", "| Family | p q t x₀ x₁ x₂ x₃ | Labels | Split | Leads to |")
    need([r[0] for r in heads] == [f"F{i}" for i in range(1, 15)], "families", "names")
    for name, front, labels, split, to in heads:
        L = lemmas[name]
        want = [L.front, ", ".join(L.labels) + (f", at least one {L.must}" if L.must else ""), L.split, ", ".join(L.leads_to)]
        need([front, labels, split, to] == want, "families", name, "the lemma has", want)
    paragraphs = [" ".join(x.split()) for x in text.split("\n\n")]
    for s in ("**Theorem A.** *Let k ≥ 3 be odd. No minimal counterexample has a vertex h of degree k + 3 with k consecutive neighbours of degree 5.*",
              "**Theorem B.** *Let N ≥ 6 be even. No minimal counterexample contains HexTail with hub N, the configuration that section 10 describes by a "
              "picture and by lists of neighbours.*"):
        need([x for x in paragraphs if x.startswith(s[:14])] == [s], "statement", "changed:", s)
    fan, tail = fan_family(), hextail_family(text)
    fans, tails = {}, {}
    try:
        for d, models in ((fan, fans), (tail, tails)):
            for m in range((rmax - d["s"]) // 2 + 1):
                rows.check_configuration(d, m)
                models[m] = Model(d, m)
        paths = sum(rows.check_ring(tail, m) + rows.check_blocks(tail, m) for m in tails)
        near(tail)
        rows.compare(marked(text, "FIGURE 344"), "```\n" + rows.figure(tail, 1) + "\n```", "figure")
    except rows.Rejected as err:
        raise Rejected(f"section 3 or 11: {err}") from err
    circuits = sum(odd.check_section_two(3 + 2 * m) for m in fans)
    if general:
        a, b = odd.check_arc_facts(14), odd.check_pattern_of_chains(14)
        say(f"(P1), (P2), (P3) for {a} patterns, the pattern of Lemma 3 for {b} divisions")
    check_reducers(text, [*fans.values(), *tails.values()])
    say(f"sections 3, 4, 11, 12: {circuits} circuits of Lemma 1, {paths} paths of Lemma 7, the sets M for rings up to {rmax}")
    check_fronts(text, fans[0], tails[0], lemmas)
    count = (check_examples(text, fans, lemmas), check_all_patterns(text, "K7", fans[2], lemmas, "dcdadbabaca"),
             check_all_patterns(text, "K8", tails[0], lemmas, "bcdacdba"))
    say("the tables of fronts; the examples k = 3, k = 7 and configuration 8: %d, %d and %d pairs of a word and a pattern" % count)
    used, total = {}, 0
    for models in (fans, tails):
        for m, x in models.items():
            n, left = check_special_form(x, lemmas)
            words, pairs = follow(x, lemmas, used)
            total += pairs
            loose = [w for L in lemmas.values() if L.kind == x.kind for w in L.words(m) if x.extends(w)]
            need(loose == [lemmas[f].front + "ba" * m for f in ("F4", "F7", "F9") if x.kind == "F"], "families", "words that extend:", loose)
            say(f"{x.d['key']}, ring {x.r}: {n} words allowed, {left} do not extend; {words} words of the families, {pairs} pairs of a word and a pattern")
    for L in lemmas.values():
        for n, case in enumerate(L.cases):
            want = {(i, t) for i, (_, kind, to) in enumerate(case.results) for t in (to if kind == "to" else [kind])}
            need(used.get((L.name, n)) == want, "result", L.name, f"case {n + 1}: used are", used.get((L.name, n)), "not", want)
    need(rmax != RMAX or f" {total} pairs" in " ".join(text.split()), "text", "the number of pairs is", total)
    say(f"the lemmas of the text: {total} pairs of a word and a pattern in all; every case and every result occurs")
    for d in (fan, tail):
        lines, choices = check_without_size(d, lemmas)
        say(f"without a size, {d['key']}: {lines} lines, {choices} choices of chords")
    named = covers(text)
    if configurations:
        for number, (kind, m) in named.items():
            say(check_configuration(number, Model(fan if kind == "F" else tail, m), lemmas))


def near(tail: dict) -> None:
    """Lemma 6 counts only neighbours of the vertices of the path in K."""
    x = Model(tail, 3).adj
    for name in ("RING", "ARMS", "BLOCKS"):
        for r in rows.cells(tail["sec"][name]):
            inner, *counted = r[-3:] if name != "ARMS" else (r[1] + ", f₂ⱼ", r[2], "1, 2")
            path = [rows.place(v, 8, 2) for v in rows.names(inner)]
            for v in rows.names(", ".join(counted)):
                need(any(v in x[y] for y in path), "section 11", name, r, v, "is no neighbour of the path")


def main(args: list[str]) -> int:
    if len(args) > 1 or args and not (args[0].isdigit() and int(args[0]) >= 11):
        print(__doc__)
        return 2
    t = time.time()
    try:
        path = text_path()
        text = path.read_text(encoding="utf-8")
        check(text, int(args[0]) if args else RMAX, lambda s: print(s, f"[{time.time() - t:.0f} s]", flush=True))
        for name in re.findall(r"`((?:src|results|notes)/[\w/.-]+)`", text):
            need((ROOT / name).exists() or name.endswith("/"), "text", name, "does not exist")
    except (Rejected, odd.Rejected, rows.Rejected) as err:
        print("REJECTED", err)
        return 1
    print(f"ok: {path.relative_to(ROOT).as_posix()}, {time.time() - t:.0f} s")
    return 0


if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("do not run this with python -O")
    sys.exit(main(sys.argv[1:]))
