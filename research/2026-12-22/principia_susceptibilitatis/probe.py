"""Exact marked Gaussian BBP endpoint susceptibility and conductor receipts.

All arithmetic decisions use integers/Fraction; no pi digit table.
"""
from fractions import Fraction as Q
from collections import Counter, defaultdict
from functools import lru_cache
from math import gcd, isqrt, lcm
from pathlib import Path
import importlib.util
import json

_path=Path(__file__).resolve().parents[2]/"2026-12-21/principia_frontis/probe.py"
_spec=importlib.util.spec_from_file_location("suscept_front",_path)
front=importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(front)
LANES=((Q(4),8,7),(Q(-1,2),2,1),(Q(-1),8,3),(Q(-1,2),4,1))


def add(z,w):
    return z[0]+w[0],z[1]+w[1]


def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]


def scale(z,c):
    return c*z[0],c*z[1]


def power(z,k):
    if k<0:
        raise ValueError("negative exponent")
    result=(Q(1),Q(0))
    while k:
        if k&1:
            result=mul(result,z)
        z=mul(z,z)
        k//=2
    return result


def inv(z):
    d=z[0]*z[0]+z[1]*z[1]
    if not d:
        raise ZeroDivisionError("analytic pole")
    return z[0]/d,-z[1]/d


def log_arm_derivative(z,sign):
    """Literal logarithmic derivative, no branch approximation needed."""
    i=(Q(0),Q(sign))
    w=add((Q(1),Q()),mul(i,add(z,(Q(-1),Q()))))
    radial=mul(z,inv(add((Q(2),Q()),scale(power(z,2),-1))))
    return mul((Q(-1),Q(-sign)),add(mul(i,inv(w)),radial))


def kernel(z):
    return mul(add((Q(1),Q()),scale(z,-1)),inv(mul(
        add((Q(2),Q()),scale(power(z,2),-1)),
        add(power(add(z,(Q(-1),Q())),2),(Q(1),Q())))))


def orient(z):
    return z[0]-z[1]


