"""For src/check_ring11.py: case steps, places and Rule R, as in the files of results/case_steps_11/steps/. The draft is L018.

The sections neighbours, paths, condition (b), words, left over, by symmetry and count are as in results/added_edges/.
In "steps" the split is always ab | cd, and D(p) is the block of the position p in the pattern:

    place 1: 10 11 12 14, ring 8 9 1 2 3 4 5 6 13      a part of K and its ring in order: positions or vertices of K
    Q1 in place 2. abcbcbcab  R in place 1 gives E cdad cabababcb and E cadd cababdbcb
                                                       Rule R: all words above, on the ring of place 1 (or of K, if no place
                                                       is named), each with colours, or with an earlier line
    Q2 in place 2. acdcdcdad                           a case step on the ring of the place
         always: swap D(1) u D(2)
            E abb: bdcdcdcac
            Q1: bdcdcdcbd (as abcbcbcab)
            P16 on 1 2 3 ...: acacbdcbc                the lemma P16 on the shape of the whole place (once, in 28)
    Q1 in place 1. dcbadbabdc  part 16 17, colours 11 = a, 12 = c, ring ... shows abacdb: P1        Rule P in the place
    part 1. 10 12 14, colours 11 = c, 13 = b, ring ... shows abcbcbcac: Q2        Rule P for K; "Qn turned by 5 4 ..." is Qn
         abcbcabab as cababcaca, ...                                              carried by the symmetry i -> i-th number
    step 1. abcacadab                                  a case step on the ring of K; the first case that applies counts
         if 3 !~ 5: swap D(3)                          p ~ q: in one block; p !~ q: not
            E cbdbd: abdacacab, abdacadab
         otherwise: swap D(4)
            part 1: abcbcadab

The checker allows no reading inside a place but the identity, since what lies around the place need not be symmetric.
Failures raise Rejected.
"""
from __future__ import annotations

import re
from itertools import combinations

from .added_edges import Disc, allowed_words, is_ring_colouring, readings, standard, swap, walks_around
from .check_added_edges import check_drawable, check_paths, check_words, lines_of, name_of, read_lists, same_list
from .check_case_steps import SPLIT, patterns
from .merge_walk import need
from .rsst_format import Config

CASE = r"(always|otherwise|if (\d+) (~|!~) (\d+)): swap (D\(\d+\)(?: u D\(\d+\))*)"
WORD = r"([abcd]+)(?: \(as ([abcd]+)(?:, read ([\d ]+))?\))?"
PART = (r"((?:\w+ )*\w+), colours (\w+ = [abcd](?:, \w+ = [abcd])*), ring ((?:\w+ )*\w+) shows ([abcd]+): ([PQ]\d+)"
        r"(?: turned by ((?:\d+ )*\d+))?(?: \(as ([abcd]+)(?:, read ([\d ]+))?\))?")
SECTIONS = ("neighbours", "paths", "condition (b)", "words", "left over", "steps", "by symmetry", "count")


def read_word(disc: Disc, text: str, known: set, what: str) -> tuple[str, str]:
    """'w', 'w (as v)' or 'w (as v, read ...)': w and the word of `known` that it is, up to names and a symmetry."""
    need(m := re.fullmatch(WORD, text), "format", f"{what}: {text!r}")
    w, v, turn = m.groups()
    need(is_ring_colouring(w, disc.q), "word", f"{what}: {w}")
    x = w
    if turn:
        t = tuple(int(i) for i in turn.split())
        need(t in disc.turns(), "reading", f"{what}: {turn} is no symmetry")
        x = "".join(w[i - 1] for i in t)
        need(x == v, "reading", f"{what}: {text}")
    else:
        need(v == (None if standard(w) == w else standard(w)), "reading", f"{what}: {text}")
    need(standard(x) in known, "earlier", f"{what}: {text} is not settled there")
    return w, standard(x)


