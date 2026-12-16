"""Stage 3: which configurations of a given ring size have an identity certificate
once ring vertices may be merged?

Usage:  python -m src.stage3_merge_survey survey RING [full|maximal]
        python -m src.stage3_merge_survey zero RING [sizes] [workers] [configurations ...] [limit=SECONDS] [attempts=N]
        python -m src.stage3_merge_survey other RING [workers] [configurations ...] [limit=SECONDS] [attempts=N]
        python -m src.stage3_merge_survey search RING [seconds] [top] [full|maximal|zero] [workers] [configurations ...] [bound=N]
        python -m src.stage3_merge_survey vertex RING [seconds] [top] [full|maximal|zero] [workers] [configurations ...] [bound=N]

Setting: lemmas/L004-counting-relations.md, Theorem B(c). A *merge* is a
partition tau in NCP(r) that passes `partition_is_safe` (Lemma C). It admits a
certificate if some y has B^T y = 0, y >= 0 on colourings that do not extend
into K, and y >= 1 on the non-extending colourings that are constant on the
blocks of tau.

survey  For every configuration of the ring size, decide for every safe merge
        whether a *real* certificate exists (a linear programme; a
        floating-point verdict by the solver, in both directions) and record
        the smallest sum of |y|.

        Pruning. If tau' refines tau, every colouring constant on tau is
        constant on tau', so the conditions for tau' include those for tau.
        Hence: tau has no certificate  =>  tau' has none. Merges are tested
        coarsest first and a merge is not tested if a coarser one has failed.
        With `full` no pruning is done (used to test the pruning rule).

        With `maximal` only the maximal safe merges are tested: those that do
        not refine another safe merge. By the same remark a configuration has
        a merge with a certificate exactly if a maximal safe merge has one,
        and the smallest certificate (by sum of |y|, or by number of non-zero
        entries) is found at a maximal one. The column `with_certificate`
        then counts maximal merges only.

        Writes results/stage3_merge_survey_r{RING}.csv (one row per
        configuration) and .json (the merges with a certificate, best first).

zero    The same question answered with one linear programme per configuration.
        Let Z be the set of non-extending ring colourings kappa for which some
        y has B^T y = 0, y >= 0 off Ext, y(kappa) >= 1 ("the count of kappa is
        forced to be zero", L004 Theorem B with target {kappa}). Such vectors
        can be added, so a target set admits a certificate exactly if it lies
        inside Z. One programme (maximise the sum of t over 0 <= t <= 1,
        t <= y on the non-extending colourings) finds Z; after that a merge is
        decided by a set comparison. For up to `sizes` (default 24) maximal
        safe merges with a certificate, those with the fewest colourings to
        cover, the smallest sum of |y| is computed as in `survey` (slow at
        ring size 11: `sizes` = 0 skips it; never done from ring size 12 on).

        Writes results/stage3_merge_survey_r{RING}_zero.csv / .json and
        .cache/forced_zero_r{RING}.npz (the sets Z). Finished programmes are
        kept per configuration in .cache/forced_zero_r{RING}/, so a run can be
        stopped and repeated. `workers` (default: all cores) and a list of
        configurations restrict the run; the rows of the configurations not
        asked for then stay in the files as they were. From ring size 12 on
        the programme is handed to the solver as a sparse matrix
        (`SPARSE_FROM`). If the solver gives no answer for a configuration
        (each attempt stops after 1800 seconds) the row says "no answer: ..."
        in the column `solver_slack` and has the result columns empty; that
        is not a verdict.
        The failure is kept in .cache/forced_zero_r{RING}/N.failed.json and
        not tried again until that file is deleted. At every ring size an
        answer is accepted only if every 0/1 variable is within 1e-6 of 0 or
        1 (`MAX_SLACK`); otherwise the next solver attempt is tried.
        `solver_slack` is the largest distance from 0/1.

other   A second opinion on `zero`. A different linear programme (see
        `outside_zero`) finds the non-extending colourings that are provably
        outside Z; the two answers must split the non-extending colourings
        exactly. Writes results/stage3_merge_survey_r{RING}_other.csv (with a
        list of configurations, the rows of the others stay). Both answers
        are still floating-point solver verdicts, and a configuration without
        a row with `agree` = yes has had no second opinion. The column
        `attempt` says which solver attempt answered and `z_mark` identifies
        the Z the row was compared with (both empty in rows from before these
        columns existed). The same 1e-6 rule applies. `agree` is yes, NO (a
        colouring in both sets or in neither), "incomplete (box)" (the answer
        came from an attempt with bounded x and misses colourings, none in
        both sets: neither a disagreement nor a second opinion), or "solver
        failed: ..." (not kept: tried again on every run, up to 11 attempts
        of 900 s each, 1800 s from ring size 12 on). A listed configuration
        without a stored Z is skipped and loses its row.

        In both modes a configuration number of this ring size where `sizes`
        or `workers` belongs (alone after RING for `zero`, or larger than the
        number of cores) stops the run with a message.

search  For the `top` most promising merges of every configuration that has
        one, look for an integer certificate with few non-zero entries
        (`fewest_nonzero`, time limit `seconds` each), and add the best to
        results/stage3_small_identities.csv / .json, where
        `python -m src.check_small_identities` re-checks it from scratch.
        `bound=N` (anywhere after RING) sets the bound on the absolute value
        of the entries for this run; the default is MAX_ENTRY. Every finished
        search is kept in .cache/small_search_r{RING}/, so an interrupted run
        can be repeated without losing the searches that finished (a search
        is kept under configuration, merge, time limit and bound; one that was
        cut off by its time limit is not repeated with the same four, so give
        a different limit to try again); searches are started in the order
        the configurations are given. The csv column `max_entry` is the bound
        of the search behind a row; `optimal` and `lower_bound` are relative
        to it, and `seconds` is that search's time limit (in rows written by
        stage3_small_identities it is the time taken). A row without a
        certificate lists every attempt in `note` instead. The results files
        are read after the searches and rewritten whole: do not let two runs
        finish at the same moment.

vertex  A cheaper route to an integer certificate, same arguments as `search`.
        For each merge: (1) `find_certificate` solves the linear programme at
        a vertex and recovers that vertex exactly over the rationals; cleared
        of denominators it is an integer certificate, checked in integer
        arithmetic (that it is an integer certificate is what is checked;
        that it is a vertex is the solver's word). Its entries can have
        dozens of digits, so it is reported
        (number of non-zero entries, digits of the largest) but not stored.
        (2) `fewest_nonzero` is then run on the colourings where that vertex
        is non-zero only (all other entries fixed at 0), entries up to the
        bound. That problem is far smaller than the one `search` solves. A
        certificate found this way is exact and is stored like one from
        `search`; "optimal" would only mean fewest non-zero entries *within
        that support*, so the csv says optimal False and gives no lower
        bound. Finding nothing says nothing about other supports.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import sys
import time
from contextlib import contextmanager
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

import numpy as np

try:
    import fcntl                       # Unix only
except ImportError:                    # Windows: no lock; run one job at a time there
    fcntl = None

from .counting import check_certificate, find_certificate, proper_noncrossing, relation_matrix
from .reducibility import CACHE
from .rsst_format import parse
from .stage3_small_identities import (MAX_ENTRY, _deep_job, fewest_nonzero, lp_size, measure,
                                      merge_is_safe, partition_is_safe, surely_distinct)

RES = Path(__file__).resolve().parent.parent / "results"
# From this many ring colourings on, `forced_zero` builds its constraint matrix sparse:
# dense, the ring-12 matrix alone (4,213 x 44,288 numbers) is 1.5 GB before the solver copies it.
SPARSE_FROM = 10000
# From the same size on, both programmes are first tried with the interior-point method alone.
# Measured at ring size 12 (configuration 392): the step that turns the interior-point answer
# into a vertex ("crossover") took as long again as the solve, ended "imprecise" and was
# followed by a simplex clean-up. It is not needed here: in both programmes the optimal values
# of the 0/1 variables are unique (a colouring is in Z or it is not), so the interior-point
# answer converges to them, and its distance from 0/1 is returned and recorded.
NO_CROSSOVER = dict(run_crossover="off")


def _linprog(*args, **kwargs):
    """`scipy.optimize.linprog`; scipy warns about options it does not know itself
    (`run_crossover`) but hands them to the solver."""
    import warnings
    from scipy.optimize import OptimizeWarning, linprog
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", OptimizeWarning)
        return linprog(*args, **kwargs)


# An answer of either programme is accepted only if every 0/1 variable is this close to 0 or 1.
MAX_SLACK = 1e-6


@contextmanager
def _locked(ring):
    """One run at a time may rewrite the result files of a ring size."""
    CACHE.mkdir(exist_ok=True)
    with (CACHE / f".merge_survey_r{ring}.lock").open("w") as f:
        if fcntl is not None:
            fcntl.flock(f, fcntl.LOCK_EX)
        yield


def _replace(path: Path, write) -> None:
    """Write a file under another name and move it into place, so that a run that
    is stopped half-way leaves the old file or the new one, never a piece."""
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    write(tmp)
    os.replace(tmp, path)


def _write_rows(path: Path, rows, keep_others: bool, drop=()) -> None:
    """Write `rows` (one per configuration) as csv. With `keep_others` the rows
    of other configurations already in the file stay, except those in `drop`."""
    rows = [dict(d) for d in rows]
    names = []
    if keep_others and path.exists():
        with path.open(newline="") as f:
            reader = csv.DictReader(f)
            old, names = list(reader), list(reader.fieldnames or [])
        mine = {int(d["index"]) for d in rows} | set(drop)
        rows += [d for d in old if int(d["index"]) not in mine]
    names = list(rows[0]) if rows else names
    names += [k for d in rows for k in d if k not in names]
    rows.sort(key=lambda d: int(d["index"]))

    def write(tmp):
        with tmp.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=names, restval="", lineterminator="\n")  # as the files in results/
            w.writeheader()
            w.writerows(rows)
    _replace(path, write)


def _chosen(ring: int, only) -> list:
    """The configurations of the ring size, or the chosen few in the order given."""
    indices = [c.index for c in parse() if c.r == ring]
    if not only:
        return indices
    only = list(dict.fromkeys(only))
    missing = [i for i in only if i not in indices]
    if missing:
        raise SystemExit(f"not configurations of ring size {ring}: {missing}")
    return only


def describe(tau) -> str:
    return " ".join("~".join(str(v + 1) for v in b) for b in tau if len(b) > 1)


def safe_partitions(c):
    """Indices into NCP(r) of the partitions passing `partition_is_safe`, computed
    from tables of pairs (same rule, each pair examined once)."""
    r = c.r
    pairs = list(combinations(range(1, r + 1), 2))
    safe = {p: merge_is_safe(c, *p) for p in pairs}
    dist = {p: surely_distinct(c, *p) for p in pairs}
    out = []
    for j, tau in enumerate(proper_noncrossing(r)):
        big = [[v + 1 for v in b] for b in tau if len(b) > 1]
        if not big:
            continue
        if all(safe[p] for b in big for p in combinations(b, 2)) and \
           all(dist[tuple(sorted((u, w)))] for b1, b2 in combinations(big, 2) for u in b1 for w in b2):
            out.append(j)
    return out


def _labels(tau, r):
    lab = [0] * r
    for i, b in enumerate(tau):
        for v in b:
            lab[v] = i
    return lab


def _survey_one(job):
    index, mode = job
    full = mode == "full"
    t0 = time.time()
    c = parse()[index - 1]
    r = c.r
    B = relation_matrix(r)
    taus = proper_noncrossing(r)
    ext = np.load(CACHE / f"rounds_r{r}.npz")[str(index)] == 0
    safe = safe_partitions(c)
    for j in safe[:: max(1, len(safe) // 5)]:                 # spot check against the reference rule
        assert partition_is_safe(c, taus[j])
    alone = lp_size(B, ext, ~ext)
    order = sorted(safe, key=lambda j: (len(taus[j]), j))     # coarsest first
    if mode == "maximal":
        labs = {j: _labels(taus[j], r) for j in safe}
        order = [j for j in order
                 if not any(k != j and all(len({labs[k][v] for v in b}) == 1 for b in taus[j]) for k in safe)]
    failed = []                                               # label vectors of merges without certificate
    feasible, outright, lps, pruned = [], [], 0, 0
    for j in order:
        tau = taus[j]
        target = B[:, j].astype(bool) & ~ext
        if not target.any():
            outright.append(describe(tau))
            continue
        if not full and any(all(len({lab[v] for v in b}) == 1 for b in tau) for lab in failed):
            pruned += 1
            continue
        lps += 1
        size = lp_size(B, ext, target)
        if size is None:
            failed.append(_labels(tau, r))
        else:
            feasible.append((round(float(size), 6), describe(tau)))
    feasible.sort()
    row = dict(index=index, ring=r, alone="yes" if alone is not None else "no",
               safe_merges=len(safe), considered=len(order), outright=len(outright), tested=lps, pruned=pruned,
               with_certificate=len(feasible),
               best_real_size=feasible[0][0] if feasible else "",
               best_merge=feasible[0][1] if feasible else (outright[0] if outright else ""),
               seconds=round(time.time() - t0))
    return row, dict(feasible=feasible, outright=outright)


def forced_zero(B, ext, sparse=None):
    """See `forced_zero_detail`; this returns its first two values."""
    return forced_zero_detail(B, ext, sparse)[:2]


def forced_zero_detail(B, ext, sparse=None, limit=None, attempts=None):
    """Z as a boolean vector over ring colourings, how far the solver's answer
    was from being 0/1 (it should be 0 up to rounding; an answer further than
    `MAX_SLACK` away is not accepted), and what the accepted vector y looks
    like: a dict with

    attempt          which solver attempt answered
    eq_residual      the largest |(B^T y)_j|; it would be 0 for an exact y
    largest_y        the largest |y|
    most_negative_y  the most negative y on a non-extending colouring (0 if none)
    y                the vector itself, indexed by ring colouring

    If no attempt gave an answer: (None, what the solver said at each attempt,
    {}). An attempt stops after `limit` seconds (default 1800) and only the
    first `attempts` attempts are made (default: all), so "no answer" says
    nothing about Z."""
    non, fr = np.flatnonzero(~ext), np.flatnonzero(ext)
    # y = t + s on the non-extending colourings (0 <= t <= 1, s >= 0), y = p - q on the others
    if sparse is None:
        sparse = len(ext) >= SPARSE_FROM
    if sparse:                                                # the same matrix, stored sparse
        from scipy import sparse as sp
        Bn, Bf = sp.csc_matrix(B[non].T).astype(float), sp.csc_matrix(B[fr].T).astype(float)
        A = sp.hstack([Bn, Bn, Bf, -Bf], format="csc")
    else:
        Bn, Bf = B[non].T.astype(float), B[fr].T.astype(float)
        A = np.hstack([Bn, Bn, Bf, -Bf])
    cost = np.concatenate([-np.ones(len(non)), np.zeros(len(non) + 2 * len(fr))])
    bounds = [(0, 1)] * len(non) + [(0, None)] * (len(non) + 2 * len(fr))
    # The default (simplex) choice sometimes reports a solve error, and at ring size 11 it
    # stalled for hours on 13 programmes that the interior-point method solves in a minute.
    methods = ("highs", "highs-ipm", "highs-ds") if len(ext) < 5000 else ("highs-ipm", "highs", "highs-ds")
    said = []
    todo = [(method, {}) for method in methods]
    if sparse:
        todo.insert(0, ("highs-ipm", NO_CROSSOVER))
    for method, extra in todo[:attempts]:
        res = _linprog(cost, A_eq=A, b_eq=np.zeros(B.shape[1]), bounds=bounds, method=method,
                       options=dict(time_limit=limit or 1800, **extra))
        name = method + (" without crossover" if extra else "")
        if res.status != 0:
            said.append(f"{name}: {' '.join(str(res.message).split())}")
            continue
        t = res.x[:len(non)]
        slack = float(np.minimum(np.abs(t), np.abs(1 - t)).max()) if len(t) else 0.0
        if slack > MAX_SLACK:                                 # not a 0/1 answer: not accepted
            said.append(f"{name}: answer {slack:.1e} away from 0/1")
            continue
        Z = np.zeros(len(ext), dtype=bool)
        Z[non[t > 0.5]] = True
        k, f = len(non), len(fr)
        y = np.zeros(len(ext))
        y[non] = t + res.x[k:2 * k]
        y[fr] = res.x[2 * k:2 * k + f] - res.x[2 * k + f:]
        left = np.asarray(Bn @ y[non] + Bf @ y[fr]).ravel()   # B^T y, one number per partition
        return Z, slack, dict(attempt=name, eq_residual=float(np.abs(left).max()) if len(left) else 0.0,
                              largest_y=float(np.abs(y).max()) if len(y) else 0.0,
                              most_negative_y=float(min(0.0, y[non].min())) if k else 0.0, y=y)
    return None, "; ".join(said), {}


def outside_zero(B, ext):
    """See `outside_zero_attempt`; this returns its first two values."""
    return outside_zero_attempt(B, ext)[:2]


def outside_zero_attempt(B, ext, limit=None, attempts=None, only=None, box=None):
    """The non-extending colourings that are NOT in Z, found from the other side.

    If x (one number per partition in NCP(r)) has (Bx) = 0 on Ext and (Bx) >= 0
    on the other colourings, then for every y with B^T y = 0 and y >= 0 off Ext
    we get 0 = x . B^T y = sum over non-extending kappa of (Bx)(kappa) y(kappa),
    a sum of non-negative terms; so y(kappa) = 0 wherever (Bx)(kappa) > 0, that
    is, kappa is not in Z. Conversely (Farkas' lemma) every non-extending kappa
    outside Z has such an x with (Bx)(kappa) > 0, and such vectors can be added.
    So the programme "maximise the sum of u, u <= Bx off Ext, 0 <= u <= 1,
    Bx = 0 on Ext" has u = 1 exactly on the non-extending colourings outside Z.

    Returns that set as a boolean vector, the solver's distance from 0/1,
    which attempt gave the answer (method; "box N" if x had to be bounded by N,
    and then the set may be incomplete), and what the accepted vector x looks
    like: a dict with

    eq_residual       the largest |(Bx)| on Ext; it would be 0 for an exact x
    most_negative_bx  the most negative (Bx) off Ext (0 if none)
    largest_x         the largest |x|
    x                 the vector itself, indexed by partition

    or (None, the solver's messages, "", {}) if every attempt failed. An
    attempt stops after `limit` seconds (default 900, 1800 from ring size 12
    on) and only the first `attempts` attempts are made (default: all), so a
    failure says nothing about the set.

    With `only` (a boolean vector over ring colourings) u exists only for
    those non-extending colourings: the constraints on x are the same, and the
    programme asks only whether these colourings are outside Z. The set
    returned is then the part of `only` found outside Z.

    With `box` (a number) x is bounded by it from the start and the attempts
    without a bound are not made. Every colouring returned is still outside Z
    (the x found is a witness), but colourings may be missing."""
    from scipy import sparse
    non, fr = np.flatnonzero(~ext), np.flatnonzero(ext)
    m = B.shape[1]
    # converted to sparse before to float: the dense float copy is 0.7 GB at ring size 12
    Bn, Bf = sparse.csr_matrix(B[non]).astype(float), sparse.csr_matrix(B[fr]).astype(float)
    # u for every non-extending colouring, or for the chosen ones; Bx >= 0 for all of them either way
    asked = np.arange(len(non)) if only is None else np.flatnonzero(np.asarray(only, dtype=bool)[non])
    k = len(asked)
    pick = sparse.csr_matrix((np.ones(k), (asked, np.arange(k))), shape=(len(non), k))
    A_eq = sparse.hstack([Bf, sparse.csr_matrix((len(fr), k))], format="csr")
    A_ub = sparse.hstack([-Bn, pick], format="csr")
    cost = np.concatenate([np.zeros(m), -np.ones(k)])
    # x is free, and the solver has wrongly called the programme unbounded (u <= 1 bounds it).
    # A box on x can only shrink the answer, and every u = 1 found is still a valid witness,
    # so the box is tried as a fallback; `other` then calls a shortfall "incomplete (box)".
    said = []
    # Configuration 350 gave "solve error" with every method until the solver's presolve
    # step was switched off; that is tried second.
    big = len(ext) >= SPARSE_FROM
    todo = []
    for box, presolve in ((None, True), (None, False), (1e6, True), (1e4, True)) if box is None else ((box, True),):
        some = [(method, {}) for method in (("highs-ipm", "highs", "highs-ds") if presolve else ("highs-ipm",))]
        if big and presolve and (box is None or len(todo) == 0):
            some.insert(0, ("highs-ipm", NO_CROSSOVER))
        todo += [(box, presolve, method, extra) for method, extra in some]
    for box, presolve, method, extra in todo[:attempts]:
        bounds = [(None, None) if box is None else (-box, box)] * m + [(0, 1)] * k
        res = _linprog(cost, A_eq=A_eq, b_eq=np.zeros(len(fr)), A_ub=A_ub, b_ub=np.zeros(len(non)),
                       bounds=bounds, method=method,
                       options=dict(time_limit=limit or (1800 if big else 900), presolve=presolve, **extra))
        name = (method + (" without crossover" if extra else "") + ("" if presolve else " without presolve")
                + ("" if box is None else f" box {box:g}"))
        if res.status != 0:
            said.append(f"{name}: {' '.join(str(res.message).split())}")
            continue
        x, u = res.x[:m], res.x[m:]
        slack = float(np.minimum(np.abs(u), np.abs(1 - u)).max()) if len(u) else 0.0
        if slack > MAX_SLACK:                                 # not a 0/1 answer: not accepted
            said.append(f"{name}: answer {slack:.1e} away from 0/1")
            continue
        out = np.zeros(len(ext), dtype=bool)
        out[non[asked[u > 0.5]]] = True
        on, off = np.asarray(Bf @ x).ravel(), np.asarray(Bn @ x).ravel()
        return out, slack, name, dict(eq_residual=float(np.abs(on).max()) if len(on) else 0.0,
                                      most_negative_bx=float(min(0.0, off.min())) if len(off) else 0.0,
                                      largest_x=float(np.abs(x).max()) if m else 0.0, x=x)
    return None, "; ".join(said), "", {}


def _stored_z(ring: int, index: int):
    """The set Z that `zero` stored for a configuration, or None."""
    one = CACHE / f"forced_zero_r{ring}" / f"{index}.npz"    # written by `zero` per configuration
    try:
        if one.exists():
            return np.load(one)["Z"]
        return np.load(CACHE / f"forced_zero_r{ring}.npz")[str(index)]
    except Exception:                                         # no file, a broken file, or not in it
        return None


def _limits_text(limit, attempts) -> str:
    return (f"limit {limit} s per attempt" if limit else "") + (", " if limit and attempts else "") + (
        f"first {attempts} attempt(s) only" if attempts else "")


def _other_one(job):
    index, limit, attempts = job if isinstance(job, tuple) else (job, None, None)
    t0 = time.time()
    c = parse()[index - 1]
    B = relation_matrix(c.r)
    ext = np.load(CACHE / f"rounds_r{c.r}.npz")[str(index)] == 0
    Z = _stored_z(c.r, index)
    mark = hashlib.sha1(np.packbits(Z).tobytes()).hexdigest()[:16]
    keep = CACHE / f"outside_zero_r{c.r}" / f"{index}.json"   # finished programmes survive a failed run
    gave_up = keep.with_name(f"{index}.failed.json")         # so do failures: delete the file to try again
    if keep.exists():
        # A stored answer is used only if it was compared with the same Z and has the residuals
        # of its vector x (answers stored before those were recorded are solved again).
        try:
            row = json.loads(keep.read_text())
        except ValueError:
            row = {}
        if (row.get("agree") in ("yes", "NO", "incomplete (box)") and row.get("forced_zero") == int(Z.sum())
                and row.get("z_mark") == mark and "eq_residual" in row
                and float(row.get("solver_slack") or 0) <= MAX_SLACK):
            return row
    row = dict(index=index, ring=c.r, nonextending=int((~ext).sum()), forced_zero=int(Z.sum()))
    blank = dict(outside="", in_both="", in_neither="", solver_slack="")
    if gave_up.exists():
        try:
            said = json.loads(gave_up.read_text())
        except ValueError:
            said = {}
        if said.get("z_mark") == mark:                        # a failure on record, for this Z
            row.update(blank, agree="no answer: " + said["message"], seconds=said["seconds"], attempt="",
                       z_mark=mark, eq_residual="", most_negative_bx="", largest_x="", check="all")
            return row
    out, slack, attempt, info = outside_zero_attempt(B, ext, limit, attempts)
    if out is None:
        said = (f"({_limits_text(limit, attempts)}) " if limit or attempts else "") + str(slack)
        row.update(blank, agree="no answer: " + said)
    else:
        both, neither = int((Z & out).sum()), int((~ext & ~Z & ~out).sum())
        # with a box the second programme may miss colourings; only a colouring in both sets is a contradiction
        agree = "yes" if not both and not neither else "incomplete (box)" if "box" in attempt and not both else "NO"
        row.update(outside=int(out.sum()), in_both=both, in_neither=neither, agree=agree,
                   solver_slack=f"{slack:.1e}")
    row.update(seconds=round(time.time() - t0), attempt=attempt, z_mark=mark,
               eq_residual=f"{info['eq_residual']:.1e}" if info else "",
               most_negative_bx=f"{info['most_negative_bx']:.1e}" if info else "",
               largest_x=f"{info['largest_x']:.3g}" if info else "", check="all")
    keep.parent.mkdir(exist_ok=True)
    if out is None:
        _replace(gave_up, lambda tmp: tmp.write_text(json.dumps(dict(message=said, seconds=row["seconds"],
                                                                     z_mark=mark))))
    else:
        def write(tmp):
            with tmp.open("wb") as f:
                np.savez_compressed(f, x=info["x"], outside=out)
        _replace(keep.with_name(f"{index}.x.npz"), write)    # the vector, for whoever wants to check it
        _replace(keep, lambda tmp: tmp.write_text(json.dumps(row)))
        gave_up.unlink(missing_ok=True)
    return row


def _merges_one(job):
    """The weaker second opinion for a "no merge has a certificate" verdict: a
    few non-extending colourings are chosen that together meet the target set of
    every maximal safe merge, and the second programme is asked about those
    only, with x bounded. If it finds all of them outside Z, every safe merge
    has a target colouring outside Z (a merge that is not maximal has all the
    targets of a maximal one), so none has a certificate. The x found is the
    witness; Z is used only to choose the colourings."""
    index, limit, attempts, box = job
    t0 = time.time()
    c = parse()[index - 1]
    r = c.r
    B = relation_matrix(r)
    taus = proper_noncrossing(r)
    ext = np.load(CACHE / f"rounds_r{r}.npz")[str(index)] == 0
    Z = _stored_z(r, index)
    row = dict(index=index, ring=r, nonextending=int((~ext).sum()), forced_zero=int(Z.sum()))
    blank = dict(outside="", in_both="", in_neither="", solver_slack="", attempt="", eq_residual="",
                 most_negative_bx="", largest_x="")
    mark = hashlib.sha1(np.packbits(Z).tobytes()).hexdigest()[:16]
    keep = CACHE / f"outside_zero_r{r}" / f"{index}.merges.json"
    gave_up = keep.with_name(f"{index}.merges.failed.json")  # delete the file to try again
    for path in (keep, gave_up):
        if path.exists():
            try:
                return json.loads(path.read_text())
            except ValueError:
                pass
    safe = safe_partitions(c)
    labs = {j: _labels(taus[j], r) for j in safe}
    maximal = [j for j in safe
               if not any(k != j and all(len({labs[k][v] for v in b}) == 1 for b in taus[j]) for k in safe)]
    hits = np.array([B[:, j].astype(bool) & ~ext & ~Z for j in maximal])   # targets outside Z, per maximal merge
    if not len(maximal) or not hits.any(axis=1).all():
        row.update(blank, agree="not applicable: a safe merge has no target outside Z", seconds=0,
                   z_mark=mark, check="merges", asked="")
        return row
    left, chosen = np.ones(len(maximal), dtype=bool), []
    while left.any():                                         # greedy: the colouring that meets most merges not yet met
        k = int(hits[left].sum(axis=0).argmax())
        chosen.append(k)
        left &= ~hits[:, k]
    only = np.zeros(len(ext), dtype=bool)
    only[chosen] = True
    out, slack, attempt, info = outside_zero_attempt(B, ext, limit, attempts, only, box)
    row.update(z_mark=mark, check="merges", asked=len(chosen))
    if out is None:
        said = (f"({_limits_text(limit, attempts)}) " if limit or attempts else "") + str(slack)
        row.update(blank, agree="no answer: " + said, seconds=round(time.time() - t0))
    else:
        every = bool(hits[:, out].any(axis=1).all())          # each maximal safe merge has a target found outside Z
        row.update(outside=int(out.sum()), in_both=int((Z & out).sum()), in_neither="",
                   agree="yes" if every and not (Z & out).any() else "NO" if (Z & out).any() else "incomplete (box)",
                   solver_slack=f"{slack:.1e}", attempt=attempt, eq_residual=f"{info['eq_residual']:.1e}",
                   most_negative_bx=f"{info['most_negative_bx']:.1e}", largest_x=f"{info['largest_x']:.3g}",
                   seconds=round(time.time() - t0))
    keep.parent.mkdir(exist_ok=True)
    if out is None:
        _replace(gave_up, lambda tmp: tmp.write_text(json.dumps(row)))
    else:
        def write(tmp):
            with tmp.open("wb") as f:
                np.savez_compressed(f, x=info["x"], outside=out, asked=only)
        _replace(keep.with_name(f"{index}.merges.x.npz"), write)
        _replace(keep, lambda tmp: tmp.write_text(json.dumps(row)))
    return row


def other(ring: int, workers: int = 10, only=(), limit=None, attempts=None, check="all", box=1e4) -> None:
    """Second opinion on the sets Z stored by `zero`: solve the opposite programme
    and require that the two answers split the non-extending colourings exactly.
    Configurations without a stored Z are skipped and listed. With a list of
    configurations the rows of the others stay in the file.

    With `check` = "merges" the weaker second opinion of `_merges_one` instead:
    it confirms a verdict "no safe merge has a certificate", not the set Z."""
    t0 = time.time()
    indices = _chosen(ring, only)
    skipped = [i for i in indices if _stored_z(ring, i) is None]
    indices = [i for i in indices if i not in skipped]
    if skipped:
        print(f"no stored Z (run `zero` first), skipped: {skipped}", flush=True)
    path = RES / f"stage3_merge_survey_r{ring}_other.csv"
    if not indices:
        if only and path.exists():                            # their old rows were about a Z that is gone
            with _locked(ring):
                _write_rows(path, [], keep_others=True, drop=skipped)
        raise SystemExit("nothing to do")
    rows = []
    kind = "" if check == "all" else ".merges"
    todo = sum(1 for i in indices if not (CACHE / f"outside_zero_r{ring}" / f"{i}{kind}.json").exists())
    with Pool(max(1, min(workers, todo))) as pool:           # each worker holds about 1 GB at ring size 11
        jobs = ([(i, limit, attempts) for i in indices] if check == "all"
                else [(i, limit, attempts, box) for i in indices])
        for row in pool.imap_unordered(_other_one if check == "all" else _merges_one, jobs, chunksize=1):
            rows.append(row)
            print(f"configuration {row['index']:>3}: Z has {row['forced_zero']:>5}, outside {str(row['outside']):>5}, "
                  f"of {row.get('asked') or row['nonextending']:>5}; agree: {row['agree']}, slack {row['solver_slack']}, "
                  f"{row['seconds']}s", flush=True)
    order = ["index", "ring", "nonextending", "forced_zero", "outside", "in_both", "in_neither", "agree",
             "solver_slack", "seconds", "attempt", "z_mark", "eq_residual", "most_negative_bx", "largest_x",
             "check", "asked"]
    rows = [{k: d.get(k, "") for k in order} for d in rows]
    with _locked(ring):                                       # the weaker check never removes rows of other configurations
        _write_rows(path, rows, keep_others=bool(only) or check != "all", drop=skipped)
    bad = [d["index"] for d in rows if d["agree"] == "NO"]
    failed = [d["index"] for d in rows if d["agree"] not in ("yes", "NO")]
    print(f"ring size {ring}: the two programmes agree for {len(rows) - len(bad) - len(failed)} of {len(rows)} "
          f"configurations" + (f"; DISAGREE for {bad}" if bad else "")
          + (f"; no complete answer from the solver for {failed}" if failed else "")
          + f". total time {time.time() - t0:.0f}s")


def _zero_one(job):
    index, sizes, limit, attempts = (*job, None, None)[:4]
    t0 = time.time()
    c = parse()[index - 1]
    r = c.r
    B = relation_matrix(r)
    taus = proper_noncrossing(r)
    ext = np.load(CACHE / f"rounds_r{r}.npz")[str(index)] == 0
    keep = CACHE / f"forced_zero_r{r}" / f"{index}.npz"     # finished programmes survive a failed run
    gave_up = keep.with_name(f"{index}.failed.json")         # so do failures: delete the file to try again
    Z, info = None, {}
    if keep.exists():
        try:
            saved = np.load(keep)
            Z, slack = saved["Z"], float(saved["slack"])
            t_lp = float(saved["seconds"]) if "seconds" in saved.files else time.time() - t0
            # stored before the 1e-6 rule existed, or before the residuals of y were recorded: solved again
            if not slack <= MAX_SLACK or "eq_residual" not in saved.files:
                Z = None
            else:
                info = dict(attempt=str(saved["attempt"]), eq_residual=float(saved["eq_residual"]),
                            largest_y=float(saved["largest_y"]), most_negative_y=float(saved["most_negative_y"]))
        except Exception:                                     # a broken file counts as no file
            Z = None
    if Z is None and gave_up.exists():
        said = json.loads(gave_up.read_text())
        slack, t_lp = said["message"], said["seconds"]
    elif Z is None:
        Z, slack, info = forced_zero_detail(B, ext, None, limit, attempts)
        t_lp = time.time() - t0
        keep.parent.mkdir(exist_ok=True)
        if Z is None:
            if limit or attempts:
                slack = f"({_limits_text(limit, attempts)}) {slack}"
            _replace(gave_up, lambda tmp: tmp.write_text(json.dumps(dict(message=slack, seconds=round(t_lp)))))
        else:
            def write(tmp):
                with tmp.open("wb") as f:
                    np.savez_compressed(f, Z=Z, slack=slack, seconds=t_lp, **info)
            _replace(keep, write)
    if Z is None:                                             # no answer from the solver: on record, not a verdict
        row = dict(index=index, ring=r, nonextending=int((~ext).sum()), forced_zero="", alone="", safe_merges="",
                   outright="", with_certificate="", maximal_with_certificate="", best_real_size="", best_merge="",
                   solver_slack="no answer: " + str(slack), lp_seconds=round(t_lp), seconds=round(time.time() - t0),
                   attempt="", eq_residual="", largest_y="", most_negative_y="")
        return row, dict(feasible=[], outright=[], not_sized=[], all_with_certificate=[], no_answer=str(slack)), None
    safe = safe_partitions(c)
    for j in safe[:: max(1, len(safe) // 5)]:
        assert partition_is_safe(c, taus[j])
    bad = ~ext & ~Z                                           # non-extending colourings not forced to zero
    good, outright = [], []
    for j in safe:
        col = B[:, j].astype(bool)
        if not (col & ~ext).any():
            outright.append(describe(taus[j]))
        elif not (col & bad).any():
            good.append(j)
    labs = {j: _labels(taus[j], r) for j in good}
    maximal = [j for j in good
               if not any(k != j and all(len({labs[k][v] for v in b}) == 1 for b in taus[j]) for k in good)]
    maximal.sort(key=lambda j: (int((B[:, j].astype(bool) & ~ext).sum()), j))
    feasible = []
    if len(ext) >= SPARSE_FROM:                               # `lp_size` is dense and has no time limit: not from ring 12 on
        sizes = 0
    for j in maximal[:sizes]:
        size = lp_size(B, ext, B[:, j].astype(bool) & ~ext)
        assert size is not None, (index, describe(taus[j]))   # the two programmes must agree
        feasible.append((round(float(size), 6), describe(taus[j])))
    feasible.sort()
    rest = [describe(taus[j]) for j in maximal[sizes:]]
    row = dict(index=index, ring=r, nonextending=int((~ext).sum()), forced_zero=int(Z.sum()),
               alone="yes" if not bad.any() else "no", safe_merges=len(safe), outright=len(outright),
               with_certificate=len(good), maximal_with_certificate=len(maximal),
               best_real_size=feasible[0][0] if feasible else "",
               best_merge=feasible[0][1] if feasible else (rest[0] if rest else (outright[0] if outright else "")),
               solver_slack=f"{slack:.1e}", lp_seconds=round(t_lp), seconds=round(time.time() - t0),
               attempt=info["attempt"], eq_residual=f"{info['eq_residual']:.1e}",
               largest_y=f"{info['largest_y']:.3g}", most_negative_y=f"{info['most_negative_y']:.1e}")
    return row, dict(feasible=feasible, outright=outright, not_sized=rest,
                     all_with_certificate=[describe(taus[j]) for j in good]), Z


def zero(ring: int, sizes: int = 24, workers: int = 0, only=(), limit=None, attempts=None) -> None:
    t0 = time.time()
    indices = _chosen(ring, only)
    rows, detail, sets = [], {}, {}
    with Pool(workers or None) as pool:
        for row, d, Z in pool.imap_unordered(_zero_one, [(i, sizes, limit, attempts) for i in indices],
                                             chunksize=1):
            rows.append(row)
            detail[str(row["index"])] = d
            sets[str(row["index"])] = Z
            if Z is None:
                print(f"configuration {row['index']:>3}: {row['solver_slack']}, {row['seconds']}s", flush=True)
                continue
            print(f"configuration {row['index']:>3}: {row['forced_zero']:>6} of {row['nonextending']:>6} forced to zero, "
                  f"{row['with_certificate']:>4} of {row['safe_merges']:>4} safe merges with a certificate, "
                  f"{row['outright']} outright, slack {row['solver_slack']}, {row['seconds']}s", flush=True)
    path_json, path_sets = RES / f"stage3_merge_survey_r{ring}_zero.json", CACHE / f"forced_zero_r{ring}.npz"
    with _locked(ring):                                       # with a list, the other configurations stay in the files
        _write_rows(RES / f"stage3_merge_survey_r{ring}_zero.csv", rows, keep_others=bool(only))
        if only and path_json.exists():
            detail = {**json.loads(path_json.read_text()), **detail}
        if only and path_sets.exists():
            with np.load(path_sets) as old:
                sets = {**{k: old[k] for k in old.files}, **sets}
        sets = {k: Z for k, Z in sets.items() if Z is not None}
        _replace(path_json, lambda tmp: tmp.write_text(json.dumps({k: detail[k] for k in sorted(detail, key=int)})))

        def write(tmp):
            with tmp.open("wb") as f:
                np.savez_compressed(f, **sets)
        _replace(path_sets, write)
    none = [d["index"] for d in rows if d["forced_zero"] == ""]
    rows = [d for d in rows if d["forced_zero"] != ""]
    yes = [d for d in rows if d["with_certificate"] or d["outright"]]
    print(f"ring size {ring}: {len(yes)} of {len(rows)} configurations have a merge with a certificate; "
          f"{sum(1 for d in rows if d['alone'] == 'yes')} have one with no reducer"
          + (f"; no answer from the solver for {none}" if none else "") + f". total time {time.time() - t0:.0f}s")


def survey(ring: int, mode: str = "") -> None:
    t0 = time.time()
    indices = [c.index for c in parse() if c.r == ring]
    rows, detail = [], {}
    with Pool() as pool:
        for row, d in pool.imap_unordered(_survey_one, [(i, mode) for i in indices], chunksize=1):
            rows.append(row)
            detail[str(row["index"])] = d
            print(f"configuration {row['index']:>3}: {row['safe_merges']:>4} safe merges, "
                  f"{row['with_certificate']:>4} with a certificate, {row['outright']} outright, "
                  f"{row['tested']} tested, {row['seconds']}s", flush=True)
    rows.sort(key=lambda d: d["index"])
    tag = "_" + mode if mode else ""
    with (RES / f"stage3_merge_survey_r{ring}{tag}.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (RES / f"stage3_merge_survey_r{ring}{tag}.json").write_text(
        json.dumps({k: detail[k] for k in sorted(detail, key=int)}))
    yes = [d for d in rows if d["with_certificate"] or d["outright"]]
    print(f"ring size {ring}: {len(yes)} of {len(rows)} configurations have a merge with a certificate; "
          f"{sum(1 for d in rows if d['alone'] == 'yes')} have one with no reducer. "
          f"total time {time.time() - t0:.0f}s")


def _vertex_job(job):
    """Exact vertex certificate of the linear programme, then the search restricted to its support."""
    from .check_small_identities import allowed_set
    index, kind, desc, seconds, max_entry = job
    c = parse()[index - 1]
    B = relation_matrix(c.r)
    ext = np.load(CACHE / f"rounds_r{c.r}.npz")[str(index)] == 0
    allowed = allowed_set(c, kind, desc)
    target = allowed & ~ext
    out = dict(index=index, kind=kind, reducer=desc, y=None, optimal=False, lower_bound=None)
    t0 = time.time()
    v, status = find_certificate(B, ext, target)
    out.update(vertex_status=status, vertex_took=round(time.time() - t0))
    if v is None:
        return out
    assert check_certificate(B, ext, target, v)
    m = measure(B, ext, allowed, v)
    out.update(vertex_nonzero=m["nonzero"], vertex_digits=len(str(m["largest"])), vertex_witnesses=m["witnesses"])
    sup = np.flatnonzero(np.array([int(t) != 0 for t in v]))
    t0 = time.time()
    ys, opt, _ = fewest_nonzero(B[sup], ext[sup], target[sup], seconds, max_entry, with_bound=True)
    out.update(restricted_took=round(time.time() - t0), optimal_on_support=bool(opt))
    if ys is None:
        return out
    y = np.zeros(len(ext), dtype=object)
    y[sup] = ys
    assert check_certificate(B, ext, target, y)             # exact, on the whole problem
    out.update(y=[int(t) for t in y], **measure(B, ext, allowed, y))
    return out


def _search_job(job, vertex: bool = False):
    """One search, kept on disk (certificate or not) so that finished searches survive a failed run."""
    index, kind, desc, seconds, max_entry = job
    keep = (CACHE / f"small_search_r{parse()[index - 1].r}"
            / f"{index}_{desc.replace(' ', '_')}_{'vertex_' if vertex else ''}{seconds}s_{max_entry}.json")
    if keep.exists():
        try:
            return dict(json.loads(keep.read_text()), cached=True)
        except ValueError:                      # a file cut short by a crash: search again
            pass
    t0 = time.time()
    out = _vertex_job(job) if vertex else _deep_job(job)
    out.update(seconds=seconds, max_entry=max_entry, took=round(time.time() - t0))
    keep.parent.mkdir(parents=True, exist_ok=True)
    tmp = keep.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(out))
    os.replace(tmp, keep)                       # never leave half a file behind
    return out


def _search_job_vertex(job):
    return _search_job(job, vertex=True)


def _vertex_text(x) -> str:
    if x["vertex_status"] != "found":
        return f"no exact vertex certificate (find_certificate: {x['vertex_status']})"
    return (f"exact vertex certificate with {x['vertex_nonzero']} non-zero entries, the largest of "
            f"{x['vertex_digits']} digit{'s' if x['vertex_digits'] > 1 else ''}")


def _vertex_search_text(x, seconds) -> str:
    """What the search on the support did; the solver's verdicts are floating-point ones."""
    if "restricted_took" not in x:
        return " (no search: there was no support to search on"
    took = x["restricted_took"]
    if x["y"]:
        return (f" (search {took}s of at most {seconds}s; fewest possible on that support with this bound, "
                f"by the solver: {x['optimal_on_support']}")
    if took < seconds:
        return (f" (the search ended after {took}s of at most {seconds}s: the solver stopped by itself, "
                f"which normally means it reports that no certificate with this bound exists on that support")
    return f" (time limit of {seconds}s reached"


def search(ring: int, seconds: int = 300, top: int = 4, tag: str = "", workers: int = 0, only=(),
           max_entry: int = MAX_ENTRY, vertex: bool = False) -> None:
    t0 = time.time()
    detail = json.loads((RES / f"stage3_merge_survey_r{ring}{tag}.json").read_text())
    survey_rows = {d["index"]: d for d in csv.DictReader((RES / f"stage3_merge_survey_r{ring}{tag}.csv").open())}
    path_csv, path_json = RES / "stage3_small_identities.csv", RES / "stage3_small_identities.json"
    # where `zero` did not size the merges, take those with the fewest colourings to cover
    for d in detail.values():
        d["feasible"] = d["feasible"] or [(None, desc) for desc in d.get("not_sized", [])]
    if only:                                                  # a chosen few configurations
        missing = [i for i in only if str(i) not in detail or not detail[str(i)]["feasible"]]
        if missing:
            raise SystemExit(f"no merge with a real certificate in the ring-{ring} survey for: {missing}")
        detail = {i: d for i, d in detail.items() if int(i) in only}
        detail = {str(i): detail[str(i)] for i in only if str(i) in detail}       # in the order given
    jobs = [(int(i), "merge", desc, seconds, max_entry)
            for i, d in detail.items() for _, desc in d["feasible"][:top]]
    print(f"{len(jobs)} searches of up to {seconds}s, entries up to {max_entry}"
          + (", on the support of an exact vertex certificate" if vertex else ""), flush=True)
    results = []
    with Pool(workers or None) as pool:
        for x in pool.imap(_search_job_vertex if vertex else _search_job, jobs, chunksize=1):
            results.append(x)
            print(f"  configuration {x['index']} with {x['reducer']}: "
                  + (f"{_vertex_text(x)}; on its support: " if vertex else "")
                  + (f"{x['nonzero']} non-zero, largest entry {x['largest']}" if x["y"] else "nothing found")
                  + (_vertex_search_text(x, seconds) if vertex
                     else f" (solver lower bound {x['lower_bound']}, {x.get('took', '?')}s")
                  + (", from the cache of an earlier run)" if x.get("cached") else ")"), flush=True)
    # the results files are read only now, so that a run that finished meanwhile is not undone
    # (still: do not let two runs finish at the same moment)
    with path_csv.open(newline="") as f:
        rows = list(csv.DictReader(f))
    vectors = json.loads(path_json.read_text())
    for rw in rows:                             # the bound on the entries used by the search behind each row
        rw.setdefault("max_entry", "")
    for i, d in detail.items():
        if not d["feasible"]:
            continue
        found = [x for x in results if x["index"] == int(i) and x["y"]]
        row = next((rw for rw in rows if rw["index"] == i and rw["kind"] == "merge"), None)
        if row is None:
            row = dict.fromkeys(rows[0], "")
            row.update(index=i, ring=ring, kind="merge", reducers_tried=survey_rows[i]["safe_merges"],
                       with_certificate=survey_rows[i].get("with_certificate", len(d["feasible"])), optimal=False)
            rows.append(row)
        if not found:
            if not row["nonzero"]:
                mine = [x for x in results if x["index"] == int(i)]
                exact = [x for x in mine if x.get("vertex_status") == "found"]
                tried = (f"entries up to {max_entry} ({seconds}s, {len(exact) if vertex else len(mine)} merge(s)"
                         + (", on the support of an exact vertex certificate)" if vertex else ")"))
                start = "a real certificate exists but none was found with"
                parts = row["note"].split("; ") if row["note"].startswith(start) else []
                if vertex and not exact:
                    tried = ""
                if tried and tried not in parts and f"{start} {tried}" not in parts:
                    parts.append(tried if parts else f"{start} {tried}")
                extra = []
                if exact:
                    extra.append(f"{_vertex_text(exact[0])}, exists for {exact[0]['reducer']} (not stored)")
                if vertex and len(exact) < len(mine):
                    extra.append(f"no exact vertex certificate for {len(mine) - len(exact)} merge(s) (find_certificate: "
                                 + ", ".join(sorted({x["vertex_status"] for x in mine if x not in exact})) + ")")
                if not parts and extra:
                    parts.append("a real certificate exists by the survey")
                parts += [e for e in extra if e not in parts]
                # the note lists every attempt; `seconds` and `max_entry` stay empty without a certificate
                row.update(reducer=d["feasible"][0][1], note="; ".join(parts), seconds="", max_entry="")
            print(f"configuration {i}: nothing found")
            continue
        best = min(found, key=lambda x: (x["nonzero"], x["terms"]))
        if row["nonzero"] and int(row["nonzero"]) <= best["nonzero"]:
            print(f"configuration {i}: stays at {row['nonzero']} non-zero (this run: {best['nonzero']})")
            if (not vertex and int(row["nonzero"]) == best["nonzero"] and best["optimal"]
                    and row["optimal"] != "True"):
                # the same number, now with the solver's verdict that no certificate with this bound has fewer
                row.update(optimal=True, lower_bound=best["lower_bound"], max_entry=max_entry, seconds=seconds,
                           note=(row["note"] + "; " if row["note"] else "")
                           + f"a search with entries up to {max_entry} ended with the same number as the fewest possible")
            continue
        vectors[f"{i}:merge"] = dict(reducer=best["reducer"], y=best["y"])
        row.update({k: best[k] for k in ("reducer", "nonzero", "largest", "witnesses", "sums", "terms",
                                         "optimal", "lower_bound")},
                   note=(f"found on the support of an {_vertex_text(best)}; "
                         f"fewest possible on that support with entries up to {max_entry}, by the solver: "
                         f"{best['optimal_on_support']} (search took {best['restricted_took']}s)") if vertex else "",
                   seconds=seconds, max_entry=max_entry)
        print(f"configuration {i}: {best['nonzero']} non-zero, {best['witnesses']} witnesses "
              f"(lower bound {best['lower_bound']}, optimal {best['optimal']}) with {best['reducer']}", flush=True)
    rows.sort(key=lambda d: (int(d["index"]), d["kind"]))
    path_json.write_text(json.dumps(vectors))
    with path_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"total time {time.time() - t0:.0f}s")


if __name__ == "__main__":
    mode, ring = sys.argv[1], int(sys.argv[2])
    if mode == "survey":
        survey(ring, sys.argv[3] if len(sys.argv) > 3 else "")
    elif mode in ("zero", "other"):
        extra = {}
        for name in ("limit", "attempts"):                    # limit=SECONDS attempts=N, anywhere on the line
            given = [v[len(name) + 1:] for v in sys.argv if v.startswith(name + "=")]
            if len(given) > 1 or any(not v.isdigit() or int(v) < 1 for v in given):
                raise SystemExit(f"{name}=N must be given once, with N >= 1")
            if given:
                extra[name] = int(given[0])
            sys.argv = [v for v in sys.argv if not v.startswith(name + "=")]
        n = 5 if mode == "zero" else 4                        # configurations come after sizes and workers
        plain = [v for v in sys.argv if not v.startswith(("check=", "box="))]
        head, only = [int(v) for v in plain[3:n]], [int(v) for v in plain[n:]]
        ours, cores = {c.index for c in parse() if c.r == ring}, os.cpu_count() or 1
        if head and head[-1] in ours and (head[-1] > cores or (mode == "zero" and len(head) == 1)):
            raise SystemExit(f"{head[-1]} is a configuration of ring size {ring}: in the wrong place? "
                             "(zero RING sizes workers configurations ..., other RING workers configurations ...; "
                             "`zero RING sizes 0` runs the whole ring on all cores)")
        if mode == "other":                                   # check=merges box=N: the weaker second opinion
            for v in [v for v in sys.argv if v.startswith(("check=", "box="))]:
                name, value = v.split("=", 1)
                if (name, value) != ("check", "merges") and name != "box":
                    raise SystemExit("check=merges is the only other kind of check")
                extra[name] = value if name == "check" else float(value)
        (zero if mode == "zero" else other)(ring, *head, only=only, **extra)
    elif mode in ("search", "vertex"):
        try:
            bound = [int(v[6:]) for v in sys.argv if v.startswith("bound=")]
        except ValueError:
            bound = [0]
        if len(bound) > 1 or any(b < 1 for b in bound):
            raise SystemExit("bound=N must be given once, with N >= 1")
        sys.argv = [v for v in sys.argv if not v.startswith("bound=")]
        search(ring, *(int(v) for v in sys.argv[3:5]), *("_" + v for v in sys.argv[5:6]),
               *(int(v) for v in sys.argv[6:7]), only=[int(v) for v in sys.argv[7:]],
               vertex=mode == "vertex", **({"max_entry": bound[0]} if bound else {}))
    else:
        raise SystemExit(__doc__)
