"""What the draft L010 says in words about single configurations, as programs. Used by src/check_merge_walk.py.

rule(index, word): the colouring rules of sections 6 and 7 for the configurations 24, 27, 48, 349 and 350.
common_swaps(index, word): the two common swaps of section 7, with the new colourings.
own_families(): the two families of swaps in the list of 344 that are neither windows nor fans nor tail families.
"""
from __future__ import annotations

from .merge_walk import block_of, exchange, forced, is_union, need, standard, swapped, walk_to, ways

RULES = (24, 27, 48, 349, 350)
LABELS = {349: (7, 9, 9, 11), 350: (7, 7, 9, 11)}


def named(word: str, fixed: dict[int, str], then=()) -> str:
    """The colours renamed so that position p has the colour fixed[p]; the other names, in the order a, b, c, d, go to
    the other colours in the order of the positions in `then` and after that of all positions."""
    names: dict[str, str] = {}
    for p, x in fixed.items():
        need(names.get(word[p - 1], x) == x and (word[p - 1] in names or x not in names.values()), "names", word)
        names[word[p - 1]] = x
    for p in (*then, *range(1, len(word) + 1)):
        if word[p - 1] not in names:
            names[word[p - 1]] = next(x for x in "abcd" if x not in names.values())
    return "".join(names[x] for x in word)


def other(x: str, pair: str = "cd") -> str:
    """A colour of the pair that is not x."""
    return next(y for y in pair if y != x)


def rule_24(word: str):
    w = named(word, {1: "a", 4: "b"}, [5])
    at = dict(enumerate(w, 1))
    need(at[5] in "ac", "rule", "position 5")
    if at[2] != "b":
        y = other(at[8])
        z = exchange(y, "cd")
        if at[5] == "c":
            return w, {9: "b", 10: "d", 11: "a", 12: z, 13: y}
        return w, {9: "b", 10: z, 11: y, 12: z, 13: y}
    if at[5] == "c" and at[8] != "b":
        return w, {9: "c", 10: "d", 11: "a", 12: "d", 13: "b"}
    return w, None


def rule_27(word: str):
    w = named(word, {1: "a", 6: "b", 9: "c"})
    at = dict(enumerate(w, 1))
    if at[2] != "b" and at[7] == "c" and at[4] != "c":
        return w, {10: "b", 11: "c", 12: "d", 13: "c", 14: "d", 15: "a"}
    if at[2] != "b" and at[7] != "c":
        y = other(at[4])
        return w, {10: "b", 11: y, 12: exchange(y, "cd"), 13: "a", 14: "d", 15: "c"}
    if at[2] != "c" and at[4] != "b" and at[7] != "c":
        return w, {10: "c", 11: "b", 12: "d", 13: "a", 14: "d", 15: "c"}
    return w, None


def colour_circuit(lists: list[str]) -> str:
    """The List Lemma, by its proof: the circuit x_0, x_1, ... coloured from lists of two or more colours. There must be
    two neighbours of which one has a colour that the other has not."""
    m = len(lists)
    for i in range(m):
        for step in (1, -1):            # x_i and the vertex before it, against the direction of `step`
            for start in lists[i]:
                if start in lists[(i - step) % m]:
                    continue
                out = {i: start}
                for t in range(1, m):
                    j = (i + step * t) % m
                    out[j] = next(q for q in lists[j] if q != out[(j - step) % m])
                return "".join(out[j] for j in range(m))
    need(False, "list lemma", "all lists are equal")


def rule_48(word: str):
    w = named(word, {2: "a", 1: "b"}, [7, 9])
    n1, n3, n5, n7, n9 = (w[p - 1] for p in (1, 3, 5, 7, 9))
    if n7 == "b":
        if n9 == "b" or n3 == n5 == "b":
            return w, None
        need(n9 == "c", "rule", "position 9")
        minus = lambda x: "bcd".replace(x, "")
        x12, x13, x14, x15, x16 = colour_circuit(["cd", minus(n3), minus(n5), "cd", "cd"])
        x17 = "b"
    else:
        need(n7 == "c", "rule", "position 7")
        if n9 == "b":
            x15, x14, x13, x12, x16 = walk_to("b", [n5, n3, n1, n1], None)
            need(x16 in "cd", "rule", "the end 16")
            x17 = exchange(x16, "cd")
        elif n9 == "c":
            x16, x12, x13, x14, x15 = walk_to("c", [n1, n3, n5, n7], None)
            need(x15 in "bd", "rule", "the end 15")
            x17 = exchange(x15, "bd")
        else:
            walk, x16, x17 = walk_to("d", [n3, n5, n7], "b"), "c", "b"
            if walk is None:
                walk, x16, x17 = walk_to("c", [n3, n5, n7], "d"), "d", "c"
            need(walk, "rule", "one of the two walks")
            x12, x13, x14, x15 = walk
            need(x15 == ("d" if x16 == "c" else "b"), "rule", "15")
    return w, {11: "a", 12: x12, 13: x13, 14: x14, 15: x15, 16: x16, 17: x17}


