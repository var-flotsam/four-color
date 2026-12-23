"""Stage 3: which configurations of a given ring size have an identity certificate
once ring vertices may be merged?

Usage:  python -m src.stage3_merge_survey prepare RING
        python -m src.stage3_merge_survey survey RING [full|maximal]
        python -m src.stage3_merge_survey zero RING [sizes] [workers] [configurations ...] [limit=SECONDS] [attempts=N]
                                               [method=dense] [cap=N]
        python -m src.stage3_merge_survey other RING [workers] [configurations ...] [limit=SECONDS] [attempts=N]
                                                [check=merges [box=N] | check=dense [cap=N] [maxit=N]]
        python -m src.stage3_merge_survey search RING [seconds] [top] [full|maximal|zero] [workers] [configurations ...] [bound=N]
        python -m src.stage3_merge_survey vertex RING [seconds] [top] [full|maximal|zero] [workers] [configurations ...] [bound=N]

Setting: lemmas/L004-counting-relations.md, Theorem B(c). A *merge* is a
partition tau in NCP(r) that passes `partition_is_safe` (Lemma C). It admits a
certificate if some y has B^T y = 0, y >= 0 on colourings that do not extend
into K, and y >= 1 on the non-extending colourings that are constant on the
blocks of tau.

prepare Builds the cache files of one ring size that the other commands and
        src.stage3_exact_z read (.cache/kempe_r{RING}.npz and
        .cache/rounds_r{RING}.npz) where they are missing; see `prepare`.
        Needed once before `other 13 ... check=dense`. Writes nothing in
        results/.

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

        `limit=SECONDS` replaces the 1800 seconds of an attempt and
        `attempts=N` makes only the first N attempts; a failure under either
        says so in its text. Both may stand anywhere after RING.

        With every accepted answer the solver's vector y is measured against
        the 0/1 matrix (floating point) and kept in the per-configuration
        cache; the csv columns are `attempt` (which solver attempt answered),
        `eq_residual` (the largest |(B^T y)_j|; 0 for an exact y),
        `largest_y` (the largest |y|, to judge the residual against) and
        `most_negative_y` (the most negative y on a non-extending colouring).
        No threshold is applied to them.

        `method=dense`: a configuration without a stored answer gets its set
        from `two_sided` instead of the solver HiGHS: a dense interior-point
        method that returns a certificate y for a set Z_lo inside Z and a
        witness x for a set O_lo outside Z, each checked on the 0/1 matrix to
        1e-6. It is accepted only if it is complete (the two sets are all
        non-extending colourings, and each vector's errors are small against
        the size of the other: the scale rule in `two_sided`); then Z = Z_lo,
        `attempt` reads "dense ipm cap 10000, two-sided" (`cap=N` sets the
        first cap on y, default 1e4; failed dense attempts before it are
        listed in front), the residual columns are those of its y,
        `solver_slack` is the largest distance of a y from 0 or from being
        >= 1, and the cache file also holds x with its residuals and the two
        error sums. Still a floating-point verdict, and one that holds only
        against opposite vectors up to a size: see `two_sided`. An existing
        N.failed.json is removed on success; if the dense answer is not
        complete the file is written again with what was tried, and the row
        stays "no answer: ..." (the lower bounds are in
        .cache/outside_zero_r{RING}/N.dense.npz). The dense cache decides
        whether anything is solved: a complete answer there is taken, a
        failure there is repeated only with another cap or limit. `limit=`
        is then the time limit of one interior-point solve; `attempts=` has
        no meaning. Workers: by default one per core, and from ring size 12
        on no more than fit the memory at 2.5 GB each (2.3 GB measured); set
        OMP_NUM_THREADS=1 when there are several (threadpoolctl, if
        installed, does the same). A worker that the system kills for lack
        of memory leaves the run waiting for ever: stop it and start again
        with fewer; what finished is in the cache.

other   A second opinion on `zero`. A different linear programme (see
        `outside_zero`) finds the non-extending colourings that are provably
        outside Z; the two answers must split the non-extending colourings
        exactly. Writes results/stage3_merge_survey_r{RING}_other.csv (with a
        list of configurations, the rows of the others stay). Both answers
        are still floating-point solver verdicts, and a configuration without
        a row with `agree` = yes has had no second opinion. The column
        `attempt` says which solver attempt answered and `z_mark` identifies
        the Z the row was compared with (both empty in rows from before these
        columns existed). The same 1e-6 rule applies. `cap=` and `box=` are
        refused without the check they belong to. `agree` is yes, NO (a
        colouring in both sets or in neither), "incomplete (box)" (the answer
        came from an attempt with bounded x and misses colourings, none in
        both sets: neither a disagreement nor a second opinion), or "no
        answer: ..." (up to 11 attempts of 900 s each, 1800 s from ring size
        12 on; `limit=` and `attempts=` as for `zero`). A failure is kept on
        record in .cache/outside_zero_r{RING}/N.failed.json and is not tried
        again until that file is deleted or the stored Z changes. A listed
        configuration without a stored Z is skipped and loses its row.

        The vector x of an accepted answer is measured like y above: columns
        `eq_residual` (the largest |Bx| on Ext; 0 for an exact x),
        `most_negative_bx` (the most negative Bx off Ext) and `largest_x`.
        The column `check` says what kind of check a row is ("all" for the
        programme above; empty in rows from before the column existed). The
        file has one row per configuration and kind of check, and a run
        replaces rows of its own kind only.

        `check=merges` (with `box=N`, default 1e4, the bound on x): a weaker
        second opinion, for a verdict "no safe merge has a certificate" only.
        A few colourings outside the stored Z are chosen (column `asked`
        counts them) that meet the target set of every maximal safe merge,
        and the programme asks about those alone, with x bounded. `agree` =
        yes then means: every safe merge has a target colouring with a
        witness that it is outside Z. It does not confirm the set Z. Answers
        and failures are kept in N.merges.json / N.merges.failed.json.

        `check=dense` (with `cap=N`, default 1e4): the two-sided answer of
        `two_sided` (see `method=dense` above) for every configuration asked
        for, with or without a stored Z, compared with the stored Z:
        `agree` is yes (the dense answer is complete, its Z_lo is the stored
        Z and its O_lo is the rest), NO (a colouring in the stored Z and in
        O_lo, or in Z_lo and not in the stored Z), "NO (the dense answer
        contradicts itself)" (a colouring in both Z_lo and O_lo),
        "incomplete (lower bounds)" (not complete and neither kind of
        contradiction), "no stored answer", "no
        second opinion: the stored answer is the dense one", or "no answer:
        ...". Here `forced_zero` is the size of the stored Z (empty without
        one), `outside` that of O_lo, `in_both` counts stored Z in O_lo,
        `in_neither` the colourings in neither the stored Z nor O_lo, the x
        columns are those of the witness, `attempt` lists every round, and
        eight columns are added at the end: `complete`, `zero_here` (the size
        of Z_lo), `zero_only_here` (in Z_lo, not in the stored Z),
        `y_eq_residual`, `largest_y`, `most_negative_y`, and `x_holds_to`,
        `y_holds_to`: the size of certificate (of witness) up to which the
        witness (the certificate) of this row proves its set, 1 / x_error and
        1 / y_error of `two_sided`. A row is complete only if `x_holds_to` is
        above `largest_y` and `y_holds_to` above `largest_x`, and even then
        the two sets are a floating-point verdict up to those sizes. An
        answer that is not complete gives lower bounds on each side, in the
        same sense, and nothing else. Kept in
        .cache/outside_zero_r{RING}/: N.dense.npz (y, x, the two sets) with
        N.dense.json (complete) or N.dense.failed.json (not complete: reused
        for the same cap and limit; delete it, or give another cap or limit,
        to try again; the failures before it stay listed in the file and in
        `attempt`). The comparison is made afresh on every run. `limit=` is
        the time limit of one interior-point solve (default 3000 s) and
        `maxit=N` its iteration limit (default 200; reached on configuration
        596 at ring size 13; a failure on record is solved again when
        another `maxit` is given, like another cap); `attempts=` has no
        meaning here. Workers and memory as for `method=dense` (without a
        worker count: what fits, not 10); at ring size 13 a worker needs
        about 12 GB (peaks of 8,883 and 11,466 MiB measured on two configurations), so
        one worker on a 16 GB machine. From ring size 13 on the part of B on
        the non-extending colourings is held as a sparse matrix
        (`SPARSE_COPY_FROM`); as a dense array the solve was killed for lack
        of memory.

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
# `two_sided` holds the part of B on the non-extending colourings as a float matrix, and its transpose a
# second time. Up to ring size 12 each copy is at most 0.65 GB and both are dense arrays, as they always
# were. At ring size 13 each would be 5.4 GB (59,849 x 11,298 numbers) and the process was killed by the
# system for lack of memory (measured, configuration 603). A copy above this many bytes is therefore kept as
# a scipy sparse matrix instead (2 % of the entries of B are ones). Below it nothing changes.
SPARSE_COPY_FROM = 2e9
# Memory of one dense worker (`two_sided`) in GB, by ring size, for `_dense_workers`. Ring 12: 2.3 GB
# measured. Ring 13: 8,883 and 11,466 MiB measured on two configurations (603, 596), with the sparse copies.
# Larger ring sizes were never run.
DENSE_GB = {12: 2.5, 13: 12.0}
# The iteration limit of `_dense_ipm` unless another is asked for (`maxit=N` of `other ... check=dense`).
IPM_ITERATIONS = 200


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
# In `two_sided`, what counts as 0 where an exact vector would be 0, relative to the size of the
# numbers it is made from. Measured at ring size 12 (configurations 128, 244, 413): the singular
# values of G on Z_lo that are rounding are below 1e-13 of the longest row of G and the others
# above 1e-3; a witness made 0 on Z_lo has Bx there of about 1e-14 of its largest entry.
ZERO = 1e-11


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


def _write_rows(path: Path, rows, keep_others: bool, drop=(), kind=None) -> None:
    """Write `rows` (one per configuration) as csv. With `keep_others` the rows
    of other configurations already in the file stay, except those in `drop`.

    With `kind` (the files of `other`: "all", "merges" or "dense") the file has
    one row per configuration and kind of check, the kind being the column
    `check` (empty counts as "all"): rows of another kind always stay, and the
    columns already in the file keep their places."""
    rows = [dict(d) for d in rows]
    names = []
    if (keep_others or kind) and path.exists():
        with path.open(newline="") as f:
            reader = csv.DictReader(f)
            old, names = list(reader), list(reader.fieldnames or [])
        mine = {int(d["index"]) for d in rows} | set(drop)
        rows += [d for d in old if (kind and (d.get("check") or "all") != kind)
                 or (keep_others and int(d["index"]) not in mine)]
    names = list(rows[0]) if rows else names
    names = list(dict.fromkeys(names + [k for d in rows for k in d]))   # every column once
    rows.sort(key=lambda d: (int(d["index"]), d.get("check") or ""))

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


def _dense_ipm(G, rows, c, ub, b=None, tol=1e-9, maxit=IPM_ITERATIONS, limit=3000, product_rows=None):
    """A small dense primal-dual interior-point method (Mehrotra's predictor and
    corrector) for

        minimise c.v   subject to   A v = b,  0 <= v <= ub   (ub may be infinite)

    where column j of A is row `rows[j]` of G. G has one row per non-extending
    colouring and few columns (d, the dimension of a null space), so the matrix
    of each step, A Theta A^T, is d x d: one product and one Cholesky
    factorisation per iteration.

    Memory: that product, (G scaled by rows)^T G, needs a scaled copy of G,
    and this copy is the largest allocation of the whole of `two_sided` when
    Z_lo is small (measured; see notes/cloud-densemem.md). With
    `product_rows` = n the product is summed over blocks of n rows of G
    instead and the copy is n rows long. The sums are then added in another
    order, so the numbers differ in their last digits from those of the one
    product, and with them the path of the method; the default (None) is the
    one product, as it always was.

    Returns a dict: v, lam (the multipliers of A v = b), status (a text; it
    starts with "optimal" if the tolerances were met), iterations, seconds and
    the last relative residuals pinf, dinf, gap and objective pobj. Nothing in
    it is a verdict: `two_sided` checks what it makes of v and lam on the 0/1
    matrix and uses nothing else."""
    from scipy.linalg import cho_factor, cho_solve
    k, d = G.shape
    rows, c, ub = np.asarray(rows), np.asarray(c, float), np.asarray(ub, float)
    n = len(rows)
    bd = np.isfinite(ub)                                      # the variables with an upper bound
    b = np.zeros(d) if b is None else np.asarray(b, float)

    def times(v):                                             # A v
        return G.T @ np.bincount(rows, weights=v, minlength=k)

    def ratio(a, da):                                         # the longest step that keeps a + step * da >= 0
        neg = da < 0
        return float((-a[neg] / da[neg]).min()) if neg.any() else np.inf

    # v with its dual z; p = ub - v with its dual q (where there is an upper bound)
    v = np.ones(n)
    v[bd] = np.minimum(1.0, ub[bd] / 2)
    p, q = np.where(bd, ub - v, 1.0), np.where(bd, 1.0, 0.0)
    z, lam = np.ones(n), np.zeros(d)
    t0, status, nb = time.time(), "iteration limit", n + int(bd.sum())
    scale = 1 + np.abs(c).max()
    for it in range(maxit):
        rb = b - times(v)
        ru = np.where(bd, ub - v - p, 0.0)
        rc = c - (G @ lam)[rows] - z + q
        mu = (v @ z + p[bd] @ q[bd]) / nb
        pobj, dobj = c @ v, b @ lam - ub[bd] @ q[bd]
        pinf, dinf = np.abs(rb).max() / (1 + np.abs(v).max()), np.abs(rc).max() / scale
        gap = abs(pobj - dobj) / (1 + abs(pobj))
        if not np.isfinite(mu) or not np.isfinite(pinf) or not np.isfinite(dinf):
            status = "broke down (numbers no longer finite)"
            break
        if pinf < tol and dinf < tol and gap < 10 * tol:
            status = "optimal"
            break
        if pinf < tol and dinf < tol and mu < 1e-11:
            status = f"optimal by the mu rule (residuals < tol, mu < 1e-11, gap {gap:.1e})"
            break
        if it > 5 and mu < 1e-13:
            status = "stopped: mu below 1e-13 before the tolerances were met"
            break
        if time.time() - t0 > limit:
            status = "time limit"
            break
        theta = 1.0 / (z / v + np.where(bd, q / p, 0.0))
        weight = np.bincount(rows, weights=theta, minlength=k)
        if product_rows:
            M = np.zeros((d, d))
            for i in range(0, k, int(product_rows)):
                part = G[i:i + int(product_rows)]
                M += (part * weight[i:i + int(product_rows), None]).T @ part
        else:
            M = (G * weight[:, None]).T @ G
        M[np.diag_indices(d)] += 1e-13 * (1 + np.abs(np.diag(M)).max())
        try:
            factor = cho_factor(M)
        except np.linalg.LinAlgError:
            status = "cholesky failed"
            break

        def direction(rxz, rpq):
            h = rc - rxz / v + np.where(bd, (rpq - q * ru) / p, 0.0)
            dl = cho_solve(factor, rb + times(theta * h))
            dv = theta * ((G @ dl)[rows] - h)
            dl = dl + cho_solve(factor, rb - times(dv))       # one step of iterative refinement
            dv = theta * ((G @ dl)[rows] - h)
            dp = np.where(bd, ru - dv, 0.0)
            return dv, dp, dl, (rxz - z * dv) / v, np.where(bd, (rpq - q * dp) / p, 0.0)

        dv, dp, dl, dz, dq = direction(-v * z, -p * q)       # predictor
        ap = min(1.0, ratio(v, dv), ratio(p[bd], dp[bd]))
        ad = min(1.0, ratio(z, dz), ratio(q[bd], dq[bd]))
        mu_aff = ((v + ap * dv) @ (z + ad * dz) + (p + ap * dp)[bd] @ (q + ad * dq)[bd]) / nb
        sigma = (mu_aff / mu) ** 3
        dv, dp, dl, dz, dq = direction(sigma * mu - v * z - dv * dz, sigma * mu - p * q - dp * dq)   # corrector
        eta = min(max(0.9, 1 - mu), 0.9995) if mu < 1 else 0.9
        ap = min(1.0, eta * ratio(v, dv), eta * ratio(p[bd], dp[bd]))
        ad = min(1.0, eta * ratio(z, dz), eta * ratio(q[bd], dq[bd]))
        v, p, lam, z, q = v + ap * dv, p + ap * dp, lam + ad * dl, z + ad * dz, q + ad * dq
    return dict(v=v, lam=lam, status=status, iterations=it, seconds=time.time() - t0,
                pinf=float(pinf), dinf=float(dinf), gap=float(gap), pobj=float(pobj))


def _exact_sums(pairs):
    """The sum of A @ v over the pairs (A, v), every A a float matrix whose
    entries are 0 or 1, computed without rounding error except for one final
    rounding of each number (so: the exact value for these floating-point v,
    rounded to the nearest float).

    How: v is cut into pieces that are whole multiples of a power of two with
    at most 30 binary digits (fewer for a very long v); the products of a 0/1
    matrix with such a piece are sums of integers small enough to be exact in
    floating point, in whatever order they are added. The pieces of every
    product are then added per row with `math.fsum`, which is exact."""
    import math
    parts = []
    for A, v in pairs:
        v = np.array(v, dtype=float)
        if not len(v) or not np.abs(v).max() > 0:
            continue
        if not np.isfinite(v).all():
            return np.full(A.shape[0], np.nan)
        digits = min(30, 51 - int(np.ceil(np.log2(len(v) + 1))))
        step = 2.0 ** (int(np.ceil(np.log2(np.abs(v).max()))) + 1 - digits)
        while np.any(v):
            piece = np.round(v / step) * step
            parts.append(A @ piece)
            v = v - piece
            step *= 2.0 ** -digits
            if step == 0.0:                                   # below the smallest float: what is left is 0 to it
                break
    if not parts:
        return np.zeros(pairs[0][0].shape[0])
    return np.array([math.fsum(column) for column in np.array(parts).T])


def _rows_fortran(G, index, step: int = 1024):
    """The rows `index` of G as a new array in Fortran (column-major) order,
    filled `step` rows at a time, so that no second copy of it exists while
    it is made. LAPACK wants that order: scipy copies an array in the other
    order before it calls, whatever `overwrite_a` says."""
    index = np.asarray(index)
    if index.dtype == bool:
        index = np.flatnonzero(index)
    out = np.empty((len(index), G.shape[1]), order="F")
    for i in range(0, len(index), step):
        out[i:i + step] = G[index[i:i + step]]
    return out


def _svd_given_up(a, full: bool = False):
    """The singular value decomposition of `a` (with the full square
    matrices if `full`), by the LAPACK routine that `scipy.linalg.svd` uses
    (gesdd, with the work space it asks for), called directly. `a`, a
    column-major float array, is destroyed, and besides it only what LAPACK
    writes exists during the call. `scipy.linalg.svd` (1.18) returns its
    matrices row-major and holds second copies while it turns them:
    measured, three arrays of the size of `a` at once where this has two.
    The numbers are the same (compared byte for byte through `two_sided`).
    Returns (u, s, vt) column-major, as LAPACK wrote them; without `full`,
    vt is turned row-major. If scipy does not offer the routine this way,
    or if `a` has no rows or no columns (LAPACK's work-space query refuses
    that; `two_sided` never asks for it), `scipy.linalg.svd` is used, which
    returns empty matrices there."""
    if not a.shape[0] or not a.shape[1]:
        import scipy.linalg
        return scipy.linalg.svd(a, full_matrices=full)
    try:
        from scipy.linalg import get_lapack_funcs
        from scipy.linalg.lapack import _compute_lwork
        gesdd, gesdd_lwork = get_lapack_funcs(("gesdd", "gesdd_lwork"), (a,))
    except (ImportError, AttributeError, ValueError):
        import scipy.linalg
        return scipy.linalg.svd(a, full_matrices=full, overwrite_a=True)
    lwork = _compute_lwork(gesdd_lwork, a.shape[0], a.shape[1], compute_uv=True, full_matrices=full)
    u, s, vt, info = gesdd(a, compute_uv=1, lwork=lwork, full_matrices=int(full), overwrite_a=1)
    if info > 0:
        raise np.linalg.LinAlgError("SVD did not converge")
    if info < 0:
        raise ValueError(f"illegal value in argument {-info} of gesdd")
    return u, s, vt if full else np.ascontiguousarray(vt)


def _holds_to(error: float) -> float:
    """The size of opposite vector up to which a vector with this error sum
    still proves what it names (see `two_sided`): 1 / error."""
    return float("inf") if not error > 0 else 1.0 / error


def two_sided(B, ext, cap=1e4, rounds=6, tol=1e-9, limit=None, show=False, maxit=IPM_ITERATIONS, sparse=None,
              product_rows=None):
    """Z from below and its complement from below, by one dense interior-point
    solve per round, each side with its own vector checked on the 0/1 matrix B.

    Set-up. N = an orthonormal basis (floating point, from a singular value
    decomposition) of {x : Bx = 0 on Ext}, and G = B[non] N, one row per
    non-extending colouring. A vector y on the non-extending colourings can be
    completed on Ext to B^T y = 0 exactly if G^T y = 0, so the free values on
    Ext are gone from the programme.

    A round, with U the colourings not yet decided:

        maximise the sum of t over U,   G^T y = 0,
        y = t + s on U (0 <= t <= 1, 0 <= s <= cap),  0 <= y <= cap on the
        colourings already found in Z,  y = 0 on those already found outside.

    The solution y is a candidate certificate; x = -N lam, with lam the
    multipliers of G^T y = 0, is a candidate witness in the sense of
    `outside_zero_attempt`. It is only a candidate: where the cap holds a y
    down, x is the dual vector of the capped programme and has Bx < 0 there,
    by as little as 1 / (the multiplier that was needed). If colourings were
    left out of the round, x is added to a multiple of the earlier witness,
    large enough to keep Bx >= 0 on them.

    Checks, all on B (0/1), of floating-point vectors, with `MAX_SLACK` = 1e-6.
    B^T y and Bx are computed by `_exact_sums`: the exact values for the
    floating-point vectors, rounded once (with entries near 1e6 a plain
    floating-point sum is itself wrong by about 1e-6).
      y  its values on Ext are computed by least squares; then the largest
         |(B^T y)_j| must be <= 1e-6 and <= `ZERO` = 1e-11 times the largest
         |y| (or times 1 if that is larger), no y off Ext below -1e-6, and
         every y off Ext <= 1e-6 or >= 1 - 1e-6. Z_lo = {y >= 1 - 1e-6}.
      x  the largest |Bx| on Ext <= 1e-6 and no Bx off Ext below -1e-6. An x
         that passes is then replaced by its part across {x : Bx = 0 on Ext,
         on Z_lo and wherever Bx < 0} (see `settled`), which must pass the
         same test and be 0 on Z_lo: Bx <= 1e-6 there and <= `ZERO` = 1e-11
         times the largest |x_j|. O_lo = {Bx >= 1 - 1e-6} for
         that part. This is what removes a colouring named only because of
         a cap: an exact witness loses nothing by it.
    A colouring in both sets would be a contradiction; the rounds stop there
    and the answer says so.
    A candidate that fails is not used. If y fails, the vector that is 0 off
    the colourings it names and, on them, the nearest one with G^T y = 0
    (nearest relative to the size of each entry; see `polished` below) is
    checked the same way and used if it passes and names something. A round
    that decides nothing new, or whose x fails or loses colourings it named,
    multiplies the cap by 100 (up to 1e9); otherwise it goes back to `cap`.
    At most `rounds` rounds; `limit` is the time limit in seconds of one
    interior-point solve (default 3000) and `maxit` its iteration limit
    (default 200; a solve that reaches it says "iteration limit"). With
    `show` every step is printed as it ends.

    `sparse`: whether the float copy of B on the non-extending colourings
    and its transpose are scipy sparse matrices (True) or dense arrays
    (False). None, the default, decides by size: sparse if one dense copy
    would be above `SPARSE_COPY_FROM` bytes, which is the case from ring size
    13 on and never up to ring size 12. The two give the same products up to
    the order of the floating-point additions, and the vectors found differ
    by more than that (another path of the interior-point method). Compared
    on 29 configurations of ring sizes 6 to 12 (31 solves): Z_lo and O_lo
    were the same in all; `complete` differed once (347, ring size 12, which
    sits on the threshold of the scale rule: not complete dense, complete
    sparse). See notes/cloud-ring13-runnable.md.

    Memory (notes/cloud-densemem.md). Four things are done so that less is
    held at once. None of them changes a number of the answer: compared byte
    for byte with the function as it was before, see the note for which
    configurations and which of the two paths.
      - B on Ext goes to its singular value decomposition column-major and
        is given up to it, and LAPACK is called directly (`_svd_given_up`):
        no copy of the matrix, none of the two square matrices.
      - Of that decomposition only the rows and columns that are used are
        kept (as copies; slices would keep the two full square matrices).
      - After it, B on Ext and its transpose are scipy sparse matrices. They
        are used only in `_exact_sums`, whose products with a 0/1 matrix
        are exact in any order of addition.
      - The two decompositions of `polished` and the one of `settled` work
        on a column-major copy of their matrix that is given up to LAPACK
        (`_rows_fortran`, `_svd_given_up`), and what is no longer needed is
        freed before the next allocation: at most two arrays of the size of
        G on Z_lo exist at a time, where there were up to six (counted
        from the code and consistent with the one earlier ring-13 peak; the
        number of arrays was not measured as such).
    `product_rows` = n is handed to `_dense_ipm` (which see). It lowers the
    memory of the interior-point steps and does change the numbers in their
    last digits; the default None does not.

    What the checks are worth. The tolerances are absolute, the question is
    not, so each vector proves its set only against opposite vectors of
    bounded size:
      x_error = the sum of |Bx| on Ext and of the negative Bx off Ext. For an
         exact certificate y' (B^T y' = 0, y' >= 0 off Ext), 0 = x . B^T y'
         gives y'(kappa) Bx(kappa) <= x_error * (largest |y'|). So a colouring
         of O_lo is outside Z unless a certificate with an entry of about
         1 / x_error times its value there exists.
      y_error = the sum of |(B^T y)_j|, plus the negative y off Ext times the
         largest number of partitions a colouring fits. In the same way a
         colouring of Z_lo is in Z unless a witness x' with Bx' >= 1 there has
         an entry of about 1 / y_error or more.
    Both are sums of the exactly computed numbers. Nothing here excludes
    larger vectors: on made-up 0/1 matrices whose equations force a ratio of
    1e10 between two entries, an earlier version of these checks called wrong
    sets complete. And what is 0 only up to the cut-offs (1e-9 relative on
    the singular values of B on Ext; `ZERO` = 1e-11 relative on those of G
    over Z_lo, on Bx over Z_lo and on B^T y) counts as 0: equations that
    force a ratio of about 1e11 or more between entries are beyond these
    checks, on both sides. Seen on made-up matrices: with a forced ratio of
    1e12 a y whose equations cannot hold exactly was accepted, Z_lo was too
    large and the answer was called complete; up to 1e10 it was not.

    The answer is `complete` if Z_lo and O_lo are disjoint and together are all
    non-extending colourings, both final vectors pass the checks above, the
    witness was made 0 on the whole of Z_lo, and (the scale rule)
    x_error * (largest |y|) < 1 and y_error * (largest |x|) < 1: each vector
    holds against a vector as large as the other one found. That threshold is
    a choice, made because a configuration whose own certificate or witness is
    larger than what the other side can exclude has shown that vectors of that
    size matter for it. Then Z = Z_lo -- as a floating-point verdict, up to the
    two sizes 1 / x_error and 1 / y_error returned, not a proof. If it is not
    complete, Z_lo and O_lo are lower bounds for Z and for its complement in
    the same sense, each up to the size its vector holds to, nothing more.

    Returns a dict:
      in_z, in_o        Z_lo and O_lo, boolean over all ring colourings
      y                 the certificate, over all ring colourings (the values
                        on Ext are the least-squares ones)
      x                 the witness, one number per partition (zeros if none)
      complete          as above
      overlap           the number of colourings in both sets (a contradiction
                        if not 0; cannot happen for exact vectors)
      slack             the largest distance of a y off Ext from 0 (outside
                        Z_lo) or below 1 (in Z_lo)
      y_eq_residual, largest_y, most_negative_y     as in `forced_zero_detail`
      x_eq_residual, most_negative_bx, largest_x    as in `outside_zero_attempt`
      largest_bx_on_z   the largest Bx on Z_lo
      x_error, y_error  as above
      text              what each round did: cap, solver status, what was used
      seconds"""
    import scipy.linalg
    import scipy.sparse
    t0 = time.time()
    non, fr = np.flatnonzero(~ext), np.flatnonzero(ext)
    k, m = len(non), B.shape[1]
    if sparse is None:
        sparse = 8.0 * k * m > SPARSE_COPY_FROM
    if sparse:
        Bn = scipy.sparse.csr_matrix(B[non], dtype=float)
    else:
        Bn = B[non].astype(float)
    rank = 0
    if len(fr):
        # column-major and given up to LAPACK: no copy of it
        left, sing, right = _svd_given_up(B[fr].astype(float, order="F"), full=True)
        rank = int((sing > 1e-9 * sing[0]).sum()) if sing[0] > 0 else 0
        N = right[rank:].T.copy()
        # Copies of the parts that are used, so that the full square matrices (m x m and |Ext| x |Ext|) are
        # freed: slices would keep them. Row-major, as scipy returns them: a column-major copy gave other last
        # digits in the products below (tried).
        left, sing, right = left[:, :rank].copy(order="C"), sing[:rank], right[:rank].copy(order="C")
    else:
        N = np.eye(m)
    # From here on B on Ext is used only in `_exact_sums` (exact products): sparse, and so is its transpose.
    Bf = scipy.sparse.csr_matrix(B[fr], dtype=float)
    G = Bn @ N
    d = N.shape[1]
    said = [f"{k} non-extending, rank on Ext {rank}, null space {d}"]

    def note(line):
        said.append(line)
        if show:
            print("   " + line, flush=True)

    BnT = scipy.sparse.csr_matrix(Bn.T) if sparse else np.ascontiguousarray(Bn.T)
    BfT = scipy.sparse.csr_matrix(Bf.T)
    # the longest row of G; the squares 4096 rows at a time (each row's sum is the same as before): G * G as a
    # whole is a second array of the size of G
    g_size = float(np.sqrt(max(float((G[i:i + 4096] * G[i:i + 4096]).sum(axis=1).max())
                               for i in range(0, k, 4096)))) if k and d else 0.0
    ones = float(Bn.sum(axis=1).max()) if k and m else 0.0     # the most partitions a non-extending colouring fits

    def check_y(y):                                           # y on the non-extending colourings
        part = BnT @ y
        on_ext = -(left @ ((right @ part) / sing)) if rank else np.zeros(len(fr))   # least squares
        res = _exact_sums([(BnT, y), (BfT, on_ext)])
        for _ in range(3 if rank else 0):                     # refine the values on Ext against the exact residual
            better = on_ext - left @ ((right @ res) / sing)
            res_better = _exact_sums([(BnT, y), (BfT, better)])
            if not np.abs(res_better).max() < np.abs(res).max():
                break
            on_ext, res = better, res_better
        in_z = y >= 1 - MAX_SLACK
        # what a witness x' gets to work with: sum |B^T y| (times the largest |x'|), and the
        # negative y off Ext (times a Bx', at most `ones` times the largest |x'|)
        error = float(np.abs(res).sum() - ones * y[y < 0].sum())
        return dict(eq_residual=float(np.abs(res).max()) if m else 0.0, error=error,
                    largest_y=float(max(np.abs(y).max() if k else 0.0, np.abs(on_ext).max() if len(fr) else 0.0)),
                    most_negative_y=float(min(0.0, y.min())) if k else 0.0, in_z=in_z,
                    between=int(((y > MAX_SLACK) & ~in_z).sum()), on_ext=on_ext, y=y)

    def polished(y, named):
        """y made 0 off `named` and moved, on `named`, onto G^T y = 0 by the
        smallest change relative to its own entries (weighted least squares
        through singular value decompositions, not through the normal
        equations of the interior-point method). Only a candidate."""
        w = np.maximum(y[named], 1.0)
        # At most two arrays of the size of G[named] exist at any time in here (there were up to six:
        # the rows, the unused U, the scaled product, scipy's copy of it, its U twice).
        sv, vt = _svd_given_up(_rows_fortran(G, named))[1:]
        span = vt[sv > 1e-9 * sv[0]].T if len(sv) and sv[0] > 0 else np.zeros((d, 0))   # the row space of Gz
        del vt
        if not span.shape[1]:
            out = np.zeros(k)
            out[named] = w
            return out
        Gz = G[named]
        scaled = Gz @ span
        del Gz
        scaled *= w[:, None]
        scaled_f = np.asfortranarray(scaled)
        del scaled
        q, s2, v2 = _svd_given_up(scaled_f)
        del scaled_f
        q = np.ascontiguousarray(q)                           # row-major, as it always was in the products below
        Gz = G[named]
        new = w.copy()
        for _ in range(3):
            new = new - w * (q @ ((v2 @ (span.T @ (Gz.T @ new))) / s2))
        out = np.zeros(k)
        out[named] = new / new.min() if 0 < new.min() < 1 else new
        return out

    def check_x(x):
        on, off = _exact_sums([(Bf, x)]), _exact_sums([(Bn, x)])
        in_o = off >= 1 - MAX_SLACK
        # what a certificate y' gets to work with: the negative Bx off Ext and |Bx| on Ext
        error = float(np.abs(on).sum() - off[off < 0].sum())
        return dict(eq_residual=float(np.abs(on).max()) if len(on) else 0.0, error=error,
                    most_negative_bx=float(min(0.0, off.min())) if k else 0.0,
                    largest_x=float(np.abs(x).max()) if m else 0.0, in_o=in_o,
                    between=int(((off > MAX_SLACK) & ~in_o).sum()), bx=off)

    def settled(x, c):
        """The part of x across {x : Bx = 0 on Ext, on Z_lo and wherever x has
        Bx < 0}, scaled up (by at most 2) to Bx >= 1 on the colourings x named
        if they are all still at 1/2 or more; with its check, and how many of
        the colourings x named it no longer names. An exact witness is 0 on Z
        and nowhere negative, so it is its own part there; the dual vector of
        a capped programme is negative where the cap holds y down, and what
        it names because of that is lost here."""
        rows = in_z | (c["bx"] < 0)
        if not rows.any() or not d:
            return x, c, 0
        sv, vt = _svd_given_up(_rows_fortran(G, rows))[1:]
        span = vt[sv > ZERO * g_size].T                       # the rows of G on Z are often 0 but for rounding
        del vt
        coords = N.T @ x
        moved = N @ (coords - span @ (span.T @ coords))
        low = float((Bn @ moved)[c["in_o"]].min()) if c["in_o"].any() else 1.0
        if 0.5 <= low < 1:
            moved = moved / low
        c2 = check_x(moved)
        return moved, c2, int((c["in_o"] & ~c2["in_o"]).sum())

    def zero_on_z(c):                                         # Bx on Z_lo: how large, and is that 0
        if not in_z.any():
            return 0.0, True
        on = c["bx"][in_z]
        return float(on.max()), bool(on.max() <= min(MAX_SLACK, ZERO * c["largest_x"]))

    def y_ok(c):
        return (c["eq_residual"] <= min(MAX_SLACK, ZERO * max(1.0, c["largest_y"]))
                and c["most_negative_y"] >= -MAX_SLACK and c["between"] == 0)

    def x_ok(c):
        return c["eq_residual"] <= MAX_SLACK and c["most_negative_bx"] >= -MAX_SLACK

    def y_text(c):
        return (f"{int(c['in_z'].sum())} at 1 or more, {c['between']} between, residual {c['eq_residual']:.1e}, "
                f"least {c['most_negative_y']:.1e}, largest {c['largest_y']:.1e}")

    def x_text(c):
        return (f"{int(c['in_o'].sum())} at 1 or more, {c['between']} between, residual on Ext {c['eq_residual']:.1e}, "
                f"least Bx {c['most_negative_bx']:.1e}, largest {c['largest_x']:.1e}")

    def ipm_text(r):
        return (f"{r['status']}, {r['iterations']} it, {r['seconds']:.0f}s, pinf {r['pinf']:.1e} dinf {r['dinf']:.1e} "
                f"gap {r['gap']:.1e}")

    in_z, in_o = np.zeros(k, dtype=bool), np.zeros(k, dtype=bool)
    Y, X, now = np.zeros(k), None, cap
    x_z = np.zeros(k, dtype=bool)                             # the Z_lo that X was made 0 on
    for rnd in range(rounds):
        und, known = np.flatnonzero(~in_z & ~in_o), np.flatnonzero(in_z)
        if not len(und):
            break
        u = len(und)
        if d:
            r = _dense_ipm(G, np.concatenate([und, und, known]),
                           np.concatenate([-np.ones(u), np.zeros(u + len(known))]),
                           np.concatenate([np.ones(u), np.full(u + len(known), now)]), tol=tol, maxit=maxit,
                           limit=limit or 3000, product_rows=product_rows)
        else:                                                 # no equation at all: every y will do
            r = dict(v=np.concatenate([np.ones(u), np.zeros(u + len(known))]), lam=np.zeros(0),
                     status="no solve (the null space is 0)", iterations=0, seconds=0.0, pinf=0.0, dinf=0.0, gap=0.0)
        y = np.zeros(k)
        y[und] = r["v"][:u] + r["v"][u:2 * u]
        y[known] = r["v"][2 * u:]
        x = -(N @ r["lam"])
        note(f"round {rnd + 1}: cap {now:g}, {u} undecided, ipm {ipm_text(r)}")
        before = int(in_z.sum()), int(in_o.sum())
        cy = check_y(Y + y)
        note(f"y: {y_text(cy)}: " + ("used" if y_ok(cy) else "not used"))
        if y_ok(cy):
            Y, in_z = Y + y, cy["in_z"].copy()
        elif cy["in_z"].any() and d:
            named = np.flatnonzero(cy["in_z"])
            cp = check_y(polished(Y + y, named))
            good = y_ok(cp) and bool(cp["in_z"][in_z].all()) and bool(cp["in_z"].any())
            note(f"y moved onto G^T y = 0 on those {len(named)}, 0 elsewhere: {y_text(cp)}: "
                 + ("used" if good else "names nothing: not used" if not cp["in_z"].any() else "not used"))
            if good:
                Y, in_z = cp["y"], cp["in_z"].copy()
        if X is None or not in_o.any():
            x_try = x
        else:
            new, old = Bn @ x, Bn @ X
            x_try = (1.0 + max(0.0, float((-new[in_o] / old[in_o]).max()))) * X + x
        cx = check_x(x_try)
        good = x_ok(cx) and bool(np.isfinite(x_try).all()) and bool(cx["in_o"][in_o].all())
        note(f"x: {x_text(cx)}: " + ("passes" if good else "not used"))
        lost = 0
        if good:                                              # only its part that is 0 on Z_lo and nowhere negative
            x_try, cx, lost = settled(x_try, cx)
            on_z, zero = zero_on_z(cx)
            good = x_ok(cx) and bool(cx["in_o"][in_o].all()) and zero
            note(f"x made 0 on Z_lo and where it was negative: {x_text(cx)}, on Z_lo up to {on_z:.1e}, "
                 f"{lost} of those it named lost: " + ("used" if good else "not used"))
        if good:
            X, in_o, x_z = x_try, cx["in_o"].copy(), in_z.copy()
        if (in_z & in_o).any():                               # both vectors passed their checks: keep both, stop
            note(f"CONTRADICTION: {int((in_z & in_o).sum())} colourings in both sets")
            break
        progress = (int(in_z.sum()), int(in_o.sum())) != before
        # an x that fails, or that named colourings only through its negative part, means the cap was in the way
        now = cap if progress and good and not lost else now * 100
        if now > 1e9:
            note("cap above 1e9: stopped")
            break
    cy = check_y(Y)
    cx = check_x(X if X is not None else np.zeros(m))
    overlap = int((in_z & in_o).sum())
    if X is not None and d and not overlap and (in_z & ~x_z).any():
        # Z_lo grew after the witness was last used: make the witness 0 on all of it and check that.
        moved, c2, lost = settled(X, cx)
        on_z, zero = zero_on_z(c2)
        good = x_ok(c2) and not lost and bool(c2["in_o"][in_o].all()) and zero
        note(f"x made 0 on the final Z_lo: {x_text(c2)}, on Z_lo up to {on_z:.1e}, {lost} of those it named lost: "
             + ("used" if good else "not used"))
        if good:
            X, cx, in_o, x_z = moved, c2, c2["in_o"].copy(), in_z.copy()
    on_z, zero = zero_on_z(cx)
    slack = float(max(Y[~in_z].max() if (~in_z).any() else 0.0, (1 - Y[in_z]).max() if in_z.any() else 0.0, 0.0))
    decided = bool(not (~in_z & ~in_o).any() and not overlap and y_ok(cy) and x_ok(cx) and slack <= MAX_SLACK
                   and (cy["in_z"] == in_z).all() and (cx["in_o"] == in_o).all()
                   and (zero or not in_o.any()) and not (in_z & ~x_z & bool(in_o.any())).any())
    # the scale rule: each vector's errors must be too small for a vector as large as the other one to use
    scale = bool(cx["error"] * cy["largest_y"] < 1 and cy["error"] * cx["largest_x"] < 1)
    complete = decided and scale
    note(f"O_lo holds against certificates with entries up to {_holds_to(cx['error']):.1e} (largest y here "
         f"{cy['largest_y']:.1e}), Z_lo against witnesses with entries up to {_holds_to(cy['error']):.1e} (largest x "
         f"here {cx['largest_x']:.1e})" + ("" if scale else ": too little, the scale rule fails"))
    note(f"end: Z_lo {int(in_z.sum())}, O_lo {int(in_o.sum())}, in both {overlap}, undecided "
         f"{int((~in_z & ~in_o).sum())}, Bx on Z_lo up to {on_z:.1e}: "
         + ("complete" if complete else "CONTRADICTION" if overlap else "not complete, lower bounds only"))
    full_y, z_all, o_all = np.zeros(len(ext)), np.zeros(len(ext), dtype=bool), np.zeros(len(ext), dtype=bool)
    full_y[non], full_y[fr] = Y, cy["on_ext"]
    z_all[non[in_z]] = True
    o_all[non[in_o]] = True
    return dict(in_z=z_all, in_o=o_all, y=full_y, x=X if X is not None else np.zeros(m), complete=complete,
                overlap=overlap, slack=slack, y_eq_residual=cy["eq_residual"], largest_y=cy["largest_y"],
                most_negative_y=cy["most_negative_y"], x_eq_residual=cx["eq_residual"],
                most_negative_bx=cx["most_negative_bx"], largest_x=cx["largest_x"], largest_bx_on_z=on_z,
                x_error=cx["error"], y_error=cy["error"],
                text="; ".join(said),
                seconds=time.time() - t0)


def prepare(ring: int) -> None:
    """Build what `other RING ... check=dense` and src.stage3_exact_z read for
    one ring size, under the names they read, where it is missing:
    .cache/kempe_r{RING}.npz (the Kempe orbits, `kempe_orbits`) and
    .cache/rounds_r{RING}.npz (`rounds_for_ring` of src.stage3_grouping: per
    configuration, the round in which each colouring is removed, 0 = it
    extends). The extending colourings are computed here with
    `extendable_ids`, the exact search the checker uses, and not read from
    .cache/sets_r{RING}.npz, which only `python -m src.stage2_closure` writes
    (for all ring sizes at once, together with a tracked results file). No
    file in results/ is written, and a file that is there is left alone."""
    from .reducibility import extendable_ids, kempe_orbits
    from .stage3_grouping import rounds_for_ring
    t0 = time.time()
    CACHE.mkdir(exist_ok=True)
    rounds = CACHE / f"rounds_r{ring}.npz"
    cfgs = [c for c in parse() if c.r == ring]
    if not cfgs:
        raise SystemExit(f"no configuration of ring size {ring}")
    if rounds.exists():
        print(f"{rounds} is there: left as it is", flush=True)
    else:
        there = (CACHE / f"kempe_r{ring}.npz").exists()
        kempe_orbits(ring)
        print(f"Kempe orbits of ring size {ring}: " + ("were there" if there else "built") + f" ({time.time() - t0:.0f}s)",
              flush=True)
        sets = {f"ext{c.index}": np.array(extendable_ids(c.n, c.r, c.adj), dtype=np.int32) for c in cfgs}
        print(f"extending colourings of {len(cfgs)} configurations computed ({time.time() - t0:.0f}s)", flush=True)
        rounds_for_ring(ring, sets)
        print(f"wrote {rounds} ({time.time() - t0:.0f}s)", flush=True)
    with np.load(rounds) as saved:
        missing = [c.index for c in cfgs if str(c.index) not in saved.files]
        sizes = sorted((int((saved[str(c.index)] == 0).sum()), c.index) for c in cfgs if c.index not in missing)
    if missing:
        raise SystemExit(f"{rounds} has no entry for {missing}: delete it and run again")
    print(f"ring size {ring}: {len(cfgs)} configurations; extending colourings from {sizes[0][0]} (configuration "
          f"{sizes[0][1]}) to {sizes[-1][0]} (configuration {sizes[-1][1]})", flush=True)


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


def _other_kept(keep: Path, Z, mark: str):
    """The answer of `other` stored in `keep`, or None if a run has to solve
    again: a stored answer is used only if it was compared with the same Z and
    has the residuals of its vector x (answers stored before those were
    recorded are solved again)."""
    if not keep.exists():
        return None
    try:
        row = json.loads(keep.read_text())
    except ValueError:
        return None
    if (row.get("agree") in ("yes", "NO", "incomplete (box)") and row.get("forced_zero") == int(Z.sum())
            and row.get("z_mark") == mark and "eq_residual" in row
            and float(row.get("solver_slack") or 0) <= MAX_SLACK):
        return row
    return None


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
    row = _other_kept(keep, Z, mark)
    if row is not None:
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


def _one_blas_thread() -> bool:
    """Keep the linear algebra of this process on one thread, for when several
    worker processes run side by side. Needs the package threadpoolctl; returns
    False where it is missing (then set OMP_NUM_THREADS=1 before starting)."""
    try:
        from threadpoolctl import threadpool_limits
    except ImportError:
        return False
    import scipy.linalg                                       # scipy brings a library of its own: the limit is
    threadpool_limits(limits=1)                               # set on the libraries loaded at this moment
    return True


def _dense_workers(ring: int, workers) -> int:
    """How many dense workers to start: the number asked for, or (None, 0) as
    many as there are cores and, from ring size 12 on, as fit in the
    machine's memory at the figure of `DENSE_GB` for the ring size (2.5 GB
    each at ring size 12, 12 GB at ring size 13), where the memory can be
    read (os.sysconf, Unix). Above ring size 13 nothing was measured: one
    worker. Where the memory cannot be read (Windows): as many as there are
    cores up to ring size 12, one from ring size 13 on."""
    fit = os.cpu_count() or 1
    if ring >= 12:
        each = DENSE_GB.get(ring)
        try:
            memory = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
        except (AttributeError, ValueError, OSError):         # Windows: the memory is not known here
            memory = None
        if each is None or (memory is None and ring > 12):
            fit = 1
        elif memory is not None:
            fit = max(1, min(fit, int(memory / (each * 1e9))))
        if workers and workers > fit:
            print(f"note: {workers} dense workers asked for; about {fit} fit this machine ("
                  + (f"{each:g} GB each" if each is not None else "memory per worker never measured at this ring size")
                  + ", one core each)", flush=True)
    return workers or fit


def _threads_note(workers: int) -> None:
    if workers > 1 and not _one_blas_thread() and not os.environ.get("OMP_NUM_THREADS"):
        print("note: threadpoolctl is not installed and OMP_NUM_THREADS is not set; with several workers each "
              "dense solve may use every core (set OMP_NUM_THREADS=1)", flush=True)


def _dense_answer(r: int, index: int, B, ext, cap, limit=None, maxit=None, retry_error: bool = False) -> dict:
    """`two_sided` for one configuration, kept in .cache/outside_zero_r{r}/:
    {index}.dense.npz (y, x, in_z, in_o) with the rest of the answer in
    {index}.dense.json if it is complete and in {index}.dense.failed.json if it
    is not (lower bounds, or no answer at all). A complete answer is reused
    whatever the cap; one on record as failed is reused for the same cap, the
    same time limit and the same iteration limit (`maxit`, default 200; a
    file that names none was made with 200) and solved again otherwise (or
    after the file is deleted). With `retry_error` a failure on record that is
    an error of the solve (not an answer that is not complete) is solved
    again as well, and listed under `earlier`. The failures before the answer in the file stay in it, under
    `earlier` (cap, limit, seconds and how each ended), in a complete answer
    too. An answer stored before `x_error` existed is solved again. Running
    out of memory is not a property of the configuration: it is returned and
    not stored.

    Returns the dict of `two_sided` (with `cap`, `limit`, `earlier`; `cached`
    if it was read from disk), or dict(complete=False, error=...) if the solve
    raised an error."""
    keep = CACHE / f"outside_zero_r{r}" / f"{index}.dense.json"
    gave_up, vectors = keep.with_name(f"{index}.dense.failed.json"), keep.with_name(f"{index}.dense.npz")
    limit, maxit = limit or 3000, maxit or IPM_ITERATIONS
    earlier = []
    for path in (keep, gave_up):
        if not path.exists():
            continue
        try:
            ans = json.loads(path.read_text())
            if "error" not in ans and "x_error" not in ans:
                continue                                      # from before the error sums were measured
            if path == gave_up:
                earlier = list(ans.get("earlier", []))
                if ((ans.get("cap"), ans.get("limit", 3000), ans.get("maxit", IPM_ITERATIONS)) != (cap, limit, maxit)
                        or (retry_error and "error" in ans)):
                    how = ans.get("error") or str(ans.get("text", "")).split("; ")[-1]
                    earlier.append(dict(cap=ans.get("cap"), limit=ans.get("limit", 3000),
                                        seconds=round(float(ans.get("seconds", 0))), ended=how))
                    if ans.get("maxit", IPM_ITERATIONS) != IPM_ITERATIONS:
                        earlier[-1]["maxit"] = ans["maxit"]
                    continue
            if "error" not in ans:
                with np.load(vectors) as saved:
                    if not bool(saved["complete"]) == ans["complete"] == (path == keep):
                        continue                              # the two files are not of the same answer
                    ans.update({name: saved[name] for name in ("y", "x", "in_z", "in_o")})
            return dict(ans, cached=True)
        except Exception:                                     # a broken or missing file counts as no file
            pass
    t0 = time.time()
    try:
        ans = two_sided(B, ext, cap=cap, limit=limit, maxit=maxit)
    except MemoryError as e:                                  # says nothing about the configuration: not stored
        return dict(complete=False, error=f"MemoryError: {e}", seconds=time.time() - t0, cap=cap, limit=limit,
                    earlier=earlier, **({} if maxit == IPM_ITERATIONS else dict(maxit=maxit)))
    except (ArithmeticError, ValueError) as e:                # numpy's LinAlgError is a ValueError
        ans = dict(complete=False, error=f"{type(e).__name__}: {e}", seconds=time.time() - t0)
    ans.update(cap=cap, limit=limit, earlier=earlier)
    if maxit != IPM_ITERATIONS:                               # the default is not written: files as they always were
        ans["maxit"] = maxit
    keep.parent.mkdir(exist_ok=True)
    arrays = ("y", "x", "in_z", "in_o")
    if "error" not in ans:
        def write(tmp):
            with tmp.open("wb") as f:
                np.savez_compressed(f, complete=ans["complete"], **{name: ans[name] for name in arrays})
        _replace(vectors, write)
    rest = {name: v for name, v in ans.items() if name not in arrays}
    if ans["complete"]:
        _replace(keep, lambda tmp: tmp.write_text(json.dumps(rest)))
        gave_up.unlink(missing_ok=True)
    else:
        _replace(gave_up, lambda tmp: tmp.write_text(json.dumps(rest)))
        keep.unlink(missing_ok=True)
    return ans


def _dense_attempt(ans) -> str:
    """Which dense attempt an answer is, with the failed ones before it."""
    def its(e):                                               # named only if it is not the default
        return f", at most {e['maxit']} iterations" if e.get("maxit", IPM_ITERATIONS) != IPM_ITERATIONS else ""
    before = "".join(f"dense ipm cap {e['cap']:g}, limit {e['limit']} s{its(e)}, {e['seconds']}s: {e['ended']}; then "
                     for e in ans.get("earlier", []))
    return before + f"dense ipm cap {ans['cap']:g}{its(ans)}, two-sided"


def _stored_attempt(ring: int, index: int) -> str:
    """Which solver attempt gave the Z stored by `zero` ("" if that is not on record)."""
    try:
        with np.load(CACHE / f"forced_zero_r{ring}" / f"{index}.npz") as saved:
            return str(saved["attempt"])
    except Exception:
        return ""


def _dense_one(job):
    """The dense two-sided answer for one configuration, compared with the Z
    stored by `zero` if there is one. The comparison is made again on every
    run; the answer itself comes from the cache of `_dense_answer`."""
    index, cap, limit, single, maxit = (*job, None)[:5]
    if single:
        _one_blas_thread()
    t0 = time.time()
    c = parse()[index - 1]
    B = relation_matrix(c.r)
    ext = np.load(CACHE / f"rounds_r{c.r}.npz")[str(index)] == 0
    Z = _stored_z(c.r, index)
    row = dict(index=index, ring=c.r, nonextending=int((~ext).sum()), forced_zero="" if Z is None else int(Z.sum()),
               outside="", in_both="", in_neither="", solver_slack="", attempt="", eq_residual="",
               most_negative_bx="", largest_x="", check="dense", asked="", complete="", zero_here="",
               zero_only_here="", y_eq_residual="", largest_y="", most_negative_y="", x_holds_to="",
               y_holds_to="",
               z_mark="" if Z is None else hashlib.sha1(np.packbits(Z).tobytes()).hexdigest()[:16])
    ans = _dense_answer(c.r, index, B, ext, cap, limit, maxit)
    row["seconds"] = round(ans["seconds"])
    if "error" in ans:
        row.update(agree="no answer: " + ans["error"], attempt=_dense_attempt(ans))
        return row
    in_z, in_o = ans["in_z"], ans["in_o"]
    row.update(outside=int(in_o.sum()), zero_here=int(in_z.sum()), complete="yes" if ans["complete"] else "no",
               solver_slack=f"{ans['slack']:.1e}", attempt=_dense_attempt(ans) + ": " + ans["text"],
               eq_residual=f"{ans['x_eq_residual']:.1e}", most_negative_bx=f"{ans['most_negative_bx']:.1e}",
               largest_x=f"{ans['largest_x']:.3g}", y_eq_residual=f"{ans['y_eq_residual']:.1e}",
               largest_y=f"{ans['largest_y']:.3g}", most_negative_y=f"{ans['most_negative_y']:.1e}",
               x_holds_to=f"{_holds_to(ans['x_error']):.1e}", y_holds_to=f"{_holds_to(ans['y_error']):.1e}")
    if ans["overlap"]:
        row["agree"] = "NO (the dense answer contradicts itself)"
    elif Z is None:
        row["agree"] = "no stored answer"
    else:
        both, here = int((Z & in_o).sum()), int((in_z & ~Z).sum())
        row.update(in_both=both, in_neither=int((~ext & ~Z & ~in_o).sum()), zero_only_here=here)
        if both or here:
            row["agree"] = "NO"
        elif _stored_attempt(c.r, index).startswith("dense"):
            row["agree"] = "no second opinion: the stored answer is the dense one"
        else:                                                 # complete and no contradiction: the same two sets
            row["agree"] = "yes" if ans["complete"] else "incomplete (lower bounds)"
    return row


def other(ring: int, workers=None, only=(), limit=None, attempts=None, check="all", box=1e4, cap=1e4,
          maxit=None) -> None:
    """Second opinion on the sets Z stored by `zero`: solve the opposite programme
    and require that the two answers split the non-extending colourings exactly.
    Configurations without a stored Z are skipped and listed. With a list of
    configurations the rows of the others stay in the file.

    With `check` = "merges" the weaker second opinion of `_merges_one` instead:
    it confirms a verdict "no safe merge has a certificate", not the set Z.

    With `check` = "dense" the two-sided answer of `two_sided` (first cap
    `cap`) is computed for every configuration, stored Z or not, and compared
    with the stored Z where there is one. `maxit`: the iteration limit of one
    interior-point solve (default 200).

    The csv has one row per configuration and kind of check; a run replaces
    rows of its own kind only. `workers`: 10 if not given; for the dense check
    see `_dense_workers`."""
    t0 = time.time()
    indices = _chosen(ring, only)
    path = RES / f"stage3_merge_survey_r{ring}_other.csv"
    order = ["index", "ring", "nonextending", "forced_zero", "outside", "in_both", "in_neither", "agree",
             "solver_slack", "seconds", "attempt", "z_mark", "eq_residual", "most_negative_bx", "largest_x",
             "check", "asked"]
    if check == "dense":
        todo = sum(1 for i in indices if not (CACHE / f"outside_zero_r{ring}" / f"{i}.dense.json").exists())
        workers = max(1, min(_dense_workers(ring, workers), todo))
        _threads_note(workers)
        rows = []
        if not (CACHE / f"rounds_r{ring}.npz").exists():
            raise SystemExit(f".cache/rounds_r{ring}.npz is missing: run `python -m src.stage3_merge_survey prepare {ring}` first")
        with Pool(workers) as pool:                           # each worker holds about 2.3 GB at ring size 12
            for row in pool.imap_unordered(_dense_one, [(i, cap, limit, workers > 1, maxit) for i in indices],
                                           chunksize=1):
                rows.append(row)
                print(f"configuration {row['index']:>3}: dense Z_lo {str(row['zero_here']):>5}, O_lo "
                      f"{str(row['outside']):>5}, of {row['nonextending']:>5}, complete: {row['complete'] or '-'}; "
                      f"stored Z: {str(row['forced_zero']) or 'none':>5}; agree: {row['agree']}, "
                      f"{row['seconds']}s", flush=True)
        order += ["complete", "zero_here", "zero_only_here", "y_eq_residual", "largest_y", "most_negative_y",
                  "x_holds_to", "y_holds_to"]
        rows = [{k: d.get(k, "") for k in order} for d in rows]
        with _locked(ring):
            _write_rows(path, rows, keep_others=True, kind="dense")
        count = {}
        for d in rows:
            count.setdefault(d["agree"].split(":")[0], []).append(d["index"])
        print(f"ring size {ring}, dense two-sided check of {len(rows)} configurations: "
              + "; ".join(f"{word}: {len(which)}" + (f" {sorted(which)}" if word != "yes" else "")
                          for word, which in sorted(count.items()))
              + f"; complete answers: {sum(1 for d in rows if d['complete'] == 'yes')}. total time {time.time() - t0:.0f}s")
        return
    workers = workers or 10
    skipped = [i for i in indices if _stored_z(ring, i) is None]
    indices = [i for i in indices if i not in skipped]
    if skipped:
        print(f"no stored Z (run `zero` first), skipped: {skipped}", flush=True)
    if not indices:
        if only and path.exists():                            # their old rows were about a Z that is gone
            with _locked(ring):
                _write_rows(path, [], keep_others=True, drop=skipped, kind=check)
        raise SystemExit("nothing to do")
    rows = []
    kind = "" if check == "all" else ".merges"
    if check == "all":                                        # a stored answer that will be solved again counts as work
        todo = 0
        for i in indices:
            Z = _stored_z(ring, i)
            mark = hashlib.sha1(np.packbits(Z).tobytes()).hexdigest()[:16]
            todo += _other_kept(CACHE / f"outside_zero_r{ring}" / f"{i}.json", Z, mark) is None
    else:
        todo = sum(1 for i in indices if not (CACHE / f"outside_zero_r{ring}" / f"{i}{kind}.json").exists())
    with Pool(max(1, min(workers, todo))) as pool:           # each worker holds about 1 GB at ring size 11
        jobs = ([(i, limit, attempts) for i in indices] if check == "all"
                else [(i, limit, attempts, box) for i in indices])
        for row in pool.imap_unordered(_other_one if check == "all" else _merges_one, jobs, chunksize=1):
            rows.append(row)
            print(f"configuration {row['index']:>3}: Z has {row['forced_zero']:>5}, outside {str(row['outside']):>5}, "
                  f"of {row.get('asked') or row['nonextending']:>5}; agree: {row['agree']}, slack {row['solver_slack']}, "
                  f"{row['seconds']}s", flush=True)
    rows = [{k: d.get(k, "") for k in order} for d in rows]
    with _locked(ring):                                       # the weaker check never removes rows of other configurations
        _write_rows(path, rows, keep_others=bool(only) or check != "all", drop=skipped, kind=check)
    bad = [d["index"] for d in rows if d["agree"] == "NO"]
    failed = [d["index"] for d in rows if d["agree"] not in ("yes", "NO")]
    print(f"ring size {ring}: the two programmes agree for {len(rows) - len(bad) - len(failed)} of {len(rows)} "
          f"configurations" + (f"; DISAGREE for {bad}" if bad else "")
          + (f"; no complete answer from the solver for {failed}" if failed else "")
          + f". total time {time.time() - t0:.0f}s")


def _zero_one(job):
    index, sizes, limit, attempts, method, cap, single = (*job, None, None, "highs", 1e4, False)[:7]
    if single and method == "dense":
        _one_blas_thread()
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
    said = json.loads(gave_up.read_text()) if Z is None and gave_up.exists() else {}
    if Z is None and method == "dense":
        # the forced-zero set from `two_sided`, accepted only if its answer is complete; `_dense_answer`
        # knows what is on record (a complete answer, or a failure with this cap and limit) and solves otherwise
        ans = _dense_answer(r, index, B, ext, cap, limit)
        t_lp = ans["seconds"]
        keep.parent.mkdir(exist_ok=True)
        if ans["complete"]:
            Z, slack = ans["in_z"], ans["slack"]
            info = dict(attempt=_dense_attempt(ans), eq_residual=ans["y_eq_residual"], largest_y=ans["largest_y"],
                        most_negative_y=ans["most_negative_y"], y=ans["y"])

            def write(tmp):
                with tmp.open("wb") as f:
                    np.savez_compressed(f, Z=Z, slack=slack, seconds=t_lp, x=ans["x"], outside=ans["in_o"],
                                        x_eq_residual=ans["x_eq_residual"], most_negative_bx=ans["most_negative_bx"],
                                        largest_x=ans["largest_x"], x_error=ans["x_error"], y_error=ans["y_error"],
                                        **info)
            _replace(keep, write)
            gave_up.unlink(missing_ok=True)
        else:                                                 # on record with what was tried before it
            what = ans.get("error") or (f"not complete, lower bounds only: {int(ans['in_z'].sum())} in Z, "
                                        f"{int(ans['in_o'].sum())} outside, of {int((~ext).sum())}"
                                        + (f"; {ans['overlap']} IN BOTH" if ans["overlap"] else ""))
            # the dense attempts on record are all in `_dense_attempt`: the old dense part of the message goes
            before = [part for part in str(said.get("message", "")).split("; then ") if part and "dense ipm" not in part]
            memory = str(ans.get("error", "")).startswith("MemoryError")
            slack = "; then ".join(before + [f"{_dense_attempt(ans)}: {what}" + ("" if memory else
                                             f" (see .cache/outside_zero_r{r}/{index}.dense.failed.json)")])
            t_lp = round(float(said.get("seconds", 0)) + (0 if ans.get("cached") and "dense_cap" in said else t_lp))
            if not memory:                                    # out of memory: this run's row says so, nothing is kept
                _replace(gave_up, lambda tmp: tmp.write_text(json.dumps(dict(message=slack, seconds=t_lp,
                                                                             dense_cap=cap))))
    elif Z is None and said:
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


def zero(ring: int, sizes: int = 24, workers: int = 0, only=(), limit=None, attempts=None, method="highs",
         cap=1e4) -> None:
    """One forced-zero programme per configuration; see the module's docstring.
    With `method` = "dense" a configuration without a stored answer gets its
    set from `two_sided` (first cap `cap`), accepted only if that is complete."""
    t0 = time.time()
    indices = _chosen(ring, only)
    rows, detail, sets = [], {}, {}
    if method == "dense":
        workers = _dense_workers(ring, workers)
    several = (workers or os.cpu_count() or 1) > 1 and len(indices) > 1
    if method == "dense":
        _threads_note(2 if several else 1)
    with Pool(workers or None) as pool:
        for row, d, Z in pool.imap_unordered(_zero_one, [(i, sizes, limit, attempts, method, cap, several)
                                                         for i in indices], chunksize=1):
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
    if mode == "prepare":
        prepare(ring)
    elif mode == "survey":
        survey(ring, sys.argv[3] if len(sys.argv) > 3 else "")
    elif mode in ("zero", "other"):
        extra = {}
        for name in ("limit", "attempts", "maxit"):           # limit=SECONDS attempts=N maxit=N, anywhere on the line
            given = [v[len(name) + 1:] for v in sys.argv if v.startswith(name + "=")]
            if len(given) > 1 or any(not v.isdigit() or int(v) < 1 for v in given):
                raise SystemExit(f"{name}=N must be given once, with N >= 1")
            if given:
                extra[name] = int(given[0])
            sys.argv = [v for v in sys.argv if not v.startswith(name + "=")]
        n = 5 if mode == "zero" else 4                        # configurations come after sizes and workers
        named = ("check=", "box=", "method=", "cap=")
        plain = [v for v in sys.argv if not v.startswith(named)]
        head, only = [int(v) for v in plain[3:n]], [int(v) for v in plain[n:]]
        ours, cores = {c.index for c in parse() if c.r == ring}, os.cpu_count() or 1
        if head and head[-1] in ours and (head[-1] > cores or (mode == "zero" and len(head) == 1)):
            raise SystemExit(f"{head[-1]} is a configuration of ring size {ring}: in the wrong place? "
                             "(zero RING sizes workers configurations ..., other RING workers configurations ...; "
                             "`zero RING sizes 0` runs the whole ring on all cores)")
        # other: check=merges box=N (the weaker second opinion), check=dense cap=N; zero: method=dense cap=N
        allowed = dict(check=("merges", "dense"), box=None, cap=None) if mode == "other" else dict(method=("dense",), cap=None)
        for v in [v for v in sys.argv if v.startswith(named)]:
            name, value = v.split("=", 1)
            if name not in allowed or name in extra:
                raise SystemExit(f"{name}= does not belong to `{mode}`, or is given twice")
            if allowed[name] is not None and value not in allowed[name]:
                raise SystemExit(f"{name}= must be one of: {', '.join(allowed[name])}")
            try:
                extra[name] = value if allowed[name] is not None else float(value)
            except ValueError:
                raise SystemExit(f"{name}=N needs a number")
            if name in ("box", "cap") and not 0 < extra[name] < float("inf"):
                raise SystemExit(f"{name}=N needs a positive number")
        if "maxit" in extra and mode != "other":
            raise SystemExit("maxit=N belongs to `other ... check=dense`")
        needs = dict(box=("check", "merges"), cap=("check", "dense") if mode == "other" else ("method", "dense"),
                     maxit=("check", "dense"))
        for name, (key, value) in needs.items():              # an option that would do nothing: say so, do not run
            if name in extra and extra.get(key) != value:
                raise SystemExit(f"{name}=N has a meaning only with {key}={value}")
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
