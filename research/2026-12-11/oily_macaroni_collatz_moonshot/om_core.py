"""OPERATION OILY-MACARONI — exact arithmetic core (stdlib only).

Everything here is integer / Fraction arithmetic except the float power
iteration that *proposes* a certificate vector; every certificate is then
verified in exact integer arithmetic by `verify_tree_certificate`.

Conventions
-----------
Shortened map T_z(x) = x/2 (x even), (z x + 1)/2 (x odd); z = 3 is Collatz.
Chronological parity word w = (b_0, ..., b_{m-1}), b_j = T^j(x) mod 2.
P_w(z) = sum_j b_j 2^j z^{#{l > j : b_l = 1}}  (CONVOLUTIONIS CN-01 chart), so
2^m T^m(x) = z^s x + P_w(z).
"""
from __future__ import annotations

from fractions import Fraction
import hashlib

# ----------------------------------------------------------------------------
# basic dynamics
# ----------------------------------------------------------------------------


def T(x: int, z: int = 3) -> int:
    return (z * x + 1) // 2 if x & 1 else x // 2


def orbit(x: int, m: int, z: int = 3) -> list[int]:
    out = [x]
    for _ in range(m):
        x = T(x, z)
        out.append(x)
    return out


def parity_word(x: int, m: int, z: int = 3) -> tuple[int, ...]:
    w = []
    for _ in range(m):
        w.append(x & 1)
        x = T(x, z)
    return tuple(w)


def P_word(w, z: int) -> int:
    later = 0
    total = 0
    for j in range(len(w) - 1, -1, -1):
        if w[j]:
            total += (1 << j) * z**later
            later += 1
    return total


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    return (n & -n).bit_length() - 1


def lce(x: int, y: int, cap: int, z: int = 3) -> int:
    """Length of the common parity prefix of x and y (capped)."""
    k = 0
    while k < cap and (x & 1) == (y & 1):
        x, y = T(x, z), T(y, z)
        k += 1
    return k


# ----------------------------------------------------------------------------
# OM-S: chronological window separation
# ----------------------------------------------------------------------------


def early_distinct_windows(x: int, n: int, steps: int, z: int = 3):
    """Return (count, ok): the number of positions j <= steps with 0 < x_j < 2^n
    among pairwise distinct orbit values, and whether their length-n parity
    windows are pairwise distinct (OM-S2 says: always)."""
    orb = orbit(x, steps + n, z)
    seen_vals = set()
    windows = {}
    ok = True
    count = 0
    for j in range(steps + 1):
        v = orb[j]
        if not (0 < v < (1 << n)) or v in seen_vals:
            continue
        seen_vals.add(v)
        w = tuple(u & 1 for u in orb[j : j + n])
        if w in windows and windows[w] != v:
            ok = False
        windows[w] = v
        count += 1
    return count, ok


def factor_complexity(bits, n: int) -> int:
    return len({tuple(bits[i : i + n]) for i in range(len(bits) - n + 1)})


# ----------------------------------------------------------------------------
# OM-G: pinned Green function (exact rationals, integer exponent a)
# ----------------------------------------------------------------------------


def path_to_root(x: int, limit: int = 10**6) -> list[int]:
    """x, Tx, ... up to but excluding the first entry into the vacuum {1,2}."""
    out = []
    while x > 2:
        out.append(x)
        x = T(x)
        if len(out) > limit:
            raise RuntimeError("no termination within limit")
    return out


def green(x: int, a: int = 2) -> Fraction:
    p = path_to_root(x)
    return Fraction(sum(v**a for v in p), x**a)


def odd_step_count(x: int) -> int:
    return sum(1 for v in path_to_root(x) if v & 1)


def gamma_level(s: int, a: int = 2) -> Fraction:
    """Gamma_1 = 1 + 3^a/(2^a-1); Gamma_s = 1 + (3/2)^a Gamma_{s-1}."""
    g = 1 + Fraction(3**a, 2**a - 1)
    for _ in range(s - 1):
        g = 1 + Fraction(3**a, 2**a) * g
    return g


# ----------------------------------------------------------------------------
# OM-T: inverse-tree subsolution system at 3-adic (z-adic) level k
# ----------------------------------------------------------------------------


