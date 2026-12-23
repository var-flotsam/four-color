"""Finish a dense answer that stopped with colourings undecided, in two layers.

    python -m src.stage3_layered RING CONFIG
    python -m src.stage3_exact_z RING 1 CONFIG redo=failed     (the exact verdict)

The dense two-sided solve (.cache/outside_zero_r{RING}/{CONFIG}.dense.npz) can
end with three sets: Z_0 (certificate y1 found), O (witness x found) and U
(undecided), because one certificate for Z_0 and U together needs entries too
large for its tolerances. This module looks for that certificate as

    y = c * y1 + y2,

where y2 may be negative on Z_0, since a multiple c of y1 >= 1 makes up for
it. y2 has to satisfy B^T y2 = 0, be 0 on O and be >= 1 on U; on Ext and Z_0
it is free. Let M be the rows of B on Ext and Z_0 and Q a basis of the kernel
of M. Such a y2 with the values lam on U exists exactly if
B_U^T lam lies in the row space of M, that is if

    (B_U Q)^T lam = 0,   lam >= 1:

a linear programme with one variable per undecided colouring and at most dim
ker M equations, however large Z_0 is. The rest of y2 is the shortest solution
of M^T v = -B_U^T lam.

All of this is floating point and a PROPOSAL: the dense answer is replaced by
one with Z_0 and U together (the old one is kept as
{CONFIG}.dense.before_layers.npz), marked as layered and not complete. Whether
Z is that set is for src/check_exact_z.py to say, through the second command.
If the programme has no solution nothing is written; that is a floating-point
verdict that not all of U is in Z, and says nothing about a part of U.

Memory at ring 13: two dense square matrices with one row per partition
(11,298), so a few GB. First used for configuration 218:
notes/cloud-witness-ring13.md.
"""
from __future__ import annotations

import os
import shutil
import sys
import time

import numpy as np

from .check_exact_z import extending
from .counting import relation_matrix
from .reducibility import CACHE

CUT = 1e-13         # eigenvalues of M^T M below CUT times the largest count as 0
GAP = 1e3           # and the next one must be this many times larger than the largest of those
ZERO = 1e-8         # singular values of B_U Q below this count as 0


def layered(ring: int, y1, in_z, in_o, ext, say=print):
    """(y, facts): the layered floating-point certificate for everything
    outside Ext and O, or (None, facts) if the programme has no solution."""
    from scipy.linalg import eigh
    from scipy.optimize import linprog
    B = relation_matrix(ring)
    u = ~ext & ~in_z & ~in_o
    known = ext | in_z
    facts = dict(z0=int(in_z.sum()), outside=int(in_o.sum()), undecided=int(u.sum()))
    H = np.zeros((B.shape[1], B.shape[1]))
    rows = np.flatnonzero(known)
    for c in range(0, len(rows), 4096):                       # M^T M in pieces; whole numbers, so exact
        T = B[rows[c:c + 4096]].astype(float)
        H += T.T @ T
    w, V = eigh(H, overwrite_a=True, driver="evd")
    del H
    k = int((w < CUT * w[-1]).sum())
    facts.update(kernel=k, largest_zero=float(np.abs(w[:k]).max(initial=0.0)),
                 smallest_nonzero=float(w[k]) if k < len(w) else None)
    say(f"Z_0 {facts['z0']}, O {facts['outside']}, undecided {facts['undecided']}; kernel of M {k}, eigenvalues "
        f"up to {facts['largest_zero']:.2g} taken as 0, the next is {facts['smallest_nonzero']:.3g}")
    if 0 < k < len(w) and facts["smallest_nonzero"] < GAP * facts["largest_zero"]:
        facts["status"] = "no clear gap between zero and non-zero eigenvalues"
        say(facts["status"])
        return None, facts
    BU = B[u].astype(float)
    left, s, _ = np.linalg.svd(BU @ V[:, :k], full_matrices=False)
    # Q is orthonormal and B is 0/1, so the scale is known: a cut relative to s.max() would take rounding noise for
    # equations where B_U Q = 0 (seen on ring size 8, configuration 4)
    rank = int((s > ZERO).sum())
    facts.update(largest_noise=float(s[rank:].max(initial=0.0)), smallest_equation=float(s[rank - 1]) if rank else None)
    E = left[:, :rank]                                        # the same equations, orthonormal
    res = linprog(np.ones(len(E)), A_eq=E.T if rank else None, b_eq=np.zeros(rank) if rank else None,
                  bounds=[(1, None)] * len(E), method="highs")
    facts.update(equations=rank, status=str(res.message).strip())
    say(f"programme: {len(E)} variables, {rank} equations (singular values: noise up to "
        f"{facts['largest_noise']:.2g}, smallest kept {facts['smallest_equation']}): {facts['status']}")
    if res.x is None:
        return None, facts
    lam = res.x
    v = V[:, k:] @ ((V[:, k:].T @ -(BU.T @ lam)) / w[k:])
    y2 = np.zeros(len(ext))
    y2[known] = B[known].astype(float) @ v
    y2[u] = lam
    c = max(1.0, float(((1.0 - y2[in_z]) / y1[in_z]).max(initial=1.0)))
    y = c * y1 + y2
    y[in_o] = 0.0
    facts.update(factor=c, largest_lam=float(lam.max()), least_y2=float(y2[in_z].min(initial=0.0)),
                 least_y=float(y[in_z | u].min()), largest_y=float(np.abs(y).max()),
                 residual=float(np.abs(B.T.astype(float) @ y).max()))
    say(f"y = {c:.4g} y1 + y2: at least {facts['least_y']:.4g} on Z_0 and U, largest entry {facts['largest_y']:.3g}, "
        f"residual {facts['residual']:.2g}")
    return y, facts


def main(argv) -> int:
    if len(argv) != 2:
        print(__doc__.split("\n\n")[1])
        return 1
    ring, config = int(argv[0]), int(argv[1])
    t0 = time.time()
    path = CACHE / f"outside_zero_r{ring}" / f"{config}.dense.npz"
    with np.load(path) as saved:
        old = {name: saved[name] for name in saved.files}
    ext = np.array(extending(ring, config), dtype=bool)
    in_z, in_o = old["in_z"].astype(bool), old["in_o"].astype(bool)
    if (in_z & in_o).any() or ((in_z | in_o) & ext).any():
        print("the sets of the dense answer overlap: not used")
        return 1
    if (in_z | in_o | ext).all():
        print("the dense answer leaves nothing undecided: nothing to do")
        return 0
    y, facts = layered(ring, old["y"], in_z, in_o, ext, lambda text: print(f"{time.time() - t0:6.0f}s {text}", flush=True))
    if y is None:
        print(f"no layered certificate for all undecided colourings (floating point: {facts['status']}); nothing written")
        return 1
    keep = path.with_name(f"{config}.dense.before_layers.npz")
    if not keep.exists():
        shutil.copy2(path, keep)
    old.update(y=y, in_z=~ext & ~in_o, complete=np.array(False), layered=np.array(True))
    tmp = path.with_name(f"{config}.{os.getpid()}.tmp.npz")
    np.savez_compressed(tmp, **old)
    os.replace(tmp, path)
    print(f"{time.time() - t0:6.0f}s written: a proposal, Z_0 {int(old['in_z'].sum())}; the exact step decides")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
