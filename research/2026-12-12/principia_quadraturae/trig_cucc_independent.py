"""Independent exact finite inverse and complete-source interval replay.
Uses the previously committed zero-independent interval library in this folder.
No zeta zero locations. Interval overlap is a consistency test, not global positivity.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from functools import lru_cache
import json
from coupling_band_independent import I, logq, exneg, invsqrt, contact


def absolute(u):
    if u.lo>=0:return u
    if u.hi<=0:return -u
    return I(0,max(-u.lo,u.hi))


def tent(u,l):
    v=I(l)-absolute(u)
    return I(max(0,v.lo),max(0,v.hi))


def expminus(u):
    assert u.lo>=0
    return I(exneg(u.hi).lo,exneg(u.lo).hi)


def cosh(u):
    v=expminus(absolute(u));return (v+I(1)/v)/2


# Generate complete prime-power tape by trial division, independently of JS.
def base(n):
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            k=n
            while k%p==0:k//=p
            return p if k==1 else 0
    return n

TAPE={n:base(n) for n in range(2,513) if base(n)}
assert 6 not in TAPE and TAPE[49]==7

@lru_cache(None)
def prime_sum(r,l,omit=()):
    t=logq(r)
    assert t.lo>l and t.hi+l<logq(513).lo
    return sum((logq(p)*invsqrt(n)*tent(t-logq(n),l)
                for n,p in TAPE.items() if p not in omit),I(0))

@lru_cache(None)
def full_band(r,l):
    t=logq(r)
    assert t.lo>l and t.hi+l<logq(513).lo
    v=16*cosh(t/2)*(cosh(I(l/2))-1)-prime_sum(r,l)
    # Contact and negative-side prime tents vanish exactly for t>l.
    # Complete archimedean term with tail J=48; bound in absolute value.
    J=48
    for j in range(J):
        d=4*j+1
        v+=Q(4,d*d)*(2*expminus(t*Q(d,2))
              -expminus((t+l)*Q(d,2))-expminus((t-l)*Q(d,2)))
    d=4*J+1
    tail=4*(Q(1,d*d)+Q(1,4*d))*expminus((t-l)*Q(d,2)).hi
    return I(v.lo-tail,v.hi+tail)


def compensated(fn,r,l,qs,omit=()):
    v=I(0)
    for ss in product((-1,0,1),repeat=len(qs)):
        a=Q(r);c=I(1)
        for q,s in zip(qs,ss):
            a*=Q(q)**s
            c*=I(q+1) if s==0 else -I(q)*invsqrt(q)
        v+=c*(fn(a,l,omit) if omit else fn(a,l))
    return v


def inverse_checks():
    checks=0
    for q in (2,3,5,7,11):
        for L in range(21):
            for seed in range(7):
                # x_n=q^(n/2) z_n. Radical factors cancel exactly in the
                # finite Green identity; calculate only rational z_n.
                z=lambda n:Q((n*n+(3+seed)*n+seed)%23-11,abs(n)+1)
                f=lambda n:(q+1)*z(n)-q*z(n+1)-z(n-1)
                partial=sum((Q(q)**min(n,0)*f(n)/Q(q-1)
                             for n in range(-L,L+1)),Q(0))
                boundary=(z(L)+Q(q)**(-L)*z(-L)-q*z(L+1)-Q(q)**(-L)*z(-L-1))/Q(q-1)
                assert partial==z(0)+boundary
                checks+=1
    return checks


def source_checks():
    rows=[];l=Q(1,4)
    for qs in ((2,),(3,),(2,3)):
        A=Q(1);mass=I(1)
        for q in qs:A*=q;mass*=I(q+1)+2*q*invsqrt(q)
        for r in (24,36,48,60):
            t=logq(Q(r)/A)
            assert t.lo>l
            original=compensated(full_band,Q(r),l,qs)
            # All selected primary ladders vanish beyond the boundary support.
            # Independent replay of only the remaining prime terms.
            remaining=-compensated(prime_sum,Q(r),l,qs,qs)
            gamma=Q(9,25)*mass*expminus((t-l)*Q(5,2))
            reduced=I(remaining.lo-gamma.hi,remaining.hi+gamma.hi)
            assert original.lo<=reduced.hi and reduced.lo<=original.hi
            rows.append(dict(primes=list(qs),r=r,full=original.record(),reduced=reduced.record()))
    return rows


if __name__=='__main__':
    rows=source_checks()
    print(json.dumps(dict(inverse_checks=inverse_checks(),complete_source_cases=len(rows),rows=rows),indent=2))