class Place:
    """A part of K with the names of its ring. known: line -> its word in standard form, on the ring of the part."""

    def __init__(self, top: Disc, part: tuple, ring: tuple):
        self.top, self.part, self.ring, self.known = top, part, ring, {}
        L = top.lists
        need(part and set(part) < set(L) and len(set(part)) == len(part), "place", f"{part}")
        walks = walks_around(L, set(part))
        need(len(walks) == 1, "place", f"{part}: {len(walks)} walks around it")
        walk, n = walks[0], len(walks[0])
        ends = [y for y, _ in walk]
        fit = [(d, k) for d in (1, -1) for k in range(n) if tuple(ends[(k + d * i) % n] for i in range(n)) == ring]
        need(len(ring) == n and fit, "place", f"{part}: the ring is {ends}")
        need(len(set(ring)) == n or len(fit) == 1, "place", f"{part}: the ring can be read in two ways")
        d, k = fit[0]
        number = {e: i + 1 for i in range(n) for e in walk[(k + d * i) % n][1]}
        self.disc = Disc(n, {f"v{x}": [f"v{y}" if y in part else number[x, i] for i, y in enumerate(L[x])] for x in part})
        self.disc.check()
        self.disc._turns = {tuple(range(1, n + 1))}

    def joined(self, x: int, y: int) -> bool:
        r, L = self.top.q, self.top.lists
        return x in L and y in L[x] or y in L and x in L[y] or x <= r and y <= r and (x - y) % r in (1, r - 1)

    def above(self, w: str, big: "Place | None") -> set[str]:
        """The words on the ring of `big` (of K, if it is None) that are above w: some colours of the vertices of `big` outside
        this place fit both, and every edge between vertices with colours is proper."""
        ring = big.ring if big else tuple(range(1, self.top.q + 1))
        part = set(big.part) if big else set(self.top.lists)
        need(set(self.part) < part, "Rule R", "not a larger place")
        col: dict[int, str] = {}
        for x, c in zip(self.ring, w):
            need(col.setdefault(x, c) == c, "Rule R", f"{w}: one vertex with two colours")
        need(all(not self.joined(x, y) or col[x] != col[y] for x, y in combinations(col, 2)), "Rule R", f"{w} is impossible")
        todo = [x for x in dict.fromkeys(list(ring) + sorted(part - set(self.part))) if x not in col]
        out = set()

        def go(i: int) -> None:
            if i == len(todo):
                out.add("".join(col[x] for x in ring))
                return
            for c in "abcd":
                if all(col[y] != c or not self.joined(todo[i], y) for y in col):
                    col[todo[i]] = c
                    go(i + 1)
                    del col[todo[i]]

        go(0)
        return out


class Run:
    """What the lines of one file have settled so far."""

    def __init__(self, top: Disc, lemmas: dict):
        self.top, self.lemmas = top, lemmas
        self.known: dict[str, set] = {}             # part n, step n -> words on the ring of K
        self.places: dict[str, Place] = {}
        self.lines: dict[str, tuple[Place, str]] = {}           # Qn -> its place and word
        self.used: set = set()                      # names, and (name, word) for parts and steps
        self.library: set = set()
        self.above = 0


def rule_r(run: Run, place: Place, w: str, where: str | None, text: str, what: str) -> int:
    """The words named are all words above w, up to the names of the colours, and each extends or is settled before."""
    need(where is None or where in run.places, "place", what)
    big = run.places[where] if where else None
    disc, known = (big.disc, big.known) if big else (run.top, run.known)
    said = []
    for t in text.split(" and "):
        if m := re.fullmatch(r"E ([abcd]+) ([abcd]+)", t):
            need(len(m[1]) == len(disc.vertices) and disc.fits(m[2], dict(zip(disc.vertices, m[1]))), "colouring", f"{what}: {t}")
            said.append(standard(m[2]))
        else:
            need(m := re.fullmatch(r"((?:part|step) \d+|Q\d+) (.*)", t), "format", f"{what}: {t}")
            need(m[1] in known, "earlier", f"{what}: {t}")
            x, v = read_word(disc, m[2], known[m[1]], what)
            said.append(standard(x))
            run.used |= {(m[1], v), m[1]}
    full = {standard(x) for x in place.above(w, big)}
    need(full and len(set(said)) == len(said) and set(said) == full, "Rule R", f"{what}: the words above are {sorted(full)}")
    run.above += 1
    return len(said)


