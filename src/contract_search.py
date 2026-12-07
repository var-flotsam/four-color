"""Search for a contract (RSST's sense, up to 4 edges) for a configuration."""
from __future__ import annotations

from itertools import combinations

from .reducibility import contract_extends, contract_problems
from .rsst_format import Config


def find_contract(c: Config, survivors, canon, max_size: int = 4):
    """Smallest set X of at most max_size non-ring edges that meets RSST's side
    conditions and such that no surviving colouring extends with X collapsed.
    Returns None if there is none. `survivors` are ids into `canon`."""
    edges = sorted({(min(i, v), max(i, v)) for i in range(1, c.n + 1) for v in c.adj[i]
                    if not (i <= c.r and v <= c.r)})
    surv = [canon[i] for i in survivors]
    # Collapsing more edges only removes colourings, so an edge set can work only if
    # it kills every survivor; order survivors so that hard ones are tried first.
    killers: dict[tuple, int] = {}
    for size in range(1, max_size + 1):
        for X in combinations(edges, size):
            if contract_problems(c.n, c.r, c.adj, list(X)):
                continue
            ok = True
            # try recently successful "witness" survivors first for fast rejection
            for idx in sorted(range(len(surv)), key=lambda j: -killers.get(j, 0))[:50]:
                if contract_extends(c.n, c.r, c.adj, list(X), surv[idx]) is not False:
                    killers[idx] = killers.get(idx, 0) + 1
                    ok = False
                    break
            if not ok:
                continue
            for idx, col in enumerate(surv):
                if contract_extends(c.n, c.r, c.adj, list(X), col) is not False:
                    killers[idx] = killers.get(idx, 0) + 1
                    ok = False
                    break
            if ok:
                return list(X)
    return None
