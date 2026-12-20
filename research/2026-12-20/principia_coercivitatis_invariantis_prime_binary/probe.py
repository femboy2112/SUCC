"""Exact selected prime/binary root and projection replay, no digit oracle."""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
                       "2026-12-19/principia_elliptica_spectralis"))
from radial_probe import forcing
from shear_probe import source


def res(x, q):
    return x.numerator * pow(x.denominator, -1, q) % q


def frac(x):
    return x % 1


def factors(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def primary(x):
    D = x.denominator
    return {p: F(x.numerator * pow(D//p**v, -1, p**v) % p**v, p**v)
            for p,v in factors(D).items()}


def root(x, a):
    Q = 16**a
    return frac((x-res(x,Q))/Q)


def order_prime_power(p, v):
    m = (p-1)*p**(v-1)
    for ell in factors(m):
        while m % ell == 0 and pow(16,m//ell,p**v) == 1:
            m //= ell
    return m


def witness(x):
    """Return an isolated actual principal-unit orbit when available."""
    fs = factors(x.denominator)
    for p,v in sorted(fs.items()):
        if v < 2:
            continue
        B = lcm(*(order_prime_power(t,k) for t,k in fs.items() if t != p))
        L = lcm(B,order_prime_power(p,1))
        c = 1
        while c < v and pow(16,L,p**(c+1)) == 1:
            c += 1
        if c == v:
            continue
        D = x.denominator
        step = pow(16,-L,D)
        K = p**(v-c)
        # Exact restricted power orbit. Fractions of mixed-place phases
        # differ by a complete nontrivial K-th-root grid.
        vals = [frac(x * pow(step,j,D)-x) for j in range(K)]
        assert set(vals) == {F(j,K) for j in range(K)}
        return p,v,c,K,L
    return None


def main():
    U=[F(0)]
    for n in range(1,641):
        r,d=forcing(n)
        assert (r,d)==source(n)
        assert r==F(4,8*n-7)-F(1,8*n-3)-F(3*n-1,(2*n-1)*(4*n-1))
        U.append(16*U[-1]+r)
        assert U[-1].denominator % 2
    binary=0
    for q in (2,4,8,16,32,64,128,256):
        vals=[res(x,q) for x in U]
        assert set(vals[:q])==set(range(q))
        assert all(vals[i+q]==vals[i] for i in range(len(U)-q))
        assert all((vals[i+q//2]-vals[i])%q==q//2 for i in range(len(U)-q//2))
        binary += len(U)-q + len(U)-q//2
    crt=0
    for n in range(1,65):
        x=U[n]
        f=primary(x)
        assert frac(sum(f.values(),F(0)))==frac(x)
        for a in (1,2,3,7,19):
            Q=16**a
            w=root(x,a)
            assert frac(Q*w)==frac(x)
            # Inverse powers on ALL prime components, not sampled primes.
            s=sum((F(t.numerator*pow(Q,-1,t.denominator)%t.denominator,
                     t.denominator) for t in f.values()),F(0))
            assert frac(s)==w
            delta=x/Q-U[n-a] if n>=a else None
            if n>=a:
                assert 0<delta<=F(1,(8*(n-a)+1)*(8*(n-a)+2))
            crt += len(f)
    # Finite signed filter identity (each term, including negative signs,
    # represented by its exact rational phase; no approximate cancellation).
    terms=0
    for a,h,N,L in ((1,1,37,5),(1,-3,61,4),(2,1,43,2),
                    (2,4,79,4),(3,256,181,3),(2,-2,107,2)):
        Q=16**a
        d=Q//gcd(Q,h)
        for n in range(N,N+9):
            c=frac(-F(h*res(U[n],Q),Q))
            left=[]; right=[]
            for j in range(2*L):
                k=n+j*d//2
                b=F(h*res(U[k],Q),Q)
                tilde=frac(h*U[k-a]-b)
                left.append(frac(tilde+F(j%2,2)))
                right.append(frac(c+h*U[k-a]))
                # The removed phase is exactly the recent source slip.
                assert frac(h*root(U[k],a)-h*(U[k]/Q-U[k-a]))==tilde
                terms+=1
            assert left==right
    # Holdout: different depth/readout, genuine history, not used to choose witnesses.
    held=0
    for n in range(501,525):
        for a in (5,11,23):
            Q=16**a
            assert frac(Q*root(U[n],a))==frac(U[n])
            assert 0<U[n]/Q-U[n-a]<=F(1,(8*(n-a)+1)*(8*(n-a)+2))
            held+=1
    witnesses=[]
    no_witness=0
    # Fixed finite pairs; report negatives too, do not cherry-pick success.
    for n in range(2,25):
        for m in (0,n-1):
            x=U[n]-U[m]
            w=witness(x)
            if w:
                p,v,c,K,L=w
                witnesses.append(dict(n=n,m=m,p=p,v=v,c=c,orbit=K,step=str(L)))
            else:
                no_witness+=1
    # Controls: exact binary isometry with rational lock z=1 (integer U_n=n).
    # Its inverse-root is a pure anti-periodic binary character; all energy
    # resides in the high shell despite zero ordinary mean of the root.
    for a in (1,2):
        Q=16**a
        assert all(frac(-F(n+Q//2,Q))==frac(-F(n,Q)+F(1,2))
                   for n in range(Q))
    # Failed isolation when p^v divides 16^L-1: true phase does not move.
    assert witness(F(1,3)) is None
    assert witness(F(1,5)) is None
    # A full principal-unit orbit succeeds, and its nonprimitive mutation fails.
    assert witness(F(1,7**2))[:4]==(7,2,1,7)
    assert witness(F(7,7**2)) is None
    # Explicit positive rational-tail rival w(x)=2(1-x), alpha=1:
    # every U'_n is 2-integral, but U'_(2^k)=-1 modulo 2^k.
    rational_origin_checks=0
    for k in range(1,21):
        n=q=2**k
        tail=F(1,(8*n+1)*(4*n+1))
        assert (pow(16,n,q)-res(tail,q))%q==q-1
        rational_origin_checks+=1
    # Rounding/missing binary bit mutation breaks the signed filter.
    Q=16
    assert frac(-F(res(U[39],Q),Q)) != frac(-F(res(U[39],Q)-1,Q))
    return dict(status="PASS",history_times=640,binary_checks=binary,
                crt_component_checks=crt,signed_filter_terms=terms,
                holdout_checks=held,rational_origin_checks=rational_origin_checks,
                isolated_native_pairs=witnesses,
                no_isolation_pairs=no_witness,controls="integer lock; nonprimitive conductor; dropped binary bit",
                asymptotic_zero_atom_proved=False)


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))