def check_step(disc: Disc, w: str, cases, known: dict, used: set, what: str, lemmas=None) -> int:
    """One word and its cases. Returns the number of results, up to the names of the colours. lemmas: given in a place, where
    "Pn on i1 i2 ...: v" says that the whole place has the shape of Pn and v, read at these positions, is its word."""
    need(is_ring_colouring(w, disc.q) and {standard(w)} not in known.values(), "word", what)
    need(cases, "format", what)
    read = []
    for i, (head, lines) in enumerate(cases):
        need(m := re.fullmatch(CASE, head), "format", f"{what}: {head}")
        need((m[1] == "always") == (len(cases) == 1) and (m[1] == "otherwise") == (len(cases) > 1 and i == len(cases) - 1),
             "case", f"{what}: {head}")
        places = [int(x) for x in re.findall(r"\d+", m[5])]
        test = (int(m[2]), m[3], int(m[4])) if m[2] else None
        need(all(1 <= p <= disc.q for p in places + ([test[0], test[2]] if test else [])), "case", f"{what}: {head}")
        need(len(set(places)) == len(places) and (not test or test[0] != test[2]), "case", f"{what}: {head}")
        read.append((test, places, lines, set()))
    for block in patterns(w):
        for test, places, _, got in read:
            if test is None or (test[2] in block[test[0]]) == (test[1] == "~"):
                got.add(swap(w, SPLIT, frozenset().union(*(block[p] for p in places))))
                break
    for (head, _), (_, _, lines, got) in zip(cases, read):
        seen = []
        for ln in lines:
            if m := re.fullmatch(r"E ([abcd]+): (.*)", ln):
                need(len(m[1]) == len(disc.vertices), "colouring", f"{what}: {ln}")
                inside = dict(zip(disc.vertices, m[1]))
                for v in m[2].split(", "):
                    need(is_ring_colouring(v, disc.q) and disc.fits(v, inside), "colouring", f"{what}: {ln}")
                    seen.append(v)
            elif lemmas is not None and (m := re.fullmatch(r"(P\d+) on ([\d ]+): ([abcd]+)", ln)):
                need(m[1] in lemmas and is_ring_colouring(m[3], disc.q), "earlier", f"{what}: {ln}")
                at, lemma = tuple(int(x) for x in m[2].split()), lemmas[m[1]]
                need(at in readings(lemma["disc"], disc.lists, set(disc.lists)), "part", f"{what}: {ln}")
                need(standard("".join(m[3][i - 1] for i in at)) == lemma["word"], "reading", f"{what}: {ln}")
                seen.append(m[3])
                used.add(m[1])
            else:
                need(m := re.fullmatch(r"((?:part|step) \d+|[PQ]\d+): (.*)", ln), "format", f"{what}: {ln}")
                need(m[1] in known, "earlier", f"{what}: {ln}")
                for text in re.split(r", (?=[abcd]{4})", m[2]):
                    x, v = read_word(disc, text, known[m[1]], what)
                    seen.append(x)
                    used |= {(m[1], v), m[1]}
        need(got and sorted(seen) == sorted(got), "results", f"{what}, {head}: {sorted(set(seen) ^ got)}")
    return len({standard(v) for *_, got in read for v in got})


def entries(lines) -> list[tuple[str, list]]:
    out: list = []
    for ln in lines:
        if ln.startswith("        "):
            need(out and out[-1][1], "format", ln)
            out[-1][1][-1][1].append(ln.strip())
        elif ln.startswith("     "):
            need(out, "format", ln)
            out[-1][1].append((ln.strip(), []))
        else:
            need(ln and ln[0] != " ", "format", ln)
            out.append((ln, []))
    return out


