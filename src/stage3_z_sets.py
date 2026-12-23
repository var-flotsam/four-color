"""Symmetry and coincidence checks on the exact forced-zero sets Z.

Usage:  python -m src.stage3_z_sets                 rings 6 to 12, writes the two csv files
        python -m src.stage3_z_sets RING [RING...]  those rings only (csv files are
                                                    written only for the full run)
        python -m src.stage3_z_sets selftest        tests of this module's own tables
        python -m src.stage3_z_sets ids RING        prints the colourings that are in Z
                                                    for no / for every configuration
        python -m src.stage3_z_sets pair RING K L   how far Ext and Z of K and L are apart
        python -m src.stage3_z_sets planted [RING...]  how often the invariance test sees
                                                    a Z with one colouring removed or
                                                    one colouring added (every case)
        options: recompute  (Ext is also recomputed with `extendable_ids` and
                             compared with the cache file; exact, slow at ring 12)

Nothing here solves anything. Every statement is a comparison of finite sets
of colouring ids. numpy and the standard library only.

Inputs, all read-only and all shared with the checker src/check_exact_z.py
and with whatever second verifier reads the same files:

  Z     the line `z0` of the stored file of each configuration, the file
        named in the column `file` of results/stage3_exact_z_r{RING}.csv.
        Only the first seven lines are parsed (the vectors are not); the
        whole file is read once as bytes for its sha256. The
        sha256 of the file is compared with the column `file_sha256`, the
        size of the set with `z0_size`. That the file passes the checker is
        NOT re-established here: the row says `exact = yes`, and the row is
        trusted for it.
  Ext   .cache/rounds_r{RING}.npz, entry 0 = extends. Its size is compared
        with the count `a` of the data file. With `recompute` it is compared
        with `extendable_ids` of src/reducibility.py as well.
  ids   position in `canonical_colorings(RING)` (src/reducibility.py).
  K     data/rsst/unavoidable.conf through `src.rsst_format.parse`.

Conventions. Ring positions are 0 .. r-1 (ring vertex i+1 of the data file).
A ring map g is a list, g[i] = where position i goes. The 2r maps of the
dihedral group are named `rot s` (i -> i+s) and `ref s` (i -> s-i). A map
moves a colouring by  new[g[i]] = old[i]  and the result is renamed so that
colours appear in order of first use. That gives a permutation of the
colouring ids for each g, and g.S is the image of a set S of ids.

What is tested.

1. Stabiliser. Stab(Ext) = { g : g.Ext = Ext }. Z is defined from Ext and
   from the relation matrix B alone, and B is carried to itself by every
   dihedral map (it permutes the non-crossing partitions). So g.Z = Z must
   hold for every g in Stab(Ext). Tested for each g; a failure is a defect in
   Ext, in the numbering, or in the stored Z.
   NOT CHECKED BY CODE: the premise that B is carried to itself. This module
   never loads B or the partitions; the premise is an argument on paper
   (a ring map carries a non-crossing partition to a non-crossing partition
   and a colouring compatible with one to a colouring compatible with the
   image). A failure of the test would therefore have a fourth possible
   reading, a B that is not symmetric as built, which this module could not
   tell apart from the other three.
   Automorphisms. `automorphisms` lists all automorphisms of the graph of the
   free completion (adjacency lists only; no rotation system), by
   backtracking. Each one that maps the ring onto itself induces a ring map,
   which must be dihedral and must lie in Stab(Ext) (a colouring of the free
   completion is carried to a colouring). The set of induced ring maps is
   compared with that of `symmetries` in src/certificate.py.

2. Pairs, per ring size, as stored and up to the 2r maps: equality and
   inclusion of Ext and of Z.
   Monotonicity. Write N(K) for the non-extending colourings of K. Z(K) is
   the set of colourings c in N(K) such that (Bx)_c = 0 for every x with
   Bx = 0 on Ext(K) and Bx >= 0 on N(K). If Ext(K) contains g.Ext(L), every
   x admitted for K is admitted for g.L, so a colouring of N(K) outside Z(K)
   is outside g.Z(L):
       g.Z(L) minus Ext(K)  is inside  Z(K)   whenever  Ext(K) contains g.Ext(L).
   Tested for every ordered pair (K, L) of the same ring size, K = L
   included, and every g for which the premise holds. With K = L it is the
   invariance test of 1; with Ext(K) = g.Ext(L) both directions together say
   Z(K) = g.Z(L).
   NOT CHECKED BY CODE: this derivation, and the same premise on B as in 1
   (it is what makes g.Z(L) the forced-zero set of g.Ext(L)). Only the
   displayed inclusion is tested.

3. Per ring size: the number of distinct sets, and the colourings in no Z
   and in every Z.

Class ids in the csv are the smallest configuration index of the class.
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import sys
import time
from pathlib import Path

import numpy as np

from .reducibility import canonical_colorings
from .rsst_format import parse

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
RES = ROOT / "results"
RINGS = (6, 7, 8, 9, 10, 11, 12)
OUT_SETS = "stage3_z_sets.csv"
OUT_PAIRS = "stage3_z_pairs.csv"


# --------------------------------------------------------------------------
# ring maps and their action on colouring ids
# --------------------------------------------------------------------------

def dihedral(r: int) -> list[tuple[str, tuple[int, ...]]]:
    """The 2r maps, rotations first. Entry: (name, g) with g[i] the image of i."""
    out = [(f"rot {s}", tuple((i + s) % r for i in range(r))) for s in range(r)]
    out += [(f"ref {s}", tuple((s - i) % r for i in range(r))) for s in range(r)]
    return out


def colouring_table(r: int) -> tuple[np.ndarray, np.ndarray]:
    """(cols, codes): the canonical colourings as an array and their base-4
    codes (position i has weight 4**i). The codes are not in increasing
    order; `action` sorts them before looking one up."""
    cols = np.array(canonical_colorings(r), dtype=np.int64)
    weights = 4 ** np.arange(r, dtype=np.int64)
    return cols, cols @ weights


def action(r: int, g, cols: np.ndarray, codes: np.ndarray) -> np.ndarray:
    """perm with perm[k] = id of colouring k moved by g (new[g[i]] = old[i])."""
    m = cols.shape[0]
    new = np.empty_like(cols)
    for i in range(r):
        new[:, g[i]] = cols[:, i]
    # rename colours in order of first use, all rows at once
    rows = np.arange(m)
    name = np.full((m, 4), -1, dtype=np.int64)
    nxt = np.zeros(m, dtype=np.int64)
    out = np.empty_like(new)
    for j in range(r):
        c = new[:, j]
        fresh = name[rows, c] < 0
        name[rows[fresh], c[fresh]] = nxt[fresh]
        nxt[fresh] += 1
        out[:, j] = name[rows, c]
    code = out @ (4 ** np.arange(r, dtype=np.int64))
    order = np.argsort(codes, kind="stable")
    pos = np.searchsorted(codes[order], code)
    if (pos >= m).any() or (codes[order][np.minimum(pos, m - 1)] != code).any():
        raise AssertionError("a moved colouring is not in the list")
    perm = order[pos]
    if len(set(perm.tolist())) != m:
        raise AssertionError("the action is not a permutation")
    return perm


def actions(r: int) -> tuple[list[str], list[tuple[int, ...]], list[np.ndarray]]:
    cols, codes = colouring_table(r)
    names, maps, perms = [], [], []
    for nm, g in dihedral(r):
        names.append(nm)
        maps.append(g)
        perms.append(action(r, g, cols, codes))
    return names, maps, perms


def mask_of(ids, m: int) -> int:
    """A set of ids as a Python integer (bit k = id k)."""
    a = np.zeros(m, dtype=np.uint8)
    a[np.asarray(list(ids), dtype=np.int64)] = 1
    return int.from_bytes(np.packbits(a, bitorder="little").tobytes(), "little")


def ids_of(mask: int) -> list[int]:
    out = []
    while mask:
        low = mask & -mask
        out.append(low.bit_length() - 1)
        mask ^= low
    return out


def image(ids: np.ndarray, perm: np.ndarray, m: int) -> int:
    return mask_of(perm[ids], m) if len(ids) else 0


# --------------------------------------------------------------------------
# automorphisms of the free completion (own code; adjacency lists only)
# --------------------------------------------------------------------------

def automorphisms(n: int, adj: list[list[int]], limit: int = 100000) -> list[list[int]]:
    """All automorphisms of the graph on 1..n with neighbour lists adj[1..n],
    as 1-based maps (entry 0 unused). Backtracking in breadth-first order
    from vertex 1; a partial map is kept only if it preserves adjacency and
    non-adjacency among the vertices mapped so far and the degrees.
    Raises if more than `limit` are found (the list is never cut short)."""
    nb = [set(a) for a in adj]
    for v in range(1, n + 1):
        if v in nb[v] or any(v not in nb[w] for w in nb[v]):
            raise AssertionError("adjacency lists are not those of a simple graph")
    order, seen = [1], {1}
    for u in order:
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                order.append(w)
    if len(order) != n:
        raise AssertionError("the graph is not connected")
    deg = [len(a) for a in nb]
    earlier = [[u for u in order[:k] if u in nb[order[k]]] for k in range(n)]
    f = [0] * (n + 1)
    used = [False] * (n + 1)
    out: list[list[int]] = []

    def rec(k: int) -> None:
        if k == n:
            if len(out) >= limit:
                raise OverflowError(f"more than {limit} automorphisms; the list would be incomplete")
            out.append(f[:])
            return
        v = order[k]
        if earlier[k]:
            cand = nb[f[earlier[k][0]]]
        else:
            cand = range(1, n + 1)
        for w in cand:
            if used[w] or deg[w] != deg[v]:
                continue
            if all((f[u] in nb[w]) == (u in nb[v]) for u in order[:k]):
                f[v] = w
                used[w] = True
                rec(k + 1)
                used[w] = False
        f[v] = 0

    rec(0)
    return out


def is_automorphism(n: int, adj: list[list[int]], f: list[int]) -> bool:
    """Checked apart from the search: a permutation carrying edges to edges."""
    if sorted(f[1:]) != list(range(1, n + 1)):
        return False
    nb = [set(a) for a in adj]
    return all({f[w] for w in nb[v]} == nb[f[v]] for v in range(1, n + 1))


def ring_map(f: list[int], r: int):
    """The map of ring positions induced by f, or None if f moves a ring
    vertex off the ring."""
    g = tuple(f[i + 1] - 1 for i in range(r))
    return g if all(0 <= x < r for x in g) else None


# --------------------------------------------------------------------------
# inputs
# --------------------------------------------------------------------------

def read_z(path: Path) -> dict:
    """Header and z0 line of a stored file (format version 1 of
    src/check_exact_z.py). The vectors are not read."""
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    opener = gzip.open if path.name.endswith(".gz") else open
    lines = []
    with opener(path, "rt", encoding="ascii", newline="\n") as fh:
        for _ in range(7):
            lines.append(fh.readline().rstrip("\r\n"))
    if lines[0] != "exact-z 1":
        raise ValueError(f"{path}: not an exact-z 1 file")
    head = {}
    for key, line in zip(("ring", "config", "colourings", "partitions", "z0"), lines[1:6]):
        a, b = line.split()
        if a != key:
            raise ValueError(f"{path}: expected line '{key}', found '{line}'")
        head[key] = int(b)
    ids = [int(t) for t in lines[6].split()]
    if len(ids) != head["z0"]:
        raise ValueError(f"{path}: z0 says {head['z0']}, line has {len(ids)}")
    if any(b <= a for a, b in zip(ids, ids[1:])) or (ids and (ids[0] < 0 or ids[-1] >= head["colourings"])):
        raise ValueError(f"{path}: z0 ids not increasing or out of range")
    head["ids"] = ids
    head["sha256"] = sha
    return head


def load_ring(r: int, configs, recompute: bool, say) -> tuple[dict, list[str]]:
    """Ext and Z of every configuration of ring size r, with the checks on
    the inputs. Returns ({index: dict}, problems)."""
    m = len(canonical_colorings(r))
    rows = {int(x["index"]): x for x in csv.DictReader(open(RES / f"stage3_exact_z_r{r}.csv", newline=""))}
    rounds = np.load(CACHE / f"rounds_r{r}.npz")
    data, bad = {}, []
    for c in configs:
        if c.r != r:
            continue
        k = c.index
        if k not in rows:
            bad.append(f"{k}: no row in stage3_exact_z_r{r}.csv")
            continue
        row = rows[k]
        if row["exact"] != "yes":
            bad.append(f"{k}: row is not exact ({row['exact']})")
            continue
        rd = rounds[str(k)]
        if rd.shape != (m,):
            bad.append(f"{k}: rounds entry has shape {rd.shape}")
            continue
        ext = np.flatnonzero(rd == 0)
        if len(ext) != c.a:
            bad.append(f"{k}: Ext has {len(ext)} colourings, the data file says {c.a}")
        if recompute:
            from .reducibility import extendable_ids
            if sorted(extendable_ids(c.n, c.r, c.adj)) != ext.tolist():
                bad.append(f"{k}: Ext of the cache differs from extendable_ids")
        path = ROOT / row["file"]
        head = read_z(path)
        if head["sha256"] != row["file_sha256"]:
            bad.append(f"{k}: sha256 of {row['file']} differs from the row")
        if (head["ring"], head["config"], head["colourings"]) != (r, k, m):
            bad.append(f"{k}: header of {row['file']} does not match")
        if head["z0"] != int(row["z0_size"]):
            bad.append(f"{k}: z0 has {head['z0']} ids, the row says {row['z0_size']}")
        if m - len(ext) != int(row["nonextending"]):
            bad.append(f"{k}: {m - len(ext)} non-extending, the row says {row['nonextending']}")
        z = np.array(head["ids"], dtype=np.int64)
        e_mask, z_mask = mask_of(ext, m), (mask_of(z, m) if len(z) else 0)
        if z_mask & e_mask:
            bad.append(f"{k}: Z meets Ext")
        data[k] = dict(config=c, ext=ext, z=z, e=e_mask, zm=z_mask, file=row["file"],
                       n_ext=len(ext), n_z=len(z), n_non=m - len(ext))
    say(f"ring {r}: {len(data)} configurations read, {m} colourings, {len(bad)} input problems")
    return data, bad


# --------------------------------------------------------------------------
# the analysis of one ring size
# --------------------------------------------------------------------------

def _classes(keys: dict) -> dict:
    """index -> smallest index with the same key."""
    first = {}
    for k in sorted(keys):
        first.setdefault(keys[k], k)
    return {k: first[keys[k]] for k in keys}


def _rel(a: int, b: int) -> str:
    """Relation of two sets given as masks: equal, inside (a strictly inside
    b), contains (a strictly contains b) or none."""
    if a == b:
        return "equal"
    c = a & b
    if c == a:
        return "inside"
    if c == b:
        return "contains"
    return "none"


def overlap(K: int, L: int, data: dict, EI: dict, ZI: dict, names: list[str]) -> dict:
    """How far Ext and Z of K are from those of L: as stored, and under the
    map that leaves the fewest colourings in one set and not the other."""
    eK, zK = data[K]["e"], data[K]["zm"]
    de = [bin(eK ^ e).count("1") for e in EI[L]]
    dz = [bin(zK ^ z).count("1") for z in ZI[L]]
    ge, gz = de.index(min(de)), dz.index(min(dz))
    return dict(k=K, l=L, ext_k=data[K]["n_ext"], ext_l=data[L]["n_ext"], z_k=data[K]["n_z"], z_l=data[L]["n_z"],
                ext_differ_stored=de[0], z_differ_stored=dz[0],
                ext_differ_least=de[ge], ext_least_map=names[ge], z_differ_at_that_map=dz[ge],
                z_differ_least=dz[gz], z_least_map=names[gz], ext_differ_at_that_map=de[gz],
                z_common_stored=bin(zK & ZI[L][0]).count("1"), z_common_most=max(bin(zK & z).count("1") for z in ZI[L]))


def analyse_ring(r: int, configs, recompute: bool, say) -> dict:
    t0 = time.time()
    m = len(canonical_colorings(r))
    full = (1 << m) - 1
    names, maps, perms = actions(r)
    index_of_map = {g: i for i, g in enumerate(maps)}
    G = len(maps)
    data, problems = load_ring(r, configs, recompute, say)
    idx = sorted(data)
    EI = {k: [image(data[k]["ext"], p, m) for p in perms] for k in idx}
    ZI = {k: [image(data[k]["z"], p, m) for p in perms] for k in idx}
    for k in idx:
        if EI[k][0] != data[k]["e"] or ZI[k][0] != data[k]["zm"]:
            raise AssertionError("rot 0 is not the identity")

    # ---- 1. stabilisers, invariance, automorphisms
    from .certificate import symmetries
    set_rows, failures = [], list(problems)
    for k in idx:
        d, c = data[k], data[k]["config"]
        stab_e = [g for g in range(G) if EI[k][g] == d["e"]]
        stab_z = [g for g in range(G) if ZI[k][g] == d["zm"]]
        broken = [g for g in stab_e if ZI[k][g] != d["zm"]]
        for g in broken:
            failures.append(f"{k}: {names[g]} fixes Ext but moves Z "
                            f"({bin(ZI[k][g] ^ d['zm']).count('1')} colourings differ)")
        auts = automorphisms(c.n, c.adj)
        if not all(is_automorphism(c.n, c.adj, f) for f in auts):
            raise AssertionError(f"{k}: the search returned a map that is no automorphism")
        on_ring = [f for f in auts if ring_map(f, r) is not None]
        induced = [ring_map(f, r) for f in on_ring]
        not_dihedral = [g for g in induced if g not in index_of_map]
        ring_maps = sorted({index_of_map[g] for g in induced if g in index_of_map})
        aut_bad = [g for g in ring_maps if g not in stab_e]
        for g in not_dihedral:
            failures.append(f"{k}: an automorphism induces the ring map {g}, which is not dihedral")
        for g in aut_bad:
            failures.append(f"{k}: the automorphism map {names[g]} does not fix Ext")
        cert = sorted({index_of_map[ring_map(f, r)] for f in symmetries(c)})
        if cert != ring_maps:
            failures.append(f"{k}: ring maps of own automorphisms {[names[g] for g in ring_maps]} "
                            f"differ from src.certificate.symmetries {[names[g] for g in cert]}")
        set_rows.append(dict(
            index=k, ring=r, colourings=m, extending=d["n_ext"], nonextending=d["n_non"],
            z_size=d["n_z"], z_is_all_nonextending="yes" if d["n_z"] == d["n_non"] else "no",
            z_file=d["file"],
            ext_stabiliser_order=len(stab_e),
            ext_stabiliser=" | ".join(names[g] for g in stab_e),
            z_invariant_under_ext_stabiliser="yes" if not broken else "NO",
            z_stabiliser_order=len(stab_z),
            z_stabiliser_beyond_ext=" | ".join(names[g] for g in stab_z if g not in stab_e),
            automorphisms=len(auts),
            automorphisms_fixing_ring=len(on_ring),
            automorphism_ring_maps=" | ".join(names[g] for g in ring_maps),
            automorphism_maps_dihedral="yes" if not not_dihedral else "NO",
            automorphisms_fix_ext="yes" if not aut_bad and not not_dihedral else "NO",
            same_ring_maps_as_certificate_py="yes" if cert == ring_maps else "NO",
            ext_stabiliser_beyond_automorphisms=" | ".join(names[g] for g in stab_e if g not in ring_maps),
        ))

    # ---- classes
    e_st = _classes({k: data[k]["e"] for k in idx})
    z_st = _classes({k: data[k]["zm"] for k in idx})
    e_di = _classes({k: min(EI[k]) for k in idx})
    z_di = _classes({k: min(ZI[k]) for k in idx})
    ez_di = _classes({k: min(zip(EI[k], ZI[k])) for k in idx})
    for row in set_rows:
        k = row["index"]
        row.update(ext_class_stored=e_st[k], z_class_stored=z_st[k],
                   ext_class_dihedral=e_di[k], z_class_dihedral=z_di[k],
                   ext_and_z_class_dihedral=ez_di[k])

    # ---- 2. pairs
    pair_rows = []
    mono_tested = mono_failed = 0
    mono_pairs = set()
    equal_ext_pairs = equal_ext_z_differs = 0
    trivial_empty = 0
    for a_i, K in enumerate(idx):
        eK, zK = data[K]["e"], data[K]["zm"]
        for L in idx:
            # monotonicity, ordered pair (K, L), every map
            for g in range(G):
                eL = EI[L][g]
                if eL & eK == eL:                       # Ext(K) contains g.Ext(L)
                    if K == L and g == 0:
                        continue
                    mono_tested += 1
                    if K != L:
                        mono_pairs.add((K, L))
                    left = ZI[L][g] & ~eK & full
                    if left & zK != left:
                        mono_failed += 1
                        failures.append(f"monotonicity fails: Ext({K}) contains {names[g]}.Ext({L}) but "
                                        f"{bin(left & ~zK & full).count('1')} colourings of "
                                        f"{names[g]}.Z({L}) outside Ext({K}) are not in Z({K})")
        for L in idx[a_i + 1:]:
            e_rel = [_rel(eK, EI[L][g]) for g in range(G)]
            z_rel = [_rel(zK, ZI[L][g]) for g in range(G)]
            if "equal" in e_rel:
                equal_ext_pairs += 1
                if any(e_rel[g] == "equal" and z_rel[g] != "equal" for g in range(G)):
                    equal_ext_z_differs += 1
                    failures.append(f"{K} and {L}: Ext equal under a map under which Z is not")
            empty = data[K]["n_z"] == 0 or data[L]["n_z"] == 0
            interesting_z = [g for g in range(G) if z_rel[g] != "none"]
            interesting_e = [g for g in range(G) if e_rel[g] != "none"]
            if not interesting_e and (not interesting_z or empty):
                if interesting_z and empty:
                    trivial_empty += 1
                continue
            for g in sorted(set(interesting_e) | (set() if empty else set(interesting_z))):
                zl, el = ZI[L][g], EI[L][g]
                pair_rows.append(dict(
                    ring=r, k=K, l=L, map=names[g], as_stored="yes" if g == 0 else "no",
                    ext_k=data[K]["n_ext"], ext_l=data[L]["n_ext"],
                    z_k=data[K]["n_z"], z_l=data[L]["n_z"],
                    ext_k_vs_map_ext_l=e_rel[g], z_k_vs_map_z_l=z_rel[g],
                    ext_common=bin(eK & el).count("1"), z_common=bin(zK & zl).count("1"),
                    z_k_in_ext_l=bin(zK & el).count("1"), z_l_in_ext_k=bin(zl & eK).count("1"),
                    empty_z="yes" if empty else "no",
                    z_k_is_all_nonextending="yes" if data[K]["n_z"] == data[K]["n_non"] else "no",
                    z_l_is_all_nonextending="yes" if data[L]["n_z"] == data[L]["n_non"] else "no",
                ))

    # ---- pairs with equal sizes (of Z, or of Ext) and how far apart they are
    same_size = []
    for a_i, K in enumerate(idx):
        for L in idx[a_i + 1:]:
            sz = data[K]["n_z"] == data[L]["n_z"]
            se = data[K]["n_ext"] == data[L]["n_ext"]
            if sz or se:
                same_size.append(overlap(K, L, data, EI, ZI, names) | dict(same_z_size=sz, same_ext_size=se))

    # ---- 3. per ring
    union = inter = None
    union_d, inter_d = 0, full
    non_all = full
    non_any = 0
    for k in idx:
        z = data[k]["zm"]
        union = z if union is None else union | z
        inter = z if inter is None else inter & z
        for g in range(G):
            union_d |= ZI[k][g]
            inter_d &= ZI[k][g]
        non_all &= ~data[k]["e"] & full
        non_any |= ~data[k]["e"] & full
    summary = dict(
        ring=r, configurations=len(idx), colourings=m, maps=G,
        distinct_ext_stored=len(set(e_st.values())), distinct_ext_dihedral=len(set(e_di.values())),
        distinct_z_stored=len(set(z_st.values())), distinct_z_dihedral=len(set(z_di.values())),
        distinct_ext_z_dihedral=len(set(ez_di.values())),
        empty_z=sum(1 for k in idx if data[k]["n_z"] == 0),
        z_all=sum(1 for k in idx if data[k]["n_z"] == data[k]["n_non"]),
        in_no_z=ids_of(full & ~union), in_every_z=ids_of(inter),
        in_no_z_any_map=ids_of(full & ~union_d), in_every_z_every_map=ids_of(inter_d),
        nonextending_for_every=ids_of(non_all), nonextending_for_some=bin(non_any).count("1"),
        nonextending_somewhere_in_no_z=bin(non_any & ~union & full).count("1"),
        ext_stab_orders=sorted(row["ext_stabiliser_order"] for row in set_rows),
        invariance_tests=sum(row["ext_stabiliser_order"] - 1 for row in set_rows),
        invariance_failures=sum(1 for row in set_rows if row["z_invariant_under_ext_stabiliser"] != "yes"),
        mono_tested=mono_tested, mono_failed=mono_failed, mono_pairs=len(mono_pairs),
        equal_ext_pairs=equal_ext_pairs, equal_ext_z_differs=equal_ext_z_differs,
        trivial_empty_pairs=trivial_empty, seconds=round(time.time() - t0, 1),
    )
    return dict(sets=set_rows, pairs=pair_rows, summary=summary, failures=failures,
                names=names, same_size=same_size, data=data, EI=EI, ZI=ZI, classes=dict(e_st=e_st, z_st=z_st, e_di=e_di, z_di=z_di, ez_di=ez_di))


# --------------------------------------------------------------------------
# reporting
# --------------------------------------------------------------------------

def _groups(cls: dict) -> list[list[int]]:
    g = {}
    for k, v in cls.items():
        g.setdefault(v, []).append(k)
    return [sorted(v) for _, v in sorted(g.items()) if len(v) > 1]


def report(res: dict, say) -> None:
    s, cl = res["summary"], res["classes"]
    r = s["ring"]
    say(f"ring {r}: {s['configurations']} configurations, {s['colourings']} colourings, {s['maps']} maps, {s['seconds']} s")
    orders = {}
    for o in s["ext_stab_orders"]:
        orders[o] = orders.get(o, 0) + 1
    say(f"  order of Stab(Ext): " + ", ".join(f"{o}: {n}" for o, n in sorted(orders.items())))
    say(f"  invariance of Z: {s['invariance_tests']} non-identity maps tested, "
        f"{s['invariance_failures']} configurations fail")
    rows = res["sets"]
    say(f"  automorphisms: total {sum(x['automorphisms'] for x in rows)}, fixing the ring "
        f"{sum(x['automorphisms_fixing_ring'] for x in rows)}; configurations with a non-identity one "
        f"{sum(1 for x in rows if x['automorphisms_fixing_ring'] > 1)}; "
        f"not fixing Ext {sum(1 for x in rows if x['automorphisms_fix_ext'] != 'yes')}; "
        f"differing from certificate.py {sum(1 for x in rows if x['same_ring_maps_as_certificate_py'] != 'yes')}; "
        f"Stab(Ext) larger than the automorphism maps {sum(1 for x in rows if x['ext_stabiliser_beyond_automorphisms'])}; "
        f"Stab(Z) larger than Stab(Ext) {sum(1 for x in rows if x['z_stabiliser_beyond_ext'])}")
    say(f"  distinct Ext: {s['distinct_ext_stored']} stored, {s['distinct_ext_dihedral']} up to maps; "
        f"distinct Z: {s['distinct_z_stored']} stored, {s['distinct_z_dihedral']} up to maps; "
        f"distinct (Ext, Z) up to maps: {s['distinct_ext_z_dihedral']}; Z empty: {s['empty_z']}; Z all of N: {s['z_all']}")
    say(f"  classes, same Ext as stored: {_groups(cl['e_st'])}")
    say(f"  classes, same Ext up to maps: {_groups(cl['e_di'])}")
    say(f"  classes, same Z as stored: {_groups(cl['z_st'])}")
    say(f"  classes, same Z up to maps: {_groups(cl['z_di'])}")
    say(f"  pairs with Ext equal under some map: {s['equal_ext_pairs']}, of these Z not equal under it: {s['equal_ext_z_differs']}")
    say(f"  monotonicity: {s['mono_tested']} (K, L, map) with Ext(K) containing map.Ext(L) tested "
        f"({s['mono_pairs']} ordered pairs K != L), {s['mono_failed']} failed")
    strict = {}
    for p in res["pairs"]:
        if p["z_k_vs_map_z_l"] in ("inside", "contains") and p["empty_z"] == "no":
            strict.setdefault((p["k"], p["l"]), []).append(p)
    say(f"  pairs with a strict inclusion of Z (neither empty) under some map: {len(strict)}; "
        f"pairs left out because one Z is empty: {s['trivial_empty_pairs']}")
    say(f"  in no Z: {len(s['in_no_z'])}; in no Z under any map: {len(s['in_no_z_any_map'])}; "
        f"in every Z: {len(s['in_every_z'])}; in every Z under every map: {len(s['in_every_z_every_map'])}; "
        f"non-extending for every configuration: {len(s['nonextending_for_every'])}; "
        f"non-extending for some configuration: {s['nonextending_for_some']}, of these in no Z: {s['nonextending_somewhere_in_no_z']}")
    ss = res["same_size"]
    say(f"  pairs with the same size of Z: {sum(1 for p in ss if p['same_z_size'])}; with the same size of Ext: "
        f"{sum(1 for p in ss if p['same_ext_size'])}; both: {sum(1 for p in ss if p['same_z_size'] and p['same_ext_size'])}")
    for p in ss:
        if p["same_z_size"]:
            say("    same |Z| " + _pair_text(p))
    for f in res["failures"]:
        say(f"  FAILURE {f}")


def _pair_text(p: dict) -> str:
    return (f"{p['k']}/{p['l']}: |Ext| {p['ext_k']}/{p['ext_l']}, |Z| {p['z_k']}/{p['z_l']}; as stored Ext differ in "
            f"{p['ext_differ_stored']} colourings, Z in {p['z_differ_stored']} (common {p['z_common_stored']}); "
            f"closest Ext under {p['ext_least_map']}: {p['ext_differ_least']} (Z there {p['z_differ_at_that_map']}); "
            f"closest Z under {p['z_least_map']}: {p['z_differ_least']} (Ext there {p['ext_differ_at_that_map']}); "
            f"most common Z over the maps {p['z_common_most']}")


def planted(r: int, configs, say) -> dict:
    """How much the invariance test of 1 can see. For every configuration K
    of ring size r with Stab(Ext) not trivial, every single-colouring change
    of the stored Z is made in turn (one colouring of Z removed; one
    non-extending colouring outside Z added) and the changed set is tested
    for invariance under Stab(Ext) by comparing sets, as in `analyse_ring`.
    All cases, no sampling. Since the stored Z is invariant, a change at c
    is missed exactly when every map of Stab(Ext) fixes c; that is counted
    separately and compared."""
    m = len(canonical_colorings(r))
    names, maps, perms = actions(r)
    data, problems = load_ring(r, configs, False, lambda t: None)
    out = dict(ring=r, configurations=0, removed=0, removed_seen=0, added=0, added_seen=0, disagree=0)
    for k in sorted(data):
        d = data[k]
        stab = [g for g in range(len(maps)) if image(d["ext"], perms[g], m) == d["e"]]
        if len(stab) < 2:
            continue
        zi = {g: image(d["z"], perms[g], m) for g in stab}
        if any(zi[g] != d["zm"] for g in stab):
            raise AssertionError(f"{k}: the stored Z is not invariant; run the full analysis first")
        out["configurations"] += 1
        in_z = set(d["z"].tolist())
        in_e = set(d["ext"].tolist())
        for c in range(m):
            if c in in_e:
                continue
            changed = d["zm"] ^ (1 << c)
            # the image of the changed set under g: the image of Z with the image of c flipped
            seen = any(zi[g] ^ (1 << int(perms[g][c])) != changed for g in stab)
            fixed = all(int(perms[g][c]) == c for g in stab)
            out["disagree"] += seen == fixed
            key = "removed" if c in in_z else "added"
            out[key] += 1
            out[key + "_seen"] += seen
    say(f"ring {r}: {out['configurations']} configurations with Stab(Ext) not trivial; "
        f"one colouring removed from Z: seen {out['removed_seen']} of {out['removed']}; "
        f"one non-extending colouring added to Z: seen {out['added_seen']} of {out['added']}; "
        f"cases where 'missed' and 'fixed by every map of Stab(Ext)' disagree: {out['disagree']}; "
        f"input problems {len(problems)}")
    out["problems"] = len(problems)
    return out


def write_csv(path: Path, rows: list[dict]) -> None:
    with open(path, "w", newline="", encoding="ascii") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def selftest(say) -> int:
    """The tables of this module against definitions written out again."""
    bad = 0
    for r in (4, 5, 6, 7, 8):
        cols = canonical_colorings(r)
        where = {c: i for i, c in enumerate(cols)}
        names, maps, perms = actions(r)
        for g, p in zip(maps, perms):
            for k, col in enumerate(cols):
                new = [0] * r
                for i in range(r):
                    new[g[i]] = col[i]
                seen = {}
                key = tuple(seen.setdefault(v, len(seen)) for v in new)
                bad += where[key] != p[k]
        # group law: moving by h and then by g is moving by g o h
        ix = {g: i for i, g in enumerate(maps)}
        for a, g in enumerate(maps):
            for b, h in enumerate(maps):
                gh = tuple(g[h[i]] for i in range(r))
                bad += not np.array_equal(perms[ix[gh]], perms[a][perms[b]])
        m = len(cols)
        s = list(range(0, m, 3))
        bad += ids_of(mask_of(s, m)) != s
    # automorphisms of a 5-cycle (10) and of a path (2)
    cyc = [[]] + [[(i - 1) % 5 + 1, (i + 1) % 5 + 1] for i in range(5)]
    bad += len(automorphisms(5, cyc)) != 10
    bad += len(automorphisms(3, [[], [2], [1, 3], [2]])) != 2
    # the wheel with 5 spokes: 10
    wheel = [[]] + [[(i - 1) % 5 + 1, (i + 1) % 5 + 1, 6] for i in range(5)] + [[1, 2, 3, 4, 5]]
    bad += len(automorphisms(6, wheel)) != 10
    try:
        automorphisms(6, wheel, limit=9)
        bad += 1
    except OverflowError:
        pass
    say("selftest: " + ("ok" if not bad else f"{bad} FAILURES"))
    return 1 if bad else 0


def main(argv: list[str]) -> int:
    def say(text: str) -> None:
        print(text, flush=True)

    args = [a for a in argv if a != "recompute"]
    recompute = "recompute" in argv
    if args and args[0] == "selftest":
        return selftest(say)
    configs = parse()
    def fails(res: dict) -> int:
        for f in res["failures"]:
            say(f"FAILURE {f}")
        return 1 if res["failures"] else 0

    if args and args[0] == "ids":
        r = int(args[1])
        res = analyse_ring(r, configs, recompute, lambda t: None)
        s = res["summary"]
        for key in ("in_no_z", "in_no_z_any_map", "in_every_z", "in_every_z_every_map", "nonextending_for_every"):
            say(f"{key} ({len(s[key])}): {' '.join(map(str, s[key]))}")
        return fails(res)
    if args and args[0] == "pair":
        r, K, L = int(args[1]), int(args[2]), int(args[3])
        res = analyse_ring(r, configs, recompute, lambda t: None)
        say(_pair_text(overlap(K, L, res["data"], res["EI"], res["ZI"], res["names"])))
        return fails(res)
    if args and args[0] == "planted":
        bad = 0
        for r in tuple(int(a) for a in args[1:]) or RINGS:
            o = planted(r, configs, say)
            bad += o["disagree"] + o["problems"]
        return 1 if bad else 0
    rings = tuple(int(a) for a in args) or RINGS
    sets, pairs, failures = [], [], []
    for r in rings:
        res = analyse_ring(r, configs, recompute, say)
        report(res, say)
        sets += res["sets"]
        pairs += res["pairs"]
        failures += [f"ring {r}: {f}" for f in res["failures"]]
    if rings == RINGS:
        write_csv(RES / OUT_SETS, sets)
        write_csv(RES / OUT_PAIRS, pairs)
        say(f"written: results/{OUT_SETS} ({len(sets)} rows), results/{OUT_PAIRS} ({len(pairs)} rows)")
    say(f"total: {len(sets)} configurations, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