def tree_system(k: int, z: int = 3):
    """Classes rho mod z^k.  Children of a vertex y: 2y always; and
    n = (2y-1)/z exactly when y = (z+1)/2 mod z.  The class of n mod z^k is known
    only up to its top digit: n0 + j z^(k-1), j < z (pessimistic lifts)."""
    M = z**k
    M1 = z ** (k - 1)
    c = (z + 1) // 2
    idx2 = [(2 * r) % M for r in range(M)]
    has = [r % z == c for r in range(M)]
    n0 = [((2 * r - 1) // z) % M1 if has[r] else 0 for r in range(M)]
    live = [r % z != 0 for r in range(M)]
    return M, M1, idx2, has, n0, live


def tree_F(u, a: float, sys_, z: int = 3):
    M, M1, idx2, has, n0, live = sys_
    w2 = 2.0 ** (-a)
    w3 = (z / 2.0) ** a
    out = [0.0] * M
    for r in range(M):
        if not live[r]:
            continue
        val = w2 * u[idx2[r]]
        if has[r]:
            b = n0[r]
            val += w3 * min(u[b + j * M1] for j in range(z))
        out[r] = val
    return out


def tree_power_iteration(k: int, a: float, z: int = 3, iters: int = 4000, tol: float = 1e-13):
    """Damped power iteration for the min-linear operator F_a.  Returns
    (u, lo, hi) with lo <= F(u)/u <= hi on live classes (Collatz-Wielandt)."""
    sys_ = tree_system(k, z)
    M, _, _, _, _, live = sys_
    u = [1.0 if live[r] else 0.0 for r in range(M)]
    lo = hi = 0.0
    for _ in range(iters):
        v = tree_F(u, a, sys_, z)
        ratios = [v[r] / u[r] for r in range(M) if live[r]]
        lo, hi = min(ratios), max(ratios)
        if hi - lo < tol * hi:
            break
        nu = [(u[r] * v[r]) ** 0.5 if live[r] else 0.0 for r in range(M)]
        top = max(nu)
        u = [t / top for t in nu]
    return u, lo, hi


def dyadic_lower_power(base_num: int, base_den: int, p: int, q: int, B: int) -> int:
    """Largest integer W with (W / 2^B)^q <= (base_num/base_den)^p, found and
    verified in exact integer arithmetic (so W/2^B <= (base)^(p/q))."""
    lo, hi = 0, 1
    ok = lambda W: W**q * base_den**p <= base_num**p * (1 << (B * q))  # noqa: E731
    while ok(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(mid):
            lo = mid
        else:
            hi = mid
    assert ok(lo) and not ok(lo + 1)
    return lo


def quantize(u, S: int):
    top = max(u)
    return [int((t / top) * (1 << S)) if t > 0 else 0 for t in u]


def verify_tree_certificate(k: int, p: int, q: int, U, S: int, B: int, z: int = 3):
    """EXACT check that u = U / 2^S is a subsolution at exponent a = p/q:
        0 <= u <= 1,  u > 0 on live classes,
        u(rho) <= 2^-a u(2 rho) + (z/2)^a min_j u(lift_j(rho))     for every rho,
    using verified dyadic lower bounds W2/2^B <= 2^-a, W3/2^B <= (z/2)^a.
    Returns a dict of exact integer facts.  Raises AssertionError on failure."""
    M, M1, idx2, has, n0, live = tree_system(k, z)
    assert len(U) == M
    W2 = dyadic_lower_power(1, 2, p, q, B)
    W3 = dyadic_lower_power(z, 2, p, q, B)
    top = 1 << S
    min_live = None
    min_slack = None
    for r in range(M):
        ur = U[r]
        assert 0 <= ur <= top
        if not live[r]:
            assert ur == 0
            continue
        assert ur >= 1
        rhs = W2 * U[idx2[r]]
        if has[r]:
            b = n0[r]
            rhs += W3 * min(U[b + j * M1] for j in range(z))
        lhs = ur << B
        assert lhs <= rhs, (r, lhs, rhs)
        slack = Fraction(rhs - lhs, 1 << (B + S))
        min_slack = slack if min_slack is None else min(min_slack, slack)
        min_live = ur if min_live is None else min(min_live, ur)
    return {
        "k": k, "z": z, "a": [p, q], "S": S, "B": B, "W2": W2, "W3": W3,
        "classes": M, "live_classes": sum(live),
        "min_live_U": min_live, "min_slack": [min_slack.numerator, min_slack.denominator],
        "sha256_U": hashlib.sha256(b"".join(int(t).to_bytes(8, "little") for t in U)).hexdigest(),
    }


def make_tree_certificate(k: int, p: int, q: int, S: int = 36, B: int = 25, z: int = 3):
    u, lo, hi = tree_power_iteration(k, p / q, z)
    U = quantize(u, S)
    facts = verify_tree_certificate(k, p, q, U, S, B, z)
    facts["float_ratio_bounds"] = [lo, hi]
    return U, facts


def hardy_constants(k: int, p: int, q: int, U, S: int, B: int):
    """From a verified z=3 certificate derive EXACT rational (h, kappa, Delta, lam):
    U_h = u on live classes, -kappa on dead classes is a subsolution of
        U <= min(1, -h + sum_c w_c min(1, U(c)))
    with the true weights, for every vertex r >= 3 (see THEOREMS_INVERSE_TREE.md,
    OM-T3).  Then Cheeger >= h and L_D >= lam = h^2 / (2 Delta)."""
    M, M1, idx2, has, n0, live = tree_system(k, 3)
    W2 = dyadic_lower_power(1, 2, p, q, B)
    W3 = dyadic_lower_power(3, 2, p, q, B)
    one = Fraction(1)
    hi2 = Fraction(W2 + 1, 1 << B)                       # > 2^-a
    hi53 = Fraction(dyadic_lower_power(5, 3, p, q, B) + 1, 1 << B)  # > (5/3)^a
    assert (W2 + 1) ** q * 2**p > (1 << (B * q))
    assert hi2 < 1
    pen = 1 + hi53 / (1 - hi2)        # h + hi53*kappa = h*pen, kappa = h/(1-hi2)
    h = None
    for r in range(M):
        if not live[r]:
            continue
        rhs = W2 * U[idx2[r]]
        dead_child = False
        if has[r]:
            b = n0[r]
            if b % 3 == 0:
                dead_child = True
            else:
                rhs += W3 * min(U[b + j * M1] for j in range(3))
        slack = Fraction(rhs - (U[r] << B), 1 << (B + S))
        cand = slack / pen if dead_child else slack
        h = cand if h is None else min(h, cand)
    assert h is not None and h > 0
    kappa = h / (1 - hi2)
    assert kappa <= one
    Delta = 1 + hi2 + hi53
    lam = h * h / (2 * Delta)
    return h, kappa, Delta, lam


# ----------------------------------------------------------------------------
# direct finite checks of the isoperimetric inequality (independent of the proof)
# ----------------------------------------------------------------------------


def boundary_and_mass(Sset, a: Fraction | int):
    """Exact (for integer a) edge boundary and mass of a finite S subset {x>=3}
    in the pinned Collatz graph with c(x -> Tx) = mu(x) = x^-a."""
    Sset = set(Sset)
    assert all(x >= 3 for x in Sset)
    bd = Fraction(0)
    for x in Sset:
        if T(x) not in Sset:
            bd += Fraction(1, x**a)
        ch = [2 * x]
        if x % 3 == 2 and x >= 5:
            ch.append((2 * x - 1) // 3)
        for c in ch:
            if c not in Sset:
                bd += Fraction(1, c**a)
    mass = sum(Fraction(1, x**a) for x in Sset)
    return bd, mass


# ----------------------------------------------------------------------------
# interval validity of a certificate (used for the exponent chain, OM-T4)
# ----------------------------------------------------------------------------


def verify_tree_certificate_margin(k: int, p: int, q: int, U, S: int, B: int, Rn: int, Rd: int, z: int = 3) -> bool:
    """EXACT: (Rn/Rd) * u(rho) <= (W2/2^B) u(2 rho) + (W3/2^B) min_j u(lift_j) on live classes."""
    M, M1, idx2, has, n0, live = tree_system(k, z)
    W2 = dyadic_lower_power(1, 2, p, q, B)
    W3 = dyadic_lower_power(z, 2, p, q, B)
    for r in range(M):
        if not live[r]:
            continue
        rhs = W2 * int(U[idx2[r]])
        if has[r]:
            b = n0[r]
            rhs += W3 * min(int(U[b + j * M1]) for j in range(z))
        if (int(U[r]) << B) * Rn > Rd * rhs:
            return False
    return True


def validity_interval(W2: int, W3: int, B: int, Rn: int, Rd: int, denom: int = 400):
    """A margin-R certificate with weights (W2, W3)/2^B is still a subsolution for
    every real a' with 2^-a' >= W2 Rd/(2^B Rn) and (3/2)^a' >= W3 Rd/(2^B Rn).
    Return exact integers (Plo, Phi): every a' in [Plo/denom, Phi/denom] qualifies
    (Plo may be <= 0, meaning 'all a' in (0, Phi/denom]')."""
    top = (Rn << B) ** denom
    c2 = (W2 * Rd) ** denom
    c3 = (W3 * Rd) ** denom
    ok_hi = lambda P: c2 * (1 << P) <= top if P >= 0 else c2 <= top * (1 << -P)  # noqa: E731
    ok_lo = lambda P: (c3 * (1 << P) <= 3**P * top) if P >= 0 else (c3 * 3 ** (-P) <= top * (1 << -P))  # noqa: E731
    Phi = 0
    assert ok_hi(Phi)
    while ok_hi(Phi + 1):
        Phi += 1
    Plo = Phi
    assert ok_lo(Plo), "empty validity interval"
    while Plo > -denom and ok_lo(Plo - 1):
        Plo -= 1
    return Plo, Phi