def vertex_map(disc: Disc, t: tuple) -> dict:
    """The symmetry of K that takes the position i to t[i-1], for all vertices."""
    need(t in disc.turns(), "reading", f"turned by {t}: no symmetry")
    lists, order = disc.lists, disc.vertices
    turned = lambda a, b: same_list(a, b) or same_list(a, b[::-1])

    def go(to: dict) -> dict | None:
        rest = [v for v in order if v not in to]
        if not rest:
            return to if all(turned([to[y] for y in lists[v]], lists[to[v]]) for v in order) else None
        for u in order:
            if u not in to.values() and all(to[y] in lists[u] for y in lists[rest[0]] if y in to):
                if found := go({**to, rest[0]: u}):
                    return found
        return None

    found = go(dict(enumerate(t, 1)))
    need(found, "reading", f"turned by {t}: no map")
    return found


def read_part(disc: Disc, text: str, lemmas: dict, what: str, outer, lines=None):
    """Rule P. outer: the vertices that are in the part or get a colour. Returns a function that tests a word, given as a
    dict vertex -> colour, and the name of the lemma or line."""
    need(m := re.fullmatch(PART, text), "format", f"{what}: {text}")
    part = [name_of(x) for x in m[1].split()]
    pairs = [x.split(" = ") for x in m[2].split(", ")]
    colour, ring, shows = {name_of(x): y for x, y in pairs}, tuple(name_of(x) for x in m[3].split()), m[4]
    need(len(set(part)) == len(part) and len(colour) == len(pairs) and not set(part) & set(colour)
         and set(part) | set(colour) == set(outer), "part", f"{what}: the vertices")
    if m[5][0] == "P":
        need(m[5] in lemmas and not m[6], "earlier", f"{what}: {m[5]}")
        lemma = lemmas[m[5]]
        need(ring in readings(lemma["disc"], disc.lists, set(part)), "part", f"{what}: not the shape of {m[5]}")
        note = f" (as {m[7]}" + f", read {m[8]}" * bool(m[8]) + ")" if m[7] else ""
        read_word(lemma["disc"], shows + note, {lemma["word"]}, what)
    else:
        need(lines is not None and m[5] in lines, "earlier", f"{what}: {m[5]}")
        place, w = lines[m[5]]
        to = vertex_map(disc, tuple(int(x) for x in m[6].split())) if m[6] else {x: x for x in (*disc.lists, *range(1, disc.q + 1))}
        need({to[x] for x in place.part} == set(part) and tuple(to[x] for x in place.ring) == ring, "part",
             f"{what}: not the place of {m[5]}")
        need(standard(shows) == w and not m[8] and m[7] == (None if shows == w else w), "reading", f"{what}: not {w}")

    def fits(word: dict) -> bool:
        have = {**word, **colour}
        return all(have.get(x) != have[v] for v in colour for x in disc.lists[v]) and all(x in have for x in ring) \
            and "".join(have[x] for x in ring) == shows
    return fits, m[5]


def read_library(text: str) -> dict[str, dict]:
    """Reads and checks steps/parts.txt."""
    lemmas: dict[str, dict] = {}
    shapes, own, disc = 0, {}, None
    for head, body in entries(lines_of(text)):
        if m := re.fullmatch(r"shape S(\d+), ring (\d+), (.*)", head):
            shapes += 1
            need(int(m[1]) == shapes and not body, "format", head)
            disc, own = Disc(int(m[2]), read_lists(m[3].split("; "))), {}
            disc.check()
            continue
        need(disc and (m := re.fullmatch(r"(P\d+)\. ([abcd]+)(?:  part (.*))?", head)), "format", head)
        need(m[1] == f"P{len(lemmas) + 1}", "format", f"number of {m[1]}")
        w = m[2]
        need(is_ring_colouring(w, disc.q) and {standard(w)} not in own.values(), "word", head)
        if m[3]:
            fits, u = read_part(disc, m[3], lemmas, m[1], disc.lists)
            need(not body, "format", head)
            need(fits(dict(enumerate(w, 1))), "colours", head)
            n, uses = 1, set(lemmas[u]["uses"])
        else:
            used: set = set()
            n = check_step(disc, w, body, own, used, m[1])
            uses = set().union(*(lemmas[u]["uses"] for u in used if isinstance(u, str)))
        need(not disc.extends(w), "word", f"{m[1]} extends")
        own[m[1]] = {standard(w)}
        lemmas[m[1]] = {"shape": shapes, "disc": disc, "word": standard(w), "lines": n, "uses": uses | {m[1]}}
    return lemmas