# Section 7. For the colours of (3, 4): the colour of 12 and those of 13, 14, 15
FRONT = {"ac": ("c", "dbd"), "ca": ("c", "dbd"), "cd": ("b", "dac")}
# the common swaps: positions, then the new colours of 12 and of 13, 14, 15
COMMON = {"ac": (({3}, "b", "cad"), ({4, 5}, "b", "dcd")),
          "ca": (({4}, "b", "dac"), ({2, 3}, "b", "dcd")),
          "cd": (({4}, "c", "dbd"), ({5}, "c", "dab"))}


def behind(index: int, w: str) -> str:
    """The labels of 16, 19, 20, 18."""
    return "".join(w[p - 1] for p in LABELS[index])


def colours_350(start: str, front: str, walk: str) -> dict[int, str]:
    need(walk[0] == start and walk[-1] != start, "rule", "the walk round 17")
    return {12: start, **dict(zip((13, 14, 15), front)), **dict(zip((16, 19, 20, 18), walk[1:])), 17: "a"}


def rule_350(index: int, word: str):
    w = named(word, {1: "a", 2: "b"}, [3, 4])
    need(w[2:4] in FRONT, "rule", "positions 3, 4")
    start, front = FRONT[w[2:4]]
    walk = walk_to(start, behind(index, w), start)
    if walk is None:
        need(forced(start, behind(index, w))[-1] == start, "rule", "blocked")
        return w, None
    return w, colours_350(start, front, walk)


def rule(index: int, word: str):
    """(the word renamed as in the text, the colours of K given by the rule or None if the word is left over)"""
    if index in LABELS:
        return rule_350(index, word)
    return {24: rule_24, 27: rule_27, 48: rule_48}[index](word)


def common_swaps(index: int, word: str) -> list[tuple[str, str, dict[int, str]]]:
    """For a word left over in section 7 whose labels are not all d: (standard form of the result, the result with the
    names of the text, the colours of K), for the two common swaps. The split is ad | bc in the names of the text."""
    w = named(word, {1: "a", 2: "b"}, [3, 4])
    L = behind(index, w)
    if set(L) == {"d"}:
        return []
    out = []
    for places, start, front in COMMON[w[2:4]]:
        v = swapped(w, "ad|bc", places)
        need(behind(index, v) == L, "common swap", "the labels are touched")
        walk = walk_to(start, L, start)
        need(walk, "common swap", "both b and c are blocked")
        out.append((standard(v), v, colours_350(start, front, walk)))
    return out


# --------------------------------------------------------------------------
# the two families of 344
# --------------------------------------------------------------------------

FAMILY_1 = ("ababababab", "ac|bd", ({2, 4}, {5}, {2, 4, 5, 9, 10}, {6}, {4}))
FAMILY_2 = ("ababcabdad", "ac|bd", ({5, 6, 9}, {4, 5, 6, 7, 8}, {3}, {4}))


def own_families() -> int:
    """The case distinctions of section 5 for every pattern. Returns the number of patterns."""
    n = 0
    word, split, _ = FAMILY_1
    for blocks in ways(word, split):
        n += 1
        B = lambda p: block_of(blocks, p)
        if any(len(B(p)) == 1 for p in (4, 5, 6)):
            continue
        need(len(B(5)) > 1 and not B(5) & {3, 7}, "own family", "5 with 1 or 9")
        if 1 in B(5):
            need(B(4) == {2, 4}, "own family", "{2, 4}")
        else:
            need(
                B(5) == {5, 9} and is_union({2, 4, 10}, blocks) and is_union({2, 4, 5, 9, 10}, blocks),
                "own family",
                "5~9",
            )
    word, split, _ = FAMILY_2
    for blocks in ways(word, split):
        n += 1
        B = lambda p: block_of(blocks, p)
        if B(3) == {3} or B(4) == {4}:
            continue
        need(
            2 not in B(4) and B(4) & {7, 10} and B(5) >= {5, 6} and B(7) >= {7, 8},
            "own family",
            "4 with {7, 8} or 10",
        )
        if 10 in B(4):
            need(is_union({5, 6, 9}, blocks), "own family", "4~10")
        else:
            need(B(5) == {5, 6} and B(4) == {4, 7, 8} and is_union({4, 5, 6, 7, 8}, blocks), "own family", "4~{7, 8}")
    return n
