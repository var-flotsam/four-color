"""Stage 3: the Kempe-chain closure started from Ext together with the exact forced-zero set Z.

Usage:  python -m src.stage3_hybrid_closure [cache=DIR] [out=FILE] [RING ...]
        python -m src.stage3_hybrid_closure regress [cache=DIR]
        python -m src.stage3_hybrid_closure verify [cache=DIR] [RING ...]

Without RING: ring sizes 6 to 11 (127 configurations). `cache=DIR` reads the
Kempe orbits (kempe_r{RING}.npz) and the standard rounds (rounds_r{RING}.npz)
from DIR in place of .cache/; nothing is ever written there by this module,
and it stops if one of the two files is missing rather than compute it.
`regress` recomputes the plain closure of every configuration of ring size 6
to 11 and compares it with results/stage2_closure.csv and with the rounds
file; it writes nothing. `verify` builds every Kempe orbit a second time,
from the definition in lemma L001 and without the cached table or the code
that made it (`orbit_table`), and tests with those orbits that C' and M_Z of
every configuration are what the csv says: each removal is justified by
earlier ones, and the set left over is consistent (`verify_closure`). With
the same orbits it counts the certificate lines again, colouring by
colouring (`lines_by_definition`), and it recomputes the merge columns with
the reference rule `partition_is_safe` and a test of "constant on the merge"
made on the colourings themselves, not on B (`merges_by_definition`); both
are compared with the csv. It writes nothing either.

What is measured. For a configuration K with ring size r: Ext is the set of
ring colourings that extend into K, N the others, C' the largest consistent
subset of N (src/reducibility.py), and Z the set of colourings of N on which
every counting identity forces the number of colourings of the outside graph
to be 0 (L004, Theorem B; `exact` rows of results/stage3_exact_z_r{r}.csv,
sets read from results/exact_z_r{r}/INDEX.txt.gz). Define

    M_Z = the largest consistent subset of N minus Z.

It is computed by the same iteration as C', started from N minus Z instead
of N: `closure_profile` of src/stage2_closure.py (and `maximal_consistent` of
src/reducibility.py) take a list `extendable`, set the starting set to
"everything except that list", and then only remove colourings; they use the
list in no other way. So passing Ext united with Z gives M_Z. M_Z is inside
C' and inside N minus Z.

Why M_Z matters is an argument written out in notes/cloud-hybrid-closure.md.
It is NOT a lemma of the repository; this module only computes sets.

Everything here is exact: integer and set computations, no solver and no
floating point (medians are printed with one decimal and are halves of
integers). Inputs that are taken as given, not recomputed here:
  - Ext and the standard rounds, from rounds_r{r}.npz (entry 0 = extends,
    k > 0 = removed in round k of the plain closure, -1 = in C');
  - the Kempe orbits, from kempe_r{r}.npz;
  - Z, from the vector files; this module does not re-check the certificate
    and the witness (src.check_exact_z does), it requires the csv row to say
    exact = yes and the file to have the SHA-256 recorded in that row;
  - the list of safe merges, `safe_partitions` of src.stage3_merge_survey,
    the function src.check_exact_z uses;
  - B, `relation_matrix` of src.counting.
The colouring ids are the same everywhere: positions in
`canonical_colorings(r)`. That is what the rows of B are, what the vector
files list (docstring of src/check_exact_z.py), and what the keys 3*id+split
of the Kempe orbits and the entries of the rounds file refer to. It is also
tested on every configuration: Z must lie inside N as the rounds file gives
it, and the counts of N, Z and of the merges must equal the stored csv row.

Columns of results/stage3_hybrid_closure.csv (one row per configuration):

  index, ring, verdict        D or C (results/stage1.csv)
  colourings, nonextending    number of ring colourings; |N|
  z, alone                    |Z|; yes if Z = N
  c_prime                     |C'| (0 for D)
  z_rounds, z_surviving       standard round (plain closure) of the colourings
                              of Z that the plain closure removes, as
                              "min median max" (empty if there is none); the
                              number of colourings of Z that are in C'
  rest_rounds, rest_surviving the same for N minus Z
  m_z                         |M_Z|
  c_prime_minus_z             |C' minus Z| (M_Z is inside it; the difference
                              is what chains remove after Z has been taken out)
  plain_rounds, plain_lines   rounds and certificate lines of the plain
                              closure, recomputed here; `stored` says whether
                              b, rounds and kempe_lines equal the row of
                              results/stage2_closure.csv
  hybrid_rounds, hybrid_lines the same two numbers for the closure started
                              from Ext united with Z. Lines are counted as in
                              src.stage2_closure: a colouring removed in a
                              round costs Cat(k) lines for the cheapest split
                              all of whose orbits through it leave the
                              current set. Colourings of Z are in the start
                              set and cost no line here (their price is the
                              identity certificate, which is not counted in
                              this column).
  plain_lines_rest            the plain lines of the colourings of N minus Z
                              that the plain closure removes
  hybrid_lines_same           the hybrid lines of those same colourings (the
                              hybrid closure removes all of them); the hybrid
                              closure may remove more, hence hybrid_lines >=
                              hybrid_lines_same
  safe_merges                 number of safe merges
  merge_outright              no colouring constant on the merge is in N
  merge_in_z                  some are, and all of them are in Z (the "with
                              certificate" count of the exact csv)
  merge_off_c_prime           no colouring constant on the merge is in C'
                              (chains alone, no identity)
  merge_off_m_z               no colouring constant on the merge is in M_Z
  merge_new                   of those, the merges that are in none of the
                              three classes before: needs Z and chains
  coarsest_off_m_z, blocks    the merge with the fewest blocks among
                              merge_off_m_z (first in the order of NCP(r) on
                              ties), written as the survey writes merges, and
                              its number of blocks; empty if there is none
  least_outside_z, at         least number of colourings of N minus Z that
                              are constant on a safe merge, over all safe
                              merges, and one merge where it is attained
                              (coarsest first). 0 exactly when merge_outright
                              + merge_in_z > 0.
  least_in_c_prime, least_in_m_z   the same minimum for C' and for M_Z

The csv holds no run time (it is printed per configuration instead), so
that a second run gives the same bytes.
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import sys
import time
from pathlib import Path

import numpy as np

from . import reducibility as red
from .counting import proper_noncrossing, relation_matrix
from .reducibility import canonical_colorings
from .rsst_format import parse
from .stage2_closure import closure_profile, pattern_counts

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
OUT = RES / "stage3_hybrid_closure.csv"
RINGS = (6, 7, 8, 9, 10, 11)
COLUMNS = ("index", "ring", "verdict", "colourings", "nonextending", "z", "alone", "c_prime",
           "z_rounds", "z_surviving", "rest_rounds", "rest_surviving", "m_z", "c_prime_minus_z",
           "plain_rounds", "plain_lines", "stored", "hybrid_rounds", "hybrid_lines",
           "plain_lines_rest", "hybrid_lines_same",
           "safe_merges", "merge_outright", "merge_in_z", "merge_off_c_prime", "merge_off_m_z", "merge_new",
           "coarsest_off_m_z", "blocks", "least_outside_z", "at", "least_in_c_prime", "least_in_m_z")
LINE_COLUMNS = ("plain_lines", "hybrid_lines", "plain_lines_rest", "hybrid_lines_same")
MERGE_COLUMNS = COLUMNS[COLUMNS.index("safe_merges"):]


# --------------------------------------------------------------------------
# inputs
# --------------------------------------------------------------------------

def _rows(path: Path) -> dict:
    with path.open(newline="") as f:
        return {int(row["index"]): row for row in csv.DictReader(f)}


def load_orbits(ring: int, cache=None) -> list:
    """The Kempe orbits of the ring, read from the cache; never computed here."""
    cache = Path(cache) if cache else red.CACHE
    f = cache / f"kempe_r{ring}.npz"
    if not f.exists():
        raise SystemExit(f"{f} is missing (this module does not build it)")
    with np.load(f) as z:
        return [z[k] for k in sorted(z.files, key=lambda s: int(s[1:]))]


def load_rounds(ring: int, cache=None) -> dict:
    """index -> array of standard rounds (0 extends, k removed in round k, -1 in C')."""
    cache = Path(cache) if cache else red.CACHE
    f = cache / f"rounds_r{ring}.npz"
    if not f.exists():
        raise SystemExit(f"{f} is missing (this module does not build it)")
    with np.load(f) as z:
        return {int(k): z[k].astype(np.int64) for k in z.files}


def read_z(ring: int, config: int, exact_row: dict) -> np.ndarray:
    """Positions of the colourings of Z, from the stored vector file. Only the
    header and the z0 line are read. The csv row must call the set exact and
    record the SHA-256 that the file has."""
    if exact_row.get("exact") != "yes":
        raise SystemExit(f"configuration {config}: the stored row does not say exact = yes")
    path = ROOT / exact_row["file"]
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != exact_row["file_sha256"]:
        raise SystemExit(f"{path}: not the file recorded in the csv (SHA-256 differs)")
    lines = gzip.decompress(raw).replace(b"\r\n", b"\n").split(b"\n", 7)[:7]
    words = [line.decode("ascii").split(" ") for line in lines]
    n = len(canonical_colorings(ring))
    if words[0] != ["exact-z", "1"] or words[1] != ["ring", str(ring)] or words[2] != ["config", str(config)] \
            or words[3] != ["colourings", str(n)] or words[5][0] != "z0":
        raise SystemExit(f"{path}: unexpected header")
    z = np.array([int(w) for w in words[6] if w], dtype=np.int64)
    if len(z) != int(words[5][1]) or (len(z) and (np.any(np.diff(z) <= 0) or z[0] < 0 or z[-1] >= n)):
        raise SystemExit(f"{path}: the z0 line is not an increasing list of {words[5][1]} positions")
    return z


# --------------------------------------------------------------------------
# the closure, colouring by colouring
# --------------------------------------------------------------------------

def closure_detail(r: int, start_good, orbits):
    """The iteration of `closure_profile` (src.stage2_closure), keeping for
    every colouring the round in which it is removed and the lines it costs.

    `start_good`: positions of the colourings outside the starting set.
    Returns (final set as a boolean array, round per colouring, lines per
    colouring); round is 0 for the colourings of `start_good`, -1 for the
    colourings of the final set."""
    n = len(canonical_colorings(r))
    pats = pattern_counts(r)
    inside = np.ones(n, dtype=bool)
    inside[start_good] = False
    rnd = np.where(inside, -1, 0).astype(np.int64)
    cost = np.zeros(n, dtype=np.int64)
    live, t = orbits, 0
    while True:
        t += 1
        in3 = np.repeat(inside, 3)
        live = [o[in3[o].all(axis=1)] for o in live]          # orbits lying entirely in the current set
        mark = np.zeros(3 * n, dtype=bool)
        for o in live:
            mark[o.ravel()] = True
        if r % 2 == 0:                                        # colouring 0 is 0101...: splits 1 and 2 coincide
            mark[1] = mark[2] = mark[1] | mark[2]
        ok = mark.reshape(n, 3)
        new = inside & ok.all(axis=1)
        removed = inside & ~new
        if not removed.any():
            return inside, rnd, cost
        price = np.where(ok, np.iinfo(np.int64).max, pats)    # splits with no orbit left in the set
        cost[removed] = price[removed].min(axis=1)
        rnd[removed] = t
        inside = new


def _three(values) -> str:
    """'min median max' of a list of integers ('' if empty); the median with one decimal."""
    if len(values) == 0:
        return ""
    v = np.sort(np.asarray(values, dtype=np.int64))
    m = len(v)
    twice = int(v[(m - 1) // 2] + v[m // 2])
    return f"{int(v[0])} {twice // 2}.{'5' if twice % 2 else '0'} {int(v[-1])}"


# --------------------------------------------------------------------------
# one configuration
# --------------------------------------------------------------------------

def one(c, rnd, z, orbits, B, safe, verdict: str, exact_row: dict, closure_row: dict) -> dict:
    """The csv row of configuration `c`. rnd: its standard rounds; z: positions
    of Z; safe: indices of the safe merges in NCP(r)."""
    from .stage3_merge_survey import describe
    t0 = time.time()
    r = c.r
    taus = proper_noncrossing(r)
    n = len(rnd)
    ext = np.flatnonzero(rnd == 0)
    non = rnd != 0
    in_z = np.zeros(n, dtype=bool)
    in_z[z] = True
    if not non[z].all():
        raise SystemExit(f"configuration {c.index}: Z is not inside N (are the colouring ids the same?)")
    if int(non.sum()) != int(exact_row["nonextending"]) or len(z) != int(exact_row["z0_size"]):
        raise SystemExit(f"configuration {c.index}: |N| or |Z| differs from the stored row")
    rest = non & ~in_z

    # the plain closure, and that it is the stored one
    plain_set, plain_rnd, plain_cost = closure_detail(r, ext, orbits)
    ref_set, ref_sizes, ref_lines = closure_profile(r, ext, orbits)
    if not (np.array_equal(plain_set, ref_set) and int(plain_cost.sum()) == ref_lines
            and int(plain_rnd.max()) == len(ref_sizes) - 1):
        raise SystemExit(f"configuration {c.index}: closure_detail and closure_profile differ (plain)")
    if not np.array_equal(plain_rnd, rnd):
        raise SystemExit(f"configuration {c.index}: the plain rounds differ from the rounds file")
    stored = (int(closure_row["b"]) == int(plain_set.sum()) and int(closure_row["rounds"]) == len(ref_sizes) - 1
              and int(closure_row["kempe_lines"]) == ref_lines and int(closure_row["a"]) == len(ext)
              and closure_row["sizes"] == " ".join(map(str, ref_sizes)))

    # the closure started from Ext united with Z
    start = np.flatnonzero(~rest)
    m_z, hyb_rnd, hyb_cost = closure_detail(r, start, orbits)
    ref_set, ref_sizes, ref_lines = closure_profile(r, start, orbits)
    if not (np.array_equal(m_z, ref_set) and int(hyb_cost.sum()) == ref_lines
            and int(hyb_rnd.max(initial=0)) == len(ref_sizes) - 1):
        raise SystemExit(f"configuration {c.index}: closure_detail and closure_profile differ (hybrid)")
    if (m_z & ~plain_set).any() or (m_z & ~rest).any():
        raise SystemExit(f"configuration {c.index}: M_Z is not inside C' minus Z")
    if not np.array_equal(m_z, red.maximal_consistent(r, start.tolist(), orbits)):
        raise SystemExit(f"configuration {c.index}: maximal_consistent gives another M_Z")
    same = rest & ~plain_set                                  # outside Z, removed by the plain closure
    if (m_z & same).any():
        raise SystemExit(f"configuration {c.index}: the hybrid closure keeps a colouring the plain one removes")

    # merges
    counts = dict(outright=0, in_z=0, off_c=0, off_m=0, new=0)
    coarsest = None
    least = {}                                                # name -> (count, blocks, j)
    for j in safe:
        const = B[:, j].astype(bool)
        t_non = int((const & non).sum())
        t_rest = int((const & rest).sum())
        t_c = int((const & plain_set).sum())
        t_m = int((const & m_z).sum())
        outright, with_z = t_non == 0, t_non > 0 and t_rest == 0
        counts["outright"] += outright
        counts["in_z"] += with_z
        counts["off_c"] += t_c == 0
        counts["off_m"] += t_m == 0
        if t_m == 0:
            counts["new"] += not (outright or with_z or t_c == 0)
            if coarsest is None or (len(taus[j]), j) < coarsest:
                coarsest = (len(taus[j]), j)
        for name, v in (("z", t_rest), ("c", t_c), ("m", t_m)):
            key = (v, len(taus[j]), j)
            if name not in least or key < least[name]:
                least[name] = key
    if (len(safe), counts["outright"], counts["in_z"]) != tuple(
            int(exact_row[k]) for k in ("safe_merges", "outright", "with_certificate")):
        raise SystemExit(f"configuration {c.index}: merge counts differ from the stored row")

    return dict(
        index=c.index, ring=r, verdict=verdict, colourings=n, nonextending=int(non.sum()), z=len(z),
        alone="yes" if not rest.any() else "no", c_prime=int(plain_set.sum()),
        z_rounds=_three(rnd[in_z & (rnd > 0)]), z_surviving=int((in_z & plain_set).sum()),
        rest_rounds=_three(rnd[rest & (rnd > 0)]), rest_surviving=int((rest & plain_set).sum()),
        m_z=int(m_z.sum()), c_prime_minus_z=int((plain_set & ~in_z).sum()),
        plain_rounds=int(plain_rnd.max()), plain_lines=int(plain_cost.sum()), stored="yes" if stored else "NO",
        hybrid_rounds=int(hyb_rnd.max(initial=0)), hybrid_lines=int(hyb_cost.sum()),
        plain_lines_rest=int(plain_cost[same].sum()), hybrid_lines_same=int(hyb_cost[same].sum()),
        safe_merges=len(safe), merge_outright=counts["outright"], merge_in_z=counts["in_z"],
        merge_off_c_prime=counts["off_c"], merge_off_m_z=counts["off_m"], merge_new=counts["new"],
        coarsest_off_m_z=describe(taus[coarsest[1]]) if coarsest else "", blocks=coarsest[0] if coarsest else "",
        least_outside_z=least["z"][0] if safe else "", at=describe(taus[least["z"][2]]) if safe else "",
        least_in_c_prime=least["c"][0] if safe else "", least_in_m_z=least["m"][0] if safe else "",
        seconds=f"{time.time() - t0:.1f}")


# --------------------------------------------------------------------------
# a second computation of the orbits, from the definition
# --------------------------------------------------------------------------

def _matchings(points):
    """Perfect matchings of the points (an increasing list) with no two pairs crossing."""
    if not points:
        yield []
        return
    first = points[0]
    for i in range(1, len(points), 2):                        # an even number of points on either side
        for a in _matchings(points[1:i]):
            for b in _matchings(points[i + 1:]):
                yield [(first, points[i])] + a + b


def orbit_table(r: int) -> dict:
    """Every orbit O(phi, theta, m) of lemma L001, computed from the definition
    there and from nothing in src.reducibility except the list of colourings.

    The colours are 0..3 with addition = bitwise exclusive or; theta is 1, 2
    or 3 and swaps the colours inside the pairs {0, theta} and the other two.
    Returns k -> (owner, members): one row per orbit with 2k change edges;
    owner = 3 * id + (theta - 1), members = the ids of the 2^k colourings of
    the orbit (up to renaming, block of arc 0 never swapped)."""
    canon = canonical_colorings(r)
    position = {c: i for i, c in enumerate(canon)}

    def ident(col):
        names, out = {}, []
        for v in col:
            out.append(names.setdefault(v, len(names)))
        return position[tuple(out)]

    shapes = {}                                               # pattern of the pairs -> list of lists of masks
    owners, rows = {}, {}
    for i, phi in enumerate(canon):
        for theta in (1, 2, 3):
            side = tuple(v in (0, theta) for v in phi)
            if side not in shapes:
                changes = [e for e in range(r) if side[e] != side[(e + 1) % r]]
                k = len(changes) // 2
                arc_of = [0] * r                              # arc j+1 starts after change edge j; the last is arc 0
                for v in range(r):
                    arc_of[v] = sum(1 for e in changes if e < v) % (2 * k) if k else 0
                found = []
                for m in _matchings(list(range(2 * k))):
                    # the chord joining change edges a < b has the arcs a+1 .. b on one side
                    region = [tuple(a < arc <= b for a, b in m) for arc in range(2 * k)] if k else [()]
                    blocks = sorted(set(region), key=region.index)
                    assert len(blocks) == k + 1
                    free = [b for b in blocks if b != region[0]]
                    masks = []
                    for pick in range(1 << k):
                        chosen = {b for j, b in enumerate(free) if pick >> j & 1}
                        masks.append(tuple(region[arc_of[v]] in chosen for v in range(r)))
                    found.append(masks)
                shapes[side] = (k, found)
            k, found = shapes[side]
            for masks in found:
                owners.setdefault(k, []).append(3 * i + theta - 1)
                rows.setdefault(k, []).append([ident([v ^ theta if sw else v for v, sw in zip(phi, mask)])
                                               for mask in masks])
    return {k: (np.array(owners[k], dtype=np.int64), np.array(rows[k], dtype=np.int32)) for k in owners}


def verify_closure(r: int, start_good, final, rnd, table) -> str:
    """Tests, with the orbits of `orbit_table`, that `final` is the largest
    consistent set avoiding `start_good`, given the rounds `rnd` in which the
    other colourings were removed. '' if so, or else what fails.

    (1) Every colouring removed in round t has a split for which every orbit
        through it contains a colouring of `start_good` or one removed before
        round t. By induction on t no consistent set avoiding `start_good`
        contains it.
    (2) `final` is consistent: for every colouring in it and every split some
        orbit through it lies in `final`."""
    n = len(canonical_colorings(r))
    if not np.array_equal(final, rnd == -1) or (rnd[start_good] != 0).any() or int((rnd == 0).sum()) != len(start_good):
        return "rounds and sets do not fit together"

    def without(good):                                        # per (colouring, split): orbits with no good member
        count = np.zeros(3 * n, dtype=np.int64)
        for owner, members in table.values():
            np.add.at(count, owner[~good[members].any(axis=1)], 1)
        return count.reshape(n, 3)

    for t in range(1, int(rnd.max(initial=0)) + 1):
        earlier = (rnd >= 0) & (rnd < t)
        bad = np.flatnonzero((rnd == t) & ~(without(earlier) == 0).any(axis=1))
        if len(bad):
            return f"round {t}: colouring {int(bad[0])} has no split all of whose orbits meet the earlier ones ({len(bad)} such)"
    inside = np.zeros(3 * n, dtype=np.int64)
    for owner, members in table.values():
        np.add.at(inside, owner[final[members].all(axis=1)], 1)
    bad = np.flatnonzero(final & ~(inside.reshape(n, 3) > 0).all(axis=1))
    if len(bad):
        return f"the final set is not consistent at colouring {int(bad[0])} ({len(bad)} such)"
    return ""


def lines_by_definition(r: int, rnd, table) -> np.ndarray:
    """Certificate lines per colouring, counted from the orbits of
    `orbit_table` and the rounds `rnd` alone (0 = in the start, t = removed in
    round t, -1 = left over); nothing of `closure_detail`, `closure_profile`
    or `pattern_counts` is used.

    A colouring removed in round t costs the least, over the splits no orbit
    of which lies in the set as it is at the start of round t, of the number
    of orbits of that split through the colouring (one line per orbit: each
    of them has to be shown to leave the set). -1 where a removed colouring
    has no such split (then `rnd` is not a closure)."""
    n = len(canonical_colorings(r))
    total = np.zeros(3 * n, dtype=np.int64)
    for owner, _ in table.values():
        np.add.at(total, owner, 1)
    total = total.reshape(n, 3)
    cost = np.zeros(n, dtype=np.int64)
    for t in range(1, int(rnd.max(initial=0)) + 1):
        current = (rnd == -1) | (rnd >= t)
        full = np.zeros(3 * n, dtype=np.int64)                # orbits lying in the current set
        for owner, members in table.values():
            np.add.at(full, owner[current[members].all(axis=1)], 1)
        price = np.where(full.reshape(n, 3) == 0, total, np.iinfo(np.int64).max).min(axis=1)
        now = rnd == t
        cost[now] = np.where(price[now] == np.iinfo(np.int64).max, -1, price[now])
    return cost


def merges_by_definition(c, non, in_z, c_prime, m_z) -> dict:
    """The merge columns of the csv row of configuration `c`, a second time:
    safe merges by the reference rule `partition_is_safe` (not the pair tables
    of `safe_partitions`), "constant on the merge" read off the colourings
    (not off B). The four arguments are boolean arrays over the colourings."""
    from .stage3_merge_survey import describe
    from .stage3_small_identities import partition_is_safe
    r = c.r
    col = np.array(canonical_colorings(r), dtype=np.int8)
    rest = non & ~in_z
    count = dict(safe_merges=0, merge_outright=0, merge_in_z=0, merge_off_c_prime=0, merge_off_m_z=0, merge_new=0)
    coarsest, least = None, {}
    for j, tau in enumerate(proper_noncrossing(r)):
        if not partition_is_safe(c, tau):
            continue
        const = np.ones(len(col), dtype=bool)
        for b in tau:
            for v in b[1:]:
                const &= col[:, v] == col[:, b[0]]
        t_non, t_rest = int((const & non).sum()), int((const & rest).sum())
        t_c, t_m = int((const & c_prime).sum()), int((const & m_z).sum())
        count["safe_merges"] += 1
        count["merge_outright"] += t_non == 0
        count["merge_in_z"] += t_non > 0 and t_rest == 0
        count["merge_off_c_prime"] += t_c == 0
        count["merge_off_m_z"] += t_m == 0
        count["merge_new"] += t_m == 0 and t_non > 0 and t_rest > 0 and t_c > 0
        if t_m == 0 and (coarsest is None or (len(tau), j) < coarsest):
            coarsest = (len(tau), j, describe(tau))
        for name, v in (("z", t_rest), ("c", t_c), ("m", t_m)):
            if name not in least or (v, len(tau), j) < least[name][:3]:
                least[name] = (v, len(tau), j, describe(tau))
    some = count["safe_merges"] > 0
    out = {k: str(v) for k, v in count.items()}
    out.update(coarsest_off_m_z=coarsest[2] if coarsest else "", blocks=str(coarsest[0]) if coarsest else "",
               least_outside_z=str(least["z"][0]) if some else "", at=least["z"][3] if some else "",
               least_in_c_prime=str(least["c"][0]) if some else "", least_in_m_z=str(least["m"][0]) if some else "")
    return out


def verify(rings=RINGS, cache=None) -> bool:
    """`verify_closure` for the plain and for the hybrid closure of every
    configuration of the ring sizes given; the lines of both closures by
    `lines_by_definition` against `closure_detail`, colouring by colouring;
    and, if the csv is there, its row against the sets, the lines and
    `merges_by_definition`. Writes nothing."""
    cfgs = parse()
    stored = _rows(OUT) if OUT.exists() else {}
    good = True
    for r in rings:
        t0 = time.time()
        table = orbit_table(r)
        print(f"ring {r}: {sum(len(o) for o, _ in table.values())} orbits from the definition, {time.time() - t0:.0f} s",
              flush=True)
        orbits, rounds = load_orbits(r, cache), load_rounds(r, cache)
        exact = _rows(RES / f"stage3_exact_z_r{r}.csv")
        bad = compared = 0
        for c in (c for c in cfgs if c.r == r):
            rnd = rounds[c.index]
            z = read_z(r, c.index, exact[c.index])
            start = np.union1d(np.flatnonzero(rnd == 0), z)
            m_z, hyb_rnd, hyb_cost = closure_detail(r, start, orbits)
            _, plain_rnd, plain_cost = closure_detail(r, np.flatnonzero(rnd == 0), orbits)
            said = [verify_closure(r, np.flatnonzero(rnd == 0), rnd == -1, rnd, table),
                    verify_closure(r, start, m_z, hyb_rnd, table)]
            plain_again, hyb_again = lines_by_definition(r, rnd, table), lines_by_definition(r, hyb_rnd, table)
            more = []
            if not (np.array_equal(plain_rnd, rnd) and np.array_equal(plain_again, plain_cost)):
                more.append("the plain lines counted from the definition differ")
            if not np.array_equal(hyb_again, hyb_cost):
                more.append("the hybrid lines counted from the definition differ")
            if c.index in stored:
                compared += 1
                row = stored[c.index]
                in_z = np.zeros(len(rnd), dtype=bool)
                in_z[z] = True
                same = (rnd > 0) & ~in_z
                if int(row["m_z"]) != int(m_z.sum()) or int(row["c_prime"]) != int((rnd == -1).sum()):
                    more.append("the csv row has other sizes")
                if tuple(int(row[k]) for k in LINE_COLUMNS) != (int(plain_again.sum()), int(hyb_again.sum()),
                                                                int(plain_again[same].sum()), int(hyb_again[same].sum())):
                    more.append("the csv row has other lines")
                again = merges_by_definition(c, rnd != 0, in_z, rnd == -1, m_z)
                differ = [k for k in MERGE_COLUMNS if row[k] != again[k]]
                if differ:
                    more.append("the csv row has other merge columns: " + " ".join(differ))
            said.append("; ".join(more))
            if any(said):
                bad += 1
                print(f"configuration {c.index}: plain: {said[0] or 'holds'}; hybrid: {said[1] or 'holds'}"
                      + (f"; {said[2]}" if said[2] else ""), flush=True)
        n = sum(1 for c in cfgs if c.r == r)
        print(f"ring {r}: plain and hybrid closure and their lines confirmed for {n - bad} of {n} configurations "
              f"({compared} csv rows compared: sizes, lines, merge columns), {time.time() - t0:.0f} s", flush=True)
        good = good and not bad
    return good


# --------------------------------------------------------------------------
# all of them
# --------------------------------------------------------------------------

def survey(rings=RINGS, cache=None, show: bool = True) -> list:
    from .stage3_merge_survey import safe_partitions          # brings the survey module (and scipy) with it
    cfgs = parse()
    verdicts = {i: row["verdict"][0] for i, row in _rows(RES / "stage1.csv").items()}
    closure = _rows(RES / "stage2_closure.csv")
    out = []
    for r in rings:
        if r > 12:
            raise SystemExit("ring sizes above 12 are not for this module (memory)")
        t0 = time.time()
        orbits, rounds, B = load_orbits(r, cache), load_rounds(r, cache), relation_matrix(r)
        exact = _rows(RES / f"stage3_exact_z_r{r}.csv")
        for c in (c for c in cfgs if c.r == r):
            row = one(c, rounds[c.index], read_z(r, c.index, exact[c.index]), orbits, B, safe_partitions(c),
                      verdicts[c.index], exact[c.index], closure[c.index])
            out.append(row)
            if show:
                print(" ".join(f"{k}={row[k]}" for k in ("index", "ring", "verdict", "nonextending", "z", "c_prime",
                                                         "m_z", "plain_lines", "hybrid_lines", "merge_off_m_z",
                                                         "merge_new", "seconds")), flush=True)
        if show:
            print(f"ring {r}: {sum(1 for row in out if row['ring'] == r)} configurations, {time.time() - t0:.0f} s",
                  flush=True)
    return out


def write_csv(rows, path=None) -> Path:
    path = Path(path) if path else OUT
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(COLUMNS), lineterminator="\n", extrasaction="ignore")  # not `seconds`
        w.writeheader()
        w.writerows(sorted(rows, key=lambda d: d["index"]))
    return path


def summary(rows) -> str:
    """The totals that the note quotes, as text."""
    lines = []
    for v in "DC":
        part = [row for row in rows if row["verdict"] == v]
        lines.append(f"{v}: {len(part)} configurations; M_Z empty for {sum(row['m_z'] == 0 for row in part)}; "
                     f"plain lines {sum(row['plain_lines'] for row in part)}, hybrid lines "
                     f"{sum(row['hybrid_lines'] for row in part)}; lines drop for "
                     f"{sum(row['hybrid_lines'] < row['plain_lines'] for row in part)}; "
                     f"lines of the colourings outside Z: plain {sum(row['plain_lines_rest'] for row in part)}, "
                     f"hybrid {sum(row['hybrid_lines_same'] for row in part)}")
    c = [row for row in rows if row["verdict"] == "C"]
    lines.append("C with M_Z empty: " + (" ".join(str(row["index"]) for row in c if row["m_z"] == 0) or "none"))
    lines.append("C with M_Z smaller than C' minus Z: " +
                 (" ".join(f"{row['index']}({row['c_prime_minus_z']}->{row['m_z']})" for row in c
                           if row["m_z"] < row["c_prime_minus_z"]) or "none"))
    lines.append("merge_new > 0: " + (" ".join(f"{row['index']}({row['merge_new']})" for row in rows
                                               if row["merge_new"]) or "none"))
    none = [row for row in rows if row["merge_outright"] + row["merge_in_z"] == 0]
    lines.append(f"no merge with all its colourings of N in Z: {len(none)} configurations")
    lines.append(f"all rows as stored in stage2_closure.csv: {all(row['stored'] == 'yes' for row in rows)}")
    return "\n".join(lines)


def regress(cache=None) -> bool:
    """The plain closure of every configuration of ring size 6 to 11 against
    results/stage2_closure.csv and the rounds file. Writes nothing."""
    cfgs = parse()
    closure = _rows(RES / "stage2_closure.csv")
    good = True
    for r in RINGS:
        orbits, rounds = load_orbits(r, cache), load_rounds(r, cache)
        bad = []
        for c in (c for c in cfgs if c.r == r):
            ext = np.flatnonzero(rounds[c.index] == 0)
            final, sizes, lines = closure_profile(r, ext, orbits)
            row = closure[c.index]
            if (int(row["a"]), int(row["b"]), int(row["rounds"]), int(row["kempe_lines"]), row["sizes"]) != \
                    (len(ext), sizes[-1], len(sizes) - 1, lines, " ".join(map(str, sizes))) \
                    or not np.array_equal(final, rounds[c.index] == -1):
                bad.append(c.index)
        n = sum(1 for c in cfgs if c.r == r)
        print(f"ring {r}: {n - len(bad)} of {n} rows as stored" + (f"; DIFFERENT: {bad}" if bad else ""), flush=True)
        good = good and not bad
    return good


def main(argv) -> int:
    cache = out = None
    words = []
    for a in argv:
        if a.startswith("cache="):
            cache = a[6:]
        elif a.startswith("out="):
            out = a[4:]
        else:
            words.append(a)
    if words[:1] == ["regress"]:
        return 0 if regress(cache) else 1
    if words[:1] == ["verify"]:
        return 0 if verify(tuple(int(w) for w in words[1:]) or RINGS, cache) else 1
    rings = tuple(int(w) for w in words) or RINGS
    t0 = time.time()
    rows = survey(rings, cache)
    print(summary(rows))
    print("wrote", write_csv(rows, out), f"({len(rows)} rows, {time.time() - t0:.0f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