def line_in_place(run: Run, head: str, body, m) -> int:
    """Qn in place k. Returns how much it counts."""
    name, where, w, how, rest = m.groups()
    need(name == f"Q{len(run.lines) + 1}", "format", f"number of {head}")
    need(where in run.places, "place", head)
    place = run.places[where]
    need(is_ring_colouring(w, place.disc.q) and {standard(w)} not in place.known.values(), "word", head)
    if how == "R":
        need((z := re.fullmatch(r"(?:in place (\d+) )?gives (.*)", rest)) and not body, "format", head)
        n = rule_r(run, place, w, z[1], z[2], head)
    elif how:
        need(not body, "format", head)
        fits, u = read_part(run.top, rest, run.lemmas, head, place.part, run.lines)
        given: dict[int, str] = {}
        for x, c in zip(place.ring, w):
            need(given.setdefault(x, c) == c, "colours", f"{head}: one vertex with two colours")
        need(fits(given), "colours", head)
        n = 1
        if u[0] == "P":
            run.library |= run.lemmas[u]["uses"]
        else:
            run.used.add(u)
    else:
        n = check_step(place.disc, w, body, place.known, run.used, head, run.lemmas)
        for u in run.used & set(run.lemmas):
            run.library |= run.lemmas[u]["uses"]
    need(not place.disc.extends(w), "word", f"{head}: it extends")
    place.known[name] = {standard(w)}
    run.lines[name] = place, standard(w)
    return n


def read_file(text: str) -> tuple[int, int, tuple, tuple, dict]:
    lines = lines_of(text)
    head = [re.fullmatch(p, x) for p, x in zip(
        (r"configuration (\d+)", r"ring (\d+)", r"merge (\{\d+(?:, \d+)+\}(?: \{\d+(?:, \d+)+\})*)",
         r"added edges (none|\d+-\d+(?:, \d+-\d+)*)"), lines)]
    need(len(head) == 4 and all(head), "format", "head of the file")
    merge = tuple(tuple(int(x) for x in b.split(", ")) for b in re.findall(r"\{(.*?)\}", head[2][1]))
    edges = tuple(tuple(int(x) for x in e.split("-")) for e in re.findall(r"\d+-\d+", head[3][1]))
    s: dict[str, list[str]] = {}
    for ln in lines[4:]:
        if ln in SECTIONS:
            need(ln not in s, "format", f"section {ln} twice")
            s[ln] = now = []
        else:
            need(s, "format", ln)
            now.append(ln)
    need(list(s) == [k for k in SECTIONS if k in s] and set(SECTIONS) - set(s) <= {"condition (b)", "by symmetry"},
         "format", f"sections {list(s)}")
    return int(head[0][1]), int(head[1][1]), merge, edges, s


