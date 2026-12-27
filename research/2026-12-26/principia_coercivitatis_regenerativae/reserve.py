"""Relaxed Oily debt, local reserve and consecutive affine switches."""
from fractions import Fraction as F
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "press_pcc", HERE.parent / "principia_couplationis_cyclotomicae/cyclotomic.py")
PCC = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PCC)


def positive(n):
    if type(n) is not int or n < 1:
        raise ValueError("positive integer required")


def v2(x):
    if not x:
        raise ValueError("infinite valuation")
    return (x & -x).bit_length() - 1


def odd_step(x):
    positive(x)
    if x % 2 == 0:
        raise ValueError("odd input required")
    v = 3*x + 1
    k = v2(v)
    return v >> k, k


def core():
    """A finite certificate in ordinary steps. A changed map cannot hang here."""
    paths = {}
    for x in range(1, 33):
        row = [x]
        for _ in range(256):
            if x == 1:
                break
            x = 3*x+1 if x % 2 else x//2
            row.append(x)
        if x != 1:
            raise ArithmeticError("finite core failed")
        paths[row[0]] = row
    return paths


def local(x):
    """Potential at x, from its own exact exponents. No successor lookup."""
    positive(x)
    if x % 2 == 0:
        raise ValueError("odd input required")
    a = v2(x+1)
    t = (x+1) >> a
    h = 3**a
    e = v2(h*t-1)
    p = 1 << (a+e)
    f = (h-p)*t + (1 << e)-1
    price = 9*a-15*e
    count = None if f == 0 else (v2(f)-1)//(a+e)
    # Leave contracting near-resonances for explicit divisibility tests.
    reserve = price*count if h > p else 0
    return dict(x=x, a=a, e=e, t=t, expanding=h > p, f=f,
                copies=count, price=price, reserve=reserve)


def balance(x, steps):
    positive(steps)
    start = x
    here = local(x)
    k = binary = score = residual = 0
    product = F(1)
    rows = []
    for _ in range(steps):
        r = PCC.run(x)
        y = r["terminal"]
        a, e = here["a"], here["e"]
        there = local(y)
        assert r["before"][0] == a and r["e"] == e
        for bit, z in zip(r["bits"], r["replay"]["path"]):
            if bit == "1" and z <= 32:
                raise ValueError("core encountered at odd input")
            if bit == "1":
                product *= F(3*z+1, z)
        k += a
        binary += a+e
        w = 5*r["credit"]-a
        cost = w-here["reserve"]+there["reserve"]
        stable = (here["expanding"] and a == there["a"] and e == there["e"])
        if stable:
            assert here["copies"] == there["copies"]+1 and cost == 0
        residual += cost
        score += w
        debt = 5*k-3*binary
        assert score == 5*debt-k+10*(there["a"]-v2(start+1))
        assert product == F(y << binary, start) <= F(100, 33)**k
        rows.append(dict(before=here, after=there, edge=r, score=w,
                         reset=cost, stable=stable, K=k, A=binary, D=debt,
                         total=score, total_reset=residual, product=product))
        here, x = there, y
    assert score == rows[0]["before"]["reserve"]-here["reserve"]+residual
    return rows


def shadow(a, n, modulus):
    """Finite expanding lifts with constant rank and complementary residue."""
    for z in (a, n, modulus):
        positive(z)
    r = 3**a
    p = 2**(a+1)
    c = r-p//2
    d = r-p
    stride = 3*p*modulus
    if d < 1:
        raise ValueError("expansion required")
    if d == 1:
        l = stride
    else:
        # The theorem chooses a so d is a unit at modulus.
        residue = c * pow(pow(p, n, d)*stride, -1, d) % d
        l = stride*(residue or d)
    x = (p**n*l-c)//d
    return x, l


def template(word):
    """A finite sequence of (a,e) returns, independent of the lift."""
    if not word:
        raise ValueError("nonempty template")
    A = K = C = 0
    for a, e in word:
        positive(a)
        positive(e)
        C = 3**a*C + (1 << A)*(3**a-2**a)
        A, K = A+a+e, K+a
    D = 3**K-2**A
    if D <= 0:
        raise ValueError("nonexpanding template")
    return A, K, C, D


def piece(x, word, n):
    positive(n)
    positive(x)
    if not x % 2:
        raise ValueError("odd source")
    A, K, C, D = template(word)
    P, R = 2**(n*A), 3**(n*K)
    L, rem = divmod(D*x+C, P)
    # Exact parity cylinder including the last odd endpoint.
    if rem or L % 2:
        raise ValueError("incompatible lift")
    y, rem = divmod(R*L-C, D)
    if rem or y % 2 == 0 or y <= x:
        raise ArithmeticError("bad endpoint")
    return dict(x=x, y=y, word=word, n=n, A=A, K=K, C=C, D=D,
                P=P, R=R, L=L, pole=F(-C, D))


def cylinder(runs):
    """Least odd positive lift of the full marked word."""
    p = h = 1
    c = 0
    for word, n in runs:
        positive(n)
        A, K, C, D = template(word)
        b, r = 2**(n*A), 3**(n*K)
        c = r*c + p*C*((r-b)//D)
        p, h = p*b, h*r
    return (p-c)*pow(h, -1, 2*p) % (2*p), 2*p


def seam(u, v):
    if u["y"] != v["x"]:
        raise ValueError("broken seam")
    d = u["D"]*v["C"]-v["D"]*u["C"]
    if not d:
        raise ValueError("same pole, coalesce first")
    z = u["D"]*v["P"]*v["L"]
    assert z-d == v["D"]*u["R"]*u["L"]
    return z, d


def triple(x, runs):
    """Consecutive switch certificate. Same label pairs are not required."""
    if len(runs) != 3:
        raise ValueError("three runs required")
    records = []
    for word, n in runs:
        records.append(piece(x, word, n))
        x = records[-1]["y"]
    u, v, w = records
    z1, d1 = seam(u, v)
    z2, d2 = seam(v, w)
    N = z1*d2-z2*d1
    modulus = min(v["P"], w["P"])*min(u["R"], v["R"])
    M = max(t["D"]+t["C"] for t in records)
    Q = max(t["L"] for t in records)
    X, Y = v["x"], v["y"]
    assert N % modulus == 0 and abs(N) <= 2*M**4*Y
    if N:
        assert 32*M**28*Q**7 >= X**2
        # Stronger data-dependent condition, using the two actual minima.
        assert modulus <= abs(N)
    else:
        assert X <= 2*M**2 or v["R"] <= 2*M**4*v["P"]
    return dict(runs=records, Z=((z1, d1), (z2, d2)), numerator=N,
                modulus=modulus, quotient=N//modulus, Q=Q, M=M, X=X, Y=Y)


def alternating(x, n0, n1, n2):
    """3,2,3 ranks, all e=1. Normalized poles have opposite orientations."""
    a, b = ((2,1),), ((3,1),)
    z = triple(x, [(b,n0),(a,n1),(b,n2)])
    X, Y, Q = z["X"], z["Y"], z["Q"]
    if X < 33:
        raise ValueError("X >= 33")
    num = 11*(X+Y)+74
    assert num % z["modulus"] == 0 and num <= 25*Y
    assert X <= 25*Q**2 or 11**15*X**14 <= 30**15*Q**29
    return dict(z, reduced=num, reduced_high=num//z["modulus"])
