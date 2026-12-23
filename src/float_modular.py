"""Linear algebra modulo a small prime in floating point, and exact solves by
p-adic lifting: the fast path of `src/stage3_exact_z.py`.

Nothing here is trusted. `src.stage3_exact_z` uses these functions to choose
pivots and to solve exactly; every vector it writes is judged by
`src.check_exact_z`, which uses none of this.

Why floating point. The pivots of the exact rounding were found with
python-flint modulo the prime 2^61 - 1. A product modulo a 61-bit prime costs
about ten times a multiply-add of the BLAS library that numpy calls
(measured: 2.3e9 against 24e9 a second on one core). All arithmetic here is
done on float64 arrays whose entries are whole numbers: residues modulo a
prime q, kept between -q/2 and q/2. A matrix product of such arrays is exact
as long as every sum of products stays below 2^53, which `primes_for` makes
sure of by the choice of q (about 2 * sqrt(2^52 / columns), so about 2e6 for
4,000 columns and 1.3e6 for 11,000). So the results are exact results modulo
q, whatever the order in which the library adds.

What is computed.

  `rank_profile(M, q)`   the first independent rows of M modulo q, and the
        leading columns of their row space (which are the first independent
        columns of those rows): Gauss-Jordan elimination, the rows taken in
        blocks, a block reduced by one matrix product.
  `agreed_profile(M)`    the same for the two primes of `primes_for`; an
        answer only if both primes give the same rows and columns. A prime
        as small as these divides one of the leading entries met on the way
        with a probability of about (rank / q), a part in a few hundred at
        11,000 columns, and then the columns can differ from those found
        modulo 2^61 - 1. Two primes that agree make that unlikely (both
        would have to fail in the same way); if they differ the caller goes
        back to the 61-bit elimination.
  `inverse(A, q)`        the inverse of a square matrix modulo q, in one
        array of the size of the matrix.
  `Lifting(A)`           exact solutions of A v = rhs and A^T v = rhs for a
        square 0/1 matrix, by p-adic (Dixon) lifting with one inverse
        modulo q that all the solves share: v is built digit by digit in
        base q, each digit costs two products of a matrix with a vector,
        fractions are reconstructed from the digits, and the result is
        accepted only after A v = rhs has been confirmed in whole numbers
        (Python integers). A is invertible modulo q, so over the rationals,
        so the confirmed solution is the solution: the same fractions as
        `fmpz_mat.solve` gives.
"""
from __future__ import annotations

from math import gcd, isqrt

import numpy as np

BLOCK = 512                                                   # rows eliminated at a time
PIECE = 1 << 22                                               # entries reduced modulo q at a time
LARGEST = 1 << 26                                             # no prime above this is used


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))