def r_gauss(n,z):
    value=(Q(),Q())
    for a,k,b in LANES:
        d=k*n-b
        # Odd reduced denominator d; literal polynomial power 8n-b0.
        # k scales the original lane denominator: (8/k)*d.
        exp=(8//k)*d
        value=add(value,scale(power(z,exp),a/d))
    return value


def U_gauss(n,z):
    u=(Q(),Q())
    for j in range(1,n+1):
        u=add(scale(u,16),r_gauss(j,z))
    return u


def U_poly(n,z):
    """Independent Horner evaluation of the expanded literal polynomial."""
    terms={}
    for j in range(1,n+1):
        for a,k,b in LANES:
            d=k*j-b
            exp=(8//k)*d
            terms[exp]=Q(16**(n-j))*a/d
    h=(Q(),Q())
    for e in range(max(terms,default=0),-1,-1):
        h=add(mul(h,z),(terms.get(e,Q()),Q()))
    return h


def old_conductor(n):
    return lcm(*(k*j-b for j in range(1,n+1) for _,k,b in LANES))


def vp(x,p):
    x=Q(x)
    if x==0:
        return None
    def val(a):
        a=abs(a)
        s=0
        while a%p==0:
            a//=p
            s+=1
        return s
    return val(x.numerator)-val(x.denominator)


def crt2(a,m,b,n):
    if gcd(m,n)!=1:
        raise ValueError("noncoprime")
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)


def near(res,mod,target):
    return res+mod*round((Q(target)-res)/mod)


def mod_mul(z,w,m):
    a,b=mul(z,w)
    return a%m,b%m


def mod_pow(z,k,m):
    out=(1,0)
    while k:
        if k&1:
            out=mod_mul(out,z,m)
        z=mod_mul(z,z,m)
        k//=2
    return out


def mod_r(n,z,m=16):
    """Independent direct Gaussian modular arithmetic at modulus 2m."""
    m2=2*m
    a=b=0
    for coef,k,off in LANES:
        d=k*n-off
        e=8//k*d
        X,Y=mod_pow(z,e,m2)
        u=front.mod(2*coef/d,m2)
        a=(a+u*X)%m2
        b=(b+u*Y)%m2
    if a%2 or b%2:
        raise ArithmeticError("not Gaussian 2-integral")
    return a//2,b//2


def new_prime(n):
    p=8*n+1
    while front.factor(p)!={p:1}:
        p+=2
    return p


def endpoint(n):
    """Actual zero-origin source polynomial, but a deliberately MOVED endpoint.

    Retain every native odd-prime rail exactly, force binary deck +1 on even
    n, and introduce exactly one new prime denominator. No phase matching.
    """
    if n<2 or n%2:
        raise ValueError("positive even tick")
    D=old_conductor(n)
    p=new_prime(n)
    d=8*n-2
    M=32*D
    s=1
    q=p
    # A finite accuracy schedule; q huge enough for d+1 nearby CRT choices.
    threshold=n*n*(d+2)*M*4**n
    while q<=threshold:
        q*=p
        s+=1
    a0=crt2(q%D,D,0,32)
    b0=crt2(0,D,(1 if n%4==0 else 5)*q%32,32)
    eta=Q(isqrt(2*16**n),4**n)  # -> sqrt(2), exact rational
    A0=near(a0,M,q)
    B=near(b0,M,Q(q)*eta/4**n)
    for k in range(d+1):
        A=A0+k*M
        if orient(mod_pow((A%p,B%p),d,p))%p:
            break
    else:
        raise ArithmeticError("leading coefficient obstruction")
    z=(Q(A,q),Q(B,q))
    return z,p,s,D,eta


def audit(n):
    z,p,s,D,eta=endpoint(n)
    U,_=front.native(n)
    new=orient(U_gauss(n,z))
    assert new==orient(U_poly(n,z))
    delta=new-U[n]
    assert front.mod(new,16)==(front.z(n)+1)%16
    assert front.mod(delta,16)==1
    e=(delta-1)/16
    assert e.denominator==p**(s*(8*n-2))
    # Exact new-prime projection of the MOVED phase, no original-phase lookup.
    xp=new/16
    qnew=e.denominator
    fresh=Q(front.mod(xp*qnew,qnew),qnew)
    assert fresh==e%1
    assert (xp-fresh)%1==((U[n]+1)/16)%1
    # Every actual lane of every earlier tick, separately, retains its
    # full native odd-primary phase. New p is the only new denominator.
    preserved=0
    for j in range(1,n+1):
        for a,k,b in LANES:
            d=k*j-b
            shifted=orient(scale(power(z,(8//k)*d),a/d))
            diff=shifted-a/d
            for old in front.factor(d):
                assert vp(diff,old) is None or vp(diff,old)>=0
                preserved+=1
    # The history response is normalized BEFORE any phase modulo operation.
    history=[16**(n-j)*(orient(r_gauss(j,z))-front.force(j)) for j in range(1,n+1)]
    assert sum(history)==delta
    limit=[Q(15,16**j) for j in range(1,n+1)]
    l1=sum(abs(a-b) for a,b in zip(history,limit))+Q(1,16**n)
    return dict(n=n,new_prime=p,endpoint_depth=s,carry_depth=s*(8*n-2),
                old_conductor_bits=D.bit_length(),old_lane_prime_checks=preserved,
                binary_from=front.z(n),binary_to=front.mod(new,16),projected_deck_exact=True,
                delta_approx=format(float(delta),".12g"),
                history_l1_approx=format(float(l1),".12g"),
                exact_deck_error_sha256=front.digest(e))


@lru_cache(maxsize=1)
def recurrent_states():
    """Literal independent Q/Z exact-depth census and affine return."""
    p=17
    q=p*p
    period=2*q*q
    assert pow(16,q*q,q)==q-1
    x=0
    values=[]
    C=None
    for n in range(period):
        values.append(x)
        tick=n+1
        pulse=0
        for a,k,b in LANES:
            d=k*tick-b
            if d%q==0 and d%(p*q):
                f=q*a/(16*d)
                pulse+=f.numerator*pow(f.denominator,-1,q)
        x=(16*x+pulse)%q
        if tick==q*q:
            C=x
    assert x==0 and C==68
    return tuple(values),C


def recurrent_parity_obstruction():
    T,C=recurrent_states()
    q=289
    period=len(T)
    A,B=Counter(T[::2]),Counter(T[1::2])
    l1=sum(abs(A[a]-B[a]) for a in range(q))
    assert l1==340 and A[280]==356 and B[280]==339
    pairs=sum(min(A[a],B[a]) for a in range(q))
    signed={a:A[a]-B[a] for a in range(q) if A[a]!=B[a]}
    coarse=[sum(signed.get(a,0) for a in range(r,q,17)) for r in range(17)]
    assert coarse==[0]*17 and len(signed)==20
    assert any(len({signed.get(a,0) for a in range(r,q,17)})>1 for r in range(17))
    return dict(p=17,depth=2,q=q,period=period,C=C,even=period//2,
                l1=l1,max_exact_pairs=pairs,unpaid_per_period=period//2-pairs,
                witness_label=280,witness_even=A[280],witness_odd=B[280],
                signed_histogram=signed,coarse_signed=coarse)


def optimal_parity_matching():
    """Actual residue-clock matching: equal shell first, then same coarse fibre."""
    T,_=recurrent_states()
    A=defaultdict(list)
    B=defaultdict(list)
    for t,x in enumerate(T):
        (B if t%2 else A)[x].append(t)
    left=defaultdict(list)
    right=defaultdict(list)
    result=[]
    for x in range(289):
        k=min(len(A[x]),len(B[x]))
        result.extend(zip(A[x][:k],B[x][:k]))
        left[x%17].extend(A[x][k:])
        right[x%17].extend(B[x][k:])
    for a in range(17):
        assert len(left[a])==len(right[a])
        result.extend(zip(sorted(left[a]),sorted(right[a])))
    assert len(result)==len(T)//2
    assert {n for n,m in result}==set(range(0,len(T),2))
    assert {m for n,m in result}==set(range(1,len(T),2))
    assert all((T[m]-T[n])%17==0 for n,m in result)
    assert sum(T[m]!=T[n] for n,m in result)==170
    return result


def binary_lift(t,a,T):
    """CRT for mod T and mod16, common divisor two."""
    if (t-a)%2:
        raise ValueError("parity mismatch")
    return t+T*(((a-t)//2)*pow(T//2,-1,8)%8)


def compensated_samples():
    """Exact finite actual chronology edges, including forced old-shell change."""
    T,_=recurrent_states()
    P=len(T)
    M=lcm(16,P)
    q=81
    K=M
    g=gcd(q,pow(16,M,q)-1)
    size=q//g
    rs=optimal_parity_matching()
    examples=[next((n,m) for n,m in rs if T[n]==T[m]),
              next((n,m) for n,m in rs if T[n]!=T[m])]
    paid=0
    maxerr=Q()
    for a in range(0,16,2):
        for n,m in examples:
            r=binary_lift(n,a,P)
            t=binary_lift(m,a+1,P)
            assert r%P==n and t%P==m
            A={int(q*front.birth_wave(K+r+M*j,q)):K+r+M*j for j in range(size)}
            B={int(q*front.birth_wave(K+t+M*j,q)):K+t+M*j for j in range(size)}
            assert len(A)==len(B)==size
            delta=Q(T[m]-T[n],289)
            residue=(next(iter(B))-next(iter(A)))%g
            shift=(residue+g*round((-delta*q-residue)/g))%q
            for u,i in A.items():
                j=B[(u+shift)%q]
                assert (front.z(j)-front.z(i))%16==1
                assert T[i%P]%17==T[j%P]%17
                e=(Q(T[j%P]-T[i%P],289)+front.birth_wave(j,q)-front.birth_wave(i,q))%1
                assert front.dist(e)<=Q(g,2*q)
                maxerr=max(maxerr,front.dist(e))
                paid+=1
    return dict(base_clock=M,fresh_q=q,mesh=str(Q(g,q)),tested_pairs=paid,
                max_old_plus_wave_defect=str(maxerr),exact_shell_matches=83351,
                forced_intra_fibre_moves=170)


def diagnostic():
    return dict(endpoint_audits=[audit(n) for n in (2,4,6,8,12)],
                recurrent_parity=recurrent_parity_obstruction(),compensated_current=compensated_samples(),
                scope="Gaussian moved endpoint audits; native finite selected-phase current, not full real reindexing")


if __name__=="__main__":
    print(json.dumps(diagnostic(),sort_keys=True,indent=2))