def check_file(c: Config, text: str, lemmas: dict) -> dict:
    """Everything in a file of steps/."""
    index, ring, merge, edges, s = read_file(text)
    r = c.r
    need(ring == r >= 6, "ring", str(index))
    lists = read_lists(s["neighbours"])
    need(list(lists) == list(range(r + 1, c.n + 1)) and all(same_list(lists[v], list(c.adj[v])) for v in lists),
         "neighbours", str(index))
    need(all({y for y in c.adj[x] if y <= r} == {x % r + 1, (x - 2) % r + 1} for x in range(1, r + 1)), "ring")
    disc = Disc(r, lists)
    disc.check()
    check_drawable(r, merge, edges)
    tests_b = check_paths(c, merge, edges, s["paths"], s.get("condition (b)", []))
    need(("condition (b)" in s) == (tests_b > 0), "condition (b)", "the section")
    words = sorted(allowed_words(r, merge, edges))
    left = [w for ln in s["left over"] for w in ln.split()]
    extending, colourings = check_words(disc, words, s["words"], left)

    run, own, part_words = Run(disc, lemmas), 0, 0
    for head, body in entries(s["steps"]):
        what = f"{index}, {head}"
        if m := re.fullmatch(r"place (\d+): ([\d ]+), ring ([\d ]+)", head):
            need(m[1] == str(len(run.places) + 1) and not body, "format", what)
            run.places[m[1]] = Place(disc, *(tuple(int(x) for x in t.split()) for t in m.groups()[1:]))
            continue
        if m := re.fullmatch(r"(Q\d+) in place (\d+)\. ([abcd]+)(?:  (part|R) (.*))?", head):
            own += line_in_place(run, head, body, m)
            continue
        need(m := re.fullmatch(r"(part|step) (\d+)\. (.*)", head), "format", what)
        name = f"{m[1]} {m[2]}"
        need(int(m[2]) == sum(x.startswith(m[1]) for x in run.known) + 1, "format", f"number of {what}")
        before = set().union(*run.known.values())
        if m[1] == "part":
            fits, u = read_part(disc, m[3], lemmas, what, disc.lists, run.lines)
            need(len(body) == 1 and not body[0][1], "format", what)
            mine = []
            for t in body[0][0].split(", "):
                need(z := re.fullmatch(r"([abcd]+)(?: as ([abcd]+))?", t), "format", f"{what}: {t}")
                w = z[2] or z[1]
                need(is_ring_colouring(w, r) and standard(w) == z[1] and z[2] != z[1], "word", f"{what}: {t}")
                need(fits(dict(enumerate(w, 1))), "colours", f"{what}: {t}")
                mine.append(z[1])
            need(len(set(mine)) == len(mine) and not set(mine) & before, "word", f"{what}: a word twice")
            run.known[name] = set(mine)
            own, part_words = own + 1, part_words + len(mine) - 1
            if u[0] == "P":
                run.library |= lemmas[u]["uses"]
            else:
                run.used.add(u)
        else:
            own += check_step(disc, m[3], body, run.known, run.used, what)
            need(standard(m[3]) not in before, "word", f"{what}: twice")
            run.known[name] = {standard(m[3])}
        need(not any(disc.extends(w) for w in run.known[name]), "word", f"{what}: a word extends")

    done = set(left) & set().union(*run.known.values())
    symmetric = s.get("by symmetry", [])
    for ln in symmetric:
        need(m := re.fullmatch(r"([abcd]+) is ((?:part|step) \d+)( \(as .*, read .*\))", ln), "format", ln)
        need(m[1] in left and m[1] not in done, "words", ln)
        need(m[2] in run.known, "earlier", ln)
        run.used.add((m[2], read_word(disc, m[1] + m[3], run.known[m[2]], ln)[1]))
        done.add(m[1])
    need(done == set(left), "words", f"{index}: not settled: {sorted(set(left) - done)}")
    for name, some in run.known.items():
        need(all(w in left or (name, w) in run.used for w in some), "superfluous", f"{index}, {name}")
    need(all(q in run.used for q in run.lines), "superfluous", f"{index}: a line in a place")

    pairs, n, of_lemmas = len(s["paths"]), len(symmetric), sum(lemmas[u]["lines"] for u in run.library)
    total = pairs + colourings + 1 + own + n + of_lemmas
    by_word = total - colourings + extending + part_words
    names = " ".join(sorted(run.library, key=lambda x: int(x[1:]))) or "none"
    said = [f"{pairs} pairs, {colourings} colourings, 1 (no word is missing), {own} lines, {n} by symmetry, "
            f"{of_lemmas} lines of lemmas: {total}", f"word by word: {by_word}", f"lemmas: {names}"]
    need(s["count"] == said, "count", f"{index}: computed {said}")
    return {"ring": r, "words": len(words), "left": len(left), "total": total, "by_word": by_word, "used": run.library,
            "merge": merge, "edges": edges, "places": len(run.places), "above": run.above, "pairs": pairs,
            "settled": set().union(*run.known.values(), words)}
