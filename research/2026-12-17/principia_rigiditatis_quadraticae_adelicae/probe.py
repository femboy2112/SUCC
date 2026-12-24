"""Exact quadratic binding and common-address adelic transport certificates."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "oc_parent", Path(__file__).resolve().parent.parent / "principia_oleo_chemiae/probe.py")
oc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oc)

LAMBDA = (4, 1)  # 4 + sqrt(17), in Z[t]/(t^2-17)
ONE = (1, 0)


def mul(x, y, q=None):
    a, b = x
    c, d = y
    z = a*c+17*b*d, a*d+b*c
    return z if q is None else tuple(v % q for v in z)


def power(x, n, q=None):
    assert n >= 0
    z = ONE
    while n:
        if n & 1:
            z = mul(z, x, q)
        x = mul(x, x, q)
        n //= 2
    return z


def norm(x):
    return x[0]**2-17*x[1]**2


def root2(k):
    """sqrt(17) = 1 mod 8, uniquely lifted mod 2^k; k >= 3.
    At each stage square agreement is certified one bit ahead.
    """
    assert k >= 3
    s = 1
    for j in range(3, k):
        s = next(s + i*2**j for i in (0, 1)
                 if ((s+i*2**j)**2-17) % 2**(j+2) == 0)
    assert (s*s-17) % 2**(k+1) == 0
    return s


def crt(x, m, y, n):
    assert m > 0 and n > 0
    return x % m if n == 1 else (x+m*((y-x)*pow(m, -1, n)%n))%(m*n)


def zero_seed_binary(N, b):
    q = 2**b
    u = 0
    for n in range(1, N+1):
        u = (16*u+oc.p2force(n, b))%q
    return u


def birth_address(N, a, b, eps, j, bits):
    """b is the literal active primitive unit, eps the OC orientation."""
    q, M = 3**a, 3**(a-1)
    mod2 = 2**(bits+5)
    s = root2(bits+5)
    z = zero_seed_binary(N, bits)
    e = crt(z, 2**bits, j, M)
    eta = power(LAMBDA, 8, q)
    h3 = power(eta, e, q)
    h2 = pow(pow(4+s, 8, mod2), e, mod2)
    assert h2 == pow(pow(4+s, 8, mod2), z, mod2)
    assert h3 == power(eta, j, q)
    assert norm(h3)%q == 1
    assert e%2**bits == z and e%M == j
    if 4*N >= bits:
        assert z == oc.f2(N, bits)
    k = 2*N-1
    gap = oc.val(3*k+1, 2)
    y = (3*k+1)//2**gap
    assert eps*b*pow(16,j,q)%q == y%q
    return dict(N=N, depth=a, source_unit=b, orientation=eps,
                collatz_gap=gap, collatz_y=y, radix_index=j,
                binary_bits=bits, binary_source=z,
                period=2**bits*M, exponent=e, binary_modulus=mod2,
                binary_lift=(eps*h2)%mod2,
                ternary_modulus=q, ternary_lift=tuple(eps*v%q for v in h3))


def conductors(a):
    q, M = 3**a, 3**(a-1)
    eta = power(LAMBDA, 8, q)
    assert power(LAMBDA, 8*M, q) == ONE
    assert power(LAMBDA, 4*M, q) != ONE
    if a > 1:
        assert power(LAMBDA, 8*M//3, q) != ONE
    assert power(eta, M, q) == ONE
    if M > 1:
        assert power(eta, M//3, q) != ONE
    return dict(depth=a, q=q, radix_order=M, quadratic_order=8*M,
                eta=eta, norm=norm(eta)%q)


def energy_bounds(bits=80):
    # Positive root delta of delta^2 + 8delta - 1.
    lo, hi = F(0), F(1, 8)
    for _ in range(bits):
        m = (lo+hi)/2
        if m*m+8*m <= 1:
            lo = m
        else:
            hi = m
    return lo, hi


def receipt():
    at_birth = []
    for a in range(1, 11):
        r = oc.first_birth_record(a)
        at_birth.append(birth_address(r["N"], a, r["BBP_unit"],
                                     r["phase_orientation"], r["radix_index"], 12))
    all_n = []
    for N in range(1, 65):
        r = oc.full_address(N)
        if r["active"]:
            all_n.append(birth_address(N, r["active"], r["b"],
                                       r["orientation"], r["index"], 8))
        else:
            all_n.append(dict(N=N, depth=0, binary_source=zero_seed_binary(N, 8),
                              ternary_lift=None))
    lo, hi = energy_bounds()
    return dict(
        parent="c816f48b1e4052db7a2dc9c4e7ddaf66fc1475bc",
        lambda_fourth=power(LAMBDA, 4), lambda_eighth=power(LAMBDA, 8),
        norm_lambda=norm(LAMBDA), conductors=[conductors(a) for a in range(1, 16)],
        binary_root=[dict(k=k,s=root2(k)) for k in (3,4,8,16,32,64)],
        binding_delta_bounds=[str(lo),str(hi)], at_birth=at_birth,
        active_addresses=all_n,
        hostile_couplings=[dict(g=g,discriminant=16+g*g,
                                mod8=(16+g*g)%8,mod3=(16+g*g)%3,
                                determinant=-g*g) for g in (0,1,2,3,5,7,11)],
        scope="Normalized equal-differential model and conditional integral reversible transfer; not a source-selected energy scale.")


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2))
