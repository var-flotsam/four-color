"""For src/check_ring11.py: what cannot work, and the statements in words of the draft L018. Failures raise Rejected.

* underivable: the words of a configuration that no chain of windows, fans, tail families (L010), Rule P with proper parts
  and extensions settles. For 116 every safe merge with added edges allows such a word.
* The smallest number of words that a merge with added edges allows (Lemma 2 of the draft), by all merges and all largest
  sets of added edges; and in which configurations every safe merge with 81 words allows a word of the largest consistent set.
* The places of the sides V1 to V5, the sentences on V4 and V5, and the rules for the words left over in 21, 134 and 26.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import combinations, product

from . import case_steps_claims as claims
from .added_edges import Disc, allowed_words, change_edges, named_families, readings, standard, swap, walks_around
from .merge_walk import need
from .rsst_format import Config

SPLITS = ("ab | cd", "ac | bd", "ad | bc")


# --------------------------------------------------------------------------
# words without a derivation
# --------------------------------------------------------------------------

@lru_cache(maxsize=None)
def numbered_families(k: int) -> tuple:
    return tuple({frozenset(f) for _, f in named_families(k)})


@lru_cache(maxsize=None)
def families(w: str) -> frozenset:
    """For every split and every window, fan and tail family: the set of the words that arise, in standard form."""
    out, q = set(), len(w)
    for split in SPLITS:
        change = change_edges(w, split)
        if len(change) < 4:                         # the one pattern gives the word itself, renamed
            continue
        new: dict[frozenset, str] = {}

        def result(border: frozenset) -> str:
            if border not in new:
                cut = [change[i] for i in border]
                new[border] = standard(swap(w, split, {x for x in range(1, q + 1) if sum(e < x for e in cut) % 2}))
            return new[border]

        out |= {frozenset(map(result, f)) for f in numbered_families(len(change) // 2)}
    return frozenset(f for f in out if w not in f)


def close(words, good: set) -> set:
    """Adds to the settled words `good`, again and again, every word with a family all of whose results are settled."""
    waiting: dict[str, list] = {}
    for w in words:
        if w not in good:
            for f in families(w):
                rest = [w, len(f - good)]
                if not rest[1]:
                    rest[1] = 1
                    waiting.setdefault("", []).append(rest)
                for x in f - good:
                    waiting.setdefault(x, []).append(rest)
    todo, good = [""], set(good)
    while todo:
        for rest in waiting.get(todo.pop(), ()):
            rest[1] -= 1
            if not rest[1] and rest[0] not in good:
                good.add(rest[0])
                todo.append(rest[0])
    return good


def underivable(c: Config, longest_ring: int) -> tuple[set, int, int]:
    """The words on the ring of K that are not settled by extensions, families and Rule P with parts of a ring of at most
    longest_ring positions, themselves treated in the same way. A symmetry adds nothing, as it carries every family and part
    to another one. Also the number of parts used and of connected parts left out."""
    # a ring of a part can be longer than r, so the vertices get names that are no positions
    name = lambda y: y if y <= c.r else f"v{y}"
    lists = {f"v{v}": [name(y) for y in c.adj[v]] for v in range(c.r + 1, c.n + 1)}
    parts: dict[frozenset, tuple] = {}              # part -> ring as leaving edges, number of each leaving edge, settled words
    left_out = 0

    def one(part: frozenset) -> tuple | None:
        walks = walks_around(lists, set(part))
        if part == frozenset(lists):
            walks = [[(y, [(v, i) for v in lists for i, z in enumerate(lists[v]) if z == y]) for y in range(1, c.r + 1)]]
        elif len(walks) != 1 or len(walks[0]) > longest_ring:
            return None
        number = {e: i for i, (_, es) in enumerate(walks[0], 1) for e in es}
        q = len(walks[0])
        inner = {v: [y if y in part else number[v, i] for i, y in enumerate(lists[v])] for v in part}
        smaller = [(p, d) for p, d in parts.items() if p < part]
        words, good = allowed_words(q, (), ()), set()
        disc = Disc(q, inner)
        for w in words:
            if disc.extends(w) or any(by_part(part, inner, number, w, p, d) for p, d in smaller):
                good.add(w)
        return [es[0] for _, es in walks[0]], number, close(words, good), words

    def by_part(part, inner, number, w, p, d) -> bool:
        ring, _, good, _ = d
        rest = [v for v in part if v not in p]
        ends = [lists[v][i] if lists[v][i] in part else number[v, i] for v, i in ring]

        def go(col: dict) -> bool:
            if len(col) == len(rest):
                return standard("".join(col[y] if y in col else w[y - 1] for y in ends)) in good
            v = rest[len(col)]
            return any(go({**col, v: x}) for x in "abcd"
                       if all(y in p or (col.get(y) if y in part else w[y - 1]) != x for y in inner[v]))
        return go({})

    for size in range(1, len(lists) + 1):
        for some in combinations(lists, size):
            seen, todo = {some[0]}, [some[0]]
            while todo:                             # connected?
                for y in lists[todo.pop()]:
                    if y in some and y not in seen:
                        seen.add(y)
                        todo.append(y)
            if len(seen) < size:
                continue
            found = one(frozenset(some))
            if found:
                parts[frozenset(some)] = found
            else:
                left_out += 1
    _, _, good, words = parts[frozenset(lists)]
    return set(words) - good, len(parts) - 1, left_out


# --------------------------------------------------------------------------
# how few words a reducer can allow
# --------------------------------------------------------------------------

class NoTests:
    """In place of claims.Tests: every proper merge is taken, and every added edge that can be drawn with it."""

    def __init__(self, r: int):
        pairs = set(combinations(range(1, r + 1), 2))
        self.r, self.near = r, {p for p in pairs if (p[0] - p[1]) % r in (1, r - 1)}
        self.apart, self.together = pairs, pairs - self.near


def fewest_words(r: int) -> tuple[int, int, set]:
    """Over all proper non-crossing merges of a ring, the empty one included, and all largest sets of added edges: how many
    merges, how many sets, and the smallest numbers of words for the merges."""
    t = NoTests(r)
    sets, low = 0, set()
    every = claims.merges(t)
    for merge in every:
        n, least, _ = claims.fewest_left(claims.edges_allowed(t, merge), allowed_words(r, merge, ()))
        sets += n
        low.add(least)
    return len(every), sets, low


def no_81(cfgs, indices, sets) -> list[int]:
    """The configurations in which every safe merge with 81 words allows a word of the largest consistent set."""
    out = []
    for i in indices:
        found = False
        for merge in claims.merges(claims.Tests(cfgs[i - 1])):
            if sum(len(b) - 1 for b in merge) == 4:
                words = allowed_words(cfgs[i - 1].r, merge, ())
                found = found or len(words) == 81 and not sets[i] & set(words)
        if not found:
            out.append(i)
    return out


# What the draft says in words; ring11_draft.check_draft looks for exactly these sentences (line breaks do not count). That a
# sentence means the same as the function says() or rule_NNN() below is seen by reading only.
SAID = {
    "V4": "*V4 (46, 70, 71, 350) can be continued with h = q except if l₂ = l₄ ≠ q and l₆ ≠ q.*",
    "V5": "*V5 (45, 72, 349) can be continued with h = q except if l₂ = l₆ ≠ q and l₄ is q or l₂.*",
    "134": "Let a be the colour of 1, 5, 7, 10, and β, p, s those of 2, 8, 9; z is the colour other than a, p, s. A word is left over "
           "exactly if one of these holds: (1) 2 and 4 have the same colour β, and β = p; (2) 2 and 4 have the same colour β, β = s, and "
           "p is the colour of 6 or of 11; (3) 11 has p, 6 has s, and β = z or 2 and 4 differ.",
    "21": "Give 12 the colour a. Then 18 must have the colour z other than a, l₁, l₁₁, and 13 the colour l₁₁. Go along 14, 15, 16, 17: "
          "each needs a colour other than a, than the one before, and than l₃, l₅, l₇, l₉ in turn, and 17 must not have z.",
    "26": "*Such a word extends exactly if x ≠ a, y ≠ c and z ≠ b.*"}

# --------------------------------------------------------------------------
# the sides in words
# --------------------------------------------------------------------------

def places_like(cfgs, side: dict, most: int) -> list[tuple]:
    """All (configuration, h, vertices) of ring size at most `most` where a piece of K without h has, with h and its arc, the
    lists of this side of the catalogue."""
    i, h, some, arc = side["places"][0]
    name = {**{y: k for k, y in enumerate(arc, 1)}, h: len(arc) + 1}
    shape = Disc(len(arc) + 1, {v: [name.get(y, y) for y in cfgs[i - 1].adj[v]] for v in some})
    shape = Disc(shape.q, {f"v{v}": [f"v{y}" if y in some else y for y in row] for v, row in shape.lists.items()})
    shape.check()
    out = []
    for j, c in enumerate(cfgs, 1):
        if c.r > most:
            continue
        lists = {v: list(c.adj[v]) for v in range(c.r + 1, c.n + 1)}
        for g in lists:
            rest = set(lists) - {g}
            while rest:
                piece, todo = set(), [min(rest)]
                while todo:
                    x = todo.pop()
                    if x not in piece:
                        piece.add(x)
                        todo += [y for y in lists[x] if y in rest]
                rest -= piece
                if len(piece) == len(some) and len(piece) < len(lists) - 1 and any(
                        ring[-1] == g for ring in readings(shape, lists, piece)):
                    out.append((j, g, tuple(sorted(piece))))
    return out


def check_places(cfgs, sides) -> None:
    for s in sides:
        said = sorted((i, h, tuple(sorted(x))) for i, h, x, _ in s["places"])
        need(sorted(places_like(cfgs, s, 11)) == said, "side", f"the places of {s['name']}")


def goes_on(cfgs, side: dict, w: str, q: str) -> bool:
    """Can the side be coloured, by trying all colours?"""
    i, h, some, arc = side["places"][0]
    given = {**dict(zip(arc, w)), h: q}
    return any(all(col[v] != col[y] for v in some for y in cfgs[i - 1].adj[v])
               for x in product("abcd", repeat=len(some)) for col in [{**given, **dict(zip(some, x))}])


def says(name: str, w: str, q: str) -> bool:
    """The sentences on V4 and V5: can the side be continued with h = q?"""
    l2, l4, l6 = w[1], w[3], w[5]
    if name == "V4":
        return not (l2 == l4 != q and l6 != q)
    return not (l2 == l6 != q and l4 in (q, l2))


def check_sentences(cfgs, sides, say=says) -> int:
    n = 0
    for s in sides:
        if s["name"] in ("V4", "V5"):
            for w in map("".join, product("abcd", repeat=7)):
                if len({w[0], w[2], w[4], w[6]}) == 1 and w[0] not in w[1::2]:
                    for q in set("abcd") - {w[0]}:
                        need(goes_on(cfgs, s, w, q) == say(s["name"], w, q), "sentence", f"{s['name']} {w} {q}")
                        n += 1
                    need(sum(not say(s["name"], w, q) for q in set("abcd") - {w[0]}) <= 2, "sentence", w)
    return n


# --------------------------------------------------------------------------
# rules for the words left over
# --------------------------------------------------------------------------

def rule_21(w: str) -> bool:
    """Is the word left over? 12 has colour a, 18 the colour z other than a, l1, l11, and 13 the colour l11. Along 14, 15, 16, 17
    a colour other than a, the one before and l3, l5, l7, l9 is to be chosen, the last one different from z."""
    a, (z,) = w[1], set("abcd") - {w[1], w[0], w[10]}
    may = {w[10]}
    for i in (3, 5, 7, 9):
        may = {x for x in "abcd" for y in may if x not in (a, y, w[i - 1])}
    return may <= {z}


def rule_134(w: str) -> bool:
    """Is the word left over? b is the colour of 2; p, s are those of 8, 9; z is the colour other than a, p, s."""
    a, b, p, s = w[0], w[1], w[7], w[8]
    (z,) = set("abcd") - {a, p, s}
    same = b == w[3]
    return same and b == p or same and b == s and p in (w[5], w[10]) or w[10] == p and w[5] == s and (b == z or not same)


def rule_26(w: str) -> bool:
    """Is the word a b c x c a y a z left over?"""
    return w[3] == "a" or w[6] == "c" or w[8] == "b"


RULES = {21: rule_21, 134: rule_134, 26: rule_26}


def check_rules(left: dict, words: dict, rules=None) -> dict[int, int]:
    """left, words: configuration -> the words left over, the words allowed."""
    for i, rule in (rules or RULES).items():
        need({w for w in words[i] if rule(w)} == set(left[i]), "sentence", f"the rule for the words left over in {i}")
    return {i: len(left[i]) for i in RULES}
