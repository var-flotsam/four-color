"""Parser and validator for the RSST `unavoidable.conf` file.

Format (see data/rsst/reduce.tex, section 1, and the authors' ftpinfo page):

    name
    n r a b              n = vertices of the free completion, r = ring size,
                         a = |C(K)|, b = |C'(K)|  (canonical colorings)
    k  x1 y1 ... xk yk   the contract X: k edges
    i d  nbr_1 ... nbr_d (n lines) neighbors of i in clockwise order
    coordinates          n integers, only used for drawing
    (blank line)

Vertices 1..r are the ring, in order. Vertices r+1..n are the configuration.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "rsst" / "unavoidable.conf"


@dataclass
class Config:
    index: int            # 1-based position in the file
    name: str
    n: int
    r: int
    a: int                # claimed number of extendable ring colorings
    b: int                # claimed size of the maximal consistent set C'
    contract: list[tuple[int, int]]   # edges, 1-based vertex numbers
    adj: list[list[int]]  # adj[i] = clockwise neighbors of vertex i (1-based; adj[0] unused)
    coords: list[int]


def parse(path: Path = DATA) -> list[Config]:
    blocks: list[list[str]] = []
    cur: list[str] = []
    for line in path.read_text().splitlines():
        if line.strip():
            cur.append(line)
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)

    out = []
    for idx, lines in enumerate(blocks, start=1):
        name = lines[0].strip()
        n, r, a, b = map(int, lines[1].split())
        xs = list(map(int, lines[2].split()))
        k = xs[0]
        if len(xs) != 1 + 2 * k:
            raise ValueError(f"config {idx}: bad contract line")
        contract = [(xs[1 + 2 * i], xs[2 + 2 * i]) for i in range(k)]
        adj: list[list[int]] = [[]]
        for i in range(1, n + 1):
            t = list(map(int, lines[2 + i].split()))
            if t[0] != i or t[1] != len(t) - 2:
                raise ValueError(f"config {idx}: bad adjacency line {i}")
            adj.append(t[2:])
        coords = [int(x) for ln in lines[3 + n:] for x in ln.split()]
        if len(coords) != n:
            raise ValueError(f"config {idx}: expected {n} coordinates")
        out.append(Config(idx, name, n, r, a, b, contract, adj, coords))
    return out


def validate(c: Config) -> list[str]:
    """Check conditions (1)-(7) of reduce.tex section 1, and two that are not there:

    (8) the entries of a row are different, and none is the row's own number;
    (9) the graph is connected.

    (1)-(7) alone let through a configuration with a separate torus beside it,
    and a graph with two edges between the same ends (src/test_reducibility.py
    has both). Returns a list of problems; empty means that (1)-(9) hold, and no
    more is claimed. In particular (1)-(9) do not say that every triangle in the
    configuration bounds a region: see (K3) in src/foundation.py.
    """
    n, r, adj = c.n, c.r, c.adj
    bad: list[str] = []
    d = [0] + [len(adj[i]) for i in range(1, n + 1)]

    if not (2 <= r < n):
        bad.append("(1) need 2 <= r < n")
    for i in range(1, n + 1):
        lo = 3 if i <= r else 5
        if not (lo <= d[i] <= n - 1):
            bad.append(f"(2) degree of {i} out of range")
        if any(not (1 <= v <= n) for v in adj[i]):
            bad.append(f"(3) neighbor of {i} out of range")
        if len(set(adj[i])) < d[i] or i in adj[i]:
            bad.append(f"(8) row {i} has an entry twice, or its own number")
    for i in range(1, r + 1):
        nxt = i + 1 if i < r else 1
        prv = i - 1 if i > 1 else r
        if adj[i][0] != nxt or adj[i][-1] != prv:
            bad.append(f"(4) ring vertex {i}: first/last neighbor must be next/previous ring vertex")
        if any(not (r + 1 <= v <= n) for v in adj[i][1:-1]):
            bad.append(f"(4) ring vertex {i}: middle neighbors must be interior")
    if sum(d) != 6 * n - 6 - 2 * r:
        bad.append("(5) degree sum != 6n - 6 - 2r (Euler's formula for the sphere)")
    for i in range(r + 1, n + 1):
        di = d[i]
        js = [j for j in range(di) if adj[i][j] > r and adj[i][(j + 1) % di] <= r]
        if len(js) > 2:
            bad.append(f"(6) vertex {i} meets the ring in more than two stretches")
        if len(js) == 2 and any(adj[i][(j + 2) % di] <= r for j in js):
            bad.append(f"(6) vertex {i}: two stretches must each be a single ring vertex")
    for i in range(1, n + 1):
        di = d[i]
        last = di - 1 if i <= r else di
        for j in range(last):
            k = adj[i][j]
            nxt = adj[i][(j + 1) % di]
            dk = len(adj[k])
            ok = False
            for p in range(dk):
                if adj[k][p] == nxt:
                    if p + 1 < dk:
                        ok = adj[k][p + 1] == i
                    else:
                        ok = k > r and adj[k][0] == i
                    if ok:
                        break
            if not ok:
                bad.append(f"(7) rotation mismatch at vertex {i}, position {j + 1}")
    seen, todo = {1}, [1]
    while todo:
        new = set(adj[todo.pop()]) - seen
        seen |= new
        todo += new
    if len(seen) < n:
        bad.append(f"(9) not connected: {n - len(seen)} vertices cannot be reached from 1")
    return bad


if __name__ == "__main__":
    cfgs = parse()
    problems = {c.index: validate(c) for c in cfgs}
    nbad = sum(1 for v in problems.values() if v)
    print(f"parsed {len(cfgs)} configurations; {nbad} fail validation")
    for i, v in problems.items():
        if v:
            print(i, v[:3])