def primes_for(size: int, count: int = 2) -> list:
    """The `count` largest primes q for which sums of `size` products of two
    residues between -q/2 - 1 and q/2 + 1, plus one more residue, stay well
    below 2^53 (below 2^52), and which are below `LARGEST`."""
    q = min(LARGEST, 2 * isqrt((1 << 52) // max(size, 1)) - 4)
    found = []
    while len(found) < count:
        if q < 1000:
            raise ValueError(f"no prime for sums of {size} products")
        if _is_prime(q):
            found.append(q)
        q -= 1
    return found


def _mod(X, q: int) -> None:
    """Replace the whole numbers in the float array X by residues modulo q
    between -q/2 and q/2 (give or take one), in place."""
    if not X.flags.c_contiguous:                              # no flat view of it: all at once
        t = X * (1.0 / q)
        np.rint(t, out=t)
        t *= q
        X -= t
        return
    flat = X.reshape(-1)
    for s in range(0, flat.size, PIECE):
        piece = flat[s:s + PIECE]
        t = piece * (1.0 / q)
        np.rint(t, out=t)
        t *= q
        piece -= t


def _echelon(R, q: int):
    """Gauss-Jordan elimination of the rows of R (float residues; changed in
    place), each row reduced by the rows before it. Returns (rows, leads):
    the rows that are not combinations of earlier rows, and for each the
    column of its first non-zero entry after that reduction. On return the
    rows named are reduced: R[rows[i], leads[j]] is 1 if i = j and 0
    otherwise."""
    b = R.shape[0]
    if b == 1:
        nz = np.flatnonzero(R[0])
        if len(nz) == 0:
            return [], []
        lead = int(nz[0])
        R[0] *= pow(int(R[0, lead]) % q, -1, q)
        _mod(R[0], q)
        return [0], [lead]
    h = b // 2
    rows1, leads1 = _echelon(R[:h], q)
    bottom = R[h:]
    if rows1:
        G1 = R[rows1]                                         # a copy
        bottom -= bottom[:, leads1] @ G1
        _mod(bottom, q)
    rows2, leads2 = _echelon(bottom, q)
    if rows1 and rows2:
        G1 -= G1[:, leads2] @ bottom[rows2]
        _mod(G1, q)
        R[rows1] = G1
    return rows1 + [h + i for i in rows2], leads1 + leads2


def _eliminate(blocks, n: int, m: int, q: int, block: int = 0):
    """Gauss-Jordan elimination modulo q of an n x m matrix whose rows s to e
    are the array `blocks(s, e)`. Returns (rows, leads, cols, N): the first
    independent rows; for each, in the same order, its leading column; the
    other columns, ascending; and N with one row for each independent row:
    the reduced row on the columns `cols` (on the leading columns the
    reduced rows are the unit vectors)."""
    block = block or BLOCK
    cols = np.arange(m)
    rows, leads = [], []
    N = np.zeros((0, m))
    for s in range(0, n, block):
        if len(cols) == 0:
            break
        R = blocks(s, min(n, s + block))
        Rn = np.ascontiguousarray(R[:, cols], dtype=float)
        if rows:
            Rn -= np.ascontiguousarray(R[:, leads], dtype=float) @ N
            _mod(Rn, q)
        del R
        new, lead = _echelon(Rn, q)
        if not new:
            continue
        keep = np.ones(len(cols), dtype=bool)
        keep[lead] = False
        stay = np.flatnonzero(keep)
        G = np.ascontiguousarray(Rn[new][:, stay])
        old = len(rows)
        grown = np.empty((old + len(new), len(stay)))
        if old:
            factor = N[:, lead]
            np.take(N, stay, axis=1, out=grown[:old])
            del N
            step = max(1, PIECE // max(1, len(stay)))
            for a in range(0, old, step):
                z = min(old, a + step)
                grown[a:z] -= factor[a:z] @ G
                _mod(grown[a:z], q)
        grown[old:] = G
        N = grown
        rows += [s + i for i in new]
        leads += cols[lead].tolist()
        cols = cols[stay]
    return rows, leads, cols, N


def rank_profile(M, q: int, block: int = 0):
    """(P, C) for a 0/1 (or small whole number) matrix M: the positions of
    the rows that are not combinations of earlier rows modulo q, ascending,
    and the positions of the columns of M[P] that are not combinations of
    earlier columns modulo q, ascending."""
    rows, leads, _, _ = _eliminate(lambda s, e: M[s:e], M.shape[0], M.shape[1], q, block)
    return np.array(rows, dtype=int), np.array(sorted(leads), dtype=int)


def agreed_profile(M, block: int = 0):
    """`rank_profile` for the two primes of `primes_for`: (P, C, primes) if
    both give the same rows and the same columns, else (None, None, primes)."""
    primes = primes_for(min(M.shape))                         # no product here has more terms than the rank
    P, C = rank_profile(M, primes[0], block)
    P2, C2 = rank_profile(M, primes[1], block)
    if np.array_equal(P, P2) and np.array_equal(C, C2):
        return P, C, primes
    return None, None, primes


def inverse(A, q: int, block: int = 0):
    """The inverse of the square matrix A modulo q, or None if A is singular
    modulo q. Returned as (W, lead, unit), W a float array of residues
    between -q/2 and q/2 with inverse[lead[i], unit[j]] = W[i, j], so that
    (inverse v)[lead] = W v[unit] and (inverse^T v)[unit] = W^T v[lead].

    Gauss-Jordan elimination of (A | I), a block of rows at a time, in one
    array of the size of A: a column of A that has become a leading column
    is a unit vector from then on and is not stored; its place is taken by
    the column of I that belongs to the row read (`unit` says which column
    of I a place holds, `lead` which place the leading entry of a row had)."""
    r = A.shape[0]
    block = block or BLOCK
    W = np.empty((r, r))
    of_a = np.ones(r, dtype=bool)                             # the place still holds a column of A
    lead, unit = np.zeros(r, dtype=int), np.zeros(r, dtype=int)
    for s in range(0, r, block):
        e = min(r, s + block)
        b = e - s
        mine, others = np.flatnonzero(of_a), np.flatnonzero(~of_a)
        order = np.concatenate([mine, others])                # columns of A first: leading entries are looked for there
        R = np.zeros((b, r + b))                              # the rows s to e of (A | I): places in `order`, then their own columns of I
        R[:, :len(mine)] = A[s:e][:, mine]
        R[np.arange(b), r + np.arange(b)] = 1.0
        if s:
            R[:, :r] -= (np.ascontiguousarray(A[s:e][:, lead[:s]], dtype=float) @ W[:s])[:, order]
            _mod(R, q)
        rows, leads = _echelon(R, q)
        if len(rows) != b or max(leads) >= len(mine):
            return None
        places = mine[leads]                                  # the place of the leading entry of row s + i
        G = np.empty((b, r))
        G[:, order] = R[:, :r]
        G[:, places] = R[:, r:]                               # the columns of I of these rows move into the freed places
        if s:
            factor = W[:s][:, places]
            W[:s, places] = 0.0
            step = max(1, PIECE // r)
            for a in range(0, s, step):
                z = min(s, a + step)
                W[a:z] -= factor[a:z] @ G
                _mod(W[a:z], q)
        W[s:e] = G
        lead[s:e], unit[places], of_a[places] = places, np.arange(s, e), False
    return W, lead, unit


def _reconstruct(v: int, Q: int, bound: int):
    """(a, b) with a = b v modulo Q, |a| <= bound and 0 < b <= bound, or None."""
    r0, r1, t0, t1 = Q, v % Q, 0, 1
    while r1 > bound:
        k = r0 // r1
        r0, r1, t0, t1 = r1, r0 - k * r1, t1, t0 - k * t1
    if t1 == 0 or abs(t1) > bound:
        return None
    return (r1, t1) if t1 > 0 else (-r1, -t1)


class Lifting:
    """Exact solves with one square 0/1 matrix A. `ready` is False if A is
    singular modulo the prime (then nothing can be solved here)."""

    def __init__(self, A, block: int = 0):
        from scipy.sparse import csr_matrix
        self.size = A.shape[0]
        self.q = primes_for(self.size, 1)[0]
        self.inv = inverse(A, self.q, block)
        self.ready = self.inv is not None
        self.steps = []                                       # digits used by each solve
        self.gave_up = []                                     # for the caller: solves it had to do another way, and why
        if self.ready:
            i, j = np.nonzero(A)
            ones = np.ones(len(i), dtype=np.int64)
            self.A = csr_matrix((ones, (i, j)), shape=A.shape)
            self.At = csr_matrix((ones, (j, i)), shape=A.shape)
            if not ((A == 0) | (A == 1)).all():
                raise ValueError("Lifting is for 0/1 matrices")

    def _inverse_times(self, v, transposed: bool):
        """inverse v (or inverse^T v) modulo q, as residues in int64; v float residues."""
        W, lead, unit = self.inv
        x = np.empty(self.size)
        if transposed:
            x[unit] = W.T @ v[lead]
        else:
            x[lead] = W @ v[unit]
        _mod(x, self.q)
        return x.astype(np.int64)

    def _confirmed(self, S, numbers, den: int, rhs) -> bool:
        """S v = rhs for v = numbers / den, in Python integers."""
        values = np.array(numbers + [0], dtype=object)[:-1]
        ptr, idx = S.indptr, S.indices
        return all(sum(values[idx[ptr[i]:ptr[i + 1]]].tolist()) == den * rhs[i] for i in range(self.size))

    def _numbers(self, digits) -> list:
        """The numbers with the given base-q digits (lowest first), as Python integers."""
        parts, power = [d.astype(object) for d in digits], self.q
        while len(parts) > 1:                                 # pairs at a time
            parts = [parts[i] + power * parts[i + 1] if i + 1 < len(parts) else parts[i]
                     for i in range(0, len(parts), 2)]
            power *= power
        return parts[0].tolist()

    def _fractions(self, S, digits, rhs):
        """The solution as fractions from its base-q digits, or None if the
        digits so far do not give it."""
        X, Q = self._numbers(digits), self.q ** len(digits)
        bound, half, den = isqrt(Q // 2), Q // 2, 1
        for v in X:
            w = v * den % Q
            if min(w, Q - w) <= bound:
                continue
            found = _reconstruct(w, Q, bound)
            if found is None:
                return None
            den *= found[1]
            if den > bound:
                return None
        numbers = [(w - Q if w > half else w) for w in (v * den % Q for v in X)]
        if max(map(abs, numbers), default=0) > bound or not self._confirmed(S, numbers, den, rhs):
            return None
        out = []
        for a in numbers:
            g = gcd(a, den)
            out.append((a // g, den // g))
        return out

    def solve(self, rhs, transposed: bool = False) -> list:
        """The solution of A v = rhs (of A^T v = rhs if `transposed`) for a
        list of integers, as a list of (numerator, denominator) in lowest
        terms with Python integers."""
        if not self.ready:
            raise ZeroDivisionError("the matrix is singular modulo the prime")
        q, n = self.q, self.size
        rhs = [int(v) for v in rhs]
        if not any(rhs):
            self.steps.append(0)
            return [(0, 1)] * n
        S = self.At if transposed else self.A
        res, small = rhs, False
        digits, attempt_at = [], 4
        while True:
            if not small and max(map(abs, res)) < 1 << 61:
                res, small = np.array(res, dtype=np.int64), True
            low = (res % q).astype(float) if small else np.array([v % q for v in res], dtype=float)
            low[low > q // 2] -= q
            x = self._inverse_times(low, transposed)
            moved = S @ x
            if small:
                res = (res - moved) // q
            else:
                res = [(a - b) // q for a, b in zip(res, moved.tolist())]
            digits.append(x)
            if small and not res.any():                       # the solution is a vector of integers
                whole = self._numbers(digits)                 # rhs - S whole = q^k res = 0
                if not self._confirmed(S, whole, 1, rhs):
                    raise ArithmeticError("p-adic lifting: the residual is 0 but the solution does not check")
                self.steps.append(len(digits))
                return [(v, 1) for v in whole]
            if len(digits) >= attempt_at:
                attempt_at *= 2
                found = self._fractions(S, digits, rhs)
                if found is not None:
                    self.steps.append(len(digits))
                    return found


def selftest(trials: int = 40, seed: int = 1) -> bool:
    """Compare with python-flint on random 0/1 matrices (some with repeated
    rows): the rows and columns of `rank_profile` with those found modulo
    2^61 - 1 by src.stage3_exact_z, `inverse` by multiplying out, and
    `Lifting.solve` with `fmpz_mat.solve`. Prints and returns the verdict."""
    from .stage3_exact_z import exact_solve, first_independent_columns, first_independent_rows
    rng, bad = np.random.default_rng(seed), []
    for trial in range(trials):
        n, m = int(rng.integers(1, 90)), int(rng.integers(1, 60))
        M = (rng.random((n, m)) < rng.choice([0.05, 0.2, 0.5])).astype(np.int8)
        if trial % 3 == 0 and n > 4:
            M[n // 2:] = M[rng.integers(0, n // 2, size=n - n // 2)]
        P0 = first_independent_rows(M)
        C0 = first_independent_columns(M[P0]) if len(P0) else np.array([], dtype=int)
        for block in (1, 5, BLOCK):
            for q in primes_for(min(M.shape)) + [1009]:
                P, C = rank_profile(M, q, block)
                if not (np.array_equal(P, P0) and np.array_equal(C, C0)):
                    bad.append(f"trial {trial}: rows or columns differ (block {block}, prime {q})")
        if len(P0) == 0:
            continue
        A = M[P0][:, C0]
        lifting = Lifting(A, 7)
        if not lifting.ready:
            bad.append(f"trial {trial}: no inverse")
            continue
        W, lead, unit = lifting.inv
        inv = np.zeros(A.shape, dtype=object)
        inv[np.ix_(lead, unit)] = W.astype(np.int64).astype(object)
        if not ((inv @ A.astype(object)) % lifting.q == np.eye(len(P0), dtype=object)).all():
            bad.append(f"trial {trial}: the inverse is wrong")
        for scale in (1, 10 ** 6, 10 ** 30):
            rhs = [int(v) * scale for v in rng.integers(-50, 50, size=len(P0))]
            for transposed in (False, True):
                if exact_solve(A.T if transposed else A, rhs) != lifting.solve(rhs, transposed):
                    bad.append(f"trial {trial}: solutions differ (scale {scale}, transposed {transposed})")
    print(f"selftest of src.float_modular, {trials} matrices: " + ("every result as python-flint gives it" if not bad
          else f"{len(bad)} DIFFERENCES: " + "; ".join(bad[:5])))
    return not bad


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
